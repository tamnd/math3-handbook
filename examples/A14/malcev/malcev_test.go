package malcev

import (
	"testing"

	"github.com/tamnd/math3-handbook/examples/A14/algebra"
	"github.com/tamnd/math3-handbook/examples/A14/free"
)

func lattice(n int, join, meet func(x, y int) int) *algebra.Algebra {
	return &algebra.Algebra{N: n, Ops: []algebra.Op{algebra.Binary(n, join), algebra.Binary(n, meet)}}
}

func chain(n int) *algebra.Algebra {
	return lattice(n, func(x, y int) int { return max(x, y) }, func(x, y int) int { return min(x, y) })
}

// TestChain3 checks the worked example: theta = {0,1}{2} and phi = {0}{1,2} do not permute in the chain 3, and
// (0, 2) lies in theta o phi but not in phi o theta.
func TestChain3(t *testing.T) {
	theta, phi := algebra.Partition{0, 0, 1}, algebra.Partition{0, 1, 1}
	a := chain(3)
	if got := len(a.Con()); got != 4 {
		t.Fatalf("Con 3 has %d members, want 4", got)
	}
	tp := Compose(FromPartition(theta), FromPartition(phi))
	pt := Compose(FromPartition(phi), FromPartition(theta))
	if !tp[0][2] || pt[0][2] || Permute(theta, phi) || IsCP(a) {
		t.Error("the two congruences of 3 should not permute")
	}
	if len(MalcevOps(chain(2))) != 0 || len(MalcevOps(a)) != 0 {
		t.Error("a lattice has a Mal'cev term operation")
	}
}

// TestN5 checks the exercise: all congruences of N5 permute, though N5 has no Mal'cev term operation.
func TestN5(t *testing.T) {
	// 0 < a < b < 1 and c, numbered 0, 1, 2, 4 and 3.
	up := [5][]int{{0, 1, 2, 3, 4}, {1, 2, 4}, {2, 4}, {3, 4}, {4}}
	leq := func(x, y int) bool {
		for _, z := range up[x] {
			if z == y {
				return true
			}
		}
		return false
	}
	join := func(x, y int) int {
		for _, z := range []int{0, 1, 2, 3, 4} {
			if leq(x, z) && leq(y, z) {
				return z
			}
		}
		return 4
	}
	meet := func(x, y int) int {
		for _, z := range []int{4, 3, 2, 1, 0} {
			if leq(z, x) && leq(z, y) {
				return z
			}
		}
		return 0
	}
	a := lattice(5, join, meet)
	if got := len(a.Con()); got != 5 || !IsCP(a) {
		t.Errorf("N5 has %d congruences, permuting %v; want 5 and true", got, IsCP(a))
	}
}

// TestLatinSquares checks the Compute exercise: there are 12 Latin squares of order 3, and 2 of order 2. For each
// of order 3 the term (x/(y\y))(y\z) is a Mal'cev operation, and the multiplication alone has a Mal'cev term
// operation.
func TestLatinSquares(t *testing.T) {
	if got := len(LatinSquares(2)); got != 2 {
		t.Errorf("%d Latin squares of order 2, want 2", got)
	}
	sq := LatinSquares(3)
	if len(sq) != 12 {
		t.Fatalf("%d Latin squares of order 3, want 12", len(sq))
	}
	for _, s := range sq {
		mul := func(x, y int) int { return s[x*3+y] }
		ld, rd := Divisions(3, s)
		p := func(x, y, z int) int { return mul(rd(x, ld(y, y)), ld(y, z)) }
		if !IsMalcev(3, p) {
			t.Errorf("the quasigroup term fails on %v", s)
		}
		a := &algebra.Algebra{N: 3, Ops: []algebra.Op{algebra.Binary(3, mul)}}
		if len(MalcevOps(a)) == 0 {
			t.Errorf("no Mal'cev term operation of the multiplication of %v", s)
		}
	}
}

// TestSteiner checks the worked example: for x y = 2x + 2y mod 3 the divisions are -x - y, the multiplication is
// not associative, and the quasigroup term is x - y + z.
func TestSteiner(t *testing.T) {
	s := make([]int, 9)
	for x := range 3 {
		for y := range 3 {
			s[x*3+y] = (2*x + 2*y) % 3
		}
	}
	ld, rd := Divisions(3, s)
	mul := func(x, y int) int { return s[x*3+y] }
	if mul(mul(0, 0), 1) == mul(0, mul(0, 1)) {
		t.Error("(00)1 = 0(01), but the operation should not be associative there")
	}
	for x := range 3 {
		for y := range 3 {
			if ld(x, y) != (6-x-y)%3 || rd(x, y) != (6-x-y)%3 {
				t.Errorf("division at (%d, %d)", x, y)
			}
			for z := range 3 {
				if mul(rd(x, ld(y, y)), ld(y, z)) != (x-y+z+3)%3 {
					t.Errorf("p(%d, %d, %d) is not x - y + z", x, y, z)
				}
			}
		}
	}
}

// TestBoolean checks the term (x and not y) or (x and z) or (not y and z) on {0, 1}, and that exactly four
// ternary operations on {0, 1} are Mal'cev operations, with free values at (0, 1, 0) and (1, 0, 1).
func TestBoolean(t *testing.T) {
	p := func(x, y, z int) int { return (x &^ y) | (x & z) | (z &^ y) }
	if !IsMalcev(2, p) || p(0, 1, 0) != 0 || p(1, 0, 1) != 1 {
		t.Error("the Boolean term is not the expected Mal'cev operation")
	}
	count := 0
	for code := range 256 {
		if IsMalcev(2, func(x, y, z int) int { return code >> (4*x + 2*y + z) & 1 }) {
			count++
		}
	}
	if count != 4 {
		t.Errorf("%d Mal'cev operations on {0, 1}, want 4", count)
	}
}

// TestZn checks that x - y + z is a Mal'cev operation on Z/n, and that the ring Z/6 has permuting congruences.
func TestZn(t *testing.T) {
	for n := 2; n <= 7; n++ {
		if !IsMalcev(n, func(x, y, z int) int { return ((x-y+z)%n + n) % n }) {
			t.Errorf("x - y + z fails on Z/%d", n)
		}
	}
	ring := &algebra.Algebra{N: 6, Ops: []algebra.Op{
		algebra.Binary(6, func(x, y int) int { return (x + y) % 6 }),
		algebra.Binary(6, func(x, y int) int { return x * y % 6 }),
		algebra.Unary(6, func(x int) int { return (6 - x) % 6 }),
	}}
	if got := len(ring.Con()); got != 4 || !IsCP(ring) {
		t.Errorf("Z/6 has %d congruences; want 4, permuting", got)
	}
}

// TestUnaryCycle checks the exercise: (Z/4, x + 1) has permuting congruences but no Mal'cev term operation.
func TestUnaryCycle(t *testing.T) {
	a := &algebra.Algebra{N: 4, Ops: []algebra.Op{algebra.Unary(4, func(x int) int { return (x + 1) % 4 })}}
	if !IsCP(a) || len(MalcevOps(a)) != 0 {
		t.Error("the cycle should have permuting congruences and no Mal'cev term")
	}
}

// TestSemilattice checks the exercise: the semilattice {0, 1} has no Mal'cev term operation, and the chain 0 < 1
// < 2 with min has two congruences that do not permute.
func TestSemilattice(t *testing.T) {
	two := &algebra.Algebra{N: 2, Ops: []algebra.Op{algebra.Binary(2, func(x, y int) int { return min(x, y) })}}
	three := &algebra.Algebra{N: 3, Ops: []algebra.Op{algebra.Binary(3, func(x, y int) int { return min(x, y) })}}
	if len(MalcevOps(two)) != 0 || IsCP(three) {
		t.Error("semilattice checks failed")
	}
}

// TestImplication checks the example of Section 8.4: on {0, 1} with x -> y = (not x) or y, the terms
// (z -> y) -> x and (x -> y) -> z satisfy the identities of Hagemann and Mitschke for n = 3, and there is no
// Mal'cev term operation. The subalgebra {a, b, 1} of the square has congruences that do not permute.
func TestImplication(t *testing.T) {
	imp := func(x, y int) int { return (1 - x) | y }
	p1 := func(x, y, z int) int { return imp(imp(z, y), x) }
	p2 := func(x, y, z int) int { return imp(imp(x, y), z) }
	if !IsHM(2, []Ternary{p1, p2}) {
		t.Error("the terms of Hagemann and Mitschke fail on {0, 1}")
	}
	two := &algebra.Algebra{N: 2, Ops: []algebra.Op{algebra.Binary(2, imp)}}
	if len(MalcevOps(two)) != 0 {
		t.Error("the implication algebra on {0, 1} has a Mal'cev term operation")
	}
	// a = (1, 0), b = (0, 1) and 1 = (1, 1), numbered 0, 1 and 2.
	pairs := [3][2]int{{1, 0}, {0, 1}, {1, 1}}
	code := func(u [2]int) int {
		for i, v := range pairs {
			if v == u {
				return i
			}
		}
		t.Fatalf("%v is not in {a, b, 1}", u)
		return -1
	}
	three := &algebra.Algebra{N: 3, Ops: []algebra.Op{algebra.Binary(3, func(x, y int) int {
		u, v := pairs[x], pairs[y]
		return code([2]int{imp(u[0], v[0]), imp(u[1], v[1])})
	})}}
	theta, phi := algebra.Partition{0, 1, 0}, algebra.Partition{0, 1, 1}
	if IsCP(three) || Permute(theta, phi) {
		t.Error("the congruences {a, 1}{b} and {a}{b, 1} should not permute")
	}
}

// TestLattice2Count checks the count in the finite test: the lattice 2 has 18 ternary term operations, each keeps
// the order, and none of them is a Mal'cev operation.
func TestLattice2Count(t *testing.T) {
	ops := free.Free(chain(2), 3)
	if len(ops) != 18 {
		t.Fatalf("the lattice 2 has %d ternary term operations, want 18", len(ops))
	}
	for _, f := range ops {
		for p := range 8 {
			for q := range 8 {
				if p&q == p && f[p] > f[q] {
					t.Fatalf("the term operation %v does not keep the order", f)
				}
			}
		}
	}
	if len(MalcevOps(chain(2))) != 0 {
		t.Error("the lattice 2 has a Mal'cev term operation")
	}
}
