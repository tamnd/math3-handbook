---
title: The data of this book
---

Each process of this book meets a concrete example before it meets a theorem. The example is real public data or simulated data, and the text always says which. This page gives the six real data sets. For each one it gives the source, the size, the licence, what one record means and the chapters that use it. Then it says how the book makes its simulated data. The files are in the folder `examples/P4/data` of the source of the book, with a file `README.md` that gives the changes made to each file and its SHA-256 sum. The Go package `examples/P4/data` reads each file, and its tests check every number that this page prints.

## Winter rain at Los Angeles

Gabriel and Neumann modelled the wet and dry days at Tel Aviv by a Markov chain with two states [@gabrielneumann1962]. Their counts are in a paper that is not open to read, so the book does not copy them. It fits the same model to an open record: the daily precipitation at the station LOS ANGELES DOWNTOWN/USC, with the id `USW00093134`, in the Global Historical Climatology Network Daily of NOAA [@noaaghcnd2026; @menne2012].

The file `la-rain-djf.csv` holds the 2708 days from 1 December to the end of February of the 30 winters from 1991/92 to 2020/21. No day is missing. One record is one day, with the date, the precipitation in mm and a flag `T` for a trace of rain. A day is wet when its precipitation is more than 0. The gauge measures in steps of 0.01 inch, so the smallest wet value is 0.3 mm. The 98 days with a trace count as dry. Of the 2708 days, 536 are wet, a fraction of $0.1979$, and a winter brings on average 236.7 mm of rain.

The chain counts the pairs of consecutive days in the same winter. There are $2708 - 30 = 2678$ such pairs.

| | to a dry day | to a wet day |
| --- | --- | --- |
| from a dry day | 1879 | 269 |
| from a wet day | 265 | 265 |

So a dry day is followed by a wet day with the probability $a = 269/2148 \approx 0.1252$, and a wet day by a dry day with the probability $b = 265/530 = 0.5$. A wet spell lasts 2 days on average. The stationary law of the chain gives wet days the fraction $a/(a + b) \approx 0.2003$, against the observed $0.1979$. The law of the chain approaches its stationary law at the rate $(1 - a - b)^n$, with $1 - a - b \approx 0.3748$. Chapter 2 uses this record for the ergodic theorem, and Chapter 7 uses it for the central limit theorem for chains, through the number of wet days in a winter.

Licence: public domain. The records are those of the United States National Weather Service, a work of the United States government, and NOAA asks for the citation above.

## Flying bombs on London

Clarke divided an area of south London into 576 squares of a quarter of a square kilometre each, and counted the flying bombs that fell on each square [@clarke1946]. The file `clarke1946.csv` holds his table. One record is one class of squares: the number of hits, the number of squares with that many hits, and the number that the Poisson law predicts. The 537 hits give the rate $537/576 \approx 0.9323$ a square.

| hits | 0 | 1 | 2 | 3 | 4 | 5 or more |
| --- | --- | --- | --- | --- | --- | --- |
| squares | 229 | 211 | 93 | 35 | 7 | 1 |
| Poisson law | 226.74 | 211.39 | 98.54 | 30.62 | 7.14 | 1.57 |

The chi-square statistic of the six classes is $1.17$. Chapter 5 uses the table for Poisson point processes in the plane.

Licence: the file holds the numbers of a published table, which are facts and not a work under copyright. The text of the paper is not copied.

## Great earthquakes

The file `earthquakes-m7.csv` holds the 457 earthquakes of magnitude 7 or more in the world from 1990 to 2019, from the catalogue of the United States Geological Survey [@usgs2026]. Of these, 427 have a magnitude from 7 to 7.99, and 30 have a magnitude of 8 or more. One record is one earthquake, with the time in UTC, the latitude, the longitude, the depth in km, the magnitude, the type of magnitude, the id in the catalogue and the place. The 30 years have on average $15.23$ such earthquakes a year, with the sample variance $12.87$. The fewest, 7, came in 2017, and the most, 24, came in 2010. Chapter 5 tests the counts against the Poisson law and the magnitudes as marks, and Chapter 7 uses the times between the earthquakes as a renewal process. Chapter 13 tests the times against a constant rate.

Licence: public domain, a work of the United States government. The catalogue can revise an event after the date of the download, so a new download can differ from the file.

## Disasters in coal mines

The file `coal.csv` holds the dates of the 191 explosions in British coal mines that killed 10 or more men, from 15 March 1851 to 22 March 1962. The list is that of Jarrett [@jarrett1979], in the copy of the R package boot [@canty2025]. One record is one disaster, with its date as a decimal year. The decimal year is 1851 plus the number of days after 31 December 1850, divided by 365.25. Of the 191 disasters, 125 came before 1891. The mean gap between two disasters is 213.4 days, and two disasters share the date 6 December 1875. Chapter 5 uses the dates for a Poisson process with a varying rate, which falls near 1890. An exercise of Chapter 13 tests whether the gaps have one law.

Licence: Unlimited, the licence of the package boot.

## The sons of American men

Lotka computed, from the rates of survival and of births in the United States in 1920, how many sons a newborn white boy will have [@lotka1931]. The file `lotka1920.csv` holds his table: out of 10 000 newborn boys, the number who will have $k$ sons, for $k$ from 0 to 10.

| sons | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| out of 10 000 | 4981 | 2103 | 1270 | 730 | 418 | 241 | 132 | 69 | 35 | 15 | 5 |

The numbers add up to 9999, as Lotka prints them. Dividing by the total, 9999, gives a law of the number of sons. This law gives no son with the probability $0.4981$ and the mean $1.1451$. The mean is more than 1, so a male line has a positive probability to live forever. Its extinction probability, the least root of $f(s) = s$ for the generating function $f$ of the table, is $0.8797$, as Lotka found. Lotka also fitted a smooth law to the table in a second paper [@lotka1931b], which the book does not use. Chapter 8 uses the table for the extinction of family names.

Licence: the file holds the numbers of a published table, which are facts and not a work under copyright. The text of the paper is not copied.

## Carbon dioxide at Mauna Loa

The file `co2_mm_mlo.txt` holds the monthly mean concentration of carbon dioxide in the air at Mauna Loa, Hawaii, in parts per million (ppm), from March 1958 to December 2025 [@noaagml2026]. The months from March 1958 to April 1974 come from C. David Keeling of the Scripps Institution of Oceanography, and the later months from NOAA. One record is one month, with the year, the month, the decimal date, the monthly mean and the mean with the seasonal cycle removed. Then come the number of days of data, the standard deviation of the days and the uncertainty of the mean. A value of $-1$, $-9.99$ or $-0.99$ says that the number is not known.

The file has 814 months with no gap. The first mean is 315.71 ppm and the last is 427.49 ppm. The mean of the twelve months of 1959 is 315.98 ppm, and that of 2025 is 427.35 ppm. For the 194 months from Scripps, the number of days, the standard deviation and the uncertainty are not known. Some months are filled by interpolation, as the header of the file says. For the NOAA months a negative standard deviation marks them, and these are December 1975 and April 1984. From December 2022 to early July 2023 the data come from Maunakea, after the eruption of Mauna Loa. Chapter 9 fits a Gaussian process to the record, with a trend and a seasonal cycle, and predicts the next months.

Licence: the file says that the data are freely available to the public and to science, and asks for credit to NOAA GML and its partners.

## Simulated data

A theorem sometimes needs a known truth: a queue with known rates, a chain with a known stationary law, or a Brownian path. Then the book uses simulated data. Chapter 1 simulates coin tosses and a Gaussian random walk. Chapters 2 and 3 simulate random walks and queues, Chapter 4 shuffles decks of cards, and Chapters 5 to 8 simulate point processes, queues, renewals and branching processes. Chapters 9 to 13 simulate Gaussian processes, Brownian paths and long random walks.

The text, the caption and the program call these data simulated, and each run fixes its seed, so it gives the same numbers each time. A Go program takes a seed and builds its generator as `rand.New(rand.NewPCG(seed, 2026))` from the package `math/rand/v2`, as in P3. A figure program draws with `numpy.random.default_rng(seed)`. So the samples in a figure differ from those of a Go example with the same seed. The text gives the seed and the number of runs, and the tests of each package check the numbers that the text prints.
