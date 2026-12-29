package conditions

import (
	"math/rand"
	"testing"
)

// random returns a random condition on the places 0, ..., places-1.
func random(r *rand.Rand, places int) Cond {
	var p Cond
	for i := 0; i < places; i++ {
		switch r.Intn(3) {
		case 1:
			p.Dom |= 1 << i
		case 2:
			p.Dom |= 1 << i
			p.Val |= 1 << i
		}
	}
	return p
}

func TestOrder(t *testing.T) {
	r := rand.New(rand.NewSource(9))
	for k := 0; k < 2000; k++ {
		p, q := random(r, 6), random(r, 6)
		if !p.Extends(p) {
			t.Fatalf("%v is not below itself", p)
		}
		if !p.Extends(Cond{}) {
			t.Fatalf("%v is not below the empty condition", p)
		}
		m, ok := Meet(p, q)
		if ok != Compatible(p, q) {
			t.Fatalf("Meet and Compatible differ on %v, %v", p, q)
		}
		if ok && !(m.Extends(p) && m.Extends(q)) {
			t.Fatalf("the meet %v is not below %v and %v", m, p, q)
		}
		// Compatible means: some condition lies below both.
		some := !Extensions(Cond{}, 1<<6-1, func(s Cond) bool {
			return !(s.Extends(p) && s.Extends(q))
		})
		if some != ok {
			t.Fatalf("compatibility of %v, %v is wrong", p, q)
		}
		if p.Extends(q) && q.Extends(p) && p != q {
			t.Fatalf("the order is not antisymmetric at %v, %v", p, q)
		}
	}
}

func TestExtensionsCount(t *testing.T) {
	// Below p, the places of E outside p each have three choices.
	p := Set(map[int]int{0: 1, 3: 0})
	n := 0
	Extensions(p, 0b11111, func(Cond) bool { n++; return true })
	if n != 27 {
		t.Fatalf("got %d extensions, want 27", n)
	}
}

func TestDense(t *testing.T) {
	// The conditions defined at the place (b, n) = (0, 2) are dense.
	i := Place(0, 2, 4)
	decides := func(r Cond) bool { _, ok := r.Value(i); return ok }
	if !DenseBelow(Cond{}, 0xff, 0, decides) {
		t.Fatal("deciding a place is not dense")
	}
	// The conditions with value 1 at that place are not dense below the
	// condition with value 0 there.
	one := func(r Cond) bool { v, ok := r.Value(i); return ok && v == 1 }
	if DenseBelow(Set(map[int]int{i: 0}), 0xff, 0xff00, one) {
		t.Fatal("value 1 is dense below value 0")
	}
	// Row 0 differs from the old set A of even numbers at some column:
	// below each q there is a witness at a fresh column.
	differs := func(r Cond) bool {
		for n := 0; n < 8; n++ {
			if v, ok := r.Value(Place(0, n, 8)); ok && v != 1-n%2 {
				return true
			}
		}
		return false
	}
	if !DenseBelow(Set(map[int]int{0: 1, 1: 0}), 0b1111, 0b10000, differs) {
		t.Fatal("differing from an old set is not dense")
	}
	if DenseBelow(Set(map[int]int{0: 1, 1: 0}), 0b1111, 0, differs) {
		t.Fatal("the test without fresh places should fail")
	}
}

func TestCounting(t *testing.T) {
	r := rand.New(rand.NewSource(10))
	for k := 0; k < 300; k++ {
		n := 1 + r.Intn(3)
		// Grow a random antichain of conditions with n places.
		var cs []Cond
		for tries := 0; tries < 200; tries++ {
			q := random(r, 7)
			if q.Len() != n {
				continue
			}
			if _, ok := Fits(cs, []Cond{q}); ok {
				cs = append(cs, q)
			}
		}
		if !IsAntichain(cs) {
			t.Fatal("not an antichain")
		}
		m, sum := Count(cs)
		once, twice := Covered(cs)
		if twice != 0 || uint64(once) != sum || sum > 1<<m {
			t.Fatalf("counting fails: m=%d sum=%d once=%d twice=%d", m, sum, once, twice)
		}
		if len(cs) > 1<<n {
			t.Fatalf("an antichain of %d conditions with %d places", len(cs), n)
		}
	}
}

func TestEight(t *testing.T) {
	// The eight functions on the places 0, 1, 2 form a maximal antichain:
	// each condition on six places is compatible with one of them.
	eight := WithEntries(3, 3)
	if len(eight) != 8 || !IsAntichain(eight) {
		t.Fatalf("got %d conditions", len(eight))
	}
	var all []Cond
	Extensions(Cond{}, 1<<6-1, func(q Cond) bool { all = append(all, q); return true })
	if q, ok := Fits(eight, all); ok {
		t.Fatalf("the condition %v fits as a ninth", q)
	}
}

func TestMaxAntichain(t *testing.T) {
	cases := []struct{ n, places, want int }{
		{1, 3, 2}, {2, 4, 4}, {2, 5, 4}, {3, 5, 8}, {3, 6, 8}, {4, 5, 16},
	}
	for _, c := range cases {
		if got := MaxAntichain(c.n, c.places); got != c.want {
			t.Errorf("MaxAntichain(%d, %d) = %d, want %d", c.n, c.places, got, c.want)
		}
	}
}
