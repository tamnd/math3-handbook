package characters

import (
	"math"
	"math/cmplx"
	"sort"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
)

func near(t *testing.T, name string, got, want, eps float64) {
	t.Helper()
	if math.Abs(got-want) > eps || math.IsNaN(got) {
		t.Errorf("%s = %.12g, want %.12g", name, got, want)
	}
}

func nearC(t *testing.T, name string, got, want complex128, eps float64) {
	t.Helper()
	if cmplx.Abs(got-want) > eps || cmplx.IsNaN(got) {
		t.Errorf("%s = %.12g, want %.12g", name, got, want)
	}
}

// fifth is the character modulo 5 with χ(2) = i.
func fifth() *Character {
	for _, c := range All(5) {
		if c.At(2) == 1i {
			return c
		}
	}
	panic("no character")
}

// The primes 4k+1 and 4k+3 up to x: Section 4.1.
func TestOpening(t *testing.T) {
	want := map[int][2]int{100: {11, 13}, 1000: {80, 87}, 10000: {609, 619}, 100000: {4783, 4808}, 1000000: {39175, 39322}}
	var c [4]int
	least, most := 0, 0
	for _, p := range arith.Primes(1000000) {
		if p <= 10000 {
			least, most = min(least, c[3]-c[1]), max(most, c[3]-c[1])
		}
		for x, w := range want {
			if p > x && x > 0 {
				if c[1] != w[0] || c[3] != w[1] {
					t.Errorf("x = %d: %d and %d", x, c[1], c[3])
				}
				delete(want, x)
			}
		}
		c[p%4]++
	}
	if c[1] != 39175 || c[3] != 39322 {
		t.Errorf("x = 10^6: %d and %d", c[1], c[3])
	}
	if least != 0 || most != 19 {
		t.Errorf("differences up to 10^4 from %d to %d", least, most)
	}
}

// Both orthogonality relations for q <= 200, to 1e-10.
func TestOrthogonality(t *testing.T) {
	for q := 1; q <= 200; q++ {
		list, phi := All(q), Phi(q)
		if len(list) != phi || !list[0].Principal() {
			t.Fatalf("q = %d: %d characters", q, len(list))
		}
		for i, c := range list {
			var s complex128
			for n := 1; n <= q; n++ {
				s += c.At(n)
				if c.At(n*7)-c.At(n)*c.At(7) != 0 && cmplx.Abs(c.At(n*7)-c.At(n)*c.At(7)) > 1e-12 {
					t.Errorf("q = %d: not multiplicative", q)
				}
			}
			if i == 0 {
				s -= complex(float64(phi), 0)
			}
			if cmplx.Abs(s) > 1e-10 {
				t.Errorf("q = %d: sum over n is %v", q, s)
			}
		}
		for n := 1; n <= q; n++ {
			var s complex128
			for _, c := range list {
				s += c.At(n)
			}
			if n%q == 1%q {
				s -= complex(float64(phi), 0)
			}
			if cmplx.Abs(s) > 1e-10 {
				t.Errorf("q = %d, n = %d: sum over the characters is %v", q, n, s)
			}
		}
	}
}

// The conductors: 1 816 primitive characters with q <= 100, and the counts for the divisors of 24.
func TestPrimitive(t *testing.T) {
	total := 0
	for q := 1; q <= 100; q++ {
		n, sum := 0, 0
		for _, c := range All(q) {
			if c.Primitive() {
				n++
			}
		}
		for d := 1; d <= q; d++ {
			if q%d == 0 {
				sum += PrimitiveCount(d)
			}
		}
		if n != PrimitiveCount(q) || sum != Phi(q) {
			t.Errorf("q = %d: %d primitive characters, sum %d", q, n, sum)
		}
		total += n
	}
	if total != 1816 {
		t.Errorf("%d primitive characters", total)
	}
	got := map[int]int{}
	for _, c := range All(24) {
		f := c.Conductor()
		got[f]++
		d := c.Inducing()
		if d.Modulus != f || !d.Primitive() {
			t.Errorf("inducing character modulo %d", d.Modulus)
		}
		for n, e := 0, d.Induce(24); n < 24; n++ {
			if cmplx.Abs(e.At(n)-c.At(n)) > 1e-12 {
				t.Errorf("induced character differs at %d", n)
			}
		}
	}
	for f, n := range map[int]int{1: 1, 2: 0, 3: 1, 4: 1, 6: 0, 8: 2, 12: 1, 24: 2} {
		if got[f] != n {
			t.Errorf("conductor %d: %d characters", f, got[f])
		}
	}
	for q, want := range map[int][]int{5: {1, 5, 5, 5}, 8: {1, 4, 8, 8}, 12: {1, 3, 4, 12}} {
		var f []int
		for _, c := range All(q) {
			f = append(f, c.Conductor())
		}
		sort.Ints(f)
		for i := range want {
			if f[i] != want[i] {
				t.Errorf("q = %d: conductors %v", q, f)
			}
		}
	}
}

// The real primitive characters modulo q <= 200 are the χ_D with |D| = q, and χ_D(-1) is the sign of D.
func TestReal(t *testing.T) {
	pos, neg := 0, 0
	for q := 2; q <= 200; q++ {
		var real []*Character
		for _, c := range All(q) {
			if c.Real() && c.Primitive() {
				real = append(real, c)
			}
		}
		n := 0
		for _, D := range []int{q, -q} {
			if !Fundamental(D) {
				continue
			}
			n++
			if q <= 100 && D > 0 {
				pos++
			} else if q <= 100 {
				neg++
			}
			x := Quadratic(D)
			if (x.Parity() == 0) != (D > 0) || !x.Primitive() {
				t.Errorf("D = %d: parity or conductor", D)
			}
			found := false
			for _, c := range real {
				same := true
				for a := 0; a < q; a++ {
					same = same && c.At(a) == x.At(a)
				}
				found = found || same
			}
			if !found {
				t.Errorf("D = %d: not a character", D)
			}
		}
		if n != len(real) {
			t.Errorf("q = %d: %d discriminants, %d real primitive characters", q, n, len(real))
		}
	}
	if pos != 30 || neg != 31 {
		t.Errorf("%d positive and %d negative discriminants", pos, neg)
	}
}

// g(χ), g(χ_D), the sums over n² and the sum of a character with e(an/q) for each a.
func TestGauss(t *testing.T) {
	for q := 1; q <= 100; q++ {
		for _, c := range All(q) {
			if !c.Primitive() {
				continue
			}
			g := GaussSum(c, 1)
			near(t, "|g|", cmplx.Abs(g), math.Sqrt(float64(q)), 1e-9)
			if q <= 30 {
				for a := 0; a < q; a++ {
					nearC(t, "g(a, χ)", GaussSum(c, a), cmplx.Conj(c.At(a))*g, 1e-9)
				}
			}
		}
	}
	for D := -200; D <= 200; D++ {
		if !Fundamental(D) {
			continue
		}
		w := complex(math.Sqrt(math.Abs(float64(D))), 0)
		if D < 0 {
			w *= 1i
		}
		nearC(t, "g(χ_D)", GaussSum(Quadratic(D), 1), w, 1e-9)
	}
	for N := 1; N <= 60; N++ {
		w := []complex128{1 + 1i, 1, 0, 1i}[N%4] * complex(math.Sqrt(float64(N)), 0)
		nearC(t, "Σe(n²/N)", QuadraticGauss(N), w, 1e-9)
	}
	c := fifth()
	nearC(t, "g(χ) modulo 5", GaussSum(c, 1), -1.175571+1.902113i, 1e-6)
	nearC(t, "W(χ) modulo 5", RootNumber(c), 0.850651+0.525731i, 1e-6)
}

// The Pólya-Vinogradov inequality for all characters with q <= 60, and the printed values for the Legendre symbol.
func TestPolyaVinogradov(t *testing.T) {
	for q := 3; q <= 60; q++ {
		for _, c := range All(q)[1:] {
			m, _ := MaxPartialSum(c)
			b := PolyaVinogradov(q)
			if !c.Primitive() {
				b *= 2
			}
			if m >= b {
				t.Errorf("q = %d: sum %v, bound %v", q, m, b)
			}
		}
	}
	for _, r := range []struct {
		p, m        int
		root, bound float64
	}{{5, 1, 2.2, 3.6}, {101, 7, 10.0, 46.4}, {1009, 18, 31.8, 219.7}, {10007, 130, 100.0, 921.4},
		{100003, 263, 316.2, 3640.8}, {1000003, 756, 1000.0, 13815.5}} {
		if m := LegendreMax(r.p); m != r.m {
			t.Errorf("p = %d: largest sum %d", r.p, m)
		}
		near(t, "√p", math.Sqrt(float64(r.p)), r.root, 0.05)
		near(t, "√p log p", PolyaVinogradov(r.p), r.bound, 0.05)
	}
	if m, _ := MaxPartialSum(Quadratic(5)); m != 2 {
		t.Errorf("q = 5: %v", m)
	}
}

// The largest partial sum over √p for the primes 2 < p <= 10^5: exercise exr:anch-compute.
func TestDistribution(t *testing.T) {
	var all []float64
	var sum [4]float64
	var n [4]int
	at := 0
	for _, p := range arith.Primes(100000) {
		if p == 2 {
			continue
		}
		r := float64(LegendreMax(p)) / math.Sqrt(float64(p))
		if len(all) == 0 || r > all[at] {
			at = len(all)
		}
		all = append(all, r)
		sum[p%4] += r
		n[p%4]++
		if r > 2.0321 && p != 88919 {
			t.Errorf("p = %d: %v", p, r)
		}
	}
	largest := all[at]
	sort.Float64s(all)
	if len(all) != 9591 || n[1] != 4783 || n[3] != 4808 {
		t.Errorf("%d, %d and %d primes", len(all), n[1], n[3])
	}
	near(t, "least", all[0], 0.4472, 5e-5)
	near(t, "median", all[len(all)/2], 0.8047, 5e-5)
	near(t, "largest", largest, 2.0322, 5e-5)
	near(t, "mean 4k+1", sum[1]/float64(n[1]), 0.6818, 5e-5)
	near(t, "mean 4k+3", sum[3]/float64(n[3]), 1.1499, 5e-5)
}

// L(s, χ) at s = 1, 0 and 1/2, and the numbers of Section 4.9.
func TestValues(t *testing.T) {
	phi := (1 + math.Sqrt(5)) / 2
	for _, r := range []struct {
		D               int
		one, zero, half float64
	}{{-4, math.Pi / 4, 0.5, 0.667691}, {-3, math.Pi / (3 * math.Sqrt(3)), 1.0 / 3, 0.480868},
		{5, 2 * math.Log(phi) / math.Sqrt(5), 0, 0.231751}, {-163, math.Pi / math.Sqrt(163), 1, 0.068532}} {
		x := Quadratic(r.D)
		near(t, "L(1, χ_D)", real(L(1, x)), r.one, 1e-12)
		near(t, "L(0, χ_D)", real(L(0, x)), r.zero, 1e-10)
		near(t, "L(1/2, χ_D)", real(L(0.5, x)), r.half, 1e-6)
	}
	near(t, "π/4", math.Pi/4, 0.785398, 5e-7)
	near(t, "L(1, χ_5)", 2*math.Log(phi)/math.Sqrt(5), 0.430409, 5e-7)
	near(t, "1000 terms", real(DirichletSum(1, Quadratic(-4), 1000)), 0.784898, 5e-7)
	for _, r := range []struct {
		N, K         int
		value, bound float64
	}{{1, 1, 0.785886766638, 1.1e-3}, {2, 2, 0.785393752140, 9.9e-6}, {5, 2, 0.785398144337, 7.5e-8},
		{5, 5, 0.785398163404, 1.6e-11}} {
		v, b := LValue(1, Quadratic(-4), r.N, r.K)
		near(t, "L(1, χ_-4) from N terms", real(v), r.value, 1e-11)
		near(t, "bound", b/r.bound, 1, 0.05)
		if math.Abs(real(v)-math.Pi/4) > b {
			t.Errorf("error %v, bound %v", real(v)-math.Pi/4, b)
		}
	}
	h := complex(1e-4, 0)
	for D, want := range map[int]float64{-4: 0.077784, -3: 0.056615, 5: 0.078278, -163: 3.854229} {
		x := Quadratic(D)
		near(t, "ξ'/ξ(1)", real((XiDirect(1+h, x)-XiDirect(1-h, x))/(2*h)/XiDirect(1, x)), want, 1e-6)
	}
}

// Both sides of the functional equation at s = 0.3 + 2i: one even, one odd and one complex character.
func TestFunctionalEquation(t *testing.T) {
	s := 0.3 + 2i
	c := fifth()
	for _, r := range []struct {
		c    *Character
		want complex128
	}{{Quadratic(5), 0.686354 - 0.044826i}, {c, 1.088613 + 0.237478i}, {c.Conj(), 0.673162 - 0.281867i}} {
		nearC(t, "ξ(s, χ)", XiDirect(s, r.c), r.want, 1e-6)
		nearC(t, "W ξ(1-s, χ̄)", RootNumber(r.c)*XiDirect(1-s, r.c.Conj()), r.want, 1e-6)
	}
	nearC(t, "ξ(0, χ_-4)", XiDirect(1, Quadratic(-4)), 1, 1e-12)
}

// The zeros on the critical line. The number of turns of ξ around a rectangle shows that no zero below 30 is missed.
func TestZeros(t *testing.T) {
	for D, want := range map[int][]float64{
		-4: {6.020949, 10.243770, 12.988098, 16.342607, 18.291993, 21.450611, 23.278377, 25.728756, 28.359634, 29.656384},
		-3: {8.039737, 11.249206}, 5: {6.648453, 9.831444}, -163: {0.202901, 2.368534, 4.055069}} {
		got := Zeros(Quadratic(D), 0, want[len(want)-1]+0.3, 0.25)
		if len(got) != len(want) {
			t.Errorf("D = %d: zeros %v", D, got)
			continue
		}
		for i := range want {
			near(t, "zero", got[i], want[i], 1e-6)
		}
	}
	if got := Zeros(Quadratic(-163), 1, 2.2, 0.5); len(got) != 0 {
		t.Errorf("D = -163: %v", got)
	}
	if got := Zeros(Quadratic(-163), -0.25, 0.25, 0.5); len(got) != 0 {
		t.Errorf("one step over two zeros: %v", got)
	}
	turns, step := Winding(func(s complex128) complex128 { return Xi(s, Quadratic(-4)) }, -0.5, 1.5+30i, 200)
	near(t, "zeros below 30", turns, 10, 1e-6)
	if step > 1 {
		t.Errorf("step %v", step)
	}
	c := fifth()
	want := []float64{-14.115464, -11.282896, -9.442931, -4.132904, 6.183578, 8.457229, 12.674946, 14.825026}
	for i, z := range Zeros(c, -15, 15, 0.25) {
		near(t, "zero modulo 5", z, want[i], 1e-6)
	}
}

// The exercises: Jacobi sums, the squares of all Gauss sums, and the function of Davenport and Heilbronn.
func TestExercises(t *testing.T) {
	c := All(13)[3] // χ(2) = i, since 2 is the least primitive root
	nearC(t, "χ(2)", c.At(2), 1i, 1e-12)
	var j complex128
	for n := 0; n < 13; n++ {
		j += c.At(n) * complex(float64(Jacobi(1-n, 13)), 0)
	}
	nearC(t, "Jacobi sum with the Legendre symbol", j, -3+2i, 1e-10)
	j = 0
	for n := 0; n < 13; n++ {
		j += c.At(n) * c.At(14-n)
	}
	nearC(t, "Jacobi sum", j, 3-2i, 1e-10)
	near(t, "L(1, χ_-7)", real(L(1, Quadratic(-7))), 1.187410, 5e-7)

	total := 0
	for q := 1; q <= 100; q++ {
		total += Phi(q)
	}
	if total != 3044 {
		t.Errorf("%d characters", total)
	}
	for _, p := range arith.Primes(43) {
		want := -1
		if p > 37 {
			want = 1
		}
		if ChiD(-163, p) != want {
			t.Errorf("χ_-163(%d)", p)
		}
	}
	nearC(t, "ξ(0.7-2i, χ̄)", Xi(0.7-2i, fifth().Conj()), 1.05088-0.37031i, 1e-5)
	nearC(t, "ξ(0.3+2i, χ)", Xi(0.3+2i, fifth()), 1.08861+0.23748i, 1e-5)
	nearC(t, "ξ(0.3+2i, χ_5)", Xi(0.3+2i, Quadratic(5)), 0.68635-0.04483i, 1e-5)
	nearC(t, "g(χ)", GaussSum(fifth(), 1), -1.1756+1.9021i, 1e-4)

	// K(c) modulo 7: the sum of the squares is p² - p - 1.
	squares := 0.0
	for c := 1; c < 7; c++ {
		var s complex128
		for a := 1; a < 7; a++ {
			s += E(a+c*PowMod(a, 5, 7), 7)
		}
		squares += real(s) * real(s)
	}
	near(t, "Σ|K(c)|²", squares, 41, 1e-9)

	// exr:anch-pv-even: both bounds for the even primitive characters with q <= 60.
	for q := 2; q <= 60; q++ {
		for _, c := range All(q) {
			if !c.Primitive() || c.Parity() == 1 {
				continue
			}
			Q := float64(q)
			_, m := MaxPartialSum(c)
			if m > math.Sqrt(Q)*math.Log(4*Q/math.Pi)/math.Pi ||
				m > math.Sqrt(Q)*(2/(math.Pi*math.Pi)*math.Log(4*Q/math.Pi)+2/math.Pi) {
				t.Errorf("q = %d: even bound", q)
			}
		}
	}

	var sum, k complex128
	for _, c := range All(7) {
		g := GaussSum(c, 1)
		sum += g * g
	}
	for a := 1; a < 7; a++ {
		k += E(a+PowMod(a, 5, 7), 7)
	}
	nearC(t, "K(7)", k, 2.0489, 5e-5)
	nearC(t, "Σg²", sum, 6*k, 1e-10)

	x := fifth()
	kappa := (math.Sqrt(10-2*math.Sqrt(5)) - 2) / (math.Sqrt(5) - 1)
	near(t, "κ", kappa, 0.284079, 5e-7)
	w := complex(1, -kappa)
	nearC(t, "W", w*w/complex(real(w)*real(w)+kappa*kappa, 0), cmplx.Conj(RootNumber(x)), 1e-12)
	f := func(s complex128) complex128 { return w/2*L(s, x) + cmplx.Conj(w)/2*L(s, x.Conj()) }
	nearC(t, "f(2)", f(2), complex(real(DirichletSum(2, x, 100000))+kappa*imag(DirichletSum(2, x, 100000)), 0), 1e-8)
	zero := 0.808517 + 85.699348i
	h := complex(1e-5, 0)
	d := (f(zero+h) - f(zero-h)) / (2 * h)
	near(t, "|f(s_0)|", cmplx.Abs(f(zero)), 0, 1e-6)
	near(t, "|f'(s_0)|", cmplx.Abs(d), 1.2558, 5e-4)
	if _, b := LValue(zero, x, 60, 20); b > 1e-27 {
		t.Errorf("bound %v", b)
	}
	turns, step := Winding(f, 0.7+85.5i, 0.9+85.9i, 40)
	near(t, "zeros off the line", turns, 1, 1e-9)
	if step > 0.2 {
		t.Errorf("step %v", step)
	}
}
