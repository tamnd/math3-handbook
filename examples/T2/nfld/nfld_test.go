package nfld

import (
	"math"
	"math/big"
	"math/cmplx"
	"testing"
)

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

func scaled(c *big.Rat, v ...int64) Poly { return Poly(nil).AddMul(c, NewPoly(v...)) }

func want(t *testing.T, name string, got Poly, w Poly) {
	t.Helper()
	if !got.Equal(w) {
		t.Errorf("%s = %v, want %v", name, got, w)
	}
}

func TestOpening(t *testing.T) {
	got := CubesLess26(100000)
	if len(got) != 2 || got[0] != [2]int64{3, 1} || got[1] != [2]int64{35, 207} {
		t.Errorf("CubesLess26(100000) = %v", got)
	}
	k := Field{NewPoly(26, 0, 1)}
	u := NewPoly(-3, 1)
	want(t, "(-3 + sqrt(-26))^3", k.Mul(u, k.Mul(u, u)), NewPoly(207, 1))
}

func TestCubicInteger(t *testing.T) {
	k := Field{NewPoly(-10, 0, 0, 1)}
	b := scaled(rat(1, 3), 1, 1, 1)
	want(t, "minimal polynomial of b", k.MinPoly(b), NewPoly(-3, -3, -1, 1))
	inv, err := k.Inverse(NewPoly(-1, 1))
	if err != nil {
		t.Fatal(err)
	}
	want(t, "1/(theta-1)", inv, scaled(rat(1, 9), 1, 1, 1))
	want(t, "b theta", k.Mul(b, NewPoly(0, 1)), b.AddMul(rat(1, 1), NewPoly(3)))
	want(t, "b^2", k.Mul(b, b), b.AddMul(rat(1, 1), NewPoly(2, 1)))
	if !k.IsInteger(b) || k.IsInteger(scaled(rat(1, 2), 1, 1, 1)) {
		t.Error("IsInteger is wrong in Q(cbrt 10)")
	}
}

func TestArithmetic(t *testing.T) {
	k := Field{NewPoly(1, 0, -10, 0, 1)} // theta = sqrt 2 + sqrt 3
	r2 := scaled(rat(1, 2), 0, -9, 0, 1)
	r3 := scaled(rat(-1, 2), 0, -11, 0, 1)
	want(t, "sqrt 2", k.MinPoly(r2), NewPoly(-2, 0, 1))
	want(t, "sqrt 3", k.MinPoly(r3), NewPoly(-3, 0, 1))
	want(t, "sqrt 2 + sqrt 3", r2.AddMul(rat(1, 1), r3), NewPoly(0, 1))
	want(t, "minimal polynomial of theta", k.MinPoly(NewPoly(0, 1)), k.F)
	c := Field{NewPoly(-2, 0, 0, 1)}
	inv, _ := c.Inverse(NewPoly(1, 1))
	want(t, "1/(1 + cbrt 2)", inv, scaled(rat(1, 3), 1, -1, 1))
	if _, err := c.Inverse(nil); err == nil {
		t.Error("the inverse of 0 gave no error")
	}
	want(t, "(1+sqrt 5)/2", Field{NewPoly(-5, 0, 1)}.MinPoly(scaled(rat(1, 2), 1, 1)), NewPoly(-1, -1, 1))
	want(t, "(1+sqrt 3)/2", Field{NewPoly(-3, 0, 1)}.MinPoly(scaled(rat(1, 2), 1, 1)),
		Poly{rat(-1, 2), rat(-1, 1), rat(1, 1)})
	// sqrt 2 + cbrt 2 is a root of its polynomial: with t = 2^(1/6)
	s := Field{NewPoly(-2, 0, 0, 0, 0, 0, 1)}
	want(t, "sqrt 2 + cbrt 2", s.MinPoly(NewPoly(0, 0, 1, 1)), NewPoly(-4, -24, 12, -4, -6, 0, 1))
}

func TestInDisc(t *testing.T) {
	for _, c := range []struct {
		f    Poly
		b    *big.Rat
		want bool
	}{
		{NewPoly(1, 0, 1), rat(1, 1), true},
		{NewPoly(-1, -1, 1), rat(8, 5), false},
		{NewPoly(-1, -1, 1), rat(81, 50), true},
		{NewPoly(4, 0, 1), rat(2, 1), true},
		{NewPoly(4, 0, 1), rat(199, 100), false},
		{NewPoly(1, -2, 1, -2, 1), rat(1, 1), false},
		{NewPoly(1, -2, 1, -2, 1), rat(19, 10), true},
		{NewPoly(1, 1, 1, 1, 1), rat(1, 1), true},
		{NewPoly(0, 1), rat(0, 1), true},
	} {
		if got := InDisc(c.f, c.b); got != c.want {
			t.Errorf("InDisc(%v, %v) = %v", c.f, c.b, got)
		}
	}
}

func count(l [][]Poly) (polys []int, numbers int) {
	for d, fs := range l {
		if d > 0 {
			polys = append(polys, len(fs))
			numbers += d * len(fs)
		}
	}
	return polys, numbers
}

func TestDegreeTwoUnitDisc(t *testing.T) {
	l := Bounded(2, rat(1, 1))
	if p, n := count(l); p[0] != 3 || p[1] != 3 || n != 9 {
		t.Fatalf("polynomials %v, numbers %d", p, n)
	}
	// each number but 0 is a root of unity: its polynomial divides x^12 - 1
	x12 := NewPoly(-1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1)
	for d := 1; d <= 2; d++ {
		for _, f := range l[d] {
			if f.Equal(NewPoly(0, 1)) {
				continue
			}
			if _, r := x12.DivMod(f); len(r) != 0 {
				t.Errorf("%v has a root that is not a root of unity", f)
			}
		}
	}
	if c := Candidates(2, rat(1, 1)); c != 15 {
		t.Errorf("candidates %d", c)
	}
}

func TestDegreeTwoHouseTwo(t *testing.T) {
	l := Bounded(2, rat(2, 1))
	p, n := count(l)
	if p[0] != 5 || p[1] != 26 || n != 57 {
		t.Errorf("polynomials %v, numbers %d", p, n)
	}
	if c := Candidates(2, rat(2, 1)); c != 81 {
		t.Errorf("candidates %d", c)
	}
}

func roots(f Poly) []complex128 {
	n := len(f) - 1
	r := make([]complex128, n)
	for i := range r {
		r[i] = cmplx.Pow(0.4+0.9i, complex(float64(i), 0)) * 2
	}
	for range 500 {
		for i := range r {
			v, q := 0i, 1+0i
			for j := n; j >= 0; j-- {
				c, _ := f[j].Float64()
				v = v*r[i] + complex(c, 0)
			}
			for j := range r {
				if j != i {
					q *= r[i] - r[j]
				}
			}
			r[i] -= v / q
		}
	}
	return r
}

func house(f Poly) float64 {
	h := 0.0
	for _, z := range roots(f) {
		h = math.Max(h, cmplx.Abs(z))
	}
	return h
}

func TestDegreeThree(t *testing.T) {
	l := Bounded(3, rat(3, 2))
	p, n := count(l)
	if p[0] != 3 || p[1] != 9 || p[2] != 28 || n != 105 {
		t.Errorf("polynomials %v, numbers %d", p, n)
	}
	if c := Candidates(3, rat(3, 2)); c != 819 {
		t.Errorf("candidates %d", c)
	}
	least := math.Inf(1)
	for _, f := range l[3] {
		h := house(f)
		if h > 1.5 {
			t.Errorf("%v has house %f", f, h)
		}
		least = math.Min(least, h)
	}
	if math.Abs(least-1.150964) > 1e-6 {
		t.Errorf("least house in degree 3 is %f", least)
	}
	if h := house(NewPoly(-1, 0, 1, 1)); math.Abs(h-least) > 1e-9 {
		t.Errorf("house of x^3 + x^2 - 1 is %f", h)
	}
	if len(Bounded(3, rat(1, 1))[3]) != 0 {
		t.Error("a cubic integer has house at most 1")
	}
}

func TestHouses(t *testing.T) {
	for _, c := range []struct {
		f    Poly
		want float64
	}{
		{NewPoly(1, -2, 1, -2, 1), 1.8832},
		{NewPoly(-1, -1, 0, 1), 1.3247},
		{NewPoly(-2, 0, 0, 1), 1.2599},
		{NewPoly(1, -3, 0, 1), 1.8794},
		{NewPoly(-3, -3, -1, 1), 2.5987},
	} {
		if h := house(c.f); math.Abs(h-c.want) > 5e-5 {
			t.Errorf("house of %v is %f, want %f", c.f, h, c.want)
		}
	}
}

func TestExercises(t *testing.T) {
	k := Field{NewPoly(1, 0, -10, 0, 1)} // theta = sqrt 2 + sqrt 3
	r2 := scaled(rat(1, 2), 0, -9, 0, 1)
	r3 := scaled(rat(-1, 2), 0, -11, 0, 1)
	g := Poly(nil).AddMul(rat(1, 2), r2.AddMul(rat(1, 1), k.Mul(r2, r3)))
	want(t, "minimal polynomial of (sqrt 2 + sqrt 6)/2", k.MinPoly(g), NewPoly(1, 0, -4, 0, 1))
	u := Field{NewPoly(-1, 0, -2, 0, 1)}
	want(t, "minimal polynomial of u^2", u.MinPoly(NewPoly(0, 0, 1)), NewPoly(-1, -2, 1))
	count := map[int]int{}
	total := 0
	for a := -6; a <= 6; a++ {
		for b := -6; b <= 6; b++ {
			if v := a*a + 2*b*b; v <= 6 {
				count[v]++
				total++
			}
		}
	}
	if total != 15 || count[1] != 2 || count[2] != 2 || count[3] != 4 || count[4] != 2 || count[6] != 4 {
		t.Errorf("norms at most 6 in Z[sqrt -2]: %v", count)
	}
	eps := Field{NewPoly(-2, 0, 1)}
	e := NewPoly(-1, 1)
	want(t, "(sqrt 2 - 1)^3", eps.Mul(e, eps.Mul(e, e)), NewPoly(-7, 5))
}
