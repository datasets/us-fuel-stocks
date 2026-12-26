US stocks of diesel and heating oil fell to 99 million barrels at the end of October 2026, the lowest since May 2003. By 18 December they were back at 115 million. This dataset shows how much gasoline, diesel, jet fuel and other oil the US has in stock, every week since 1990.

## What stands out

- **All US oil stocks are the lowest since spring 2003**: 1,486 million barrels on 18 December 2026, against 1,689 million a year before.
- **Three quarters of that fall came from the government's strategic reserve.** It went from 413 million barrels to 259 million in a year, the lowest in the EIA's weekly figures, which start in 1982.
- **Gasoline fell to 204 million barrels in September 2026**, the lowest since November 2014. In December it was 227 million, about the same as a year before.
- **Jet fuel is not short**: 45 million barrels, the same as a year before.
- **The most oil in stock since 1990 was 2,118 million barrels**, in July 2020.

## Data

- `data/weekly.csv`: one row per week since 1990, in million barrels. A barrel is 42 US gallons (159 litres).

## Caveats

- **Stocks follow the seasons.** Compare a week with the same week a year earlier.
- **It is what is in main storage**: refineries, gas processing plants, pipelines, terminals and tank farms. Fuel at filling stations and in people's tanks is not counted.
- **One total looks wrong at the source.** The two `all_oil` figures for the week to 30 September 2016 are about 31 million barrels lower than their parts. That is the amount of crude oil kept at the wells, which the EIA [stopped counting a week later](https://www.eia.gov/todayinenergy/detail.php?id=28292). We left the figures as published.
- **The weekly figures are estimates** from a [survey of the larger companies](https://www.eia.gov/petroleum/supply/weekly/pdf/wpsr-methodology.pdf), which hold at least 90% of the oil. The EIA's monthly figures are more complete.
- **Propane starts in 2015 and ethanol in June 2010.** Earlier weeks are blank. The EIA has an older propane series that counts more, so we did not join them.

## Source and licence

US Energy Information Administration, [Weekly Stocks](https://www.eia.gov/dnav/pet/pet_stoc_wstk_dcu_nus_w.htm), weeks to 18 December 2026, retrieved 26 December 2026. US government work in the [public domain](https://www.eia.gov/about/copyrights_reuse.php). We kept ten of the columns and gave them plain names.

See also [US diesel prices](https://datahub.io/core/us-diesel-prices), [US gasoline prices](https://datahub.io/core/us-gasoline-prices) and [US oil production](https://datahub.io/core/us-oil-production-weekly).

## Upkeep

Updated weekly: the EIA publishes on Wednesdays, and a job fetches and checks the figures. Figures quoted here and in the chart text are as of 18 December 2026.
