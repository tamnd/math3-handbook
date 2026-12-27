package efficiency

import (
	"math"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}
func TestPrint(t *testing.T) {
	for _, n := range []float64{4, 25, 100, 400, 1e4, 1e6} {
		w, a := WorstCut(math.Pow(n, .25))
		c := math.Pow(n, .25)
		t.Logf("n %v c %.4f at0 %.6g worst %.5f at %.4f ratio %.4f cut %.4f", n, c, CutRisk(0, c), w, a, a/c, CutRisk(c, c))
		c = math.Pow(n, 1./6)
		w, a = WorstCut(c)
		t.Logf("   third: c %.4f at0 %.6g worst %.5f at %.4f", c, CutRisk(0, c), w, a)
	}
	for _, c := range []float64{1, 2} {
		w, a := WorstCut(c)
		t.Logf("fixed %v %.5f %.5f %.4f", c, CutRisk(0, c), w, a)
	}
	for _, s := range []float64{0, 1, 4, 9, 25, 100} {
		t.Logf("stein %v %.5f", s, SteinRisk(s))
	}
	v := Trigamma(2)
	t.Logf("gamma %.6f %.5f %.5f", v, 1/v, 1/(v-.5))
	t.Logf("abs %.5f", Loss(math.Abs))
	for _, r := range []struct {
		n string
		f func([]float64) float64
	}{{"mean", Mean}, {"median", Median}, {"half", Half}, {"hodges", Hodges}} {
		t.Logf("%s %+v", r.n, Check(r.f, SumScore, 1, Normal, 100, 20000, 1))
		for _, h := range []float64{0, 1, 2, 3} {
			m, q := Limit(r.f, h, 100, 20000, 3)
			t.Logf("   h %v %.4f %.4f", h, m, q)
		}
	}
	for _, r := range []struct {
		n string
		f func([]float64) float64
	}{{"mean", Mean}, {"median", Median}, {"one", OneStep}} {
		t.Logf("log %s %+v", r.n, Check(r.f, LogisticScore, 1./3, Logistic, 100, 20000, 1))
	}
	_ = rand.New
}
