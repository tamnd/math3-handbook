package sheaf

import (
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G1/finitetop"
)

// span is the space {a, b, c} = {0, 1, 2} with the open sets ∅, {a}, {b},
// {a, b} and the whole space.
var span = finitetop.Space{N: 3, U: []uint32{0b001, 0b010, 0b111}}

// sierpinski is the space {0, 1} with the open sets ∅, {1} and {0, 1}.
var sierpinski = finitetop.Space{N: 2, U: []uint32{0b11, 0b10}}

// discrete2 is the discrete space on two points.
var discrete2 = finitetop.Space{N: 2, U: []uint32{0b01, 0b10}}

func components(s finitetop.Space, u uint32) int {
	parent := make([]int, s.N)
	for x := range parent {
		parent[x] = x
	}
	var find func(x int) int
	find = func(x int) int {
		for parent[x] != x {
			x = parent[x]
		}
		return x
	}
	for x := 0; x < s.N; x++ {
		for y := 0; y < s.N; y++ {
			if u>>x&1 == 1 && u>>y&1 == 1 && s.U[x]&s.U[y] != 0 {
				parent[find(x)] = find(y)
			}
		}
	}
	k := 0
	for x := 0; x < s.N; x++ {
		if u>>x&1 == 1 && find(x) == x {
			k++
		}
	}
	return k
}

func TestSpan(t *testing.T) {
	p := OpenSubsets(span)
	if err := p.Check(); err != nil {
		t.Fatal(err)
	}
	if len(p.Opens) != 5 {
		t.Fatalf("%d open sets, want 5", len(p.Opens))
	}
	morphisms, covers := 0, 0
	for _, u := range p.Opens {
		for _, v := range p.Opens {
			if v&^u == 0 {
				morphisms++
			}
		}
		p.Covers(u, func([]uint32) bool { covers++; return true })
	}
	if morphisms != 14 || covers != 32 {
		t.Errorf("Open(X) has %d morphisms and %d covers, want 14 and 32", morphisms, covers)
	}
	want := map[uint32]int{0b000: 1, 0b001: 2, 0b010: 2, 0b011: 4, 0b111: 5}
	for u, n := range want {
		if p.Size[p.Index(u)] != n {
			t.Errorf("|F(%b)| = %d, want %d", u, p.Size[p.Index(u)], n)
		}
	}
	if ok, why := p.IsSheaf(); !ok {
		t.Errorf("open subsets: %s", why)
	}
	c := Constant(span, 2)
	if ok, _ := c.IsSheaf(); ok {
		t.Error("the constant presheaf on the span space is a sheaf")
	}
	if n := len(c.Families([]uint32{0b001, 0b010})); n != 4 {
		t.Errorf("%d compatible families on {a}, {b}, want 4", n)
	}
	q, _ := c.Sheafify()
	if q.Size[q.Index(0b011)] != 4 || q.Size[q.Index(0b111)] != 2 {
		t.Errorf("sheafification has %d and %d sections, want 4 and 2", q.Size[q.Index(0b011)], q.Size[q.Index(0b111)])
	}
}

func TestDiscreteTwo(t *testing.T) {
	c := Constant(discrete2, 2)
	if ok, why := c.IsSheaf(); ok || why == "" {
		t.Fatal("the constant presheaf on two points is a sheaf")
	}
	q, unit := c.Sheafify()
	if q.Size[q.Index(0b11)] != 4 {
		t.Errorf("%d global sections, want 4", q.Size[q.Index(0b11)])
	}
	if ok, why := q.IsSheaf(); !ok {
		t.Error(why)
	}
	u := unit[c.Index(0b11)]
	if len(u) != 2 || u[0] == u[1] {
		t.Errorf("unit on global sections %v, want two values", u)
	}
	// F(X) = {0, 1} with F({0}) = F({1}) = a point fails locality.
	f := New(discrete2, func(u uint32) int {
		if u == 0b11 {
			return 2
		}
		return 1
	}, func(u, v uint32, x int) int {
		if u == v {
			return x
		}
		return 0
	})
	if ok, why := f.IsSheaf(); ok || why[:8] != "locality" {
		t.Errorf("locality: %v %q", ok, why)
	}
}

func TestSierpinski(t *testing.T) {
	presheaves, sheaves := 0, 0
	EachPresheaf(sierpinski, 2, func(p *Presheaf) bool {
		presheaves++
		ok, _ := p.IsSheaf()
		if ok {
			sheaves++
		}
		if ok != (p.Size[p.Index(0)] == 1) {
			t.Errorf("sizes %v: sheaf %v", p.Size, ok)
		}
		return true
	})
	if presheaves != 36 || sheaves != 8 {
		t.Errorf("%d presheaves and %d sheaves, want 36 and 8", presheaves, sheaves)
	}
}

func TestSpanCount(t *testing.T) {
	presheaves, sheaves := 0, 0
	EachPresheaf(span, 2, func(p *Presheaf) bool {
		presheaves++
		if ok, _ := p.IsSheaf(); ok {
			sheaves++
		}
		return true
	})
	if presheaves != 904 || sheaves != 26 {
		t.Errorf("%d presheaves and %d sheaves, want 904 and 26", presheaves, sheaves)
	}
}

// modPresheaf has F(u) = {0, ..., k(u)-1} with k(u) the product of m[x] over
// the points of u, and the restriction maps x ↦ x mod k(v).
func modPresheaf(s finitetop.Space, m []int) *Presheaf {
	k := func(u uint32) int {
		n := 1
		for x := 0; x < s.N; x++ {
			if u>>x&1 == 1 {
				n *= m[x]
			}
		}
		return n
	}
	return New(s, k, func(u, v uint32, x int) int { return x % k(v) })
}

func TestAllTopologies(t *testing.T) {
	if n := finitetop.Count(3); n != 29 {
		t.Fatalf("%d topologies on 3 points, want 29", n)
	}
	rng := rand.New(rand.NewSource(12))
	constantSheaves := 0
	finitetop.Each(3, func(s finitetop.Space) bool {
		for _, p := range []*Presheaf{OpenSubsets(s), Constant(s, 2), modPresheaf(s, []int{1 + rng.Intn(3), 1 + rng.Intn(3), 1 + rng.Intn(3)})} {
			if err := p.Check(); err != nil {
				t.Fatal(err)
			}
			q, unit := p.Sheafify()
			if err := q.Check(); err != nil {
				t.Fatal(err)
			}
			if ok, why := q.IsSheaf(); !ok {
				t.Fatalf("sheafification of %v: %s", s.U, why)
			}
			for x := 0; x < s.N; x++ { // the stalks do not change
				if q.Stalk(x) != p.Stalk(x) {
					t.Errorf("stalk at %d: %d, want %d", x, q.Stalk(x), p.Stalk(x))
				}
			}
			ok, _ := p.IsSheaf()
			for i := range p.Opens { // the unit is a bijection exactly for a sheaf
				seen := map[int]bool{}
				for _, y := range unit[i] {
					seen[y] = true
				}
				bij := len(seen) == p.Size[i] && p.Size[i] == q.Size[i]
				if ok && !bij {
					t.Errorf("unit of a sheaf on %v is not a bijection", s.U)
				}
			}
			if ok { // a section of a sheaf is given by its germs
				for _, u := range p.Opens {
					seen := map[string]bool{}
					for a := 0; a < p.Size[p.Index(u)]; a++ {
						g := make([]int, s.N)
						for x := range g {
							g[x] = -1
							if u>>x&1 == 1 {
								g[x] = p.Germ(u, x, a)
							}
						}
						if seen[key(g)] {
							t.Errorf("two sections over %b with equal germs", u)
						}
						seen[key(g)] = true
					}
				}
			}
		}
		if ok, _ := OpenSubsets(s).IsSheaf(); !ok {
			t.Errorf("open subsets on %v is not a sheaf", s.U)
		}
		c := Constant(s, 2)
		ok, _ := c.IsSheaf()
		connected := true
		q, _ := c.Sheafify()
		for i, u := range c.Opens {
			k := components(s, u)
			if u != 0 && k != 1 {
				connected = false
			}
			if q.Size[i] != 1<<k {
				t.Errorf("locally constant functions on %b: %d, want 2^%d", u, q.Size[i], k)
			}
		}
		if ok != connected {
			t.Errorf("constant presheaf on %v: sheaf %v, connected %v", s.U, ok, connected)
		}
		if ok {
			constantSheaves++
		}
		return true
	})
	if constantSheaves != 16 {
		t.Errorf("the constant presheaf is a sheaf on %d topologies, want 16", constantSheaves)
	}
}
