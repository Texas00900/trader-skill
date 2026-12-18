# Rynek memecoinów Solany (Phantom / Fomo): stan na 18.12.2026, 16:28 UTC

Źródła: Jupiter Tokens API v2 (toptrending, toptraded i toporganicscore dla 1h/6h/24h oraz recent), GeckoTerminal (trending, top volume, new pools), DexScreener (boosty, profile), pump.fun (live). Phantom i Fomo handlują tym samym on-chainowym rynkiem Solany przez routing agregatorów, więc „to, co dostępne w Phantomie lub Fomo” to w praktyce każdy token Solany z pulą płynności. Próba: 289 najaktywniejszych tokenów, z czego po odfiltrowaniu stocków, RWA, stablecoinów, LST i tokenów użytkowych zostało 170 memecoinów.

## Tło makro
- SOL: $56.7 (−1.1% w 24h), kapitalizacja ok. $33.8B. To głęboki rynek niedźwiedzia.
- Kapitał płynie gdzie indziej. Tokenizowane akcje i RWA (xStocks, Backpack Securities) dominują w rankingu trendów Jupitera, a ich wolumen ($3.3B) jest ~45× większy niż wolumen memów ($73M).
- Łączna kapitalizacja memów w próbie to ok. $1.66B. Top 5 (TRUMP, PENGU, BONK, WIF, DOF) to ~55% tej sumy.

## Struktura rynku
| Segment | n | MCap | Vol 24h | Mediana 24h | Rośnie |
|---|---|---|---|---|---|
| 100M–1B | 5 | 913M | 6.9M | +0.1% | 3/5 |
| 10–100M | 19 | 594M | 21.9M | +1.1% | 14/19 |
| 1–10M | 38 | 127M | 13.5M | +1.0% | 23/38 |
| <1M | 108 | 21M | 30.5M | +37% | 65/88 |

Launchpady: pump.fun ma 113 z 170 tokenów i 66% wolumenu memów. Dalej met-dbc (Meteora), stonk.fun, Raydium LaunchLab, letsbonk, bags. Pumpswap to główna giełda dla memów.

Wiek tokenów: 46 ma mniej niż 1 dzień (40 z nich ma płynność poniżej $10k), 22 ma 1–7 dni, 19 ma 7–30 dni, 31 ma 1–6 miesięcy, a 52 ma ponad 6 miesięcy.

## Jakość wolumenu (najważniejsze)
- Mediana udziału organicznego wolumenu (wg Jupitera) to ok. 4%. Ponad 95% obrotu typowego mema to boty, snipery i market-making.
- Ranking „top volume” GeckoTerminal jest zanieczyszczony. Najwyższe wolumeny pumpswap ($6–36M na pulę) należą do fałszywych pul (GTFS ×20+, NOAF, BYTE, GEN, X Money, AVENGERS, CONSO, TENEO, USQR). Mają płynność ≈ $0, FDV setek milionów lub miliardów, zmiany ceny +10 000% do +6 mld % albo −99.9% i bardzo równe ~2 000 „traderów” na pulę (bundler lub farma botów) albo 10–50 portfeli. To wash-trading i rug-factory. Nie dotykać.
- Organic score: 12 tokenów ma wysoki, 109 średni, a 49 niski.

## Największe memy
| # | Token | Launchpad | MCap | Liq | Vol24h | 1h | 24h | Holders | Organic | Top10 | Wiek(d) | Flagi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | TRUMP | - | 267.10M | 11.16M | 2.08M | +1.0% | -6.6% | 693.85k | 81 | 80% | 700.1 | TOP10 80% |
| 2 | PENGU | - | 251.88M | 1.06M | 804.10k | +0.8% | -0.6% | 560.97k | 79 | 35% | 732.2 | LowLiq |
| 3 | Bonk | - | 170.68M | 5.43M | 3.37M | +0.9% | +0.6% | 1.02M | 91 | 31% | 1317.0 | ok |
| 4 | $WIF | - | 112.92M | 3.38M | 484.79k | +0.6% | +0.1% | 269.24k | 68 | 35% | 1094.9 | LowLiq |
| 5 | DOF | pump.fun | 110.16M | 329.65k | 111.11k | +1.6% | +17.8% | 3.03k | 0 | 10% | 2.0 | LowLiq, LowOrganic |
| 6 | USELESS | letsbonk.fun | 89.34M | 1.63M | 3.15M | +0.9% | +1.1% | 71.83k | 89 | 39% | 587.1 | TOP10 39%, LowLiq |
| 7 | jellyjelly | pump.fun | 73.67M | 2.22M | 4.18M | +4.7% | +2.9% | 33.93k | 65 | 86% | 687.7 | TOP10 86% |
| 8 | Fartcoin | pump.fun | 68.22M | 2.10M | 1.29M | +0.7% | +0.5% | 193.00k | 80 | 32% | 791.4 | ok |
| 9 | Ban | pump.fun | 47.54M | 927.39k | 2.34M | +0.9% | +7.5% | 28.89k | 0 | 61% | 784.1 | TOP10 61%, LowLiq, LowOrganic |
| 10 | STONK | - | 44.82M | 2.00M | 2.34M | +2.6% | +3.2% | 118.17k | 91 | 22% | 147.9 | ok |
| 11 | BOME | - | 30.00M | 8.25M | 581.18k | +0.6% | +0.7% | 93.14k | 58 | 16% | 1007.9 | ok |
| 12 | ZEREBRO | pump.fun | 24.76M | 1.06M | 558.92k | +0.3% | +5.3% | 52.77k | 62 | 28% | 784.4 | ok |
| 13 | POPCAT | - | 23.71M | 2.38M | 167.03k | +1.8% | +0.0% | 141.98k | 64 | 41% | 997.9 | TOP10 41% |
| 14 | MOODENG | pump.fun | 23.71M | 771.02k | 76.00k | +1.8% | +3.5% | 94.06k | 0 | 47% | 829.0 | TOP10 47%, LowOrganic |
| 15 | MEW | - | 22.91M | 5.43M | 118.41k | +0.9% | +0.5% | 158.73k | 49 | 56% | 990.8 | TOP10 56% |
| 16 | BIRB | - | 21.22M | 1.20M | 1.10M | +1.2% | +1.5% | 16.34k | 59 | 84% | 325.2 | TOP10 84% |
| 17 | TROLL | - | 19.23M | 845.17k | 273.45k | +0.9% | -2.1% | 68.71k | 75 | 26% | 607.1 | ok |
| 18 | SPX | - | 18.85M | 1.62M | 332.49k | +0.3% | +1.7% | 82.04k | 74 | 16% | 921.4 | MINT |
| 19 | neet | pump.fun | 18.79M | 845.43k | 195.73k | -2.1% | -6.0% | 36.29k | 69 | 18% | 600.7 | ok |
| 20 | CATE | pump.fun | 16.36M | 932.85k | 651.03k | +1.3% | -6.4% | 142.60k | 75 | 15% | 145.0 | ok |

## Największy wolumen 24h
| # | Token | Launchpad | MCap | Liq | Vol24h | 1h | 24h | Holders | Organic | Top10 | Wiek(d) | Flagi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | jellyjelly | pump.fun | 73.67M | 2.22M | 4.18M | +4.7% | +2.9% | 33.93k | 65 | 86% | 687.7 | TOP10 86% |
| 2 | CLAUDIA | pump.fun | 11.19M | 660.92k | 3.40M | +3.9% | +1.2% | 19.88k | 87 | 20% | 72.6 | ok |
| 3 | Bonk | - | 170.68M | 5.43M | 3.37M | +0.9% | +0.6% | 1.02M | 91 | 31% | 1317.0 | ok |
| 4 | USELESS | letsbonk.fun | 89.34M | 1.63M | 3.15M | +0.9% | +1.1% | 71.83k | 89 | 39% | 587.1 | TOP10 39%, LowLiq |
| 5 | CatFi | pump.fun | 244.71k | 31.28k | 2.48M | +34.8% | +9983.2% | 3.13k | 75 | 23% | 686.2 | ok |
| 6 | STONK | - | 44.82M | 2.00M | 2.34M | +2.6% | +3.2% | 118.17k | 91 | 22% | 147.9 | ok |
| 7 | Ban | pump.fun | 47.54M | 927.39k | 2.34M | +0.9% | +7.5% | 28.89k | 0 | 61% | 784.1 | TOP10 61%, LowLiq, LowOrganic |
| 8 | SAKURA | pump.fun | 723.74k | 108.39k | 2.27M | -20.4% | +317.4% | 4.33k | 83 | 27% | 308.6 | ok |
| 9 | Ollie | pump.fun | 27.34k | 5.54k | 2.26M | -13.0% | +214.8% | 1.04k | 75 | 22% | 0.7 | <24h |
| 10 | KATAKANA | pump.fun | 20.43k | 5.03k | 2.09M | -4.8% | +236.8% | 790 | 71 | 24% | 0.8 | <24h |
| 11 | TRUMP | - | 267.10M | 11.16M | 2.08M | +1.0% | -6.6% | 693.85k | 81 | 80% | 700.1 | TOP10 80% |
| 12 | PINO | pump.fun | 2.49M | 231.05k | 1.60M | -2.7% | -31.4% | 3.62k | 81 | 24% | 79.9 | ok |
| 13 | pixel | pump.fun | 285.27k | 30.88k | 1.49M | -7.1% | +1952.8% | 1.47k | 78 | 18% | 2.0 | ok |
| 14 | SKYNET | stonkfun | 1.97M | 233.33k | 1.46M | -1.5% | -14.0% | 5.75k | 82 | 29% | 100.0 | ok |
| 15 | ARUNIKA | pump.fun | 33.75k | 5.62k | 1.45M | -1.5% | +834.5% | 1.41k | 51 | 14% | 0.6 | <24h |
| 16 | TWO | pump.fun | 2.65M | 263.19k | 1.42M | +2.6% | +9.8% | 12.82k | 80 | 17% | 9.2 | ok |
| 17 | AgenC | pump.fun | 2.95M | 452.66k | 1.42M | +5.1% | -3.9% | 10.93k | 82 | 55% | 296.7 | TOP10 55%, DEV 5% |
| 18 | LAURA | pump.fun | 1.39M | 140.12k | 1.39M | -1.6% | +25.2% | 3.43k | 80 | 23% | 12.9 | ok |
| 19 | katakana | pump.fun | 30.22k | 5.54k | 1.31M | +3.0% | +1807.9% | 670 | 71 | 26% | 787.0 | ok |
| 20 | Fartcoin | pump.fun | 68.22M | 2.10M | 1.29M | +0.7% | +0.5% | 193.00k | 80 | 32% | 791.4 | ok |
| 21 | EARTH | pump.fun | 234.33k | 19.23k | 1.27M | -4.8% | +4668.1% | 1.41k | 74 | 29% | 0.8 | <24h |
| 22 | JOB | pump.fun | 2.31M | 93.31k | 1.13M | -11.2% | +18.8% | 3.06k | 51 | 8% | 51.9 | ok |
| 23 | BIRB | - | 21.22M | 1.20M | 1.10M | +1.2% | +1.5% | 16.34k | 59 | 84% | 325.2 | TOP10 84% |

## Wzrosty / spadki 24h (płynność > $20k)
| # | Token | Launchpad | MCap | Liq | Vol24h | 1h | 24h | Holders | Organic | Top10 | Wiek(d) | Flagi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CatFi | pump.fun | 244.71k | 31.28k | 2.48M | +34.8% | +9983.2% | 3.13k | 75 | 23% | 686.2 | ok |
| 2 | pixel | pump.fun | 285.27k | 30.88k | 1.49M | -7.1% | +1952.8% | 1.47k | 78 | 18% | 2.0 | ok |
| 3 | ADAM | pump.fun | 263.17k | 24.92k | 424.34k | +75.8% | +446.6% | 1.33k | 68 | 25% | 6.5 | ok |
| 4 | SAKURA | pump.fun | 723.74k | 108.39k | 2.27M | -20.4% | +317.4% | 4.33k | 83 | 27% | 308.6 | ok |
| 5 | QUOTA | pump.fun | 659.61k | 62.22k | 738.55k | +17.0% | +175.4% | 3.70k | 68 | 22% | 2.7 | ok |
| 6 | Clude | pump.fun | 441.70k | 37.59k | 36.55k | -0.9% | +88.3% | 3.44k | 0 | 44% | 297.6 | TOP10 44%, LowOrganic, DEV 5% |
| 7 | NOVA | pump.fun | 413.99k | 47.54k | 236.44k | -7.2% | +85.9% | 1.32k | 66 | 23% | 8.8 | ok |
| 8 | GYAT | pump.fun | 326.99k | 44.86k | 58.53k | +34.5% | +77.2% | 8.67k | 52 | 34% | 685.5 | ok |
| 9 | GATO | pump.fun | 770.43k | 46.48k | 29.30k | +25.2% | +72.4% | 10.93k | 56 | 17% | 115.2 | ok |
| 10 | CALYPSO | pump.fun | 241.24k | 40.07k | 186.19k | +13.3% | +59.8% | 3.01k | 64 | 28% | 6.8 | ok |
| 11 | DCTY | pump.fun | 409.75k | 286.96k | 103.89k | +2.7% | +55.3% | 30.29k | 62 | 18% | 61.5 | ok |
| 12 | INSCRIBOOR | met-dbc | 304.53k | 29.17k | 77.33k | +2.4% | +50.8% | 863 | 59 | 23% | 28.8 | ok |
| 1 | WEIGHTS | pump.fun | 63.59k | 23.77k | 196.13k | -3.2% | -55.2% | 2.04k | 65 | 25% | 5.3 | ok |
| 2 | Pikku | pump.fun | 299.48k | 32.86k | 276.08k | -8.1% | -37.1% | 1.36k | 62 | 22% | 10.9 | ok |
| 3 | PINO | pump.fun | 2.49M | 231.05k | 1.60M | -2.7% | -31.4% | 3.62k | 81 | 24% | 79.9 | ok |
| 4 | JIMMY | pump.fun | 134.30k | 26.51k | 77.06k | -3.4% | -28.9% | 3.85k | 60 | 24% | 24.8 | ok |
| 5 | bun | pump.fun | 313.49k | 27.78k | 411.32k | +1.7% | -25.9% | 908 | 64 | 25% | 8.7 | ok |
| 6 | BROK | pump.fun | 565.87k | 71.88k | 536.62k | +8.7% | -24.2% | 3.57k | 70 | 24% | 6.4 | ok |
| 7 | LEAN | met-dbc | 720.64k | 61.96k | 334.59k | +5.0% | -21.9% | 1.36k | 67 | 23% | 20.7 | ok |
| 8 | NIO | pump.fun | 603.07k | 142.31k | 248.96k | -7.9% | -20.6% | 21.85k | 70 | 17% | 64.9 | ok |
| 9 | SANTAHAT | pump.fun | 80.87k | 27.60k | 69.53k | -15.5% | -15.0% | 2.43k | 55 | 17% | 11.0 | ok |
| 10 | SKYNET | stonkfun | 1.97M | 233.33k | 1.46M | -1.5% | -14.0% | 5.75k | 82 | 29% | 100.0 | ok |

## Flagi ryzyka (170 memów)
- 49 ma niski organic score (DOF $110M mcap przy organic 0 i 3k holderów, Ban, MOODENG).
- 34 ma top 10 holderów powyżej 35% (TRUMP 80%, jellyjelly 86%, BIRB 84%, Ban 61%).
- 20 ma aktywny mint authority, a 6 aktywny freeze authority. W tokenach z mostów (SPX) to normalne, w nowych memach to czerwona flaga.
- 12 ma płynność poniżej 3% kapitalizacji, więc wyjście większą pozycją zabija cenę (PENGU $252M mcap / $1.06M liq, WIF).

## Relatywnie „zdrowsze” (organic ≥ 70, top10 < 40%, brak mint/freeze, liq ≥ $300k)
| Token | MCap | Liq | Organic | Top10 | 24h |
|---|---|---|---|---|---|
| PENGU | 252M | 1.06M | 79 | 35% | −0.6% |
| BONK | 171M | 5.43M | 91 | 31% | +0.6% |
| USELESS | 89M | 1.63M | 89 | 39% | +1.1% |
| Fartcoin | 68M | 2.10M | 80 | 32% | +0.5% |
| STONK | 45M | 2.00M | 91 | 22% | +3.2% |
| TROLL | 19M | 845k | 75 | 26% | −2.1% |
| CATE | 16M | 933k | 75 | 15% | −6.4% |
| SI | 12M | 541k | 75 | 19% | −7.2% |
| CLAUDIA | 11M | 661k | 87 | 20% | +1.2% (holderzy +4.4%/24h) |

To filtr higieny, a nie rekomendacja kupna.

## Wnioski
1. Rynek memów jest mały i płaski. Blue-chipy stoją (±1%), a cała zmienność siedzi w mikro-capach poniżej $1M (mediana +37%, ale z ogromnym rozrzutem; tokeny poniżej 1 dnia to loteria z 40/46 pulami poniżej $10k).
2. Narracje dnia to AI i agenci (CLAUDIA, AgenC, SKYNET, CLANKER, LAURA), anime i JP (SAKURA, KATAKANA, katakana), zwierzaki i święta (CatFi, Ollie, Christmas) oraz stonk.fun (STONK, SI, ZCAT).
3. Wolumen nie jest sygnałem. Bez filtra organic score / unique traders / liq rankingi są zdominowane przez boty.
4. Ryzyko koncentracji: największe memy (TRUMP, jellyjelly, BIRB) mają skrajnie skoncentrowaną podaż.

Dane to migawka. Memy zmieniają się w minutach. To nie jest porada inwestycyjna.
