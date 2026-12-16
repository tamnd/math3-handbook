// Package anova computes the analysis of variance of P2, Chapter 11 (The
// analysis of variance).
//
// OneWay, TwoWay and Blocks return the table of an analysis of variance:
// the sums of squares, the degrees of freedom, the mean squares, the F
// statistics and their p-values from the F law of package dist. Contrast
// estimates a contrast of the group means with its standard error, and
// BonferroniInterval and ScheffeInterval give simultaneous intervals for
// contrasts. PowerSim estimates the power of the one-way F test by
// simulation.
package anova

import (
	"math"
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/P2/dist"
)

// Row is one line of an ANOVA table. The error and total rows have F = 0
// and P = 0.
type Row struct {
	Source string
	SS     float64
	DF     int
	MS     float64
	F      float64
	P      float64
}

// Table is an ANOVA table. Its last two rows are the error and the total.
type Table []Row

func mean(x []float64) float64 {
	s := 0.0
	for _, v := range x {
		s += v
	}
	return s / float64(len(x))
}

// finish fills the mean squares, the F statistics and the p-values of the
// effect rows from the error row, and appends the total row.
func finish(t Table, sst float64, dft int) Table {
	e := &t[len(t)-1]
	e.MS = e.SS / float64(e.DF)
	for i := range t[:len(t)-1] {
		r := &t[i]
		r.MS = r.SS / float64(r.DF)
		r.F = r.MS / e.MS
		r.P = dist.FSF(r.F, float64(r.DF), float64(e.DF))
	}
	return append(t, Row{Source: "total", SS: sst, DF: dft})
}

// region oneway
// OneWay returns the one-way ANOVA table of k groups, which may differ in
// size: the rows "between", "within" and "total".
func OneWay(groups [][]float64) Table {
	k, n, sum := len(groups), 0, 0.0
	for _, g := range groups {
		n += len(g)
		for _, v := range g {
			sum += v
		}
	}
	grand := sum / float64(n)
	ssb, ssw, sst := 0.0, 0.0, 0.0
	for _, g := range groups {
		m := mean(g)
		ssb += float64(len(g)) * (m - grand) * (m - grand)
		for _, v := range g {
			ssw += (v - m) * (v - m)
			sst += (v - grand) * (v - grand)
		}
	}
	t := Table{{Source: "between", SS: ssb, DF: k - 1}, {Source: "within", SS: ssw, DF: n - k}}
	return finish(t, sst, n-1)
}

// endregion

// TwoWay returns the two-way ANOVA table of a balanced layout y[i][j][r],
// with a rows, b columns and n >= 2 replicates in each cell: the rows "A",
// "B", "AB", "error" and "total".
func TwoWay(y [][][]float64) Table {
	a, b, n := len(y), len(y[0]), len(y[0][0])
	cell := make([][]float64, a)
	row := make([]float64, a)
	col := make([]float64, b)
	grand := 0.0
	for i := range y {
		cell[i] = make([]float64, b)
		for j := range y[i] {
			cell[i][j] = mean(y[i][j])
			row[i] += cell[i][j] / float64(b)
			col[j] += cell[i][j] / float64(a)
			grand += cell[i][j] / float64(a*b)
		}
	}
	// region twoway
	var ssa, ssb, ssab, sse, sst float64
	for i := range y {
		ssa += float64(b*n) * (row[i] - grand) * (row[i] - grand)
		for j := range y[i] {
			g := cell[i][j] - row[i] - col[j] + grand
			ssab += float64(n) * g * g
			for _, v := range y[i][j] {
				sse += (v - cell[i][j]) * (v - cell[i][j])
				sst += (v - grand) * (v - grand)
			}
		}
	}
	for j := range col {
		ssb += float64(a*n) * (col[j] - grand) * (col[j] - grand)
	}
	// endregion
	t := Table{
		{Source: "A", SS: ssa, DF: a - 1},
		{Source: "B", SS: ssb, DF: b - 1},
		{Source: "AB", SS: ssab, DF: (a - 1) * (b - 1)},
		{Source: "error", SS: sse, DF: a * b * (n - 1)},
	}
	return finish(t, sst, a*b*n-1)
}

// Blocks returns the table of a randomized block design y[i][j], with the
// treatment i in the block j: the rows "treatments", "blocks", "error" and
// "total".
func Blocks(y [][]float64) Table {
	k, b := len(y), len(y[0])
	tr := make([]float64, k)
	bl := make([]float64, b)
	grand := 0.0
	for i := range y {
		for j, v := range y[i] {
			tr[i] += v / float64(b)
			bl[j] += v / float64(k)
			grand += v / float64(k*b)
		}
	}
	// region blocks
	var sstr, ssbl, sse, sst float64
	for i := range y {
		sstr += float64(b) * (tr[i] - grand) * (tr[i] - grand)
		for j, v := range y[i] {
			e := v - tr[i] - bl[j] + grand
			sse += e * e
			sst += (v - grand) * (v - grand)
		}
	}
	for j := range bl {
		ssbl += float64(k) * (bl[j] - grand) * (bl[j] - grand)
	}
	// endregion
	t := Table{
		{Source: "treatments", SS: sstr, DF: k - 1},
		{Source: "blocks", SS: ssbl, DF: b - 1},
		{Source: "error", SS: sse, DF: (k - 1) * (b - 1)},
	}
	return finish(t, sst, k*b-1)
}

// Contrast returns the estimate sum c_i ybar_i of the contrast c, its
// standard error s sqrt(sum c_i^2 / n_i) with s^2 the within mean square,
// and the degrees of freedom N - k of s^2.
func Contrast(groups [][]float64, c []float64) (est, se float64, df int) {
	w := OneWay(groups)[1]
	v := 0.0
	for i, g := range groups {
		est += c[i] * mean(g)
		v += c[i] * c[i] / float64(len(g))
	}
	return est, math.Sqrt(w.MS * v), w.DF
}

// BonferroniInterval returns the t interval for the contrast c at the level
// alpha / m, one of m intervals with the joint level at least 1 - alpha.
func BonferroniInterval(groups [][]float64, c []float64, m int, alpha float64) (lo, hi float64) {
	est, se, df := Contrast(groups, c)
	h := dist.UpperT(alpha/float64(2*m), float64(df)) * se
	return est - h, est + h
}

// ScheffeInterval returns Scheffe's interval for the contrast c, which
// holds for all contrasts at once with the probability 1 - alpha.
func ScheffeInterval(groups [][]float64, c []float64, alpha float64) (lo, hi float64) {
	est, se, df := Contrast(groups, c)
	k := float64(len(groups))
	h := math.Sqrt((k-1)*dist.UpperF(alpha, k-1, float64(df))) * se
	return est - h, est + h
}

// PowerSim estimates the power of the one-way F test of level alpha for
// normal groups of size n with the given means and the common standard
// deviation sigma, from runs simulated data sets.
func PowerSim(rng *rand.Rand, means []float64, sigma float64, n, runs int, alpha float64) float64 {
	k := len(means)
	crit := dist.UpperF(alpha, float64(k-1), float64(k*(n-1)))
	groups := make([][]float64, k)
	for i := range groups {
		groups[i] = make([]float64, n)
	}
	hits := 0
	for r := 0; r < runs; r++ {
		for i, g := range groups {
			for j := range g {
				g[j] = means[i] + sigma*rng.NormFloat64()
			}
		}
		if OneWay(groups)[0].F > crit {
			hits++
		}
	}
	return float64(hits) / float64(runs)
}
