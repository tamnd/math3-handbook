package lattices

import (
	"math/bits"
	"testing"
)

func table(t *testing.T, p *Poset) *Table {
	t.Helper()
	tb, ok := p.Tables()
	if !ok {
		t.Fatal("not a lattice")
	}
	return tb
}

func TestCountLattices(t *testing.T) {
	all := []int{1, 1, 1, 2, 5, 15, 53, 222}
	mod := []int{1, 1, 1, 2, 4, 8, 16, 34}
	dis := []int{1, 1, 1, 2, 3, 5, 8, 15}
	for n := 1; n <= 8; n++ {
		a, m, d := CountLattices(n)
		if a != all[n-1] || m != mod[n-1] || d != dis[n-1] {
			t.Errorf("n = %d: %d lattices, %d modular, %d distributive", n, a, m, d)
		}
	}
}

func TestPentagonInD8(t *testing.T) {
	g := D8()
	subs := Subgroups(g)
	normal := 0
	for _, h := range subs {
		if IsNormal(g, h) {
			normal++
		}
	}
	if len(subs) != 10 || normal != 6 {
		t.Fatalf("D8: %d subgroups, %d normal", len(subs), normal)
	}
	r, s := Perm{1, 2, 3, 0}, Perm{0, 3, 2, 1}
	rs := r.Then(s)
	one, all := SubgroupOf(g), SubgroupOf(g, r, s)
	hs, hsr2, hrs := SubgroupOf(g, s), SubgroupOf(g, s, r.Then(r)), SubgroupOf(g, rs)
	if bits.OnesCount(hsr2) != 4 || hs&^hsr2 != 0 || hs == hsr2 {
		t.Fatal("<s> is not below <s, r^2>")
	}
	// The join of two subgroups is the least subgroup that contains both.
	join := func(a, b uint) uint {
		best := all
		for _, h := range subs {
			if (a|b)&^h == 0 && bits.OnesCount(h) < bits.OnesCount(best) {
				best = h
			}
		}
		return best
	}
	if join(hs, hrs) != all || join(hsr2, hrs) != all || hsr2&hrs != one || hs&hrs != one {
		t.Fatal("1, <s>, <s, r^2>, <rs>, D8 do not form a pentagon")
	}
	p := SubsetPoset(subs)
	if table(t, p).IsModular() || table(t, p).FindN5() == nil {
		t.Fatal("the subgroups of D8 form a modular lattice")
	}
	var ns []uint
	for _, h := range subs {
		if IsNormal(g, h) {
			ns = append(ns, h)
		}
	}
	nt := table(t, SubsetPoset(ns))
	if !nt.IsModular() || nt.IsDistributive() || nt.FindN5() != nil || nt.FindM3() == nil {
		t.Fatal("the normal subgroups of D8: want modular and not distributive, with M3 and no N5")
	}
}

func TestDiamonds(t *testing.T) {
	v := table(t, SubsetPoset(Subgroups(V4())))
	if v.N != 5 || v.FindM3() == nil || v.IsDistributive() || !v.IsModular() {
		t.Fatal("the subgroups of the Klein four-group do not form M3")
	}
	s3 := table(t, SubsetPoset(Subgroups(S3())))
	if s3.N != 6 || !s3.IsModular() || s3.IsDistributive() {
		t.Fatal("Sub(S3): want 6 subgroups, modular, not distributive")
	}
	_, pp := PartitionPoset(4)
	if table(t, pp).IsModular() || table(t, pp).FindN5() == nil {
		t.Fatal("the partitions of 4 points form a modular lattice")
	}
	sub := func(sp []uint64) []uint {
		out := make([]uint, len(sp))
		for i, x := range sp {
			out[i] = uint(x)
		}
		return out
	}
	f2 := table(t, SubsetPoset(sub(Subspaces(2))))
	if f2.N != 5 || f2.FindM3() == nil {
		t.Fatal("the subspaces of F_2^2 do not form M3")
	}
	sp := Subspaces(3)
	dims := make([]int, 4)
	for _, s := range sp {
		dims[bits.Len(uint(bits.OnesCount64(s)))-1]++
	}
	if len(sp) != 16 || dims[0] != 1 || dims[1] != 7 || dims[2] != 7 || dims[3] != 1 {
		t.Fatalf("subspaces of F_2^3: %d, by dimension %v", len(sp), dims)
	}
	f3 := table(t, SubsetPoset(sub(sp)))
	if !f3.IsModular() || f3.IsDistributive() {
		t.Fatal("the subspaces of F_2^3: want modular and not distributive")
	}
	if f3.FindM3() == nil {
		t.Fatal("the subspaces of F_2^3: no copy of M3")
	}
	// h[x] is the length of a longest chain from the zero subspace up to x, found from the order alone.
	h := make([]int, f3.N)
	for changed := true; changed; {
		changed = false
		for x := range f3.N {
			for y := range f3.N {
				if y != x && f3.leq(y, x) && h[y]+1 > h[x] {
					h[x], changed = h[y]+1, true
				}
			}
		}
	}
	for x := range f3.N {
		if dim := bits.Len(uint(bits.OnesCount64(sp[x]))) - 1; h[x] != dim {
			t.Fatalf("the subspace %b has height %d and dimension %d", sp[x], h[x], dim)
		}
		for y := range f3.N {
			if h[x]+h[y] != h[f3.Join[x][y]]+h[f3.Meet[x][y]] {
				t.Fatalf("the height formula fails for %b and %b", sp[x], sp[y])
			}
		}
	}
}

func TestPrimeFilters60(t *testing.T) {
	ds, p := Divisors(60)
	tb := table(t, p)
	if !tb.IsDistributive() {
		t.Fatal("the divisors of 60 do not form a distributive lattice")
	}
	var ji []int
	for _, j := range tb.JoinIrreducibles() {
		ji = append(ji, ds[j])
	}
	pf := tb.PrimeFilters()
	if len(ji) != 4 || len(pf) != 4 {
		t.Fatalf("join-irreducibles %v, %d prime filters", ji, len(pf))
	}
	// Each prime filter is the set of multiples of a join-irreducible element.
	for _, j := range ji {
		var up uint
		for i, d := range ds {
			if d%j == 0 {
				up |= 1 << i
			}
		}
		found := false
		for _, f := range pf {
			found = found || f == up
		}
		if !found {
			t.Fatalf("the multiples of %d are not a prime filter", j)
		}
	}
	r := Represent(tb, pf)
	for a := range tb.N {
		for b := range tb.N {
			if r[tb.Join[a][b]] != r[a]|r[b] || r[tb.Meet[a][b]] != r[a]&r[b] || (a != b && r[a] == r[b]) {
				t.Fatal("the representation of the divisors of 60 fails")
			}
		}
	}
}

func TestMonotone(t *testing.T) {
	dedekind := []int{2, 3, 6, 20, 168}
	free := []int{0, 1, 4, 18, 166}
	for n := range 5 {
		if got := len(MonotoneFunctions(n)); got != dedekind[n] {
			t.Errorf("monotone functions of %d variables: %d", n, got)
		}
		if got := len(FreeDistributive(n)); got != free[n] {
			t.Errorf("free distributive lattice on %d generators: %d", n, got)
		}
	}
	// The 18 elements of FD(3) by the number of points where they take the value 1.
	ranks := make([]int, 8)
	for _, f := range FreeDistributive(3) {
		ranks[bits.OnesCount64(f)]++
	}
	want := []int{0, 1, 3, 3, 4, 3, 3, 1}
	for k := range 8 {
		if ranks[k] != want[k] {
			t.Fatalf("FD(3) by number of true points: %v", ranks)
		}
	}
	x, y, z := Projection(3, 0), Projection(3, 1), Projection(3, 2)
	median := (x & y) | (y & z) | (z & x)
	if bits.OnesCount64(median) != 4 || median != (x|y)&(y|z)&(z|x) {
		t.Fatal("the median")
	}
}
