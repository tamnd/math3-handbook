# Data of P4 Stochastic Processes

The programs in `examples/P4` and `figs/P4` read the files in this folder. Five files are CSV files with a header row, comma separators and Unix line ends. The sixth file, `co2_mm_mlo.txt`, keeps the text format of its source. Every file is smaller than 100 KB. All files were fetched on 2026-12-21. Each section below gives the source, the licence, the size and the changes for one file. The last section gives the SHA-256 sum of each file. The Go package in this folder loads each file, and its tests check the numbers that the page "The data of this book" prints.

## la-rain-djf.csv

- Source: the Global Historical Climatology Network - Daily (GHCN-Daily) of NOAA NCEI, version 3.35-upd-2026122018, station file `all/USW00093134.dly`, LOS ANGELES DOWNTOWN/USC, 34.0236 N, 118.2911 W, elevation 54.6 m. DOI 10.7289/V5D21VHZ, https://www.ncei.noaa.gov/pub/data/ghcn/daily/. The database is described by Menne, Durre, Vose, Gleason and Houston (2012).
- Licence: public domain. The data of this station are records of the United States National Weather Service, a work of the United States government. NCEI asks for the citation above.
- Size: 2708 rows, the days from 1 December to the end of February of the 30 winters from 1991/92 to 2020/21. No day is missing, and no value has a quality flag.
- One row: one day, with the date, the precipitation in mm, and the measurement flag of GHCN-Daily. The flag is `T` for a trace, which GHCN-Daily records as 0 mm, and empty otherwise.
- Changes: only the element PRCP of the winter days was kept. The value in tenths of a mm was written in mm, and the source flag and the quality flag were dropped. The source flags of these days are `0`, `W`, `X` and `Z`, all of them United States sources.
- Model: a day is wet when its precipitation is more than 0. The gauge measures in steps of 0.01 inch, so the smallest wet value is 0.3 mm. The two-state chain for wet and dry days is the model of Gabriel and Neumann (1962) for Tel Aviv. Their counts for Tel Aviv are in a closed paper, so the book does not copy them.
- Chapters: 2 and 7.

## clarke1946.csv

- Source: the table of R. D. Clarke, An application of the Poisson distribution, Journal of the Institute of Actuaries 72 (1946), p. 481, DOI 10.1017/S0020268100035435. The numbers were read from the image of the page on Cambridge Core.
- Licence: the file holds 18 numbers of a published table, which are facts and not a work under copyright. The text of the paper is not copied.
- Size: 6 rows, the classes of 0, 1, 2, 3, 4 and 5 or more hits.
- One row: one class, with the number of hits, the number of squares of a quarter square kilometre with that many hits, and the number that Clarke expects under the Poisson law.
- Changes: the table was typed in. The class "5 and over" is written `5+`.
- Chapters: 5.

## earthquakes-m7.csv

- Source: the ANSS Comprehensive Earthquake Catalog (ComCat) of the USGS, query `https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime=1990-01-01&endtime=2020-01-01&eventtype=earthquake&minmagnitude=7&orderby=time-asc`.
- Licence: public domain, a work of the United States government.
- Size: 457 rows, the earthquakes of magnitude 7 or more from 1990 to 2019. 427 have a magnitude from 7 to 7.99 and 30 have a magnitude of 8 or more.
- One row: one earthquake, with the time in UTC, the latitude, the longitude, the depth in km, the magnitude, the type of magnitude, the id in ComCat and the place.
- Changes: only the columns `time`, `latitude`, `longitude`, `depth`, `mag`, `magType`, `id` and `place` were kept. The catalogue can revise an event after the download date.
- Chapters: 5, 7 and 13.

## coal.csv

- Source: the data set `coal` of the R package boot of Canty and Ripley, version 1.3-32, in the CSV copy of the Rdatasets project, https://vincentarelbundock.github.io/Rdatasets/csv/boot/coal.csv. The package takes the data from Hand, Daly, Lunn, McConway and Ostrowski (1994), and the list goes back to Jarrett (1979).
- Licence: Unlimited, the licence of boot.
- Size: 191 rows, the explosions in British coal mines that killed 10 or more men, from 15 March 1851 to 22 March 1962.
- One row: one disaster, with its date as a decimal year. The decimal year is 1851 plus the number of days after 31 December 1850, divided by 365.25. So 1851.2026 is day 74, which is 15 March 1851. Two disasters share the date 6 December 1875.
- Changes: the column of row numbers was removed.
- Chapters: 5 and 13.

## lotka1920.csv

- Source: Table 1 of A. J. Lotka, The extinction of families, I, Journal of the Washington Academy of Sciences 21 (1931), pp. 377-380, last column, in the scan of the Internet Archive, https://archive.org/details/sim_washington-academy-of-sciences-journal_1931-10-04_21_16.
- Licence: the file holds 11 numbers of a published table, which are facts and not a work under copyright. The text of the paper is not copied.
- Size: 11 rows, for 0 to 10 sons.
- One row: the number of sons, and the number out of 10 000 newborn white males in the United States in 1920 who will have that many sons. Lotka computes these numbers from the rates of survival and of births in 1920.
- Changes: the column was typed in from the image of the page. The numbers add up to 9999, as printed. A law of the number of sons comes from dividing by the total, 9999. Lotka also gives a smoothed law in Part II (Lotka 1931b), which the file does not hold.
- Chapters: 8.

## co2_mm_mlo.txt

- Source: the file `co2_mm_mlo.txt` of the NOAA Global Monitoring Laboratory, created 16 December 2026, https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.txt. The months from March 1958 to April 1974 come from C. David Keeling of the Scripps Institution of Oceanography.
- Licence: the header of the file says that the data are made freely available to the public and the scientific community, and asks for credit to NOAA GML and its partners. NOAA GML is part of the United States government.
- Size: 814 months, from March 1958 to December 2025.
- One row: one month, with the year, the month, the decimal date, the monthly mean CO2 in ppm and the mean with the seasonal cycle removed. Then come the number of days of data, the standard deviation of the days and the uncertainty of the mean. A value of -1, -9.99 or -0.99 says that the number is not known. For the 194 months from Scripps, the number of days, the standard deviation and the uncertainty are not known. Some months are filled by interpolation, as the header of the file says. For the NOAA months a negative standard deviation marks them: December 1975 and April 1984. From December 2022 to early July 2023 the data come from Maunakea, after the eruption of Mauna Loa.
- Changes: the rows after December 2025 were removed. The header is kept in full.
- Chapters: 9.

## SHA-256 sums

- `clarke1946.csv`: `c9a52e7db79594ca8182a661e96a1c02b71d43e7319712fb83334745f1508ffb`
- `co2_mm_mlo.txt`: `3b9a6e7cf9ab0c3898ef62910e6a59eb1d98cfd4b163e9af5cd1734f8e627a08`
- `coal.csv`: `73fc13b5804f57defa2c5d17d4af8ac7da4ba6729b0f877511e35b6e99e2768a`
- `earthquakes-m7.csv`: `3c1f580d2734964a48588db534e2854605a41d1c89ed9a8c07cbb2cf1c5a96bc`
- `la-rain-djf.csv`: `8cdf9633a57222395df3bdf63e692df1dc0f982c5cb4c0b20690aee3ed279bc3`
- `lotka1920.csv`: `aa5ca2963669c5297a49520c8021c94a7e5075d2e7226994c263428f19c6582a`
