package funcfield

import (
	"slices"
	"testing"
)

func irreducible(p int, a Poly) bool {
	ok := a.Deg() > 0
	for m := 1; 2*m <= a.Deg() && ok; m++ {
		Monic(p, m, func(b Poly) { ok = ok && len(Rem(p, a, b)) > 0 })
	}
	return ok
}

func squarefree(p int, a Poly) bool {
	ok := true
	for m := 1; 2*m <= a.Deg() && ok; m++ {
		Monic(p, m, func(b Poly) { ok = ok && len(Rem(p, a, Mul(p, b, b))) > 0 })
	}
	return ok
}

func primes(p, max int) (list []Poly) {
	for m := 1; m <= max; m++ {
		Monic(p, m, func(a Poly) {
			if irreducible(p, a) {
				list = append(list, slices.Clone(a))
			}
		})
	}
	return list
}

// legendre computes the symbol for an irreducible b by Euler's criterion.
func legendre(p int, a, b Poly) int {
	n := 1
	for range b.Deg() {
		n *= p
	}
	r, x := Poly{1}, Rem(p, a, b)
	if len(x) == 0 {
		return 0
	}
	for n = (n - 1) / 2; n > 0; n >>= 1 {
		if n&1 == 1 {
			r = Rem(p, Mul(p, r, x), b)
		}
		x = Rem(p, Mul(p, x, x), b)
	}
	if slices.Equal(r, Poly{1}) {
		return 1
	}
	return -1
}

func TestReciprocity(t *testing.T) {
	for _, p := range []int{3, 5} {
		list := primes(p, 3)
		if want := p + (p*p-p)/2 + (p*p*p-p)/3; len(list) != want {
			t.Fatalf("p = %d: %d primes, want %d", p, len(list), want)
		}
		for _, a := range list {
			for _, b := range list {
				s := legendre(p, a, b)
				if s != Symbol(p, a, b) {
					t.Fatalf("p = %d: wrong symbol for %v and %v", p, a, b)
				}
				if slices.Equal(a, b) {
					continue
				}
				sign := 1
				if (p-1)/2*a.Deg()*b.Deg()%2 == 1 {
					sign = -1
				}
				if s*legendre(p, b, a) != sign {
					t.Fatalf("p = %d: reciprocity fails for %v and %v", p, a, b)
				}
			}
		}
	}
}

func TestReduce(t *testing.T) {
	for _, c := range []struct {
		p       int
		a, want []int
		m, d    int
	}{
		{2, []int{1, 1, 0, 0, 1, 0, 1}, []int{1, 0, 0, 1}, 3, 4},
		{2, []int{0, 1, 0, 1}, []int{0, 1, 0, 1}, 3, 4},
		{2, []int{0, 0, 1}, []int{0, 1}, 1, 2},
		{3, []int{2, 0, 0, 1, 0, 0, 0, 0, 0, 1}, []int{2, 2}, 1, 4},
		{2, []int{1}, []int{1}, -1, 0},
	} {
		if got := Reduce(c.p, c.a); !slices.Equal(got, c.want) {
			t.Errorf("Reduce(%d, %v) = %v", c.p, c.a, got)
		}
		if m, d, ok := Break(c.p, c.a); m != c.m || d != c.d || !ok {
			t.Errorf("Break(%d, %v) = %d, %d, %v", c.p, c.a, m, d, ok)
		}
	}
	if _, _, ok := Break(2, []int{0, 0, 1, 0, 1}); ok {
		t.Error("t^-4 + t^-2 is z^2 - z for z = t^-2")
	}
}

func TestLFunction(t *testing.T) {
	if l := LFunction(3, Poly{0, 2, 0, 1}); !slices.Equal(l, []int{1, 0, 3}) {
		t.Error(l)
	}
	if l := LFunction(3, Poly{1, 2, 0, 1}); !slices.Equal(l, []int{1, 3, 3}) {
		t.Error(l)
	}
	want := map[int][]int{3: {1, 3, 3, 4, 3, 3, 1}, 5: {5, 10, 15, 10, 20, 10, 15, 10, 5}}
	for p, w := range want {
		got := make([]int, len(w))
		Monic(p, 3, func(g Poly) {
			if !squarefree(p, g) {
				return
			}
			l := LFunction(p, g)
			points := 0
			for x := range p {
				v := 0
				for i := 3; i >= 0; i-- {
					v = (v*x + g[i]) % p
				}
				points += Chi(p, v)
			}
			if l[2] != p || l[1] != points || l[1]*l[1] > 4*p {
				t.Errorf("p = %d, g = %v: %v", p, g, l)
			}
			got[l[1]+len(w)/2]++
		})
		if !slices.Equal(got, w) {
			t.Errorf("p = %d: %v", p, got)
		}
	}
	// The coefficients vanish from the degree of g on, and an even degree gives
	// the factor 1 - chi(c)u.
	Monic(3, 4, func(g Poly) {
		if !squarefree(3, g) {
			return
		}
		for c := 1; c <= 2; c++ {
			h, sum, sign := Mul(3, Poly{c}, g), 0, 1
			for _, x := range LFunction(3, h) {
				sum, sign = sum+sign*x, sign*Chi(3, c)
			}
			s := 0
			Monic(3, 4, func(a Poly) { s += Symbol(3, h, a) })
			if sum != 0 || s != 0 {
				t.Errorf("g = %v: %d, %d", h, sum, s)
			}
		}
	})
}

func equal(f, g []Poly) bool {
	return slices.EqualFunc(f, g, func(a, b Poly) bool { return slices.Equal(a, b) })
}

func TestCarlitz(t *testing.T) {
	P := Poly{1, 1, 1}
	if c := Carlitz(2, P); !equal(c, []Poly{P, P, {1}}) {
		t.Error(c)
	}
	for _, p := range []int{2, 3} {
		var all []Poly
		for m := 0; m <= 2; m++ {
			Monic(p, m, func(a Poly) { all = append(all, slices.Clone(a)) })
		}
		for _, a := range all {
			for _, b := range all {
				if !equal(Carlitz(p, Mul(p, a, b)), Compose(p, Carlitz(p, a), Carlitz(p, b))) {
					t.Errorf("p = %d: C_ab for %v and %v", p, a, b)
				}
			}
		}
		for _, q := range primes(p, 4) {
			for i, g := range Carlitz(p, q)[:q.Deg()] {
				if len(Rem(p, g, q)) != 0 {
					t.Errorf("p = %d, P = %v: coefficient %d", p, q, i)
				}
			}
		}
	}
}

func TestTerjanian(t *testing.T) {
	for n := range 16 * 16 * 16 {
		x, y, z := n%16, n/16%16, n/256
		h := mod(16, H(x, y, z))
		if odd := x%2+y%2+z%2 > 0; odd && h%4 != 3 || !odd && h != 0 {
			t.Fatalf("h(%d, %d, %d) = %d mod 16", x, y, z, h)
		}
	}
}
