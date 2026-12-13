# Build log — fridge-light-3am-one-line

Competition: u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d
Gate: /output/entry.txt is UTF-8 text of 1-160 characters, not only whitespace.
Judge: fridge-light voice at 3 a.m., concrete leftover, mumbled excuse,
named blamee at breakfast, final clause turns the line.

## Candidates drafted (first instincts discarded)

Field clichés rejected up front: cold lasagna/tiramisu, "just leveling the
edge", blame the cat/dog, the light as alibi. Drafts considered:

1. Leo's 4 labelled nuggets, "still crispy?", blame Dad — Leo counts them like rent money. (159)
2. Mum's last 2 stuffed peppers, "taking these for Ben", blame Ben — Mum praises his vegetables. (157)
3. Ana's last ube flan, "checking the caramel set", blame Ana — grounded for lying. (158) **Chosen.**
4. Rosa's last two pork lumpia, "saving them from going soggy", blame Marco — Rosa flies home at nine, she counts.
5. Coach eating Ana's cold lumpia, "quality control", blame Marco — you charge clients to resist this.
6. Mia's labelled Tuesday sausage roll, "poison check", blame Dad — empty lunchbox at noon.
7. Marco's last 3 meatballs, "making the tub dishwasher-safe", blame Ana — label said hands off.
8. Priya's book-club Basque cheesecake, "Monday-me was dramatic", blame Tom — eight women at seven.
9. Dad's last oxtail over cold rice, "checking the gravy", blame Uncle Joe — Joe is in Perth.
10. Last two devilled eggs, "saving Nan the embarrassment", blame brother — Nan photographs all twelve.

Chosen line wins on layered specificity (name + exact time + last piece),
an excuse you can hear, blame landing on the food's owner, and a final
clause that escalates the social consequence instead of restating the scene.
It spends 158 of 160 characters.

## Tests

- Kit downloaded, every file's sha256 verified against kit.json (all OK),
  including cli/makefun.mjs.
- Ran main.py twice into separate temp output dirs; outputs byte-identical,
  158 characters, single line, no trailing newline.
- Negative test: validate() rejects blank, multi-line, and >160-char lines.
