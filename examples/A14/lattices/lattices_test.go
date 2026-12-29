package lattices

import (
	"math/bits"
	"testing"
)

func TestDivisors60(t *testing.T) {
	ds, p := Divisors(60)
	if len(ds) != 12 || !p.IsLattice() {
		t.Fatalf("divisors of 60: %d elements, lattice %v", len(ds), p.IsLattice())
	}
	at := map[int]int{}
	for i, d := range ds {
		at[d] = i
	}
	j, _ := p.Join(at[12], at[20])
	m, _ := p.Meet(at[12], at[20])
	if ds[j] != 60 || ds[m] != 4 {
		t.Fatalf("12 join 20 = %d, 12 meet 20 = %d", ds[j], ds[m])
	}
}

func TestPartitions(t *testing.T) {
	counts := []int{1, 1, 2, 5, 15, 52}
	for n, want := range counts {
		if got := len(Partitions(n)); got != want {
			t.Errorf("partitions of %d points: %d, want %d", n, got, want)
		}
	}
	ps, p := PartitionPoset(4)
	if !p.IsLattice() {
		t.Fatal("the partitions of 4 points do not form a lattice")
	}
	for a := range ps {
		for b := range ps {
			j, _ := p.Join(a, b)
			m, _ := p.Meet(a, b)
			if !same(ps[j], JoinPartitions(ps[a], ps[b])) || !same(ps[m], MeetPartitions(ps[a], ps[b])) {
				t.Fatalf("join or meet of %v and %v", ps[a], ps[b])
			}
		}
	}
	// The worked example: {1,2}{3}{4} join {1}{2,3}{4} is {1,2,3}{4}, and {1,2}{3,4} join {1,3}{2,4} is one block.
	if got := JoinPartitions([]int{0, 0, 1, 2}, []int{0, 1, 1, 2}); !same(got, []int{0, 0, 0, 1}) {
		t.Errorf("first join: %v", got)
	}
	if got := JoinPartitions([]int{0, 0, 1, 1}, []int{0, 1, 0, 1}); !same(got, []int{0, 0, 0, 0}) {
		t.Errorf("second join: %v", got)
	}
}

func same(a, b []int) bool {
	for i := range a {
		if a[i] != b[i] {
			return false
		}
	}
	return len(a) == len(b)
}

func TestSubgroups(t *testing.T) {
	s3 := S3()
	if len(s3) != 6 || len(Subgroups(s3)) != 6 {
		t.Fatalf("S3: %d elements, %d subgroups", len(s3), len(Subgroups(s3)))
	}
	if !SubsetPoset(Subgroups(s3)).IsLattice() {
		t.Error("the subgroups of S3 do not form a lattice")
	}
	d8 := D8()
	subs := Subgroups(d8)
	normal := 0
	for _, h := range subs {
		if IsNormal(d8, h) {
			normal++
		}
	}
	if len(d8) != 8 || len(subs) != 10 || normal != 6 {
		t.Fatalf("D8: %d elements, %d subgroups, %d normal", len(d8), len(subs), normal)
	}
	// The union of two subgroups of order 2 of S3 is not a subgroup, and their join is S3.
	var two []uint
	for _, h := range Subgroups(s3) {
		if bits.OnesCount(h) == 2 {
			two = append(two, h)
		}
	}
	u := two[0] | two[1]
	for _, h := range Subgroups(s3) {
		if h == u {
			t.Error("the union of two subgroups of order 2 is a subgroup")
		}
	}
}

func TestClosureSystems(t *testing.T) {
	want := []int{1, 2, 7, 61, 2480}
	for n, w := range want {
		systems := ClosureSystems(n)
		if len(systems) != w {
			t.Errorf("closure systems on %d points: %d, want %d", n, len(systems), w)
		}
		if n > 3 {
			continue
		}
		for _, fam := range systems {
			c := OperatorOf(n, fam)
			if !IsClosureOperator(n, c) || Fixed(n, c) != fam {
				t.Fatalf("n = %d, family %b: the operator or its fixed sets are wrong", n, fam)
			}
		}
	}
	// Each closure operator on 2 points comes from one closure system: test all 4^4 maps.
	ops := 0
	for code := 0; code < 256; code++ {
		c := make([]uint, 4)
		for x := range c {
			c[x] = uint(code >> (2 * x) & 3)
		}
		if IsClosureOperator(2, c) {
			ops++
			if !IsClosureSystem(2, Fixed(2, c)) {
				t.Fatal("the fixed sets of a closure operator are not a closure system")
			}
		}
	}
	if ops != 7 {
		t.Errorf("closure operators on 2 points: %d, want 7", ops)
	}
}

// The lattice of the worked example: 0 < a, b < d < 1, with a and b incomparable.
func fiveLattice(t *testing.T) *Poset {
	up := [][]int{{0, 1, 2, 3, 4}, {1, 3, 4}, {2, 3, 4}, {3, 4}, {4}}
	p, err := New(5, func(i, j int) bool {
		for _, k := range up[i] {
			if k == j {
				return true
			}
		}
		return false
	})
	if err != nil {
		t.Fatal(err)
	}
	return p
}

func TestFixedPoints(t *testing.T) {
	p := fiveLattice(t)
	if !p.IsLattice() {
		t.Fatal("the five elements do not form a lattice")
	}
	f := []int{0, 1, 2, 4, 4} // 0, a, b fixed; d -> 1; 1 fixed
	if !p.IsMonotone(f) {
		t.Fatal("f is not monotone")
	}
	fix := FixedPoints(f)
	if !same(fix, []int{0, 1, 2, 4}) {
		t.Fatalf("fixed points %v", fix)
	}
	if j, _ := p.Join(1, 2); j != 3 {
		t.Fatalf("a join b = %d in L", j)
	}
	q := sub(p, fix)
	if j, _ := q.Join(1, 2); fix[j] != 4 {
		t.Fatalf("a join b in Fix f is %d", fix[j])
	}
	if x, chain := p.LeastFixedPoint(f); x != 0 || len(chain) != 1 {
		t.Fatalf("least fixed point %d", x)
	}
	if x, ok := p.TarskiLeast(f); !ok || x != 0 {
		t.Fatalf("Tarski's formula gives %d", x)
	}
	g := []int{3, 3, 3, 3, 4} // a map with the least fixed point d, reached in two steps from 0
	if x, chain := p.LeastFixedPoint(g); x != 3 || len(chain) != 2 || !p.IsMonotone(g) {
		t.Fatalf("g: %d %v", x, chain)
	}
	if x, _ := p.TarskiLeast(g); x != 3 {
		t.Fatalf("g: Tarski's formula gives %d", x)
	}
}

func sub(p *Poset, keep []int) *Poset {
	q, _ := New(len(keep), func(i, j int) bool { return p.Leq[keep[i]][keep[j]] })
	return q
}

func TestEvenIteration(t *testing.T) {
	chain := EvenIteration(12)
	last := chain[len(chain)-1]
	if last != 0b010101010101 || len(chain) != 7 {
		t.Fatalf("iteration ends at %b after %d sets", last, len(chain))
	}
	if chain[1] != 1 || chain[2] != 0b101 {
		t.Fatalf("first sets %b, %b", chain[1], chain[2])
	}
}

func TestCuts(t *testing.T) {
	// The nonempty proper subsets of {1, 2, 3} under inclusion.
	sets := []uint{1, 2, 4, 3, 5, 6}
	cuts := SubsetPoset(sets).Cuts()
	if len(cuts) != 8 {
		t.Fatalf("completion of the six subsets: %d cuts", len(cuts))
	}
	for n := 2; n <= 6; n++ {
		if got := len(Antichain(n).Cuts()); got != n+2 {
			t.Errorf("antichain of %d: %d cuts", n, got)
		}
	}
	if len(Antichain(1).Cuts()) != 1 || len(Antichain(0).Cuts()) != 1 {
		t.Error("antichains with 0 or 1 elements")
	}
	// A lattice is its own completion: the divisors of 60 have 12 cuts.
	_, d := Divisors(60)
	if got := len(d.Cuts()); got != 12 {
		t.Errorf("divisors of 60: %d cuts", got)
	}
}

func TestCountClosureOperators(t *testing.T) {
	want := []int{1, 2, 7, 61}
	for n, w := range want {
		if got := CountClosureOperators(n); got != w {
			t.Errorf("closure operators on %d points: got %d, want %d", n, got, w)
		}
		if got := len(ClosureSystems(n)); got != w {
			t.Errorf("closure systems on %d points: got %d, want %d", n, got, w)
		}
	}
}
