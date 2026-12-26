During the Civil War the Union paid its bills with paper money that could not be swapped for gold: the greenback. The main issue, legal tender notes, was authorised in February 1862; [notes issued in 1861](https://www.uscurrency.gov/history) had the nickname first. Its price in gold rose and fell with the war news. A greenback dollar bought 35 cents in gold at its worst, in July 1864, and only got back to a full dollar in December 1878, two weeks before the United States went back to paying gold for paper on 1 January 1879. This dataset has the price every trading day from 1862 to 1878.

## What stands out

- **35 cents at the bottom.** On 11 July 1864, with Grant's campaign stalled and Confederate troops at the edge of Washington, a greenback dollar bought between 35 and 36 cents in gold, the lowest of the whole series. It had started 1862 at 99 cents.
- **The war news moved the money.** Between 3 and 9 July 1863, as news came of victory at Gettysburg and the fall of Vicksburg, the greenback rose from 69 to 76 cents.
- **Black Friday, 24 September 1869.** On the day Jay Gould and James Fisk's attempt to corner gold collapsed, the greenback traded anywhere between 62 and 75 cents.
- **Fourteen years back to par.** The greenback was at 69 cents at the end of 1865 and 90 at the end of 1870. It first touched a full dollar on 17 December 1878 and traded there all day on 18 December.

## Data

- `data/greenback-monthly.csv`: for each month from January 1862 to December 1878, the highest and lowest price and the average of the daily midpoints.
- `data/greenback-daily.csv`: the high and low price on each of the 5,170 days with a quotation.

Prices are in gold cents per greenback dollar: 50 means a paper dollar bought half a dollar in gold. Par is 100.

## Method

- **From Mitchell's tables.** The daily highs and lows for the whole period are in Wesley C. Mitchell's Gold, Prices, and Wages under the Greenback Standard (1908), appendix Table 1, which gives the price of greenbacks in gold for every business day of 1862 to 1878. Mitchell took them from Mersereau's American Gold, 1862-1878 (the Gold Exchange's official register), collated with the New York Chamber of Commerce tables; 1878 is from the Chamber of Commerce, checked against the Commercial and Financial Chronicle, and 1 to 11 January 1862 from New York newspapers. Quotations are from the Stock Exchange to 20 June 1864 and the Gold Exchange after that, except early October 1869, when the Gold Exchange was closed after Black Friday. His earlier A History of the Greenbacks (1903) has the 1862-1865 part.
- **Coded by economic historians.** Kristen Willard, Timothy Guinnane and Harvey Rosen keyed the table in for their studies of the greenback market (American Economic Review, 1996; Civil War History, 1995), and EH.net hosts their file, which cites the 1903 book. Spot checks against the 1908 table (the low of 11 July 1864, Black Friday, December 1878) match.
- **Days.** There is a row for every date with a quotation, Monday to Saturday; Sundays have none. The build checks that the file's day-of-week code agrees with the calendar on every row. Quotes before 25 February 1862, when legal tender greenbacks were authorised, are for the paper currency then in use.
- **Monthly average** is the mean of the daily midpoints, (high + low) / 2, rounded half up to 2 decimals; the chart shows it, and the daily file keeps the original values.

## Source and licence

Wesley C. Mitchell, [Gold, Prices, and Wages under the Greenback Standard](https://archive.org/details/goldpricesandwa00mitcgoog) (University of California Publications in Economics, vol. 1, 1908), appendix Table 1; and [A History of the Greenbacks](https://archive.org/details/cu31924013815414) (University of Chicago Press, 1903). Keyed by Willard, Guinnane and Rosen: [Greenback Series](https://eh.net/database/greenback-series/), EH.net ([greenback.txt](https://eh.net/wp-content/uploads/2013/11/greenback.txt)), retrieved 12 December 2026. Checksums in `archive/PROVENANCE.md`.

Licence: public domain. The prices are historical facts, published by Mitchell in 1903 and 1908, and those books are in the public domain in the United States; the coders describe their contribution as only "the labor of coding the data". EH.net's site terms restrict republishing material from the site and systematic retrieval to compile databases; whether they reach a single file of public-domain facts is not settled. We publish because every value is Mitchell's, can be checked against his 1908 table (we spot-checked it) and is free to reuse under US law. Please cite Mitchell (1908) and Willard, Guinnane and Rosen (1996), "Turning Points in the Civil War: Views from the Greenback Market", American Economic Review 86(4): 1001-1018.

This is a frozen snapshot: the series is historical and complete.
