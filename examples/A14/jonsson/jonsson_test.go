package jonsson

import (
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A14/algebra"
	"github.com/tamnd/math3-handbook/examples/A14/free"
)

func lattice(t *testing.T, n int, up map[int][]int) *algebra.Algebra {
	t.Helper()
	a, err := FromCovers(n, up)
	if err != nil {
		t.Fatal(err)
	}
	return a
}

// N5 with 0, a, b, c, 1 as 0, 1, 2, 3, 4: 0 < a < b < 1 and 0 < c < 1.
func n5(t *testing.T) *algebra.Algebra {
	return lattice(t, 5, map[int][]int{0: {1, 3}, 1: {2}, 2: {4}, 3: {4}})
}

// Mk is the lattice with 0, k atoms 1, ..., k and the top k + 1.
func mk(t *testing.T, k int) *algebra.Algebra {
	up := map[int][]int{}
	for i := 1; i <= k; i++ {
		up[0] = append(up[0], i)
		up[i] = []int{k + 1}
	}
	return lattice(t, k+2, up)
}

func chain(t *testing.T, n int) *algebra.Algebra {
	up := map[int][]int{}
	for i := range n - 1 {
		up[i] = []int{i + 1}
	}
	return lattice(t, n, up)
}

func sizes(as []*algebra.Algebra) []int {
	var s []int
	for _, a := range as {
		s = append(s, a.N)
	}
	slices.Sort(s)
	return s
}

// ex:jns-n5 and fig:jns-hs: HS(N5) has six members up to isomorphism, the chains with 1 to 4 elements, 2 x 2 and
// N5, and the subdirectly irreducible ones are 2 and N5.
func TestN5(t *testing.T) {
	a := n5(t)
	hs := HS(a)
	if got := sizes(hs); !slices.Equal(got, []int{1, 2, 3, 4, 4, 5}) {
		t.Fatalf("sizes of HS(N5) = %v", got)
	}
	square := lattice(t, 4, map[int][]int{0: {1, 2}, 1: {3}, 2: {3}})
	for _, want := range []*algebra.Algebra{chain(t, 1), chain(t, 2), chain(t, 3), chain(t, 4), square, a} {
		if !slices.ContainsFunc(hs, func(b *algebra.Algebra) bool { return Isomorphic(b, want) }) {
			t.Errorf("HS(N5) misses a lattice with %d elements", want.N)
		}
	}
	si := SubdirectlyIrreducible(a)
	if len(si) != 2 || !Isomorphic(si[0], chain(t, 2)) && !Isomorphic(si[1], chain(t, 2)) {
		t.Fatalf("SI members of HS(N5): sizes %v", sizes(si))
	}
	if !slices.ContainsFunc(si, func(b *algebra.Algebra) bool { return Isomorphic(b, a) }) {
		t.Error("N5 is not marked subdirectly irreducible")
	}
}

// ex:jns-n5 for M3 and exr:jns-m4: the subdirectly irreducible members are 2 and M3 for M3, and 2, M3 and M4 for
// M4.
func TestMk(t *testing.T) {
	for k, want := range map[int][]*algebra.Algebra{3: {chain(t, 2), mk(t, 3)}, 4: {chain(t, 2), mk(t, 3), mk(t, 4)}} {
		si := SubdirectlyIrreducible(mk(t, k))
		if len(si) != len(want) {
			t.Fatalf("M%d: %d SI members, sizes %v", k, len(si), sizes(si))
		}
		for _, w := range want {
			if !slices.ContainsFunc(si, func(b *algebra.Algebra) bool { return Isomorphic(b, w) }) {
				t.Errorf("M%d: misses an SI member with %d elements", k, w.N)
			}
		}
	}
	if !mk(t, 4).IsSimple() {
		t.Error("M4 is not simple")
	}
}

// exr:jns-m3-n5-identity: x ∧ (y ∨ z) ≈ (x ∧ (y ∨ (x ∧ z))) ∨ (x ∧ (z ∨ (x ∧ y))) holds at all 125 triples of N5
// and fails in M3 at the three atoms.
func TestIdentity(t *testing.T) {
	join := func(p, q *free.Term) *free.Term { return free.F(0, p, q) }
	meet := func(p, q *free.Term) *free.Term { return free.F(1, p, q) }
	x, y, z := free.X(0), free.X(1), free.X(2)
	lhs := meet(x, join(y, z))
	rhs := join(meet(x, join(y, meet(x, z))), meet(x, join(z, meet(x, y))))
	if ok, bad := Holds(n5(t), lhs, rhs, 3); !ok {
		t.Fatalf("fails in N5 at %v", bad)
	}
	ok, bad := Holds(mk(t, 3), lhs, rhs, 3)
	if ok || !slices.Equal(bad, []int{1, 2, 3}) {
		t.Fatalf("M3: ok = %v, first failure %v", ok, bad)
	}
}

// sec:jns-primal: the order {(0, 0), (0, 1), (1, 1)} is a sublattice of 2^2 other than the diagonal and 2^2, so the
// lattice 2 is not primal. The pairs (a, b) are coded 2a + b. The sublattices that contain (0, 0) and (1, 1) and
// have two or more elements are the diagonal, the order, the reverse order and 2^2.
func TestTwoSquare(t *testing.T) {
	two := chain(t, 2)
	pair := func(i int) func(p, q int) int {
		return func(p, q int) int {
			return value(2, two.Ops[i], []int{p / 2, q / 2})*2 + value(2, two.Ops[i], []int{p % 2, q % 2})
		}
	}
	sq := &algebra.Algebra{N: 4, Ops: []algebra.Op{algebra.Binary(4, pair(0)), algebra.Binary(4, pair(1))}}
	var got [][]int
	for _, s := range Subuniverses(sq) {
		if len(s) > 1 && slices.Contains(s, 0) && slices.Contains(s, 3) {
			got = append(got, s)
		}
	}
	want := [][]int{{0, 3}, {0, 1, 3}, {0, 2, 3}, {0, 1, 2, 3}}
	if !slices.EqualFunc(got, want, slices.Equal[[]int]) {
		t.Fatalf("sublattices of 2^2 through (0, 0) and (1, 1): %v", got)
	}
}

// exr:jns-majority-count: up to isomorphism there are 10 lattices with at most five elements, and 8 of them are
// distributive. A distributive one has exactly 1 majority term operation, M3 has 5 and N5 has 64. The median and the
// dual median differ at exactly 6 triples of M3 and of N5, and at none of a distributive lattice. The terms of the
// solution take the values that it states.
func TestMajorityCount(t *testing.T) {
	m3, n := mk(t, 3), n5(t)
	lattices, distributive := 0, 0
	for size := 1; size <= 5; size++ {
		for _, tab := range algebra.Lattices(size) {
			lattices++
			a := algebra.Lattice(tab)
			k := a.N
			join := func(x, y int) int { return a.Ops[0].Table[x*k+y] }
			meet := func(x, y int) int { return a.Ops[1].Table[x*k+y] }
			dist, differ := true, 0
			for x := range k {
				for y := range k {
					for z := range k {
						if meet(x, join(y, z)) != join(meet(x, y), meet(x, z)) {
							dist = false
						}
						med := join(join(meet(x, y), meet(y, z)), meet(z, x))
						dual := meet(meet(join(x, y), join(y, z)), join(z, x))
						if med != dual {
							differ++
						}
					}
				}
			}
			majority := 0
			for _, f := range free.Free(a, 3) {
				ok := true
				for x := range k {
					for y := range k {
						if f[(x*k+x)*k+y] != x || f[(x*k+y)*k+x] != x || f[(y*k+x)*k+x] != x {
							ok = false
						}
					}
				}
				if ok {
					majority++
				}
			}
			var wantMaj, wantDiffer int
			switch {
			case dist:
				distributive++
				wantMaj, wantDiffer = 1, 0
			case Isomorphic(a, m3):
				wantMaj, wantDiffer = 5, 6
			case Isomorphic(a, n):
				wantMaj, wantDiffer = 64, 6
			default:
				t.Errorf("a lattice with %d elements is not distributive, M3 or N5", k)
				continue
			}
			if majority != wantMaj || differ != wantDiffer {
				t.Errorf("lattice with %d elements: %d majority term operations, median and dual differ at %d triples",
					k, majority, differ)
			}
		}
	}
	if lattices != 10 || distributive != 8 {
		t.Fatalf("%d lattices with at most five elements, %d distributive", lattices, distributive)
	}

	join := func(p, q *free.Term) *free.Term { return free.F(0, p, q) }
	meet := func(p, q *free.Term) *free.Term { return free.F(1, p, q) }
	x, y, z := free.X(0), free.X(1), free.X(2)
	med := join(join(meet(x, y), meet(y, z)), meet(z, x))
	dual := meet(meet(join(x, y), join(y, z)), join(z, x))
	// N5 with 0, a, b, c, 1 as 0, 1, 2, 3, 4: g is b = 2 at (b, c, a) and a = 1 at the other orderings of a, b, c.
	g := join(med, meet(meet(x, dual), join(y, meet(x, z))))
	for _, p := range [][]int{{1, 2, 3}, {1, 3, 2}, {2, 1, 3}, {2, 3, 1}, {3, 1, 2}, {3, 2, 1}} {
		want := 1
		if slices.Equal(p, []int{2, 3, 1}) {
			want = 2
		}
		if got := free.Eval(n, g, p); got != want {
			t.Errorf("N5: g%v = %d, want %d", p, got, want)
		}
	}
	// M3 with the atoms 1, 2, 3: the five terms of the solution give 0, 4, 1, 2, 3 at (1, 2, 3).
	for i, f := range []*free.Term{med, dual, join(med, meet(x, dual)), join(med, meet(y, dual)), join(med, meet(z, dual))} {
		if got, want := free.Eval(m3, f, []int{1, 2, 3}), []int{0, 4, 1, 2, 3}[i]; got != want {
			t.Errorf("M3: term %d gives %d at the atoms, want %d", i, got, want)
		}
	}
}
