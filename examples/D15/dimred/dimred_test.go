package dimred

import (
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

// want checks an exact rational.
func want(t *testing.T, name string, got, w *big.Rat) {
	t.Helper()
	if got.Cmp(w) != 0 {
		t.Errorf("%s = %v, want %v", name, got, w)
	}
}

// near checks |got - w| <= tol.
func near(t *testing.T, name string, got, w, tol float64) {
	t.Helper()
	if math.Abs(got-w) > tol {
		t.Errorf("%s = %.9g, want %.9g", name, got, w)
	}
}

// rel checks that got agrees with w to 6 significant digits (as printed in the text).
func rel(t *testing.T, name string, got, w float64) {
	t.Helper()
	if math.Abs(got-w) > 5e-6*math.Abs(w) {
		t.Errorf("%s = %.9g, want %.6g", name, got, w)
	}
}

func wantInt(t *testing.T, name string, got, w int) {
	t.Helper()
	if got != w {
		t.Errorf("%s = %d, want %d", name, got, w)
	}
}

// distChange turns changes of squared distances into changes of distances: sqrt(1 + c) - 1.
func distChange(ch []float64) []float64 {
	o := make([]float64, len(ch))
	for i, c := range ch {
		o[i] = math.Sqrt(1+c) - 1
	}
	return o
}

// The seeds of the text: the points come from PCG(2026, 7), the Gaussian matrix with k rows from PCG(2026, k).
func points() [][]int { return RandomSets(1000, 50, 10000, rand.New(rand.NewPCG(2026, 7))) }

func gaussian(sets [][]int, k int) [][]float64 {
	return Project(sets, 10000, k, false, rand.New(rand.NewPCG(2026, uint64(k))))
}

// Sections 7.2 and 7.4: D(eps) exactly and the numbers k with the constants 4 and 6, rounded up.
func TestK(t *testing.T) {
	want(t, "D(1/10)", D(1, 10), big.NewRat(7, 1500))
	want(t, "D(1/5)", D(1, 5), big.NewRat(13, 750))
	want(t, "D(1/2)", D(1, 2), big.NewRat(1, 12))
	want(t, "D(3/10)", D(3, 10), big.NewRat(9, 250))
	eps := [][2]int64{{1, 10}, {1, 5}, {1, 2}}
	for _, c := range []struct {
		c    float64
		n    float64
		want [3]int
		real [3]float64
	}{
		{4, 1e3, [3]int{5921, 1595, 332}, [3]float64{5920.93, 1594.10, 331.572}},
		{4, 1e6, [3]int{11842, 3189, 664}, [3]float64{11841.9, 3188.19, 663.145}},
		{6, 1e3, [3]int{8882, 2392, 498}, [3]float64{8881.40, 2391.15, 497.358}},
		{6, 1e6, [3]int{17763, 4783, 995}, [3]float64{17762.8, 4782.29, 994.717}},
	} {
		for i, e := range eps {
			k, gap := K(c.c, c.n, e[0], e[1])
			wantInt(t, "k", k, c.want[i])
			rel(t, "k real", KReal(c.c, c.n, e[0], e[1]), c.real[i])
			if gap < 0.06 {
				t.Errorf("c=%g n=%g eps=%d/%d: bound %g too close to an integer", c.c, c.n, e[0], e[1], gap)
			}
		}
	}
	// Section 7.4: inner products of n = 10^3 points use the 2n points +-x_i, so k = ceil(4 ln(2n)/D)
	for i, w := range []int{6516, 1755, 365} {
		k, gap := K(4, 2e3, eps[i][0], eps[i][1])
		wantInt(t, "k for inner products", k, w)
		if gap < 0.05 {
			t.Errorf("inner products, eps=%d/%d: bound %g too close to an integer", eps[i][0], eps[i][1], gap)
		}
	}
	k, _ := K(4, 100, 3, 10)
	wantInt(t, "k(100, 0.3)", k, 512)
	rel(t, "k(100, 0.3) real", KReal(4, 100, 3, 10), 511.686)
}

// Section 7.2 and the figure d15-dimr-chi-square: exact tails of chi-squared with 100 degrees of freedom.
func TestChiSquare(t *testing.T) {
	near(t, "upper + lower", ChiUpper(50, 100)+ChiLower(50, 100), 1, 1e-12)
	rel(t, "P(Y >= 150)", ChiUpper(50, 150), 9.03932e-4)
	rel(t, "((3/2)e^{-1/2})^50", math.Pow(1.5*math.Exp(-0.5), 50), 8.85525e-3)
	rel(t, "P(Y <= 50)", ChiLower(50, 50), 6.95331e-6)
	rel(t, "((1/2)e^{1/2})^50", math.Pow(0.5*math.Exp(0.5), 50), 6.39532e-5)
	near(t, "e^{-50 D(1/2)}", math.Exp(-50.0/12), 0.0155, 5e-5)
	near(t, "P(Y >= 110)", ChiUpper(50, 110), 0.2322, 5e-5)
	near(t, "((11/10)e^{-1/10})^50", math.Pow(1.1*math.Exp(-0.1), 50), 0.7910, 5e-5)
	near(t, "P(Y <= 90)", ChiLower(50, 90), 0.2468, 5e-5)
	near(t, "((9/10)e^{1/10})^50", math.Pow(0.9*math.Exp(0.1), 50), 0.7649, 5e-5)
	// one pair changes its distance by 10% or more: P(Y <= 0.81k) + P(Y >= 1.21k)
	near(t, "k=50", ChiLower(25, 40.5)+ChiUpper(25, 60.5), 0.3179, 5e-5)
	near(t, "k=300", ChiLower(150, 243)+ChiUpper(150, 363), 0.0142, 5e-5)
}

// Section 7.1: 1000 sets of 50 elements of {0, ..., 9999} and a Gaussian matrix with 300 rows.
func TestOpening(t *testing.T) {
	sets := points()
	img := gaussian(sets, 300)
	type pr struct{ d, fd, c float64 }
	wantPairs := []pr{
		{10, 10.7021, 0.0702}, {10, 10.6185, 0.0618}, {9.7980, 9.3526, -0.0455}, {9.8995, 9.4785, -0.0425},
		{9.8995, 10.3299, 0.0435}, {10, 10.5695, 0.0570}, {10, 10.2871, 0.0287}, {10, 10.2229, 0.0223},
		{9.8995, 10.6946, 0.0803}, {10, 10.7833, 0.0783},
	}
	for p, w := range wantPairs {
		i := 2 * p
		d2 := SymDiff(sets[i], sets[i+1])
		c := Change(img[i], img[i+1], d2)
		near(t, "d", math.Sqrt(float64(d2)), w.d, 5e-5)
		near(t, "f d", math.Sqrt(float64(d2)*(1+c)), w.fd, 5e-5)
		near(t, "change", math.Sqrt(1+c)-1, w.c, 5e-5)
		if p == 0 {
			near(t, "growth of the squared distance", c, 0.1453, 5e-5)
		}
	}
	dc := distChange(AllChanges(sets, img))
	wantInt(t, "pairs", len(dc), 499500)
	// the squared distances of the sample lie between 88 and 100
	lo, hi := 1<<30, 0
	for i := range sets {
		for j := i + 1; j < len(sets); j++ {
			d2 := SymDiff(sets[i], sets[j])
			lo, hi = min(lo, d2), max(hi, d2)
		}
	}
	wantInt(t, "least squared distance", lo, 88)
	wantInt(t, "largest squared distance", hi, 100)
	m, sh := Stats(dc, 0.1)
	near(t, "largest change", m, 0.1963, 5e-5)
	near(t, "share below 10%", sh, 0.9868, 5e-5)
	_, sh5 := Stats(dc, 0.05)
	near(t, "share below 5%", sh5, 0.7812, 5e-5)
}

// The figure d15-dimr-distances: the largest change and the 90% quantile of the changes of distances.
func TestDistancesFigure(t *testing.T) {
	sets := points()
	for _, c := range []struct {
		k        int
		max, q90 float64
	}{
		{50, 0.4906, 0.1682}, {100, 0.4146, 0.1165}, {200, 0.2375, 0.0817}, {500, 0.1500, 0.0519},
		{1000, 0.1121, 0.0364}, {2000, 0.0746, 0.0260},
	} {
		dc := distChange(AllChanges(sets, gaussian(sets, c.k)))
		m, _ := Stats(dc, 0.1)
		near(t, "max", m, c.max, 5e-5)
		near(t, "q90", Quantile(dc, 0.9), c.q90, 5e-5)
	}
}

// Section 7.2, the worked example: 10 sets of 50 elements of {0, ..., 999}, from PCG(2026, 10), and a Gaussian matrix
// with 50 rows, from PCG(2026, 1050).
func TestTenPoints(t *testing.T) {
	sets := RandomSets(10, 50, 1000, rand.New(rand.NewPCG(2026, 10)))
	img := Project(sets, 1000, 50, false, rand.New(rand.NewPCG(2026, 1050)))
	want := [][3]float64{
		{96, 10.4826, 0.0699}, {92, 9.2718, -0.0333}, {90, 10.3982, 0.0961}, {94, 9.8450, 0.0154},
		{94, 10.3337, 0.0658}, {92, 9.3939, -0.0206}, {98, 8.7579, -0.1153}, {88, 9.6797, 0.0319},
		{92, 9.3666, -0.0235}, {88, 9.6893, 0.0329},
	}
	for i, w := range want {
		j := (i + 1) % 10
		d2 := SymDiff(sets[i], sets[j])
		wantInt(t, "squared distance", d2, int(w[0]))
		c := Change(img[i], img[j], d2)
		near(t, "f d", math.Sqrt(float64(d2)*(1+c)), w[1], 5e-5)
		near(t, "change", math.Sqrt(1+c)-1, w[2], 5e-5)
	}
	dc := distChange(AllChanges(sets, img))
	m, sh := Stats(dc, 0.1)
	near(t, "largest", m, 0.1956, 5e-5)
	wantInt(t, "within 10%", int(math.Round(sh*45)), 40)
	_, sh2 := Stats(dc, 0.2)
	wantInt(t, "within 20%", int(math.Round(sh2*45)), 45)
	near(t, "24 ln 10", 24*math.Log(10), 55.26, 5e-3)
}

// Section 7.3: the same 1000 sets and a matrix of signs with 300 rows, from PCG(2026, 301).
func TestSigns(t *testing.T) {
	sets := points()
	dc := distChange(AllChanges(sets, Project(sets, 10000, 300, true, rand.New(rand.NewPCG(2026, 301)))))
	m, sh := Stats(dc, 0.1)
	near(t, "largest", m, 0.1894, 5e-5)
	near(t, "share below 10%", sh, 0.9871, 5e-5)
	near(t, "q90", Quantile(dc, 0.9), 0.0662, 5e-5)
}

// Sections 7.5 and 7.6: bit sampling on 1000 random words of 16 bits, r = 2, c = 2, against a full search.
func TestLSH(t *testing.T) {
	p1, p2 := 7.0/8, 3.0/4
	rho := math.Log(1/p1) / math.Log(1/p2)
	rel(t, "rho", rho, 0.464163)
	kf := math.Log(1000) / math.Log(1/p2)
	rel(t, "log_{4/3} 1000", kf, 24.0118)
	rel(t, "1000^rho", math.Pow(1000, rho), 24.6882)
	lf := math.Pow(1000, rho) / p1
	rel(t, "1000^rho/p1", lf, 28.2151)
	k, l := int(math.Ceil(kf)), int(math.Ceil(lf))
	wantInt(t, "k", k, 25)
	wantInt(t, "L", l, 29)
	near(t, "collision at distance 2", 1-math.Pow(1-math.Pow(p1, 25), 29), 0.6494, 5e-5)
	near(t, "collision at distance 4", 1-math.Pow(1-math.Pow(p2, 25), 29), 0.0216, 5e-5)

	rng := rand.New(rand.NewPCG(2026, 16))
	words := make([]uint16, 1000)
	for i := range words {
		words[i] = uint16(rng.Uint32())
	}
	tab := NewLSH(words, k, l, rand.New(rand.NewPCG(2026, 17)))
	qr := rand.New(rand.NewPCG(2026, 18))
	nearCount, found, sumd, maxd, sumh, wrong := 0, 0, 0, 0, 0, 0
	for i := 0; i < 1000; i++ {
		q := uint16(qr.Uint32())
		best := 99
		for _, w := range words {
			best = min(best, Hamming(q, w))
		}
		idx, h, d := tab.Query(q, 4, 4*l)
		sumd, sumh, maxd = sumd+d, sumh+h, max(maxd, d)
		if idx >= 0 && Hamming(q, words[idx]) > 4 {
			wrong++
		}
		if best <= 2 {
			nearCount++
			if idx >= 0 {
				found++
			}
		}
	}
	wantInt(t, "queries with a word within 2", nearCount, 880)
	wantInt(t, "found within 4", found, 865)
	near(t, "mean distance computations", float64(sumd)/1000, 0.99, 5e-3)
	wantInt(t, "most distance computations", maxd, 2)
	wantInt(t, "hash evaluations per query", sumh/1000, 155)
	wantInt(t, "wrong answers", wrong, 0)
	near(t, "share found", float64(found)/float64(nearCount), 0.983, 5e-4)
	near(t, "collision at distance 5", 1-math.Pow(1-math.Pow(11.0/16, 25), 29), 0.0025, 5e-5)
}

// Section 7.7: MinHash for {1..6} and {3..8} over all 8! orders, and on 1000 random pairs.
func TestMinHash(t *testing.T) {
	a, b := []int{0, 1, 2, 3, 4, 5}, []int{2, 3, 4, 5, 6, 7}
	want(t, "J", Jaccard(a, b), big.NewRat(1, 2))
	pi := []int{0, 1, 2, 3, 4, 5, 6, 7}
	same, all := 0, 0
	var rec func(i int)
	rec = func(i int) {
		if i == len(pi) {
			all++
			if MinHash(a, pi) == MinHash(b, pi) {
				same++
			}
			return
		}
		for j := i; j < len(pi); j++ {
			pi[i], pi[j] = pi[j], pi[i]
			rec(i + 1)
			pi[i], pi[j] = pi[j], pi[i]
		}
	}
	rec(0)
	wantInt(t, "orders", all, 40320)
	want(t, "share", big.NewRat(int64(same), int64(all)), big.NewRat(1, 2))

	mr := rand.New(rand.NewPCG(2026, 1000))
	maxdev, sumdev := 0.0, 0.0
	for i := 0; i < 1000; i++ {
		u := 10 + mr.IntN(31)
		tt := mr.IntN(u + 1)
		a, b := RandomPair(100, u, tt, mr)
		j, _ := Jaccard(a, b).Float64()
		c := 0
		for r := 0; r < 500; r++ {
			p := mr.Perm(100)
			if MinHash(a, p) == MinHash(b, p) {
				c++
			}
		}
		dev := math.Abs(float64(c)/500 - j)
		maxdev = math.Max(maxdev, dev)
		sumdev += dev
	}
	near(t, "largest deviation", maxdev, 0.0769, 5e-5)
	near(t, "mean deviation", sumdev/1000, 0.0134, 5e-5)
}

// Section 7.7: SimHash for two unit vectors at 60 degrees in R^50, 100000 runs from PCG(2026, 60).
func TestSimHash(t *testing.T) {
	x, y := make([]float64, 50), make([]float64, 50)
	x[0] = 1
	y[0], y[1] = 0.5, math.Sqrt(3)/2
	near(t, "share", SimHashShare(x, y, 100000, rand.New(rand.NewPCG(2026, 60))), 0.3340, 5e-5)
}
