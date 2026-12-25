## unreleased

add Auspex as a source. for a contract target the card reads `https://auspexagent.com/v1/tokens/{address}`, one keyless GET that sends only the token address. for a token Auspex records, the line gives when it entered BitGo's custody registry on Robinhood Chain with the commit, its Chainlink feed or that none is on record, the contract changes Auspex recorded with the latest date and note (a proxy slot that starts from none is the first deployment and is not counted as a change), and when the Robinhood app made it tradable. a token with no Auspex record is not for this target and prints nothing. the read has its own 3 second cap inside the card deadline, and a reply whose address or dates do not fit prints no claim. coverage now counts 13 sources, HEY Research Lab plus twelve Robinhood Chain projects; Auspex is last in the coverage order so earlier buckets keep their place. `sources.auspex: off` turns it off. it adds no rule and changes no default decision. Desktop rows recorded with 11 or 12 sources keep their buckets. tests on live 2026-12-22 responses.

## 0.5.19

add QProof by QHooks as a source. for a contract target the card reads QHooks' free `qproof_check` with `request: false`, which returns their saved report and never queues a scan or pays for one; only the target address is sent, as the token. the line gives their level and first flag, the transfer tax from their sell test, the pool's charges, the top 10 share, LP lock and earliest unlock, how many checks were not read, `saved report, checked <date> <HH:MM> UTC` with the age once it is a day old, and a link to their report. their `stale` flag marks their own refresh window, so it is not printed. checks not read print as gaps, and a report with gaps never prints a bare clear: it says `no red flags in the N checks read`. a token with no saved report says so. the read starts alongside RPC under the same deadline and is dropped when RPC shows no code at the address. coverage now counts 12 sources, HEY Research Lab plus eleven Robinhood Chain projects; `sources.qproof: off` turns it off. it adds no rule and changes no default decision. Desktop rows recorded before this change keep their 11 buckets. the README also points Hermes Agent to the QHooks MCP for the trade itself. tests on live 2026-11-27 responses.

## 0.5.18

name the official token on a Trnch copy. Trnch's check now returns `copyOf` (ticker and official address) for a copied token. The card adds `copy of NVDA · official 0x… (per Trnch, confirmed by Toll)` only when Toll's free stock route lists that address as the official Stock Token with the same ticker; when Toll is off, unreachable, not a Stock Token or disagrees, it adds `copy of NVDA per Trnch` and no address. The official token itself, malformed `copyOf` and a `copyOf` naming the checked token add nothing. A ticker the wording rule matches adds nothing. Confirmation is one Toll stock read per copy under the same deadline, cached for sixty seconds and subject to Toll's Retry-After cooldown; tokens resolved from names confirm with your Toll setting too. No rule, setting or default changes. Tests on live 2026-11-24 captures of two NVDA copies, the official NVDA token and Toll's NVDA answer.

## 0.5.17

Trnch's published risk categories reach the card as written. `DUMPED` hit the wording filter and a kept-out token printed `blocked · source text omitted by the wording rule`; the nine published codes (SCAM_CONTRACT, LINKED_TO_PAST_RUG, HEAVY_SELL_TAX, CANNOT_SELL, COORDINATED_LAUNCH, COPYCAT, LIQUIDITY_PULLED, DUMPED, OTHER_RISK) now pass as is, any other category string keeps the filter.

## 0.5.16

add a live Hookr income read on chain 4663: `python3 -m rh_preflight.hookr_live --token <address> --public`, with `ETHERSCAN_API_KEY` in the environment; `--card` puts the result on the token card and `--json` writes the private evidence. it reads the token's Hookr income record, the pool's swap and Donate logs and `hookr_pool_yield`, and reports per currency `traced X% of income by value`.
recapture is exact: each Donate sits inside the swap transaction that caused it, so its amount is bound to that transaction's sender. swap fees are shared out by fee weight and stay approximate. the Donate sum must equal `hookr_pool_yield` recapture to the base unit, and fees plus recapture must reconcile with the same yield lanes; a mismatch leaves that currency unknown.
payers are ranked by value and traced until 80% of each currency's income is covered (`--trace-share-bps`); the rest stays unknown with `below trace threshold`. a payer is `external payer (approximate)` only when there was no direct transfer from the creator, deployer, door or token wallets to it in 7 days, all of their outgoing transfers read, and it is a plain wallet that is not a known hub. this says nothing about indirect funding. only a verified direct payment from the creator can print `warn:`.
reads are bounded: five workers share a 4 calls/s Etherscan budget with retries and a per-run cache, funding histories read at most three 50-row pages back from the swap block, and every cap or deadline prints its reason instead of a guess. public output carries transaction hashes and shares, never wallet addresses.
the offline `rh_preflight.income` check now accepts a creator payment only with the same verified-payment evidence the live read produces. tests stay offline and synthetic; chain captures are not in the public repo. tests need Python 3.11+.

## 0.5.15

add an offline Hookr income-source check. `python -m rh_preflight.income --token <address>` reads caller-supplied income lines and payer paths as JSON on stdin; `token_card(..., hookr_income=...)` carries the result onto the card and its public JSON. each income line is `external payer`, `creator or deployer wallet`, `self-funded loop` or `unknown`; creator-funded and self-funded income print `warn:`. an API total or a transaction sender never identifies a payer, cut windows and omitted lines stay visible, amounts stay exact, and nothing prints a pass or changes an approval rule. there is no live Hookr income read yet; without supplied evidence every card is unchanged. the contract is in `docs/HOOKR_INCOME.md`.

## 0.5.14

the Hermes Agent hook now stays under 25 seconds, below the host's 30-second cutoff, so one slow answer no longer blocks later tool calls: the wait for network results and any toll before-buy WAIT ends within 20 seconds of hook entry; settings, checking and rendering stop at 21 seconds; the ledger waits at most 2 seconds in total across its sqlite statements and the pending-message lock never past 24. a ledger still busy skips the history row, keeps the decision and says `check history unavailable`; other ledger errors still stop the call. a running dns or socket read may finish later in a background worker. `builder_card` and the mcp server keep the full `toll_wait_max_seconds`. `builder_card` rejects an `address` that is not a string of 0x plus 40 hex characters instead of reading it as a project name, and the tls warning names the unreadable `SSL_CERT_FILE` or `REQUESTS_CA_BUNDLE` variable without printing its path.

## 0.5.13

packaging only, no code change. the README carries the `mcp-name` line the official mcp registry checks, and a hand-run publish workflow uploads `rh-preflight-mcp` to pypi and the server to the registry through github oidc, with no stored tokens.

## 0.5.12

add a read-only mcp server over stdio: `python -m rh_preflight.mcp` or the `rh-preflight-mcp` command. it runs from any mcp client without Hermes Agent and has no runtime dependencies.
two tools: `builder_card` returns the same public card as the plugin tool; `tx_check` takes an unsigned `to` plus `data` or `value`, or a `tx_hash` on chain 4663, and returns `action` (`pass`, `ask`, `block` or `note`), `advisory: true`, the card and the rules. it never approves, signs or sends anything and keeps no ledger.
the mcp path and the transfer hook share one check, so both give the same card and decision. settings come from `RH_PREFLIGHT_<SETTING_NAME>` or `--setting name=value` with the plugin's validation. the optional Toll key is read only from `TOLL_API_KEY` in the server environment.
`server.json` is an unsubmitted registry draft; no package is published.

## 0.5.11

print Toll's own before-buy word beside coin reads for a bought non-Stock-Token address and builder/direct-address token cards, with a validated first reason, remaining count, WAIT seconds, read age and same-token report link.
send the optional partner key as `x-toll-pass`, or `Authorization: Bearer <key>` when configured, on tx checks and before-buy MCP reads. other header settings use `x-toll-pass`; doctor says so without printing the key. Toll confirmed both forms on 2026-11-19.
on WAIT, wait the stated seconds and read again, at most three calls in all. `toll_wait_max_seconds` defaults to 30, accepts 0 to 120 seconds and bounds both total sleeps and the extra read time; 0 keeps the previous WAIT line. when the next wait does not fit, print WAIT with its seconds. cards say how many waits happened. only the before-buy read gets extra time, including unattended runs; other sources keep their deadlines.
keep one before-buy reader per address in flight and parsed non-WAIT answers ten minutes per address separately from check_coin. concurrent callers get a whole answer or no line; WAIT is not cached. Stock Tokens never call it.
print validated tx actions as `Toll: ALLOW`, `Toll: WARN` or `Toll: BLOCK`. all words remain informational; no approval rule changes, including BLOCK.
concurrent reads of different addresses no longer share a striped lock, so one slow read cannot make another source look unreachable. HEY, Hookr and Toll in-flight reads are now keyed per address.

## 0.5.10

relay Trnch's verified flag and one-line summary with a validated token-page link per its licence; retain first-seen dates, kept-out categories and independent rugged or dumped facts.
keep the legacy line when new fields are absent; unknown stays unlisted even when verified. no approval rule changes.
batch requested token checks in groups of twenty under the existing source switch and deadline, matched by address; fall back to single checks on a failed batch and stop remaining reads on a rate limit. keep Trnch uncached.

## 0.5.9

read HoodLock's keyless LP API under the existing source switch, deadline and cache, preserving released token-lock paging and approval rules.
print informational future locked v2/v3/v4 positions grouped by pool, API USD when complete, earliest unlock and the validated proof link of the position that unlocks first.
remove the LP-not-read caveat after successful complete or labelled partial reads; keep it when skipped, failed or timed out.
accept v4's 32-byte pool ids and retain independent facts across malformed optional LP data, nested RPC responses and date failures.
say how many locked positions are in range and, when the API's pool liquidity agrees, what share of the pool's active liquidity they hold (rounded down); a pool with none in range says so.
name HoodLock's own v4 hook class on the line when a pool's hook is not reviewed by HoodLock and can act when liquidity is removed, or when the class is not one HoodLock documents.
count only positions held by HoodLock's Liquidity Locker, drop the LP lines when the API names another locker, and date an API snapshot older than an hour.

## 0.5.8

send Toll's tx check the time left before the tx deadline as `budgetMs` (whole milliseconds, less a 0.4 second round trip, within Toll's 300 to 30000 bounds), on the first attempt and on the one retry. Toll answers inside it, so a coin it has not read by then arrives as the existing `Toll has not read ... yet` line beside the completed simulation, where a cut connection gave `Toll: not simulated`. No setting, default, rule or dependency changes; with too little time left the request is sent as before.

## 0.5.7

print signature take amounts from Toll with exact base-unit conversion, signed limits, optional USD and recorded blocks; retain validated take facts in the ledger.
accept moved pulls across every validated take row as a completed signature simulation; label simulation blocks separately from take-read blocks and keep independent incomplete reads and Permit rules.
ask by default for positive signature take exposure, recorded as signature_take; an optional take_above_usd threshold replaces that ask and compares strictly above the summed USD value. Zero amounts, expired signatures and used nonces do not fire the rule; malformed reads use on_unchecked. Keep personal_sign, note mode, cron handling and hard stops.
check HEY's project dossier before attributing a resolved address; contextOnly shared contracts carry no project name, badge or ships, and failed dossier reads keep the builder card with an ownership-not-confirmed line.
page HoodLock token-lock details in batches of 20, at most 10 pages and 200 locks under one deadline; label capped totals, keep unobserved lock presence unknown and count the complete vesting index.
probe the readers' actual paths in doctor, including chain-id POSTs, Toll stock membership and HEY and Hookr fallbacks; leave Trnch unprobed without a token.
warn once per startup environment configuration about missing or unreadable TLS trust overrides, fall back to certifi or system trust with verification enabled and report the fix in doctor.
on Hermes Agent 0.23.0/0.23.1 with Tool Search on, a deferred plugin action tool invoked through the tool_call bridge skips pre_tool_call, so the rh-preflight gate does not see the real tool; run `hermes config set tools.tool_search.enabled off` or use a newer Hermes Agent with the fix (canary >= 20261115, PR #155527).

## 0.5.6

Send the optional Toll profile secret key as x-toll-pass by default.

Ask before Stock Token swaps above your stock_swap_above_usd threshold, off by default, using unambiguous base-unit amounts and Toll chain prices already read for the call.
Print the computed swap value and price read time; missing or ambiguous amount, decimals, price or read time adds a not-read line without firing the rule. Value only explicit root actions and direct calls entries, including supported transaction envelopes with decoded swap raw sides or captured exact-input calldata; nested examples, simulation hints and conflicting pair identities cannot supply a value.
Keep note mode, cron handling and hard stops unchanged; record stock_swap_above_usd with your triggered rules.

## 0.5.5

Make the HEY record cache configurable with hey_cache_seconds in seconds, default 600; 0 disables caching. Label cached HEY reads with their age on cards.
Cache HEY snapshot locks for at most sixty seconds or hey_cache_seconds, whichever is shorter; 0 disables cache reads and writes.
Keep card digests unchanged by the cached HEY read age while retaining the label on displayed and stored cards.

## 0.5.4

- Drop private Hermes Agent approval imports. Only public cron identity triggers the cron stop or allow_unattended exception. Outside detected cron, asks now return Hermes Agent approve directives instead of a plugin stop for absent or unreadable presence. Hermes Agent fails closed without a human or approval bridge unless its configured unattended or single-query policy permits the call. YOLO and approvals.mode: off now bypass these asks, even with allow_unattended: false; hard stops remain unconditional.

- Document the 0.5.3 upgrade command, preserved settings and ledger, new defaults and pinned-install behavior.

- Bound detector work and route unreadable or malformed writes through on_unchecked; normalize content-read names consistently and document the detector contract in one table.

- Preserve execution flags, structured quote-tool transactions and nested writes across read exclusions; explicit raw broadcasts use on_unchecked without retaining signed bytes.

- Keep read-only quotes, allowance lookups, research examples and call/estimate RPC payloads out of transaction approval checks; preserve explicit sends/signatures and existing builder checks.

Unsigned transactions and wallet requests on chain 4663 receive a Toll simulation card before builder cards, with sender balance changes and our approval rules.
Local EIP-712 decoding identifies Permit, Permit2 and signing domains on another chain before any Toll request. Missing signing wallets use on_unchecked even if simulation succeeds.
Swap, approval and payment argument shapes without calldata retain local facts and use on_unchecked instead of reporting a completed check.
Unlimited approvals to spenders with no code stop the call, including unattended calls.
Transaction simulation defaults to on; payout prompts and incomplete-check handling have explicit settings.
Toll tx checks default to a separate 15-second budget, configurable up to 25, while builder reads run in parallel with their existing timeout.
Healthy tx requests get the full budget before a transport retry; rate-limit cooldowns never retry.
Fourteen stable Toll codes project fixed facts and local rules, including approval-for-all stops, delegation prompts and incomplete signature handling.
Coin reads print neutral completeness facts; unread coins add no default rule and partial reads use on_unchecked.
Sender balance changes use structured token symbols and decimals, with short addresses and base units as fallbacks.
Explicit and Toll-decoded v4 hooks use Hookr MCP for hook kind, a numeric automated screen and up to three fixed finding labels; score verdicts and prose never enter cards or rules.
Hookr scans cache each hook for ten minutes and permit at most six fresh scans per minute; rate limits leave only the public scan link.
HookrRouter exact-input trades decode PoolKey and poolId locally and check the sender alongside Toll within tx_timeout; unsupported selectors can resolve the first pool by bought token.
Hookr pool refusals ask by default under ask_hookr_refused; successful reads supply token symbols and decimals without replacing Toll simulation amounts.
The toll_coin_findings setting defaults to silent; line permits neutral attribution, fixed Toll figures and an available public coin link.
Failed or unknown started Hookr wallet checks use on_unchecked; Toll metadata takes precedence over Hookr metadata.
Transaction cards name every fired rule once, in the answer or below it, including rules summarized by +N more.
Internal errors stop calls in every mode; the README explains Hermes Agent directives and unattended behavior.

With toll_coin_findings: line, a token address that is not a Robinhood Stock Token gets Toll's free `check_coin` read: fixed Figures lines only (launch venue and age, maker's launch count, wallets on Toll's flag list and their share, what the maker holds now). Verdict words and finding prose are never copied. A still-reading answer, a timeout, 429, 5xx or a used-up daily quota prints nothing; a whole answer is kept ten minutes per address, maximum 512, independently of check_tx. Silent skips the free coin read. Stock Tokens never spend coin quota.

## 0.5.3

Cards added to JSON tool results keep the result valid JSON, so Hermes Agent Desktop still shows the command output.

## 0.5.2

Desktop colors the answer by outcome, draws an eleven-segment coverage bar and lists every source with its bucket and source link.
The CLI card colors the outcome word on a terminal, respecting `NO_COLOR` and redirected output.

## 0.5.1

Trnch joins as the tenth project, read live per check with a link to its token page.

Multi-target checks identify the target that triggered each rule.
rh-preflight by quotum with HEY Research Lab credits the co-author and distinguishes its builder record from rh-preflight decisions under the owner's rules.
Official Stock Token membership requires Toll's response address to match the requested address.
Desktop shows the recorded human response and keeps source details in a native disclosure.
A socket-free walkthrough shows a denied check, a fresh request on retry and an unattended stop.
The card says "Source published" for HEY's source flag; "verified" stays reserved for Verified Builder.
Desktop keeps each checked target visible when source details are closed.
Coverage distinguishes payment-required, rate-limited and refused source reads from unreachable reads.
