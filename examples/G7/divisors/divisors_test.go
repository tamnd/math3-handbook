package divisors

import (
	"fmt"
	"math/rand"
	"testing"
)

// rank returns the rank of a matrix over F_p.
func rank(m [][]int, p int) int {
	r := 0
	for col := 0; len(m) > 0 && col < len(m[0]); col++ {
		piv := -1
		for i := r; i < len(m); i++ {
			if m[i][col]%p != 0 {
				piv = i
			}
		}
		if piv < 0 {
			continue
		}
		m[r], m[piv] = m[piv], m[r]
		inv := 1
		for inv*m[r][col]%p != 1 {
			inv++
		}
		for i := r + 1; i < len(m); i++ {
			s := m[i][col] * inv % p
			for j := range m[i] {
				m[i][j] = ((m[i][j]-s*m[r][j])%p + p) % p
			}
		}
		r++
	}
	return r
}

func randomPoly(r *rand.Rand, c Curve, n int) Poly {
	a := make(Poly, n)
	for i := range a {
		a[i] = r.Intn(c.P)
	}
	return c.trim(a)
}

func randomFunc(r *rand.Rand, c Curve) Func {
	for {
		f := Func{randomPoly(r, c, 1+r.Intn(5)), randomPoly(r, c, r.Intn(4))}
		if len(f.A)+len(f.B) > 0 {
			return f
		}
	}
}

func curves() []Curve {
	return []Curve{
		{7, Poly{0, 6, 0, 1}},           // y^2 = x^3 - x
		{13, Poly{0, 12, 0, 1}},         // y^2 = x^3 - x
		{11, Poly{3, 1, 0, 1}},          // y^2 = x^3 + x + 3
		{7, Poly{6, 0, 0, 0, 0, 1}},     // y^2 = x^5 - 1
		{101, Poly{0, 100, 0, 0, 0, 1}}, // y^2 = x^5 - x
	}
}

func TestDegreeZeroAndProducts(t *testing.T) {
	r := rand.New(rand.NewSource(8))
	for _, c := range curves() {
		for i := 0; i < 400; i++ {
			f, g := randomFunc(r, c), randomFunc(r, c)
			df, dg, d := c.Div(f), c.Div(g), c.Div(c.Mul(f, g))
			if df.Degree() != 0 || dg.Degree() != 0 || d.Degree() != 0 {
				t.Fatalf("%v: degree not 0 for %v or %v", c, f, g)
			}
			if d.AtO != df.AtO+dg.AtO || d.Rest != df.Rest+dg.Rest {
				t.Fatalf("%v: product of %v and %v", c, f, g)
			}
			for x := 0; x < c.P; x++ {
				for _, q := range c.Over(x) {
					if d.Orders[q] != df.Orders[q]+dg.Orders[q] {
						t.Fatalf("%v: order of the product at %v", c, q)
					}
				}
			}
		}
	}
}

func TestCoordinates(t *testing.T) {
	c := curves()[0]
	for _, w := range []struct {
		f    Func
		want string
	}{
		{Func{A: Poly{0, 1}}, "{map[{0 0}:2] 0 -2}"},
		{Func{B: Poly{1}}, "{map[{0 0}:1 {1 0}:1 {6 0}:1] 0 -3}"},
		{Func{A: Poly{0, 6}, B: Poly{1}}, "{map[{0 0}:1] 2 -3}"}, // y - x
	} {
		if got := fmt.Sprint(c.Div(w.f)); got != w.want {
			t.Errorf("div %v = %s, want %s", w.f, got, w.want)
		}
	}
}

// TestLines checks that the line through two points of a cubic has the
// divisor q + r + s - 3O.
func TestLines(t *testing.T) {
	c := curves()[2]
	for x := 0; x < c.P; x++ {
		for u := x + 1; u < c.P; u++ {
			for _, q := range c.Over(x) {
				for _, r := range c.Over(u) {
					// (y - q.Y)(u - x) - (r.Y - q.Y)(x - q.X)
					s := r.Y - q.Y
					f := Func{c.trim(Poly{-q.Y*(u-x) + s*x, -s}), c.trim(Poly{u - x})}
					d := c.Div(f)
					if d.AtO != -3 || d.Rest != 0 || d.Orders[q] == 0 || d.Orders[r] == 0 {
						t.Fatalf("line through %v and %v: %v", q, r, d)
					}
				}
			}
		}
	}
}

// TestBasis compares the number of functions in Basis with the dimension of
// the space of all x^i y^j, j at most 3, with a pole of order at most n at O.
// A function with fewer zeros than points is 0 only if all values are 0, so
// the dimension is the rank of the matrix of values.
func TestBasis(t *testing.T) {
	cubic := Curve{101, Poly{0, 100, 0, 1}}
	quintic := Curve{101, Poly{0, 100, 0, 0, 0, 1}}
	for _, w := range []struct {
		c    Curve
		want []int
	}{
		{cubic, []int{1, 1, 2, 3, 4, 5, 6}},
		{quintic, []int{1, 1, 2, 2, 3, 4, 5, 6, 7}},
	} {
		e := len(w.c.H) - 1
		for n, dim := range w.want {
			var values [][]int
			for j := 0; j <= 3; j++ {
				for i := 0; 2*i+e*j <= n; i++ {
					var row []int
					for x := 0; x < w.c.P; x++ {
						for _, q := range w.c.Over(x) {
							v := 1
							for k := 0; k < i; k++ {
								v = v * q.X % w.c.P
							}
							for k := 0; k < j; k++ {
								v = v * q.Y % w.c.P
							}
							row = append(row, v)
						}
					}
					if len(row) <= n {
						t.Fatal("too few points")
					}
					values = append(values, row)
				}
			}
			if got := len(Basis(e, n)); got != dim || rank(values, w.c.P) != dim {
				t.Errorf("e = %d, n = %d: basis %d, rank %d, want %d", e, n, got, rank(values, w.c.P), dim)
			}
		}
	}
}

func TestCounts(t *testing.T) {
	got, total, sum := Counts(13), 0, 0
	for n, m := range got {
		total += m
		sum += n * m
		if (n-14)*(n-14) > 4*13 {
			t.Errorf("%d points", n)
		}
	}
	if total != 13*12 || sum != 14*total {
		t.Errorf("total %d, sum %d, table %v", total, sum, got)
	}
	want := map[int]int{7: 2, 8: 9, 9: 8, 10: 15, 11: 6, 12: 20, 13: 12, 14: 12, 15: 12, 16: 20, 17: 6, 18: 15, 19: 8, 20: 9, 21: 2}
	if len(got) != len(want) {
		t.Errorf("%d numbers of points, want %d", len(got), len(want))
	}
	for n, m := range want {
		if got[n] != m {
			t.Errorf("%d curves with %d points, want %d", got[n], n, m)
		}
	}
}
