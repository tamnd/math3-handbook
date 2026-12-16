---
title: "Notes"
---

## History

The method of least squares came from astronomy. Astronomers had more observations of a comet or a planet than unknowns, and the observations did not agree exactly. In 1805 Adrien-Marie Legendre added an appendix to a book on the orbits of comets [@legendre1805]. In it he proposed to choose the unknowns so that the sum of the squares of the errors is least, and he gave the method its name. He used it on the data from the measurement of the meridian through Paris.

In 1809 Carl Friedrich Gauss published the method in his book on the motion of the planets [@gauss1809]. He wrote that he had used it since 1795. Legendre was angry, and the two men argued about the priority for years. Stigler studied the letters and the notebooks of Gauss. He found reasons to believe that Gauss had used the method before 1805. But Gauss had not published it, and the first publication was Legendre's [@stigler1981]. Gauss also connected the method with the normal curve of Chapter 4, and this connection gave least squares its place in statistics.

The word regression comes from Francis Galton. In 1886 he compared the heights of adult children with the mean heights of their parents [@galton1886]. He saw that tall parents had tall children, but on average the children were less tall than their parents. He called this "regression towards mediocrity" and drew the line of the means of the groups. Stigler tells how this line became the least-squares line of Legendre and Gauss, through the work of Edgeworth, Pearson and Yule [@stigler1986]. The name regression line stayed, though the line has nothing to do with going back.

In 1973 Frank Anscombe used his four data sets to show that the same line can fit data of different shapes [@anscombe1973]. His advice to plot the residuals is now standard.

## Where it goes

In A1 the least-squares line is a projection: the vector of the $y$-values is projected onto the plane spanned by the vector of ones and the vector of the $x$-values. The normal equations of that chapter are the two conditions of @thm:lsl-residuals. The same method fits a parabola, or a plane in many variables. In P1 the pairs come from random variables, and the line becomes the best linear prediction of one variable from another. The tests of Chapter 10 ask whether a pattern in a sample shows a real effect, or only chance.

## Other books

Freedman, Pisani and Purves [@freedman2007] give three chapters to regression. They draw the graph of averages, discuss the regression fallacy with many real examples, and give the standard deviation of the residuals the name r.m.s. error. Diez, Çetinkaya-Rundel and Barr [@diez2019] treat the line, the residual plots and $r^2$ in their Chapter 8, with real data and software. Stigler [@stigler1986] tells the full story of least squares and of regression.
