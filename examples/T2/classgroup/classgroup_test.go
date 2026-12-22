package classgroup

import (
	"fmt"
	"math"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T2/ideals"
	"github.com/tamnd/math3-handbook/examples/T2/quadratic"
)

// The rings Z[cbrt 7], Z[cbrt 2], Z[zeta_7] and Z[zeta_11].
var (
	cbrt7 = ideals.Ring{F: []int64{-7, 0, 0, 1}}
	cbrt2 = ideals.Ring{F: []int64{-2, 0, 0, 1}}
	zeta7 = ideals.Ring{F: []int64{1, 1, 1, 1, 1, 1, 1}}
	zeta  = ideals.Ring{F: []int64{1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1}}
)

func squarefree(n int64) bool {
	n = max(n, -n)
	for p := int64(2); p*p <= n; p++ {
		if n%(p*p) == 0 {
			return false
		}
	}
	return n > 1
}

func discOf(d int64) int64 {
	if (d%4+4)%4 == 1 {
		return d
	}
	return 4 * d
}

func r2Of(d int64) int {
	if d < 0 {
		return 1
	}
	return 0
}

// The bounds of the chapter.
func TestBound(t *testing.T) {
	for _, c := range []struct {
		n, r2 int
		d     int64
		want  float64
	}{
		{2, 1, -20, 2.84705}, {2, 1, -23, 3.05312}, {2, 0, 40, 3.16228},
		{2, 1, -56, 4.76403}, {2, 1, -120, 6.97382}, {3, 1, -1323, 10.29147},
		{6, 3, -16807, 4.12953}, {2, 1, -7, 1.68434}, {2, 1, -24, 3.11879},
		{2, 1, -163, 8.12782}, {2, 1, -84, 5.83472}, {2, 1, -47, 4.36445},
		{3, 1, -108, 2.94042}, {2, 0, 328, 9.05539}, {10, 5, -2357947691, 58.96315},
		{2, 1, -584, 15.38461}, {2, 1, -104, 6.49227},
	} {
		if got := Bound(c.n, c.r2, c.d); math.Abs(got-c.want) > 1e-5 {
			t.Errorf("Bound(%d, %d, %d) = %.5f, want %.5f", c.n, c.r2, c.d, got, c.want)
		}
	}
}

// The seven fields of the section on class groups by hand.
func TestSevenFields(t *testing.T) {
	for _, c := range []struct {
		name    string
		r       ideals.Ring
		bound   float64
		size    int64
		norms   []int64
		factors []int64
	}{
		{"-5", ideals.Quadratic(-5), Bound(2, 1, -20), 3, []int64{2}, []int64{2}},
		{"-23", ideals.Quadratic(-23), Bound(2, 1, -23), 3, []int64{2, 2, 3, 3}, []int64{3}},
		{"10", ideals.Quadratic(10), Bound(2, 0, 40), 5, []int64{2, 3, 3}, []int64{2}},
		{"-14", ideals.Quadratic(-14), Bound(2, 1, -56), 3, []int64{2, 3, 3}, []int64{4}},
		{"-30", ideals.Quadratic(-30), Bound(2, 1, -120), 3, []int64{2, 3, 5}, []int64{2, 2}},
		{"cbrt7", cbrt7, Bound(3, 1, -1323), 2, []int64{2, 3, 4, 5, 7}, []int64{3}},
		{"zeta7", zeta7, Bound(6, 3, -16807), 1, nil, nil},
		{"cbrt2", cbrt2, Bound(3, 1, -108), 1, []int64{2}, nil},
	} {
		ps, rel, free, factors := Group(c.r, c.bound, c.size)
		var norms []int64
		for _, p := range ps {
			norms = append(norms, p.Norm())
		}
		if !slices.Equal(norms, c.norms) || free != 0 || !slices.Equal(factors, c.factors) {
			t.Errorf("%s: norms %v, free %d, factors %v, want %v, 0, %v", c.name, norms, free, factors, c.norms, c.factors)
		}
		t.Logf("%s: %d primes, %d relations, factors %v", c.name, len(ps), len(rel), factors)
	}
	for d, h := range map[int64]int{-5: 2, -23: 3, 10: 2, -14: 4, -30: 4} {
		if got := len(Classes(d)); got != h {
			t.Errorf("Classes(%d) has %d elements, want %d", d, got, h)
		}
	}
}

// The relations of Q(cbrt 7): the norms 6, 8 and 15 of -1 + t, 1 + t, 2 + t,
// the factorizations, and no element of norm 2 or -2 with small coordinates.
func TestCbrt7(t *testing.T) {
	ps := Primes(cbrt7, Bound(3, 1, -1323))
	for _, c := range []struct {
		x    ideals.Elem
		norm int64
		e    []int64 // exponents of the primes of norm 2, 3, 4, 5, 7
	}{
		{ideals.Elem{-1, 1, 0}, 6, []int64{1, 1, 0, 0, 0}},
		{ideals.Elem{1, 1, 0}, 8, []int64{3, 0, 0, 0, 0}},
		{ideals.Elem{2, 1, 0}, 15, []int64{0, 1, 0, 1, 0}},
		{ideals.Elem{0, 1, 0}, 7, []int64{0, 0, 0, 0, 1}},
	} {
		a := cbrt7.New(c.x)
		e, ok := Factor(cbrt7, a, ps)
		if a.Norm() != c.norm || !ok || !slices.Equal(e, c.e) {
			t.Errorf("%v: norm %d, exponents %v, want %d, %v", c.x, a.Norm(), e, c.norm, c.e)
		}
	}
	elements(3, 6, func(x ideals.Elem) {
		if cbrt7.New(x).Norm() == 2 {
			t.Errorf("%v has norm 2", x)
		}
	})
}

// The class numbers of all Q(sqrt d) with |d| <= 200, by ideals, agree with
// the counts of reduced forms of Chapter 8, and the relation matrices give
// the same order.
func TestTable(t *testing.T) {
	count, sizes := map[int]int{}, map[int64]int{}
	groups := map[string][]int64{} // the fields of each group that is not cyclic
	for d := int64(-200); d <= 200; d++ {
		if !squarefree(d) && d != -1 {
			continue
		}
		h := len(Classes(d))
		if want := quadratic.ClassNumber(discOf(d)); h != want {
			t.Errorf("d = %d: %d classes, reduced forms give %d", d, h, want)
		}
		// Search larger elements until the relations give the order h.
		size, free, prod := int64(2), 0, 0
		var factors []int64
		for ; size <= 32; size *= 2 {
			_, _, free, factors = Group(ideals.Quadratic(d), Bound(2, r2Of(d), discOf(d)), size)
			prod = 1
			for _, f := range factors {
				prod *= int(f)
			}
			if free == 0 && prod == h {
				break
			}
		}
		if free != 0 || prod != h {
			t.Errorf("d = %d: relation matrix gives free %d and order %d, want %d", d, free, prod, h)
		}
		sizes[size]++
		if len(factors) > 1 {
			groups[fmt.Sprint(factors)] = append(groups[fmt.Sprint(factors)], d)
		}
		if d < 0 {
			count[h]++
		}
	}
	t.Logf("fields by the size of the search: %v", sizes)
	t.Logf("groups that are not cyclic: %v", groups)
	want := map[int]int{1: 9, 2: 14, 3: 6, 4: 27, 5: 6, 6: 10, 7: 2, 8: 21, 9: 1, 10: 9, 11: 1, 12: 7, 13: 1, 14: 4, 16: 3, 20: 1}
	for h, n := range want {
		if count[h] != n {
			t.Errorf("%d imaginary fields with h = %d, want %d", count[h], h, n)
		}
	}
}

// The largest class number for fundamental -1000 < D < 0 is 36, at -959,
// with ideals and with reduced forms.
func TestGrowth(t *testing.T) {
	best, at, fields := 0, int64(0), 0
	for D := int64(-3); D > -1000; D-- {
		if !quadratic.Fundamental(D) {
			continue
		}
		fields++
		d := D
		if D%4 == 0 {
			d = D / 4
		}
		h := len(Classes(d))
		if h != quadratic.ClassNumber(D) {
			t.Errorf("D = %d: %d classes, reduced forms give %d", D, h, quadratic.ClassNumber(D))
		}
		if h > best {
			best, at = h, D
		}
	}
	if fields != 305 || best != 36 || at != -959 {
		t.Errorf("%d fields, largest h = %d at %d, want 305, 36, -959", fields, best, at)
	}
}

// Q(sqrt 82): the prime over 3 has order 4.
func TestSqrt82(t *testing.T) {
	r := ideals.Quadratic(82)
	e := Unit(82)
	if math.Abs(e-9-math.Sqrt(82)) > 1e-9 {
		t.Errorf("unit %v, want 9 + sqrt 82", e)
	}
	p := r.New(ideals.Elem{3, 0}, ideals.Elem{1, 1})
	q := r.New(ideals.Elem{1})
	for k := 1; k <= 4; k++ {
		q = r.Prod(q, p)
		if Principal(r, q, e) != (k == 4) {
			t.Errorf("p^%d principal: %v", k, !(k == 4))
		}
	}
	if !q.Equal(r.New(ideals.Elem{1, 1})) {
		t.Errorf("p^4 = %v, want (1 + sqrt 82)", q)
	}
}

// The prime over 2 in Q(sqrt(1 - 2^(m+2))) has order m, when 2^(m+2) - 1 is
// squarefree (Nagell).
func TestNagell(t *testing.T) {
	for m := 1; m <= 20; m++ {
		D := int64(1)<<(m+2) - 1
		if !squarefree(D) {
			continue
		}
		r := ideals.Quadratic(-D) // w = (1 + sqrt(-D))/2 has norm 2^m
		p := r.New(ideals.Elem{2, 0}, ideals.Elem{0, 1})
		q, order := p, 1
		for !Principal(r, q, 0) {
			q = r.Prod(q, p)
			order++
		}
		if order != m {
			t.Errorf("m = %d: order %d", m, order)
		}
	}
}

// x^2 + d = y^3: the theorem against a search, for squarefree 1 < d <= 200.
func TestCubes(t *testing.T) {
	for d := int64(2); d <= 200; d++ {
		if !squarefree(d) {
			continue
		}
		sol, complete := Cubes(d)
		found := Search(d, 100000)
		for _, s := range sol {
			if !slices.Contains(found, s) {
				t.Errorf("d = %d: %v is not a solution", d, s)
			}
		}
		if complete && !slices.Equal(sol, found) {
			t.Errorf("d = %d: theorem gives %v, search %v", d, sol, found)
		}
	}
	for d, want := range map[int64][][2]int64{
		13: {{70, 17}}, 74: {{985, 99}}, 146: {{2723, 195}}, 2: {{5, 3}},
		26: {{1, 3}, {207, 35}}, 5: nil, 14: nil,
	} {
		if got := Search(d, 100000); !slices.Equal(got, want) {
			t.Errorf("Search(%d) = %v, want %v", d, got, want)
		}
	}
	if _, complete := Cubes(26); complete {
		t.Errorf("d = 26 is reported complete, but 3 divides h = 6")
	}
	if _, complete := Cubes(74); !complete {
		t.Errorf("d = 74 is not reported complete")
	}
}

// Q(zeta_11): 1 + z + z^3 has norm 23.
func TestZeta11(t *testing.T) {
	if n := zeta.New(ideals.Elem{1, 1, 0, 1, 0, 0, 0, 0, 0, 0}).Norm(); n != 23 {
		t.Errorf("norm %d, want 23", n)
	}
}

// Cohen and Lenstra: the shares of the fundamental -30000 < D < 0 whose class
// number is divisible by 3, 5 and 7.
func TestShares(t *testing.T) {
	fields, by := 0, map[int]int{}
	for D := int64(-3); D > -30000; D-- {
		if !quadratic.Fundamental(D) {
			continue
		}
		fields++
		h := quadratic.ClassNumber(D)
		for _, p := range []int{3, 5, 7} {
			if h%p == 0 {
				by[p]++
			}
		}
	}
	if fields != 9125 || by[3] != 3290 || by[5] != 1942 || by[7] != 1236 {
		t.Errorf("%d fields, %v", fields, by)
	}
}
