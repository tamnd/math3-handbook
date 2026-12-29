package ordercomplex

import (
	"math/bits"
	"math/rand"
	"sort"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D13/lattice"
)

// randomComplex returns the closure of a few random subsets of the vertices in mask.
func randomComplex(r *rand.Rand, mask uint64) Complex {
	var sets []uint64
	for range r.Intn(5) {
		sets = append(sets, r.Uint64()&mask)
	}
	return Closure(sets)
}

func count(c Complex) []int {
	f := make([]int, 8)
	for _, s := range c {
		f[bits.OnesCount64(s)]++
	}
	return f
}

func TestEulerRules(t *testing.T) {
	if e := Euler(Closure(nil)); e != -1 {
		t.Fatalf("Euler({0}) = %d, want -1", e)
	}
	r := rand.New(rand.NewSource(7))
	for range 2000 {
		c := randomComplex(r, 0x3f)
		d := randomComplex(r, 0x3f<<6)
		if Euler(Cone(c, 20)) != 0 {
			t.Fatal("a cone has Euler characteristic 0")
		}
		if Euler(Join(c, d)) != -Euler(c)*Euler(d) {
			t.Fatalf("join: %v %v", c, d)
		}
		e := randomComplex(r, 0x3f)
		if Euler(Union(c, e))+Euler(Intersection(c, e)) != Euler(c)+Euler(e) {
			t.Fatal("gluing")
		}
		// the face poset has the same Euler characteristic
		fp, _ := FacePoset(c)
		if Euler(OrderComplex(fp)) != Euler(c) {
			t.Fatalf("subdivision of %v", c)
		}
	}
}

func TestHall(t *testing.T) {
	for n := 1; n <= 6; n++ {
		posets := 0
		AllNatural(n, func(p *Poset) {
			posets++
			mu := Mobius(p)
			for s := range n {
				for u := range n {
					if p.Less[s][u] && Euler(OrderComplex(p.Sub(p.Open(s, u)))) != mu[s][u] {
						t.Fatalf("Hall fails for %v at %d, %d", p.Less, s, u)
					}
				}
			}
		})
		t.Logf("%d elements: %d posets checked", n, posets)
	}
}

func TestExamples(t *testing.T) {
	// the proper part of B_3 is a hexagon, of B_4 the subdivided boundary of a tetrahedron
	for _, k := range []int{3, 4} {
		b := NewPoset(1<<uint(k), func(x, y int) bool { return x != y && x&^y == 0 })
		var mid []int
		for z := 1; z < 1<<uint(k)-1; z++ {
			mid = append(mid, z)
		}
		c := OrderComplex(b.Sub(mid))
		t.Logf("B_%d: f = %v, Euler = %d", k, count(c), Euler(c))
		want := map[int][]int{3: {1, 6, 6, 0}, 4: {1, 14, 36, 24}}[k]
		for i, w := range want {
			if count(c)[i] != w {
				t.Fatalf("B_%d: f = %v", k, count(c))
			}
		}
	}
	// divisors of 12 strictly between 1 and 12
	d := NewPoset(4, func(x, y int) bool { v := []int{2, 3, 4, 6}; return v[y]%v[x] == 0 && x != y })
	if c := OrderComplex(d); Euler(c) != 0 || count(c)[2] != 3 {
		t.Fatalf("D_12: %v", count(c))
	}
	// proper nonzero subspaces of F_2^3
	l, _ := lattice.Subspaces(3)
	p := FromLattice(l)
	c := OrderComplex(p.Sub(p.Open(l.Bottom(), l.Top())))
	if f := count(c); f[1] != 14 || f[2] != 21 || f[3] != 0 || Euler(c) != -8 {
		t.Fatalf("subspaces: %v", f)
	}
}

func TestRemoval(t *testing.T) {
	for n := 1; n <= 6; n++ {
		dis := 0
		AllNatural(n, func(p *Poset) {
			all := uint64(1)<<uint(n) - 1
			e := Euler(OrderComplex(p))
			for x := range n {
				if p.Removable(x, all) {
					var rest []int
					for y := range n {
						if y != x {
							rest = append(rest, y)
						}
					}
					if Euler(OrderComplex(p.Sub(rest))) != e {
						t.Fatal("removing an element changed the Euler characteristic")
					}
				}
			}
			if _, ok := p.Dismantle(); ok {
				dis++
				if e != 0 {
					t.Fatal("a dismantlable poset has Euler characteristic 0")
				}
				if _, bad := p.FixedPointFree(); bad {
					t.Fatal("Rival: a dismantlable poset has the fixed point property")
				}
			}
		})
		t.Logf("%d elements: %d dismantlable natural posets", n, dis)
	}
	// the crown a, b < c, d with all four relations, and the four-crown with eight elements
	crown := NewPoset(4, func(x, y int) bool { return x < 2 && y >= 2 })
	if _, ok := crown.Dismantle(); ok {
		t.Fatal("the crown is not dismantlable")
	}
	if f, ok := crown.FixedPointFree(); !ok {
		t.Fatal("the crown has a map without a fixed point")
	} else {
		t.Logf("crown map %v", f)
	}
	// the fence a < b > c < d is dismantlable
	fence := NewPoset(4, func(x, y int) bool { return x == 0 && y == 1 || x == 2 && (y == 1 || y == 3) })
	if s, ok := fence.Dismantle(); !ok {
		t.Fatal("the fence is dismantlable")
	} else {
		t.Logf("fence steps %v", s)
	}
}

func boundary(k int) Complex {
	// all proper subsets of {0, ..., k-1}
	var sets []uint64
	for v := range k {
		sets = append(sets, (uint64(1)<<uint(k)-1)&^(1<<uint(v)))
	}
	return Closure(sets)
}

func TestShelling(t *testing.T) {
	// octahedron: vertices 0, 1 (top, bottom), 2, 3, 4, 5 around; opposite pairs 2-4 and 3-5
	var oct []uint64
	for _, a := range []int{0, 1} {
		for k := range 4 {
			oct = append(oct, 1<<uint(a)|1<<uint(2+k)|1<<uint(2+(k+1)%4))
		}
	}
	c := Closure(oct)
	// the order of the text: N12, N23, N34, N41, S12, S23, S34, S41
	sizes := []int{0, 1, 1, 2, 1, 2, 2, 3}
	if !IsShelling(oct) || Closing(oct) != 1 {
		t.Fatal("octahedron order of the text")
	}
	for j := range oct {
		if bits.OnesCount64(Restriction(oct, j)) != sizes[j] {
			t.Fatal("octahedron restriction", j)
		}
	}
	s, ok := FindShelling(c)
	if !ok || Closing(s) != 1 || Euler(c) != 1 {
		t.Fatal("octahedron")
	}
	if Euler(boundary(4)) != 1 || Euler(boundary(3)) != -1 {
		t.Fatal("boundary of a simplex")
	}
	two := Closure([]uint64{7, 7 << 3})
	if _, ok := FindShelling(two); ok {
		t.Fatal("two disjoint triangles are not shellable")
	}
	if Closing([]uint64{0}) != 1 {
		t.Fatal("the complex {0}")
	}
	// on random pure complexes: each found shelling gives Euler = (-1)^d closing, and the new faces of step j are
	// the faces between the restriction and F_j
	r := rand.New(rand.NewSource(3))
	for range 3000 {
		d := r.Intn(3)
		var sets []uint64
		for range 1 + r.Intn(5) {
			var f uint64
			for bits.OnesCount64(f) < d+1 {
				f |= 1 << uint(r.Intn(6))
			}
			sets = append(sets, f)
		}
		c := Closure(sets)
		s, ok := FindShelling(c)
		if !ok {
			continue
		}
		sign := 1 - 2*(d%2)
		if Euler(c) != sign*Closing(s) {
			t.Fatalf("shelling formula on %v", s)
		}
		old := map[uint64]bool{}
		for j, f := range s {
			rj := Restriction(s, j)
			for g := f; ; g = (g - 1) & f {
				if old[g] == (rj&^g == 0) {
					t.Fatal("new faces")
				}
				if g == 0 {
					break
				}
			}
			for g := f; ; g = (g - 1) & f {
				old[g] = true
				if g == 0 {
					break
				}
			}
		}
	}
}

// lexShellingCheck orders the maximal chains of l by their words, with ties broken in two ways, and checks that
// both orders are shellings of the proper part whose closing facets are the falling chains.
func lexShellingCheck(t *testing.T, p *Poset, bot, top int, lab Labelling) {
	cs := p.MaximalChains(bot, top)
	for _, rev := range []bool{false, true} {
		idx := make([]int, len(cs))
		for i := range idx {
			idx[i] = i
		}
		sort.SliceStable(idx, func(a, b int) bool {
			ua, ub := Word(cs[idx[a]], lab), Word(cs[idx[b]], lab)
			if lexLess(ua, ub) || lexLess(ub, ua) {
				return lexLess(ua, ub)
			}
			return rev && idx[a] > idx[b]
		})
		var fs []uint64
		fall := 0
		for _, i := range idx {
			var f uint64
			for _, z := range cs[i][1 : len(cs[i])-1] {
				f |= 1 << uint(z)
			}
			fs = append(fs, f)
			if Falling(Word(cs[i], lab)) {
				fall++
			}
		}
		if !IsShelling(fs) || Closing(fs) != fall {
			t.Fatalf("lexicographic shelling fails")
		}
	}
}

func TestLatticeLabels(t *testing.T) {
	checked := 0
	for n := 1; n <= 7; n++ {
		for _, l := range lattice.All(n) {
			if !l.IsSemimodular() || n == 1 {
				continue
			}
			p := FromLattice(l)
			lab := SemimodularLabels(l, IrrExtension(l))
			if !IsEL(p, lab) {
				t.Fatal("the labelling of a semimodular lattice is an EL-labelling")
			}
			rho, _ := l.Rank()
			mu := Mobius(p)
			sign := 1 - 2*(rho[l.Top()]%2)
			if mu[l.Bottom()][l.Top()] != sign*p.CountFalling(l.Bottom(), l.Top(), lab) {
				t.Fatal("mu and falling chains")
			}
			lexShellingCheck(t, p, l.Bottom(), l.Top(), lab)
			checkRanks(t, p, l.Bottom(), l.Top(), rho, lab)
			checked++
		}
	}
	t.Logf("%d semimodular lattices checked", checked)
}

func checkRanks(t *testing.T, p *Poset, bot, top int, rho []int, lab Labelling) {
	alpha, beta := p.RankSelected(bot, top, rho)
	des := map[uint64]int{}
	for _, c := range p.MaximalChains(bot, top) {
		des[Descents(Word(c, lab))]++
	}
	for s := range alpha {
		if beta[s] != des[s] {
			t.Fatalf("beta(%b) = %d, chains with this descent set %d", s, beta[s], des[s])
		}
		// beta(S) = (-1)^(|S|-1) mu of the rank-selected poset
		elems := []int{bot}
		for z := range p.N {
			if z != bot && z != top && s>>uint(rho[z])&1 == 1 {
				elems = append(elems, z)
			}
		}
		elems = append(elems, top)
		q := p.Sub(elems)
		m := Mobius(q)[0][len(elems)-1]
		if bits.OnesCount64(s)%2 == 0 {
			m = -m
		}
		if beta[s] != m {
			t.Fatal("beta and mu")
		}
	}
}

func TestPartitions(t *testing.T) {
	want := []int{1, 1, 2, 6, 24, 120}
	for n := 2; n <= 6; n++ {
		l, _ := lattice.Partitions(n)
		p := FromLattice(l)
		lab := SemimodularLabels(l, IrrExtension(l))
		if n <= 4 && !IsEL(p, lab) {
			t.Fatalf("Pi_%d", n)
		}
		if f := p.CountFalling(l.Bottom(), l.Top(), lab); f != want[n-1] {
			t.Fatalf("Pi_%d has %d falling chains", n, f)
		}
		if n == 4 {
			lexShellingCheck(t, p, l.Bottom(), l.Top(), lab)
		}
		if f := FallingPartitions(n); f != want[n-1] {
			t.Fatalf("FallingPartitions(%d) = %d", n, f)
		}
	}
	// B_3: beta = 1, 2, 2, 1
	l, _ := lattice.Divisors(30)
	p := FromLattice(l)
	rho, _ := l.Rank()
	_, beta := p.RankSelected(l.Bottom(), l.Top(), rho)
	if beta[0] != 1 || beta[2] != 2 || beta[4] != 2 || beta[6] != 1 {
		t.Fatalf("B_3: %v", beta)
	}
}

func TestProductOfChains(t *testing.T) {
	// the open interval of the product of chains with a and b elements
	for a := 2; a <= 4; a++ {
		for b := 2; b <= 4; b++ {
			p := Product(Chain(a), Chain(b))
			e := Euler(OrderComplex(p.Sub(p.Open(0, a*b-1))))
			want := 0
			if a == 2 && b == 2 {
				want = 1
			}
			if e != want {
				t.Fatalf("product %d x %d: %d", a, b, e)
			}
		}
	}
}
