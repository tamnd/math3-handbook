---
title: The data of this book
---

Nine public data sets run through this book. Each has a cited source and a licence that allows a copy. The copies are CSV files with a header row, commas and the value `NA` for a missing entry, in the folder `examples/C5/data/`. Each file is smaller than 300 KB. The file `README.md` of that folder records, for each file, the source, the DOI or address, the licence, the date of the download and the SHA-256 sum. The programs of `examples/C5` and `figs/C5` read only these files, so a reader who changes a file sees the change in every number that depends on it. This page says what each data set is and which chapters use it. A chapter that meets a data set for the first time repeats its source, its size and the meaning of one row.

## Iris

The iris data of Fisher and Anderson [@fisher1936; @anderson1935] give four measurements in centimetres of 150 flowers: the length and width of the sepal and of the petal. One row is one flower, with its species, one of setosa, versicolor and virginica, 50 flowers each. The source is the file `bezdekIris.data` of the UCI Machine Learning Repository, DOI 10.24432/C56C76, under the CC BY 4.0 licence. This file corrects the rows 35 and 38 of the older file `iris.data`, and it is the file of A1 Chapter 14. The copy `iris.csv` adds a header and drops the prefix `Iris-` from the species. Chapters 1, 3 and 7 use it.

## Palmer penguins

The penguin data of Gorman, Williams and Fraser [@gorman2014] describe 344 birds of the species Adelie, chinstrap and gentoo on three islands near Palmer Station, Antarctica. One row is one bird, with its species, island, bill length and bill depth in millimetres, flipper length in millimetres, body mass in grams, sex and year. 342 birds have all four body measurements, and 333 of them also have the sex. The source is the file `penguins.csv` of the R package palmerpenguins of Horst, Hill and Gorman, DOI 10.5281/zenodo.3960218, under the CC0 licence. The copy `penguins.csv` is that file, unchanged. Chapters 1, 3, 5, 7 and 8 use it.

## Old Faithful

The geyser data of Azzalini and Bowman [@azzalini1990] give 299 eruptions of the Old Faithful geyser from 1 to 15 August 1985. One row is one eruption, with the waiting time before it and its duration, both in minutes. The source is the data set `geyser` of the R package MASS of Venables and Ripley, under the GPL-2 or GPL-3 licence, in the CSV copy of the Rdatasets project. At night the observers recorded some durations only as short, medium or long, and MASS codes them as 2, 3 and 4 minutes. The copy `geyser.csv` drops the column of row numbers and adds the column `duration_coded`, which is 1 for the 78 coded durations: 23 short, 2 medium and 53 long. The waits are complete. Every use of the durations keeps only the 221 eruptions with a measured duration. Chapters 1 and 8 use it.

## Red wines

The wine data of Cortez, Cerdeira, Almeida, Matos and Reis [@cortez2009] give 1599 red wines of the Vinho Verde region of Portugal. One row is one wine, with 11 chemical measurements, such as the acidity, the sugar and the alcohol, and a quality score from 0 to 10 given by tasters. The source is the file `winequality-red.csv` of the Wine Quality data set of the UCI repository, DOI 10.24432/C56S3T, under the CC BY 4.0 licence. The copy `winequality-red.csv` uses commas in place of semicolons and underscores in place of the spaces in the column names. Chapters 1, 4, 6 and 10 use it.

## Breast tumours

The Wisconsin diagnostic data of Street, Wolberg and Mangasarian [@street1993] describe 569 breast tumours, 212 malignant and 357 benign. One row is one tumour, with an id, the diagnosis `M` or `B`, and 30 measurements of the cell nuclei in an image of a fine needle aspirate. The 30 are the mean, the standard error and the largest value of 10 quantities, such as the radius and the texture. The source is the file `wdbc.data` of the UCI repository, DOI 10.24432/C5DW2B, under the CC BY 4.0 licence. The copy `wdbc.csv` adds a header with the names of the file `wdbc.names`. The 30 measurements separate the two classes by a hyperplane, so the logistic fits of Chapter 5 use the 10 columns of means. Chapters 5 and 11 use it.

## Handwritten digits

The digits of Alpaydin and Kaynak [@alpaydin1998] are the test set of 1797 handwritten digits by writers who do not appear in the training set. The source is the Optical Recognition of Handwritten Digits data set of the UCI repository, DOI 10.24432/C50P49, under the CC BY 4.0 licence. It gives each digit in two forms, and the book keeps both.

- `digits8x8.csv`, from the file `optdigits.tes`: one row is one image of 8 by 8 blocks, with 64 counts from 0 to 16 and the digit. The column `p` followed by the number $8i + j$ holds the block in row $i$ and column $j$, both counted from 0. The copy adds a header. Chapters 3, 5, 9, 10 and 12 use it.
- `digits32-part1.csv` and `digits32-part2.csv`, from the file `optdigits-orig.windep`: the same 1797 digits in the same order as binary bitmaps of 32 by 32 pixels, 899 rows in the first file and 898 in the second. One row is one bitmap as 256 hexadecimal digits, the rows of the bitmap from top to bottom, and the digit. Each count of `digits8x8.csv` is the number of pixels set to 1 in a block of 4 by 4 pixels, and the program that built the files checked this. Chapter 10 uses the bitmaps, since its random projections need many more columns than 64.

## Cars

The Auto MPG data of Quinlan [@quinlan1993] give 398 cars of the model years 1970 to 1982. One row is one car, with its miles per gallon, cylinders, displacement, horsepower, weight, acceleration, model year, origin and name. Six cars lack the horsepower, so 392 rows are complete. The source is the file `auto-mpg.data` of the UCI repository, DOI 10.24432/C5859H, under the CC BY 4.0 licence. The copy `auto-mpg.csv` uses commas, adds a header and writes `NA` for the missing horsepower `?`. Chapters 1, 2, 6 and 8 use it.

## Zachary's karate club

Zachary [@zachary1977] recorded the ties among the 34 members of a university karate club before the club split in two. The source is the function `karate_club_graph` of the Python package NetworkX, under the BSD 3-Clause licence. In `karate-edges.csv` one row is one of the 78 ties, given by the numbers of its two members. In `karate-members.csv` one row is one member, with the club that the member joined after the split. The copy numbers the members from 1 to 34, as the paper does. NetworkX also gives a weight for each tie, but its matrix is not symmetric in 7 pairs, so the copy leaves the weights out. Chapter 9 uses it.

## World cities

The file `cities.csv` gives 20 large cities on six continents from the GeoNames gazetteer [@geonames], file `cities15000`, under the CC BY 4.0 licence. One row is one city, with its name, its country code, its GeoNames id, and its latitude and longitude in degrees. For each name and country the copy keeps the place with the largest population. Chapter 3 uses the distances between the cities for multidimensional scaling.

## Simulated data

Simulated data appear only when a theorem needs a known truth: a sparse vector for the lasso, a small case where the optimal cost of k-means is known, or a matrix of known rank for completion. The text, the caption and the program call such data simulated. The program fixes the seed, so the reader gets the same numbers on each run. Simulated data are not stored in `examples/C5/data/`.
