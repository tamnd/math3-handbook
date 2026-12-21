package sketch

import (
	"math"
	"sort"
	"strconv"
	"sync"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C5/cluster"
	"github.com/tamnd/math3-handbook/examples/C5/dataset"
)

const dir = "../data"

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6g, want %.6g", what, got, want)
	}
}

func median(x []float64) float64 {
	y := append([]float64(nil), x...)
	sort.Float64s(y)
	return y[len(y)/2]
}

func maxOf(x []float64) float64 {
	m := math.Inf(-1)
	for _, v := range x {
		m = math.Max(m, v)
	}
	return m
}

func minOf(x []float64) float64 { return -maxOf(scaled(x, -1)) }

func scaled(x []float64, a float64) []float64 {
	out := make([]float64, len(x))
	for i, v := range x {
		out[i] = a * v
	}
	return out
}

func sd(x []float64) float64 {
	m := 0.0
	for _, v := range x {
		m += v
	}
	m /= float64(len(x))
	s := 0.0
	for _, v := range x {
		s += (v - m) * (v - m)
	}
	return math.Sqrt(s / float64(len(x)-1))
}

func TestBound(t *testing.T) {
	near(t, "Bound(1797, 0.5)", Bound(1797, 0.5), 359.706, 1e-3)
	if MinRows(1797, 0.5) != 360 {
		t.Errorf("MinRows(1797, 0.5) = %d, want 360", MinRows(1797, 0.5))
	}
	if MinRows(1000000, 0.1) != 11842 {
		t.Errorf("MinRows(10^6, 0.1) = %d, want 11842", MinRows(1000000, 0.1))
	}
	near(t, "Bound(1797, 1)", Bound(1797, 1), 179.853, 1e-3)
	near(t, "EpsFor(1797, 360)", EpsFor(1797, 360), 0.4997, 5e-5)
	near(t, "EpsFor(1797, 400)", EpsFor(1797, 400), 0.4664, 5e-5)
	if !math.IsNaN(EpsFor(1797, 179)) {
		t.Errorf("EpsFor(1797, 179) is a number")
	}
	near(t, "Bound(n, EpsFor(n, 250))", Bound(1797, EpsFor(1797, 250)), 250, 1e-6)
	// The numbers of the exercises jll-million, jll-beta and jll-coins.
	if MinRows(1000000, 0.2) != 3189 || MinRows(1000000000, 0.1) != 17763 {
		t.Errorf("MinRows(10^6, 0.2) = %d and MinRows(10^9, 0.1) = %d, want 3189 and 17763",
			MinRows(1000000, 0.2), MinRows(1000000000, 0.1))
	}
	if k := int(math.Ceil(1.5 * Bound(1797, 0.5))); k != 540 {
		t.Errorf("rows for beta = 1: %d, want 540", k)
	}
	near(t, "2 exp(-5)", 2*math.Exp(-5), 0.0135, 5e-5)
	near(t, "2 exp(-8)", 2*math.Exp(-8), 6.7e-4, 5e-6)
	near(t, "Bound(10^6, 0.1)", Bound(1000000, 0.1), 11841.9, 0.05)
	near(t, "Bound(10^6, 0.2)", Bound(1000000, 0.2), 3188.2, 0.05)
	near(t, "Bound(10^9, 0.1)", Bound(1000000000, 0.1), 17762.8, 0.05)
	near(t, "1.5 Bound(1797, 0.5)", 1.5*Bound(1797, 0.5), 539.56, 5e-3)
	near(t, "sqrt(500 ln 200)", math.Sqrt(500*math.Log(200)), 51.47, 5e-3)
	near(t, "exp(64/3)", math.Exp(64.0/3), 1.8e9, 5e7)
	if s := math.Ceil(math.Sqrt(500 * math.Log(200))); s != 52 {
		t.Errorf("the least s for 1000 tosses is %g, want 52", s)
	}
}

func TestTails(t *testing.T) {
	near(t, "P(|Z| >= 2)", math.Erfc(2/math.Sqrt2), 0.0455, 5e-5)
	near(t, "2 exp(-2)", 2*math.Exp(-2), 0.271, 5e-4)
	near(t, "P(|Z| >= 3)", math.Erfc(3/math.Sqrt2), 0.0027, 5e-5)
	near(t, "2 exp(-4.5)", 2*math.Exp(-4.5), 0.0222, 5e-5)
	near(t, "ChiTail(100, 0.5)", ChiTail(100, 0.5), 9.11e-4, 5e-6)
	near(t, "TailBound(100, 0.5)", TailBound(100, 0.5), 0.0310, 5e-5)
	near(t, "ChiTail(100, 0.25)", ChiTail(100, 0.25), 0.0752, 5e-5)
	near(t, "TailBound(100, 0.25)", TailBound(100, 0.25), 0.544, 5e-4)
	near(t, "ChiTail(10, 0.5)", ChiTail(10, 0.5), 0.241, 5e-4)
	near(t, "TailBound(10, 0.5)", TailBound(10, 0.5), 1.318, 5e-4)
	near(t, "ChiTail(50, 0.5)", ChiTail(50, 0.5), 0.0138, 5e-5)
	near(t, "TailBound(50, 0.5)", TailBound(50, 0.5), 0.249, 5e-4)
	near(t, "ChiTail(200, 0.5)", ChiTail(200, 0.5), 5.9e-6, 5e-8)
	near(t, "TailBound(200, 0.5)", TailBound(200, 0.5), 4.8e-4, 5e-6)
	// The exact tail lies below the bound, and k = 2 checks the closed form against exp(-x/2).
	for k := 2; k <= 400; k += 2 {
		for _, e := range []float64{0.1, 0.25, 0.5, 0.9} {
			if ChiTail(k, e) > TailBound(k, e) {
				t.Errorf("ChiTail(%d, %g) is above the bound", k, e)
			}
		}
	}
	near(t, "ChiTail(2, 0.5)", ChiTail(2, 0.5), math.Exp(-1.5)+1-math.Exp(-0.5), 1e-12)
	// A Monte Carlo check of the tail at k = 10.
	r := cluster.NewRng(99)
	hit := 0
	for range 200000 {
		q := 0.0
		for range 10 {
			z := r.Normal()
			q += z * z
		}
		if math.Abs(q/10-1) >= 0.5 {
			hit++
		}
	}
	near(t, "simulated tail at k = 10", float64(hit)/200000, ChiTail(10, 0.5), 0.004)
}

func TestNet(t *testing.T) {
	P := CircleNet(0.5)
	if len(P) != 12 {
		t.Fatalf("the net has %d points, want 12", len(P))
	}
	near(t, "(1 + 2/eps)^2", math.Pow(1+2/0.5, 2), 25, 0)
	for i := range P {
		for j := i + 1; j < len(P); j++ {
			if math.Hypot(P[i][0]-P[j][0], P[i][1]-P[j][1]) < 0.5 {
				t.Errorf("points %d and %d are nearer than 0.5", i, j)
			}
		}
	}
	for s := range 10000 {
		a := 2 * math.Pi * float64(s) / 10000
		best := math.Inf(1)
		for _, p := range P {
			best = math.Min(best, math.Hypot(math.Cos(a)-p[0], math.Sin(a)-p[1]))
		}
		if best >= 0.5 {
			t.Errorf("the angle %g is not covered", a)
		}
	}
	if SubspaceRows(13, 0.5, 0.1) != 3030 {
		t.Errorf("SubspaceRows(13, 0.5, 0.1) = %d, want 3030", SubspaceRows(13, 0.5, 0.1))
	}
}

func TestSymEig(t *testing.T) {
	r := cluster.NewRng(1)
	n := 60
	A := make([][]float64, n)
	for i := range A {
		A[i] = make([]float64, n)
	}
	for i := range n {
		for j := i; j < n; j++ {
			A[i][j] = r.Normal()
			A[j][i] = A[i][j]
		}
	}
	vals, vecs := SymEig(A)
	for c := range n {
		if c > 0 && vals[c] > vals[c-1] {
			t.Errorf("the eigenvalues are not in decreasing order")
		}
		for i := range n {
			s := 0.0
			for j := range n {
				s += A[i][j] * vecs[c][j]
			}
			near(t, "A v - lambda v", s, vals[c]*vecs[c][i], 1e-12)
		}
		for b := range n {
			s := 0.0
			for k := range n {
				s += vecs[c][k] * vecs[b][k]
			}
			if b == c {
				s--
			}
			near(t, "V V^T - I", s, 0, 1e-12)
		}
	}
}

func TestSigns(t *testing.T) {
	S := Signs(cluster.NewRng(11), 400, 1024)
	sum := 0.0
	for _, row := range S {
		for _, v := range row {
			if v != 1 && v != -1 {
				t.Fatalf("a sign is %g", v)
			}
			sum += v
		}
	}
	near(t, "the mean of the signs", sum/(400*1024), 0, 0.005)
}

type bitmaps struct {
	X, Xc, D2, Z, Zs, Zp [][]float64
	vals                 []float64
	ks                   []int
}

var (
	bmOnce sync.Once
	bm     bitmaps
)

func loadBitmaps(t *testing.T) *bitmaps {
	bmOnce.Do(func() {
		tb, err := dataset.Bitmaps(dir)
		if err != nil {
			t.Fatal(err)
		}
		bm.X = tb.X
		bm.D2 = SqDists(bm.X)
		bm.Z = Project(bm.X, Gaussian(cluster.NewRng(10), 400, 1024))
		bm.Zs = Project(bm.X, Signs(cluster.NewRng(11), 400, 1024))
		bm.Xc = Centre(bm.X)
		var vecs [][]float64
		bm.vals, vecs = SymEig(Scatter(bm.Xc))
		bm.Zp = Scores(bm.Xc, vecs, 400)
		for k := 10; k <= 400; k += 10 {
			bm.ks = append(bm.ks, k)
		}
	})
	if bm.X == nil {
		t.Fatal("the bitmaps did not load")
	}
	return &bm
}

func TestBitmapDistances(t *testing.T) {
	b := loadBitmaps(t)
	if len(b.X) != 1797 || len(b.X[0]) != 1024 {
		t.Fatalf("the bitmaps are %d by %d", len(b.X), len(b.X[0]))
	}
	lo, hi := math.Inf(1), 0.0
	for i := range b.D2 {
		for j := i + 1; j < len(b.D2); j++ {
			lo, hi = math.Min(lo, b.D2[i][j]), math.Max(hi, b.D2[i][j])
		}
	}
	near(t, "the smallest squared distance", lo, 20, 0)
	near(t, "the largest squared distance", hi, 492, 0)
	if n := len(b.X) * (len(b.X) - 1) / 2; n != 1613706 {
		t.Errorf("the bitmaps have %d pairs, want 1613706", n)
	}
}

func TestOpening(t *testing.T) {
	b := loadBitmaps(t)
	P := RandomPairs(cluster.NewRng(12), 1797, 2000)
	want := map[int][3]float64{10: {0.071, 3.201, 0.399}, 40: {0.344, 1.836, 0.218}, 160: {0.673, 1.515, 0.119}}
	for _, k := range []int{10, 40, 160} {
		r := Ratios(b.Z, b.D2, P, k, 1/float64(k))
		w := want[k]
		near(t, "the smallest ratio at k = "+strconv.Itoa(k), minOf(r), w[0], 5e-4)
		near(t, "the largest ratio at k = "+strconv.Itoa(k), maxOf(r), w[1], 5e-4)
		near(t, "the standard deviation at k = "+strconv.Itoa(k), sd(r), w[2], 5e-4)
	}
	near(t, "sqrt(2/10)", math.Sqrt(0.2), 0.447, 5e-4)
	near(t, "sqrt(2/40)", math.Sqrt(0.05), 0.224, 5e-4)
	near(t, "sqrt(2/160)", math.Sqrt(2.0/160), 0.112, 5e-4)
}

func TestDistortion(t *testing.T) {
	b := loadBitmaps(t)
	sc := make([]float64, len(b.ks))
	for c, k := range b.ks {
		sc[c] = 1 / float64(k)
	}
	lo, hi := Extremes(b.Z, b.D2, b.ks, sc)
	los, his := Extremes(b.Zs, b.D2, b.ks, sc)
	at := func(k int) int { return k/10 - 1 }
	// The lemma's k = 360 with eps = 0.5: every ratio of the Gaussian draw lies in [0.5, 1.5].
	c := at(360)
	if lo[c] < 0.5 || hi[c] > 1.5 {
		t.Errorf("at k = 360 the ratios run from %g to %g", lo[c], hi[c])
	}
	near(t, "the smallest ratio at k = 360", lo[c], 0.677, 5e-4)
	near(t, "the largest ratio at k = 360", hi[c], 1.388, 5e-4)
	near(t, "the sign distortion at k = 360", math.Max(1-los[c], his[c]-1), 0.360, 5e-4)
	dist := func(l, h []float64, c int) float64 { return math.Max(1-l[c], h[c]-1) }
	near(t, "the Gaussian distortion at k = 290", dist(lo, hi, at(290)), 0.496, 5e-4)
	near(t, "the Gaussian distortion at k = 300", dist(lo, hi, at(300)), 0.501, 5e-4)
	near(t, "the sign distortion at k = 230", dist(los, his, at(230)), 0.471, 5e-4)
	near(t, "the Gaussian distortion at k = 10", dist(lo, hi, at(10)), 2.729, 5e-4)
	near(t, "the Gaussian distortion at k = 400", dist(lo, hi, at(400)), 0.347, 5e-4)
	// The first checkpoint from which every Gaussian ratio stays in [0.5, 1.5] is 310; for the signs it is 230.
	first := func(l, h []float64) int {
		f := -1
		for c := len(l) - 1; c >= 0 && dist(l, h, c) <= 0.5; c-- {
			f = b.ks[c]
		}
		return f
	}
	if f := first(lo, hi); f != 310 {
		t.Errorf("the Gaussian draw stays in [0.5, 1.5] from k = %d, want 310", f)
	}
	if f := first(los, his); f != 230 {
		t.Errorf("the sign draw stays in [0.5, 1.5] from k = %d, want 230", f)
	}
}

func TestPCA(t *testing.T) {
	b := loadBitmaps(t)
	ks := []int{40, 360}
	lo, hi := Extremes(b.Zp, b.D2, ks, []float64{1, 1})
	near(t, "the smallest PCA ratio at k = 40", lo[0], 0.112, 5e-4)
	near(t, "the largest PCA ratio at k = 40", hi[0], 0.888, 5e-4)
	near(t, "the smallest PCA ratio at k = 360", lo[1], 0.673, 5e-4)
	near(t, "the largest PCA ratio at k = 360", hi[1], 0.982, 5e-4)
	glo, ghi := Extremes(b.Z, b.D2, []int{40}, []float64{1.0 / 40})
	near(t, "the smallest Gaussian ratio at k = 40", glo[0], 0.295, 5e-4)
	near(t, "the largest Gaussian ratio at k = 40", ghi[0], 2.425, 5e-4)
	tot, top := 0.0, 0.0
	for j, v := range b.vals {
		tot += v
		if j < 40 {
			top += v
		}
	}
	near(t, "the share of the variance in 40 components", top/tot, 0.748, 5e-4)
}

func TestRecall(t *testing.T) {
	b := loadBitmaps(t)
	ks := []int{40, 160, 400}
	g := Recall(b.Z, b.D2, ks, 10)
	p := Recall(b.Zp, b.D2, ks, 10)
	for c, w := range []float64{0.504, 0.732, 0.827} {
		near(t, "the Gaussian recall at k = "+strconv.Itoa(ks[c]), g[c], w, 5e-4)
	}
	for c, w := range []float64{0.859, 0.941, 0.988} {
		near(t, "the PCA recall at k = "+strconv.Itoa(ks[c]), p[c], w, 5e-4)
	}
}

func TestRandomized(t *testing.T) {
	b := loadBitmaps(t)
	opt, tot := 0.0, 0.0
	for j, v := range b.vals {
		tot += v
		if j >= 10 {
			opt += v
		}
	}
	opt = math.Sqrt(opt)
	near(t, "the best rank 10 error", opt, 343.4, 0.05)
	near(t, "the Frobenius norm", math.Sqrt(tot), 497.4, 0.05)
	r := cluster.NewRng(15)
	mean := make([]float64, 30)
	for range 20 {
		for l, e := range RangeErrors(r, b.Xc, 30) {
			mean[l] += math.Sqrt(e) / 20
		}
	}
	for p, w := range map[int]float64{0: 1.235, 5: 1.164, 10: 1.109, 20: 1.030} {
		near(t, "the error ratio at p = "+strconv.Itoa(p), mean[10+p-1]/opt, w, 5e-4)
	}
	near(t, "the bound at p = 5", math.Sqrt(1+10.0/4), 1.871, 5e-4)
	near(t, "the bound at p = 10", math.Sqrt(1+10.0/9), 1.453, 5e-4)
	near(t, "the bound at p = 20", math.Sqrt(1+10.0/19), 1.235, 5e-4)
}

func TestSketchTall(t *testing.T) {
	X, y := Tall(cluster.NewRng(13), 5000, 10)
	ms := []int{20, 30, 40, 60, 80, 100, 150, 200, 300, 400, 600, 800}
	r := cluster.NewRng(14)
	all := make([][]float64, len(ms))
	for range 20 {
		for c, q := range SketchRatios(r, X, y, ms) {
			all[c] = append(all[c], q)
		}
	}
	// At m = 100 every one of the 20 sketches is within the factor 1.1.
	if maxOf(all[5]) > 1.1 {
		t.Errorf("at m = 100 a ratio is %g", maxOf(all[5]))
	}
	near(t, "the largest ratio at m = 100", maxOf(all[5]), 1.088, 5e-4)
	near(t, "the median ratio at m = 100", median(all[5]), 1.052, 5e-4)
	near(t, "the median ratio at m = 20", median(all[0]), 1.449, 5e-4)
	near(t, "the median ratio at m = 400", median(all[9]), 1.013, 5e-4)
	near(t, "the largest ratio at m = 800", maxOf(all[11]), 1.013, 5e-4)
}

func wine(t *testing.T) ([][]float64, []float64) {
	tb, err := dataset.Wine(dir)
	if err != nil {
		t.Fatal(err)
	}
	X, y := make([][]float64, len(tb.X)), make([]float64, len(tb.X))
	for i, x := range tb.X {
		X[i] = append([]float64{1}, x...)
		y[i], _ = strconv.ParseFloat(tb.Label[i], 64)
	}
	return X, y
}

func TestSketchWine(t *testing.T) {
	X, y := wine(t)
	near(t, "the residual norm of the wines", Residual(X, Solve(X, y), y), 25.815, 5e-4)
	ms := []int{25, 50, 100, 200, 400}
	r := cluster.NewRng(16)
	all := make([][]float64, len(ms))
	for range 20 {
		for c, q := range SketchRatios(r, X, y, ms) {
			all[c] = append(all[c], q)
		}
	}
	near(t, "the median ratio at m = 100", median(all[2]), 1.059, 5e-4)
	near(t, "the median ratio at m = 200", median(all[3]), 1.026, 5e-4)
	near(t, "the largest ratio at m = 200", maxOf(all[3]), 1.052, 5e-4)
	near(t, "the median ratio at m = 400", median(all[4]), 1.013, 5e-4)
	if maxOf(all[3]) > 1.1 {
		t.Errorf("at m = 200 a ratio is %g", maxOf(all[3]))
	}
}

func TestSubspace(t *testing.T) {
	X, y := wine(t)
	U := Orth(Augment(X, y))
	if len(U) != 13 {
		t.Fatalf("the basis has %d vectors", len(U))
	}
	Ut := make([][]float64, len(X))
	for i := range Ut {
		Ut[i] = make([]float64, len(U))
		for c := range U {
			Ut[i][c] = U[c][i]
		}
	}
	SU := Mul(Gaussian(cluster.NewRng(17), 800, len(X)), Ut)
	sv := scaled(SingularValues(SU[:200]), 1/math.Sqrt(200))
	near(t, "the smallest singular value at m = 200", sv[12], 0.784, 5e-4)
	near(t, "the largest singular value at m = 200", sv[0], 1.216, 5e-4)
	near(t, "eps at m = 200", math.Max(1-sv[12]*sv[12], sv[0]*sv[0]-1), 0.479, 5e-4)
	sv = scaled(SingularValues(SU[:800]), 1/math.Sqrt(800))
	near(t, "the smallest singular value at m = 800", sv[12], 0.873, 5e-4)
	near(t, "the largest singular value at m = 800", sv[0], 1.087, 5e-4)
	near(t, "eps at m = 800", math.Max(1-sv[12]*sv[12], sv[0]*sv[0]-1), 0.238, 5e-4)
	near(t, "1 - sqrt(13/200)", 1-math.Sqrt(13.0/200), 0.745, 5e-4)
	near(t, "1 + sqrt(13/200)", 1+math.Sqrt(13.0/200), 1.255, 5e-4)
	// The caption: the largest value comes within 0.005 of the upper curve at m = 20 and 120 and never crosses it,
	// and the least value falls below the lower curve at m = 780 only.
	for m := 20; m <= 800; m += 20 {
		sv := scaled(SingularValues(SU[:m]), 1/math.Sqrt(float64(m)))
		hi, lo := 1+math.Sqrt(13/float64(m)), 1-math.Sqrt(13/float64(m))
		if sv[0] >= hi {
			t.Errorf("m = %d: the largest singular value %.4f crosses %.4f", m, sv[0], hi)
		}
		if tight := hi-sv[0] < 0.005; tight != (m == 20 || m == 120) {
			t.Errorf("m = %d: the largest singular value is %.4f below the curve", m, hi-sv[0])
		}
		if below := sv[12] < lo; below != (m == 780) {
			t.Errorf("m = %d: the least singular value %.4f against %.4f", m, sv[12], lo)
		}
	}
}
