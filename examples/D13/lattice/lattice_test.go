package lattice

import (
	"testing"
)

// small returns all lattices with at most n elements.
func small(n int) []*Lattice {
	var out []*Lattice
	for k := 1; k <= n; k++ {
		out = append(out, All(k)...)
	}
	return out
}

func TestCounts(t *testing.T) {
	want := []int{1, 1, 1, 2, 5, 15, 53}
	for n := 1; n <= 7; n++ {
		if got := len(All(n)); got != want[n-1] {
			t.Errorf("lattices with %d elements: got %d, want %d", n, got, want[n-1])
		}
	}
}

func TestFive(t *testing.T) {
	ls := All(5)
	dist, n5, m3 := 0, 0, 0
	for _, l := range ls {
		if l.IsDistributive() {
			dist++
		}
		if _, _, _, ok := l.FindN5(); ok {
			n5++
		}
		if _, _, _, ok := l.FindM3(); ok {
			m3++
		}
	}
	if dist != 3 || n5 != 1 || m3 != 1 {
		t.Errorf("five elements: %d distributive, %d with N5, %d with M3", dist, n5, m3)
	}
}

func TestCriteria(t *testing.T) {
	for _, l := range small(7) {
		_, _, _, n5 := l.FindN5()
		_, _, _, m3 := l.FindM3()
		if l.IsModular() != !n5 {
			t.Errorf("N5 criterion fails on a lattice with %d elements", l.N)
		}
		if l.IsDistributive() != (!n5 && !m3) {
			t.Errorf("N5 and M3 criterion fails on a lattice with %d elements", l.N)
		}
		if l.IsDistributive() != l.Dual().IsDistributive() {
			t.Errorf("the two distributive laws differ on a lattice with %d elements", l.N)
		}
	}
}

func TestSemimodular(t *testing.T) {
	for _, l := range small(7) {
		rho, graded := l.Rank()
		ineq := graded
		for x := 0; graded && x < l.N; x++ {
			for y := range l.N {
				if rho[x]+rho[y] < rho[l.Join(x, y)]+rho[l.Meet(x, y)] {
					ineq = false
				}
			}
		}
		if l.IsSemimodular() != ineq {
			t.Errorf("semimodular %v, graded with the rank inequality %v", l.IsSemimodular(), ineq)
		}
		// the weak form: if x and y cover x ∧ y, then x ∨ y covers x and y
		weak := true
		for x := range l.N {
			for y := range l.N {
				m, j := l.Meet(x, y), l.Join(x, y)
				if x != y && l.Covers(m, x) && l.Covers(m, y) && !(l.Covers(x, j) && l.Covers(y, j)) {
					weak = false
				}
			}
		}
		if weak != l.IsSemimodular() {
			t.Errorf("the two forms of the cover condition differ")
		}
		if l.IsModular() != (l.IsSemimodular() && l.Dual().IsSemimodular()) {
			t.Errorf("modular is not the same as semimodular on both sides")
		}
		if l.IsModular() {
			for x := range l.N {
				for y := range l.N {
					if rho[x]+rho[y] != rho[l.Join(x, y)]+rho[l.Meet(x, y)] {
						t.Errorf("the rank of a modular lattice is not a valuation")
					}
				}
			}
		}
	}
}

func TestComplements(t *testing.T) {
	for _, l := range small(7) {
		if l.IsModular() && l.IsComplemented() != l.IsAtomistic() {
			t.Errorf("a modular lattice with %d elements: complemented %v, atomistic %v", l.N, l.IsComplemented(),
				l.IsAtomistic())
		}
		if l.IsDistributive() && l.IsComplemented() {
			if 1<<uint(len(l.Atoms())) != l.N {
				t.Errorf("a complemented distributive lattice with %d elements is not Boolean", l.N)
			}
		}
		if l.IsDistributive() {
			for x := range l.N {
				if len(l.Complements(x)) > 1 {
					t.Errorf("an element of a distributive lattice has two complements")
				}
			}
		}
		// an atomistic semimodular lattice has relative complements
		if l.IsAtomistic() && l.IsSemimodular() {
			for u := range l.N {
				for v := range l.N {
					for z := range l.N {
						if !l.Leq[u][z] || !l.Leq[z][v] {
							continue
						}
						found := false
						for w := range l.N {
							if l.Meet(z, w) == u && l.Join(z, w) == v {
								found = true
							}
						}
						if !found {
							t.Errorf("no relative complement")
						}
					}
				}
			}
		}
	}
	// N5 is complemented, not atomistic, and b has two complements
	for _, l := range All(5) {
		if a, b, c, ok := l.FindN5(); ok {
			if !l.IsComplemented() || l.IsAtomistic() || len(l.Complements(b)) != 2 || len(l.Complements(a)) != 1 ||
				len(l.Complements(c)) != 1 {
				t.Errorf("the complements of N5 are wrong")
			}
		}
	}
}

func TestDecompositions(t *testing.T) {
	for _, l := range small(7) {
		if !l.IsModular() {
			continue
		}
		for x := range l.N {
			ds := l.Decompositions(x)
			size := -1
			for _, s := range ds {
				c := 0
				for ; s > 0; s &= s - 1 {
					c++
				}
				if size >= 0 && c != size {
					t.Errorf("two decompositions of different sizes in a modular lattice")
				}
				size = c
			}
			if l.IsDistributive() && len(ds) != 1 {
				t.Errorf("an element of a distributive lattice has %d decompositions", len(ds))
			}
		}
	}
}

func TestDilworth(t *testing.T) {
	for _, l := range small(7) {
		if !l.IsModular() {
			continue
		}
		j, m := len(l.JoinIrreducible()), len(l.MeetIrreducible())
		if j != m || l.IncidenceRank() != j+1 {
			t.Errorf("modular lattice: |J| = %d, |M| = %d, rank %d", j, m, l.IncidenceRank())
		}
		// the full theorem: as many elements cover k elements as are covered by k elements
		for k := 0; k < l.N; k++ {
			up, down := 0, 0
			for x := range l.N {
				a, b := 0, 0
				for y := range l.N {
					if l.Covers(y, x) {
						a++
					}
					if l.Covers(x, y) {
						b++
					}
				}
				if a == k {
					up++
				}
				if b == k {
					down++
				}
			}
			if up != down {
				t.Errorf("Dilworth fails for k = %d", k)
			}
		}
	}
}

func TestIdentities(t *testing.T) {
	for _, l := range small(7) {
		cancel, median := true, true
		for x := range l.N {
			for y := range l.N {
				for a := range l.N {
					if x != y && l.Meet(x, a) == l.Meet(y, a) && l.Join(x, a) == l.Join(y, a) {
						cancel = false
					}
					lhs := l.Join(l.Join(l.Meet(x, y), l.Meet(y, a)), l.Meet(a, x))
					rhs := l.Meet(l.Meet(l.Join(x, y), l.Join(y, a)), l.Join(a, x))
					if lhs != rhs {
						median = false
					}
				}
			}
		}
		if cancel != l.IsDistributive() || median != l.IsDistributive() {
			t.Errorf("cancellation %v, median %v, distributive %v", cancel, median, l.IsDistributive())
		}
	}
}

func TestExamples(t *testing.T) {
	d, div := Divisors(12)
	if d.N != 6 || !d.IsDistributive() || div[d.Join(1, 2)] != 6 {
		t.Errorf("the divisors of 12 are wrong")
	}
	for n := 1; n <= 120; n++ {
		if l, _ := Divisors(n); !l.IsDistributive() {
			t.Errorf("the divisors of %d are not distributive", n)
		}
	}
	p3, _ := Partitions(3)
	if p3.N != 5 || !p3.IsModular() || p3.IsDistributive() {
		t.Errorf("Π_3 is not M3")
	}
	for n := 4; n <= 5; n++ {
		p, _ := Partitions(n)
		if !p.IsSemimodular() || p.IsModular() {
			t.Errorf("Π_%d: semimodular %v, modular %v", n, p.IsSemimodular(), p.IsModular())
		}
	}
	p4, ps := Partitions(4)
	if p4.N != 15 {
		t.Errorf("Π_4 has %d elements", p4.N)
	}
	// 12|34 and 13|24 have rank 2, meet of rank 0 and join of rank 3
	find := func(want []int) int {
		for i, p := range ps {
			ok := true
			for a := range 4 {
				for b := range 4 {
					if (p[a] == p[b]) != (want[a] == want[b]) {
						ok = false
					}
				}
			}
			if ok {
				return i
			}
		}
		return -1
	}
	x, y := find([]int{0, 0, 1, 1}), find([]int{0, 1, 0, 1})
	rho, _ := p4.Rank()
	if rho[x] != 2 || rho[y] != 2 || rho[p4.Meet(x, y)] != 0 || rho[p4.Join(x, y)] != 3 {
		t.Errorf("the ranks in Π_4 are wrong")
	}
	s2, _ := Subspaces(2)
	if s2.N != 5 || !s2.IsModular() || s2.IsDistributive() {
		t.Errorf("the subspaces of F_2^2 are not M3")
	}
	s3, subs := Subspaces(3)
	if s3.N != 16 || !s3.IsModular() || s3.IsDistributive() || !s3.IsComplemented() {
		t.Errorf("the subspaces of F_2^3 are wrong")
	}
	// the transposition: a = the plane {000, 100, 010, 110}, b = the line {000, 001}
	var a, b int
	for i, s := range subs {
		if s == 1|1<<1|1<<2|1<<3 {
			a = i
		}
		if s == 1|1<<4 {
			b = i
		}
	}
	if s3.Meet(a, b) != s3.Bottom() || s3.Join(a, b) != s3.Top() {
		t.Errorf("a and b are not complements")
	}
	n1, n2 := 0, 0
	for z := range s3.N {
		if s3.Leq[z][a] {
			n1++
			if s3.Meet(s3.Join(z, b), a) != z {
				t.Errorf("the transposition does not return")
			}
		}
		if s3.Leq[b][z] {
			n2++
		}
	}
	if n1 != 5 || n2 != 5 {
		t.Errorf("the intervals have %d and %d elements", n1, n2)
	}
	// two chains of F_2^3 generate a distributive sublattice
	chains := maximalChains(s3)
	for _, c := range chains {
		for _, e := range chains {
			g := s3.Generated(append(append([]int{}, c...), e...)...)
			if !distributiveOn(s3, g) {
				t.Errorf("two chains generate a sublattice that is not distributive")
			}
		}
	}
}

func maximalChains(l *Lattice) [][]int {
	var out [][]int
	var walk func(c []int)
	walk = func(c []int) {
		x := c[len(c)-1]
		if x == l.Top() {
			out = append(out, append([]int(nil), c...))
			return
		}
		for y := range l.N {
			if l.Covers(x, y) {
				walk(append(c, y))
			}
		}
	}
	walk([]int{l.Bottom()})
	return out
}

func distributiveOn(l *Lattice, s []int) bool {
	for _, x := range s {
		for _, y := range s {
			for _, z := range s {
				if l.Meet(x, l.Join(y, z)) != l.Join(l.Meet(x, y), l.Meet(x, z)) {
					return false
				}
			}
		}
	}
	return true
}

func TestTwoChainsSmall(t *testing.T) {
	for _, l := range small(7) {
		if !l.IsModular() {
			continue
		}
		chains := maximalChains(l)
		for _, c := range chains {
			for _, e := range chains {
				if !distributiveOn(l, l.Generated(append(append([]int{}, c...), e...)...)) {
					t.Errorf("two chains of a modular lattice generate a sublattice that is not distributive")
				}
			}
		}
	}
}

func TestFree(t *testing.T) {
	l, _, gens := UpSets()
	if l.N != 20 || !l.IsDistributive() {
		t.Errorf("the up-sets of the cube: %d elements", l.N)
	}
	if g := l.Generated(gens[0], gens[1], gens[2]); len(g) != 18 {
		t.Errorf("three generators give %d elements, want 18", len(g))
	}
}

// TestFreeModular checks that three pairs in the product of the up-sets of the
// cube with M_3 generate 28 pairs.
func TestFreeModular(t *testing.T) {
	l, _, gens := UpSets()
	m, err := FromRelation(5, func(x, y int) bool { return x == 0 || y == 4 })
	if err != nil {
		t.Fatal(err)
	}
	type pair struct{ a, b int }
	list := []pair{{gens[0], 1}, {gens[1], 2}, {gens[2], 3}}
	in := map[pair]bool{list[0]: true, list[1]: true, list[2]: true}
	for i := 0; i < len(list); i++ {
		for k := range i {
			p, q := list[i], list[k]
			for _, v := range []pair{{l.Join(p.a, q.a), m.Join(p.b, q.b)}, {l.Meet(p.a, q.a), m.Meet(p.b, q.b)}} {
				if !in[v] {
					in[v] = true
					list = append(list, v)
				}
			}
		}
	}
	if len(list) != 28 {
		t.Errorf("three pairs generate %d pairs, want 28", len(list))
	}
}

func TestClosureSystems(t *testing.T) {
	// families of subsets of {0, 1, 2} that hold the whole set and are closed under intersection
	count := 0
	for fam := 0; fam < 1<<8; fam++ {
		if fam>>7&1 == 0 {
			continue
		}
		ok := true
		for a := range 8 {
			for b := range 8 {
				if fam>>uint(a)&1 == 1 && fam>>uint(b)&1 == 1 && fam>>uint(a&b)&1 == 0 {
					ok = false
				}
			}
		}
		if ok {
			count++
		}
	}
	if count != 61 {
		t.Errorf("closure systems on a 3-set: got %d, want 61", count)
	}
}

func TestConvex(t *testing.T) {
	for n := 1; n <= 6; n++ {
		// the convex sets of 0, ..., n-1: the empty set and the intervals [i, j]
		type iv struct{ i, j int }
		sets := []iv{{0, -1}}
		for i := range n {
			for j := i; j < n; j++ {
				sets = append(sets, iv{i, j})
			}
		}
		sub := func(a, b iv) bool { return a.j < a.i || b.i <= a.i && a.j <= b.j }
		l, err := FromRelation(len(sets), func(x, y int) bool { return x != y && sub(sets[x], sets[y]) })
		if err != nil || l.N != n*(n+1)/2+1 {
			t.Fatalf("convex sets of %d points", n)
		}
		if !l.IsAtomistic() || !l.Dual().IsSemimodular() || (n >= 3) == l.IsSemimodular() || (n >= 3) == l.IsComplemented() {
			t.Errorf("convex sets of %d points: semimodular %v, dual semimodular %v, complemented %v", n,
				l.IsSemimodular(), l.Dual().IsSemimodular(), l.IsComplemented())
		}
	}
}

func TestAffinePlane(t *testing.T) {
	// the flats of the plane F_2^2: the empty set, 4 points, 6 lines and the plane
	var flats []uint
	flats = append(flats, 0)
	for p := range 4 {
		flats = append(flats, 1<<uint(p))
	}
	for p := range 4 {
		for q := p + 1; q < 4; q++ {
			flats = append(flats, 1<<uint(p)|1<<uint(q))
		}
	}
	flats = append(flats, 15)
	l, err := FromRelation(len(flats), func(x, y int) bool { return x != y && flats[x]&^flats[y] == 0 })
	if err != nil || l.N != 12 || !l.IsSemimodular() || l.IsModular() {
		t.Errorf("the flats of the affine plane over F_2 are wrong")
	}
}
