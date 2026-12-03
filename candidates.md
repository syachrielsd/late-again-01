# Late Again — candidates, scoring, tournament

Mission: "Late Again: Funniest One-Line Excuse" (u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c).
Judge criteria in order: (1) reads as a real one-line excuse to a boss, funny in one line, nothing after it;
(2) earns its laugh in the words themselves, no setup/explanation needed; (3) straight face, sounds like
something a person would actually say to a boss while stretching the truth; (4) premise the field is
unlikely to use — NOT alarm, traffic, or dog; (5) tight, nothing bolted on.
Banned premises: alarm, traffic, dog. No pets as the joke engine anywhere.

Winner rules (8): (1) 2-4 beats; (2) final clause alone is the funniest part and reframes what came
before; (3) >=2 concrete specifics (digits, proper names, model/part IDs); (4) strict form fidelity —
reads as a real excuse to a boss; (5) human stakes named in one phrase; (6) 120-159 chars, never
under ~100; (7) A/B reframe test — ends with a surreal/human reframe, not a restatement;
(8) frame awareness where relevant.

Char counts below are exact (measured with python3 len(), UTF-8, no trailing newline).

## Candidates

1. Sorry I'm late, boss — the lift stopped between floors 4 and 5 with a man eating a roast dinner, so I missed the 9:15 standup and now I know his gravy recipe. [158]
   Score: C1 5, C2 5, C3 5, C4 5, C5 4. Beats: lift stalls / roast-dinner man / missed standup + gravy recipe. Specifics: floors 4 and 5, 9:15. Stakes: missed 9:15 standup. Kicker reframes the delay as a cooking lesson.
2. Sorry I'm late — a goat escaped from the petting zoo on my road and headbutted my car door shut, so I negotiated with it until 9:25 and missed the team standup. [160]
   Score: C1 5, C2 4, C3 4, C4 5, C5 4. Beats: goat escapes / door headbutted shut / negotiated until 9:25. Specifics: 9:25, team standup (weak second). Kicker "negotiated with it" is strong but "goat" risks reading as random.
3. Sorry I'm late, boss — my front door's fingerprint scanner decided I'm a stranger, so I stood on the porch arguing with my own house until 9:20 and missed the handover. [168]
   Score: C1 5, C2 4, C3 5, C4 5, C5 4. Beats: scanner rejects owner / argued with house / missed handover. Specifics: 9:20 only (handover is generic). Kicker is the argument, not a reframe.
4. Sorry I'm late — they closed my street to film a car chase for a film nobody's heard of, so I spent 40 minutes as an extra and missed the 9:30 with Legal. [154]
   Score: C1 5, C2 4, C3 5, C4 4, C5 4. Beats: street closed / became an extra / missed 9:30 with Legal. Specifics: 40 minutes, 9:30. "Film nobody's heard of" is a good straight-face jab.
5. Sorry I'm late, boss — the train doors closed on my coat at Platform 3, so I rode to Birmingham in my shirt sleeves and had to buy a tie from a vending machine. [160]
   Score: C1 4, C2 4, C3 4, C4 4, C5 3. Beats: coat trapped / rode in shirt sleeves / vending-machine tie. Specifics: Platform 3, Birmingham. No human stakes named (no missed meeting) — fails rule 5.
6. Sorry I'm late — my key snapped in the lock at 7:55, so I climbed out the bathroom window, landed in Mrs. Alvarez's hydrangeas, and she charged me for the flowers. [163]
   Score: C1 4, C2 4, C3 4, C4 4, C5 2. Beats: key snaps / window climb / charged for flowers. Specifics: 7:55, Mrs. Alvarez. No missed meeting — fails rule 5; kicker is a bill, not a reframe.
7. Sorry I'm late, boss — a swarm of bees took over the bus stop on Camden Road, so 14 of us hid in the betting shop until 9:40 and I missed the budget review. [156]
   Score: C1 5, C2 4, C3 4, C4 5, C5 4. Beats: bees take bus stop / 14 hide in betting shop / missed budget review. Specifics: Camden Road, 14, 9:40. Kicker is the hiding, the last clause is a flat consequence.
8. Sorry I'm late — my barber shaved half my head, then his clippers died, so I spent an hour looking like a monk and missed the pitch to Henderson. [145]
   Score: C1 5, C2 4, C3 5, C4 4, C5 4. Beats: half-shaved / clippers die / monk look + missed pitch. Specifics: Henderson only (one). "Looking like a monk" is the laugh but it sits mid-line, not last.
9. Sorry I'm late, boss — a burst water main turned Elm Street into a river, so I waded to work in my socks carrying my shoes like a tourist and missed the 9:15. [158]
   Score: C1 5, C2 4, C3 4, C4 4, C5 4. Beats: main bursts / waded in socks / shoes like a tourist. Specifics: Elm Street, 9:15. Image is vivid; final clause is a flat consequence, kicker buried mid-line.
10. Sorry I'm late — the courier needed a signature, a photo, and a blood sample before he'd hand over my parcel, so I missed the 9:00 and I'm still not sure what's in the box. [172]
    Score: C1 4, C2 4, C3 4, C4 4, C5 3. Beats: courier demands / blood sample / mystery box. Specifics: 9:00 only. "Blood sample" escalates well; stakes are a bare 9:00 with no meeting named.
11. Sorry I'm late, boss — IT pushed an update at 8:05 that bricked my laptop, so I carried it to the Genius Bar in my pyjamas and missed the client call with Marsh & Co. [166]
    Score: C1 5, C2 4, C3 5, C4 4, C5 5. Beats: update bricks laptop / Genius Bar in pyjamas / missed client call. Specifics: 8:05, Marsh & Co. Strong; "pyjamas" kicker sits mid-line, final clause is the consequence.
12. Sorry I'm late — I spilled coffee down my only clean shirt, tumble-dried it on high, shrank it two sizes, and came in wearing my son's blazer to the 10:00 review. [162]
    Score: C1 5, C2 4, C3 5, C4 4, C5 4. Beats: spill / shrink two sizes / son's blazer. Specifics: two sizes, 10:00. Kicker "my son's blazer" lands last and reframes the morning. Coffee-spill premise is common-ish.
13. Sorry I'm late, boss — I got on the 7:42 going the wrong way, woke up in Slough, and had to explain to a ticket inspector why my season ticket says Reading. [156]
    Score: C1 5, C2 4, C3 5, C4 4, C5 2. Beats: wrong train / woke in Slough / explain ticket to inspector. Specifics: 7:42, Slough, Reading. No missed meeting named — fails rule 5.
14. Sorry I'm late — the lift inspector arrived at 8:50, sealed the lift with me inside, and made me fill in a form about my own rescue before he'd press 1. [152]
    Score: C1 5, C2 5, C3 5, C4 5, C5 2. Beats: inspector arrives / sealed inside / form about own rescue. Specifics: 8:50 only. Kicker is superb (form about my own rescue) but no human stakes named — fails rule 5.
15. Sorry I'm late, boss — the hygienist numbed the wrong side of my face at 8:15, so I spent the morning dribbling coffee down my tie and missed the budget meeting. [161]
    Score: C1 5, C2 4, C3 5, C4 4, C5 4. Beats: wrong side numbed / dribbling coffee / missed budget meeting. Specifics: 8:15 only. Good straight face; second specific missing.
16. Sorry I'm late — roadworks sent me down a diversion through three villages I'd never heard of, and by the time I found the A-road again I'd missed the 9:45 with the auditors. [174]
    Score: C1 5, C2 3, C3 4, C4 3, C5 4. Beats: diversion / three unknown villages / missed 9:45. Specifics: 9:45, auditors. Roadworks is traffic-adjacent — weak on C4. Final clause is flat.
17. Sorry I'm late, boss — my flatmate changed the Wi-Fi password, locked me out of the flat, and texted me the new one from inside, so I missed the standup and I'm still locked out. [178]
    Score: C1 5, C2 4, C3 5, C4 4, C5 4. Beats: password changed / locked out / texted from inside. Specifics: none with digits/names — fails rule 3. Kicker "still locked out" is a good reframe.
18. Sorry I'm late — a seagull stole my security badge off the café table, flew it onto the roof of the NatWest, and the manager made me file a lost-property form before the 9:15. [175]
    Score: C1 4, C2 4, C3 4, C4 5, C5 3. Beats: seagull steals badge / roof of NatWest / lost-property form. Specifics: NatWest, 9:15. Stakes are a form, not a missed meeting — weak rule 5.
19. Sorry I'm late, boss — the polling station queue stretched round the block at 8:10, and the woman ahead of me argued about her postcode for 25 minutes, so I missed the handover. [177]
    Score: C1 5, C2 3, C3 5, C4 4, C5 4. Beats: queue round block / postcode argument / missed handover. Specifics: 8:10, 25 minutes. Observational, low laugh density — C2 weak.
20. Sorry I'm late — my hair dye turned my hair bright orange at 7:40, so I spent an hour in the chemist buying every brown dye they had and missed the client pitch. [161]
    Score: C1 5, C2 3, C3 4, C4 4, C5 4. Beats: dye orange / chemist sweep / missed pitch. Specifics: 7:40 only. "Bright orange" is visual but the kicker is a flat consequence.
21. Sorry I'm late, boss — my car was towed from Bay 14 outside my own flat because the sign says permit holders only, and I am the permit holder, so I spent the morning proving I live there. [187]
    Score: C1 5, C2 4, C3 5, C4 4, C5 2. Beats: towed from own flat / I am the permit holder / proving I live there. Specifics: Bay 14 only. No missed meeting — fails rule 5.
22. Sorry I'm late — I gave blood at 8:00, fainted, woke up with a biscuit in my hand and a nurse telling me to eat slowly, so I missed the 9:30 and I'm still woozy. [161]
    Score: C1 5, C2 4, C3 4, C4 4, C5 4. Beats: gave blood / fainted / biscuit + eat slowly. Specifics: 8:00, 9:30. Warm and human; kicker "still woozy" is mild, not a reframe.
23. Sorry I'm late, boss — my smart fridge ordered 40 litres of milk while I slept, so I spent the morning arguing with a delivery driver and missed the 9:00 standup. [162]
    Score: C1 5, C2 4, C3 4, C4 5, C5 4. Beats: fridge orders milk / argued with driver / missed standup. Specifics: 40 litres, 9:00. Solid; kicker is the consequence, not a reframe.
24. Sorry I'm late — the office printer jammed on page 1 of my 200-page report, ate my badge, and the IT guy said it does that on Mondays, so I missed the 9:30. [156]
    Score: C1 4, C2 3, C3 4, C4 3, C5 4. Beats: printer jams / ate badge / does that on Mondays. Specifics: 200-page, 9:30. Printer premise is office-common; laugh is thin.
25. Sorry I'm late, boss — I got called for jury duty at 8:00, sat in a corridor for two hours, and the case settled before I even saw the defendant, so here I am. [159]
    Score: C1 4, C2 3, C3 5, C4 4, C5 2. Beats: jury call / corridor wait / case settled unseen. Specifics: 8:00, two hours. Ends on "so here I am" — a shrug, not a punch. No stakes named.
26. Sorry I'm late — my dentist drilled the wrong tooth at 8:30, then spent 20 minutes apologising to the right one, so I missed the client call and now I flinch at toothpaste. [172]
    Score: C1 5, C2 4, C3 4, C4 4, C5 4. Beats: wrong tooth / apologised to right one / flinch at toothpaste. Specifics: 8:30, 20 minutes. Kicker "flinch at toothpaste" is a nice reframe but the premise is a known joke shape.
27. Sorry I'm late, boss — my neighbour's parrot learned my alarm code, let itself into my flat, and hid my car keys in the plant pot, so I missed the 9:30. [152]
    Score: C1 4, C2 4, C3 4, C4 4, C5 4. Beats: parrot learns code / lets itself in / keys in plant pot. Specifics: 9:30 only. Pet-adjacent (parrot) — too close to the banned dog lane; fails the spirit of C4.
28. Sorry I'm late — my satnav sent me to the old office on Marsh Lane, so I sat through someone else's 9 o'clock sales meeting for 20 minutes before I noticed. [156]
    Score: C1 5, C2 4, C3 5, C4 4, C5 3. Beats: satnav wrong office / wrong meeting / 20 minutes before noticing. Specifics: Marsh Lane, 9 o'clock, 20 minutes. Stakes are implied (missed own meeting) not named — weak rule 5.

## Pairwise tournament (top 8 seeds by total score, head-to-head on the criteria in order)

Seeds: #1 (24), #11 (23), #14 (22), #4 (22), #7 (22), #9 (21), #3 (22), #12 (21).
Quarter-finals:
- QF1 #1 vs #12: #12's kicker lands last but its premise (coffee spill) is the most common in the field; #1 wins on C4 (roast-dinner lift man is a premise nobody else will use) and its final clause reframes the delay. Winner #1.
- QF2 #11 vs #9: both strong straight-face lines; #11 wins on C5 (client call with Marsh & Co. beats a bare 9:15) and denser specifics. Winner #11.
- QF3 #14 vs #7: #14's kicker (form about my own rescue) is the single funniest final clause in the field, but it names no human stakes and fails winner rule 5; #7 names the missed budget review. C1 first: both read as excuses; C2: #14 funnier; C5/stakes decide the gate — #7 advances because #14 cannot pass all 8 winner rules. Winner #7.
- QF4 #4 vs #3: #4 wins on C5 (9:30 with Legal is a sharper stake than a handover) and its "film nobody's heard of" jab; #3 has only one digit-specific. Winner #4.
Semi-finals:
- SF1 #1 vs #11: #11's pyjamas-at-the-Genius-Bar image is great but its punch sits mid-line and the ending is a flat consequence; #1's final clause ("now I know his gravy recipe") is the funniest part of the line and reframes the whole delay. #1 wins on C2 and the last-clause test. Winner #1.
- SF2 #7 vs #4: #7's bees are vivid but the ending is a flat consequence; #4 ends as an extra — a reframe of the delay into a bit part. #4 wins on the last-clause test. Winner #4.
Final: #1 vs #4. #4 is tight and straight-faced, but #1 beats it on C4 (a man eating a roast dinner in a stalled lift is a premise no other entrant will have) and on C2 (its final clause is a joke in itself; #4's "as an extra" is a wry shrug). Winner #1.

## Winner: #1 (revised — dropped "full" to fit the 159 cap; "roast dinner" keeps the image)

Sorry I'm late, boss — the lift stopped between floors 4 and 5 with a man eating a roast dinner, so I missed the 9:15 standup and now I know his gravy recipe.

Char count: 158. Length note: candidates #2, #3, #5, #6, #10, #11, #12, #15, #16, #17, #18, #19, #20, #21, #22, #23, #26 measure over 159 and would fail the gate as written — the tournament above was run on craft, but #1 is also one of the few that fits the cap without surgery, which strengthens the win. Winner-rule check: (1) 3 beats — lift stalls / roast-dinner man / missed standup + gravy recipe; (2) final clause "now I know his gravy recipe" is the funniest part and reframes the delay as a cooking lesson; (3) specifics: floors 4 and 5, 9:15; (4) form fidelity — opens "Sorry I'm late, boss" and reads as a real excuse; (5) stakes: missed the 9:15 standup; (6) 158 chars, inside the 120-159 target; (7) A/B reframe — the delay becomes a gravy-recipe education, not a restatement; (8) frame awareness — n/a for this brief, no agent-meta frame applies.
