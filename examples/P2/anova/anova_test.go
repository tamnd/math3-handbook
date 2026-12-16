package anova

import (
	"math"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/P2/hypothesis"
	"github.com/tamnd/math3-handbook/examples/P2/regress"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.9f, want %.9f", name, got, want)
	}
}

// Lan's four fertilizers of the chapter, in kg per plot.
var lan = [][]float64{
	{20, 22, 19, 23, 21},
	{24, 26, 23, 25, 27},
	{22, 20, 24, 21, 23},
	{27, 24, 29, 26, 24},
}

func TestOneWayLan(t *testing.T) {
	tab := OneWay(lan)
	near(t, "SSB", tab[0].SS, 85, 1e-12)
	near(t, "SSW", tab[1].SS, 48, 1e-12)
	near(t, "SST", tab[2].SS, 133, 1e-12)
	near(t, "F", tab[0].F, 85.0/3/3, 1e-12)
	near(t, "P", tab[0].P, 0.000791619, 1e-8)
	if tab[0].DF != 3 || tab[1].DF != 16 || tab[2].DF != 19 {
		t.Errorf("degrees of freedom %d %d %d", tab[0].DF, tab[1].DF, tab[2].DF)
	}
}

func TestSumsAddUp(t *testing.T) {
	rng := rand.New(rand.NewPCG(1, 2))
	groups := [][]float64{make([]float64, 3), make([]float64, 7), make([]float64, 5)}
	for _, g := range groups {
		for j := range g {
			g[j] = 10 + 3*rng.NormFloat64()
		}
	}
	tab := OneWay(groups)
	near(t, "SSB+SSW", tab[0].SS+tab[1].SS, tab[2].SS, 1e-9)
	y := [][][]float64{{{6, 8}, {9, 11}, {7, 9}}, {{10, 12}, {14, 12}, {15, 17}}}
	tw := TwoWay(y)
	near(t, "two-way sum", tw[0].SS+tw[1].SS+tw[2].SS+tw[3].SS, tw[4].SS, 1e-9)
	near(t, "SSA", tw[0].SS, 75, 1e-9)
	near(t, "SSB", tw[1].SS, 62.0/3, 1e-9)
	near(t, "SSAB", tw[2].SS, 14, 1e-9)
	near(t, "SSE", tw[3].SS, 12, 1e-9)
}

func TestFIsTSquared(t *testing.T) {
	x, y := lan[0], lan[3]
	tab := OneWay([][]float64{x, y})
	r := hypothesis.TwoSampleT(x, y)
	near(t, "F - t^2", tab[0].F, r.Stat*r.Stat, 1e-9)
	near(t, "p", tab[0].P, r.P, 1e-9)
}

func TestPairedAsBlocks(t *testing.T) {
	drug1 := []float64{0.7, -1.6, -0.2, -1.2, -0.1, 3.4, 3.7, 0.8, 0.0, 2.0}
	drug2 := []float64{1.9, 0.8, 1.1, 0.1, -0.1, 4.4, 5.5, 1.6, 4.6, 3.4}
	tab := Blocks([][]float64{drug1, drug2})
	r := hypothesis.PairedT(drug2, drug1)
	near(t, "F", tab[0].F, r.Stat*r.Stat, 1e-9)
	near(t, "F value", tab[0].F, 16.5009, 1e-4)
	near(t, "sum", tab[0].SS+tab[1].SS+tab[2].SS, tab[3].SS, 1e-9)
}

// TestTwoWayRegression fits the cell means model and the additive model by
// least squares: the residual sums of squares are SSE and SSE + SSAB.
func TestTwoWayRegression(t *testing.T) {
	y := [][][]float64{{{6, 8}, {9, 11}, {7, 9}}, {{10, 12}, {14, 12}, {15, 17}}}
	var full, add [][]float64
	var resp []float64
	for i := range y {
		for j := range y[i] {
			for _, v := range y[i][j] {
				f := make([]float64, 6)
				f[3*i+j] = 1
				full = append(full, f)
				a := []float64{1, 0, 0, 0}
				if i == 1 {
					a[1] = 1
				}
				if j > 0 {
					a[1+j] = 1
				}
				add = append(add, a)
				resp = append(resp, v)
			}
		}
	}
	tab := TwoWay(y)
	mf, err := regress.Fit(full, resp)
	if err != nil {
		t.Fatal(err)
	}
	ma, err := regress.Fit(add, resp)
	if err != nil {
		t.Fatal(err)
	}
	near(t, "RSS full", mf.RSS, tab[3].SS, 1e-9)
	near(t, "RSS additive", ma.RSS, tab[3].SS+tab[2].SS, 1e-9)
}

func TestIntervals(t *testing.T) {
	c := []float64{-1, 0, 0, 1}
	est, se, df := Contrast(lan, c)
	near(t, "estimate", est, 5, 1e-12)
	near(t, "se", se, math.Sqrt(3*0.4), 1e-12)
	if df != 16 {
		t.Errorf("df = %d", df)
	}
	lo, hi := BonferroniInterval(lan, c, 6, 0.05)
	near(t, "Bonferroni", (hi-lo)/2, 3.295465, 1e-5)
	lo, hi = ScheffeInterval(lan, c, 0.05)
	near(t, "Scheffe", (hi-lo)/2, 3.414665, 1e-5)
}

func TestPowerSim(t *testing.T) {
	rng := rand.New(rand.NewPCG(11, 1))
	p0 := PowerSim(rng, []float64{0, 0, 0, 0}, 1, 5, 20000, 0.05)
	near(t, "size", p0, 0.05, 0.006)
	p1 := PowerSim(rng, []float64{-1.5, -0.5, 0.5, 1.5}, math.Sqrt(1.25)/0.4, 20, 20000, 0.05)
	near(t, "power f = 0.4, n = 20", p1, 0.85, 0.02)
}
