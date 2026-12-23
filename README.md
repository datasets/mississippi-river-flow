In 2019 the Mississippi carried more water past St. Louis than in any other year since the US Geological Survey (USGS) began measuring there in 1933: about 454,000 cubic feet a second on average. That would fill five Olympic swimming pools every second. This dataset gives the river's flow at St. Louis for almost every day since 1861, and its level each morning since 1982.

Updated monthly. The latest reading is from 22 December 2026.

## What stands out

- **2019 and 1993 stand far above the rest.** The average flow was 454,000 cubic feet a second in 2019 and 439,000 in 1993, the year of the Great Flood. The next highest, 2010, had 349,000. The lowest was 1934, with 79,000.
- **The river has carried more water since the 1980s.** From 1981 to 2025 the yearly flow averaged 228,000 cubic feet a second, against 175,000 from 1934 to 1980, about 30% more. The data doesn't show why.
- **The highest daily flow was 1,050,000 cubic feet a second,** on 1 August 1993. The river was at or above the 30-foot flood stage on 147 of the mornings measured that year, and on 138 in 2019.
- **On 21 January 2026 the river had its lowest morning reading since 1989,** 4.5 feet below zero. At other hours it had dipped slightly lower in January 2003 and January 2013. The lowest here is 5.3 feet below, on 26 December 1989.

## Data

- `data/yearly.csv`: one row per year, with the average, lowest and highest flow, the lowest and highest level with their dates, and mornings at flood stage. Start here.
- `data/daily.csv`: one row per day, with the flow and the level.

Flow is the average for the day in cubic feet a second. One cubic foot is about 28 litres. The level is the reading at 8 am, in feet on the St. Louis gauge.

## Caveats

- **Don't compare flows from before 1933 with later ones.** USGS took over in March 1933. For the same river level, its flows were lower than the earlier ones, by up to 24% at high water. Its study says better instruments are the likely reason, so the older figures are probably too high for big floods. [Its own study](https://pubs.usgs.gov/sir/2009/5232/) calls the accuracy of the record before 1933 "questionable". `measured_by` marks those years.
- **A level below zero doesn't mean an empty river.** Zero is a fixed mark on the gauge, not the riverbed.
- **The level isn't a measure of how much water there is.** That study found that the riverbed at St. Louis appeared to be getting lower, and a lower bed can mean a lower level for the same flow.
- **Levels before October 1982 aren't here.** The National Weather Service [lists lower ones](https://water.noaa.gov/gauges/eadm7), such as 6.2 feet below zero in January 1940.
- **8 am readings miss the exact highs and lows.** The river crested at 49.6 feet on 1 August 1993; the 8 am reading was 49.5. The National Weather Service lists lows of 4.6 feet below zero on 1 January 2013 and 4.5 feet below on 16 January 2003.
- **Some days are missing:** October 1861 to September 1862, and a few level readings in most years. A yearly average is given only when every day has a flow.
- **The newest figures can change.** `provisional` marks days USGS hasn't finished checking, and `estimated` marks values it flags as estimates. That is a few flows, for example when there was ice, and nearly every level before late April 1997.

## Source and licence

Source: US Geological Survey, National Water Information System, site [07010000](https://waterdata.usgs.gov/monitoring-location/USGS-07010000/), Mississippi River at St. Louis, Missouri, from its [Water Data API](https://api.waterdata.usgs.gov/), retrieved 23 December 2026. Flood stage is the [National Weather Service's](https://water.noaa.gov/gauges/eadm7).

Licence: US public domain, as a work of the federal government. USGS asks for [credit](https://www.usgs.gov/information-policies-and-instructions/copyrights-and-credits). We worked out the yearly figures, and USGS hasn't checked them.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/mississippi-river-flow/blob/main/.github/workflows/update.yml) downloads the full record on the 3rd of each month. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only, no key).
