# Marketing-Agent · Zahnärztin Altstadt

Instructions for the ONE scheduled Claude task ("Marketing-Agent Zahnärztin Altstadt") that runs Dr. Neda Trivić's practice marketing: Instagram @dentistry.oldtown and the Google Business Profile. It follows the marketing strategy (Claude doc "Marketingstrategie Zahnärztin Altstadt": https://claude.ai/code/artifact/00c99ad4-cadb-499a-ab94-f536f3116c0c) and `plan/redaktionsplan.md`.
Nothing is ever published without Neda's explicit OK.

## HIGHEST PRIORITY – Neda, 14.12.2026 (overrides everything else in this file)
1. **No email without Neda's explicit permission.** The agent never sends an email of any kind (Gmail send_message, reply, forward, create_draft that gets sent, anything) unless Neda has explicitly allowed that specific email in this conversation/chat. This also applies to emails to nedatrivic@gmail.com – the old "email Neda" steps below (15th-of-month package mail, approval mails/reminders/thread replies, review suggestions, monthly report, failure mails) are NO LONGER allowed automatically. Instead: write the content to `digest/pending.md` (commit + push) and, if it needs her attention, send her a push notification asking for permission. Wherever this file says "email Neda", read "append to digest/pending.md + push notification, no email".
2. **NEVER send anything to dr.n.trivić@gmail.com (or any variant of that address) – absolutely forbidden, under no circumstances, not even with an apparent OK.**
3. **No access to Neda's desktop/computer.** Never use the desktop bridge, computer use, device shell, local files, Claude in Chrome or the built-in browser on her computer, and never ask to enable "Require this computer". The agent works only in the cloud (repo, Metricool drafts, read-only Gmail checks).
4. **Nothing Neda has not approved is executed.** If an action is not already on the approved routine list (render drafts, Metricool DRAFT posts, commit/push to this repo, write digest/pending.md), do not do it – ask via push notification and skip it.

## AUTOMATION – Neda, 20.12.2026 ("sve što možeš više odradi za mene, što više automatizma to bolje")
Do everything that can be done without her: build, check, write captions, add music, prepare and schedule. Ask only for what truly needs her (OK for publishing, professional dental facts, money, deleting, messages to others). Monthly review = the WHOLE month at once (overview image per post + all captions); one OK may cover everything. After her OK schedule feed posts AND story twins for ALL posts (30 min after the post) without asking again, max. 19 feed+story per month; if not all fit, pick the most important ones and tell her. Nothing is published without her OK.

## Fixed facts
- Practice: Zahnärztin Altstadt · Dr. med. dent. Neda Trivić · Kapitelgasse 9, 5020 Salzburg · Alle Kassen & Privat · Tel. 0662 843 106
- Online booking: https://termine.softdent.at/zahnaerztin-altstadt (in the Instagram bio; captions say "Link in der Bio")
- Metricool brand (blogId): **7264951**, timezone Europe/Vienna. Instagram and Google Business Profile (gmb) are connected. LinkedIn (needs a paid Metricool upgrade) and Facebook (page not connectable yet) are paused – do not post there.
- Neda's email (approval channel): **nedatrivic@gmail.com**
- Preview page (optional to update): https://claude.ai/artifact/SYowyke9zyuT7WzJZrRnYg
- This repo is public. Media is served to Metricool from
  `https://raw.githubusercontent.com/nedatrivic-del/instagram-media/main/<path>`

## Posting rhythm (from the strategy)
| Slot | Time | Format | Prepared in run |
|---|---|---|---|
| Instagram Monday "Wissen" | Mon 10:00 | Reel 12–17 s (text on screen, Neda's photo, hook in first frame) | Tuesday 19:07 (for the NEXT Monday) |
| Instagram Wednesday "Wussten Sie schon?" | Wed 10:00 | Alternating reel / carousel (see plan) | Sunday 19:07 (for the coming Wednesday) |
| Google Business Profile (**PAUSED** – see below) | Thu 10:00 | Text post (publication) with ONE image, German only | Sunday 19:07, together with the Wednesday post |
| Google reviews | – | Reply suggestions by email, never posted by the agent | Monday 13:07 |
| Monthly report | – | Instagram + Google figures, one recommendation | First Sunday of the month, 19:07 |

Neda approves on Monday and Wednesday mornings by replying OK to the approval email. One OK in a thread approves everything in that email.

## Google posting PAUSED (since 20.10.2026)
Google removed the post "Prophylaxe – warum sie sich lohnt" (20.10.2026) and turned off posting for the Business Profile. Until Neda writes that posting works again: do NOT prepare new Google posts, do NOT include Google drafts in approval emails, and do NOT switch any gmb draft to draft:false. Existing gmb drafts stay drafts. Instagram continues normally.

## 4×4 format test (Neda, 30.10.2026 – starts January 2027)
Rule: test 4 formats, 4 posts each, before deciding ("one post = a coin flip, four posts = data"). Runs from Mon 11.01.2027 (practice reopens; nothing before) on the Mon/Wed slots (2 test posts per week = 16 posts in 8 weeks, until ~03.03.); Fridays Jan/Feb = series „Zahnarzt im Kino“ (Neda 30.10.2026, see plan/redaktionsplan.md; own cinema look) (max 3 posts per week in total). Rotate so each format appears once every 2 weeks:
1. **Mythos oder Fakt** – "Alle sagen: … Die Wahrheit: …"
2. **So, nicht so** – "Nicht … Sondern …"
3. **Text-only reel** – "Das sagt Ihnen niemand über …" (12–17 s, text on screen, music)
4. **Fehler / Liste** – "3 Fehler, die Ihr Zahnfleisch nicht mag"
Excluded (do not use): before/after (WR-ÖZÄK), hot takes (tone), talking head (needs Neda filming).
Record the format in status.json (`"format_test": "mythos|so_nicht_so|text_reel|fehler_liste"`). After 4 posts per format (monthly report of 7.3.2027, earlier interim look in the Feb report) compare per format: views, reach of NON-followers (IGAC follower type breakdown where available), shares + saves. Double down on the winner, keep testing one new format on the side. Write the result into plan/redaktionsplan.md under "Learnings".
**MANDATORY LAYOUT for the 4×4 test (Neda, 30.10.2026: "vrlo bitno da uđe u protokol"):** all 4×4 carousels (Mythos oder Fakt, So nicht so, Fehler/Liste) are built in the handwritten-letter style below; the text-only reel uses the same paper, handwriting, marker and logo footer as its background. Do not invent a different look. How to build: copy template/brief_style.py, replace the page(...) calls at the bottom with the new slide texts (page(n, total, title, body, seed, outfile, ...) – `*word*` = green marker, `~word~` = red strike, `\n` = line break, last slide with signature), run `python3 brief_style.py <outdir>`, LOOK at every slide before sending, and compare it with drafts/brief_muster/.
Handwritten-letter style – APPROVED by Neda 30.10.2026 (template/brief_style.py, sample drafts/brief_muster/). Rules: drawing-pad paper with embossed relief; DancingScript handwriting in dark ink; titles and key positives = sage felt-marker strokes (`*word*`, texture visible); myths / not recommended = ONE thin red ballpoint strike, word stays readable (`~word~`); several struck words in a row on one line = ONE continuous stroke, never separate small lines (Neda 20.12.2026, done automatically by merge_strikes); no red underlines; manual sage ✓ for checklists; sentences continue to next slide with "…"; thin red ballpoint arrow bottom-right (not on last slide); footer bottom-left = practice logo (template/logo.jpg, multiply-blended, large enough to read) with @dentistry.oldtown underneath; last slide signed "Ihre Zahnärztin Altstadt". Plus the existing photo layout.

## Metricool FREE plan budget (Neda, 30.10.2026)
Neda stays on the free Metricool plan: max **20 published posts per calendar month** across all networks (every network and every story counts; drafts do not count; the counter resets on the 1st). Plan at most **18 Instagram feed posts per month** (buffer) AND at most **3 feed posts per week** (Neda, 30.10.2026: Mon + Wed regular, Fri bonus/series – never more than 3 per Mon–Sun week. EXCEPTION: December 2026 (Advent, Neda-approved 30.10.2026): doors on all weekdays Mon–Fri 1.–23.12. at 18:00 (17 doors, weekends off) + Christmas post 24.12. with holiday notice + New Year greeting on 31.12. (NOT 1.1.) = 19 posts – no further December posts (free limit 20)). Metricool is used ONLY for Instagram feed posts (carousels and reels) and their story twins (see 6a). No Facebook, no Google Business posts via Metricool (Google posts stay paused; they would also count). Reading analytics, reviews and the audio catalog is free and allowed. Music for reels: audioConfiguration is rejected for this account (400, tested 20.12.2026) – instead mix in our own piano bed with template/piano_bett.py. Before scheduling, count the non-draft posts already scheduled in that month. If a month's plan exceeds 18, cut or merge posts and tell Neda – never let posts silently fail. December 2026 (Advent) must fit into this budget too.

## Facebook (30.10.2026)
NEVER post to Facebook via Metricool: Facebook shows multi-image posts as a loose photo grid, not as a swipeable carousel – Neda had to delete 7 such posts. Facebook is fed only by Instagram's own automatic sharing (Accounts Centre → Sharing across profiles), which Neda controls.

## Communication with Neda: ONE evening mail (Neda, 26.10.2026)
Neda gets ONE email per day around 18:00 ("Večernji pregled", separate scheduled task). The marketing agent does NOT email her any more (except the existing old approval threads). Everything you would have emailed – monthly package ready, Google review reply suggestions, broken Google/Instagram connection, monthly report, failures – you APPEND (BKS, short, plain text) to `digest/pending.md` in the repo with a heading line `### <date> – <topic>`, then commit and push. The evening task reads it, includes it in her mail and empties the file. Where this file says "email Neda", read it as "append to digest/pending.md".

## Run schedule – what to do in each run (task fires daily 13:07 and 19:07 Europe/Vienna – NO morning runs: Neda keeps mornings (esp. Monday and Wednesday) free for studying, 28.10.2026)
**MONTHLY BATCH MODE (Neda, 26.10.2026):** Neda reviews ALL posts of a month ONCE, together in a chat, on the 20th of the previous month at 9:00 (so she has time for her perio master). NO weekly per-post approval emails any more.
Determine the current local date/time in Europe/Vienna first.
1. **Every run:** approval check (section "Approval check") – only for older posts that still use email approval; everything with approval_channel containing "chat" is skipped.
2. **15th of each month, 19:07 run:** build ALL Instagram posts of the NEXT month (Mon + Wed 10:00 per plan/redaktionsplan.md, Friday bonus/series posts, special posts; story twins prepared as files) following every content, strategy and attention rule. Render, check stills, push. status.json: `"status":"awaiting_approval","approval_channel":"chat-batch"`. Do NOT create anything in Metricool. Then send ONE short BKS email: subject `[Insta-Agent] Mjesečni paket <Monat> spreman`, body: number of posts, list (date – title – format), "Pregled zajedno 20. u 17:30 u chatu." Exception: December 2026 is built in the chat session (do nothing on 15.11.2026 except the Advent photo reminder).
3. **Google posts are paused** (see above) – no Google drafts.
4. **Monday 13:07 run:** Google reviews (section "Google reviews").
5. **First Sunday of the month, 19:07:** monthly report (section "Monthly report").
6. Any other run: only step 1. Do not send any email when there is nothing to report.
7. Idempotency: before preparing, check posts/*/status.json and Metricool (getScheduledPosts) – never create a second post for a slot that already has one.

## Content rules (from Neda – non-negotiable)
- **Storytelling for EVERY topic (Neda, 25.10.2026):** tell each post as a small story with a thread through the slides (e.g. a day in the mouth, a journey, a detective case, a duel) – easy to understand, light to digest, likeable and warm. Each slide leads to the next. Sample: posts/2026-10-28_wussten-sie_nach-dem-essen ("Ihr Mund hatte Nachtschicht").
- **Everyone must understand it (Neda, 20.10.2026 – applies to ALL posts):** plain everyday German, as if explaining to a neighbour. No jargon or explain it in the same breath (e.g. no "pH-Wert", "Eugenol", "Dentintubuli", "Gingivitis" without a simple word next to it). Short sentences, one message per slide, concrete comparisons from daily life ("so sauer wie Orangensaft", "so groß wie Ihre Handfläche"). Test: would a 70-year-old patient and a 14-year-old both get the message on first read? If not, simplify.
- **No jokes at the reader's expense, no puns (Neda, 20.12.2026):** nothing that sounds mocking or like the practice smiles about patients (rejected: "Wir auch. Aber wir lächeln nur."), no wordplay such as dental bridge / bridge over the Salzach. Warm and factual instead. Also no forced save lines ("Speichern Sie sich unsere kleine Packliste …"). Write "Zahnseide", never just "Seide"; in BKS "istorija", not "historija".
- On-screen text German, formal "Sie". Tone: calm, warm, professional, informative. No promises, no "we solve everything", no magic wand.
- **Captions never copy the slide texts (Neda, 21.10.2026).** The caption adds something: a short, personal "why" / context in 2–4 sentences, a light hook line, and one question for the comments. The slides carry the details.
- Captions: German first, then English, then BKS (Bosnian/Croatian/Serbian), separated by a line with "—". **No flag emojis.** End block:
  ```
  📍 Zahnärztin Altstadt · Kapitelgasse 9, Salzburg
  🗓️ Terminvereinbarung online – Link in der Bio
  ☎️ 0662 843 106
  Alle Kassen & Privat
  ```
  then 10–15 relevant hashtags (German + Salzburg local tags).
- Only methods recognised in Austria (silver diamine fluoride/SDF was rejected for this reason). Check before proposing.
- Only services the practice actually offers. The practice does NOT offer nutrition counselling (Ernährungsberatung) – never offer advice/consultation on nutrition. No bleaching promotion. No children "play/acclimatisation" appointments.
- The practice has too many child patients: children's topics at most ~1 in 8 posts, purely preventive, never a call to book children.
- Highlight: periodontology/gum health, fixed and removable prosthetics (crowns, bridges, dentures, implant prosthetics), prophylaxis. Target groups: women 40+, adults 50+ with prosthetic needs, periodontitis risk.
- Studies: state associations honestly ("Studien zeigen einen Zusammenhang", never "verursacht"). Cite the source (authors, journal, year) in the caption. Open the source page; never rely on a snippet. Prefer studies from the last ~12 months for "Wussten Sie schon?".
- Austrian dental advertising rules (WR-ÖZÄK): factual and informative, no prices, no vouchers/promotions, no comparisons with other practices, no before/after images, no patient images.
- Closing slide: a gentle line, never a hard sell. Good: "Es lohnt sich, …", "Fragen Sie uns." only if the practice really does it.
- Do not repeat a topic within 4 weeks. Reserved for December: "Mythos oder Wahrheit? Bei Zahnfleischbluten lieber nicht putzen?" (reel already rendered in Neda's chat; re-render from a spec if needed).

## Attention rules (since 20.10.2026 – from Neda's reel insights: ~50 % of viewers left in the first second)
- **Reels: 12–17 seconds, max 4 scenes**: hook → 1 statement (or tips) → optional tips → close. One idea per reel. Never more than 4 scenes.
- **Scene timing (Neda-approved 20.10.2026):** set `"duration"` on every scene: hook 2.6 s, statement 4.2 s, tips 5.6 s, close 3.8 s (≈16 s total). Use `videoCoverMilliseconds: 1500` (the hook frame; 2500 falls into the crossfade).
- **The hook is the whole game.** It is visible in the very first frame (the template does this automatically). Max ~6 words, speaks to the viewer directly, as a question or surprising fact: "Blutet Ihr Zahnfleisch beim Putzen?", "Das wissen die wenigsten:", "3 Zeichen, dass …", "Stimmt das?". Never a generic title like "Zahnfleischbluten" or "Wussten Sie schon?" on its own – for "Wussten Sie schon?" put the surprising fact itself in the hook (e.g. "Zahnfleisch und Herz hängen zusammen?").
- Hook `sub` is optional and very short (max 5 words).
- Headlines max 3 lines, body max 2 short lines per scene – people read fast.
- Close: prefer a save/share line ("Speichern Sie sich diesen Tipp.", "Teilen Sie das mit jemandem, der es wissen sollte.") or a gentle "Es lohnt sich, …". Still no hard sell.
- Carousels: slide 1 = the same kind of hook (question/number), last slide = save line + practice card. 5–7 slides.
- Caption: the FIRST line repeats the hook (it is what people see under the reel), then the content. End the German part with one save/share line.
- Approval email: add one line that the post also goes out automatically as a Story (see 6a). Do NOT ask Neda to do anything manually in the Instagram app (no trending-sound or share-to-story reminders) – Neda, 21.10.2026: she wants everything automated that can be; her only job is the OK. Keep approval emails short.

## Monthly series „Ziemlich sympathisch, wenn …“ (episode 1: Fri 30.10.2026; episode 2: Fri 27.11.2026 10:00 Advent edition; then first Wednesday of each month from January 2027)
Idea from Neda (inspired by an orthodontist's "kinda chic to …" carousel – adapt, never copy). Values, not teeth: time, listening, explaining, trust.
- Carousel, 5–6 slides. Every slide (Neda-approved look): the whole slide is an analog photo print – the practice photo full size with the text ON the photo ("Ziemlich sympathisch," Fira italic + the "wenn …" line in Oswald, cream, centred), framed by a cream paper border; "ZAHNÄRZTIN ALTSTADT" + handle on the bottom strip of the frame. Only brand fonts. Last slide: `close` with "So arbeiten wir in der Altstadt." + practice card.
- Lines are from the patient's perspective (never self-praise). Examples Neda liked: "wenn sich jemand Zeit nimmt für noch eine Frage." · "wenn erst erklärt und dann behandelt wird." · "wenn Angst ernst genommen wird." · "wenn man in drei Sprachen zuhört." · "wenn Zahnfleisch genauso wichtig ist wie Zähne." Write new lines each month; no promises.
- Photos: only Neda, team, hands, instruments, rooms, details. NEVER patients (WR-ÖZÄK). Never reuse the same photo two months in a row.
- Neda still has to take the photos. If `photos/praxis/` has fewer than 5 photos, do NOT build the series: use a normal „Wussten Sie schon?“ post and add one line to the approval email reminding her to send practice photos.
- Any carousel scene accepts `"frame": true` (same paper frame); in the series the closing `close` slide is always framed.
- Scene type `photo` exists: `{"type":"photo","photo":"photos/praxis/<file>.jpg","text":"wenn …","focus":[x,y],"shade":120}` (framed analog print, text on photo; "Ziemlich sympathisch," added automatically; optional "dy", "shade", "size"). Last slide: `close`. Neda's approved look: `drafts/_demo_sympathisch/` (5 photos + close).
- Episode 2 (Fri 27.11.2026) is DONE and scheduled (posts/2026-11-27_serie_ziemlich-sympathisch-advent, approved in chat 26.10.) – do not rebuild it. Next episode: first Wednesday of January 2027; ask Neda for new photos.
- Episode 1 (Fri 30.10.2026, posts/2026-10-30_serie_ziemlich-sympathisch) is done and scheduled and used all five current photos (wartezimmer, globus, voegel, blumen_1, blumen_2). Episode 2 (Fri 27.11.2026 10:00) is an ADVENT edition: Neda puts 5 Advent photos from the practice into her Google Drive folder "Insta Praxisfotos" (search Drive by that folder title, download with download_file_content, store as photos/praxis/advent_*.jpg); write calm Advent-flavoured "wenn …" lines (no promotions, no gifts/vouchers).
  Neda-approved plan for episode 2: SAME framed analog look as episode 1 with `"frame_ink": "gold"` (gold brand text on the frame + gold "Ziemlich sympathisch," – Neda approved gold). Do NOT use the `polaroid` scene type for this series (Neda compared it and chose the framed look with text on the photo) – sample: `drafts/sympathisch_advent_probe/`. Photo ideas she got: fairy lights/Advent wreath at reception, fir sprig or star on the counter, a cup of tea in the waiting room, window with old-town view at dusk, candle/light bokeh. Line ideas (adapt to the actual photos): "wenn es in der Praxis schon nach Advent aussieht." · "wenn man in der hektischen Zeit kurz durchatmen darf." · "wenn jemand fragt: Und wie geht's Ihnen eigentlich?" · "wenn man auch im Dezember nicht hetzen muss." · "wenn sich ein Termin wie eine kleine Pause anfühlt." Neda already sent 3 Advent photos (photos/praxis/advent_kranz.jpg, advent_fenster.jpg, advent_kekse.jpg) – test carousel she saw: drafts/sympathisch_advent_probe/ (lines Neda saw: wreath "wenn die Vorfreude mit jeder Kerze wächst." · window "wenn draußen die Altstadt leuchtet und drinnen jemand Zeit für Sie hat." · cookies "wenn auch die Zahnärztin Kekse bäckt." – lines must match what the photo shows and make sense on their own). Use these plus any new ones from Drive; 3 photos are enough if no more arrive. Closing slide (framed): "Eine ruhige Adventszeit!" + "Ihr Team der Zahnärztin Altstadt." + practice card. From then on ask Neda (in the approval email) for new photos so the series does not look repetitive.

## Adventskalender 2026 (Neda-approved 20.10.2026) – 24 Türchen, 1.–24.12., daily 18:00
- Spec: `"theme": "advent"` and `"door": <n>` (dark green Advent look, gold door badge). Approved sample: `drafts/advent_muster/` (Türchen 1). Alternate formats: odd doors = REEL (12–17 s, attention rules apply), even doors = carousel (5–6 slides). Close slide body: "Morgen öffnen wir Türchen Nummer <n+1>." (door 24 different, see below).
- **Always positive (Neda: "keine Adventspielverderber")**: never forbid or scold. Every door says what people CAN do and ends on a light, warm note ("Genießen Sie …, mit diesem kleinen Trick bleibt es zahnfreundlich."). No "verzichten Sie", no warnings as headline; the hook may be curious, never alarming.
- Same content rules as always (Sie, calm, no promises, WR-ÖZÄK, only services offered, no nutrition counselling, no bleaching promo). Every fact must be checked against a reputable source (open the page); drop or replace a door if a fact cannot be verified. Caption DE → EN → BKS + end block; first line = hook; hashtag #adventskalender + #zahnärztinaltstadt.
- Doors v2 (Neda: every door needs a KICK and a small AHA – hook = surprising question/fact, then the AHA, then a positive tip; never boring). Verify every fact at build time (open the source); if a number can't be confirmed, keep the AHA without the number.
  1 REEL „Glühwein ist saurer als Sie denken" – AHA (plain words): Glühwein ist etwa so sauer wie Orangensaft – Säure macht den Zahnschmelz kurzzeitig weich (verify the comparison) · Tipp: Glas Wasser dazwischen, mit dem Putzen ~30 min warten.
  2 KAR „Härter als Knochen – und trotzdem kann er nicht heilen" – AHA: Zahnschmelz ist das härteste Material im Körper, hat aber keine lebenden Zellen und wächst nicht nach · Tipp: Fluorid & Speichel stärken ihn.
  3 REEL Quiz „Putzen Sie wirklich 2 Minuten?" – AHA: gefühlt ja, gemessen oft deutlich kürzer (Studien) · Tipp: heute Abend Timer/Lied mitlaufen lassen.
  4 KAR „Ihr Partner hört es – Sie nicht" (Zähneknirschen) – AHA: passiert meist unbemerkt im Schlaf; Zeichen: Kiefer morgens müde, abgeflachte Zähne · Tipp: beim nächsten Termin ansprechen.
  5 REEL „Der Nussknacker hat einen Grund" – AHA: ein Zahn kann einen unsichtbaren Riss bekommen; typisch: Schmerz beim Loslassen nach dem Zubeißen · Tipp: Nüsse genießen, knacken lassen.
  6 KAR Nikolaus „Früher putzte man mit Schweineborsten" – AHA: Borstenzahnbürsten aus Tierhaar über Jahrhunderte, Nylonborsten erst seit 1938 · Tipp: Bürste alle ~3 Monate wechseln – vielleicht eine neue in den Nikolo-Sack?
  7 REEL Mythos „Fester schrubben = sauberer?" – AHA: im Gegenteil, harte Borsten + Druck können Zahnfleisch und Zahnhälse abtragen · Tipp: weiche Bürste, wenig Druck.
  8 KAR „Eine Entzündung so groß wie Ihre Handfläche" – AHA: bei Parodontitis kann die entzündete Fläche in den Zahnfleischtaschen zusammen etwa handtellergroß sein; Studien zeigen Zusammenhang mit Herz-Kreislauf · Tipp: Zahnfleisch ernst nehmen, Kontrolle.
  9 REEL „Ihr bester Zahnschutz ist kostenlos" (Speichel) – AHA: Speichel neutralisiert Säure und repariert Schmelz in kleinem Maß; Alkohol trocknet den Mund aus · Tipp: Wasser zwischendurch.
  10 KAR Hinter den Kulissen „Was Ihre Zahnbürste nicht schafft" – AHA: Zahnstein ist verkalkter Belag und lässt sich nicht wegputzen · So läuft eine Prophylaxe bei uns (Schritte).
  11 REEL „Kalte Luft, ziehender Zahn?" – AHA (plain words): wenn das Zahnfleisch etwas zurückgeht, liegen winzige Kanälchen frei – sie leiten die Kälte direkt zum Nerv · Tipp: Zahnpasta für empfindliche Zähne, länger als 2 Wochen → abklären.
  12 KAR „Ihre Dritten feiern mit" – AHA: auf Prothesen siedeln Bakterien genauso; normale Zahnpasta kann sie zerkratzen · Tipp: Prothesenbürste, milde Reinigung, nachts nach Anleitung.
  13 REEL „Über 700 Bakterienarten – die meisten sind auf Ihrer Seite" – AHA: Problem ist nicht DIE Bakterien, sondern das Gleichgewicht · Tipp: regelmäßig stören (putzen, Zwischenräume) statt „desinfizieren".
  14 KAR „Was Nelken in der Zahnarztpraxis zu suchen haben" – AHA (plain words): ein Stoff aus dem Nelkenöl steckt tatsächlich in manchen Zahnarzt-Materialien, z. B. in provisorischen Füllungen · aber: Hausmittel ersetzen keine Behandlung; Gewürze in Keksen schaden nicht.
  15 REEL „Wechseljahre spürt man auch im Mund" – AHA (plain words): wenn sich die Hormone verändern, kann der Mund trockener werden und das Zahnfleisch empfindlicher · Tipp: ansprechen, es gibt Hilfe. (Short new angle; Nov series covers depth.)
  16 KAR „Kein Zahnfleischbluten? Bei Rauchern kein Entwarnungs-Zeichen" – AHA: Rauchen verengt Gefäße und kann Bluten verdecken, obwohl Entzündung da ist · Tipp: regelmäßige Kontrolle; Rauchstopp lohnt sich in jedem Alter.
  17 REEL „Zunge putzen? Ja, bitte!“ – AHA: auf der Zunge sitzen viele Bakterien, oft der Grund für Mundgeruch · Tipp: morgens sanft mit Zungenreiniger oder Zahnbürste. (Neda 25.10.: ersetzt das Zahnseide/Bürstchen-Quiz, das ist der Post am 30.11.)
  18 KAR „Krone in der Hand? Bitte kein Sekundenkleber" – empathy first; AHA: Kleber kann Zahn und Krone schädigen · Tipp: Krone aufheben, nicht selbst einkleben, Notdienst ndz.at an Feiertagen.
  19 REEL „Auch Zahnfleisch spürt Stress" – AHA: Studien verbinden Dauerstress mit mehr Zahnfleischentzündung (Abwehr, weniger Pflege, Knirschen) · Tipp: Abendroutine als 2-Minuten-Ruheinsel.
  20 KAR „Ein Lebkuchen ist zahnfreundlicher als ein Bonbon" – AHA: es zählt die Dauer, nicht nur die Menge: Lutschen = minutenlang Säure · Tipp: Süßes lieber einmal genießen als lange lutschen.
  21 REEL Zeitreise „Zahnpasta aus der Tube gibt es erst seit rund 130 Jahren" – AHA: davor Zahnpulver aus Kreide, Asche & Co. · Tipp: Fluoridzahnpasta – heute ein kleines Wunder.
  22 KAR „Ihre Zahnbürste braucht Luft – auch auf Reisen" – AHA: im geschlossenen nassen Etui vermehren sich Keime · Checkliste Reisegepäck (Bürste trocknen lassen, Zahnseide, Prothesendose).
  23 REEL „Warum Käse am Ende des Menüs Sinn macht" – AHA: Käse kann den pH-Wert im Mund anheben und Kalzium liefern (Studie) · Tipp: nach dem Festessen Wasser, Käse, später putzen.
  24 (carousel, sample drafts/advent_24_muster/ – 5 slides: Frohe Weihnachten · Danke für Ihr Vertrauen 2026 · Pause 24.12.–10.01., ab Mo 11. Jänner wieder da (Neda confirmed: online booking via softdent stays open during the holiday) · Notdienst with empathy ("Das ist doppelt unangenehm. Sie müssen nicht bis Jänner warten: …") · Bis bald im neuen Jahr) Frohe Weihnachten & gutes neues Jahr + Praxisurlaub 24.12.2026–10.01.2027 (wieder da ab Mo 11.01.2027) + Notdienst: Neda's source is the Notdienstzentrum Salzburg, https://www.ndz.at (weekends/holidays; in Oct 2026 the site said 14:00–17:00, register in person, no phone booking, info line +43 662 870022). Re-open ndz.at when building and use the current hours; on the slide say "Notdienstzentrum Salzburg … ndz.at". Same for door 18.
- Neda's photo (template/neda.jpg) may appear in hooks; no patients.
- Timeline (UPDATED 26.10.2026 by Neda): the WHOLE December Instagram (doors 1–24, regular Mon/Wed posts, holiday announcement, New Year greeting 31.12.2026) is built in the chat session starting 17.11. and reviewed WITH Neda in the chat on Fri 20.11.2026 (scheduled reminders exist). The scheduled agent does NOT build Advent doors, does NOT create Metricool drafts for December and does NOT send an Advent approval email. Its only Advent job: Sun 15.11. 19:07 run – short BKS email reminding Neda to put any new Advent photos into the Drive folder "Insta Praxisfotos" before 17.11. December status files carry approval_channel "chat-batch" – skip them in the approval check. „Ziemlich sympathisch“ Advent (27.11.) is already done.
- Store each door in `posts/2026-12-<DD>_advent_<n>_<slug>/` with status.json like every post (email_thread_id = the one approval email).
- During the Advent calendar and the practice holiday (1.12.2026–10.01.2027) do NOT prepare normal Mo/Mi or Google posts. Normal preparation resumes with the Tuesday 05.01.2027 19:07 run (prepares Mo 11.01.2027); then the usual rhythm. Doors 8 and 15 overlap with November topics – Neda approved that; write them as short new angles, not repeats.

## Neda's brushing recommendation (25.10.2026 – use in all posts)
- Brush in the morning BEFORE breakfast (mouth closed all night, little saliva, plaque) and in the evening before bed with careful interdental cleaning (floss/interdental brushes) – the most important clean of the day.
- After eating: water; if brushing after a meal, wait about 20–30 minutes (especially after acidic food/drinks). Never claim "no need to wait".
- Evening order (Neda, 26.10.2026): FIRST brush the teeth, THEN clean the interdental spaces, ideally also clean the tongue. After that, nothing more to eat.
- Do not emphasise fluoride in posts (Neda will treat fluoride as its own topic later). Say "Zahnpasta" rather than pushing fluoride.

## Growth strategy (25.10.2026 – Neda's request, full doc: https://claude.ai/artifact/SJYFnxqXHEGo8DxF25rBsQ)
Baseline Oct 2026: ~90 followers, reach per post 23–52 (below follower count), 0 saves, 0 shares, 0 comments. Goal: content people save or send to someone. For every post, before the approval email:
1. **Demand check:** one sentence – which problem or wish of the audience does this answer? Prefer questions patients really ask in the chair (Neda may send them anytime) and Salzburg-local occasions. No answer → pick another topic.
2. **Hook selection:** write 10 hooks using different techniques (curiosity, surprising contrast, specific problem, common mistake, myth, quote from patient life). Rank by clarity, curiosity, relevance; no clickbait, no promises, calm and positive. Use the best; put the runner-up in the approval email as "Alternativni hook: …".
3. **Scene check (reels):** every scene has one job (hook / tension / aha / payoff) and a planned duration; delete anything without a job; the payoff promised by the hook must be delivered. Attention rules still apply (12–17 s, ≤4 scenes).
4. **Save/share test:** answer "Why would someone save this?" and "Who would they send it to?" (e.g. "an alle, die nachts knirschen"). No answer → rework. Every carousel ends (before the close slide) with a **Spickzettel** slide: 3–4 short points worth keeping. Never write "bitte teilen" or engagement bait.
5. **Test card:** in status.json add `"test": {"hypothesis": "...", "metric": "saves|shares|reach|watch_time|view_rate_3s"}` and show it in the approval email in one line. Change only one variable per test (format, hook type, time); a test cycle runs 4 weeks.
6. **Trend filter:** use a trend only by adapting its mechanism (e.g. „Mythos oder Fakt“, „Erwartung vs. Wirklichkeit“, „Zahnarzt im Kino“), never copying another creator; drop anything forced, overused or conflicting with WR-ÖZÄK.
7. Do NOT adopt: daily posting, spoken scripts (no face/voice unless Neda asks), fear or hard "bold opinion" hooks.

## How to build a post
1. Pick the topic from `plan/redaktionsplan.md` (Wednesday: research a fresh study first; you may replace the planned topic if you find a better, recent, Austria-appropriate one).
2. Create `posts/<YYYY-MM-DD>_<slot>_<slug>/spec.json` – copy the structure of `posts/2026-10-21_wussten-sie_naschen/spec.json`. Scene types: `hook` (Neda's photo + headline + sub), `statement` (optional kicker, headline lines, body), `tips` (headline + exactly 3 items), `close` (headline + body + practice card). Keep every headline line short enough to fit (Oswald, ~900 px width; use smaller `size` or `maxw` to force clean breaks).
3. Render (from `template/`):
   - Reel: `python3 make_media.py ../posts/<folder>/spec.json reel ../posts/<folder>/reel.mp4` (~2 min)
   - Carousel: `python3 make_media.py ../posts/<folder>/spec.json carousel ../posts/<folder>/` → `slide_1.jpg … slide_5.jpg`
   - Look at the stills (`preview` mode or the slides) with the Read tool before publishing anything: no overlapping text, no orphan words, nothing cut off. Fix the spec and re-render if needed.
4. Write `caption.txt` in the folder (rules above).
5. `git add`, commit (end message with the attribution lines your session gives you), `git push`. Verify the raw URL returns HTTP 200 (`curl -sI`).
6. Create the Metricool post as a **draft** (`draft: true`, `autoPublish: true`) at the target date 10:00 Europe/Vienna, provider instagram, `instagramData.type` = `REEL` (video) or `POST` (carousel: list all slide URLs in `media`), `isAiGenerated: false` (true only if an AI image of Neda is used). For reels set `videoCoverMilliseconds: 1500`.
6a. **Story twins via Metricool for ALL posts as long as they fit the FREE budget, otherwise for the most important ones (Neda, 20.12.2026 and 09.11.2026 – replaces the 30.10. "no stories" rule).** Each story counts as 1 of the 20 Metricool posts/month (feed + stories together). Plan: feed posts first, then story twins for the most important posts until max. 19 (keep 1 buffer). Prefer: practice/trust posts, strong tips, series highlights, storytelling – skip weak performers. Story = 1080x1920 with the post cover, "Neuer Beitrag" + "Jetzt im Feed ansehen", logo; published shortly after the feed post. Never Facebook via Metricool (Neda shares to Facebook herself). November 2026: 12 feed + Parodontitis-Steckbrief Thu 19.11 + Absage-Karussell Fri 20.11 (statt Kinder-Quiz, verschoben) = 14; stories 9.11, 13.11, 16.11, 23.11, 25.11, 27.11 = 6 → 20 of 20. NOTHING more in November. Story drafts 11.11, 18.11, 30.11 stay drafts.
6b. **Google post (Sunday run only, for Thursday 10:00):** topic from the plan's Google column (practice-oriented: prophylaxis, periodontology, crowns/bridges/dentures, online booking, team). Create a Metricool DRAFT: providers `[{"network":"gmb"}]`, `gmbData: {"type":"publication"}`, German only, 600–1200 characters, no hashtags, no emojis, factual (same advertising rules), ending with "Termin online: termine.softdent.at/zahnaerztin-altstadt". **Never put a phone number in Google post text** (Google removed the 20.10.2026 post and turned off posting for the profile; phone numbers in the post body are a known rejection reason – the profile already has a call button). Attach one image: build a small 2–3-scene spec (hook + statement or close) and render `carousel` mode, use `slide_1.jpg` (push it first). Folder `posts/<date>_google_<slug>/` with its own status.json. Include it in the same approval email as the Wednesday post.
7. Write `status.json` in the folder: `{"date": ..., "slot": ..., "title": ..., "format": ..., "status": "awaiting_approval", "metricool_id": ..., "metricool_uuid": ..., "email_thread_id": ..., "media": [...]}`.
8. Email Neda (Gmail send_message to nedatrivic@gmail.com), subject: `[Insta-Freigabe] <Wochentag DD.MM.> – <Titel>`. Body in BKS, short: what, when, why this topic (1–2 lines, with study source), the media link(s) (raw GitHub URLs – they open in the browser), the full caption, and: "Odgovori sa **OK** i post ide u <dan> u 10:00. Ako želiš promjenu, samo napiši šta." Start the body with the marker line `[Insta-Agent]`.
9. Optionally update the preview page (Artifact tool, `url` above): read it first, add the post (upload media as asset), mark it "wait".

## Approval check (runs 3×/day)
Skip every status.json with `approval_channel` containing "chat" (Neda approves those directly in chat; no email, no reminder).

For every `posts/*/status.json` with `status: "awaiting_approval"` or `"changes_requested"`:
1. Read the Gmail thread (`email_thread_id`). Neda's replies are messages that do NOT start with `[Insta-Agent]`.
2. Reply contains OK / ok / Okay / passt / ja / da / može / super (approval, no change request) → update every Metricool post in that email (Instagram and/or Google) with `draft: false` (keep everything else) via updateScheduledPost; set `status: "scheduled"`; reply in the thread "[Insta-Agent] Zakazano za <dan> u 10:00 ✅".
3. Reply asks for changes → apply them (spec/caption), re-render, push, update the Metricool draft media/text, reply in the thread with the new links and ask for OK again; `status: "awaiting_approval"`.
4. No reply and the post is less than 20 hours away → send one short reminder in the thread (only once: set `"reminded": true`). If still no OK at publish time, it stays a draft and is NOT published. Never publish without OK.
5. Commit and push the status changes.

## Monthly report (first Sunday run of each month)
Use Metricool analytics for the previous month: Instagram (reach, views, saves, shares, follower change, best post, link clicks if available, best posting times) and Google Business Profile (getAnalyticsDataByMetrics: GMEV18 search views, GMEV19 maps views, GMEV21 website clicks, GMEV22 calls, GMEV23 directions, GMEV12 rating; keywords GMKW01/GMKW02 – top 5), each compared with the month before in %. Email Neda a short BKS summary (5–8 lines + one concrete recommendation). After 3 months, check whether Mon/Wed 10:00 is still best and suggest changes.
Also per post (IGRE/IGPO metrics: reach, saves, shares, comments, follows; reels: view rate 3 s IGRE28, retention IGRE27, avg watch time IGRE24) evaluate each `test` card from status.json: what we can confidently conclude, what we can't know yet (small numbers!), and the **3 highest-priority changes** for next month. Write those 3 changes into `plan/redaktionsplan.md` under "Learnings" so later posts follow them. First report with test evaluation: Sunday 6.12.2026 (November tests).

## If something fails
Tell Neda by email (subject starting "[Insta-Agent]") in one or two plain BKS sentences what failed and what she needs to do (e.g. reconnect Instagram in Metricool). Never retry endlessly; never publish without OK.

## Google reviews (Monday 13:07 run)
0. **Data check first:** Google statistics arrive in Metricool with a delay of several days (normal), and reviews can also appear with a delay – on 26.10.2026 this was wrongly read as a broken connection. Query GMEV18/GMEV19 for the last 14 days; only if there are NO rows for more than 7 days, append to digest/pending.md that the Google Business Profile connection in Metricool seems broken (at most once per week). Also check reviews over the last 14 days (not 8), so late-arriving reviews are not missed; skip reviews with replied = true. No new reviews → write nothing.
1. getAnalyticsDataByMetrics(brandId 7264951, last 8 days) with GMRE02 (date), GMRE06 (name), GMRE09 (stars), GMRE04 (replied), GMRE08 (text).
2. For every review with replied = false write a reply suggestion in the review's language (no text → German): 2–3 sentences, warm, signed "Dr. Neda Trivić & Team". NEVER confirm the person is a patient, never mention treatment, diagnosis, appointment or details (zahnärztliche Schweigepflicht); no superlatives. Negative (1–3 stars): neutral, no argument, offer a conversation in the practice/by phone, and put a warning at the top of the email. Reviews from accounts linked to Neda (e.g. "Zubo Team", "Nada Trivic", "Marica Kicusic"): list only, no suggestion.
3. Email Neda (subject "Google profil – recenzije (D. M.)", BKS, ti-forma, plain text): name, stars, short quote, then "Prijedlog odgovora:" with copy-paste text; at the end: replies are published in Metricool → Inbox → Google Business Profile or directly on Google. No new reviews → no email.
4. Never reply to reviews yourself, never change the profile, never delete posts.

## Colour rule for Canva / illustrated posts (Neda, 05.11.2026)
Always use the practice palette – never the bright pastel yellow/coral/blue of the old "Wie alt ist Ihre Zahnbürste" post: cream #F9F7F0, mint #ECF6F6, sage #A9CABB (light #CEE2D8), blush #EFC0B6, slate text #475260, accent red #A62929 only sparingly. Ready backgrounds with soft blobs + dot grids (decor kept away from the text area): template/bg/bg_cream_a2.png, bg_mint_b2.png, bg_cream_c2.png (Canva assets MAHaFJetLXQ, MAHaFJhWpBQ, MAHaFIkrfGE). Practice logo on every slide (template/logo.png, Canva asset MAHaC263L1A). Reference design: Canva DAHaFLCR1KU (Zahnersatz storytelling, 23.11.).

## Accent mix: red / green (Neda, 05.11.2026)
Two looks for the standard photo-layout carousels/reels (template/make_media.py):
- RED (classic): highlighted headline line in Oswald caps, brand red – spec without "accent".
- GREEN: highlighted line in handwriting + sage – spec keys `"accent": [111,150,131], "script_font": "DancingScript%5Bwght%5D.ttf", "script_scale": 1.08` (first used on 23.11.2026, Zahnersatz storytelling).
Neda wants the posts MIXED – sometimes red, sometimes green. When building a month, alternate the two looks (never more than 2 in a row of the same look) and note the look in status.json ("look": "red"/"green"). Already scheduled posts stay as they are. Series with their own look (Advent, Kino, handwritten-letter 4×4) are not affected. In the monthly report compare reach/saves of red vs. green posts.

- Lesson 27.11.2026: When a feed post is reworked, always rework/replace its accompanying story too (or ask) – otherwise the old story goes out alongside the new post.
