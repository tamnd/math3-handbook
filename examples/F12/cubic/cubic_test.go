package cubic

import (
	"math"
	"math/big"
	"math/cmplx"
	"testing"
)

func near(x, y, tol float64) bool { return math.Abs(x-y) <= tol }

func TestCompoundTypes(t *testing.T) {
	// The thirteen types in the order of Chapters XI to XXIII (Index, fol. 2r and 2v).
	want := []string{
		"cube and things = number",             // XI
		"cube = things and number",             // XII
		"cube and number = things",             // XIII
		"cube = squares and number",            // XIIII
		"cube and squares = number",            // XV
		"cube and number = squares",            // XVI
		"cube and squares and things = number", // XVII
		"cube and things = squares and number", // XVIII
		"cube and squares = things and number", // XIX
		"cube = squares and things and number", // XX
		"cube and number = squares and things", // XXI
		"cube and things and number = squares", // XXII
		"cube and squares and number = things", // XXIII
	}
	got := map[string]bool{}
	for _, ty := range CompoundTypes() {
		got[ty.String()] = true
	}
	if len(got) != 13 || len(CompoundTypes()) != 13 {
		t.Fatalf("%d types", len(got))
	}
	for _, w := range want {
		if !got[w] {
			t.Errorf("missing %q", w)
		}
	}
}

func TestCardano(t *testing.T) {
	x := Cardano(6, 20)
	if !near(x, 2, 1e-14) {
		t.Errorf("x^3 + 6x = 20: %v", x)
	}
	u := math.Cbrt(math.Sqrt(108) + 10)
	v := math.Cbrt(math.Sqrt(108) - 10)
	if !near(u, 1+math.Sqrt(3), 1e-14) || !near(v, math.Sqrt(3)-1, 1e-14) || !near(u*v, 2, 1e-14) {
		t.Errorf("u = %v, v = %v", u, v)
	}
	if !near(u*u*u-v*v*v, 20, 1e-12) {
		t.Errorf("u^3 - v^3 = %v", u*u*u-v*v*v)
	}
	// Exercise 14: u^3 = 4 and v^3 = 1 give x = u - v with x^3 + 3uv x = 3.
	u, v = math.Cbrt(4), 1
	x = u - v
	if !near(x*x*x+3*u*v*x, 3, 1e-14) || !near(Cardano(3*math.Cbrt(4), 3), x, 1e-14) {
		t.Errorf("dissection: %v", x*x*x+3*u*v*x)
	}
	pieces := x*x*x + v*v*v + 3*x*x*v + 3*x*v*v
	if !near(pieces, 4, 1e-14) {
		t.Errorf("eight pieces: %v", pieces)
	}
}

func TestFlos(t *testing.T) {
	p, q := Depress(big.NewRat(2, 1), big.NewRat(10, 1), big.NewRat(-20, 1))
	if p.Cmp(big.NewRat(26, 3)) != 0 || q.Cmp(big.NewRat(-704, 27)) != 0 {
		t.Fatalf("depressed: p = %v, q = %v", p, q)
	}
	d := Disc(p, q)
	if d.Cmp(big.NewRat(5240, 27)) != 0 || d.Cmp(big.NewRat(141480, 729)) != 0 {
		t.Errorf("(q/2)^2 + (p/3)^3 = %v", d)
	}
	if Discriminant(p, q).Cmp(new(big.Rat).Mul(d, big.NewRat(-108, 1))) != 0 {
		t.Errorf("discriminant %v", Discriminant(p, q))
	}
	pf, _ := p.Float64()
	qf, _ := q.Float64()
	x := RealRoot(pf, qf) - 2.0/3
	if !near(x, 1.3688081078214, 1e-13) {
		t.Errorf("Cardano root %.15f", x)
	}
	n := 0
	for _, c := range Candidates(-20) {
		n++
		if Eval(2, 10, -20, c) == 0 {
			t.Errorf("rational root %d", c)
		}
	}
	if n != 12 {
		t.Errorf("%d candidates", n)
	}
	root := Newton(2, 10, -20, 1, 12, 256)
	if f, _ := root.Float64(); !near(f, x, 1e-14) {
		t.Errorf("Newton %v", f)
	}
	t.Logf("root %s", root.Text('f', 30))
	fib := FromSexagesimal([]int64{1, 22, 7, 42, 33, 4, 40})
	rf := new(big.Float).SetPrec(256).SetRat(fib)
	diff := new(big.Float).SetPrec(256).Sub(rf, root)
	df, _ := diff.Float64()
	t.Logf("Fibonacci %s, minus root %.4g", rf.Text('f', 20), df)
	if df <= 0 || df < 3.1e-11 || df > 3.3e-11 {
		t.Errorf("Fibonacci minus root = %v", df)
	}
	s := Sexagesimal(root, 6)
	t.Logf("root in base 60: %v", s)
	// The sixth place: Fibonacci writes 40; the root gives fewer.
	want := []int64{1, 22, 7, 42, 33, 4}
	for i, w := range want {
		if s[i] != w {
			t.Errorf("place %d: %d", i, s[i])
		}
	}
	unit := math.Pow(60, -6)
	t.Logf("error in units of the sixth place: %.3f", df/unit)
}

func TestRabbits(t *testing.T) {
	want := []int{2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377}
	got := Rabbits(12)
	for i := range want {
		if got[i] != want[i] {
			t.Fatalf("month %d: %d", i+1, got[i])
		}
	}
}

func TestCasus(t *testing.T) {
	// x^3 - 3x + 1: (q/2)^2 + (p/3)^3 = -3/4 and the discriminant is 81.
	p, q := big.NewRat(-3, 1), big.NewRat(1, 1)
	if Disc(p, q).Cmp(big.NewRat(-3, 4)) != 0 || Discriminant(p, q).Cmp(big.NewRat(81, 1)) != 0 {
		t.Errorf("x^3 - 3x + 1: %v, %v", Disc(p, q), Discriminant(p, q))
	}
	r := Viete(3, -1) // x^3 = 3x - 1
	want := []float64{2 * math.Cos(2*math.Pi/9), 2 * math.Cos(4*math.Pi/9), 2 * math.Cos(8*math.Pi/9)}
	for _, w := range want {
		ok := false
		for _, x := range r {
			ok = ok || near(x, w, 1e-14)
		}
		if !ok {
			t.Errorf("root %v not in %v", w, r)
		}
	}
	prod := (r[0] - r[1]) * (r[0] - r[2]) * (r[1] - r[2])
	if !near(prod*prod, 81, 1e-11) {
		t.Errorf("product of differences squared %v", prod*prod)
	}
}

func TestBombelli(t *testing.T) {
	if re, im := CubeGauss(2, 1); re != 2 || im != 11 {
		t.Errorf("(2+i)^3 = %d + %di", re, im)
	}
	if re, im := CubeGauss(2, -1); re != 2 || im != -11 {
		t.Errorf("(2-i)^3 = %d + %di", re, im)
	}
	// 5 + sqrt(-15) and 5 - sqrt(-15): sum 10, product 40.
	a, b := complex(5, math.Sqrt(15)), complex(5, -math.Sqrt(15))
	if cmplx.Abs(a+b-10) > 1e-14 || cmplx.Abs(a*b-40) > 1e-12 {
		t.Errorf("Cardano's parts: %v, %v", a+b, a*b)
	}
	x := CardanoComplex(15, 4)
	if cmplx.Abs(x-4) > 1e-12 {
		t.Errorf("x^3 = 15x + 4: %v", x)
	}
	r := Viete(15, 4)
	if !near(r[0], 4, 1e-13) || !near(r[1], -2+math.Sqrt(3), 1e-13) || !near(r[2], -2-math.Sqrt(3), 1e-13) {
		t.Errorf("Viete on x^3 = 15x + 4: %v", r)
	}
	t.Logf("theta = %.10f, cos theta = %.10f", math.Acos(4/(2*math.Pow(5, 1.5))), 4/(2*math.Pow(5, 1.5)))
	// The three choices of the cube root of 2 + 11i give the three roots.
	w := cmplx.Exp(complex(0, 2*math.Pi/3))
	u := complex(2, 1)
	for k := 0; k < 3; k++ {
		x := u + cmplx.Conj(u)
		if cmplx.Abs(x*x*x-15*x-4) > 1e-12 {
			t.Errorf("choice %d: %v", k, x)
		}
		u *= w
	}
}

func TestFerrari(t *testing.T) {
	// Colla: x^4 + 6x^2 + 36 = 60x, that is x^4 + 6x^2 - 60x + 36 = 0.
	y, roots := Ferrari(6, -60, 36)
	yc := y - 6 // Cardano's unknown: x^2 + 6 + yc
	if !near(yc, 4.009791228535, 1e-11) || !near(CollaResolvent(yc), 0, 1e-9) {
		t.Errorf("y = %.12f, resolvent %v", yc, CollaResolvent(yc))
	}
	z := math.Cbrt(190+math.Sqrt(33903)) + math.Cbrt(190-math.Sqrt(33903))
	if !near(z*z*z-39*z, 380, 1e-9) || !near(z-5, yc, 1e-11) {
		t.Errorf("z = %v", z)
	}
	if len(roots) != 2 || !near(roots[0], 3.0998744240, 1e-10) || !near(roots[1], 0.6443988642, 1e-10) {
		t.Errorf("roots %v", roots)
	}
	for _, x := range roots {
		parts := []float64{6 / x, x, x * x * x / 6}
		if !near(parts[0]+parts[1]+parts[2], 10, 1e-12) || !near(parts[0]*parts[1], 6, 1e-12) ||
			!near(parts[0]*parts[2], parts[1]*parts[1], 1e-12) {
			t.Errorf("parts %v", parts)
		}
		t.Logf("x = %.10f, parts %.10f", x, parts)
	}
	// The identity (x^2 + 6 + y)^2 = (2y + 6)x^2 + 60x + y^2 + 12y for a root x.
	for _, x := range roots {
		l := (x*x + 6 + yc) * (x*x + 6 + yc)
		r := (2*yc+6)*x*x + 60*x + yc*yc + 12*yc
		if !near(l, r, 1e-9) {
			t.Errorf("identity at %v: %v, %v", x, l, r)
		}
	}
	v := Fol74r()
	t.Logf("fol. 74r: %.6f, resolvent there %.4f; 287.5^2 - 13^3 = %v", v, CollaResolvent(v), 287.5*287.5-2197)
	if !near(v, 4.866, 0.0005) || math.Abs(CollaResolvent(v)) < 50 {
		t.Errorf("fol. 74r: %v", v)
	}
}
