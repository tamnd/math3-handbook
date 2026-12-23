package different

import (
	"math/big"
	"sort"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T5/ramify"
)

// The examples of the text for Exponent.
func TestExponent(t *testing.T) {
	for _, c := range []struct {
		p    int64
		a    []int64
		want int
	}{
		{2, []int64{-2, 2, 1}, 2}, {2, []int64{-2, 0, 1}, 3},
		{2, []int64{2, 2, 0, 0, 1}, 4}, {2, []int64{2, 0, 0, 2, 1}, 6}, {2, []int64{-2, 0, 0, 0, 1}, 11},
		{3, []int64{-3, 0, 0, 1}, 5}, {3, []int64{6, 12, 6, 1}, 3}, {5, []int64{-5, 0, 0, 0, 1}, 3},
	} {
		if d := Exponent(c.p, c.a); d != c.want {
			t.Errorf("p = %d, %v: exponent %d, want %d", c.p, c.a, d, c.want)
		}
	}
}

// All values for Eisenstein polynomials of a small degree with coefficients
// below p^4.
func TestValues(t *testing.T) {
	for _, c := range []struct {
		p    int64
		n    int
		want []int
	}{{2, 2, []int{2, 3}}, {2, 3, []int{2}}, {2, 4, []int{4, 6, 8, 9, 10, 11}},
		{3, 2, []int{1}}, {3, 3, []int{3, 4, 5}}, {3, 4, []int{3}},
		{3, 6, []int{6, 7, 9, 10, 11}}, {5, 5, []int{5, 6, 7, 8, 9}}} {
		// Only the valuations of the coefficients matter, so we use powers of p.
		seen := map[int]bool{}
		var walk func(a []int64)
		walk = func(a []int64) {
			if len(a) == c.n {
				seen[Exponent(c.p, append(append([]int64{}, a...), 1))] = true
				return
			}
			for k := 1; k <= 4; k++ {
				walk(append(a, power(c.p, k)))
			}
		}
		walk([]int64{c.p})
		var got []int
		for d := range seen {
			got = append(got, d)
		}
		sort.Ints(got)
		if len(got) != len(c.want) {
			t.Errorf("p = %d, n = %d: %v, want %v", c.p, c.n, got, c.want)
			continue
		}
		for i := range got {
			if got[i] != c.want[i] {
				t.Errorf("p = %d, n = %d: %v, want %v", c.p, c.n, got, c.want)
			}
		}
	}
}

func squarefree(m int64) bool {
	for q := int64(2); q*q <= max(m, -m); q++ {
		if m%(q*q) == 0 {
			return false
		}
	}
	return true
}

// The discriminant of Q(sqrt m) is m or 4m.
func TestQuadratic(t *testing.T) {
	for m := int64(-200); m <= 200; m++ {
		if m == 0 || m == 1 || !squarefree(m) {
			continue
		}
		D := m
		if mod(m, 4) != 1 {
			D = 4 * m
		}
		for _, p := range []int64{2, 3, 5, 7, 11, 13} {
			if D%p != 0 {
				continue
			}
			a := []int64{-m, 0, 1}
			if m%p != 0 { // p = 2 and m = 3 modulo 4: the polynomial (x + 1)^2 - m
				a = []int64{1 - m, 2, 1}
			}
			if d := Exponent(p, a); d != val(D, p) || d != quadratic(m, p) {
				t.Errorf("m = %d, p = %d: %d and %d, want %d", m, p, d, quadratic(m, p), val(D, p))
			}
		}
	}
}

// Hilbert's formula for the Galois extensions of Chapter 7.
func TestHilbert(t *testing.T) {
	for _, c := range []struct{ p, n int64 }{{2, 2}, {2, 3}, {2, 4}, {2, 5}, {3, 1}, {3, 2}, {3, 3}, {5, 1}, {5, 2}, {7, 1}} {
		big := ramify.Cyclotomic(c.p, c.n)
		g, err := ramify.Orders(c.p, big)
		if err != nil {
			t.Fatal(err)
		}
		sum := 0
		for _, x := range g {
			sum += x - 1
		}
		if want := int(power(c.p, int(c.n-1)) * (c.n*(c.p-1) - 1)); sum != want {
			t.Errorf("%v: sum %d, want %d", c, sum, want)
		}
		if d := exponentBig(c.p, big); d != sum {
			t.Errorf("%v: exponent %d, Hilbert %d", c, d, sum)
		}
	}
	// These cyclic cubic extensions of Q_3 have d = 4.
	for _, a := range [][]int64{{-3, 0, 3, 1}, {6, 0, 3, 1}, {15, 0, 3, 1}} {
		g, err := ramify.Orders(3, ramify.Poly(a...))
		if err != nil {
			t.Fatal(err)
		}
		sum := 0
		for _, x := range g {
			sum += x - 1
		}
		if d := Exponent(3, a); d != sum || d != 4 {
			t.Errorf("%v: exponent %d, Hilbert %d, want 4", a, d, sum)
		}
	}
}

// exponentBig is Exponent for large coefficients: only the residues modulo a
// high power of p matter.
func exponentBig(p int64, a []*big.Int) int {
	q := big.NewInt(power(p, 12))
	b := make([]int64, len(a))
	for i, c := range a {
		b[i] = new(big.Int).Mod(c, q).Int64()
	}
	return Exponent(p, b)
}

// The formula for pure cubic fields.
func TestPure(t *testing.T) {
	for m := int64(2); m <= 200; m++ {
		want, free := int64(-1), true
		for q := int64(2); q <= m; q++ {
			if m%(q*q*q) == 0 {
				free = false
			}
			if m%q == 0 && squarefree(q) && prime(q) && q != 3 {
				want *= q * q
			}
		}
		if !free {
			continue
		}
		switch {
		case m%3 == 0:
			want *= 243
		case m%9 == 1 || m%9 == 8:
			want *= 3
		default:
			want *= 27
		}
		if d := Discriminant(0, 0, -m); d != want {
			t.Errorf("m = %d: %d, want %d", m, d, want)
		}
		// The same field from another polynomial.
		if d := Discriminant(6, 12, 8-m); d != want {
			t.Errorf("m = %d, shifted: %d, want %d", m, d, want)
		}
	}
}

func prime(q int64) bool {
	for r := int64(2); r*r <= q; r++ {
		if q%r == 0 {
			return false
		}
	}
	return q > 1
}

// roots returns the number of zeros of x^3 + bx^2 + cx + d modulo q.
func roots(h [3]int64, q int64) int {
	n := 0
	for x := int64(0); x < q; x++ {
		if (x*(x*(x+h[0])+h[1])+h[2])%q == 0 {
			n++
		}
	}
	return n
}

// same says whether two polynomials have the same numbers of zeros for all
// primes below 200 at which this decides the splitting.
func same(g, h [3]int64) bool {
	for q := int64(5); q < 200; q++ {
		if prime(q) && Disc(g[0], g[1], g[2])%q != 0 && Disc(h[0], h[1], h[2])%q != 0 && roots(g, q) != roots(h, q) {
			return false
		}
	}
	return true
}

// The search with Hunter's bound: nine cubic fields for the primes 2 and 3.
func TestNine(t *testing.T) {
	fields := map[int64][][3]int64{}
	for b := int64(-1); b <= 0; b++ {
		for c := int64(-15); c <= 15; c++ {
			for d := int64(-32); d <= 32; d++ {
				if !Irreducible(b, c, d) {
					continue
				}
				D := Discriminant(b, c, d)
				if e := D; true {
					for ; e%2 == 0; e /= 2 {
					}
					for ; e%3 == 0; e /= 3 {
					}
					if e != 1 && e != -1 {
						continue
					}
				}
				h, old := [3]int64{b, c, d}, false
				for _, g := range fields[D] {
					old = old || same(g, h)
				}
				if !old {
					fields[D] = append(fields[D], h)
				}
			}
		}
	}
	want := map[int64]int{81: 1, -108: 1, -216: 1, -243: 1, -324: 1, -648: 1, -972: 2, 1944: 1}
	for D, l := range fields {
		if want[D] != len(l) {
			t.Errorf("discriminant %d: %v", D, l)
		}
	}
	if len(fields) != len(want) {
		t.Errorf("%d discriminants, want %d", len(fields), len(want))
	}
	for _, c := range []struct{ b, c, d, want int64 }{{0, -3, -1, 81}, {0, 0, -2, -108}, {0, 3, -2, -216},
		{0, 0, -3, -243}, {0, -3, -4, -324}, {0, -3, -10, -648}, {0, 0, -6, -972}, {0, 0, -12, -972}, {0, -9, -6, 1944},
		{1, -2, 8, -503}, {0, -1, -2, -104}} {
		if D := Discriminant(c.b, c.c, c.d); D != c.want {
			t.Errorf("%v: %d", c, D)
		}
	}
}

// The search of the exercise: 198 polynomials.
func TestSearch(t *testing.T) {
	all, irr, full := 0, 0, 0
	seen := map[int64]bool{}
	index := map[int64]int{}
	for b := int64(-1); b <= 1; b++ {
		for c := int64(-5); c <= 5; c++ {
			for d := int64(1); d <= 6; d++ {
				all++
				if !Irreducible(b, c, d) {
					continue
				}
				irr++
				D, e := Disc(b, c, d), Discriminant(b, c, d)
				seen[e] = true
				q := int64(1)
				for q*q < D/e {
					q++
				}
				if q*q != D/e {
					t.Errorf("%d %d %d: %d and %d", b, c, d, D, e)
				}
				index[q]++
				if q == 1 {
					full++
				}
			}
		}
	}
	var l []int64
	for e := range seen {
		l = append(l, e)
	}
	sort.Slice(l, func(i, j int) bool { return max(l[i], -l[i]) < max(l[j], -l[j]) })
	t.Logf("%d polynomials, %d irreducible, %d with the whole ring, %d discriminants", all, irr, full, len(l))
	t.Logf("index: %v", index)
	t.Logf("discriminants: %v", l)
}
