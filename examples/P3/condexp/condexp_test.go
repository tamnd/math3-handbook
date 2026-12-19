package condexp

import (
	"math"
	"math/rand/v2"
	"testing"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Fatalf("%s: got %.8g, want %.8g within %g", what, got, want, tol)
	}
}

var (
	dieP = []float64{1. / 6, 1. / 6, 1. / 6, 1. / 6, 1. / 6, 1. / 6}
	dieX = []float64{1, 2, 3, 4, 5, 6}
)

// The die of Section 9.1: the partition {odd, even}, and the tower rule for
// the nested partitions {1, 2}, {3, 4}, {5, 6} and {1, 2}, {3, 4, 5, 6}.
func TestDie(t *testing.T) {
	parity := []int{1, 0, 1, 0, 1, 0}
	e := CondExp(dieP, dieX, parity)
	near(t, "odd", e[0], 3, 1e-12)
	near(t, "even", e[1], 4, 1e-12)
	near(t, "defect", Defect(dieP, dieX, e, parity), 0, 1e-12)
	fine := []int{0, 0, 1, 1, 2, 2}
	coarse := []int{0, 0, 1, 1, 1, 1}
	if !Refines(fine, coarse) || Refines(coarse, fine) || Refines(parity, coarse) {
		t.Fatal("Refines")
	}
	ef := CondExp(dieP, dieX, fine)
	ec := CondExp(dieP, dieX, coarse)
	tower := CondExp(dieP, ef, coarse)
	for i := range dieX {
		near(t, "tower", tower[i], ec[i], 1e-12)
	}
	near(t, "coarse low", ec[0], 1.5, 1e-12)
	near(t, "coarse high", ec[2], 4.5, 1e-12)
	// The defining property fails for the wrong candidate E[X | parity].
	if Defect(dieP, dieX, e, coarse) < 0.1 {
		t.Fatal("wrong candidate passed")
	}
}

// The dyadic averages of Section 9.1: the tower rule, the mean 1/2, and the
// L^2 error that halves with each new level.
func TestDyadic(t *testing.T) {
	near(t, "mean", DyadicAverages(0)[0], 0.5, 1e-12)
	a5, a2 := DyadicAverages(5), DyadicAverages(2)
	for j := range a2 {
		s := 0.0
		for i := 8 * j; i < 8*j+8; i++ {
			s += a5[i] / 8
		}
		near(t, "tower", s, a2[j], 1e-12)
	}
	for k := 4; k <= 9; k++ {
		r := DyadicError(k) / DyadicError(k+1)
		near(t, "ratio", r, 2, 0.02)
	}
	// The variance of X: E[X^2] - 1/4 with E[X^2] = 1/3 + 1/8 - 1/(4 pi).
	near(t, "k=0", DyadicError(0), math.Sqrt(1./3+1./8-1/(4*math.Pi)-0.25), 1e-5)
}

// The coin with a uniform bias of Section 9.5.
func TestBias(t *testing.T) {
	both, next := BiasRuns(newRNG(1), 6, 1_000_000)
	near(t, "both", both, 1./3, 0.003)
	near(t, "next", next, 6./7, 0.004)
	near(t, "laplace", Laplace(5, 5), 6./7, 1e-12)
}

// The binned regression of Section 9.7 and of the compute exercise.
func TestBinned(t *testing.T) {
	my, mx, cnt := BinnedRegression(newRNG(2), 100_000, 0.8, -2.5, 0.5, 10)
	for b := range cnt {
		se := 0.6 / math.Sqrt(float64(cnt[b]))
		near(t, "bin", mx[b], 0.8*my[b], 4*se)
	}
}

// The pair given by a kernel in Section 9.6: P(X > x) = 1/(1 + x)^2.
func TestKernel(t *testing.T) {
	for _, x := range []float64{1, 3} {
		tail, _ := KernelPair(newRNG(4), 400_000, x)
		want := 1 / ((1 + x) * (1 + x))
		near(t, "tail", tail, want, 4*math.Sqrt(want*(1-want)/400_000))
	}
}

// The Kalman filter of Section 9.7 against the exact two-step posterior, and
// its variance against the steady value.
func TestKalman(t *testing.T) {
	q, r := 1.0, 4.0
	m, p := Kalman([]float64{1.3, -0.4}, q, r, 0, 1)
	gm, gv := GaussianPosterior2(1.3, -0.4, q, r, 0, 1)
	near(t, "mean", m[1], gm, 1e-12)
	near(t, "var", p[1], gv, 1e-12)
	_, p = Kalman(make([]float64, 50), q, r, 0, 1)
	near(t, "steady", p[49], SteadyVariance(q, r), 1e-12)
	near(t, "steady value", SteadyVariance(q, r), 1.5615528, 1e-7)
}

func TestPrint(t *testing.T) {
	ec := CondExp(dieP, dieX, []int{0, 0, 1, 1, 1, 1})
	t.Logf("die {1,2},{3..6}: %.6g %.6g", ec[0], ec[2])
	for _, k := range []int{0, 1, 2, 3, 4, 5, 6, 8, 10} {
		t.Logf("dyadic k=%d error %.6f", k, DyadicError(k))
	}
	t.Logf("averages k=1: %.6f %.6f; k=2: %.6f %.6f %.6f %.6f", DyadicAverages(1)[0], DyadicAverages(1)[1],
		DyadicAverages(2)[0], DyadicAverages(2)[1], DyadicAverages(2)[2], DyadicAverages(2)[3])
	both, next := BiasRuns(newRNG(1), 6, 1_000_000)
	t.Logf("bias seed 1: both %.5f (1/3), next %.5f (6/7 = %.5f)", both, next, 6./7)
	my, mx, cnt := BinnedRegression(newRNG(2), 100_000, 0.8, -2.5, 0.5, 10)
	for b := range cnt {
		t.Logf("bin %d: n=%d meanY=%.4f meanX=%.4f 0.8*meanY=%.4f", b, cnt[b], my[b], mx[b], 0.8*my[b])
	}
	for _, x := range []float64{1, 3} {
		tail, _ := KernelPair(newRNG(4), 400_000, x)
		t.Logf("kernel seed 4: P(X>%g) = %.5f, exact %.5f", x, tail, 1/((1+x)*(1+x)))
	}
	m, p := Kalman([]float64{1.3, -0.4}, 1, 4, 0, 1)
	gm, gv := GaussianPosterior2(1.3, -0.4, 1, 4, 0, 1)
	t.Logf("kalman two steps: m1=%.6f p1=%.6f m2=%.6f p2=%.6f; direct %.6f %.6f", m[0], p[0], m[1], p[1], gm, gv)
	t.Logf("steady variance %.7f, gain %.6f", SteadyVariance(1, 4), (SteadyVariance(1, 4)+1)/(SteadyVariance(1, 4)+5))
	x, y := SimulateWalk(newRNG(3), 200, 1, 4)
	mk, _ := Kalman(y, 1, 4, 0, 0)
	var eo, ef float64
	for k := range x {
		eo += (y[k] - x[k]) * (y[k] - x[k])
		ef += (mk[k] - x[k]) * (mk[k] - x[k])
	}
	t.Logf("walk seed 3, 200 steps: rmse obs %.4f, filter %.4f", math.Sqrt(eo/200), math.Sqrt(ef/200))
}
