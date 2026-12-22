package rsdecode

import (
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D5/gf"
	"github.com/tamnd/math3-handbook/examples/D5/rs"
)

// TestEuclidPoints decodes with Euclid's algorithm on the product of the x - a_i and the polynomial through the
// received values, for n-k even.
func TestEuclidPoints(t *testing.T) {
	f, r := gf.Of(16), seed1()
	a := powers(NewRS(f, 5))
	for w := 0; w <= 5; w++ {
		for range 200 {
			m := trim(random(r, 5, 16))
			y := spoil(r, rs.Encode(f, a, rs.Ones(15), m), w, 16)
			for _, s := range f.Euclid(f.FromRoots(a), f.Interpolate(a, y)) {
				if s.R.Deg() < 10 {
					quo, rem := f.PolyDivMod(s.R, s.T)
					if rem.Deg() >= 0 || !slices.Equal(trim(quo), m) {
						t.Fatal(w, m, quo, rem)
					}
					break
				}
			}
		}
	}
}

// TestCountSequences counts the sequences of length n with linear complexity l.
func TestCountSequences(t *testing.T) {
	for _, z := range []struct{ q, n int }{{2, 10}, {3, 6}, {4, 5}} {
		c := &Counter{F: gf.Of(z.q)}
		count := make([]int, z.n+1)
		total := 1
		for range z.n {
			total *= z.q
		}
		for v := range total {
			s := make([]int, z.n)
			for i, x := 0, v; i < z.n; i, x = i+1, x/z.q {
				s[i] = x % z.q
			}
			l, _ := c.Shortest(s)
			count[l]++
		}
		for l, got := range count {
			want := 1
			if l > 0 {
				want = z.q - 1
				for range min(2*l-1, 2*z.n-2*l) {
					want *= z.q
				}
			}
			if got != want {
				t.Error(z, l, got, want)
			}
		}
	}
}

// TestErasureLocator corrects e errors and s erasures from the key equation for the syndromes times the erasure locator.
func TestErasureLocator(t *testing.T) {
	f, r := gf.Of(16), seed1()
	c := NewRS(f, 5) // 2t = 10
	a := powers(c)
	for s := 0; s <= 10; s++ {
		for e := 0; 2*e+s <= 10; e++ {
			for range 50 {
				word := rs.Encode(f, a, rs.Ones(15), random(r, 5, 16))
				p, y := r.Perm(15), slices.Clone(word)
				erased := []int{1}
				for _, i := range p[:s] {
					y[i] = 0
					erased = c.subMul(nil, []int{f.Neg(1), a[i]}, erased)
				}
				for _, i := range p[s : s+e] {
					y[i] = (y[i] + 1 + r.IntN(15)) % 16
				}
				left := []int{1}
				for _, i := range p[s : s+e] {
					left = c.subMul(nil, []int{f.Neg(1), a[i]}, left)
				}
				syn := c.omega(erased, c.Syndromes(y, 10))
				if len(syn) == 0 {
					continue
				}
				for _, row := range f.Euclid(append(make(gf.Poly, 10), 1), syn) {
					if 2*row.R.Deg() < 10+s {
						quo, rem := f.PolyDivMod(row.T, left)
						if rem.Deg() >= 0 || quo.Deg() != 0 {
							t.Fatal(s, e, row.T, left)
						}
						break
					}
				}
			}
		}
	}
}

// TestTwoErrors checks the formula for the locator of a binary word with one or two errors, and the values of the
// errors when the first zero of the code is alpha^b.
func TestTwoErrors(t *testing.T) {
	f := gf.Of(16)
	c := NewBCH(f, f.Root(15), 2, 5)
	for i := range 15 {
		for j := range i + 1 {
			y := make([]int, 15)
			y[i], y[j] = 1, 1
			s := c.Syndromes(y, 4)
			want := trim([]int{1, s[0], f.Add(f.Div(s[2], s[0]), f.Mul(s[0], s[0]))})
			if _, l := c.Shortest(s); !slices.Equal(l, want) {
				t.Fatal(i, j, l, want)
			}
		}
	}
	g := gf.Prime(13)
	d := NewRS(g, 4)
	for b := -3; b <= 5; b++ {
		y := make([]int, 12)
		y[3], y[7], y[8] = 4, 9, 1
		s := make([]int, 8)
		for j := range s {
			s[j] = g.Eval(y, g.Pow(d.Alpha, ((b+j)%12+12)%12))
		}
		l := d.PGZLocator(s)
		o := gf.Poly(d.omega(l, s))
		for _, i := range []int{3, 7, 8} {
			x := g.Exp(i)
			z := g.Inv(x)
			v := g.Neg(g.Div(g.Eval(o, z), g.Eval(g.PolyDerivative(l), z)))
			if v = g.Mul(v, g.Pow(x, ((1-b)%12+12)%12)); v != y[i] {
				t.Fatal(b, i, v)
			}
		}
	}
}

// TestSystem checks two words of length 3 over F_5 with more than t = 1 errors: no solution, and E does not divide N.
func TestSystem(t *testing.T) {
	c := &Counter{F: gf.Prime(5)}
	if _, _, ok := c.WelchPair([]int{1, 2, 3}, 1, 1, []int{1, 2, 3}); ok {
		t.Error("a solution")
	}
	if e, n, ok := c.WelchPair([]int{1, 2, 3}, 1, 1, []int{1, 3, 2}); !ok || !slices.Equal(e, []int{0, 1}) || !slices.Equal(n, []int{1}) {
		t.Error(e, n, ok)
	}
}
