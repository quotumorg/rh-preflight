"""Auspex: a token's BitGo custody registry entry, Chainlink feed and contract changes."""
import re
from ..extract import ADDRESS
from .common import Keyless, Reading, field, plural

DAY = re.compile(r'[0-9]{4}-[0-9]{2}-[0-9]{2}(?=T|$)')
SHA = re.compile(r'[0-9a-f]{7,40}')
# A proxy slot that starts from none is the token's first deployment, not a change.
DEPLOYED = re.compile(r'Proxy (?:beacon|implementation) changed: none ')


def day(raw):
    match = DAY.match(raw) if isinstance(raw, str) else None
    if not match:
        raise ValueError()
    return match.group()


def first(signs, kind):
    rows = [row for row in signs if row.get('kind') == kind]
    return min(rows, key=lambda row: day(row['at'])) if rows else None


class Client(Keyless):
    origin = 'https://auspexagent.com'
    label = 'Auspex'
    page = origin
    # A short read of its own, inside the card's deadline.
    cap = 3.0

    def lookup(self, target, deadline=None, **kwargs):
        end = self.clock() + self.cap
        return super().lookup(target, deadline=min(deadline, end) if deadline is not None else end, **kwargs)

    def target_page(self, target=None, **kwargs):
        return self.page + self.reader_path(target) if isinstance(target, str) and ADDRESS.fullmatch(target) else self.page

    @staticmethod
    def reader_path(target):
        return '/v1/tokens/' + str(target).lower()

    def fetch(self, target, deadline):
        if not ADDRESS.fullmatch(str(target)):
            return Reading(self.label, 'unlisted', '')
        page = self.target_page(target)
        # One GET per token; a 404 is a token Auspex has no record of.
        data = self.read(self.reader_path(target), deadline)
        signs = data['signs']
        if not isinstance(signs, list) or not all(isinstance(row, dict) for row in signs):
            raise ValueError()
        for row in signs:
            day(row['at'])
        token, watched, feed = data.get('token'), data.get('watched'), data.get('feed')
        held = token or watched
        if not isinstance(held, dict) or str(held['address']).lower() != str(target).lower():
            raise ValueError()
        symbol = field(held['symbol'])
        parts = []
        if token:
            entry = first(signs, 'registry')
            commit = entry and str(entry.get('ref') or '')
            parts.append(f"{symbol} in BitGo's custody registry"
                         + (f" since {day(entry['at'])}" if entry else '')
                         + (f" (commit {commit})" if commit and SHA.fullmatch(commit) else ''))
        else:
            parts.append(f"{symbol} not in BitGo's custody registry; Auspex reads its contract")
        if isinstance(feed, dict):
            added = first(signs, 'oracle')
            parts.append(f"Chainlink feed {field(feed['name'])}" + (f" since {day(added['at'])}" if added else ''))
        else:
            parts.append('no Chainlink feed on record')
        contract = [row for row in signs if row.get('kind') == 'contract']
        deployed = [row for row in contract if DEPLOYED.match(str(row.get('note') or ''))]
        changes = [row for row in contract if row not in deployed]
        if deployed:
            parts.append(f"first deployment recorded {min(day(row['at']) for row in deployed)}")
        if changes:
            latest = max(changes, key=lambda row: day(row['at']))
            parts.append(f"{len(changes)} contract {plural(len(changes), 'change')}, latest {day(latest['at'])}: {field(latest.get('note'))}")
        else:
            parts.append('no contract change recorded by Auspex')
        listed = first(signs, 'listing')
        if listed:
            parts.append(f"tradable in the Robinhood app since {day(listed['at'])}")
        return Reading(self.label, 'present', f"{self.label}: {' · '.join(parts)} · {page}")
