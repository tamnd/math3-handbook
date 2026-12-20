# Data of C5 Data Analysis

The programs in `examples/C5` and `figs/C5` read the files in this folder. Each file is a CSV file with a header row, comma separators and Unix line ends. Every file is smaller than 300 KB. A missing value is `NA`. All files were fetched on 2026-12-20. Each section below gives the source, the licence, the size and the changes for one file. The last section gives the SHA-256 sum of each file.

## iris.csv

- Source: the Iris data set of the UCI Machine Learning Repository, file `bezdekIris.data`, the corrected copy of Fisher's table (Fisher 1936, Anderson 1935). DOI 10.24432/C56C76, https://archive.ics.uci.edu/dataset/53.
- Licence: CC BY 4.0.
- Size: 150 rows, 4 measurements in cm and the species.
- One row: one flower.
- Changes: a header row was added, and the prefix `Iris-` was removed from the species names.
- Chapters: 1, 3 and 7.

## penguins.csv

- Source: the R package palmerpenguins of Horst, Hill and Gorman, file `inst/extdata/penguins.csv`, from the data of Gorman, Williams and Fraser (2014). DOI 10.5281/zenodo.3960218, https://github.com/allisonhorst/palmerpenguins.
- Licence: CC0.
- Size: 344 rows. 342 rows have all four body measurements, and 333 rows also have the sex.
- One row: one bird, with species, island, bill length and depth in mm, flipper length in mm, body mass in g, sex and year.
- Changes: none. The file is the source file, byte for byte.
- Chapters: 1, 3, 5, 7 and 8.

## geyser.csv

- Source: the data set `geyser` of the R package MASS of Venables and Ripley, from Azzalini and Bowman (1990), in the CSV copy of the Rdatasets project, https://vincentarelbundock.github.io/Rdatasets/csv/MASS/geyser.csv.
- Licence: GPL-2 or GPL-3, the licence of MASS.
- Size: 299 rows, the eruptions of Old Faithful from 1 to 15 August 1985.
- One row: one eruption, with the wait before it in minutes and its duration in minutes.
- Changes: the column of row numbers was removed, and a column `duration_coded` was added. The source recorded some durations at night only as short, medium or long, and MASS codes them as 2, 3 and 4 minutes. `duration_coded` is 1 for each duration of exactly 2, 3 or 4 minutes, which gives 78 coded rows: 23 short, 2 medium and 53 long. Every use of the durations keeps only the 221 rows with `duration_coded` equal to 0.
- Chapters: 1 and 8.

## winequality-red.csv

- Source: the Wine Quality data set of the UCI Machine Learning Repository (Cortez, Cerdeira, Almeida, Matos and Reis 2009), file `winequality-red.csv`. DOI 10.24432/C56S3T, https://archive.ics.uci.edu/dataset/186.
- Licence: CC BY 4.0.
- Size: 1599 rows, 11 chemical measurements and a quality score from 0 to 10.
- One row: one red wine.
- Changes: the separator was changed from `;` to `,`, and the spaces in the column names were changed to `_`.
- Chapters: 1, 4, 6 and 10.

## wdbc.csv

- Source: the Breast Cancer Wisconsin (Diagnostic) data set of the UCI Machine Learning Repository (Street, Wolberg and Mangasarian 1993), file `wdbc.data`. DOI 10.24432/C5DW2B, https://archive.ics.uci.edu/dataset/17.
- Licence: CC BY 4.0.
- Size: 569 rows, 212 malignant and 357 benign.
- One row: one tumour, with an id, the diagnosis `M` or `B`, and 30 measurements of the cell nuclei. These are the mean, the standard error and the mean of the three largest values of 10 quantities.
- Changes: a header row was added, with the names of the file `wdbc.names`.
- Note: the 30 measurements separate the two classes by a hyperplane, so the logistic fits of Chapter 5 use the 10 columns that end in `_mean`.
- Chapters: 5 and 11.

## digits8x8.csv

- Source: the Optical Recognition of Handwritten Digits data set of the UCI Machine Learning Repository (Alpaydin and Kaynak 1998), file `optdigits.tes`. DOI 10.24432/C50P49, https://archive.ics.uci.edu/dataset/80.
- Licence: CC BY 4.0.
- Size: 1797 rows, 64 pixel counts from 0 to 16 and the digit.
- One row: one image of 8 by 8 pixels. Pixel `p(8i+j)` is in row i and column j, counted from 0.
- Changes: a header row was added.
- Chapters: 3, 5, 9, 10 and 12.

## digits32-part1.csv and digits32-part2.csv

- Source: the same data set, file `optdigits-orig.windep.Z`, the writer-independent test set as binary bitmaps of 32 by 32 pixels.
- Licence: CC BY 4.0.
- Size: 899 rows in part 1 and 898 rows in part 2, the same 1797 digits as `digits8x8.csv` in the same order.
- One row: one bitmap as 256 hexadecimal digits and the digit. The 1024 bits of the bitmap are its rows from top to bottom, each row from left to right, with the first bit as the highest bit.
- Changes: the bitmaps were packed into hexadecimal digits and split into two files. The counts of 1 bits in the 4 by 4 blocks of each bitmap give the row of `optdigits.tes`, which the build program checked.
- Chapter: 10.

## auto-mpg.csv

- Source: the Auto MPG data set of the UCI Machine Learning Repository (Quinlan 1993), file `auto-mpg.data`. DOI 10.24432/C5859H, https://archive.ics.uci.edu/dataset/9.
- Licence: CC BY 4.0.
- Size: 398 rows. 6 rows lack the horsepower.
- One row: one car, with miles per gallon, cylinders, displacement, horsepower, weight, acceleration, model year, origin and name.
- Changes: the separators were changed to commas, a header row was added, and the missing horsepower `?` was changed to `NA`.
- Chapters: 1, 2, 6, 8 and 11.

## karate-edges.csv and karate-members.csv

- Source: Zachary (1977), as the function `karate_club_graph` of NetworkX gives it, in the file `networkx/generators/social.py`, https://github.com/networkx/networkx.
- Licence: BSD 3-Clause, the licence of NetworkX.
- Size: 34 members and 78 ties.
- One row: one tie between two members, or one member and the club that the member joined after the split.
- Changes: the members are numbered from 1 to 34, as in the paper. The source matrix gives a weight for each tie, and in 7 pairs the two entries of the matrix differ. The file keeps the 78 ties and leaves out the weights.
- Chapter: 9.

## cities.csv

- Source: the GeoNames gazetteer, file `cities15000.zip`, https://download.geonames.org/export/dump/.
- Licence: CC BY 4.0.
- Size: 20 rows.
- One row: one city, with its country code, its GeoNames id, and its latitude and longitude in degrees.
- Changes: 20 large cities on six continents were chosen. For each name and country the row with the largest population was kept.
- Chapter: 3.

## Simulated data

Some programs make simulated data, for example a sparse vector for the lasso or a matrix of known rank for completion. Such data are not stored here. The program makes them from a fixed seed, and the text and the caption call them simulated.

## SHA-256 sums

- `auto-mpg.csv`: `8273f06ad12302ff13cdfdc308d7ca465bd45de768b9619c1a059354425e2012`
- `cities.csv`: `63afabd0ef159630ba67d4053182cf9205428a155d4f840e3f970e028ce2311a`
- `digits32-part1.csv`: `238ac2e77a43ec0af67fb4aaca7dc31e631770063a3b104151da77a9405d8dc4`
- `digits32-part2.csv`: `aee6ec26a8b690bcef97de26a2f0eed8b3d02dd8e57295cb2fb6b99ac4e91e06`
- `digits8x8.csv`: `d7ff1341011182b7af3733b201a919cea2ffe00f25ff23ba48c5e791daffb498`
- `geyser.csv`: `9423e1b62d503012a789f5ef2a6f24180e486c41cf3471df79a3a84493ce49e5`
- `iris.csv`: `b6b8efc86732bc48c9fbddba53e2c191fd4f263c0ee98e2b1b7d3543e8d2121d`
- `karate-edges.csv`: `2cb1ea39f42c8b73f9aaab017c4d4693c1fe2ff3d2be573d3b896fc7591fabb5`
- `karate-members.csv`: `78529831337d238a483f9f4b8e7de775af13245069e77d69207f1762e02249a3`
- `penguins.csv`: `f204db2c753b0937caac3cb35258562c14f073e4bbc76be24b4c51ce22767a93`
- `wdbc.csv`: `1beebcb6fe65e01dc93a1aafd43bee201723dc5bbd2479e5f7ed8c634e788202`
- `winequality-red.csv`: `228372b9c106bcbb50ce14bb616873495975bd761d2641cfd02900427f1ff8be`
