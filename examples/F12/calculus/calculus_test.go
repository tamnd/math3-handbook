package calculus

import (
	"math"
	"math/big"
	"math/rand"
	"testing"
)

func near(x, y, tol float64) bool { return math.Abs(x-y) <= tol }

func ratEq(t *testing.T, name string, got []*big.Rat, want ...string) {
	t.Helper()
	if len(got) < len(want) {
		t.Fatalf("%s: %d coefficients", name, len(got))
	}
	for i, w := range want {
		r, _ := new(big.Rat).SetString(w)
		if got[i].Cmp(r) != 0 {
			t.Errorf("%s[%d] = %s, want %s", name, i, got[i].RatString(), w)
		}
	}
}

// Descartes' quartic x^4 - 4x^3 - 19x^2 + 106x - 120 (Smith and Latham, p. 159).
var quartic = Rats(-120, 106, -19, -4, 1)

func TestDescartesQuartic(t *testing.T) {
	// (x - 2)(x - 3)(x - 4)(x + 5), multiplied out with exact fractions.
	f := Rats(1)
	for _, r := range []int64{2, 3, 4, -5} {
		g := make([]*big.Rat, len(f)+1)
		for i := range g {
			g[i] = new(big.Rat)
		}
		for i, a := range f {
			g[i].Sub(g[i], new(big.Rat).Mul(a, big.NewRat(r, 1)))
			g[i+1].Add(g[i+1], a)
		}
		f = g
	}
	ratEq(t, "product", f, "-120", "106", "-19", "-4", "1")
	if v := SignChanges(Floats(quartic)); v != 3 {
		t.Errorf("changes of f: %d", v)
	}
	if v := SignChanges(Reflect(Floats(quartic))); v != 1 {
		t.Errorf("changes of f(-x): %d", v)
	}
	big200 := big.NewRat(200, 1)
	if n := SturmCount(quartic, new(big.Rat), big200); n != 3 {
		t.Errorf("positive roots: %d", n)
	}
	if n := SturmCount(quartic, new(big.Rat).Neg(big200), new(big.Rat)); n != 1 {
		t.Errorf("negative roots: %d", n)
	}
	if n := PositiveRoots(quartic); n != 3 {
		t.Errorf("PositiveRoots: %d", n)
	}
	for _, r := range []int64{2, 3, 4, -5} {
		if Eval(quartic, big.NewRat(r, 1)).Sign() != 0 {
			t.Errorf("%d is not a root", r)
		}
	}
}

func TestBoundNotReached(t *testing.T) {
	// x^2 - x + 1: two changes of sign, no positive root; 2 - 0 is even.
	f := Rats(1, -1, 1)
	if v := SignChanges(Floats(f)); v != 2 {
		t.Errorf("changes: %d", v)
	}
	if n := PositiveRoots(f); n != 0 {
		t.Errorf("positive roots: %d", n)
	}
}

// TestParity builds polynomials from known factors and checks that V minus the number of
// positive roots is even and not negative.
func TestParity(t *testing.T) {
	rng := rand.New(rand.NewSource(8))
	mul := func(f, g []*big.Rat) []*big.Rat {
		h := make([]*big.Rat, len(f)+len(g)-1)
		for i := range h {
			h[i] = new(big.Rat)
		}
		for i, a := range f {
			for j, b := range g {
				h[i+j].Add(h[i+j], new(big.Rat).Mul(a, b))
			}
		}
		return h
	}
	for trial := 0; trial < 2000; trial++ {
		f := Rats(int64(rng.Intn(5) + 1))
		pos := 0
		for k := rng.Intn(4); k >= 0; k-- {
			r := int64(rng.Intn(9) + 1)
			switch rng.Intn(3) {
			case 0: // a positive root r
				f = mul(f, Rats(-r, 1))
				pos++
			case 1: // a negative root -r
				f = mul(f, Rats(r, 1))
			case 2: // x^2 - bx + c with b^2 < 4c: no real root
				b := int64(rng.Intn(7) - 3)
				c := b*b/4 + r
				f = mul(f, Rats(c, -b, 1))
			}
		}
		if rng.Intn(2) == 0 {
			for _, a := range f {
				a.Neg(a)
			}
		}
		v := SignChanges(Floats(f))
		if v < pos || (v-pos)%2 != 0 {
			t.Fatalf("V = %d, positive roots %d, f = %v", v, pos, Floats(f))
		}
	}
}

func TestNewtonFirstStep(t *testing.T) {
	// y^3 - 2y - 5 with y = 2 + p gives p^3 + 6p^2 + 10p - 1.
	f := Rats(-5, -2, 0, 1)
	ratEq(t, "shift 2", Shift(f, big.NewRat(2, 1)), "-1", "10", "6", "1")
	// p = 1/10 + q gives q^3 + 6.3q^2 + 11.23q + 0.061.
	g := Shift(Shift(f, big.NewRat(2, 1)), big.NewRat(1, 10))
	ratEq(t, "shift 0.1", g, "61/1000", "1123/100", "63/10", "1")
}

func TestNewtonTable(t *testing.T) {
	f := Rats(-5, -2, 0, 1)
	polys, corr, root := NewtonTable(f, big.NewRat(2, 1), []int{3, 3, 2}, []int{1, 2, 4})
	ratEq(t, "corrections", corr, "1/10", "-54/10000", "-4853/100000000")
	// The third row of Newton's table: 0.000541708 + 11.16196r + 6.3r^2.
	ratEq(t, "third row", polys[2], "541708/1000000000", "1116196/100000", "63/10")
	if root.Cmp(big.NewRat(209455147, 100000000)) != 0 {
		t.Errorf("root %s", root.FloatString(10))
	}
	// Without rounding the third correction is -0.0000485316...
	r := new(big.Rat).Quo(polys[2][0], polys[2][1])
	if v, _ := r.Float64(); !near(v, 4.85316e-5, 1e-10) {
		t.Errorf("r = %v", -v)
	}
	// The exact shift by -0.0054 keeps the cube: its constant is 0.000541550536.
	ex := Shift(polys[1], big.NewRat(-54, 10000))
	ratEq(t, "exact", ex, "541550536/1000000000000")
}

func TestNewtonModern(t *testing.T) {
	f := func(x float64) float64 { return x*x*x - 2*x - 5 }
	df := func(x float64) float64 { return 3*x*x - 2 }
	xs := Newton(f, df, 2, 5)
	want := []float64{2, 2.1, 2.0945681211, 2.0945514817, 2.0945514815423}
	tol := []float64{0, 1e-15, 1e-10, 1e-10, 1e-13}
	for i, w := range want {
		if !near(xs[i], w, tol[i]) {
			t.Errorf("x%d = %.15f", i, xs[i])
		}
	}
	root := xs[5]
	if !near(root, 2.0945514815423265, 1e-15) || f(root) > 1e-14 {
		t.Errorf("root %.16f", root)
	}
	// The errors: about 5.4e-3, 1.6e-5, 1.6e-10, 2.2e-16 or less. Each is near a constant times the
	// square of the one before (N1, the quadratic convergence).
	e1, e2, e3 := xs[1]-root, xs[2]-root, xs[3]-root
	if !near(e1, 5.4485e-3, 1e-6) || !near(e2, 1.66396e-5, 1e-9) || !near(e3, 1.5589e-10, 1e-13) {
		t.Errorf("errors %g %g %g", e1, e2, e3)
	}
	// f''/(2 f') at the root is 0.5630..., the limit of e_(n+1) / e_n^2; e2/e1^2 is 0.5605.
	c := 6 * root / (2 * (3*root*root - 2))
	if !near(e2/(e1*e1), c, 0.01) || !near(e3/(e2*e2), c, 0.001) {
		t.Errorf("ratios %g %g, c = %g", e2/(e1*e1), e3/(e2*e2), c)
	}
	// Newton's 2.09455147 of De analysi is too small by 1.15e-8.
	if !near(root-2.09455147, 1.15423e-8, 1e-12) {
		t.Errorf("De analysi is off by %g", root-2.09455147)
	}
}

func TestPowerSums(t *testing.T) {
	for _, c := range []struct {
		n    int64
		want string
	}{{10, "385/1000"}, {100, "33835/100000"}, {1000, "3338335/10000000"}} {
		r, _ := new(big.Rat).SetString(c.want)
		if got := PowerSumRatio(c.n, 2); got.Cmp(r) != 0 {
			t.Errorf("n = %d: %s", c.n, got.RatString())
		}
	}
	// The closed form n(n+1)(2n+1)/6 divided by n^3 is 1/3 + 1/(2n) + 1/(6n^2).
	for _, n := range []int64{10, 100, 1000} {
		x := new(big.Rat).SetFrac64(1, 3)
		x.Add(x, big.NewRat(1, 2*n))
		x.Add(x, big.NewRat(1, 6*n*n))
		if PowerSumRatio(n, 2).Cmp(x) != 0 {
			t.Errorf("closed form, n = %d", n)
		}
	}
}

func TestFermat(t *testing.T) {
	// The rectangles for y = x^2 on [0, 1]: sum (1 - q)/(1 - q^3) = 1/(1 + q + q^2) -> 1/3.
	for _, q := range []float64{0.5, 0.9, 0.99} {
		direct := FermatRectangles(2, 1, q, 20000)
		if !near(direct, FermatSum(2, 1, q), 1e-12) || !near(direct, 1/(1+q+q*q), 1e-12) {
			t.Errorf("q = %v: %v", q, direct)
		}
	}
	if !near(FermatSum(2, 1, 0.5), 4.0/7, 1e-15) || !near(FermatSum(2, 1, 0.9), 100.0/271, 1e-15) {
		t.Errorf("values %v %v", FermatSum(2, 1, 0.5), FermatSum(2, 1, 0.9))
	}
	// n = 3: 1/(1 + q + q^2 + q^3) -> 1/4; and a^(n+1)/(n+1) for a = 2.
	for _, n := range []float64{0, 1, 3, 5} {
		s := FermatSum(n, 2, 0.99999)
		if !near(s, math.Pow(2, n+1)/(n+1), 1e-3*math.Pow(2, n+1)) {
			t.Errorf("n = %v: %v", n, s)
		}
	}
	// Fermat's rational case: y = x^(3/2) gives a^(5/2) / (5/2).
	if s := FermatSum(1.5, 1, 0.99999); !near(s, 0.4, 1e-5) {
		t.Errorf("3/2: %v", s)
	}
	// The semiparabola of the Varia opera: the rectangle is to the area under y = sqrt(x)
	// as 3 to 2.
	if s := FermatSum(0.5, 1, 0.99999); !near(1/s, 1.5, 1e-5) {
		t.Errorf("1/2: %v", s)
	}
}

func TestWallis(t *testing.T) {
	if w := WallisPartial(10); !near(w, 1.5338519, 5e-8) {
		t.Errorf("k = 10: %.8f", w)
	}
	if !near(math.Pi/2, 1.5707963, 5e-8) {
		t.Fail()
	}
	for n := 1; n <= 30; n++ {
		lo, hi := WallisBounds(n)
		if !(lo < 4/math.Pi && 4/math.Pi < hi) {
			t.Errorf("n = %d: %v %v", n, lo, hi)
		}
	}
	// The bounds on p. 179 for n = 6, with 14 and 13.
	lo, hi := WallisBounds(6)
	if !near(lo, 1.27172826, 1e-8) || !near(hi, 1.27498493, 1e-8) {
		t.Errorf("n = 6: %.8f %.8f", lo, hi)
	}
	// 4/pi = 1.2732395...
	if !near(4/math.Pi, 1.2732395, 1e-7) {
		t.Fail()
	}
}

func TestAnagram(t *testing.T) {
	printed := ParseAnagram("6accdæ13eff7i3l9n4o4qrr4s9t12vx")
	sentence := Letters("Data æquatione quotcunque fluentes quantitates involvente fluxiones invenire et vice versa")
	want := map[rune]int{'a': 6, 'c': 2, 'd': 1, 'æ': 1, 'e': 13, 'f': 2, 'i': 7, 'l': 3, 'n': 9,
		'o': 4, 'q': 4, 'r': 2, 's': 4, 't': 9, 'v': 12, 'x': 1}
	total := 0
	for r, n := range want {
		total += n
		if printed[r] != n || sentence[r] != n {
			t.Errorf("%c: printed %d, sentence %d, want %d", r, printed[r], sentence[r], n)
		}
	}
	if len(printed) != len(want) || len(sentence) != len(want) || total != 80 {
		t.Errorf("%d letters, %d and %d kinds", total, len(printed), len(sentence))
	}
	// With "ae" for æ the counts of a and e go up by one and æ is gone.
	ae := Letters("Data aequatione quotcunque fluentes quantitates involvente fluxiones invenire et vice versa")
	if ae['a'] != 7 || ae['e'] != 14 || ae['æ'] != 0 {
		t.Errorf("ae: %d %d", ae['a'], ae['e'])
	}
}

func TestSeries(t *testing.T) {
	sin, cos := SinCos(10)
	tan := DivSeries(sin, cos, 10)
	ratEq(t, "tan", tan, "0", "1", "0", "1/3", "0", "2/15", "0", "17/315", "0", "62/2835")
	sec := DivSeries(Rats(1), cos, 10)
	ratEq(t, "sec", sec, "1", "0", "1/2", "0", "5/24", "0", "61/720", "0", "277/8064")
	half := Binomial(big.NewRat(1, 2), 5)
	ratEq(t, "sqrt", half, "1", "1/2", "-1/8", "1/16", "-5/128")
	// The check: (1 + x)^(1/2) squared is 1 + x to the order x^4.
	sq := make([]*big.Rat, 5)
	for k := range sq {
		sq[k] = new(big.Rat)
		for j := 0; j <= k; j++ {
			sq[k].Add(sq[k], new(big.Rat).Mul(half[j], half[k-j]))
		}
	}
	ratEq(t, "square", sq, "1", "1", "0", "0", "0")
}

func TestArctan(t *testing.T) {
	// Gregory's arc: a = t - t^3/3 + t^5/5 - ... with r = 1. At t = 1 the sum is pi/4 slowly.
	if s := Arctan(1, 1000); !near(s, math.Pi/4, 3e-4) || near(s, math.Pi/4, 2e-4) {
		t.Errorf("1000 terms at 1: error %g", s-math.Pi/4)
	}
	// Newton's arc of 30 degrees: tangent sqrt(1/3), so pi/6 = sqrt(1/3) (1 - 1/9 + 1/45 - ...).
	if s := Arctan(math.Sqrt(1.0/3), 40); !near(s, math.Pi/6, 1e-15) {
		t.Errorf("pi/6: %v", s)
	}
	// Newton's claim: 1 - 1/7 + 1/9 - 1/15 + ... is to pi/4 as 1 + sqrt 2 to 2.
	s := NewtonEighths(10000000)
	if !near(s/(math.Pi/4), (1+math.Sqrt2)/2, 1e-7) {
		t.Errorf("ratio %v", s/(math.Pi/4))
	}
	// Newton's value of pi, 3.1415926535897928, is too small by 4.4e-16.
	pi := PiMachin(200)
	nv, _ := new(big.Float).SetPrec(200).SetString("3.1415926535897928")
	d, _ := new(big.Float).Sub(pi, nv).Float64()
	if !near(d, 4.3846e-16, 1e-20) {
		t.Errorf("Newton's pi is off by %g", d)
	}
	if pi.Text('f', 20) != "3.14159265358979323846" {
		t.Errorf("Machin: %s", pi.Text('f', 20))
	}
}

func TestTransmutation(t *testing.T) {
	area, right := CircleTransmutation(1000000)
	if !near(area, math.Pi/4, 1e-8) || !near(right, math.Pi/4, 1e-12) {
		t.Errorf("area %v, right side %v", area, right)
	}
	// z = x/y on the circle, and x = 2z^2/(1 + z^2) inverts it.
	for _, x := range []float64{0.1, 0.5, 0.9, 1} {
		y := math.Sqrt(2*x - x*x)
		z := x / y
		dy := (1 - x) / y
		if !near(z, y-x*dy, 1e-14) || !near(2*z*z/(1+z*z), x, 1e-14) {
			t.Errorf("x = %v", x)
		}
	}
}

func TestSegments(t *testing.T) {
	for _, c := range [][3]float64{{3, 2, 2.1}, {0.5, 1.7, 1.9}, {2.5, 0.8, 2.6}} {
		if p := ProductByParallel(c[0], c[1], c[2]); !near(p, c[0]*c[1], 1e-12) {
			t.Errorf("%v: %v", c, p)
		}
	}
}

func TestAdequality(t *testing.T) {
	// (f(A + E) - f(A)) / E at E = 0 is f'(A). Fermat's line B = 10: A(B - A) has f' = B - 2A.
	d := Derivative(Rats(0, 10, -1))
	ratEq(t, "AB - A^2", d, "10", "-2")
	// A^2 (B - A) = B A^2 - A^3 with B = 3: f' = 6A - 3A^2, zero at A = 2 = 2B/3.
	d = Derivative(Rats(0, 0, 3, -1))
	if Eval(d, big.NewRat(2, 1)).Sign() != 0 {
		t.Error("A = 2B/3")
	}
	// A^3 - 3A: f' = 3A^2 - 3, zero at 1 and -1.
	d = Derivative(Rats(0, -3, 0, 1))
	for _, a := range []int64{1, -1} {
		if Eval(d, big.NewRat(a, 1)).Sign() != 0 {
			t.Errorf("A = %d", a)
		}
	}
	// The quotient for A^3 - 3A is 3A^2 - 3 + 3AE + E^2: at A = 1 and E = 0.1 it is 0.31.
	q := func(a, e float64) float64 { return (math.Pow(a+e, 3) - 3*(a+e) - (a*a*a - 3*a)) / e }
	if !near(q(1, 0.1), 0.31, 1e-12) {
		t.Errorf("quotient %v", q(1, 0.1))
	}
}
