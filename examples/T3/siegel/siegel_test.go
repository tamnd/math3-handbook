package siegel

import (
	"flag"
	"math"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
	"github.com/tamnd/math3-handbook/examples/T3/characters"
	"github.com/tamnd/math3-handbook/examples/T3/explicit"
	"github.com/tamnd/math3-handbook/examples/T3/pnt"
	"github.com/tamnd/math3-handbook/examples/T3/progressions"
)

// The default run uses the discriminants down to -10^5. With -args -long the lists go down to -10^6, which takes about 15
// seconds on one busy core.
var long = flag.Bool("long", false, "compute all lists of the chapter")

func near(t *testing.T, name string, got, want, eps float64) {
	t.Helper()
	if !(math.Abs(got-want) <= eps) {
		t.Errorf("%s = %.9g, want %.9g within %g", name, got, want, eps)
	}
}

func same(t *testing.T, name string, got, want int) {
	t.Helper()
	if got != want {
		t.Errorf("%s = %d, want %d", name, got, want)
	}
}

func TestClassNumber(t *testing.T) {
	for D, h := range map[int]int{-3: 1, -4: 1, -7: 1, -8: 1, -15: 2, -20: 2, -23: 3, -47: 5, -67: 1, -71: 7, -95: 8, -163: 1} {
		same(t, "h", ClassNumber(D), h)
		// the class number gives the value of the L-series
		near(t, "L(1, χ)", LOne(D, h), real(characters.L(1, characters.Quadratic(D))), 1e-10)
	}
	near(t, "L(1, χ) √163/π", real(characters.L(1, characters.Quadratic(-163)))*math.Sqrt(163)/math.Pi, 1, 1e-10)
	near(t, "L(1, χ) for -163", LOne(-163, 1), 0.246069, 5e-7)
	near(t, "L(1, χ) for -7", LOne(-7, 1), 1.187410, 5e-7)
	near(t, "L(1, χ) for -15", LOne(-15, 2), 1.622311, 5e-7)
	near(t, "L(1, χ) for -23", LOne(-23, 3), 1.965202, 5e-7)
	h, f := ClassNumbers(3000), Fundamental(3000)
	for n := 3; n <= 3000; n++ {
		if f[n] != characters.Fundamental(-n) {
			t.Fatalf("fundamental discriminant %d", -n)
		}
		if f[n] {
			same(t, "h from the list", int(h[n]), ClassNumber(-n))
		}
	}
}

func TestPositiveDiscriminants(t *testing.T) {
	least, at := math.Inf(1), 0
	for D := 2; D <= 1000; D++ {
		if characters.Fundamental(D) {
			if L := real(characters.L(1, characters.Quadratic(D))); L < least {
				least, at = L, D
			}
		}
	}
	same(t, "D with the least value", at, 437)
	near(t, "least value", least, 0.291061, 5e-7)
}

func TestRows(t *testing.T) {
	X := 100000
	if *long {
		X = 1000000
	}
	rows := Rows(X)
	least, last, count := math.Inf(1), map[int]int{}, map[int]int{}
	var records []int
	sum := map[int]int{}
	for _, r := range rows {
		if r.L < least {
			least = r.L
			records = append(records, r.D)
		}
		last[r.H] = r.D
		count[r.H]++
		for _, Y := range []int{1000, 10000, 100000, 1000000} {
			if -r.D <= Y {
				sum[Y] += r.H
			}
		}
	}
	want := []int{-3, -43, -67, -163, -85507}
	if *long {
		want = append(want, -111763, -166147, -222643, -462883, -958483, -991027)
		same(t, "number of discriminants to -10^6", len(rows), 303968)
		same(t, "sum of h to -10^6", sum[1000000], 93532818)
	} else {
		same(t, "number of discriminants to -10^5", len(rows), 30392)
	}
	if !slices.Equal(records, want) {
		t.Errorf("records %v, want %v", records, want)
	}
	for h, r := range [][2]int{1: {-163, 9}, {-427, 18}, {-907, 16}, {-1555, 54}, {-2683, 25}, {-3763, 51}, {-5923, 31}, {-6307, 131}, {-10627, 34}, {-13843, 87}} {
		if h > 0 {
			same(t, "last D", last[h], r[0])
			same(t, "number of D", count[h], r[1])
		}
	}
	same(t, "sum of h to -10^3", sum[1000], 2941)
	same(t, "sum of h to -10^4", sum[10000], 93501)
	same(t, "sum of h to -10^5", sum[100000], 2956728)

	slices.SortFunc(rows, func(a, b Row) int {
		if a.L < b.L {
			return -1
		}
		return 1
	})
	if *long {
		for i, r := range []Row{{-991027, 63, 0.198814, 0}, {-958483, 66, 0.211788, 0}, {-462883, 46, 0.212409, 0},
			{-546067, 51, 0.216819, 0}, {-827227, 63, 0.217610, 0}, {-222643, 33, 0.219715, 0}} {
			same(t, "D", rows[i].D, r.D)
			same(t, "h", rows[i].H, r.H)
			near(t, "L", rows[i].L, r.L, 6e-7)
		}
	}
	rows = slices.DeleteFunc(rows, func(r Row) bool { return r.D >= -4 })
	slices.SortFunc(rows, func(a, b Row) int {
		if a.Score < b.Score {
			return -1
		}
		return 1
	})
	D := []int{-163, -427, -67, -403, -85507}
	score := []float64{0.4006, 0.5477, 0.5512, 0.5607, 0.5743}
	if *long {
		D = []int{-163, -991027, -462883, -427, -67, -222643, -111763, -958483, -166147, -546067}
		score = []float64{0.4006, 0.5219, 0.5456, 0.5477, 0.5512, 0.5516, 0.5533, 0.5555, 0.5558, 0.5596}
	}
	for i := range D {
		same(t, "D", rows[i].D, D[i])
		near(t, "score", rows[i].Score, score[i], 5.1e-5)
	}
}

func TestMeanClassNumber(t *testing.T) {
	c := 1.0
	for _, p := range arith.Primes(1000000) {
		c *= 1 - 1/(float64(p)*float64(p)*float64(p+1))
	}
	near(t, "product", c, 0.881514, 5e-7)
	near(t, "constant", c/(3*math.Pi), 0.093532, 5e-7)
}

func TestRepresentations(t *testing.T) {
	primes := arith.Primes(1000000)
	near(t, "product over all primes", Factor(1, 2, primes), 0.373956, 5e-7)
	near(t, "factor of 10^k", Factor(10, 2, primes), 0.787275, 5e-7)
	near(t, "factor of even n", Factor(2, 2, primes), 0.747912, 5e-7)
	near(t, "factor for cubes", Factor(1, 3, primes), 0.697501, 5e-7)
	near(t, "factor of 10^k for cubes", Factor(10, 3, primes), 0.939396, 5e-7)
	near(t, "factor of 30030", Factor(30030, 2, primes), 0.982952, 5e-7)
	for _, r := range []struct {
		n, k, count int
		main        float64
	}{
		{100, 2, 21, 22.9}, {1000, 2, 138, 139.0}, {10000, 2, 973, 980.2}, {100000, 2, 7580, 7580.5}, {1000000, 2, 61842, 61900.7},
		{30030, 2, 3184, 3222.9}, {1000003, 2, 29304, 29402.9},
		{1000, 3, 158, 165.9}, {10000, 3, 1156, 1169.6}, {100000, 3, 9015, 9045.2}, {1000000, 3, 73735, 73861.4},
	} {
		same(t, "representations", Representations(r.n, r.k), r.count)
		near(t, "main term", Factor(r.n, r.k, primes)*pnt.Li(float64(r.n)), r.main, 0.051)
	}
	same(t, "representations of 20", Representations(20, 2), 6)
	same(t, "representations of 30", Representations(30, 2), 7)
	near(t, "factor of 30", Factor(30, 2, primes), 0.944731, 5e-7)
	near(t, "main term for 30", Factor(30, 2, primes)*pnt.Li(30), 11.3, 0.051)
	squarefree := PowerFree(2000, 2)
	for n := 3; n <= 2000; n++ {
		if !slices.ContainsFunc(primes, func(p int) bool { return p < n && squarefree[n-p] }) {
			t.Errorf("%d is not a prime plus a squarefree number", n)
		}
	}
	for x, v := range map[int]float64{1000: 0.38249, 10000: 0.37498, 100000: 0.37436, 1000000: 0.37403} {
		near(t, "mean of φ(p-1)/(p-1)", PhiMean(x), v, 5.1e-6)
	}
	free := PowerFree(1000002, 2)
	count := 0
	progressions.EachPrime(1000000, func(p int) {
		if free[p+2] {
			count++
		}
		switch p {
		case 997:
			same(t, "p + 2 squarefree", count, 128)
		case 99991:
			same(t, "p + 2 squarefree", count, 7192)
		}
	})
	same(t, "p + 2 squarefree", count, 58692)
	near(t, "main term", Factor(2, 2, primes)*pnt.Li(1e6), 58805.7, 0.051)
}

func TestErrors(t *testing.T) {
	lambda := explicit.Mangoldt(1000000)
	for _, r := range []struct {
		x, class    int
		share, e    float64
		Q, q, a     int
		worst, size float64
	}{
		{1000, 5, 6.17, 8.13, 47, 34, 33, 20.2, 72.2},
		{10000, 6, 61.73, 35.10, 84, 16, 5, 63.0, 480.8},
		{100000, 109, 617.28, 121.87, 132, 53, 29, 186.8, 3360.5},
		{1000000, 55, 6172.84, 404.82, 190, 34, 13, 726.9, 24308.7},
	} {
		near(t, "share", float64(r.x)/162, r.share, 0.0051)
		e, a := WorstClass(r.x, 163, lambda)
		near(t, "largest error modulo 163", e, r.e, 0.0051)
		same(t, "class", a, r.class)
		L := math.Log(float64(r.x))
		same(t, "Q", int(L*L), r.Q)
		w, q, b := WorstModulus(r.x, r.Q, lambda)
		near(t, "largest error", w, r.worst, 0.051)
		same(t, "modulus", q, r.q)
		same(t, "class", b, r.a)
		near(t, "x exp(-√log x)", float64(r.x)*math.Exp(-math.Sqrt(L)), r.size, 0.051)
	}
	psi := make([]float64, 163)
	for n := 1; n <= 1000; n++ {
		psi[n%163] += lambda[n]
	}
	empty := 0
	for a := 1; a < 163; a++ {
		if psi[a] == 0 {
			empty++
		}
	}
	same(t, "classes with no prime power up to 1000", empty, 28)
}

func TestFourFactors(t *testing.T) {
	b := FourFactors(-3, -4, 2000)
	for n, v := range map[int]int{1: 1, 2: 0, 3: 0, 4: 1, 5: 0, 7: 0, 9: 1, 13: 4, 16: 1, 25: 2, 36: 1, 37: 4, 49: 2, 52: 4} {
		same(t, "coefficient", b[n], v)
	}
	if slices.Min(b) < 0 {
		t.Error("a coefficient is negative")
	}
}

func TestBadTerm(t *testing.T) {
	near(t, "x^{-0.01}/0.99", math.Pow(1e10, -0.01)/0.99, 0.8024, 5e-5)
	near(t, "q for A = 2", math.Pow(math.Log(1e10), 2), 530.19, 0.005)
	near(t, "Tatuzawa and class number 1", math.Pow(64*7776*math.Pi, 4), 5.975e24, 1e21)
	near(t, "bound for q = 163", 1/(192*math.Pow(256*163, 1.0/16)), 0.00268, 5e-6)
}

func TestLeastPrimes(t *testing.T) {
	size := func(q int) float64 { return float64(q) * math.Pow(math.Log(float64(q)), 2) }
	for q, p := range map[int]int{3: 7, 10: 19, 100: 487, 163: 4451, 300: 1489} {
		if got := progressions.LastFirstPrime(q, 100000); got != p {
			same(t, "largest least prime", got, p)
		}
	}
	primes := arith.Primes(60000)
	for q := 3; q <= 300; q++ {
		seen, missing, last := make([]bool, q), len(progressions.Units(q)), 0
		for _, p := range primes {
			if missing > 0 && !seen[p%q] && q%p != 0 {
				seen[p%q], last = true, p
				missing--
			}
		}
		if r := float64(last) / size(q); missing > 0 || r > 1.934 || q > 5 && r > 1.445 {
			t.Errorf("q = %d has the quotient %v", q, r)
		}
	}
}
