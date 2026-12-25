package curves

import (
	"slices"
	"testing"
)

// term is the monomial c x^i y^j.
type term struct{ c, i, j int }

func poly(p int, ts ...term) Poly {
	f := Poly{}
	for _, t := range ts {
		g := make(Poly, t.i+1)
		g[t.i] = make([]int, t.j+1)
		g[t.i][t.j] = t.c
		f = f.plus(g, p)
	}
	return f
}

func power(f Poly, n, p int) Poly {
	r := Poly{{1}}
	for range n {
		r = r.times(f, p)
	}
	return r
}

func TestMultiplicity(t *testing.T) {
	lemniscate := func(p int) Poly {
		return power(poly(p, term{1, 2, 0}, term{1, 0, 2}), 2, p).plus(poly(p, term{-1, 2, 0}, term{1, 0, 2}), p)
	}
	trefoil := func(p int) Poly {
		return power(poly(p, term{1, 2, 0}, term{1, 0, 2}), 2, p).plus(poly(p, term{3, 2, 1}, term{-1, 0, 3}), p)
	}
	cubic := poly(7, term{1, 0, 2}, term{-1, 3, 0}, term{3, 1, 0}, term{-2, 0, 0})
	check := poly(7, term{1, 2, 2}, term{1, 3, 0}, term{-1, 1, 2})
	for _, c := range []struct {
		name    string
		f       Poly
		a, b, p int
		m       int
		low     []int
	}{
		{"lemniscate", lemniscate(7), 0, 0, 7, 2, []int{1, 0, 6}},
		{"trefoil", trefoil(11), 0, 0, 11, 3, []int{10, 0, 3, 0}},
		{"y^2 = x^3 - 3x + 2 at (1, 0)", cubic, 1, 0, 7, 2, []int{1, 0, 4}},
		{"x^2y^2 + x^3 - xy^2", check, 0, 0, 7, 3, []int{0, 6, 0, 1}},
		{"a point not on the curve", cubic, 0, 0, 7, 0, []int{5}},
	} {
		m, low := Multiplicity(c.f, c.a, c.b, c.p)
		if m != c.m || !slices.Equal(low, c.low) {
			t.Errorf("%s: multiplicity %d, lowest part %v, want %d, %v", c.name, m, low, c.m, c.low)
		}
	}
	// The slopes of the three tangents of the trefoil over F_11.
	var slopes []int
	for s := range 11 {
		if mod(3*s-s*s*s, 11) == 0 {
			slopes = append(slopes, s)
		}
	}
	if !slices.Equal(slopes, []int{0, 5, 6}) {
		t.Errorf("slopes %v", slopes)
	}
}

func TestDoubleType(t *testing.T) {
	const p = 7
	par := poly(p, term{1, 0, 1}, term{-1, 2, 0}) // y - x^2
	sq := par.times(par, p)
	for _, c := range []struct {
		name string
		f    Poly
		n    int
	}{
		{"node", poly(p, term{1, 0, 2}, term{-1, 2, 0}, term{-1, 3, 0}), 1},
		{"cusp", poly(p, term{1, 0, 2}, term{-1, 3, 0}), 2},
		{"y^2 = x^4 + x^5", poly(p, term{1, 0, 2}, term{-1, 4, 0}, term{-1, 5, 0}), 3},
		{"y^2 - y^3 = x^4", poly(p, term{1, 0, 2}, term{-1, 0, 3}, term{-1, 4, 0}), 3},
		{"(y - x^2)^2 + y^3", sq.plus(poly(p, term{1, 0, 3}), p), 5},
		{"y^2 = x^2y + x^3", poly(p, term{1, 0, 2}, term{-1, 2, 1}, term{-1, 3, 0}), 2},
		{"y^2 = 2x^3y", poly(p, term{1, 0, 2}, term{-2, 3, 1}), 5},
		{"(y - x^2)^2 = x^5", sq.plus(poly(p, term{-1, 5, 0}), p), 4},
		{"(y - x^2)^2 = x^6", sq.plus(poly(p, term{-1, 6, 0}), p), 5},
		{"(y - x^2)^2 = xy^3", sq.plus(poly(p, term{-1, 1, 3}), p), 6},
		{"(y - x^2)^2", sq, 0},
		{"xy after x -> x + y", poly(p, term{1, 1, 1}).Shear(1, p), 1},
	} {
		if got := DoubleType(c.f, 12, p); got != c.n {
			t.Errorf("%s: type %d, want %d", c.name, got, c.n)
		}
	}
	// Here a = x^2 + 2x^4 + ... is a zero of the derivative in y.
	f := sq.plus(poly(p, term{1, 0, 3}), p)
	if s := f.derivativeY(p).series([]int{0, 0, 1, 0, 2}, p); !slices.Equal(s, make([]int, 5)) {
		t.Errorf("f_y(x, a) = %v", s)
	}
}

// The curves y^2 = f(x) with f monic of degree 6 over F_7.
func TestSextics(t *testing.T) {
	const p = 7
	count := map[int]int{}
	for code := range 117649 { // 7^6
		coef := make([]int, 7)
		coef[6] = 1
		for i, c := 0, code; i < 6; i, c = i+1, c/p {
			coef[i] = c % p
		}
		for r := range p {
			v, d := 0, 0 // the values of f and of its derivative at r
			for i := 6; i >= 0; i-- {
				d = mod(d*r+v, p)
				v = mod(v*r+coef[i], p)
			}
			if v != 0 || d != 0 {
				continue
			}
			f := make(Poly, 7)
			for i, c := range coef {
				f[i] = []int{mod(-c, p)}
			}
			f[0] = append(f[0], 0, 1)
			count[DoubleType(f.Shift(r, 0, p), 8, p)]++
		}
	}
	want := map[int]int{1: 14406, 2: 2058, 3: 294, 4: 42, 5: 7}
	for n := range 7 {
		if count[n] != want[n] {
			t.Errorf("type A_%d: %d pairs, want %d", n, count[n], want[n])
		}
	}
}

// The flexes of x^3 + y^3 + z^3 over F_7, from the contact of the tangent line.
func TestFermatFlexes(t *testing.T) {
	const p = 7
	cubic := func(v [3]int) int { return mod(v[0]*v[0]*v[0]+v[1]*v[1]*v[1]+v[2]*v[2]*v[2], p) }
	var points [][3]int
	for x := range p {
		for y := range p {
			points = append(points, [3]int{x, y, 1})
		}
		points = append(points, [3]int{x, 1, 0})
	}
	points = append(points, [3]int{1, 0, 0})
	flexes := 0
	for _, a := range points {
		if cubic(a) != 0 {
			continue
		}
		// On the tangent line F(a + tv) = 3 (sum of a_i v_i^2) t^2 + F(v) t^3.
		flex := true
		for _, v := range points {
			if v == a || mod(a[0]*a[0]*v[0]+a[1]*a[1]*v[1]+a[2]*a[2]*v[2], p) != 0 {
				continue
			}
			second := mod(a[0]*v[0]*v[0]+a[1]*v[1]*v[1]+a[2]*v[2]*v[2], p)
			flex = flex && second == 0
		}
		if flex {
			flexes++
			if a[0]*a[1]*a[2] != 0 {
				t.Errorf("the flex %v has xyz != 0", a)
			}
		}
	}
	if flexes != 9 {
		t.Errorf("%d flexes, want 9", flexes)
	}
}
