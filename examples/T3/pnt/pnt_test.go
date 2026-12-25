package pnt

import (
	"math"
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.10g, want %.10g", name, got, want)
	}
}

// The table of Section 3.1 and the larger values of Section 3.9.
func TestPrimeCount(t *testing.T) {
	for _, c := range []struct {
		x, pi, steps int
		simple, li   float64 // x/log x and li(x)
	}{
		{10, 4, 3, 4.3, 5.1},
		{100, 25, 35, 21.7, 29.1},
		{1000, 168, 192, 144.8, 176.6},
		{10000, 1229, 994, 1085.7, 1245.1},
		{100000, 9592, 5002, 8685.9, 9628.8},
		{1000000, 78498, 24652, 72382.4, 78626.5},
		{10000000, 664579, 122586, 620420.7, 664917.4},
		{100000000, 5761455, 614552, 5428681.0, 5762208.3},
		{1000000000, 50847534, 3092168, 48254942.4, 50849233.9},
		{10000000000, 455052511, 15697618, 434294481.9, 455055613.5},
		{1000000000000, 37607912018, 413540485, 36191206825.3, 37607950279.8},
	} {
		if testing.Short() && c.x > 10000000000 {
			continue
		}
		pi, steps := PrimeCount(c.x)
		if pi != c.pi || steps != c.steps {
			t.Errorf("PrimeCount(%d) = %d, %d, want %d, %d", c.x, pi, steps, c.pi, c.steps)
		}
		x := float64(c.x)
		near(t, "x/log x", x/math.Log(x), c.simple, 0.05001)
		near(t, "li", Li(x), c.li, 0.05001)
	}
	near(t, "li(10^6)", Li(1e6), 78626.504, 1e-3)
}

func TestPhi(t *testing.T) {
	if got := Phi(100, []int{2, 3, 5, 7}); got != 22 {
		t.Errorf("Phi(100, 7) = %d, want 22", got)
	}
	for x := 1; x <= 5000; x++ {
		primes := arith.Primes(isqrt(x))
		want := Phi(x, primes) + len(primes) - 1
		if got, _ := PrimeCount(x); got != want {
			t.Fatalf("PrimeCount(%d) = %d, and Legendre gives %d", x, got, want)
		}
	}
}

func power10(x int) bool {
	for x%10 == 0 {
		x /= 10
	}
	return x == 1
}

func TestRows(t *testing.T) {
	rows := Rows(1000000, power10)[1:]
	want := []Row{
		{10, 4, 5.3471, 7.8320, -1, 2, 0.090476, -1.234318, 17},
		{100, 25, 83.7284, 94.0453, 1, 4, 0.031132, -1.201753, 1060},
		{1000, 168, 956.2453, 996.6809, 2, 12, 0.004412, -1.156719, 76127},
		{10000, 1229, 9895.9914, 10013.3967, -23, 43, -0.002083, -1.152967, 5736396},
		{100000, 9592, 99685.3893, 100051.5640, -48, 132, -0.000487, -1.153884, 454396537},
		{1000000, 78498, 998484.1750, 999586.5975, 212, 368, 0.000201, -1.154834, 37550402023},
	}
	for i, w := range want {
		r := rows[i]
		if r.X != w.X || r.Pi != w.Pi || r.M != w.M || r.MaxM != w.MaxM || r.SumPrimes != w.SumPrimes {
			t.Errorf("row %+v, want %+v", r, w)
		}
		near(t, "theta", r.Theta, w.Theta, 6e-5)
		near(t, "psi", r.Psi, w.Psi, 6e-5)
		near(t, "sum mu/n", r.MuOverN, w.MuOverN, 6e-7)
		near(t, "sum (Lambda-1)/n", r.Lambda1, w.Lambda1, 6e-7)
	}
	last := rows[5]
	near(t, "psi - x", last.Psi-1e6, -413.40, 6e-3)
	near(t, "primes sum ratio", float64(last.SumPrimes)*2*math.Log(1e6)/1e12, 1.0376, 6e-5)
	for i, w := range [][4]float64{ // pi log x/x, pi/li, theta/x, psi/x
		{0.9210, 0.7812, 0.5347, 0.7832}, {1.1513, 0.8597, 0.8373, 0.9405},
		{1.1605, 0.9515, 0.9562, 0.9967}, {1.1320, 0.9871, 0.9896, 1.0013},
		{1.1043, 0.9962, 0.9969, 1.0005}, {1.0845, 0.9984, 0.9985, 0.9996},
	} {
		r, x := rows[i], float64(rows[i].X)
		near(t, "pi log x/x", float64(r.Pi)*math.Log(x)/x, w[0], 5.001e-5)
		near(t, "pi/li", float64(r.Pi)/Li(x), w[1], 5.001e-5)
		near(t, "theta/x", r.Theta/x, w[2], 5.001e-5)
		near(t, "psi/x", r.Psi/x, w[3], 5.001e-5)
	}
}

// |M(x)| < sqrt(x) for 1 < x <= 10^6.
func TestMertensBound(t *testing.T) {
	m := 0
	arith.Blocks(1000000, 1<<16, func(b *arith.Block) {
		for i, v := range b.Mu {
			m += v
			if x := b.Lo + i; x > 1 && m*m >= x {
				t.Errorf("M(%d) = %d", x, m)
			}
		}
	})
}

func TestLiTerms(t *testing.T) {
	want := map[int]float64{1: 72382.4, 2: 77621.6, 3: 78380.1, 4: 78544.8, 5: 78592.5, 6: 78609.7, 8: 78621.0,
		10: 78624.6, 12: 78626.5, 14: 78627.9, 16: 78629.3, 20: 78634.5, 25: 78678.3}
	for n, w := range want {
		near(t, "LiTerms", LiTerms(1e6, n), w, 0.05001)
	}
	near(t, "x/(log x - 1) - pi, 10^4", 1229-1e4/(math.Log(1e4)-1), 11.02, 6e-3)
	near(t, "10^6", 78498-1e6/(math.Log(1e6)-1), 467.55, 6e-3)
	near(t, "10^8", 5761455-1e8/(math.Log(1e8)-1), 21151.19, 6e-3)
	near(t, "10^10", 455052511-1e10/(math.Log(1e10)-1), 1040539.71, 6e-3)
}

func TestSelberg(t *testing.T) {
	primes := arith.Primes(1000000)
	for _, c := range []struct {
		x                    int
		squares, pairs, rest float64 // rest is (sum - 2x log x)/x
	}{
		{100, 309.1, 177.3, -4.3466}, {1000, 5687.0, 3552.4, -4.5761}, {10000, 81399.4, 56378.0, -4.6429},
		{100000, 1048435.9, 788240.5, -4.6591}, {1000000, 12796869.5, 10168349.2, -4.6658},
	} {
		var list []int
		for _, p := range primes {
			if p <= c.x {
				list = append(list, p)
			}
		}
		s, q := Selberg(c.x, list)
		x := float64(c.x)
		near(t, "squares", s, c.squares, 0.0501)
		near(t, "pairs", q, c.pairs, 0.0501)
		near(t, "rest", (s+q)/x-2*math.Log(x), c.rest, 5.01e-5)
	}
	s, q := Selberg(10, []int{2, 3, 5, 7})
	near(t, "squares to 10", s, 8.0643, 6e-5)
	near(t, "pairs to 10", q, 5.4416, 6e-5)
}

func TestTwoPrimes(t *testing.T) {
	primes := arith.Primes(500000)
	for _, c := range []struct {
		x, count int
		main     float64
	}{{100, 34, 33.2}, {1000, 299, 279.8}, {10000, 2625, 2410.7}, {100000, 23378, 21223.7}, {1000000, 210035, 190061.2}} {
		if got := TwoPrimes(c.x, primes); got != c.count {
			t.Errorf("TwoPrimes(%d) = %d, want %d", c.x, got, c.count)
		}
		x := float64(c.x)
		near(t, "main term", x*math.Log(math.Log(x))/math.Log(x), c.main, 0.0501)
	}
}

// The primes p_n, their gaps, and the primes in short intervals.
func TestGaps(t *testing.T) {
	primes := arith.Primes(2000000)
	for _, c := range []struct {
		n, p  int
		ratio float64
	}{{10, 29, 1.2595}, {100, 541, 1.1748}, {1000, 7919, 1.1464}, {10000, 104729, 1.1371}, {78498, 999983, 1.1303}} {
		if primes[c.n-1] != c.p {
			t.Errorf("p_%d = %d", c.n, primes[c.n-1])
		}
		n := float64(c.n)
		near(t, "ratio", float64(c.p)/(n*math.Log(n)), c.ratio, 5.01e-5)
	}
	near(t, "better value", 1e4*(math.Log(1e4)+math.Log(math.Log(1e4))-1), 104306.7, 0.0501)
	best, at := 0, 0
	for i := 0; i+1 < 78498; i++ {
		if g := primes[i+1] - primes[i]; g > best {
			best, at = g, primes[i]
		}
	}
	if best != 114 || at != 492113 || primes[78498] != 1000003 {
		t.Errorf("gap %d after %d, next prime %d", best, at, primes[78498])
	}
	near(t, "mean gap", float64(primes[78498]-2)/78498, 12.739, 6e-4)
	between := func(a, b int) (n int) {
		for _, p := range primes {
			if a < p && p <= b {
				n++
			}
		}
		return n
	}
	for i, w := range []int{4, 16, 106, 861, 7216} {
		x := int(math.Pow10(i + 2))
		if got := between(x, x+x/10); got != w {
			t.Errorf("primes in (%d, 1.1 %d]: %d, want %d", x, x, got, w)
		}
	}
	for _, c := range [][3]int{{1000, 168, 135}, {100000, 9592, 8392}, {1000000, 78498, 70435}} {
		if got := between(c[0], 2*c[0]); got != c[2] {
			t.Errorf("primes in (x, 2x] for x = %d: %d", c[0], got)
		}
	}
}

// pi(x) < li(x) for 8 <= x <= 10^6: li grows, so it is enough to look at the primes.
func TestRace(t *testing.T) {
	for i, p := range arith.Primes(1000000) {
		if above := float64(i+1) >= Li(float64(p)); above != (p <= 7) {
			t.Errorf("pi(%d) = %d, li = %g", p, i+1, Li(float64(p)))
		}
	}
	near(t, "li(8)", Li(8), 4.2086, 6e-5)
	near(t, "li(11)", Li(11), 5.5458, 6e-5)
}

func TestLiouvilleAndProducts(t *testing.T) {
	for _, c := range [][2]int{{100, -2}, {10000, -94}, {1000000, -530}} {
		if got := Liouville(c[0]); got != c[1] {
			t.Errorf("L(%d) = %d, want %d", c[0], got, c[1])
		}
	}
	rho := 1.7
	for i := 0; i < 20; i++ {
		v, d := Zeta(rho)
		rho -= (v - 2) / d
	}
	_, d := Zeta(rho)
	c := -1 / (rho * d)
	near(t, "rho", rho, 1.7286472, 6e-8)
	near(t, "C", c, 0.3181737, 6e-8)
	h := OrderedProducts(1000000)
	want := map[int]int{10: 19, 100: 949, 1000: 48614, 10000: 2602393, 100000: 139804054, 1000000: 7509428756}
	sum := 0
	for n, v := range h {
		sum += v
		if w, ok := want[n]; ok && sum != w {
			t.Errorf("ordered products to %d: %d, want %d", n, sum, w)
		}
	}
	near(t, "ratio", float64(sum)/(c*math.Pow(1e6, rho)), 1.0024, 6e-5)
}

// The sum of 1/(p log p) over the primes up to 10^7.
func TestReciprocals(t *testing.T) {
	sum := 0.0
	for _, p := range arith.Primes(10000000) {
		x := float64(p)
		sum += 1 / (x * math.Log(x))
	}
	near(t, "sum to 10^7", sum, 1.5746, 1e-4)
	near(t, "with the tail", sum+1/math.Log(1e7), 1.6366, 1e-4)
}

// The smaller numbers that the text and the solutions print.
func TestNumbersInText(t *testing.T) {
	log := math.Log
	near(t, "zeta(1.01)", first(Zeta(1.01)), 100.5779, 6e-5)
	// The integral from 0 to 2 with a principal value is Euler's constant
	// plus log log 2 plus the sum of (log 2)^k/(k k!).
	const euler = 0.5772156649015329
	c, p := euler+log(log(2)), 1.0
	for k := 1.0; k < 40; k++ {
		p *= log(2) / k
		c += p / k
	}
	near(t, "the constant of the other li", c, 1.0452, 5.01e-5)
	near(t, "li(200)", Li(200), 49.1, 0.0501)
	near(t, "density near 10^8", 1000/log(1e8), 54.3, 0.0501)

	last := Rows(1000000, func(x int) bool { return x == 1000000 })[0]
	near(t, "R(10^6)", last.Theta-1e6, -1515.8, 0.0501)
	near(t, "psi - theta", last.Psi-last.Theta, 1102, 0.5)
	head := (last.Theta - 1e6) / log(1e6)
	near(t, "first term", head, -109.7, 0.0501)
	near(t, "second term", 2/log(2), 2.9, 0.0501)
	near(t, "third term", float64(last.Pi)-Li(1e6)-head-2/log(2), -21.7, 0.0501)
	near(t, "root of the lcm to 10^6", math.Exp(last.Psi/1e6), 2.7172, 5.01e-5)

	squarefree := 0
	arith.Blocks(1000000, 1<<16, func(b *arith.Block) {
		for _, v := range b.Mu {
			squarefree += v * v
		}
	})
	if squarefree != 607926 {
		t.Errorf("squarefree numbers: %d", squarefree)
	}

	lcm := big.NewInt(1)
	for n := int64(2); n <= 100; n++ {
		m := big.NewInt(n)
		lcm.Mul(lcm, new(big.Int).Div(m, new(big.Int).GCD(nil, nil, lcm, m)))
	}
	if n := len(lcm.String()); n != 41 {
		t.Errorf("the lcm to 100 has %d digits", n)
	}
	near(t, "root of the lcm to 100", math.Exp(0.940453), 2.561, 5.01e-4)

	if n := TwoPrimes(30, arith.Primes(15)); n != 10 {
		t.Errorf("products of two primes to 30: %d", n)
	}
	near(t, "quotient at 10^6", 210035*log(1e6)/(1e6*log(log(1e6))), 1.105, 5.01e-4)
	primes := arith.Primes(1000000)
	if n := len(primes); primes[n-4] != 999959 || primes[n-3] != 999961 {
		t.Errorf("the last primes: %v", primes[n-4:])
	}

	// The integral of 1/log^2 is li(x) - x/log x + 2/log 2.
	near(t, "integral of 1/log^2", Li(1e6)-1e6/log(1e6)+2/log(2), 6247.0, 0.0501)
	near(t, "main term", 1e6/(log(1e6)*log(1e6)), 5239.2, 0.0501)
	for _, c := range []struct{ x, pi, one, legendre float64 }{
		{1e6, 78498, 467.6, -45.2}, {1e12, 37607912018, 57718368, -60615397},
	} {
		tol := max(0.0501, c.x*1e-12)
		near(t, "a = 1", c.pi-c.x/(log(c.x)-1), c.one, tol)
		near(t, "a = 1.08366", c.pi-c.x/(log(c.x)-1.08366), c.legendre, tol)
	}
	if h := OrderedProducts(8); h[6] != 3 || h[8] != 4 {
		t.Errorf("ordered products: %v", h)
	}
	g := euler
	near(t, "h(1)", 4*g*g-2*g, 0.178, 5.01e-4)
	near(t, "h(2)", 2*log(2)-4*g+4*g*g, 0.410, 5.01e-4)
	near(t, "19/210", Rows(10, power10)[1].MuOverN, 19.0/210, 1e-12)
	near(t, "primes with 100 digits", 10/log(10)-100/(99*log(10)), 3.9, 0.0501)
}

func first(v, _ float64) float64 { return v }
