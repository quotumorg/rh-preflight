"""Auspex: registry entry, Chainlink feed and contract changes from saved 2026-12-22 responses.

The saved responses are the live API bodies re-encoded as ASCII JSON (same data), since the
repository keeps long dashes out of its files."""
from copy import deepcopy
import json
from pathlib import Path

import pytest

from rh_preflight.card import Card, source_line
from rh_preflight.hey import Unavailable
from rh_preflight.network import MODULES, ORDER
from rh_preflight.presentation import PROJECTS, coverage
from rh_preflight.settings import Settings
from rh_preflight.sources.auspex import Client

ROOT = Path(__file__).resolve().parents[1]
NVDA = '0xd0601ce157db5bdc3162bbac2a2c8af5320d9eec'
CASHCAT = '0x020bfc650a365f8bb26819deaabf3e21291018b4'
HAS = '0x4cb1967bf60deeb4be4d3274dc319958eff2f0aa'
UNKNOWN = '0x00000000000000000000000000000000000000aa'
PAGE = 'https://auspexagent.com/v1/tokens/'


def saved(name):
    return json.loads((ROOT / 'tests' / 'fixtures' / 'auspex' / f'token-{name}-2026-12-22.json').read_text())


def wire(body, status=200):
    client = Client()
    requests = []
    def read(path, deadline, payload=None):
        requests.append(path)
        return status, deepcopy(body)
    client._read_once = read
    return client, requests


def test_stock_token_registry_entry_feed_and_no_change():
    client, requests = wire(saved('nvda'))
    row = client.lookup(NVDA.upper().replace('0X', '0x'))
    assert row.state == 'present'
    assert row.line == source_line(row) == (
        "Auspex: NVDA in BitGo's custody registry since 2026-06-09 (commit 103baf9) · "
        'Chainlink feed Robinhood NVDA (24/7) · no contract change recorded by Auspex · ' + PAGE + NVDA)
    assert requests == ['/v1/tokens/' + NVDA]


def test_project_token_without_feed_names_its_app_listing():
    client, _ = wire(saved('cashcat'))
    assert client.lookup(CASHCAT).line == (
        "Auspex: CASHCAT in BitGo's custody registry since 2026-07-28 (commit d958209) · "
        'no Chainlink feed on record · no contract change recorded by Auspex · '
        'tradable in the Robinhood app since 2026-08-06 · ' + PAGE + CASHCAT)


def test_first_deployment_is_not_counted_as_a_change():
    client, _ = wire(saved('has'))
    line = client.lookup(HAS).line
    assert 'first deployment recorded 2026-12-14 · no contract change recorded by Auspex' in line
    assert 'none →' not in line
    assert 'no Chainlink feed on record' in line


def test_change_after_the_deployment_is_counted_with_the_latest_note():
    body = saved('has')
    deployed = next(row for row in body['signs'] if row['kind'] == 'contract')
    note = 'Proxy beacon changed: 0xe10b → 0xaaaa'
    body['signs'].append({**deployed, 'at': '2026-12-20T00:00:00Z', 'note': note})
    client, _ = wire(body)
    line = client.lookup(HAS).line
    assert 'first deployment recorded 2026-12-14 · 1 contract change, latest 2026-12-20: ' + note in line


def test_token_with_no_record_is_not_for_this_target():
    client, requests = wire(saved('unknown'), status=404)
    row = client.lookup(UNKNOWN)
    assert (row.state, row.line) == ('unlisted', '')
    assert requests == ['/v1/tokens/' + UNKNOWN]


def test_non_address_target_sends_nothing():
    client, requests = wire(saved('nvda'))
    assert client.lookup('NVDA').state == 'unlisted'
    assert requests == []


@pytest.mark.parametrize('change', [
    lambda d: d['token'].update(address=CASHCAT),
    lambda d: d['signs'][0].update(at='yesterday'),
    lambda d: d.update(signs='none'),
    lambda d: d.update(token=None),
])
def test_a_reply_that_does_not_fit_prints_nothing_claimed(change):
    body = saved('nvda')
    change(body)
    client, _ = wire(body)
    row = client.lookup(NVDA)
    assert row.state == 'unreachable'
    assert 'registry' not in row.line


def test_upstream_text_stays_one_short_line():
    body = saved('has')
    body['signs'][3]['note'] = 'line\nbreak\x1b[31m ' + 'x' * 200
    client, _ = wire(body)
    line = client.lookup(HAS).line
    assert '\n' not in line and '\x1b' not in line
    assert line.endswith(' · ' + PAGE + HAS)


def test_own_three_second_cap_inside_the_card_deadline():
    client = Client()
    deadlines = []
    def once(path, deadline, payload=None):
        deadlines.append(deadline)
        raise Unavailable()
    client._read_once = once
    start = client.clock()
    assert client.lookup(NVDA, deadline=start + 10).state == 'unreachable'
    assert deadlines and max(deadlines) <= start + 3.05
    client.lookup(NVDA, deadline=start + 1)
    assert deadlines[-1] <= start + 1


def test_registered_switchable_and_counted():
    assert MODULES['auspex'].Client is Client
    assert ORDER.index('Auspex') == ORDER.index('Toll') + 1
    assert PROJECTS[-1] == 'Auspex'
    assert Settings(sources={'auspex': 'off'}).sources == {'auspex': 'off'}
    client, _ = wire(saved('nvda'))
    card = Card(NVDA, 'network', {'base': Card(NVDA, 'identifier'), 'sources': [client.lookup(NVDA)],
                                  'source_settings': {}})
    assert coverage(card).startswith('13 sources · ')
    off = Card(NVDA, 'network', {'base': Card(NVDA, 'identifier'), 'sources': [],
                                 'source_settings': {'auspex': 'off'}})
    assert 'off: Auspex' in coverage(off)


def test_desktop_rows_recorded_before_auspex_keep_their_buckets():
    from test_r8 import desktop_eval
    older = desktop_eval('buckets(row)', '12 sources · 12 answered')
    assert [b['name'] for b in older] == [name for name in PROJECTS if name != 'Auspex']
    current = desktop_eval('buckets(row)', '13 sources · 12 answered · off: Auspex')
    assert [b['name'] for b in current] == list(PROJECTS)
    assert current[-1]['kind'] == 'off'
