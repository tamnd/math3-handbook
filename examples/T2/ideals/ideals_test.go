package ideals

import (
	"math/rand"
	"slices"
	"testing"
)

var (
	z5  = Quadratic(-5)
	z26 = Quadratic(-26)
	z23 = Quadratic(-23)
	c2  = Ring{[]int64{-2, 0, 0, 1}} // Z[cbrt 2]
)

func check(t *testing.T, name string, got, want Ideal) {
	t.Helper()
	if !got.Equal(want) {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

func power(r Ring, a Ideal, k int) Ideal {
	p := r.New(r.unit(0))
	for range k {
		p = r.Prod(p, a)
	}
	return p
}

func randomIdeal(r Ring, rnd *rand.Rand) Ideal {
	for {
		var gens []Elem
		for range 2 {
			g := make(Elem, r.N())
			for i := range g {
				g[i] = rnd.Int63n(13) - 6
			}
			gens = append(gens, g)
		}
		if slices.ContainsFunc(gens[0], func(v int64) bool { return v != 0 }) {
			return r.New(gens...)
		}
	}
}

func TestLaws(t *testing.T) {
	rnd := rand.New(rand.NewSource(3))
	rings := []Ring{z5, z26, z23, c2}
	for k := range 200 {
		r := rings[k%len(rings)]
		a, b := randomIdeal(r, rnd), randomIdeal(r, rnd)
		ab, sum, meet := r.Prod(a, b), r.Sum(a, b), r.Meet(a, b)
		if ab.Norm() != a.Norm()*b.Norm() {
			t.Fatalf("N(%v %v) = %d", a, b, ab.Norm())
		}
		check(t, "(a + b)(a meet b)", r.Prod(sum, meet), ab)
		check(t, "ab : b", r.Quo(ab, b), a)
		check(t, "a : b", r.Prod(r.Quo(a, b), sum), a)
		if m := a.Norm(); !a.Has(append(Elem{m}, make(Elem, r.N()-1)...)) {
			t.Errorf("the norm %d is not in %v", m, a)
		}
	}
}

func TestRoot26(t *testing.T) {
	q := z26.New(Elem{3, 0}, Elem{1, 1})
	check(t, "q", q, Ideal{{3, 0}, {1, 1}})
	check(t, "q^2", power(z26, q, 2), Ideal{{9, 0}, {1, 1}})
	check(t, "q^3", power(z26, q, 3), z26.New(Elem{1, 1}))
	check(t, "q q'", z26.Prod(q, z26.Conj(q)), z26.New(Elem{3, 0}))
	for k := 1; k <= 3; k++ {
		if _, ok := z26.Generator(power(z26, q, k)); ok != (k == 3) {
			t.Errorf("q^%d principal: %v", k, ok)
		}
	}
	reps, _ := z26.Classes(5)
	var norms []int64
	for _, a := range reps {
		norms = append(norms, a.Norm())
	}
	if !slices.Equal(norms, []int64{1, 2, 3, 3, 5, 5}) {
		t.Errorf("norms of the first ideals of the classes: %v", norms)
	}
	two := z26.New(Elem{2, 0}, Elem{0, 1})
	five := z26.New(Elem{5, 0}, Elem{2, 1})
	check(t, "(2 + sqrt -26)", z26.Prod(z26.Prod(two, z26.Conj(q)), five), z26.New(Elem{2, 1}))
	for k := 1; k <= 6; k++ {
		if _, ok := z26.Generator(power(z26, five, k)); ok != (k == 6) {
			t.Errorf("(5, 2 + sqrt -26)^%d principal: %v", k, ok)
		}
	}
	if g := z26.Mul(Elem{109, 12}, Elem{109, -12}); !slices.Equal(g, Elem{15625, 0}) {
		t.Errorf("(109 + 12 sqrt -26)(109 - 12 sqrt -26) = %v", g)
	}
	if reps, _ = Quadratic(-13).Classes(4); len(reps) != 2 {
		t.Errorf("%d classes for d = -13", len(reps))
	}
}

func TestRoot5(t *testing.T) {
	p2 := z5.New(Elem{2, 0}, Elem{1, 1})
	p3 := z5.New(Elem{3, 0}, Elem{1, 1})
	check(t, "p2 p3", z5.Prod(p2, p3), z5.New(Elem{1, 1}))
	check(t, "p2 meet p3", z5.Meet(p2, p3), z5.New(Elem{1, 1}))
	check(t, "p2", z5.New(Elem{6, 0}, Elem{3, 1}), p2)
	check(t, "(2 + sqrt -5)", z5.New(Elem{2, 1}), Ideal{{9, 0}, {2, 1}})
	six := z5.OfNorm(6)
	if len(six) != 2 || !six[0].Equal(Ideal{{6, 0}, {1, 1}}) || !six[1].Equal(Ideal{{6, 0}, {5, 1}}) {
		t.Errorf("ideals of norm 6: %v", six)
	}
	p7 := z5.New(Elem{7, 0}, Elem{3, 1})
	for _, c := range []struct {
		a, b Ideal
		g    Elem
	}{
		{p3, z5.Conj(p3), Elem{3, 0}}, {p7, z5.Conj(p7), Elem{7, 0}},
		{p3, p7, Elem{1, -2}}, {z5.Conj(p3), z5.Conj(p7), Elem{1, 2}},
		{p3, z5.Conj(p7), Elem{4, 1}}, {z5.Conj(p3), p7, Elem{4, -1}},
		{p2, p7, Elem{3, 1}},
	} {
		check(t, "a product of two primes", z5.Prod(c.a, c.b), z5.New(c.g))
	}
	if _, count := z5.Classes(50); !slices.Equal(count, []int{36, 37}) {
		t.Errorf("ideals of norm at most 50 in the two classes: %v", count)
	}
}

func TestCubic(t *testing.T) {
	var count []int
	total := 0
	for m := int64(1); m <= 100; m++ {
		k := len(c2.OfNorm(m))
		count, total = append(count, k), total+k
	}
	if !slices.Equal(count[:10], []int{1, 1, 1, 1, 1, 1, 0, 1, 1, 1}) || total != 82 {
		t.Errorf("ideals of Z[cbrt 2]: %v, %d in all", count[:10], total)
	}
	half := 0
	for _, k := range count[:50] {
		half += k
	}
	if half != 43 {
		t.Errorf("ideals of Z[cbrt 2] with norm at most 50: %d", half)
	}
	check(t, "(1 + cbrt 2)^3", power(c2, c2.New(Elem{1, 1, 0}), 3), c2.New(Elem{3, 0, 0}))
	check(t, "norm 5", c2.OfNorm(5)[0], c2.New(Elem{5, 0, 0}, Elem{2, 1, 0}))
}

func TestRoot23(t *testing.T) {
	reps, count := z23.Classes(50)
	if len(reps) != 3 || !slices.Equal(count, []int{32, 33, 33}) {
		t.Errorf("classes %v with %v ideals", reps, count)
	}
	check(t, "the second class", reps[1], z23.New(Elem{2, 0}, Elem{0, 1}))
	check(t, "c^3", power(z23, reps[1], 3), z23.New(Elem{-2, 1})) // (-3 + sqrt -23)/2
	check(t, "c c'", z23.Prod(reps[1], reps[2]), z23.New(Elem{2, 0}))
}

func TestRoot14(t *testing.T) {
	r := Quadratic(-14)
	p := r.New(Elem{3, 0}, Elem{1, 1})
	for k := 1; k <= 4; k++ {
		if _, ok := r.Generator(power(r, p, k)); ok != (k == 4) {
			t.Errorf("p^%d principal: %v", k, ok)
		}
	}
	check(t, "p^4", power(r, p, 4), r.New(Elem{5, 2}))
}
