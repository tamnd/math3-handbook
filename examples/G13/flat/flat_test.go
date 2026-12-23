package flat

import (
	"math/rand/v2"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A4/fpoly"
	"github.com/tamnd/math3-handbook/examples/A7/groebner"
	"github.com/tamnd/math3-handbook/examples/G13/proj"
)

var lex = groebner.Order(groebner.Lex)

// forms reads polynomials in the given variables.
func forms(t *testing.T, vars []string, texts ...string) []groebner.Poly {
	t.Helper()
	var out []groebner.Poly
	for _, s := range texts {
		f, err := lex.Parse(s, vars...)
		if err != nil {
			t.Fatal(err)
		}
		out = append(out, f)
	}
	return out
}

// show returns the reduced lex basis as sorted text.
func show(fs []groebner.Poly, vars ...string) []string {
	var out []string
	for _, f := range lex.Reduced(fs) {
		out = append(out, groebner.Format(f, vars...))
	}
	slices.Sort(out)
	return out
}

var family = []string{"t", "w", "x", "y", "z"}
var space = family[1:]

// The two worked examples: the limits and the Hilbert functions of the general and the special fibre.
func TestLimits(t *testing.T) {
	for _, c := range []struct {
		name        string
		eqs, limit  []string
		first, a, b int // the value in degree 0, and a m + b for m >= 1
		red         []string
		ra, rb      int // the reduced plane curve
	}{
		{"cubic", []string{"z^2 - t^2*w*x - t^2*w^2", "x*z - t*y*w", "y*z - t*x^2 - t*x*w"},
			[]string{"z^2", "x*z", "y*z", "y^2*w - x^3 - x^2*w"}, 1, 3, 1, []string{"z", "y^2*w - x^3 - x^2*w"}, 3, 0},
		{"lines", []string{"x*y", "x*z - t*x*w", "y*z", "z^2 - t*z*w"},
			[]string{"x*y", "x*z", "y*z", "z^2"}, 1, 2, 2, []string{"z", "x*y"}, 2, 1},
	} {
		fs := forms(t, family, c.eqs...)
		got := Limit(4, fs)
		if g, w := show(got, space...), show(forms(t, space, c.limit...), space...); !slices.Equal(g, w) {
			t.Errorf("%s: limit %v, want %v", c.name, g, w)
		}
		for m := range 7 {
			want := c.a*m + c.b
			if m == 0 {
				want = c.first
			}
			if g := Generic(4, fs, m); g != want {
				t.Errorf("%s: general fibre in degree %d: %d, want %d", c.name, m, g, want)
			}
			if g := lex.Hilbert(4, got, m); g != want {
				t.Errorf("%s: limit in degree %d: %d, want %d", c.name, m, g, want)
			}
			if g := lex.Hilbert(4, forms(t, space, c.red...), m); m > 0 && g != c.ra*m+c.rb {
				t.Errorf("%s: plane curve in degree %d: %d", c.name, m, g)
			}
		}
	}
}

// The three quadrics of the twisted cubic are not a saturated ideal: the cubic form is missing.
func TestSaturation(t *testing.T) {
	fs := forms(t, family, "z^2 - t^2*w*x - t^2*w^2", "x*z - t*y*w", "y*z - t*x^2 - t*x*w")
	J := show(proj.Quotient(5, fs, 0), family...)
	I := show(fs, family...)
	if slices.Equal(I, J) {
		t.Error("the ideal is saturated")
	}
}

// Three points (1 : 0 : 0), (0 : 1 : 0), (1 : 1 : t): the limit of the ideals has the values 1, 3, 3, and the ideal of
// all forms on the limit scheme has 1, 2, 3.
func TestThreePoints(t *testing.T) {
	vars := []string{"t", "x", "y", "z"}
	fs := forms(t, vars, "x*z - t*x*y", "y*z - t*x*y", "z^2 - t^2*x*y")
	lim := Limit(3, fs)
	for m, want := range []int{1, 3, 3, 3} {
		if g, h := Generic(3, fs, m), lex.Hilbert(3, lim, m); g != want || h != want {
			t.Errorf("degree %d: %d and %d, want %d", m, g, h, want)
		}
	}
	for m, want := range []int{1, 2, 3, 3} {
		if g := lex.Hilbert(3, proj.Saturate(3, lim), m); g != want {
			t.Errorf("saturated, degree %d: %d, want %d", m, g, want)
		}
	}
}

// matrix returns a random d x d matrix over F_q.
func matrix(q fpoly.Quotient, d int) [][]fpoly.Poly {
	g := make([][]fpoly.Poly, d)
	for i := range g {
		for range d {
			g[i] = append(g[i], q.Elem(rand.IntN(q.Size())))
		}
	}
	return g
}

func product(q fpoly.Quotient, a, b [][]fpoly.Poly) [][]fpoly.Poly {
	c := make([][]fpoly.Poly, len(a))
	for i := range a {
		for j := range b[0] {
			s := fpoly.Zero(q.P())
			for k := range b {
				s = q.Add(s, q.Mul(a[i][k], b[k][j]))
			}
			c[i] = append(c[i], s)
		}
	}
	return c
}

func frobenius(q fpoly.Quotient, a [][]fpoly.Poly) [][]fpoly.Poly {
	b := make([][]fpoly.Poly, len(a))
	for i := range a {
		for _, x := range a[i] {
			b[i] = append(b[i], q.Pow(x, q.P()))
		}
	}
	return b
}

// inverse returns the inverse of a over F_q, or false.
func inverse(q fpoly.Quotient, a [][]fpoly.Poly) ([][]fpoly.Poly, bool) {
	d := len(a)
	m := make([][]fpoly.Poly, d)
	for i := range m {
		m[i] = slices.Clone(a[i])
		for j := range d {
			e := 0
			if i == j {
				e = 1
			}
			m[i] = append(m[i], fpoly.New(q.P(), e))
		}
	}
	for c := range d {
		r := c
		for r < d && m[r][c].IsZero() {
			r++
		}
		if r == d {
			return nil, false
		}
		m[r], m[c] = m[c], m[r]
		u, _ := q.Inv(m[c][c])
		for j := range m[c] {
			m[c][j] = q.Mul(u, m[c][j])
		}
		for i := range m {
			if f := m[i][c]; i != c {
				for j := range m[i] {
					m[i][j] = q.Sub(m[i][j], q.Mul(f, m[c][j]))
				}
			}
		}
	}
	for i := range m {
		m[i] = m[i][d:]
	}
	return m, true
}

// Every matrix M = g s(g)^-1 satisfies M s(M) ... s^(n-1)(M) = 1. Then the fixed vectors have the dimension d over F_p,
// and a basis over F_p is a basis over F_q.
func TestFixed(t *testing.T) {
	for _, q := range []fpoly.Quotient{
		fpoly.NewQuotient(fpoly.New(2, 1, 1, 1)),    // F_4
		fpoly.NewQuotient(fpoly.New(2, 1, 1, 0, 1)), // F_8
		fpoly.NewQuotient(fpoly.New(3, 1, 0, 1)),    // F_9
		fpoly.NewQuotient(fpoly.New(5, 2, 0, 1)),    // F_25
	} {
		for d := 1; d <= 3; d++ {
			for range 20 {
				g := matrix(q, d)
				h, ok := inverse(q, frobenius(q, g))
				if !ok {
					continue
				}
				M := product(q, g, h)
				basis := Fixed(q, M)
				if len(basis) != d {
					t.Fatalf("F_%d, d = %d: dimension %d", q.Size(), d, len(basis))
				}
				if _, ok := inverse(q, basis); !ok {
					t.Fatalf("F_%d, d = %d: the fixed vectors are dependent over F_q", q.Size(), d)
				}
				for _, v := range basis {
					col := make([][]fpoly.Poly, d)
					for i := range v {
						col[i] = []fpoly.Poly{v[i]}
					}
					w := product(q, M, frobenius(q, col))
					for i := range v {
						if !w[i][0].Equal(v[i]) {
							t.Fatalf("not fixed: %v", v)
						}
					}
				}
			}
		}
	}
}

// Without the condition on M there are fewer fixed vectors: over F_9 take the 1 x 1 matrix (c). The equation c v^3 = v
// has a solution v != 0 exactly when c^4 = 1.
func TestNorm(t *testing.T) {
	q := fpoly.NewQuotient(fpoly.New(3, 1, 0, 1))
	one := fpoly.New(3, 1)
	for i := 1; i < q.Size(); i++ {
		c := q.Elem(i)
		want := 0
		if q.Pow(c, 4).Equal(one) {
			want = 1
		}
		if got := len(Fixed(q, [][]fpoly.Poly{{c}})); got != want {
			t.Errorf("c = %v: dimension %d, want %d", c, got, want)
		}
	}
}
