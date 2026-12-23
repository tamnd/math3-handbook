package proj

import (
	"fmt"
	"math/big"
	"math/rand"
	"slices"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A7/groebner"
)

func forms(t *testing.T, vars []string, text ...string) []groebner.Poly {
	t.Helper()
	var out []groebner.Poly
	for _, s := range text {
		f, err := groebner.Order(groebner.Lex).Parse(s, vars...)
		if err != nil {
			t.Fatal(err)
		}
		out = append(out, f)
	}
	return out
}

func show(fs []groebner.Poly, vars []string) string {
	var out []string
	for _, f := range fs {
		out = append(out, groebner.Format(f, vars...))
	}
	return strings.Join(out, ", ")
}

func TestClear(t *testing.T) {
	r := func(a, b int64) *big.Rat { return big.NewRat(a, b) }
	for _, c := range []struct {
		a    []*big.Rat
		want string
	}{
		{[]*big.Rat{r(2, 3), r(5, 7)}, "[14 15]"},
		{[]*big.Rat{r(3, 4), r(5, 6), r(1, 1)}, "[9 10 12]"},
		{[]*big.Rat{r(1, 2), r(1, 3), r(1, 4)}, "[6 4 3]"},
		{[]*big.Rat{r(-3, 5), r(9, 10)}, "[2 -3]"},
		{[]*big.Rat{r(0, 1), r(-6, 5), r(4, 1)}, "[0 3 -10]"},
	} {
		if got := fmt.Sprint(Clear(c.a)); got != c.want {
			t.Errorf("%v: got %s, want %s", c.a, got, c.want)
		}
	}
}

// The result does not depend on the vector, and it is primitive.
func TestClearRandom(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	q := func() *big.Rat { return big.NewRat(int64(r.Intn(201)-100), int64(1+r.Intn(60))) }
	for range 500 {
		a := []*big.Rat{q(), q(), q(), big.NewRat(1, 1)}
		s := big.NewRat(int64(1+r.Intn(50)), -int64(1+r.Intn(50)))
		b := make([]*big.Rat, len(a))
		for i := range a {
			b[i] = new(big.Rat).Mul(s, a[i])
		}
		z, w, g := Clear(a), Clear(b), new(big.Int)
		for i := range z {
			g.GCD(nil, nil, g, new(big.Int).Abs(z[i]))
			for j := range z {
				x := new(big.Rat).Mul(a[i], new(big.Rat).SetInt(z[j]))
				if x.Cmp(new(big.Rat).Mul(a[j], new(big.Rat).SetInt(z[i]))) != 0 {
					t.Fatalf("%v and %v are different points", a, z)
				}
			}
		}
		if g.Cmp(big.NewInt(1)) != 0 || fmt.Sprint(z) != fmt.Sprint(w) {
			t.Fatalf("%v: %v and %v", a, z, w)
		}
	}
}

func TestSaturate(t *testing.T) {
	xy, xyz := []string{"x", "y"}, []string{"x", "y", "z"}
	four := []string{"x", "y", "z", "w"}
	for _, c := range []struct {
		vars []string
		in   []string
		want string
	}{
		{xy, []string{"x^2", "x*y"}, "x"},
		{xyz, []string{"x^2", "x*y"}, "x^2, x*y"},
		{xyz, []string{"x^2", "x*y", "x*z"}, "x"},
		{xy, []string{"x^2*y", "x*y^2"}, "x*y"},
		{xy, []string{"x^3", "y^5"}, "1"},
		// Two quadrics that contain the twisted cubic: they also contain the line x = y = 0.
		{four, []string{"x*z - y^2", "x*w - y*z"}, "x*z - y^2, x*w - y*z, y^2*w - y*z^2"},
		{four, []string{"x*z - y^2", "x*w - y*z", "y*w - z^2"}, "x*z - y^2, x*w - y*z, y*w - z^2"},
	} {
		if got := show(Saturate(len(c.vars), forms(t, c.vars, c.in...)), c.vars); got != c.want {
			t.Errorf("%v: got %s, want %s", c.in, got, c.want)
		}
	}
}

// The table of the text: dimensions of the quotients of k[x,y,z] in degrees 0 to 5.
func TestHilbert(t *testing.T) {
	v := []string{"x", "y", "z"}
	a, b, c := forms(t, v, "x"), forms(t, v, "x^2", "x*y", "x*z"), forms(t, v, "x^2", "x*y")
	for _, h := range []struct {
		fs   []groebner.Poly
		want []int
	}{{a, []int{1, 2, 3, 4, 5, 6}}, {b, []int{1, 3, 3, 4, 5, 6}}, {c, []int{1, 3, 4, 5, 6, 7}}} {
		for d, w := range h.want {
			if got := groebner.Order(groebner.GrevLex).Hilbert(3, h.fs, d); got != w {
				t.Errorf("%s in degree %d: got %d, want %d", show(h.fs, v), d, got, w)
			}
		}
	}
	if !SameSubscheme(3, a, b) || SameSubscheme(3, a, c) {
		t.Error("the test for equal subschemes is wrong")
	}
}

// Random monomial ideals: the ideal I and its product with S_+ define one subscheme, and all of I, S_+ I and the
// saturation of I agree in large degrees.
func TestSameSubscheme(t *testing.T) {
	v := []string{"x", "y", "z"}
	r := rand.New(rand.NewSource(13))
	order := groebner.Order(groebner.GrevLex)
	for range 30 {
		var fs, gs []string
		for range 3 {
			m := v[r.Intn(3)] + "*" + v[r.Intn(3)] + "*" + v[r.Intn(3)]
			fs = append(fs, m)
			for i := range v {
				gs = append(gs, m+"*"+v[i])
			}
		}
		f, g := forms(t, v, fs...), forms(t, v, gs...)
		if !SameSubscheme(3, f, g) {
			t.Fatalf("%v and its product with S_+", fs)
		}
		s := Saturate(3, f)
		for d := 8; d <= 11; d++ {
			h := order.Hilbert(3, f, d)
			if h != order.Hilbert(3, g, d) || h != order.Hilbert(3, s, d) {
				t.Fatalf("%v, saturation %s: different in degree %d", fs, show(s, v), d)
			}
		}
	}
}

// The exercise: three projections of the twisted cubic (s^3 : s^2 t : s t^2 : t^3) over F_p.
func TestProjections(t *testing.T) {
	x := func(i int) string { m := make([]byte, 4); m[i] = 1; return string(m) }
	xx := func(i, j int) string { m := make([]byte, 4); m[i]++; m[j]++; return string(m) }
	for _, p := range []int{7, 11, 101} {
		cubic := []Form{
			{xx(0, 2): 1, xx(1, 1): p - 1},
			{xx(1, 3): 1, xx(2, 2): p - 1},
			{xx(0, 3): 1, xx(1, 2): p - 1},
		}
		for _, c := range []struct {
			name   string
			ls     []Form
			dims   [4]int
			degree int
			form   Form
			points int
			on     int // points of the image that come from points of the curve over F_p
		}{
			{"point of the curve", []Form{{x(1): 1}, {x(2): 1}, {x(3): 1}}, [4]int{0, 0, 1, 3}, 2,
				Form{"\x01\x00\x01": 1, "\x00\x02\x00": p - 1}, p + 1, p},
			{"point of a tangent", []Form{{x(0): 1}, {x(2): 1}, {x(3): 1}}, [4]int{0, 0, 0, 1}, 3,
				Form{"\x01\x00\x02": 1, "\x00\x03\x00": p - 1}, p + 1, p + 1},
			{"point of a secant", []Form{{x(1): 1}, {x(2): 1}, {x(0): 1, x(3): p - 1}}, [4]int{0, 0, 0, 1}, 3,
				Form{"\x01\x01\x01": 1, "\x03\x00\x00": p - 1, "\x00\x03\x00": 1}, p, p},
		} {
			for d := 1; d <= 3; d++ {
				if got := len(Image(p, 4, cubic, c.ls, d)); got != c.dims[d] {
					t.Errorf("p = %d, %s: %d forms of degree %d, want %d", p, c.name, got, d, c.dims[d])
				}
			}
			g := Image(p, 4, cubic, c.ls, c.degree)[0]
			if !proportional(p, g, c.form) {
				t.Errorf("p = %d, %s: got %v", p, c.name, g)
			}
			zeros := map[[3]int]bool{}
			for _, v := range plane(p) {
				if g.Value(p, v[:]) == 0 {
					zeros[v] = true
				}
			}
			image := map[[3]int]bool{}
			for _, u := range append(line(p), [2]int{0, 1}) {
				s, q := u[0], u[1]
				v := []int{s * s % p * s % p, s * s % p * q % p, s * q % p * q % p, q * q % p * q % p}
				var w [3]int
				for i, l := range c.ls {
					w[i] = l.Value(p, v)
				}
				if w != [3]int{} {
					image[normal(p, w)] = true
				}
			}
			for w := range image {
				if !zeros[w] {
					t.Errorf("p = %d, %s: %v is not a zero", p, c.name, w)
				}
			}
			if len(zeros) != c.points || len(image) != c.on {
				t.Errorf("p = %d, %s: %d zeros, %d image points", p, c.name, len(zeros), len(image))
			}
		}
	}
}

func proportional(p int, f, g Form) bool {
	if len(f) != len(g) {
		return false
	}
	var ratios []int
	for m, c := range f {
		if g[m] == 0 {
			return false
		}
		ratios = append(ratios, c*inverse(p, g[m])%p)
	}
	slices.Sort(ratios)
	return len(slices.Compact(ratios)) == 1
}

// line returns the points (1 : t) over F_p.
func line(p int) [][2]int {
	var out [][2]int
	for t := range p {
		out = append(out, [2]int{1, t})
	}
	return out
}

// plane returns the points of P^2 over F_p with first nonzero entry 1.
func plane(p int) [][3]int {
	out := [][3]int{{0, 0, 1}}
	for a := range p {
		out = append(out, [3]int{0, 1, a})
		for b := range p {
			out = append(out, [3]int{1, a, b})
		}
	}
	return out
}

func normal(p int, v [3]int) [3]int {
	for _, c := range v {
		if c != 0 {
			u := inverse(p, c)
			return [3]int{v[0] * u % p, v[1] * u % p, v[2] * u % p}
		}
	}
	return v
}
