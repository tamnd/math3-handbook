package splitting

import (
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T2/disc"
)

func primes(n int64) []int64 {
	var ps []int64
	comp := make([]bool, n)
	for p := int64(2); p < n; p++ {
		if comp[p] {
			continue
		}
		ps = append(ps, p)
		for m := p * p; m < n; m += p {
			comp[m] = true
		}
	}
	return ps
}

func cyclotomic(q int) Poly { // q prime
	return slices.Repeat(Poly{1}, q)
}

// shape returns the pairs (e, f) of the primes over p.
func shape(list []Factor) [][2]int {
	var s [][2]int
	for _, c := range list {
		s = append(s, [2]int{c.E, c.H.Deg()})
	}
	return s
}

var cubics = []Poly{
	{-2, 0, 0, 1}, {-7, 0, 0, 1}, {-10, 0, 0, 1}, {-3, -3, -1, 1}, {-1, -1, 0, 1}, {-8, -2, -1, 1}, {1, -3, 0, 1},
}

// TestSum checks that the numbers e f add to the degree for all p < 1000,
// and that the index test agrees with the index from the discriminants.
func TestSum(t *testing.T) {
	list := append(slices.Clone(cubics), Poly{5, 0, 1}, Poly{-5, 0, 1}, Poly{-10, 0, 1}, Poly{23, 0, 1})
	for _, f := range list {
		K := disc.New(f[:len(f)-1]...)
		d0 := K.Discriminant(K.Powers())
		_, d := K.IntegralBasis(disc.SquarePrimes(d0))
		index2 := d0.Int64() / d.Int64()
		for _, p := range primes(1000) {
			ps, ok := Over(f, p)
			if ok != (index2%p != 0) {
				t.Errorf("%v: wrong index test at %d", f, p)
			}
			sum, ramified := 0, false
			for _, c := range Factorize(f, p) {
				sum += c.E * c.H.Deg()
				ramified = ramified || c.E > 1
			}
			if sum != f.Deg() {
				t.Errorf("%v: sum %d at %d", f, sum, p)
			}
			if ok && ramified != (d.Int64()%p == 0) {
				t.Errorf("%v: %v ramified at %d", f, ps, p)
			}
		}
	}
}

// TestExamples checks the factorizations printed in the chapter.
func TestExamples(t *testing.T) {
	cbrt2, z5, ded := cubics[0], cyclotomic(5), cubics[5]
	for _, c := range []struct {
		f    Poly
		p    int64
		want []Factor
	}{
		{cbrt2, 2, []Factor{{Poly{0, 1}, 3}}},
		{cbrt2, 3, []Factor{{Poly{1, 1}, 3}}},
		{cbrt2, 5, []Factor{{Poly{2, 1}, 1}, {Poly{4, 3, 1}, 1}}},
		{cbrt2, 7, []Factor{{Poly{5, 0, 0, 1}, 1}}},
		{cbrt2, 31, []Factor{{Poly{11, 1}, 1}, {Poly{24, 1}, 1}, {Poly{27, 1}, 1}}},
		{z5, 2, []Factor{{Poly{1, 1, 1, 1, 1}, 1}}},
		{z5, 3, []Factor{{Poly{1, 1, 1, 1, 1}, 1}}},
		{z5, 5, []Factor{{Poly{4, 1}, 4}}},
		{z5, 11, []Factor{{Poly{2, 1}, 1}, {Poly{6, 1}, 1}, {Poly{7, 1}, 1}, {Poly{8, 1}, 1}}},
		{z5, 19, []Factor{{Poly{1, 5, 1}, 1}, {Poly{1, 15, 1}, 1}}},
		{cubics[1], 2, []Factor{{Poly{1, 1}, 1}, {Poly{1, 1, 1}, 1}}},
		{cubics[1], 3, []Factor{{Poly{2, 1}, 3}}},
		{cubics[1], 5, []Factor{{Poly{2, 1}, 1}, {Poly{4, 3, 1}, 1}}},
		{cubics[1], 7, []Factor{{Poly{0, 1}, 3}}},
		{cubics[2], 3, nil}, // the index of cbrt 10 is 3
		{cubics[3], 3, []Factor{{Poly{0, 1}, 2}, {Poly{2, 1}, 1}}},
		{ded, 2, nil}, // the index of a is 2
		{ded, 59, []Factor{{Poly{30, 1}, 1}, {Poly{39, 1}, 1}, {Poly{48, 1}, 1}}},
		{ded, 503, []Factor{{Poly{149, 1}, 2}, {Poly{204, 1}, 1}}},
		{Poly{-10, 0, 1}, 7, []Factor{{Poly{4, 0, 1}, 1}}},
		{Poly{-10, 0, 1}, 13, []Factor{{Poly{6, 1}, 1}, {Poly{7, 1}, 1}}},
		{Poly{-5, 0, 1}, 2, nil},
		{Poly{-1, -1, 1}, 2, []Factor{{Poly{1, 1, 1}, 1}}},
	} {
		got, ok := Over(c.f, c.p)
		if ok != (c.want != nil) || !slices.EqualFunc(got, c.want, func(a, b Factor) bool {
			return a.E == b.E && slices.Equal(a.H, b.H)
		}) {
			t.Errorf("%v at %d: got %v %v", c.f, c.p, got, ok)
		}
	}
}

// TestCyclotomic checks that p has primes of residue degree the order of p
// in the field of the q-th roots of unity.
func TestCyclotomic(t *testing.T) {
	order := func(p, q int64) int {
		k, r := 1, p%q
		for ; r != 1; r = r * p % q {
			k++
		}
		return k
	}
	for _, c := range []struct {
		q, p int64
		f    int
	}{{23, 2, 11}, {7, 2, 3}, {7, 3, 6}, {7, 13, 2}, {7, 29, 1}, {5, 2, 4}, {5, 3, 4}, {5, 7, 4}, {5, 11, 1}, {5, 19, 2}} {
		if order(c.p, c.q) != c.f {
			t.Errorf("the order of %d modulo %d is not %d", c.p, c.q, c.f)
		}
		list, ok := Over(cyclotomic(int(c.q)), c.p)
		if !ok || len(list) != (int(c.q)-1)/c.f {
			t.Errorf("%d in the field of order %d: got %v", c.p, c.q, list)
		}
		for _, h := range list {
			if h.E != 1 || h.H.Deg() != c.f {
				t.Errorf("%d in the field of order %d: got %v", c.p, c.q, h)
			}
		}
	}
}

// count returns the numbers of primes p < 10000, except the listed ones,
// with three cycles, two cycles and one cycle.
func count(t *testing.T, f Poly, except ...int64) [3]int {
	var n [3]int
	for _, p := range primes(10000) {
		if slices.Contains(except, p) {
			continue
		}
		c := Frobenius(f, p)
		n[3-len(c)]++
		if p < 1000 { // the cycles are the residue degrees
			var degs []int
			for _, h := range Factorize(f, p) {
				degs = append(degs, h.H.Deg())
			}
			if !slices.Equal(degs, c) {
				t.Errorf("%v at %d: cycles %v, degrees %v", f, p, c, degs)
			}
		}
	}
	return n
}

func TestCounts(t *testing.T) {
	if n := count(t, cubics[0], 2, 3); n != [3]int{200, 616, 411} {
		t.Errorf("x^3 - 2: got %v", n)
	}
	if n := count(t, cubics[4], 23); n != [3]int{193, 627, 408} {
		t.Errorf("x^3 - x - 1: got %v", n)
	}
}

// TestSplitPrimes checks the lists of primes that split completely.
func TestSplitPrimes(t *testing.T) {
	for _, c := range []struct {
		f      Poly
		except []int64
		want   []int64
	}{
		{cubics[0], []int64{2, 3}, []int64{31, 43, 109, 127, 157, 223, 229, 277, 283, 307}},
		{cubics[5], []int64{2, 503}, []int64{59, 73, 79, 97}},
		{cubics[4], []int64{23}, []int64{59, 101, 167, 173, 211}},
	} {
		var got []int64
		for _, p := range primes(1000) {
			if len(got) == len(c.want) {
				break
			}
			if !slices.Contains(c.except, p) && len(Frobenius(c.f, p)) == 3 {
				got = append(got, p)
			}
		}
		if !slices.Equal(got, c.want) {
			t.Errorf("%v: got %v", c.f, got)
		}
	}
	var three, two []int64
	for _, p := range primes(32) {
		switch {
		case p == 23:
		case len(Frobenius(cubics[4], p)) == 1:
			three = append(three, p)
		default:
			two = append(two, p)
		}
	}
	if !slices.Equal(three, []int64{2, 3, 13, 29, 31}) || !slices.Equal(two, []int64{5, 7, 11, 17, 19}) {
		t.Errorf("x^3 - x - 1: got %v and %v", three, two)
	}
}

// TestOpening counts the solutions of the two congruences of the first
// section.
func TestOpening(t *testing.T) {
	for _, p := range primes(2000) {
		if p == 2 || p == 5 {
			continue
		}
		split := len(Factorize(Poly{5, 0, 1}, p)) == 2
		if split != slices.Contains([]int64{1, 3, 7, 9}, p%20) {
			t.Errorf("x^2 = -5 modulo %d", p)
		}
	}
	want := map[int64]int{5: 1, 7: 0, 11: 1, 13: 0, 17: 1, 19: 0, 23: 1, 29: 1, 31: 3, 37: 0, 41: 1, 43: 3}
	for p, n := range want {
		roots := 0
		for x := range p {
			if (x*x*x-2)%p == 0 {
				roots++
			}
		}
		if roots != n {
			t.Errorf("x^3 = 2 modulo %d: got %d solutions", p, roots)
		}
	}
}

// TestIntersective checks that (x^2-13)(x^2-17)(x^2-221) and
// (x^2+x+1)(x^3-2) have a root modulo every p < 1000.
func TestIntersective(t *testing.T) {
	for _, p := range primes(1000) {
		a, b := false, false
		for x := range p {
			s := x * x
			a = a || (s-13)%p == 0 || (s-17)%p == 0 || (s-221)%p == 0
			b = b || (s+x+1)%p == 0 || (s*x-2)%p == 0
		}
		if !a || !b {
			t.Errorf("no root modulo %d", p)
		}
	}
}

// TestEven checks that the index of r + s a + t c is even in Dedekind's
// field, for small r, s, t with s, t not both 0.
func TestEven(t *testing.T) {
	K := disc.New(-8, -2, -1)
	w, _ := K.IntegralBasis([]int64{2})
	add := func(x, y disc.Elem) disc.Elem {
		z := K.Mul(x, K.Powers()[0])
		for i := range z {
			z[i].Add(z[i], y[i])
		}
		return z
	}
	for s := range 4 {
		for u := range 4 {
			if s+u == 0 {
				continue
			}
			b := K.Mul(K.Powers()[0], K.Powers()[0])
			for range s {
				b = add(b, w[1])
			}
			for range u {
				b = add(b, w[2])
			}
			d := K.Discriminant([]disc.Elem{K.Powers()[0], b, K.Mul(b, b)}).Int64()
			if d%503 != 0 || (d/-503)%4 != 0 {
				t.Errorf("s = %d, t = %d: discriminant %d", s, u, d)
			}
		}
	}
}

// TestForm checks for p < 2000 that 2 is a cube modulo p and p = 1 modulo 3
// exactly when p = a^2 + 27 b^2.
func TestForm(t *testing.T) {
	for _, p := range primes(2000) {
		if p < 5 {
			continue
		}
		form := false
		for b := int64(1); 27*b*b < p; b++ {
			for a := int64(1); a*a+27*b*b <= p; a++ {
				form = form || a*a+27*b*b == p
			}
		}
		if form != (len(Frobenius(cubics[0], p)) == 3) {
			t.Errorf("a^2 + 27 b^2 at %d", p)
		}
	}
}

// TestComposite checks the order of 2 modulo 15 and of 7 modulo 20.
func TestComposite(t *testing.T) {
	z15 := Poly{1, -1, 0, 1, -1, 1, 0, -1, 1}
	z20 := Poly{1, 0, -1, 0, 1, 0, -1, 0, 1}
	for _, c := range []struct {
		f Poly
		p int64
	}{{z15, 2}, {z20, 7}} {
		if s := shape(Factorize(c.f, c.p)); !slices.Equal(s, [][2]int{{1, 4}, {1, 4}}) {
			t.Errorf("%v at %d: got %v", c.f, c.p, s)
		}
	}
}
