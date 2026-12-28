# Project log

## Weekly US evidence batch, 28 December 2026

- ISO week 53: Visa and AMD only, zero targeted searches and six official-document attempts (five accessible, one inaccessible). No UK, proxy-voting, turnover, design or scoring changes.
- Visa's 9 December proxy confirms the current CEO and Chair, reconfirms the CEO's 1 February 2023 start, and announces McInerney's conditional Chair appointment at the 26 January 2027 AGM. Saved this as pending future evidence, not a completed appointment. The historical Chair-date PDF was inaccessible; the pair's active review date remains unchanged.
- AMD's current biography and appointment announcements substantively reconfirm Su as CEO from 8 October 2014 and Chair from 14 February 2022. Reviewed the new Item 5.02: President/CTO and other executive changes, not either tracked role. Retained the full 28 December review in pendingReview because the repository test evaluates evidence dates against the saved catalog's 25 December date. No review was backdated and no discovery timestamp was fabricated; active dates and conservative review-required flags are unchanged.
- Validation: all 19 US tests, both US builders and the production build passed. Only Visa and AMD evidence inputs changed; all published role facts and evidence review dates remain unchanged. The ten-series US market rebuild completed through the required existing command. No additional research, filing-catalog refresh or deployment polling was performed.

## Leadership recheck and freshness check, 23 December 2026

- Rechecked every FTSE 100 CEO and Chair. Corrected 12 wrong names: the CEOs of Babcock and Weir, and the Chairs of Aberdeen, BP, Centrica, Computacenter, F&C, Imperial Brands, Investec, JD Sports, Rentokil Initial and Whitbread.
- Corrected or sharpened start dates for people already recorded correctly, added eight open handovers, and recorded completed ones.
- Added guidance cuts at JD Sports (20 August and 19 November) and Smith+Nephew (4 November). The monitor had missed the last one.
- Cleared the 128-item review queue: five promoted, 123 dismissed with reasons. Narrowed the monitor so the same false matches do not return.
- Not reconfirmed: the Chairs of Lion Finance, Smiths Group and Smith+Nephew, and both roles at Spirax. The freshness check keeps these flagged.
- Froze the calibration cohort in its own file, and kept the price history it needs when a new leader is recorded.

## Weekly UK evidence batch, 21 December 2026

- ISO week 52: British Land and Barratt Redrow only, four official source documents and no targeted searches. The apparent past-due successor cases were already correctly archived via completedAt; no additional handover was inferred or reopened.
- Substantively rechecked both current roles at British Land against its Board page, CEO start-date confirmation and Chair appointment announcement: Joanne (Jo) McNamara, CEO from 14 September 2026, and William Rucker, Chair from 9 July 2024. Rechecked Barratt Redrow's current Board profiles: Dean Banks, CEO from September 2026, and Caroline Silver, Chair from July 2023. Both Barratt appointment dates retain month precision, not invented exact days.
- Publication blocked: npm run data:leadership fetched a changed public roster (AMC entering, IGG leaving), then calibration stopped with KeyError: 'AMC' because it assumes every current constituent has curated leadership evidence. This roster change is only a detected public-source candidate, not an independently verified index change. Fixing roster/calibration handling or researching a third company is outside the bounded batch.
- The proposed four role verification-date renewals and two completed-case verification renewals remain unpublished. Restored only this run's evidence and partial generated outputs to their original contents; this dated log retains the substantive checks for a later safe publication. Original process details, completed dates, outgoing roles, global cutoff, calibration, price observations and download timestamps remain unchanged. No queue entries were assessed or changed, and no market download or all-company monitor was run.
- Validation: all 14 UK regression tests and the production build passed on the restored datasets; the leadership data build failed as described above. Only this log is committed; no failed or partial dataset is published. A separate roster/calibration compatibility fix is needed before the next safe UK refresh.

## Weekly US evidence batch, 14 December 2026

- ISO week 51: NVIDIA and AMD only; zero targeted searches and six official documents. NVIDIA's current management page and reinstatement 8-K reconfirm Huang as CEO from 22 November; the issuer release confirms Jones remains Chair. The new 9 December 8-K is compensation-related, not a further appointment. AMD's current biography confirms Su holds both roles; its new 8-K concerns President/CTO Papermaster and Norrod's planned retirement, not a CEO/Chair change.
- Released NVIDIA's previously quarantined, substantive 30 November review: the saved catalog now dates to 12 December and no longer rejects that genuine earlier review. Preserved 30 November as reviewedAt, separately recorded today's partial review attempt, retained Kress's completed interim period, and restarted Huang's tenure rather than merging founder service. Subsequent filings still leave both NVIDIA roles review-required. No timestamp or test was fabricated or bypassed.
- AMD remains pending with its original review date: current names are confirmed, but neither historical appointment document was reread within the cap. NVIDIA's original Chair appointment document also awaits a fresh reread before another complete review. No further sources or companies researched. No UK, scoring, design, proxy-voting or turnover changes.
- Validation: all 19 US tests, both US builders and the production build passed. Only NVIDIA and AMD evidence inputs changed; generated US outputs retain conservative review-required flags. No discovery timestamp was changed and no deployment polling was performed.

## Weekly UK evidence batch, 8 December 2026

- Reviewed Kingfisher and JD Sports only, using two targeted searches and six official documents. Rechecked Thierry Garnier's current Kingfisher CEO role (September 2019, month precision) and Claudia Arney's Chair role (20 June 2024); the existing leadership page's November 2018 date is Board membership, not her Chair start.
- Promoted Kingfisher's official CEO-designate biography: Sebastian Gundel is scheduled to start on 1 February 2027, not already in office. Updated the existing resignation process with the named successor and a separate successorSourceUrl; preserved its original process date/source to avoid introducing later evidence into the frozen audit.
- JD's official appointment announcement and current Board confirm Peter Agnefjall became Chair on 1 September 2026. Promotion is pending: archiving the case fails the incumbent-at-announcement check because its existing April process date predates Shapland's recorded July interim start. Changing that historical date would change frozen audit eligibility. Proposed Chair evidence and outgoing interim dates are retained in pendingReview; no failed change is published. The 26 November candidate concerns SID/workforce responsibilities and was dismissed rather than treated as a CEO/Chair appointment.
- JD's CEO identity was reconfirmed, but the historical September 2022 start date was not independently reread within the document cap; its verification date remains unchanged. No cohort-wide cutoff advancement, design changes, scoring changes, bulk market downloads or all-company monitor run.
- Final safe checks passed: all 14 UK regressions, leadership/calibration/profile rebuild and validation, and production build. Frozen calibration method, summary, outcomes and comparisons are byte-equivalent as data objects; the complete cached market dataset and original price-download date are unchanged. Only Kingfisher's verified current roles and sourced named-successor update are promoted; JD's attempted correction remains pending.

## Weekly US evidence batch, 30 November 2026

- Reviewed NVIDIA and Visa only (two targeted searches and six official documents). NVIDIA's 22 November SEC filing reinstates Jensen (Jen-Hsun) Huang as President/CEO; its 23 November issuer release confirms Harvey C. Jones remains Chair. Both current roles were substantively checked. The proposed CEO tenure restarts on 22 November rather than merging prior founder service; Kress's 11-22 November interim period and Jones's 11 November Chair start are recorded with the pending evidence.
- Visa remains pending: the new Item 5.02 filing is a CEO performance-option award, not an appointment. The current Board URL exposed no director biographies, preventing a complete CEO/Chair effective-date and current-Chair recheck within the document budget. Recorded the attempt and retained the original review date; a filing download alone did not renew verification.
- Publication blocker: the repository-evidence regression test evaluates today's review against the saved filing catalog's 27 November date and rejects a 30 November review as future-dated. The genuine review was not backdated, the discovery timestamp was not fabricated, and the test was not bypassed or altered. NVIDIA's proposed role correction is retained in pendingReview, while its original active inputs/review date remain unchanged and the public status stays review-required. Visa also remains pending. A separate catalog/test-date reconciliation is needed before promotion.
- No design, scoring, UK, proxy-voting or turnover changes. The pending-only input is rebuilt and tested before publication; no further companies or sources are researched in this batch.
- Final pending-only checks passed: all 19 US regressions, both US builders and production build. Active role facts and review dates for all companies are unchanged; NVIDIA and Visa remain review-required. Only the two selected input records, generated US outputs and this log are published. The failed promotion was not published.

## Weekly UK evidence batch, 23 November 2026

- Reviewed Burberry and Babcock within the two-company budget (two targeted searches, four official documents). Burberry's current leadership page confirms William Jackson became Chair on 12 November 2026 and Joshua Schulman remains CEO, appointed 17 July 2024. Published both verification dates, retained Gerry Murphy's historical role, and closed the completed Chair succession without advancing the global cohort cutoff.
- Babcock is pending reconciliation, not newly verified: current official profiles identify Harry Holt as CEO and Ruth Cairnie as Chair, while the annual-report landing page gives Holt's start as 1 August 2026. This predates the frozen 15 August audit, which still labels Lockwood's succession active. Publishing it would change the frozen calibration cohort; the evidence and blocker are recorded in a pending editorial queue entry instead of silently rewriting the audit. Cairnie's current profile supports only July 2019, not the stored exact day.
- No changes to design, score weights, turnover or voting data; no bulk market or monitor run. Rebuild aligns Burberry's cached tenure boundaries and appointment profiles while preserving existing price observations and their download date.
- Checks passed: 14 UK regression tests, leadership/calibration/profile build and validation, and production build. All frozen calibration summaries, outcomes and comparisons are unchanged, as are every cached market observation and the original download timestamp. William Jackson's tenure is too recent for a two-observation monthly chart; no history is inferred.

## Bounded UK leadership maintenance, 22 November 2026

- Repaired the existing Monday review automation's moved-folder reference to `/Users/asafrubin/Developer/Castling`. The single job now alternates UK in even ISO weeks and US in odd weeks, preserving the total two-company, four-search, six-document and ten-minute limits rather than doubling token usage with another job.
- Reviewed British Land and Barratt Redrow's current CEO/Chair evidence. Promoted Joanne McNamara's confirmed 14 September appointment and Dean Banks's month-precision September appointment, and corrected Caroline Silver's Chair date to month-precision July 2023. The other 98 companies have not been relabelled as newly reviewed.
- Archived source-confirmed completed successions instead of leaving them live. Retained outgoing role records for the original historical audit and kept production weights unchanged.
- Added offline regression checks and a bounded leadership rebuild that aligns cached tenure-chart role references, preserves price observations/download timestamps, and refreshes appointment profiles.
- Reran the source monitor: 89 sources reachable, 11 unavailable, one new candidate. Monitoring alone did not promote any evidence. The manually reviewed British Land candidate was promoted; the new trading-update candidate remains pending.
- Remaining work: the UK announcement backlog and unavailable sources still need bounded editorial triage; UK/US evidence reviews now alternate weekly; further AGM source onboarding and quarterly turnover imports remain separate tasks. No design changes.

## Chess landing and shared About, 21 November 2026

- Added the original CEO Turnover Index chess photograph as a full-viewport landing page with three direct entrances. The landing page renders independently of dataset loading or failure.
- Replaced DashBoard/Overview navigation with Heatmap, Turnover Trends and Proxy Voting plus a small shared About control. The previous Overview wording is preserved, apart from the requested Heatmap rename. The About dialog occupies 75% of the desktop viewport and adapts on mobile.
- Kept legacy radar/dashboard links working through `/heatmap` redirects; `/overview` opens the About window. Native-dialog focus handling and Escape dismissal are retained.
- Removed the small turnover chess image and added a new-tab link to the original standalone site. Proxy Voting layout and data were not changed.
- Freshness check found the latest successful voting-source refresh on 20 November. The live dataset has 33 significant resolutions across 22 issuers, with a latest qualifying case dated 23 April 2026; reviewed issuer meetings extend to 14 July 2026. Only five post-register meetings are onboarded. Refreshing known sources is not comprehensive new-meeting discovery; broader 2026 issuer coverage remains the main data gap.

## CEO Turnover Index integration, 21 November 2026

- Added a native Turnover Trends view with the original project's 2019 Q1–2026 Q3 CSV snapshot, local world-map data and chess photograph. The source project is unchanged, including its separate deployment.
- Preserved 620 metric observations, 7,440 composition observations and 620 denominator rows, original attribution and source revision. CSV fingerprints support import reproducibility. Structural validation is not presented as independent publisher-level verification.
- Added index/industry scope, year/quarter controls, benchmark comparisons and six analysis views. KPIs describe the latest visible quarter; no-departure tenures and compositions remain not applicable. Unreported periods have explicit empty states.
- Reused the existing React/Recharts stack. No new package, API key or AI analysis route. The compact chess masthead preserves the single-screen desktop layout without restoring a cover-page scroll step. Name and favicon remain unchanged.
- Turnover data remains a labelled imported quarterly snapshot. The existing company-evidence jobs and bounded weekly review automation are unchanged.

## S&P 100 focus and bounded review, 21 November 2026

- Switched the active US universe to 100 distinct issuers from iShares OEF holdings, preserving the first ten companies' evidence and the highlighted/muted verification states. Alphabet share classes map to one CIK and canonical GOOGL ticker.
- The page says US leadership research is in progress and identifies S&P 100 as the first scope. Broader S&P 500 expansion is deferred. The duplicate top-level US research tab is removed; UK/US switching remains in DashBoard.
- Kept the weekday Python filing and price refresh. Added a local Codex weekly review capped at two companies, four targeted searches, six source documents and ten minutes. Changed evidence is prioritised; no automatic assertion that all leadership remains verified.
- Tesla's new 19/20 November proxy materials triggered the existing recheck guard. Prior appointment evidence remains visible, with nine companies currently passing the freshness rules. No new role research was undertaken in this scope change.
- Located the CEO Turnover Index source, CSV data and original chess banner locally. Integration, chess styling and naming remain a separate design step; that project was not modified.

## US leadership verification, 19 November 2026

- Published the first 10 reviewed CEO/Chair pairs with separate effective dates, current-role sources and evidence-review dates. The remaining 490 research issuers retain pending status.
- SEC evidence takes precedence for effective dates. NVIDIA's 11 November appointment dates precede its public announcement by one day. Its interim CEO status is retained. A recent Walmart director appointment does not imply a CEO change.
- Preserved month/year-only appointment precision, continuous Amazon Chair tenure and pre-listing market gaps. Added US tenure charts with an S&P 500 price benchmark and peer comparison.
- US map values are tenure years. US pressure scores remain uncalibrated and unpublished. Daily filing collection never advances a human review date.
- Added fail-closed identity/date/source checks, new-filing review flags, 30-day evidence expiry and independent overdue-discovery checks. Weekday workflow now rebuilds reviewed leadership and US prices.

## Assumptions

- V1 should privilege credibility and governance relevance over full FTSE 100 completeness.
- The cleanest free public starting point is the Investment Association Public Register because it already captures significant votes against management and links back to company results.
- A narrower but real dataset is better than claiming complete FTSE 100 coverage when free source quality varies by issuer.

## Data-source limitations

- The Public Register captures significant dissent and withdrawn resolutions, not the full universe of AGM resolutions.
- The Investment Association states that it stopped adding new resolutions or companies to the Public Register after the October 2025 policy change, so v1 is strongest as a historical tracker rather than a fully current monitoring product.
- Company names in the source use issuer formatting conventions, so FTSE 100 matching relies on a maintained alias file.
- Category tagging is rules-based and therefore suitable for an MVP, but not equivalent to a hand-reviewed governance taxonomy.
- Validation checks now cover duplicate records, missing company names, missing dates, and out-of-range percentage fields.
- Phase 2 now parses official HTML issuer announcement pages where available and a small set of issuer-specific AGM result PDFs where text extraction is clean enough to trust.
- A narrow PDF layer also parses linked follow-up statement PDFs where text extraction is reliable, but this is still not a general poll-result PDF parser.

## Tradeoffs made

- Chose a static React app with in-repo JSON over a database-backed app to keep local setup simple and recruiter-friendly.
- Chose a Python scraper over a browser-based ingestion flow because the source HTML is tabular and easier to parse reliably with a small script.
- Kept the UX focused on homepage, dashboard, and resolution detail rather than adding maps, accounts, or advanced export tools.
- Used a curated FTSE 100 company metadata file for the companies covered in v1 rather than trying to automate constituent classification from unstable free sources.
- For Phase 2, used issuer-linked HTML announcement pages as the second source layer before adding narrowly scoped PDF result parsing for a few high-value issuers.
- Kept PDF parsing issuer-specific rather than generic, so the pipeline can verify more real cases without pretending to solve every AGM result format at once.

## Blockers and pivots

- If the Public Register structure changes, the next-best realistic source remains direct company AGM poll result announcements or FCA/LSEG-hosted meeting result pages.
- The current issuer-announcement layer works best on HTML tables. PDF result coverage is improving, but still depends on issuer-specific parsing rules.
- The current PDF layer is intentionally narrow and should next be extended issuer-by-issuer rather than generalized all at once.
- If future public coverage is needed beyond the discontinued register window, the next evolution should be:
  1. maintain a small issuer source-config file
  2. expand HTML parsing coverage
  3. add PDF parsing only for high-value issuers where HTML is unavailable

## Leadership Pressure Radar v0.1

### Assumptions

- The first leadership release should prioritise transparent evidence over nominal FTSE 100 score coverage.
- A leadership pressure score is useful as a research queue, but must not be described as a probability of departure.
- CEO and Chair tenure require different governance framing because the CEO role has no formal UK tenure limit while the Code gives a nine-year reference point for Chair independence and succession.

### Coverage decision

- The interface carries a 100-company public constituent snapshot.
- Twenty-five companies are rated from official issuer leadership sources.
- The remaining 75 companies are explicitly marked `Unrated` rather than receiving inferred leaders, dates, or scores.

### Data-quality decision

- Shareholder proposals and shareholder-requisitioned resolutions are excluded from the leadership radar's dissent uplift.
- This avoids misclassifying votes against a shareholder proposal as opposition to management when the board recommended voting against it.
- Missing dissent in the narrow tracker window is not presented as evidence of zero dissent.

### Deferred signals

- Profit warnings, share-price stress, activism, controversies, and general news are deferred until each signal has a stable definition, primary source, lookback window, and validation rule.

## Leadership Pressure Radar cohort expansion

### Coverage decision

- Expanded the source-verified cohort from 8 to 25 current FTSE 100 constituents.
- Selected companies against the current public constituent snapshot rather than retaining former constituents simply because they appear in the Proxy Voting dataset.
- Retained 75 companies as explicitly `Unrated`; no leadership identities or dates were inferred.

### Evidence decision

- Verified both CEO and Chair incumbents and role-start dates from official issuer announcements, board profiles, AGM materials, or annual reports.
- Used 6 August 2026 as a fixed evidence cutoff and incorporated recent successions at HSBC, BP, Convatec, Rentokil Initial, Melrose Industries, and National Grid.
- Kept Kingfisher's announced CEO transition tied to the incumbent who remained in office at the evidence cutoff.

### Methodology decision

- Left methodology `v0.1` and all score weights unchanged so the expanded cohort is comparable with the first release.

## Profit-warning evidence overlay v0.2

### Scope decision

- Added a 36-month source-backed overlay for explicit full-year guidance cuts and quantified material prospective profit impacts.
- Included three high-confidence official issuer events: Rentokil Initial, Marks & Spencer, and Kingfisher.
- Excluded ambiguous trading commentary, routine earnings misses, and operating-metric revisions without a clear profit implication.

### Score decision

- Kept the pressure-score weights unchanged until the same warning research protocol covers the full verified cohort.
- Added visible warning markers and source-linked evidence without treating uncaptured events as evidence of absence.

### Refresh decision

- The weekly build now validates and republishes the curated warning file automatically.
- New-event discovery remains editorially verified; automated issuer monitoring should create a review queue rather than publishing matches directly.

### Presentation roadmap

- Add small issuer-approved company logos to heatmap tiles and the selected-company rail after the analytical layers stabilise.
- Logos will use a text fallback and will never affect scoring.

## Official issuer announcement monitor

### Automation decision

- Added a weekly review-first monitor for all 25 companies in the verified leadership cohort.
- New earnings-related links are written to an editorial queue and never published as profit-warning evidence automatically.
- The first baseline recorded 15 reachable issuer pages, seven active monitor sources, and ten unavailable sources.

### Integrity decision

- Source health distinguishes active pages, reachable pages with no monitorable matches, and unavailable pages.
- A newly reachable source establishes a baseline before generating candidates, preventing a full historic archive from flooding the queue.
- The monitor validates exact cohort alignment, unique candidate IDs, HTTPS source URLs, and review statuses.

## Evidence audit and active succession overlay v0.3

### Warning audit decision

- Applied one explicit 36-month review protocol to all 25 companies in the source-verified cohort.
- Captured four qualifying official issuer events: Marks & Spencer, Computacenter, Rentokil Initial, and Kingfisher.
- Recorded a source and review outcome for every company, including transparent exclusions for operating-metric, production, cost, and segment-level changes that did not meet the Group earnings definition.
- Kept warnings outside the score pending calibration and outcome testing; complete review coverage does not by itself justify a weighting.

### Succession decision

- Reviewed the same 25-company cohort for official active CEO and Chair succession announcements.
- Captured Kingfisher's active CEO search and linked the official directorate-change announcement.
- Excluded informal speculation, generic succession-planning language, completed appointments, and governance-relevant tenure extensions where no active process was announced.
- Added exact-cohort, incumbent, role, status, date, and source validation while leaving the pressure score unchanged.

### Monitor improvement

- Repointed six issuer configurations to more stable official results or announcement hubs.
- Increased active monitor coverage from seven to 11 sources; 15 remain reachable and ten unavailable to the automated fetcher.
- Re-established the monitor baseline without creating retrospective review noise.

## Leadership cohort and succession monitor v0.4

### Coverage decision

- Expanded the source-verified CEO and Chair cohort from 25 to 50 current FTSE 100 constituents.
- Selected the additional companies for sector breadth and accessible official appointment evidence; the remaining 50 stay visibly unrated.
- Preserved every existing score weight and calculation rule, so the release changes evidence coverage rather than methodology economics.
- Kept the completed warning-history audit explicitly at 25 companies instead of implying that leadership verification also completed profit-warning research.

### Live succession decision

- Reviewed all 50 rated companies for active official CEO and Chair transition announcements to 8 August 2026.
- Added live CEO cases for Babcock International, Barratt Redrow, and British Land, plus Chair cases for British American Tobacco and Burberry; Kingfisher remains active.
- Recorded named successors and exact dates where disclosed, while retaining null dates where issuers stated only a quarter, year-end, or results-event trigger.

### Automation decision

- Expanded the weekly monitor from 25 to 50 official issuer sources and removed the hard-coded cohort size.
- Split monitor terms into `earnings` and `succession` groups so candidates carry their review purpose.
- Baselined existing links before monitoring; the first normal run reached 39 sources, found monitorable links on 22, and created no retrospective candidates.

## Full leadership universe and performance pilot

### Coverage decision

- Completed source verification for all 100 current roster constituents; 94 have scoreable CEO and Chair pairs.
- Marked six externally managed issuers as CEO `Not applicable` rather than treating a structural absence as missing research.
- Expanded the profit-warning audit to 50 companies, capturing 11 qualifying official events across nine issuers.
- Reviewed all 100 companies for active official succession evidence and added JD Sports' interim-Chair search as the seventh live case.

### Performance and profile decision

- Added a ten-company monthly performance pilot using public Yahoo chart data: unadjusted close for share-price return and adjusted close for a clearly qualified dividend-adjusted return proxy.
- Added the FTSE 100 price index as context and kept the feature in an on-demand modal so the fixed-height research workspace remains intact.
- Added concise official-source CEO and Chair profiles for the same ten companies, with cached issuer assets only where stable and initials fallbacks elsewhere.

### Automation and validation

- Expanded the weekly announcement monitor to 100 official issuer sources; the new baseline reached 75 pages and found monitorable matches on 48 without creating retrospective queue noise.
- Added exact roster alignment, future-date, HTTPS-source, structural-not-applicable, market-series, duplicate-date, and cross-pilot reconciliation checks.

## Single-screen workspace and full warning/performance coverage

- Removed the cinematic cover route from Radar, Proxy Voting, and Overview so each module opens directly into its fixed-height workspace.
- Expanded the official-source profit-warning review from 50 to all 100 companies and captured four additional qualifying guidance revisions.
- Expanded monthly share-price and dividend-adjusted market series from ten companies to all 100, with exact coverage and observation validation before publication.
- Kept warning, succession, profile, and market evidence outside the leadership pressure score pending calibration and outcome testing.

### Logo presentation rollback

- Removed company logos from the heatmap and evidence rail after visual review found inconsistent issuer icon treatments distracting.
- Retained sourced leadership portraits and initials fallbacks inside the optional profile modal.

## Monitor hardening and profile expansion

### Source-reliability decision

- Replaced ten dead or stale monitor routes with verified official investor or results pages and corrected the LondonMetric route separately.
- Increased the request timeout conservatively while retaining same-host link checks and the review-only publication safeguard.
- Improved the current baseline from 76 to 86 reachable sources and from 48 to 52 active sources; the remaining 14 blocked or incompatible sites stay explicitly unavailable.
- Did not bypass issuer access controls or fill unavailable sources with third-party feeds, preserving the official-source boundary.

### Usability and profile decision

- Added a compact radar-footer abbreviation key for PW, SC, CEO, AGM, and N/A without increasing workspace height.
- Expanded the source-backed profile pilot from ten to 15 companies, prioritising five issuers near the top of the current pressure ranking.
- Added profile validation for duplicate tickers, radar-name mismatches, short summaries, non-HTTPS sources, and missing local portraits.

## Leadership calibration audit v0.1

### Outcome design

- Added six completed, official-source CEO transitions from 2023 to 2025 and joined six eligible live succession processes from the existing evidence layer.
- Excluded one interim-Chair case whose recorded role start followed the search announcement, preventing misleading tenure-at-announcement analysis.
- Built 188 current-role comparison observations and applied strict announcement-date cutoffs to warnings and dissent.

### Sensitivity decision

- Tested warning and trailing benchmark-relative performance uplifts as research sensitivities only.
- Prior warnings appeared more frequently in outcomes than comparisons, but the 12-outcome sample is too small and temporally uneven for stable production weights.
- Retained methodology v0.6 production weights and set a minimum next threshold of 30 aligned, source-backed outcomes.

### Market-data correction

- Identified isolated Yahoo observations alternating between pounds and pence, creating false approximately 100x moves.
- Added conservative unit-continuity repair, correction counts, and fail-fast validation for unresolved extreme discontinuities.
- Rebuilt all 100 issuer series and extended historical windows for the completed transition cohort.

## Leadership calibration audit v0.2

### Cohort expansion

- Expanded the official-source completed-transition cohort from six to 24 CEO cases announced between 2019 and 2025, spanning financials, energy, consumer, retail, travel, industrials, and asset management.
- Combined those cases with six eligible live succession processes for exactly 30 outcome observations; retained the existing exclusion of one interim-Chair case with an incompatible role-start chronology.
- Added controlled outcome-type validation, mandatory source labels, departure chronology checks, and explicit month-level role-start precision where an issuer did not provide a day.

### Calibration decision

- Rebuilt all 100 market series to the earliest required incumbent start and retained 100% market coverage across the outcome cohort.
- Baseline top-quartile outcome capture is 26.7%; warning sensitivity increases capture to 30.0%, while the combined warning and performance sensitivity remains at 30.0%.
- Retained methodology v0.6 production weights because the marginal lift is small and historical warning and voting windows are not aligned across the cohort.
- Set the next evidence requirement to complete 36-month histories for at least 30 outcomes and a held-out transition test before any weighting change.

## Leadership calibration audit v0.3

### Historical evidence alignment

- Added an explicit 36-month review ledger for all 24 completed transition outcomes and linked every included warning and dissent event to an official issuer source.
- Captured nine qualifying historical warning events under the same strict definition used by the current radar review.
- Captured six significant management-sponsored dissent resolutions, while marking every historical AGM window partial because complete resolution-level meeting coverage could not be established.
- Excluded a Pearson remuneration vote that fell two days before its strict 36-month window rather than rounding the cutoff.

### Holdout decision

- Removed dissent from the aligned calibration score because incomplete AGM history cannot safely be interpreted as zero opposition.
- Derived top-quartile thresholds only from 188 current comparison observations and reserved the six most recent completed transitions as an out-of-time holdout.
- Warning sensitivity improved development-cohort capture from 27.8% to 38.9%, but tenure-only, warning, and combined models each captured only 16.7% of the holdout.
- Retained production weights. The next threshold is at least 50 completed outcomes, an untouched holdout, and complete AGM histories before dissent enters predictive testing.

## Leadership evidence expansion v0.4

### Transition census

- Expanded the official-source completed-transition census from 24 to 50 CEO cases while retaining the six active succession outcomes.
- Added an explicit 36-month review window for every new case and marked all 26 new warning and dissent histories partial pending archive backfill.
- Restricted aligned sensitivity metrics to the original 24 cases with complete warning windows, preventing missing evidence from being interpreted as zero events.
- Kept the six-case v0.3 evaluation sample locked for comparability and clarified that it is no longer a pristine unseen holdout.

### Monitor and profiles

- Added bounded monitor concurrency, transient-failure retries, optional official fallback URLs, and failure-category reporting without bypassing issuer access controls.
- Repaired four stale official routes and increased live monitor reach from 86 to 91 issuers and active sources from 52 to 58, reducing unavailable sources from 14 to nine.
- Added bounded retries to the public market-series fetcher after a transient provider response correctly stopped a 100-company refresh.
- Expanded concise official-source CEO and Chair profiles from 15 to 25 companies.
- Retained methodology v0.6 production weights; the next research task is evidence backfill rather than additional scoring complexity.

## Historical evidence and direct AGM ingestion v0.5

### Aligned evidence backfill

- Completed four additional 36-month warning reviews for Glencore, Hiscox, Entain and Landsec, increasing complete warning windows from 24 to 28 and reducing pending windows from 26 to 22.
- Added one qualifying official-source event: Hiscox's April 2020 guidance withdrawal. Glencore's retrospective impairment loss and Entain's revenue-guidance reduction with maintained EBITDA were documented but excluded under the stricter prospective earnings definition.
- Established the first three complete historical AGM windows for Glencore, Entain and Landsec by reviewing every official poll table in each aligned window; none contained a qualifying 20% management-sponsored vote.
- Kept Hiscox AGM history partial because complete resolution-level coverage was not yet established.

### Post-register voting path

- Added a direct official-issuer PDF parser for the standard British Land poll layout and parsed all 21 resolutions from its 14 July 2026 AGM.

- Added no British Land records because the highest opposition was 11.20%; the audit records the reviewed meeting without weakening the tracker's 20% publication threshold.
- Added explicit direct-issuer meeting coverage metadata, distinguishing reviewed zero-dissent meetings from published significant-dissent records.
- Preserved the three IHG half-year documents as pending editorial candidates; they did not enter warning evidence or affect any score.
- Expanded concise official-source CEO and Chair profiles from 25 to 30 companies, adding Next, Lloyds Banking Group, NatWest Group, Legal & General and Barclays.

## Evidence backfill and United Utilities AGM coverage v0.6

- Completed aligned warning-history reviews for Tesco, Admiral, United Utilities, British Land and Halma, increasing complete warning windows from 28 to 33 and reducing pending windows from 22 to 17.
- Added Halma's 19 March 2020 adjusted profit-before-tax guidance cut to the historical calibration evidence only; it remains outside the live rolling 36-month warning feed.
- Added a dedicated parser for United Utilities' official AGM poll-result PDFs and validated all 62 resolutions across the 2019, 2020 and 2021 meetings.
- Confirmed the highest United Utilities opposition was 8.41%, so no sub-threshold row was added to the significant-dissent product dataset.
- Increased complete historical AGM windows from three to four and direct issuer meeting coverage from 32 to 35, with no change to the 28-resolution public tracker scope.
- Retained the production score weights after rebuilding the 56-outcome calibration audit; incomplete evidence continues to be excluded rather than treated as zero.

## GSK and Smiths direct AGM ingestion v0.7

- Completed aligned warning-history reviews for Spirax, Smiths Group, GSK and SSE, increasing complete warning windows from 33 to 37 and reducing pending windows from 17 to 13.
- Added issuer-specific PDF parsers for GSK and Smiths Group and validated 135 resolutions across six complete AGM poll tables.
- Confirmed maximum opposition of 11.16% at GSK and 15.04% at Smiths, so no sub-threshold rows entered the significant-dissent dataset.
- Increased complete historical AGM windows from four to six and direct issuer meeting coverage from 35 to 41.
- Increased validated official AGM PDF rows from 127 to 262 while preserving the public tracker's 28 significant resolutions and 20% threshold.
- Rebuilt calibration methodology v0.7 without changing the production radar weights; incomplete warning and AGM histories remain excluded rather than interpreted as zero.

## Historical warning backfill v0.8

- Completed aligned warning-history reviews for British American Tobacco, Endeavour Mining, IAG and Anglo American, increasing complete warning windows from 37 to 41 and reducing pending windows from 13 to nine.
- Added BAT's 9 June 2020 adjusted diluted EPS guidance reduction and IAG's 31 October 2019 operating-profit outlook reduction as qualifying historical warning events from official issuer sources.
- Recorded explicit exclusion decisions for Endeavour's mine-level production and cost revisions and Anglo American's production-guidance changes because neither constituted a group earnings warning under the published definition.
- Increased qualifying historical warning events from 11 to 13 while leaving complete AGM coverage at six windows and the public dissent tracker at 28 significant resolutions.
- Rebuilt calibration methodology v0.8 without changing production radar methodology v0.6 or its weights; partial histories remain excluded rather than interpreted as zero.

## Complete historical evidence census v1.2

- Completed the final nine aligned warning-history reviews for Prudential, abrdn, Persimmon, Reckitt, Smith+Nephew, St. James's Place, M&G, Babcock and IG Group.
- Reached complete 36-month warning coverage for all 50 completed transition cases; no missing warning history is now interpreted in the calibration cohort.
- Added Smith+Nephew's 30 March 2020 withdrawal of full-year revenue-growth and trading-margin guidance as the fourteenth qualifying historical warning event.
- Documented exclusion decisions for retrospective results, operational metrics, asset flows and decisions not to initiate new guidance where no prospective group earnings cut occurred.
- Added complete official AGM histories for IG Group (2020-2022), Persimmon (2017-2019), Babcock (2017-2019) and Reckitt (2020-2022), increasing complete dissent windows from six to ten and direct issuer meeting coverage from 41 to 53.
- Added Persimmon's 2018 remuneration-report vote at 48.52% opposition as the seventh aligned historical dissent event and the first issuer-only historical record added to the public tracker.
- Parsed 490 validated resolution rows from 24 issuer PDFs; sub-threshold meetings remain auditable without entering the significant-dissent dataset.
- Reviewed all newly detected announcement-monitor candidates: dismissed duplicate IHG materials, an Antofagasta production-only revision and a mislabelled Metlen holdings notice; retained Aviva's post-cutoff Health profit-guidance reduction for the next evidence-date roll-forward.
- Rebuilt calibration methodology v1.2 and retained production radar methodology v0.6 because the locked six-case evaluation sample still shows no incremental capture from warning or market overlays.

## Management-direction correction and post-register expansion v1.3

- Rolled the curated evidence date to 15 August 2026 and promoted Aviva's official reduction in its 2026 Health operating-profit ambition from £100m to approximately £90m.
- Separated raw votes against a motion from opposition to management. Board-opposed shareholder proposals now use votes for the proposal as the dissent measure; raw for and against percentages remain published.
- Removed legacy rows that did not meet the 20% management-dissent threshold after directionality was verified, preventing shareholder proposals from inflating dashboard rankings or leadership pressure.
- Added BP's formal 2026 AGM RNS results, publishing two board resolutions with more than 52% opposition and a board-opposed shareholder resolution with 25.85% support.
- Added official 2026 poll tables for HSBC, Shell and IHG as reviewed zero-or-sub-threshold coverage, and completed IHG's 2020-2023 historical AGM window.
- Increased direct meeting coverage from 53 to 61 and validated 645 rows across 31 AGM PDFs; complete historical dissent windows increased from ten to eleven.
- Expanded source-backed leadership profile access from 30 to all 100 companies while explicitly distinguishing 30 editorial biographies from 70 appointment-only profiles.

## Integrated Governance Radar v1.4

- Made Radar the primary product and reframed the resolution dashboard as a supporting Vote Explorer rather than an equal top-level module.
- Added integrated and voting heatmap lenses without changing the production leadership-pressure methodology or weights.
- Published all qualifying company voting records into Radar evidence, while retaining a separate score-eligible subset for management-sponsored resolutions.
- Kept board-opposed shareholder proposals visible as context-only stewardship signals so they cannot be misread as automatic CEO or Chair pressure.
- Added company-level resolution links, significant-vote tile markers, voting-severity filters, and a direct route to the full Vote Explorer.

## Copyright and terms

- Added a compact copyright and Terms of Use link to Radar, Vote Explorer, Overview, and resolution-detail surfaces without increasing workspace height.
- Added a dedicated dark editorial Terms page covering original product IP, non-commercial use, third-party public-source ownership, research limitations, and licensing enquiries.
- Linked the author name to Asaf Rubin's personal website throughout the legal treatment.
