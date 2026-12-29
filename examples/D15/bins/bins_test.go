package bins

import (
	"fmt"
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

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

func wantInts(t *testing.T, name string, got any, w string) {
	t.Helper()
	if s := fmt.Sprint(got); s != w {
		t.Errorf("%s = %s, want %s", name, s, w)
	}
}

// Section 2.1: 23 people, and the growth of ln n/ln ln n and of ln ln n/ln 2.
func TestOpening(t *testing.T) {
	near(t, "birthday 23", F(Birthday(23, 365)), 0.5073, 5e-5)
	near(t, "birthday 22", F(Birthday(22, 365)), 0.4757, 5e-5)
	near(t, "birthday bound 23", 1-math.Exp(-23*22/730.0), 0.5000, 5e-5)
	for _, c := range []struct{ n, a, b float64 }{{1e3, 3.574, 2.788}, {1e6, 5.261, 3.788}, {1e9, 6.837, 4.373}} {
		l := math.Log(c.n)
		near(t, "ln n/ln ln n", l/math.Log(l), c.a, 5e-4)
		near(t, "ln ln n/ln 2", math.Log(l)/math.Ln2, c.b, 5e-4)
	}
}

// Section 2.2: the bound of thm:bins-chernoff and the forms of cor:bins-chernoff-forms against exact
// binomial tails, for all n <= 200 and five values of p, then the numbers of the worked example.
func TestChernoff(t *testing.T) {
	ps := []*big.Rat{big.NewRat(1, 20), big.NewRat(1, 4), big.NewRat(1, 3), big.NewRat(1, 2), big.NewRat(9, 10)}
	count := 0
	for n := 1; n <= 200; n++ {
		for _, p := range ps {
			f := BinomPMF(n, p)
			up := UpperTails(f)
			mu := float64(n) * F(p)
			low := new(big.Rat) // P(X <= a - 1)
			for a := 0; a <= n; a++ {
				x := float64(a)
				if a > 0 {
					low.Add(low, f[a-1])
				}
				lowA := F(new(big.Rat).Add(low, f[a])) // P(X <= a)
				if x > mu {
					d := x/mu - 1
					e := F(up[a])
					if e > Chernoff(mu, d)*(1+1e-9) {
						t.Errorf("n=%d p=%v a=%d: tail %g above bound %g", n, p, a, e, Chernoff(mu, d))
					}
					if d <= 1 && e > math.Exp(-d*d*mu/3)*(1+1e-9) {
						t.Errorf("n=%d p=%v a=%d: tail above e^(-d^2 mu/3)", n, p, a)
					}
					if x >= 2*math.E*mu && e > math.Pow(2, -x)*(1+1e-9) {
						t.Errorf("n=%d p=%v a=%d: tail above 2^-R", n, p, a)
					}
					count++
				}
				if x < mu {
					d := 1 - x/mu
					b := ChernoffLower(mu, d)
					if lowA > b*(1+1e-9) || b > math.Exp(-d*d*mu/2)*(1+1e-9) {
						t.Errorf("n=%d p=%v a=%d: lower tail %g, bound %g", n, p, a, lowA, b)
					}
					count++
				}
			}
		}
	}
	wantInt(t, "tails checked", count, 101254)
	// 100 fair coins: 75 and 60 heads
	up := UpperTails(BinomPMF(100, big.NewRat(1, 2)))
	rel(t, "P(X>=75)", F(up[75]), 2.81814e-7)
	rel(t, "thm 75", Chernoff(50, 0.5), 0.00447216)
	rel(t, "d^2/3 75", math.Exp(-50*0.25/3), 0.0155039)
	rel(t, "hoeffding 75", math.Exp(-12.5), 3.72665e-6)
	rel(t, "P(X>=60)", F(up[60]), 0.028444)
	rel(t, "thm 60", Chernoff(50, 0.2), 0.390904)
	rel(t, "d^2/3 60", math.Exp(-50*0.04/3), 0.513417)
	// 1000 fair coins: 600 heads
	up = UpperTails(BinomPMF(1000, big.NewRat(1, 2)))
	rel(t, "P(X>=600)", F(up[600]), 1.36423e-10)
	rel(t, "thm 600", Chernoff(500, 0.2), 8.33107e-5)
	rel(t, "d^2/3 600", math.Exp(-500*0.04/3), 0.00127263)
	rel(t, "hoeffding 600", math.Exp(-20), 2.06115e-9)
	// the exponent 1/2 fails for the upper tail (an exercise)
	rel(t, "thm d=1 mu=10", Chernoff(10, 1), 0.0210061)
	rel(t, "e^-5", math.Exp(-5), 0.00673795)
	if Chernoff(10, 1) <= math.Exp(-5) {
		t.Error("the upper bound with exponent 1/2 should fail at delta = 1, mu = 10")
	}
}

// Section 2.3: the median trick.
func TestMedian(t *testing.T) {
	wantInt(t, "copies for 1e-6", int(math.Ceil(8*math.Log(1e6))), 111)
	for k := 0; k <= 60; k++ {
		if e := F(MedianFail(k)); e > math.Exp(-float64(2*k+1)/8) {
			t.Errorf("k=%d: %g above e^(-(2k+1)/8)", k, e)
		}
	}
	for _, c := range []struct {
		k    int
		e, b float64
	}{{2, 0.103516, 0.535261}, {5, 0.0343275, 0.25284}, {10, 0.00642271, 0.0724398}, {55, 7.39642e-9, 9.42245e-7}} {
		rel(t, fmt.Sprintf("exact k=%d", c.k), F(MedianFail(c.k)), c.e)
		rel(t, fmt.Sprintf("bound k=%d", c.k), math.Exp(-float64(2*c.k+1)/8), c.b)
	}
}

// Section 2.4: the upper bound on the maximum load.
func TestMaxLoad(t *testing.T) {
	for _, c := range []struct {
		n    float64
		m    float64
		M    int
		lfac float64
	}{{1e3, 10.7227, 11, -17.5023}, {1e6, 15.7844, 16, -30.6719}, {1e9, 20.5096, 21, -45.3801}} {
		l := math.Log(c.n)
		m := 3 * l / math.Log(l)
		near(t, "3 ln n/ln ln n", m, c.m, 5e-5)
		wantInt(t, "M", int(math.Ceil(m)), c.M)
		lg, _ := math.Lgamma(float64(c.M + 1))
		near(t, "ln(1/M!)", -lg, c.lfac, 5e-5)
		if -lg > -2*l {
			t.Errorf("n=%g: 1/M! above n^-2", c.n)
		}
	}
	// (e/x)^x <= n^-2 at x = 3 ln n/ln ln n, for every n from 3 to 10^6
	for n := 3; n <= 1000000; n++ {
		l := math.Log(float64(n))
		m := 3 * l / math.Log(l)
		if m*(math.Log(m)-1) < 2*l*(1-1e-12) {
			t.Errorf("n=%d: (e/M)^M above n^-2", n)
		}
	}
	// the exact law of one load for n = 1000 against C(n, M) n^-M and 1/M!
	n := 1000
	up := UpperTails(BinomPMF(n, big.NewRat(1, int64(n))))
	for _, c := range []struct {
		M       int
		p, b, f float64
	}{{4, 0.0189268, 0.0414171, 0.0416667}, {11, 9.59996e-9, 2.37069e-8, 2.50521e-8}} {
		b := new(big.Rat).SetInt(new(big.Int).Binomial(int64(n), int64(c.M)))
		b.Quo(b, new(big.Rat).SetInt(new(big.Int).Exp(big.NewInt(int64(n)), big.NewInt(int64(c.M)), nil)))
		rel(t, fmt.Sprintf("P(load>=%d)", c.M), F(up[c.M]), c.p)
		rel(t, fmt.Sprintf("C(n,%d)n^-M", c.M), F(b), c.b)
		rel(t, fmt.Sprintf("1/%d!", c.M), 1/math.Gamma(float64(c.M+1)), c.f)
	}
}

// Section 2.5: the facts behind the two Poisson bounds, and the threshold of cor:bins-max-load-lower.
func TestPoisson(t *testing.T) {
	for m := 1; m <= 170; m++ {
		mf := float64(m)
		if math.Gamma(mf+1) > math.E*math.Sqrt(mf)*math.Pow(mf/math.E, mf)*(1+1e-12) {
			t.Errorf("m=%d: m! above e sqrt(m) (m/e)^m", m)
		}
		if lo, hi := PoissonCDF(mf, m), 1-PoissonCDF(mf, m-1); lo < 0.5 || hi < 0.5 {
			t.Errorf("m=%d: P(Y<=m) = %g, P(Y>=m) = %g", m, lo, hi)
		}
	}
	rel(t, "P(Poi(1)<=1)", PoissonCDF(1, 1), 0.735759)
	rel(t, "P(Poi(10)<=10)", PoissonCDF(10, 10), 0.58304)
	rel(t, "P(Poi(100)<=100)", PoissonCDF(100, 100), 0.526562)
	for _, c := range []struct {
		n    float64
		k    int
		a, b bool
	}{{100, 4, false, false}, {1e3, 4, true, true}, {1e6, 6, true, true}, {1e9, 7, true, true}} {
		k, a, b := LowerK(c.n)
		if k != c.k || a != c.a || b != c.b {
			t.Errorf("n=%g: k=%d a=%v b=%v, want %d %v %v", c.n, k, a, b, c.k, c.a, c.b)
		}
	}
	// for n <= 200000, the condition k! <= n/(e ln 2n) fails exactly for 3 <= n <= 83 and 94 <= n <= 442
	fails, start := "", 0
	for n := 3; n <= 200001; n++ {
		_, _, b := LowerK(float64(n))
		if !b && start == 0 {
			start = n
		}
		if b && start != 0 {
			fails += fmt.Sprintf("[%d %d]", start, n-1)
			start = 0
		}
	}
	if fails != "[3 83][94 442]" {
		t.Errorf("the condition fails on %s", fails)
	}
	// k! <= n/(2e ln n) implies k! <= n/(e ln 2n), since ln 2n <= 2 ln n for n >= 2
	for n := 3; n <= 200000; n++ {
		if _, a, b := LowerK(float64(n)); a && !b {
			t.Errorf("n=%d: the first inequality holds and the second fails", n)
		}
	}
	// From 443 to e^(e^3): ln n/ln ln n increases for n >= 16, so k is constant on blocks of n, and n/ln 2n
	// increases, so it is enough to check n = 443 and the first n of each later block (k = 5, 6 and 7).
	top := math.Exp(math.Exp(3))
	L := func(n float64) float64 { return math.Log(n) / math.Log(math.Log(n)) }
	if k, _, b := LowerK(443); k != 4 || !b {
		t.Errorf("n = 443: k=%d b=%v", k, b)
	}
	starts := 0
	for k := 5; float64(k-1) < L(top); k++ {
		lo, hi := 443.0, top // L(lo) <= k-1 < L(hi)
		for hi-lo > 1 {
			mid := math.Floor((lo + hi) / 2)
			if L(mid) > float64(k-1) {
				hi = mid
			} else {
				lo = mid
			}
		}
		if kk, _, b := LowerK(hi); kk != k || !b {
			t.Errorf("block k=%d starts at n=%g: k=%d b=%v", k, hi, kk, b)
		}
		starts++
	}
	wantInt(t, "blocks checked", starts, 3)
	if L(top) >= 7 {
		t.Errorf("ln n/ln ln n at e^(e^3) is %g, not below 7", L(top))
	}
	// the law of one load, 1000 balls in 1000 bins
	r := rand.New(rand.NewPCG(5, 1000))
	wantInts(t, "counts", Counts(Throw(1000, 1000, 1, r)), "[356 381 188 60 12 3]")
}

// Section 2.6: empty bins and the coupon collector, with the run of 20 balls in 20 bins.
func TestEmpty(t *testing.T) {
	near(t, "empty 20 in 20", EmptyMean(20, 20), 7.169718, 5e-7)
	want(t, "6 H_6", CouponMean(6), big.NewRat(147, 10))
	near(t, "6 ln 6", 6*math.Log(6), 10.75, 5e-3)
	for _, c := range []struct {
		c, t    int
		p, b, e float64
	}{{1, 17, 0.255368, 0.270439, 0.367879}, {2, 23, 0.089235, 0.090570, 0.135335}, {3, 29, 0.030214, 0.030332, 0.049787}} {
		wantInt(t, "t", int(math.Ceil(6*math.Log(6)+6*float64(c.c))), c.t)
		near(t, "P(T>t)", F(CouponTail(6, c.t)), c.p, 5e-7)
		near(t, "6(5/6)^t", 6*math.Pow(5.0/6, float64(c.t)), c.b, 5e-7)
		near(t, "e^-c", math.Exp(-float64(c.c)), c.e, 5e-7)
	}
	r := rand.New(rand.NewPCG(20, 20))
	l1 := Throw(20, 20, 1, r)
	l2 := Throw(20, 20, 2, r)
	wantInts(t, "one choice", l1, "[1 1 0 1 1 1 0 1 2 1 3 0 0 0 2 0 2 1 1 2]")
	wantInts(t, "two choices", l2, "[0 1 2 1 0 1 1 1 0 1 1 1 1 1 2 1 0 1 2 2]")
	wantInt(t, "max one", MaxLoad(l1), 3)
	wantInt(t, "empty one", Empty(l1), 6)
	wantInt(t, "max two", MaxLoad(l2), 2)
	wantInt(t, "empty two", Empty(l2), 4)
}

// Section 2.7: the layers for n = 10^6, the size of the error term, and one run of each rule.
func TestTwoChoices(t *testing.T) {
	n := 1e6
	b := Betas(n)
	for k, w := range []float64{183940, 91969.9, 22992.5, 1437.03, 5.61339} {
		rel(t, fmt.Sprintf("beta_%d", 6+k), b[k], w)
	}
	rel(t, "n p_9", b[3]*b[3]/n, 2.06505)
	near(t, "2 ln n", 2*math.Log(n), 27.6310, 5e-5)
	wantInt(t, "i*", IStar(n), 9)
	near(t, "log2 log2 n", math.Log2(math.Log2(n)), 4.3170, 5e-5)
	for _, c := range []struct {
		n float64
		i int
	}{{1e3, 7}, {1e6, 9}, {1e9, 10}, {1e12, 10}} {
		i := IStar(c.n)
		wantInt(t, "i*", i, c.i)
		if i > 5+int(math.Ceil(math.Log2(math.Log2(c.n)))) {
			t.Errorf("n=%g: i* = %d too big", c.n, i)
		}
	}
	for n := 3.0; n < 1e12; n *= 1.01 {
		l := math.Log(n)
		if math.Log2(math.Log2(n))+1+648*math.Pow(l, 4) > 700*math.Pow(l, 4) {
			t.Errorf("n=%g: error sum above 700 ln^4 n", n)
		}
	}
	lo := 3.0
	for 700*math.Pow(math.Log(lo), 4) > lo {
		lo *= 1.001
	}
	if lo < 7.5e7 || lo > 7.7e7 {
		t.Errorf("700 ln^4 n < n from n = %g", lo)
	}
	r := rand.New(rand.NewPCG(7, 1000000))
	l := Throw(1000000, 1000000, 2, r)
	wantInts(t, "two choices", AtLeast(l), "[1000000 761719 229414 8859 8]")
	l = Throw(1000000, 1000000, 1, r)
	wantInts(t, "one choice", AtLeast(l), "[1000000 632087 264527 80203 18966 3543 575 84 14 1]")
	l = ThrowLeft(1000000, 1000000, r)
	wantInts(t, "left", AtLeast(l), "[1000000 771932 223655 4413]")
	l = Throw(1000000, 2000000, 2, r)
	wantInts(t, "2n balls", AtLeast(l), "[1000000 964347 748384 271114 16131 24]")
}

// Exercise exr:bins-compute: the largest load with one and two choices, 10^4 runs for n = 10^3 and 100 runs
// for n = 10^6. The histograms map a largest load to the number of runs.
func TestCompute(t *testing.T) {
	if testing.Short() {
		t.Skip("long")
	}
	w := map[[2]int]string{
		{1000, 1}:    "map[4:224 5:5313 6:3645 7:700 8:111 9:6 10:1]",
		{1000, 2}:    "map[2:1 3:9937 4:62]",
		{1000000, 1}: "map[8:32 9:57 10:10 13:1]",
		{1000000, 2}: "map[4:100]",
	}
	for _, c := range []struct{ n, runs int }{{1000, 10000}, {1000000, 100}} {
		for d := 1; d <= 2; d++ {
			r := rand.New(rand.NewPCG(uint64(d), uint64(c.n)))
			h := map[int]int{}
			for range c.runs {
				h[MaxLoad(Throw(c.n, c.n, d, r))]++
			}
			wantInts(t, fmt.Sprintf("n=%d d=%d", c.n, d), h, w[[2]int{c.n, d}])
		}
	}
}

// Numbers of the text that need no exact tails: the mean count of empty bins for 1000 balls, the least c
// with (e/(1 + delta))-type bound at most 2^-R for R >= c mu (an exercise), the means n e^-1/k! of the
// Poisson model for 1000 bins, and the growth rates phi_d of Section 2.8.
func TestExtras(t *testing.T) {
	near(t, "EZ 1000", EmptyMean(1000, 1000), 367.695, 5e-4)
	near(t, "2e^-8", 2*math.Exp(-8), 0.000670925, 5e-10)
	near(t, "n/e 20", 20/math.E, 7.357589, 5e-7)
	// the bound exp(-mu phi(c - 1)) of thm:bins-chernoff is at most 2^-(c mu) exactly when
	// c ln(c/2) - c + 1 >= 0, that is c >= 4.31107
	g := func(c float64) float64 { return c*math.Log(c/2) - c + 1 }
	lo, hi := 3.0, 2*math.E
	for range 100 {
		if mid := (lo + hi) / 2; g(mid) < 0 {
			lo = mid
		} else {
			hi = mid
		}
	}
	near(t, "least c", lo, 4.31107, 5e-6)
	near(t, "g(2e)", g(2*math.E), 1, 1e-12)
	for k, w := range []float64{367.879, 367.879, 183.940, 61.313, 15.328, 3.066} {
		near(t, fmt.Sprintf("n e^-1/%d!", k), 1000*math.Exp(-1)/math.Gamma(float64(k+1)), w, 5e-4)
	}
	// phi_d is the root in (1, 2) of x^d = 1 + x + ... + x^(d-1)
	for _, c := range []struct {
		d           int
		phi, dlnphi float64
	}{{2, 1.618034, 0.962424}, {3, 1.839287, 1.828134}, {4, 1.927562, 2.625024}} {
		h := func(x float64) float64 {
			s := 0.0
			for j := range c.d {
				s += math.Pow(x, float64(j))
			}
			return math.Pow(x, float64(c.d)) - s
		}
		a, b := 1.0, 2.0
		for range 100 {
			if m := (a + b) / 2; h(m) < 0 {
				a = m
			} else {
				b = m
			}
		}
		near(t, "phi_d", a, c.phi, 5e-7)
		near(t, "d ln phi_d", float64(c.d)*math.Log(a), c.dlnphi, 5e-7)
	}
	near(t, "e^2/27 exponent", 2*(2-3*math.Log(3)), -2.591674, 5e-7)
	near(t, "log2 log2 n - ln ln n/ln 2", -math.Log(math.Ln2)/math.Ln2, 0.528766, 5e-7)
	rel(t, "(e/4)^20", math.Pow(math.E/4, 20), 0.000441255)
	near(t, "rho(10^6)", Rho(1e6), 25356, 0.5)
	near(t, "rho(10^9)", Rho(1e9), 1.718e7, 5e3)
	near(t, "rho(100)", Rho(100), 6.943, 5e-4)
	near(t, "rho(442)", Rho(442), 23.967, 5e-4)
	near(t, "2 exp(-1000/(24e))", 2*math.Exp(-1000/(24*math.E)), 4.41e-7, 5e-10)
	near(t, "e^(e^3)", math.Exp(math.Exp(3)), 5.28491e8, 5e3)
}
