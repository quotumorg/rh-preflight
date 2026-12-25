HEY Research Lab is co-author and the first source. Its builder record links to what HEY read. rh-preflight decides go / ask / stop under the owner's rules. The catalog has 13 sources: HEY Research Lab plus twelve Robinhood Chain projects.

# Source selection

HEY snapshot 2026-11-08: 5426 projects, 3352 with a token on 4663, 4068 with a website. Probed 4015 unique hosts (all, not a shortlist) on /llms.txt, /.well-known/mcp.json, /mcp, /openapi.json, /.well-known/agent-card.json, /.well-known/x402; 3777 reachable, 457 expose at least one agent interface, 215 of those mention Robinhood Chain, 61 document a read by token/contract/wallet/agent. Those were read by hand and the plausible ones called live with PRIORS 0xedbf…90be, its deployer, NVDA, a v4 hook.

Not probed: 1358 projects with no website in HEY (token-only listings); 3558 reachable hosts with no agent interface at all count as NO (not in the table).

## Chosen sources: HEY Research Lab plus twelve Robinhood Chain projects

| # | project | card line (one question each) | stage at selection |
|---|---|---|---|
| 1 | HEY Research Lab | is anyone building it: status, ships, Verified Builder | in plugin |
| 2 | Priors | does the agent repay: ERC-8004 credit record | in plugin |
| 3 | Hookr.fun | what the pool's hook does | in plugin |
| 4 | Sherwood | the vault's strategy and proposals | in plugin |
| 5 | Agent Wormhole | was the token's metadata scanned for agent injection | in plugin |
| 6 | Toll (project reads) | ERC-8004 agent card/payTo facts; official Stock Token registry and price vs Chainlink | in plugin |
| 7 | Sentinelhood | contract, ERC-20, pons deployer and how many launches | in plugin |
| 8 | Borro | Stock Token lending fees before BORRO drip, yearly short borrow fees and short desk price (stocks only) | in plugin |
| 9 | HoodLock | how much supply is locked, until when, how much already withdrawn (their token Locker and Vesting contracts over RPC, ABI verified on Sourcify; HEY cites it); informational v2/v3/v4 LP positions from `https://hoodlock.tech/api/v1/lp-locks`, with validated position proof links; other lockers not read | in plugin |
| 10 | Trnch | `https://trnch.fun/api/bot/v1/check?token={address}`; sends only the token address, live per check from the keyless API with no cache, prefetch or listing reads; attributed token check with credit to `https://trnch.fun/token/{address}` | permission granted in writing on 2026-11-10 as an exception to Trnch's terms 9.2 |
| 11 | OffRouter | its own x402 mode, chain-specific payTo and model count | in plugin |
| 12 | QProof (QHooks) | the saved token report: their level, transfer tax from their sell test, pool charges, top 10 share, LP lock, and checks not read shown as gaps; free `qproof_check` with `request: false`, only the token address is sent | agreed with QHooks in writing on 2026-11-27 |
| 13 | Auspex | the token's BitGo custody registry entry (date, commit), Chainlink feed, contract changes and app listing; `GET /v1/tokens/{address}`, only the token address is sent | asked for by quotum on X, December 2026 |

OffRouter is read only for its own project. DexScreener, GeckoTerminal and raw RPC are infrastructure and do not count as ecosystem projects. Selection labels describe the saved survey, not present availability.

### HoodLock token and LP scope

token-lock details retain the released batches of twenty, ten-page and 200-item bounds under one deadline, with capped totals labelled. LP reads share that deadline, source switch and sixty-second cache. the GET sends no token or wallet. only exact token addresses in future, locked v2/v3/v4 positions match; v4 pool ids are 32 bytes. hooks, hookStatus, positionManager and inRange are not filters. each line says how many positions are in range and, when every in-range liquidity and the pool's active liquidity are integers that agree, their share of active pool liquidity rounded down; a pool with none in range says so. a hookStatus of `unverified` (HoodLock: not reviewed and able to act when liquidity is removed) or any class HoodLock does not document is named on the line. positions whose holder is not the Liquidity Locker are not counted, an API naming another Liquidity Locker drops the LP lines, and a snapshot older than an hour carries its time. distinct lock ids and consistent pool token pairs are required.

LP lines group by pool, sum only supplied finite nonnegative USD values when all are available, and show the earliest unlock. partial results are labelled. each line uses the validated API proof link of the position that unlocks first under `https://hoodlock.tech/proof/position/`, or omits the link. a successful LP read removes the LP-not-read caveat; skipped, failed and timed-out LP reads retain it. malformed optional LP responses preserve token facts. unrenderable token dates and nested RPC failures can still leave an independent LP answer. LP facts are informational and add no rule.

## Transaction simulation

| Source | Endpoint | What is sent | When |
| :--- | :--- | :--- | :--- |
| Hookr MCP hook reads | `POST https://hookr.fun/api/mcp`, JSON-RPC `tools/call`: `hookr_hook`, `hookr_scan` | Only the nonzero hook address `{address}`. No wallet or transaction content. | Explicit v4 hook arguments and Toll `decoded[].hook`; ten-minute in-process cache per hook, six fresh scans/minute per client. Rate limits print only the scan link. |
| Hookr MCP trade reads | `POST https://hookr.fun/api/mcp`, `hookr_check_trade`; `hookr_pools` when needed | `{poolId, side, amount, wallet}` where wallet is the transaction sender and amount is decimal paying units. Pool lookup sends only `{token}` (bought token for unsupported calldata). | HookrRouter swaps within the shared `tx_timeout`, alongside Toll. No trade-result cache. Refusal asks under `ask_hookr_refused`; failed or unknown started checks use `on_unchecked` while preserving Toll facts. |
| Toll check_coin | `POST https://t0ll.xyz/mcp`, free `check_coin` | Only `{address}` after stock membership returns 404. | Only with `toll_coin_findings: line`; fixed Toll-attributed figures. Failures, quota exhaustion and still-reading replies print nothing. Complete answers cache 600 seconds per address, maximum 512, independently of check_tx. Stock Tokens never call this route. |
| Toll pre_buy_check | `POST https://t0ll.xyz/mcp`, `pre_buy_check` | only `{address, budget_ms}` after stock membership returns 404; budget is remaining deadline less 0.4 seconds, clamped to 300-25000 milliseconds. optional user Toll key as a header only. | bought non-Stock-Token side of a detected swap and builder/direct-address token cards, under `sources.toll`. one call, no retry or WAIT polling. exact BLOCK/WARN/ALLOW/WAIT and matching Token address required; at most three printable Reasons bullets capped at 160 characters each, first printed with remaining count. WAIT seconds and supplied read age are printed; only `https://t0ll.xyz/check/<same address>` is linked, query dropped. watch, Next and Telegram lines are ignored. malformed, missing, timeout, 429 or isError adds no line. parsed non-WAIT answers cache 600 seconds per address, maximum 512, separately from check_coin; WAIT is never cached. one free coin like check_coin: keyless 10 new coins/day per caller, partner key 2,000/day. |
| Toll check_tx | `POST https://t0ll.xyz/api/tx/check` | Only the detected unsigned transaction `{chainId, from, to, data, value}` or supported wallet request `{rpc:{method,params}}`, including typed data or personal-sign content, plus `budgetMs`: the whole milliseconds left before the tx deadline. An optional environment key is an HTTP header only. | Chain 4663 transaction/signing content in `pre_tool_call`, after local decode, when `tx_check: on` and Toll is enabled. No raw signed transaction, payment follow-up or result cache. |

cards project stable warning codes, decoded fields and simulation facts. Hookr contributes hook kind, a numeric automated screen, at most three fixed labels from recognized finding ids and the first refusal sentence; its price-impact advice and screen verdict fields are discarded. Toll's validated tx action prints as `Toll: ALLOW`, `Toll: WARN` or `Toll: BLOCK`. before-buy words and reasons print only through the validated same-address projection below. these words are informational and never change our approval rules. `toll_coin_findings: line` still adds neutral finding attribution and fixed Figures lines. other classifications, report prose and warning messages are discarded. 429 ends the attempt and respects Retry-After as a process cooldown. the optional `x-toll-pass` header uses the user's existing Toll key-header setting on the exact production host; MCP acceptance is unverified offline.

## Coverage

The second card line partitions 13 sources, HEY Research Lab plus twelve Robinhood Chain projects, into exactly one bucket each. OffRouter is read only for its own target. RPC, DexScreener and GeckoTerminal are infrastructure and do not enter the count. Empty buckets are omitted.

- `answered`: a per-target reply, including no record, not seen or no lending market. Trnch `unknown` is an answered no-record reply with its explicit token-page line.
- `not for this target: names`: an unmatched registry, an inapplicable source or a request skipped because it does not apply. Borro without official Stock Token membership belongs here.
- `silent: name (reason; seconds)`: additional sources use their structured state: `unreachable`, `refused`, `rate limited` or `payment required`, for example `silent: Toll (payment required; 0.1 s)` or `silent: Borro (rate limited; 0.1 s)`. A structured timeout is labelled `unreachable`; elapsed seconds never determine the reason. Seconds come from a monotonic clock per source, including cache-backed lookups. HEY is first when silent and keeps `HEY (seconds)` because its structured failure reason is not retained. Failure lines remain; HTTP 402 still adds no source-detail line and no follow-up.
- `off: names`: disabled in settings.

The answered count plus all named bucket members equals the total. The card names every member except answered, without listing any project twice. `go`, `ask`, `stop` and `note` describe the user's policy. A read card says `if Hermes Agent swapped this now:` and evaluates an attended swap. A single rule already shown in the answer is not repeated; two or more show the first with `+N more`, then the full list below coverage. A detected-cron stop retains its fixed human-approval answer and its reason below coverage.

HEY indexes builder projects. An official Robinhood Stock Token confirmed by Toll does not trigger the no-HEY-record rule by default. `ask_when.stock_no_hey_record: true` restores that rule, subject to `ask_no_record`. Missing or silent membership reads do not establish official status. Toll must return the requested address, ignoring letter case; a missing or mismatched address retains the no-HEY-record rule and prevents Borro reads for that target. The HEY line still prints, and all other rules retain their behavior.

## Not taken

Survey rows record documented reads and selection; reasons are retained where listed, including the four reserves. These are survey observations, not current availability claims.

| host | selection | reason |
| :--- | :--- | :--- |
| pegproof.com | documented read, not selected | |
| robinx.io | documented read, not selected | |
| blazephoenix.xyz | documented read, not selected | |
| hoodrugcheck.com | reserve | free /api/v1/check/{a} classification, live 200 but 9.8 s; overlaps existing questions |
| amlil.app | reserve | free /api/pools/{token}: every v4 pool with exit test, live 200 but 6.4 s |
| marlowetrade.xyz | reserve | keyless scan /api/scan/robinhood/{a}, live 200; classification overlaps existing questions |
| hookkit.dev | reserve | api.hookkit.dev/v1/hooks/{a} keyless live 200; overlaps Toll check_hook + Hookr |
| api.loopholetape.com | no | RHC routes x402 paid only ($0.02) |
| lonestaroracle.xyz | no | x402 paid only ($0.10) |
| madeonsol.com | no | RHC token routes need API key (live 401) |
| actuaryai.pro | no | gate is paid; verdict product, neighbour of Toll |
| docs.blockvectra.com | no | RPC/Data API need key |
| scvd.store | no | no Robinhood Chain read |
| whaletape.xyz | no | Hyperliquid data, not Robinhood Chain |
| scanhood.xyz | no | keyless scan works but 18 s |
| the-undesirables.com | no | trading cards data, not a token/contract read on 4663 |
| useantimatter.com | no | inference API, key |
| www.superstables.com | no | agent purchasing, not a read |
| usesettle.cash | no | reads are x402 paid |
| agent402.tools | no | paid tool marketplace |
| hookline.trade | no | token analytics only for listed tokens (live 404 for PRIORS) |
| loomdesk.trade | no | LP actions, not context |
| docs.yield.xyz | no | yield infra, key |
| homepad-psi.vercel.app | no | docs do not mention a Robinhood Chain read |
| twofold.fi | no | read exists but outside the card's question or own-product only |
| usekestrel.vercel.app | no | keyless scan live 200 5.4 s; Base-first sentinel |
| cubicle.algotrada.com | no | no read by token/contract/wallet/agent in docs |
| dobi.guru | no | docs do not mention a Robinhood Chain read |
| nuthatch-indexer.com | no | read exists but outside the card's question or own-product only |
| ophis.fi | no | no read by token/contract/wallet/agent in docs |
| thenation.city | no | read exists but outside the card's question or own-product only |
| www.xhoodindex.com | no | vault NAV only for its own vaults |
| 1shotapi.com | no | docs do not mention a Robinhood Chain read |
| agentminimum.com | no | shop calls paid 1-2 USDG |
| borescope.io | no | read exists but outside the card's question or own-product only |
| docs.chainstack.com | no | docs do not mention a Robinhood Chain read |
| hup.social | no | read exists but outside the card's question or own-product only |
| ipor.io | no | no read by token/contract/wallet/agent in docs |
| khora.fun | no | docs do not mention a Robinhood Chain read |
| laura.stonkbrokers.io | no | no read by token/contract/wallet/agent in docs |
| normies-cred-hub-dashboard.vercel.app | no | docs do not mention a Robinhood Chain read |
| programmable.market | no | no read by token/contract/wallet/agent in docs |
| sqd.dev | no | no read by token/contract/wallet/agent in docs |
| umbrae.io | no | read exists but outside the card's question or own-product only |
| www.arcircle.app | no | docs do not mention a Robinhood Chain read |
| www.flyaiworld.com | no | read exists but outside the card's question or own-product only |
| 0xwills.com | no | no read by token/contract/wallet/agent in docs |
| 2aran.com | no | no read by token/contract/wallet/agent in docs |
| agentpay.tools | no | docs do not mention a Robinhood Chain read |
| dottieland.fun | no | read exists but outside the card's question or own-product only |
| gachawiki.info | no | no read by token/contract/wallet/agent in docs |
| hivemindos.app | no | no read by token/contract/wallet/agent in docs |
| insight-xi-two.vercel.app | no | docs do not mention a Robinhood Chain read |
| musebooktimes.com | no | docs do not mention a Robinhood Chain read |
| nlyra.xyz | no | no read by token/contract/wallet/agent in docs |
| obol.sh | no | no read by token/contract/wallet/agent in docs |
| openchainbench.com | no | no read by token/contract/wallet/agent in docs |
| opensea.io | no | no read by token/contract/wallet/agent in docs |
| parestocks.com | no | no read by token/contract/wallet/agent in docs |
| piptradedex.smartcodedbot.com | no | no read by token/contract/wallet/agent in docs |
| soulboard.fun | no | no read by token/contract/wallet/agent in docs |
| wayanwarrior.pro | no | no read by token/contract/wallet/agent in docs |
| www.canopyrh.com | no | risk card only for its own vaults |
| www.loudscene.com | no | no read by token/contract/wallet/agent in docs |
| www.perceptor.info | no | documented free, live 401: key required |
| www.pfwa.fun | no | no read by token/contract/wallet/agent in docs |
| aatos.dev | no | no read by token/contract/wallet/agent in docs |
| aethronllm.xyz | no | docs do not mention a Robinhood Chain read |
| app.theriver.markets | no | no read by token/contract/wallet/agent in docs |
| clef.finance | no | read exists but outside the card's question or own-product only |
| docs.gullylabs.xyz | no | no read by token/contract/wallet/agent in docs |
| hushagents.com | no | reads are x402 paid |
| keeperhub.com | no | docs do not mention a Robinhood Chain read |
| merrymen.dev | no | no read by token/contract/wallet/agent in docs |
| openzaps.vercel.app | no | no read by token/contract/wallet/agent in docs |
| shrift.xyz | no | read exists but outside the card's question or own-product only |
| trackdefi.app | no | no read by token/contract/wallet/agent in docs |
| usebrainchain.com | no | no read by token/contract/wallet/agent in docs |
| useheura.com | no | reads are x402 paid |
| www.projectvex.ai | no | no read by token/contract/wallet/agent in docs |
| abullycoin.com | no | read exists but outside the card's question or own-product only |
| agentcommunity.org | no | docs do not mention a Robinhood Chain read |
| agentvouch-indol.vercel.app | no | docs do not mention a Robinhood Chain read |
| app.ipor.io | no | no read by token/contract/wallet/agent in docs |
| app.liquidprotocol.org | no | docs do not mention a Robinhood Chain read |
| bloomlaunch.fun | no | live 530 (origin down) |
| casberi.app | no | no read by token/contract/wallet/agent in docs |
| chain-insights.ai | no | no read by token/contract/wallet/agent in docs |
| claus.si | no | no read by token/contract/wallet/agent in docs |
| covenantx402.com | no | no read by token/contract/wallet/agent in docs |
| docs.blockrazor.io | no | no read by token/contract/wallet/agent in docs |
| docs.turnkey.com | no | docs do not mention a Robinhood Chain read |
| envolvr.xyz | no | reads are x402 paid |
| gage.cash | no | no read by token/contract/wallet/agent in docs |
| hoodflow.app | no | no read by token/contract/wallet/agent in docs |
| hoodlock.tech | no | no read by token/contract/wallet/agent in docs |
| hoodrunner.net | no | no read by token/contract/wallet/agent in docs |
| matt.obol.sh | no | no read by token/contract/wallet/agent in docs |
| money2069.org | no | no read by token/contract/wallet/agent in docs |
| neuropolypse.ai | no | no read by token/contract/wallet/agent in docs |
| openfair.app | no | no read by token/contract/wallet/agent in docs |
| paydprotocol.eth.limo | no | no read by token/contract/wallet/agent in docs |
| peekmarquee.live | no | no read by token/contract/wallet/agent in docs |
| pharos.watch | no | docs do not mention a Robinhood Chain read |
| pons-robinhood-trade.apilabph.workers.dev | no | trading API, not context |
| prism402.com | no | reads are x402 paid |
| quotum.org | no | no read by token/contract/wallet/agent in docs |
| thinkr.sh | no | no read by token/contract/wallet/agent in docs |
| usenoren.xyz | no | no read by token/contract/wallet/agent in docs |
| www.hiss.finance | no | no read by token/contract/wallet/agent in docs |
| www.pangea.trade | no | no read by token/contract/wallet/agent in docs |
| www.privacyhood.app | no | no read by token/contract/wallet/agent in docs |
| www.topazdex.com | no | read exists but outside the card's question or own-product only |
| agraris.xyz | no | no read by token/contract/wallet/agent in docs |
| apex.numetal.xyz | no | docs do not mention a Robinhood Chain read |
| app.mellow.finance | no | docs do not mention a Robinhood Chain read |
| assetfare.dev | no | docs do not mention a Robinhood Chain read |
| axon-agents.com | no | no read by token/contract/wallet/agent in docs |
| blackpool.cash | no | no read by token/contract/wallet/agent in docs |
| bucket.markets | no | reads are x402 paid |
| catch.exchange | no | no read by token/contract/wallet/agent in docs |
| cryptops.ai | no | docs do not mention a Robinhood Chain read |
| custody.tokdou.com | no | no read by token/contract/wallet/agent in docs |
| digitaldon.net | no | docs do not mention a Robinhood Chain read |
| ducattreasury.com | no | no read by token/contract/wallet/agent in docs |
| gemwallet.com | no | no read by token/contract/wallet/agent in docs |
| gitstock.io | no | no read by token/contract/wallet/agent in docs |
| kakudo.xyz | no | no read by token/contract/wallet/agent in docs |
| kicker.markets | no | no read by token/contract/wallet/agent in docs |
| kosmoprotocol.com | no | no read by token/contract/wallet/agent in docs |
| kyraagent.xyz | no | no read by token/contract/wallet/agent in docs |
| manda-dun.vercel.app | no | no read by token/contract/wallet/agent in docs |
| monvera.best | no | no read by token/contract/wallet/agent in docs |
| olanas.xyz | no | no read by token/contract/wallet/agent in docs |
| opencatz.xyz | no | no read by token/contract/wallet/agent in docs |
| orbio.so | no | no read by token/contract/wallet/agent in docs |
| paradox.codes | no | read exists but outside the card's question or own-product only |
| pintara.cloud | no | no read by token/contract/wallet/agent in docs |
| piprail.com | no | docs do not mention a Robinhood Chain read |
| qurve.fun | no | no read by token/contract/wallet/agent in docs |
| scrooge.exchange | no | rug scan paid x402 |
| sendrh.com | no | no read by token/contract/wallet/agent in docs |
| sherwood.cash | no | no read by token/contract/wallet/agent in docs |
| spiritcards.fun | no | no read by token/contract/wallet/agent in docs |
| stockkit.dev | no | live 404 |
| supermission.fun | no | no read by token/contract/wallet/agent in docs |
| teller.org | no | no read by token/contract/wallet/agent in docs |
| trion.market | no | no read by token/contract/wallet/agent in docs |
| vellum.linxule.com | no | docs do not mention a Robinhood Chain read |
| vergesnowy.com | no | no read by token/contract/wallet/agent in docs |
| vexi-protocol.ai | no | no read by token/contract/wallet/agent in docs |
| www.antera.sbs | no | docs do not mention a Robinhood Chain read |
| www.brdygpt.com | no | read exists but outside the card's question or own-product only |
| www.fables.fi | no | no read by token/contract/wallet/agent in docs |
| www.gazz.fun | no | no read by token/contract/wallet/agent in docs |
| www.infernoai.live | no | no read by token/contract/wallet/agent in docs |
| www.orusagent.xyz | no | no read by token/contract/wallet/agent in docs |
| www.sharpe.ac | no | read exists but outside the card's question or own-product only |
| www.sleuthintel.io | no | docs do not mention a Robinhood Chain read |
| www.suwappu.bot | no | docs do not mention a Robinhood Chain read |
| www.usesidelot.com | no | no read by token/contract/wallet/agent in docs |
| www.veilpools.tech | no | no read by token/contract/wallet/agent in docs |
| www.wall3.ai | no | no read by token/contract/wallet/agent in docs |
| actamarkets.io | no | no read by token/contract/wallet/agent in docs |
| agents.firmbrain.ai | no | no read by token/contract/wallet/agent in docs |
| aibusiness.fun | no | no read by token/contract/wallet/agent in docs |
| apogeemcpdigital.vercel.app | no | no read by token/contract/wallet/agent in docs |
| app.odyssey.finance | no | docs do not mention a Robinhood Chain read |
| arcadia.finance | no | no read by token/contract/wallet/agent in docs |
| arcus.xyz | no | no read by token/contract/wallet/agent in docs |
| clawbank.co | no | no read by token/contract/wallet/agent in docs |
| dotspad.si | no | docs do not mention a Robinhood Chain read |
| exviv.com | no | docs do not mention a Robinhood Chain read |
| flipper.family | no | no read by token/contract/wallet/agent in docs |
| frong.ink | no | reads are x402 paid |
| getlanista.xyz | no | no read by token/contract/wallet/agent in docs |
| krystal.app | no | no read by token/contract/wallet/agent in docs |
| musegram.lol | no | no read by token/contract/wallet/agent in docs |
| oathwallet.org | no | docs do not mention a Robinhood Chain read |
| orbio.bot | no | no read by token/contract/wallet/agent in docs |
| orbio.chat | no | no read by token/contract/wallet/agent in docs |
| orbio.locker | no | no read by token/contract/wallet/agent in docs |
| orbio.zone | no | no read by token/contract/wallet/agent in docs |
| playbiscotti.com | no | no read by token/contract/wallet/agent in docs |
| ponlink.cash | no | no read by token/contract/wallet/agent in docs |
| priv.frontiermarkets.ai | no | no read by token/contract/wallet/agent in docs |
| remix.gg | no | docs do not mention a Robinhood Chain read |
| shipped.bond | no | no read by token/contract/wallet/agent in docs |
| spiralstake.xyz | no | no read by token/contract/wallet/agent in docs |
| textilecredit.com | no | docs do not mention a Robinhood Chain read |
| tidepool.ag | no | no read by token/contract/wallet/agent in docs |
| upcoins.xyz | no | reads are x402 paid |
| verusidentity.co | no | no read by token/contract/wallet/agent in docs |
| www.cryptoparadise.net | no | no read by token/contract/wallet/agent in docs |
| www.gondi.xyz | no | no read by token/contract/wallet/agent in docs |
| www.hoodbuybutton.com | no | read exists but outside the card's question or own-product only |
| www.monitorsituation.xyz | no | docs do not mention a Robinhood Chain read |
| www.ponsfamily.com | no | read exists but outside the card's question or own-product only |
| www.repeonrobinhood.co | no | no read by token/contract/wallet/agent in docs |
| www.tnega.app | no | docs do not mention a Robinhood Chain read |
| xagt.ai | no | docs do not mention a Robinhood Chain read |
| accrual.tools | no | docs do not mention a Robinhood Chain read |
| adexto.xyz | no | docs do not mention a Robinhood Chain read |
| agenttuck.dev | no | no read by token/contract/wallet/agent in docs |
| alfaclub.app | no | no read by token/contract/wallet/agent in docs |
| algola.ai | no | docs do not mention a Robinhood Chain read |
| arcads.fun | no | docs do not mention a Robinhood Chain read |
| atlas.redline.support | no | docs do not mention a Robinhood Chain read |
| automicvault.xyz | no | docs do not mention a Robinhood Chain read |
| autosubmit.to | no | no read by token/contract/wallet/agent in docs |
| backed-by-fans.vercel.app | no | no read by token/contract/wallet/agent in docs |
| blink5555.vercel.app | no | no read by token/contract/wallet/agent in docs |
| catalogue.tribulnation.com | no | docs do not mention a Robinhood Chain read |
| darkwoods.ai | no | no read by token/contract/wallet/agent in docs |
| defenseoftheagents.com | no | docs do not mention a Robinhood Chain read |
| dexter.cash | no | docs do not mention a Robinhood Chain read |
| diceprotocol.world | no | no read by token/contract/wallet/agent in docs |
| doxxedcrypto.digital | no | docs do not mention a Robinhood Chain read |
| dripswap.tech | no | no read by token/contract/wallet/agent in docs |
| earnonhood.com | no | no read by token/contract/wallet/agent in docs |
| facilitator.acedata.cloud | no | docs do not mention a Robinhood Chain read |
| factoragents.fun | no | MCP actions, no public read |
| farmgun.fun | no | no read by token/contract/wallet/agent in docs |
| funi.art | no | no read by token/contract/wallet/agent in docs |
| gitlawb.com | no | docs do not mention a Robinhood Chain read |
| gloam.trade | no | MCP actions, no public read |
| goo.exchange | no | no read by token/contract/wallet/agent in docs |
| greenlit.fun | no | no read by token/contract/wallet/agent in docs |
| kaji-robinhood.vercel.app | no | no read by token/contract/wallet/agent in docs |
| knightcore.us | no | no read by token/contract/wallet/agent in docs |
| lemon.fun | no | no read by token/contract/wallet/agent in docs |
| letronna.ai | no | docs do not mention a Robinhood Chain read |
| lfg.cooking | no | no read by token/contract/wallet/agent in docs |
| nautilo.ai | no | docs do not mention a Robinhood Chain read |
| omnilog.xyz | no | docs do not mention a Robinhood Chain read |
| onagi.si | no | no read by token/contract/wallet/agent in docs |
| orbioagents.com | no | no read by token/contract/wallet/agent in docs |
| orylia.ai | no | docs do not mention a Robinhood Chain read |
| pangolin.net | no | docs do not mention a Robinhood Chain read |
| party.studio | no | no read by token/contract/wallet/agent in docs |
| paytobearer.xyz | no | no read by token/contract/wallet/agent in docs |
| ponchobot.com | no | no read by token/contract/wallet/agent in docs |
| privatedao.org | no | docs do not mention a Robinhood Chain read |
| qian.ag | no | no read by token/contract/wallet/agent in docs |
| quietwinning.xyz | no | no read by token/contract/wallet/agent in docs |
| quiver.foundation | no | no read by token/contract/wallet/agent in docs |
| shuntdesk.com | no | docs do not mention a Robinhood Chain read |
| socratus.locker | no | no read by token/contract/wallet/agent in docs |
| solanamobile.com | no | docs do not mention a Robinhood Chain read |
| solonlend.xyz | no | no read by token/contract/wallet/agent in docs |
| suno.com | no | docs do not mention a Robinhood Chain read |
| surplusllm.com | no | no read by token/contract/wallet/agent in docs |
| tappy.site | no | no read by token/contract/wallet/agent in docs |
| tetsucorp.si | no | no read by token/contract/wallet/agent in docs |
| trenches.sh | no | no read by token/contract/wallet/agent in docs |
| tryjobsai.com | no | docs do not mention a Robinhood Chain read |
| ulys.ai | no | no read by token/contract/wallet/agent in docs |
| useorbix.app | no | no read by token/contract/wallet/agent in docs |
| vantis.sh | no | no read by token/contract/wallet/agent in docs |
| vercel.com | no | docs do not mention a Robinhood Chain read |
| vool.dev | no | docs do not mention a Robinhood Chain read |
| wafermap.xyz | no | MCP actions, no public read |
| wearesardines.com | no | no read by token/contract/wallet/agent in docs |
| www.agent-layer.tech | no | docs do not mention a Robinhood Chain read |
| www.blad.trade | no | no read by token/contract/wallet/agent in docs |
| www.bleeep.xyz | no | no read by token/contract/wallet/agent in docs |
| www.codync.dev | no | docs do not mention a Robinhood Chain read |
| www.grift.world | no | docs do not mention a Robinhood Chain read |
| www.metric.xyz | no | no read by token/contract/wallet/agent in docs |
| www.phrenmind.xyz | no | no read by token/contract/wallet/agent in docs |
| www.rwally.com | no | docs do not mention a Robinhood Chain read |
| www.stonkbrokers.cash | no | no read by token/contract/wallet/agent in docs |
| www.stonkdrop.xyz | no | no read by token/contract/wallet/agent in docs |
| www.wolfsmile.org | no | no read by token/contract/wallet/agent in docs |
| agentfirst.games | no | docs do not mention a Robinhood Chain read |
| agents.clawpump.tech | no | docs do not mention a Robinhood Chain read |
| ample.money | no | docs do not mention a Robinhood Chain read |
| aomi.dev | no | docs do not mention a Robinhood Chain read |
| app.tango.fun | no | docs do not mention a Robinhood Chain read |
| clanker.gitbook.io | no | docs do not mention a Robinhood Chain read |
| docs.abx.io | no | docs do not mention a Robinhood Chain read |
| docs.splits.org | no | docs do not mention a Robinhood Chain read |
| ekubo.org | no | docs do not mention a Robinhood Chain read |
| emdash.com | no | docs do not mention a Robinhood Chain read |
| extraordinary.com | no | docs do not mention a Robinhood Chain read |
| fastbridge.availproject.org | no | docs do not mention a Robinhood Chain read |
| kaskad.app | no | docs do not mention a Robinhood Chain read |
| lagoon.finance | no | docs do not mention a Robinhood Chain read |
| lendwise.fi | no | docs do not mention a Robinhood Chain read |
| musefm.lol | no | docs do not mention a Robinhood Chain read |
| obol.org | no | docs do not mention a Robinhood Chain read |
| olas.network | no | docs do not mention a Robinhood Chain read |
| omenagent.com | no | docs do not mention a Robinhood Chain read |
| orbiteditorai.com | no | docs do not mention a Robinhood Chain read |
| orkidlabs.xyz | no | docs do not mention a Robinhood Chain read |
| own.money | no | docs do not mention a Robinhood Chain read |
| poidh.xyz | no | docs do not mention a Robinhood Chain read |
| polymarket.com | no | docs do not mention a Robinhood Chain read |
| sdk.docs.almanak.co | no | docs do not mention a Robinhood Chain read |
| sip-website-oficial.vercel.app | no | docs do not mention a Robinhood Chain read |
| strato.nexus | no | docs do not mention a Robinhood Chain read |
| tegridyfarms.vercel.app | no | docs do not mention a Robinhood Chain read |
| tryharbor.ai | no | docs do not mention a Robinhood Chain read |
| www.bliplite.com | no | docs do not mention a Robinhood Chain read |
| www.peaq.xyz | no | docs do not mention a Robinhood Chain read |
| www.switchagents.ai | no | docs do not mention a Robinhood Chain read |
| 1inch.com | no | docs do not mention a Robinhood Chain read |
| 402compute.xyz | no | docs do not mention a Robinhood Chain read |
| aquire.cc | no | docs do not mention a Robinhood Chain read |
| ashenthrone.com | no | docs do not mention a Robinhood Chain read |
| birdsarentreal.com | no | docs do not mention a Robinhood Chain read |
| bittensor.com | no | docs do not mention a Robinhood Chain read |
| bv7x.ai | no | docs do not mention a Robinhood Chain read |
| canvasui.dev | no | docs do not mention a Robinhood Chain read |
| chain.link | no | docs do not mention a Robinhood Chain read |
| clausagent.org | no | docs do not mention a Robinhood Chain read |
| clawn.ch | no | docs do not mention a Robinhood Chain read |
| cookmymeme.fun | no | docs do not mention a Robinhood Chain read |
| cube.computer | no | docs do not mention a Robinhood Chain read |
| dazzel.life | no | docs do not mention a Robinhood Chain read |
| dlmmking.com | no | docs do not mention a Robinhood Chain read |
| docingest.com | no | docs do not mention a Robinhood Chain read |
| docs.train.tech | no | docs do not mention a Robinhood Chain read |
| dotsbook.io | no | docs do not mention a Robinhood Chain read |
| emra.ai | no | docs do not mention a Robinhood Chain read |
| enginesofcreation.xyz | no | docs do not mention a Robinhood Chain read |
| graphitti-five.vercel.app | no | docs do not mention a Robinhood Chain read |
| grokie.fun | no | docs do not mention a Robinhood Chain read |
| hivemind.finance | no | docs do not mention a Robinhood Chain read |
| kantei.xyz | no | docs do not mention a Robinhood Chain read |
| kismet.art | no | docs do not mention a Robinhood Chain read |
| lootpad.tech | no | docs do not mention a Robinhood Chain read |
| luna9.space | no | docs do not mention a Robinhood Chain read |
| metrion.network | no | docs do not mention a Robinhood Chain read |
| numetal.xyz | no | docs do not mention a Robinhood Chain read |
| orbiobook.com | no | docs do not mention a Robinhood Chain read |
| ostaryn.com | no | docs do not mention a Robinhood Chain read |
| panoptic.xyz | no | docs do not mention a Robinhood Chain read |
| paybox.sh | no | docs do not mention a Robinhood Chain read |
| plaintext.numetal.xyz | no | docs do not mention a Robinhood Chain read |
| project24387.websitepublisher.ai | no | docs do not mention a Robinhood Chain read |
| sentro.trade | no | docs do not mention a Robinhood Chain read |
| sighttrue.com | no | docs do not mention a Robinhood Chain read |
| societyagent.fun | no | docs do not mention a Robinhood Chain read |
| stonkcat.com | no | docs do not mention a Robinhood Chain read |
| straion.com | no | docs do not mention a Robinhood Chain read |
| swarmengine.tech | no | docs do not mention a Robinhood Chain read |
| tacklehooks.xyz | no | docs do not mention a Robinhood Chain read |
| titre.tech | no | docs do not mention a Robinhood Chain read |
| trench-mcp.mytodofloopi.workers.dev | no | docs do not mention a Robinhood Chain read |
| twinmark.xyz | no | docs do not mention a Robinhood Chain read |
| vobot.fun | no | docs do not mention a Robinhood Chain read |
| wajo.ai | no | docs do not mention a Robinhood Chain read |
| walterwrites.ai | no | docs do not mention a Robinhood Chain read |
| warden.sentry.dev | no | docs do not mention a Robinhood Chain read |
| wastedtommie.com | no | docs do not mention a Robinhood Chain read |
| www.filmlofoten.com | no | docs do not mention a Robinhood Chain read |
| www.gate.com | no | docs do not mention a Robinhood Chain read |
| www.glazecorp.io | no | docs do not mention a Robinhood Chain read |
| www.shuttle.dev | no | docs do not mention a Robinhood Chain read |
| www.thecatwifmask.com | no | docs do not mention a Robinhood Chain read |
| www.yeetr.fun | no | docs do not mention a Robinhood Chain read |
| zkagi.ai | no | docs do not mention a Robinhood Chain read |
| aero.xyz | no | docs do not mention a Robinhood Chain read |
| app.blackboard.fi | no | docs do not mention a Robinhood Chain read |
| app.kash.bot | no | docs do not mention a Robinhood Chain read |
| app.morpho.org | no | docs do not mention a Robinhood Chain read |
| arkhampad.com | no | docs do not mention a Robinhood Chain read |
| arrakis.finance | no | docs do not mention a Robinhood Chain read |
| atum.xyz | no | docs do not mention a Robinhood Chain read |
| auditchain.com | no | docs do not mention a Robinhood Chain read |
| axol.io | no | docs do not mention a Robinhood Chain read |
| backpack.exchange | no | docs do not mention a Robinhood Chain read |
| berbs.si | no | docs do not mention a Robinhood Chain read |
| beta.walletbeat.eth.limo | no | docs do not mention a Robinhood Chain read |
| blofin.com | no | docs do not mention a Robinhood Chain read |
| btcnvda.com | no | docs do not mention a Robinhood Chain read |
| buidlguidl.com | no | docs do not mention a Robinhood Chain read |
| capa.sh | no | docs do not mention a Robinhood Chain read |
| cheapcoin.fun | no | docs do not mention a Robinhood Chain read |
| clankout.com | no | docs do not mention a Robinhood Chain read |
| cores.rent | no | docs do not mention a Robinhood Chain read |
| credi.fi | no | docs do not mention a Robinhood Chain read |
| dead.so | no | docs do not mention a Robinhood Chain read |
| decart.ai | no | docs do not mention a Robinhood Chain read |
| digit.surf | no | docs do not mention a Robinhood Chain read |
| docs.znsconnect.io | no | docs do not mention a Robinhood Chain read |
| edel.finance | no | docs do not mention a Robinhood Chain read |
| f.xyz | no | docs do not mention a Robinhood Chain read |
| flock.io | no | docs do not mention a Robinhood Chain read |
| fwaah.com | no | docs do not mention a Robinhood Chain read |
| geniebuild.ai | no | docs do not mention a Robinhood Chain read |
| geodesics.ai | no | docs do not mention a Robinhood Chain read |
| getdonut.ai | no | docs do not mention a Robinhood Chain read |
| hiero.ai | no | docs do not mention a Robinhood Chain read |
| hoppr.studio | no | docs do not mention a Robinhood Chain read |
| imd.fun | no | docs do not mention a Robinhood Chain read |
| imdcred.fun | no | docs do not mention a Robinhood Chain read |
| kleosresearch.xyz | no | docs do not mention a Robinhood Chain read |
| klio.tech | no | docs do not mention a Robinhood Chain read |
| knightintel.co | no | docs do not mention a Robinhood Chain read |
| korvex-chi.vercel.app | no | docs do not mention a Robinhood Chain read |
| lightberry.com | no | docs do not mention a Robinhood Chain read |
| manyways.dev | no | docs do not mention a Robinhood Chain read |
| musebook.me | no | docs do not mention a Robinhood Chain read |
| native.org | no | docs do not mention a Robinhood Chain read |
| onvanar.com | no | docs do not mention a Robinhood Chain read |
| openframe.dev | no | docs do not mention a Robinhood Chain read |
| openscout.app | no | docs do not mention a Robinhood Chain read |
| pendle.finance | no | docs do not mention a Robinhood Chain read |
| photon.codes | no | docs do not mention a Robinhood Chain read |
| physpace.dev | no | docs do not mention a Robinhood Chain read |
| potato.fun | no | docs do not mention a Robinhood Chain read |
| proxima.tools | no | docs do not mention a Robinhood Chain read |
| rambokitten.vip | no | docs do not mention a Robinhood Chain read |
| ramses.xyz | no | docs do not mention a Robinhood Chain read |
| reactive.network | no | docs do not mention a Robinhood Chain read |
| ryft.fun | no | docs do not mention a Robinhood Chain read |
| sadboy-1.gitbook.io | no | docs do not mention a Robinhood Chain read |
| scopehaven.dev | no | docs do not mention a Robinhood Chain read |
| scribble.network | no | docs do not mention a Robinhood Chain read |
| streme.fun | no | docs do not mention a Robinhood Chain read |
| stubly.org | no | docs do not mention a Robinhood Chain read |
| t3tris.finance | no | docs do not mention a Robinhood Chain read |
| tagfi.fun | no | docs do not mention a Robinhood Chain read |
| th3lilypad.com | no | docs do not mention a Robinhood Chain read |
| tryferm.com | no | docs do not mention a Robinhood Chain read |
| turaai.net | no | docs do not mention a Robinhood Chain read |
| txkit.dev | no | docs do not mention a Robinhood Chain read |
| uncx.network | no | docs do not mention a Robinhood Chain read |
| uphive.xyz | no | docs do not mention a Robinhood Chain read |
| vendo.run | no | docs do not mention a Robinhood Chain read |
| wisp.network | no | docs do not mention a Robinhood Chain read |
| www.base.org | no | docs do not mention a Robinhood Chain read |
| www.based.bid | no | docs do not mention a Robinhood Chain read |
| www.bitget.com | no | docs do not mention a Robinhood Chain read |
| www.bitunix.com | no | docs do not mention a Robinhood Chain read |
| www.blackhookfinance.com | no | docs do not mention a Robinhood Chain read |
| www.elfa.ai | no | docs do not mention a Robinhood Chain read |
| www.neutral.trade | no | docs do not mention a Robinhood Chain read |
| www.pixr.fi | no | docs do not mention a Robinhood Chain read |
| www.ramses.xyz | no | docs do not mention a Robinhood Chain read |
| www.realm.trade | no | docs do not mention a Robinhood Chain read |
| www.steakhouse.financial | no | docs do not mention a Robinhood Chain read |
| www.superfluidwallet.com | no | docs do not mention a Robinhood Chain read |
| www.useboardwalk.com | no | docs do not mention a Robinhood Chain read |
| xrprobinhood.com | no | docs do not mention a Robinhood Chain read |
| yagacalls.com | no | docs do not mention a Robinhood Chain read |
