package qmc

import (
	"math"
	"math/rand/v2"
	"slices"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.10g, want %.10g (tol %g)", name, got, want, tol)
	}
}

func rng(a, b uint64) *rand.Rand { return rand.New(rand.NewPCG(a, b)) }

func invSq(d int) []float64 {
	g := make([]float64, d)
	for j := range g {
		g[j] = 1 / float64((j+1)*(j+1))
	}
	return g
}

// Section 5.4 and the first exercise: radical inverses.
func TestRadicalInverse(t *testing.T) {
	cases := []struct{ i, b, num, den uint64 }{{13, 2, 11, 16}, {13, 3, 13, 27}, {6, 2, 3, 8}, {5, 3, 7, 9}, {12, 2, 3, 16}}
	for _, c := range cases {
		a, b := RadicalInverseFrac(c.i, c.b)
		if a*c.den != b*c.num {
			t.Errorf("phi_%d(%d) = %d/%d, want %d/%d", c.b, c.i, a, b, c.num, c.den)
		}
		near(t, "RadicalInverse", RadicalInverse(c.i, c.b), float64(c.num)/float64(c.den), 1e-15)
	}
	want := []float64{0, 0.5, 0.25, 0.75, 0.125, 0.625, 0.375, 0.875}
	if !slices.Equal(VanDerCorput(8, 2), want) {
		t.Errorf("first 8 van der Corput points = %v", VanDerCorput(8, 2))
	}
	// Injective, with values in [0, 1).
	for _, b := range []uint64{2, 3, 5} {
		seen := map[float64]bool{}
		for i := range uint64(2000) {
			x := RadicalInverse(i, b)
			if x < 0 || x >= 1 || seen[x] {
				t.Fatalf("base %d: phi(%d) = %g repeats or leaves [0,1)", b, i, x)
			}
			seen[x] = true
		}
	}
}

// Section 5.2: the one-dimensional formula, and the brute-force search, on known sets.
func TestStarDiscrepancyKnown(t *testing.T) {
	for _, n := range []int{1, 5, 16} {
		eq := make([]float64, n)
		mid := make([]float64, n)
		for i := range n {
			eq[i] = float64(i) / float64(n)
			mid[i] = (float64(i) + 0.5) / float64(n)
		}
		near(t, "D* of equally spaced points", StarDiscrepancy1D(eq), 1/float64(n), 1e-12)
		near(t, "D* of midpoints", StarDiscrepancy1D(mid), 1/(2*float64(n)), 1e-12)
	}
	r := rng(7, 7)
	for range 20 {
		x := make([]float64, 9)
		p := make([][]float64, 9)
		for i := range x {
			x[i] = r.Float64()
			p[i] = []float64{x[i]}
		}
		near(t, "1D formula against brute force", StarDiscrepancy1D(x), StarDiscrepancy(p), 1e-12)
	}
	g := make([][]float64, 0, 256)
	for i := range 16 {
		for j := range 16 {
			g = append(g, []float64{(float64(i) + 0.5) / 16, (float64(j) + 0.5) / 16})
		}
	}
	near(t, "D* of the 16x16 grid", StarDiscrepancy(g), 1.0/16-1.0/1024, 1e-12)
}

// D_2^2 computed exactly from the cells of the grid of the point coordinates, in d = 2.
func exactL2(pts [][]float64) float64 {
	n := float64(len(pts))
	xs := []float64{0, 1}
	ys := []float64{0, 1}
	for _, p := range pts {
		xs = append(xs, p[0])
		ys = append(ys, p[1])
	}
	slices.Sort(xs)
	slices.Sort(ys)
	s := 0.0
	for a := 0; a+1 < len(xs); a++ {
		for b := 0; b+1 < len(ys); b++ {
			u0, u1, v0, v1 := xs[a], xs[a+1], ys[b], ys[b+1]
			if u1 == u0 || v1 == v0 {
				continue
			}
			c := 0.0
			for _, p := range pts {
				if p[0] <= u0 && p[1] <= v0 {
					c++
				}
			}
			c /= n
			s += c*c*(u1-u0)*(v1-v0) - 2*c*(u1*u1-u0*u0)/2*(v1*v1-v0*v0)/2 + (u1*u1*u1-u0*u0*u0)/3*(v1*v1*v1-v0*v0*v0)/3
		}
	}
	return s
}

// Section 5.2: Warnock's formula against the exact integral, and the one-point case.
func TestWarnock(t *testing.T) {
	r := rng(3, 4)
	for range 10 {
		p := make([][]float64, 7)
		for i := range p {
			p[i] = []float64{r.Float64(), r.Float64()}
		}
		d2 := L2Discrepancy(p)
		near(t, "Warnock against cells", d2*d2, exactL2(p), 1e-12)
	}
	for _, x := range []float64{0, 0.3, 0.5, 0.9} {
		d2 := L2Discrepancy([][]float64{{x}})
		near(t, "one point", d2*d2, 1.0/3-x+x*x, 1e-14)
	}
}

// Sections 5.2 and 5.4: the 12 Halton points in the bases 2 and 3.
func TestHalton12(t *testing.T) {
	p := Halton(12, []uint64{2, 3})
	near(t, "x_9 second coordinate", p[9][1], 1.0/27, 1e-15)
	near(t, "x_11", p[11][0]+p[11][1], 13.0/16+19.0/27, 1e-15)
	cnt := 0
	for _, q := range p {
		if q[0] < 0.6 && q[1] < 0.5 {
			cnt++
		}
	}
	if cnt != 6 {
		t.Errorf("box [0,0.6)x[0,0.5) holds %d points, want 6", cnt)
	}
	near(t, "D*_12", StarDiscrepancy(p), 0.25, 1e-12)
	near(t, "D_2", L2Discrepancy(p), 0.0917, 5e-5)
	near(t, "12 * bound", 12*HaltonBound(12, []uint64{2, 3}), 31.91, 5e-3)
}

// Section 5.4: the bound for van der Corput points and the digit-sum bound of the exercise.
func TestVanDerCorputBounds(t *testing.T) {
	want := []float64{1, 1, 1.5, 1, 1.75, 1.5, 1.75, 1}
	for _, b := range []uint64{2, 3} {
		x := VanDerCorput(1<<12, b)
		s := []float64{}
		for n := 1; n <= 1<<12; n++ {
			i, _ := slices.BinarySearch(s, x[n-1])
			s = slices.Insert(s, i, x[n-1])
			ds := 0.0
			for k, v := range s {
				ds = max(ds, math.Abs(v-(2*float64(k)+1)/(2*float64(n))))
			}
			nd := float64(n) * (ds + 1/(2*float64(n)))
			if nd > float64(n)*VdCBound(n, b)+1e-9 || nd > float64(DigitSum(uint64(n), b))+1e-9 {
				t.Errorf("base %d, n = %d: n D* = %g breaks a bound", b, n, nd)
			}
			if b == 2 && n <= 8 {
				near(t, "n D*_n", nd, want[n-1], 1e-12)
			}
		}
	}
	x := VanDerCorput(10000, 2)
	near(t, "n D* at 10^4", 10000*StarDiscrepancy1D(x), 3.4199, 5e-5)
	near(t, "bound at 10^4", 10000*VdCBound(10000, 2), 15.2877, 5e-5)
}

// Section 5.4: the Halton bound in d = 2 and 3, and the projections of the figure.
func TestHaltonBound(t *testing.T) {
	for _, n := range []int{12, 50, 100, 256} {
		p := Halton(n, []uint64{2, 3})
		if d := StarDiscrepancy(p); d > HaltonBound(n, []uint64{2, 3}) {
			t.Errorf("n = %d: D* = %g above the bound", n, d)
		}
	}
	p := Halton(64, []uint64{2, 3, 5})
	if d := StarDiscrepancy(p); d > HaltonBound(64, []uint64{2, 3, 5}) {
		t.Errorf("d = 3: D* = %g above the bound", d)
	}
	ps := Primes(16)
	if ps[14] != 47 || ps[15] != 53 {
		t.Fatalf("15th and 16th primes = %d, %d", ps[14], ps[15])
	}
	near(t, "D* bases 2,3", StarDiscrepancy(Halton(256, []uint64{2, 3})), 0.0188, 5e-5)
	near(t, "D* bases 47,53", StarDiscrepancy(Halton(256, []uint64{47, 53})), 0.0891, 5e-5)
	r := rng(2026, 51)
	q := make([][]float64, 256)
	for i := range q {
		q[i] = []float64{r.Float64(), r.Float64()}
	}
	near(t, "D* random", StarDiscrepancy(q), 0.0736, 5e-5)
}

// Section 5.1: the table for h_d.
func TestOpeningTable(t *testing.T) {
	rows := []struct {
		d, m, k          int
		mc, grid, halton float64
	}{
		{2, 10, 32, 1.29e-2, -8.14e-5, -2.58e-3},
		{2, 20, 1024, 4.03e-4, -7.95e-8, -3.75e-6},
		{5, 10, 4, 2.17e-2, -1.29e-2, -1.05e-2},
		{5, 20, 16, 6.79e-4, -8.13e-4, -2.04e-5},
		{10, 10, 2, 3.42e-2, -9.87e-2, -5.06e-2},
		{10, 20, 4, 1.07e-3, -2.57e-2, -1.15e-4},
	}
	for _, r := range rows {
		n := 1 << r.m
		near(t, "MC rmse", math.Sqrt(ExpSigma2(r.d)/float64(n)), r.mc, 0.006*math.Abs(r.mc))
		near(t, "grid", MidpointExpError(r.k, r.d), r.grid, 0.006*math.Abs(r.grid))
		bases := Primes(r.d)
		x := make([]float64, r.d)
		q := 0.0
		for i := range n {
			for j, b := range bases {
				x[j] = RadicalInverse(uint64(i), b)
			}
			q += ExpProduct(x)
		}
		near(t, "halton", q/float64(n)-1, r.halton, 0.006*math.Abs(r.halton))
	}
	// The closed form of the grid error against the sum, in d = 2 with k = 32.
	g := [][]float64{}
	for i := range 32 {
		for j := range 32 {
			g = append(g, []float64{(float64(i) + 0.5) / 32, (float64(j) + 0.5) / 32})
		}
	}
	near(t, "grid sum", Rule(ExpProduct, g)-1, MidpointExpError(32, 2), 1e-13)
	// sigma_d^2 against a sum over a fine grid in d = 1.
	s := 0.0
	for i := range 100000 {
		x := (float64(i) + 0.5) / 100000
		v := ExpProduct([]float64{x})
		s += v * v / 100000
	}
	near(t, "sigma_1^2", s-1, ExpSigma2(1), 1e-9)
}

// Section 5.3: the Hlawka-Zaremba example for x1 x2 with four Halton points.
func TestHlawkaZaremba(t *testing.T) {
	p := Halton(4, []uint64{2, 3})
	q := Rule(func(x []float64) float64 { return x[0] * x[1] }, p)
	near(t, "Q", q, 5.0/48, 1e-15)
	i1, i2, i12 := -0.5, -0.5, -0.25
	for _, x := range p {
		i1 += (1 - x[0]) / 4
		i2 += (1 - x[1]) / 4
		i12 += (1 - x[0]) * (1 - x[1]) / 4
	}
	near(t, "I1", i1, 1.0/8, 1e-15)
	near(t, "I2", i2, 2.0/9, 1e-15)
	near(t, "I12", i12, 29.0/144, 1e-15)
	near(t, "error", q-0.25, -i1-i2+i12, 1e-15)
	near(t, "D*_4", StarDiscrepancy(p), 0.5, 1e-12)
	// The Koksma exercise: e^x with 16 van der Corput points.
	x := VanDerCorput(16, 2)
	near(t, "D*_16", StarDiscrepancy1D(x), 1.0/16, 1e-15)
	e := 0.0
	for _, v := range x {
		e += math.Exp(v) / 16
	}
	if err := math.Abs(e - (math.E - 1)); err > (math.E-1)/16 {
		t.Errorf("Koksma bound fails: %g", err)
	}
	near(t, "error e^x", e-(math.E-1), -0.053137, 5e-7)
}

// Section 5.5: the proof of Roth's bound, run on point sets.
func TestRoth(t *testing.T) {
	near(t, "c", RothC, 0.013271, 5e-7)
	r := rng(5, 5)
	for _, n := range []int{1, 2, 3, 5, 8, 13, 40} {
		p := make([][]float64, n)
		for i := range p {
			p[i] = []float64{r.Float64(), r.Float64()}
		}
		sets := [][][]float64{p, Halton(n, []uint64{2, 3})}
		for _, s := range sets {
			m, E, b := RothBound(s)
			if 1<<(m-1) > 2*n || 2*n >= 1<<m {
				t.Errorf("n = %d: wrong level m = %d", n, m)
			}
			for _, e := range E {
				if e < 1<<m-n {
					t.Errorf("n = %d: only %d empty rectangles", n, e)
				}
			}
			d2 := L2Discrepancy(s)
			if b > d2 || RothC*math.Sqrt(math.Log(float64(n)))/float64(n) > d2 {
				t.Errorf("n = %d: D_2 = %g below the bound %g", n, d2, b)
			}
		}
	}
	fig := [][]float64{{0.1, 0.7}, {0.3, 0.2}, {0.55, 0.9}, {0.7, 0.45}, {0.9, 0.05}}
	m, E, b := RothBound(fig)
	if m != 4 || !slices.Equal(E, []int{11, 11, 11, 11, 11}) {
		t.Errorf("figure: m = %d, E = %v", m, E)
	}
	near(t, "figure bound", b, 0.00724, 5e-6)
	near(t, "figure D2", L2Discrepancy(fig), 0.08114, 5e-6)
	two := [][]float64{{0.25, 0.75}, {0.75, 0.25}}
	_, _, b = RothBound(two)
	near(t, "n = 2 bound", b, math.Pow(2, -4.5)*math.Sqrt(24)/16, 1e-15)
	near(t, "n = 2 bound value", b, 0.01353, 5e-6)
	near(t, "n = 2 D2", L2Discrepancy(two), 0.17616, 5e-6)
}

// Section 5.6: nets and Sobol' points.
func TestNets(t *testing.T) {
	ham := make([][]uint32, 16)
	for i := range ham {
		ham[i] = []uint32{uint32(RadicalInverse(uint64(i), 2) * (1 << 32)), uint32(i) << 28}
	}
	if !IsNet(ham, 4, 0) {
		t.Error("the Hammersley points are not a (0,4,2)-net")
	}
	hf := ToFloat(ham)
	near(t, "16 D* Hammersley", 16*StarDiscrepancy(hf), 2.75, 1e-12)
	near(t, "net bound", NetBound(2, 0, 4, 2), 5, 0)
	near(t, "net bound 256", NetBound(2, 0, 8, 2), 9, 0)
	dirs := SobolDirections(8)
	wantM := [][]uint32{{1, 3, 5, 15, 17, 51, 85, 255}, {1, 3, 3, 9, 29, 23, 71, 197}, {1, 3, 1, 5, 31, 29, 81, 147}}
	for j, row := range wantM {
		for k, w := range row {
			if got := SobolM(dirs, j+1, k+1); got != w {
				t.Errorf("dim %d: m_%d = %d, want %d", j+2, k+1, got, w)
			}
		}
	}
	// The m_k are odd and below 2^k.
	for j := range 8 {
		for k := 1; k <= 32; k++ {
			if m := SobolM(dirs, j, k); m%2 == 0 || (k < 32 && m >= 1<<k) {
				t.Errorf("dim %d: m_%d = %d", j+1, k, m)
			}
		}
	}
	sp := ToFloat(SobolInt(8, 3))
	want := [][]float64{{0, 0, 0}, {0.5, 0.5, 0.5}, {0.25, 0.75, 0.75}, {0.75, 0.25, 0.25}, {0.125, 0.625, 0.375}, {0.625, 0.125, 0.875}, {0.375, 0.375, 0.625}, {0.875, 0.875, 0.125}}
	for i := range want {
		if !slices.Equal(sp[i], want[i]) {
			t.Errorf("Sobol' point %d = %v", i, sp[i])
		}
	}
	wantT := map[int][]int{2: {0, 0, 0, 0}, 3: {1, 1, 1, 1}, 4: {2, 2, 3, 2}, 5: {2, 3, 3, 3}}
	for d := 2; d <= 5; d++ {
		for i, m := range []int{4, 6, 8, 10} {
			if got := TValue(SobolInt(1<<m, d), m); got != wantT[d][i] {
				t.Errorf("Sobol' d = %d, m = %d: t = %d, want %d", d, m, got, wantT[d][i])
			}
		}
	}
	s2 := ToFloat(SobolInt(256, 2))
	ds := StarDiscrepancy(s2)
	near(t, "Sobol' D*_256", ds, 0.01459, 5e-6)
	if 256*ds > NetBound(2, 0, 8, 2) {
		t.Error("net bound fails for Sobol' points")
	}
	// A net integrates the indicator of an elementary box of volume 2^(t-m) exactly: here [1/4,1/2) x [0,1/4).
	c := 0
	for _, p := range hf {
		if p[0] >= 0.25 && p[0] < 0.5 && p[1] < 0.25 {
			c++
		}
	}
	if c != 1 {
		t.Errorf("elementary box holds %d points", c)
	}
}

// Section 5.7: lattices, the Zaremba index and the error formula.
func TestLattices(t *testing.T) {
	cases := []struct {
		n, z, rho int
		e2        float64
	}{{55, 34, 21, 0.038148}, {13, 8, 5, 0.475864}, {55, 1, 1, 2.173976}, {55, 21, 21, 0.038148}}
	for _, c := range cases {
		rho, h := ZarembaIndex(c.n, [2]int{1, c.z})
		if rho != c.rho || ((h[0]+c.z*h[1])%c.n+c.n)%c.n != 0 {
			t.Errorf("n = %d, z = %d: Zaremba index %d at %v", c.n, c.z, rho, h)
		}
		e2 := KorobovErr2(c.n, []int{1, c.z}, []float64{1, 1})
		near(t, "e2", e2, c.e2, 5e-7)
		near(t, "KorobovTest error", Rule(KorobovTest, LatticePoints(c.n, []int{1, c.z}))-1, e2, 1e-12)
	}
	// The squared error as a sum over the dual lattice, truncated, against the closed form (n = 13).
	s := 0.0
	const H = 3000
	for h1 := -H; h1 <= H; h1++ {
		for h2 := -H; h2 <= H; h2++ {
			if (h1 == 0 && h2 == 0) || ((h1+8*h2)%13+13)%13 != 0 {
				continue
			}
			p := 1.0
			if h1 != 0 {
				p /= float64(h1 * h1)
			}
			if h2 != 0 {
				p /= float64(h2 * h2)
			}
			s += p
		}
	}
	near(t, "dual sum", s, KorobovErr2(13, []int{1, 8}, []float64{1, 1}), 2e-3)
	for _, h := range [][2]int{{-13, 2}, {8, 3}, {-5, 5}, {3, 8}, {-10, 10}, {11, 11}, {-2, 13}, {-15, 15}, {21, 1}} {
		if ((h[0]+34*h[1])%55+55)%55 != 0 {
			t.Errorf("%v is not in the dual of (55; 1, 34)", h)
		}
	}
	f := func(x []float64) float64 {
		return 1 + math.Cos(2*math.Pi*(5*x[0]+x[1])) + math.Sin(2*math.Pi*(x[0]+x[1]))
	}
	near(t, "trig poly", Rule(f, LatticePoints(13, []int{1, 8})), 2, 1e-12)
}

// Section 5.7: the CBC construction and its bound.
func TestCBC(t *testing.T) {
	z, e2 := CBC(31, 4, invSq(4))
	if !slices.Equal(z, []int{1, 12, 7, 5}) {
		t.Errorf("CBC z = %v", z)
	}
	want := []float64{0.00342338, 0.0295963, 0.0805263, 0.127999}
	for s := range 4 {
		near(t, "CBC e2", e2[s], want[s], 5e-7)
		near(t, "CBC e2 again", KorobovErr2(31, z[:s+1], invSq(s+1)), e2[s], 1e-13)
		if b := CBCBound(31, invSq(s+1), 1); e2[s] > b {
			t.Errorf("s = %d: e2 = %g above the bound %g", s+1, e2[s], b)
		}
	}
	b, l := BestCBCBound(31, invSq(4))
	near(t, "bound", b, 0.395705, 5e-7)
	near(t, "lambda", l, 1, 0)
	best := math.Inf(1)
	for a := 1; a < 31; a++ {
		for c := 1; c < 31; c++ {
			for d := 1; d < 31; d++ {
				best = min(best, KorobovErr2(31, []int{1, a, c, d}, invSq(4)))
			}
		}
	}
	near(t, "full search", best, e2[3], 1e-12)
	// The bound holds for each lambda, on several primes.
	for _, n := range []int{31, 127, 251} {
		_, e := CBC(n, 6, invSq(6))
		for _, l := range []float64{0.55, 0.7, 0.85, 1} {
			for s := range 6 {
				if e[s] > CBCBound(n, invSq(s+1), l) {
					t.Errorf("n = %d, s = %d, lambda = %g: bound fails", n, s+1, l)
				}
			}
		}
	}
	z, e2 = CBC(1021, 20, invSq(20))
	near(t, "e2 d=20", e2[19], 3.9959e-3, 5e-8)
	b, _ = BestCBCBound(1021, invSq(20))
	near(t, "bound d=20", b, 2.0884e-2, 5e-7)
	r := rng(2026, 20)
	for range 100 {
		zz := []int{1}
		for range 19 {
			zz = append(zz, 1+r.IntN(1020))
		}
		if KorobovErr2(1021, zz, invSq(20)) <= e2[19] {
			t.Errorf("a random z beats CBC: %v", zz)
		}
	}
	for _, c := range []struct {
		n  int
		e2 float64
	}{{127, 2.2174e-02}, {1021, 9.4037e-04}, {4093, 1.0459e-04}} {
		_, e := CBC(c.n, 5, invSq(5))
		near(t, "cbc5", e[4], c.e2, 5e-5*c.e2)
	}
	near(t, "zeta(2)", Zeta(2), math.Pi*math.Pi/6, 1e-12)
	near(t, "zeta(4)", Zeta(4), math.Pow(math.Pi, 4)/90, 1e-12)
}

// Section 5.8: ten random shifts against Monte Carlo.
func TestShifts(t *testing.T) {
	z, _ := CBC(1021, 5, invSq(5))
	est := ShiftedLattice(ExpProduct, 1021, z, 10, rng(2026, 5))
	m, se := MeanSE(est)
	near(t, "mean", m, 0.9995929, 5e-8)
	near(t, "se", se, 6.95e-4, 5e-6)
	r := rng(2026, 6)
	s, ss := 0.0, 0.0
	N := 10210
	x := make([]float64, 5)
	for range N {
		for j := range x {
			x[j] = r.Float64()
		}
		v := ExpProduct(x)
		s += v
		ss += v * v
	}
	mean := s / float64(N)
	sd := math.Sqrt((ss - float64(N)*mean*mean) / float64(N-1))
	near(t, "MC mean", mean, 1.004738, 5e-7)
	near(t, "MC se", sd/math.Sqrt(float64(N)), 6.87e-3, 5e-5)
	// A shifted lattice rule is unbiased: the mean over all shifts in a fine grid is the integral, in d = 1.
	mm := 0.0
	for i := range 4000 {
		sh := (float64(i) + 0.5) / 4000
		q := 0.0
		for k := range 7 {
			y := math.Mod(float64(k)/7+sh, 1)
			q += ExpProduct([]float64{y}) / 7
		}
		mm += q / 4000
	}
	near(t, "unbiased", mm, 1, 1e-6)
}

// Section 5.9: ANOVA shares of the stock integrand and the shifted lattice estimates.
func TestStock(t *testing.T) {
	for _, c := range []struct {
		d            int
		v, first, two float64
	}{{5, 0.125696, 0.970340, 0.999671}, {10, 0.133800, 0.965224, 0.999472}, {100, 0.141879, 0.960313, 0.999246}} {
		total, first := 1.0, 0.0
		e := make([]float64, c.d+1)
		e[0] = 1
		for j := 1; j <= c.d; j++ {
			v := 1 / (12 * float64(j*j))
			total *= 1 + v
			first += v
			for k := j; k >= 1; k-- {
				e[k] += e[k-1] * v
			}
		}
		total--
		near(t, "var", total, c.v, 5e-7)
		near(t, "first-order share", first/total, c.first, 5e-7)
		near(t, "order <= 2 share", (e[1]+e[2])/total, c.two, 5e-7)
	}
	for _, c := range []struct {
		d        int
		mean, se float64
	}{{5, 0.999907, 1.06e-4}, {10, 0.999950, 1.24e-4}, {20, 1.000020, 1.95e-4}} {
		g := make([]float64, c.d)
		for j := range g {
			g[j] = 1 / float64(j+1)
		}
		z, _ := CBC(1021, c.d, g)
		m, se := MeanSE(ShiftedLattice(Stock, 1021, z, 10, rng(2026, 9)))
		near(t, "stock mean", m, c.mean, 5e-7)
		near(t, "stock se", se, c.se, 5e-7)
	}
}
