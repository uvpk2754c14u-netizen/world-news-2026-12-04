# The World in Focus

[make.fun bounty: Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204)

A deterministic Python 3.13 program that writes a square editorial summary
of 16 stories published on 4 December 2026. Its source set is restricted to
BBC News, CNN, NPR, The Guardian, and The New York Times.

The visual hierarchy gives one lead story room for context, three numeric
developments a quick scan, and the remaining stories a compact world desk.
Source numbers on the image match the references below.

## Run the entry

The contest entry uses only the Python standard library. It copies the
committed `entry.png` byte-for-byte to `/output/entry.png`; it makes no
network requests and does not depend on installed fonts or imaging packages.
For local testing, set an output folder:

```powershell
$env:MAKEFUN_OUTPUT_DIR = "out"
python main.py
```

The output is 1024 x 1024 and under 1 MiB. Since the entry copies the same
committed bytes on every run, output is deterministic.

## Regenerate the artwork

`render_image.py` is an optional Pillow-based source renderer. To rebuild the
committed artwork, install its optional dependency and write into the
repository root:

```powershell
python -m pip install -r requirements.txt
$env:MAKEFUN_OUTPUT_DIR = "."
python render_image.py
```

It uses Arial when available, with DejaVu Sans and Liberation Sans fallbacks.
The contest runner only needs `main.py` and `entry.png`.

The `.makefun/owner.json` file declares the public wallet that owns this
entry.

## Editorial notes

- **01 Sarov:** The BBC account says five people died in an explosion at a
  conventional-munitions production site within a nuclear research complex.
  Officials said radiation levels were normal and no threat to people or the
  environment was reported. This image does not describe the blast as a
  nuclear accident.
- **02 US jobs:** CNN's official homepage headline on 4 December reported a
  loss of 6,000 jobs, not the 92,000 figure in the earlier draft. The CNN
  article page timed out during this check; the card marks this limitation.
- **03 Tuam:** BBC reported 21 additional infant remains in its latest
  excavation update, bringing the reported total to 130.
- **04 Nepal:** The NYT headline says the official death toll from the summer
  floods rose past 5,000.
- **13 Kenya:** The Guardian says the conservancy director had not been
  charged at publication. The 17 rhino deaths are reported separately from
  his arrest.

Headlines are paraphrased. Claims and counts retain the qualification used by
the reporting where material. This is an editorial snapshot, not an exhaustive
or independently reported account of the day.

## Source articles

01. **Russia / Sarov** - BBC News, [Five killed in explosives accident at
    Russian nuclear centre, officials say](https://www.bbc.co.uk/news/articles/c8zx9325q13eo);
    NYT, [Blast at a Top Russian Nuclear Weapons Center Kills 5, Officials Say](https://www.nytimes.com/2026/12/04/world/europe/russia-sarov-nuclear.html).
02. **US jobs** - CNN, [The US economy unexpectedly lost 6,000 jobs in November](https://www.cnn.com/2026/12/04/economy/us-jobs-report-november).
03. **Tuam excavation** - BBC News, [More infant remains recovered at former mother-and-babies home](https://www.bbc.co.uk/news/articles/c6jrezve7yw5o).
04. **Nepal flood death toll** - NYT, [Nepal's Official Death Toll From Summer Floods Rises Past 5,000](https://www.nytimes.com/article/nepal-tibet-flood-death-toll.html).
05. **Black Sea shipping** - NYT, [Attacks on Black Sea Shipping Threaten Global Food Supplies](https://www.nytimes.com/2026/12/04/world/europe/russia-ukraine-grain-black-sea.html).
06. **Iraqis recruited to fight for Russia** - NPR, [They left Iraq for a better life. They died on the front lines of Russia's war](https://www.npr.org/2026/12/04/nx-s1-6060506/iraq-russia-ukraine-war-mercenaries).
07. **AI chip-smuggling claims at a Senate hearing** - BBC News, [Jensen Huang says AI chips were smuggled into China in bruising Senate hearing](https://www.bbc.co.uk/news/articles/cmrrgn7k29wdo).
08. **Woolworths ruling** - BBC News, [Australian grocery giant Woolworths misled customers with fake discounts, court rules](https://www.bbc.co.uk/news/articles/ckgj3wdp62glo).
09. **New York e-bike restrictions** - BBC News, [New York City to ban fast e-bikes after fatal crashes](https://www.bbc.co.uk/news/articles/c3rrgnj48p05o).
10. **Nobel committee chair** - NPR, [Head of Nobel Peace Prize committee won't get second term in rare move](https://www.npr.org/2026/12/04/nx-s1-6064747/head-nobel-peace-prize-ousted).
11. **Canada climate target** - BBC News, [Carney abandons 2030 climate target as his major projects bill advances](https://www.bbc.co.uk/news/articles/cmdx1jkl51wlo) (updated 4 December); The Guardian, [Carney ditches Canada's 2030 emissions target](https://www.theguardian.com/world/2026/dec/04/canada-2030-emissions-target-ditched-mark-carney-canadian-politics).
12. **Venezuela** - BBC News, [Exiled opposition leader Edmundo Gonzalez returns to Venezuela](https://www.bbc.co.uk/news/articles/c3702117kdj5o); NPR, [Edmundo Gonzalez, Venezuela's election winner, returns from exile in Spain](https://www.npr.org/2026/12/04/nx-s1-6064742/edmundo-gonzalez-venezuela-return).
13. **Hong Kong murder trial** - BBC News, [Hong Kong influencer Abby Choi's ex-husband and in-laws convicted of her brutal murder](https://www.bbc.co.uk/news/articles/ckm2my74gn6ro).
14. **Kenya conservation** - The Guardian, [Arrest of wildlife reserve head sparks debate over conservation in Kenya](https://www.theguardian.com/environment/2026/dec/04/justin-heath-ol-pejeta-conservancy-kenya-arrested-rhino-deaths-aoe).
15. **Billionaire wealth** - BBC News, [Number of billionaires hits record high, banking giant says](https://www.bbc.co.uk/news/articles/cm742wxl49p1o).
16. **Spain amnesty scheme** - NYT, [Spain Let 1 Million Migrants Apply for Amnesty. This Is the Story of One.](https://www.nytimes.com/2026/12/04/world/europe/spain-immigrant-sanchez-legalization.html).
