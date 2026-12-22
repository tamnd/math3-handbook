package regular

import (
	"math/big"
	"testing"
)

var (
	node  = Poly{{1, []int{0, 2}}, {-1, []int{2, 0}}, {-1, []int{3, 0}}} // y^2 - x^2 - x^3
	cusp  = Poly{{1, []int{0, 2}}, {-1, []int{3, 0}}}                    // y^2 - x^3
	cubic = Poly{{1, []int{0, 2}}, {-1, []int{3, 0}}, {1, []int{1, 0}}}  // y^2 - x^3 + x
	cone  = Poly{{1, []int{1, 0, 1}}, {-1, []int{0, 2, 0}}}              // xz - y^2
	parab = Poly{{1, []int{0, 1, 0}}, {-1, []int{2, 0, 0}}}              // y - x^2
	third = Poly{{1, []int{0, 0, 1}}, {-1, []int{3, 0, 0}}}              // z - x^3
)

// rationals returns the rational numbers p/q with |p|, q <= b.
func rationals(b int64) []*big.Rat {
	seen, out := map[string]bool{}, []*big.Rat(nil)
	for q := int64(1); q <= b; q++ {
		for p := -b; p <= b; p++ {
			if x := big.NewRat(p, q); !seen[x.String()] {
				seen[x.String()] = true
				out = append(out, x)
			}
		}
	}
	return out
}

func TestEdim(t *testing.T) {
	for _, c := range []struct {
		name string
		fs   []Poly
		n    int
		want int
	}{
		{"node", []Poly{node}, 2, 2}, {"cusp", []Poly{cusp}, 2, 2}, {"y^2 = x^3 - x", []Poly{cubic}, 2, 1},
		{"cone", []Poly{cone}, 3, 3}, {"twisted cubic", []Poly{parab, third}, 3, 1}, {"plane", nil, 2, 2},
	} {
		if got := Edim(c.fs, c.n); got != c.want {
			t.Errorf("%s: embedding dimension %d, want %d", c.name, got, c.want)
		}
		origin := make([]*big.Rat, c.n)
		for i := range origin {
			origin[i] = new(big.Rat)
		}
		if got := c.n - JacobianRank(c.fs, origin); got != c.want {
			t.Errorf("%s: n - rank = %d, want %d", c.name, got, c.want)
		}
	}
}

// TestSingular looks for the singular points of three plane curves among the
// rational points with small coordinates.
func TestSingular(t *testing.T) {
	xs := rationals(12)
	for _, c := range []struct {
		name string
		f    Poly
		want int // the number of singular points, which can only be the origin
	}{{"node", node, 1}, {"cusp", cusp, 1}, {"y^2 = x^3 - x", cubic, 0}} {
		points, singular := 0, 0
		for _, x := range xs {
			for _, y := range xs {
				a := []*big.Rat{x, y}
				if Eval(c.f, a).Sign() != 0 {
					continue
				}
				points++
				if JacobianRank([]Poly{c.f}, a) == 0 {
					singular++
					if x.Sign() != 0 || y.Sign() != 0 {
						t.Errorf("%s: singular at (%v, %v)", c.name, x, y)
					}
				}
			}
		}
		if singular != c.want {
			t.Errorf("%s: %d singular points, want %d", c.name, singular, c.want)
		}
		t.Logf("%s: %d rational points with coordinates p/q, |p|, q <= 12, of which %d singular", c.name, points, singular)
	}
}

func TestTwistedCubic(t *testing.T) {
	for _, s := range rationals(12) {
		a := []*big.Rat{s, new(big.Rat).Mul(s, s), new(big.Rat).Mul(s, new(big.Rat).Mul(s, s))}
		if Eval(parab, a).Sign() != 0 || Eval(third, a).Sign() != 0 {
			t.Fatalf("the point with t = %v is not on the curve", s)
		}
		if r := JacobianRank([]Poly{parab, third}, a); r != 2 {
			t.Errorf("t = %v: rank %d, want 2", s, r)
		}
		// The square of z - x^3 has the same zeros, and the rank drops.
		square := Poly{{1, []int{0, 0, 2}}, {-2, []int{3, 0, 1}}, {1, []int{6, 0, 0}}}
		if r := JacobianRank([]Poly{parab, square}, a); r != 1 {
			t.Errorf("t = %v: rank %d with a square, want 1", s, r)
		}
	}
}

func TestCone(t *testing.T) {
	for _, u := range rationals(5) {
		for _, v := range rationals(5) {
			a := []*big.Rat{new(big.Rat).Mul(u, u), new(big.Rat).Mul(u, v), new(big.Rat).Mul(v, v)}
			want := 1
			if u.Sign() == 0 && v.Sign() == 0 {
				want = 0
			}
			if r := JacobianRank([]Poly{cone}, a); r != want {
				t.Errorf("(%v, %v): rank %d, want %d", u, v, r, want)
			}
		}
	}
}
