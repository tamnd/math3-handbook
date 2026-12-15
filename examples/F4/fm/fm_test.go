package fm

import (
	"math/big"
	"math/rand"
	"testing"
)

func ineq(strict bool, b int64, a ...int64) Ineq {
	q := Ineq{B: big.NewRat(b, 1), Strict: strict}
	for _, c := range a {
		q.A = append(q.A, big.NewRat(c, 1))
	}
	return q
}

// The example of the chapter: x >= 1, y >= 1, x + y <= 1.
func TestTriangle(t *testing.T) {
	sys := []Ineq{
		ineq(false, -1, -1, 0), // -x <= -1
		ineq(false, -1, 0, -1), // -y <= -1
		ineq(false, 1, 1, 1),   // x + y <= 1
	}
	x, cert := Solve(sys, 2)
	if x != nil || !Check(sys, 2, cert) {
		t.Fatalf("want a certificate, got x=%v cert=%v", x, cert)
	}
	t.Logf("certificate %v", cert)
	sys[2] = ineq(false, 3, 1, 1) // x + y <= 3 has solutions
	x, cert = Solve(sys, 2)
	if x == nil || !Satisfies(sys, x) {
		t.Fatalf("want a solution, got x=%v cert=%v", x, cert)
	}
	t.Logf("solution %v", x)
}

// x < y, y < x has no solution, but only because of strictness.
func TestStrict(t *testing.T) {
	sys := []Ineq{ineq(true, 0, 1, -1), ineq(true, 0, -1, 1)}
	_, cert := Solve(sys, 2)
	if !Check(sys, 2, cert) {
		t.Fatalf("no certificate")
	}
	sys = []Ineq{ineq(false, 0, 1, -1), ineq(false, 0, -1, 1)}
	x, _ := Solve(sys, 2)
	if x == nil || !Satisfies(sys, x) {
		t.Fatalf("x <= y, y <= x should have a solution")
	}
}

// Random small systems: every answer is either a checked certificate or a
// checked solution.
func TestRandom(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	infeasible := 0
	for range 2000 {
		n := 1 + r.Intn(3)
		m := 1 + r.Intn(5)
		var sys []Ineq
		for range m {
			a := make([]int64, n)
			for k := range a {
				a[k] = int64(r.Intn(7) - 3)
			}
			sys = append(sys, ineq(r.Intn(3) == 0, int64(r.Intn(9)-4), a...))
		}
		x, cert := Solve(sys, n)
		switch {
		case x != nil && !Satisfies(sys, x):
			t.Fatalf("bad solution %v for %v", x, sys)
		case x == nil && !Check(sys, n, cert):
			t.Fatalf("bad certificate %v for %v", cert, sys)
		}
		if x == nil {
			infeasible++
		}
	}
	t.Logf("%d of 2000 random systems have no solution", infeasible)
}

// The number of rows can grow fast: n/2 upper and n/2 lower bounds on each
// variable give (n/2)^2 rows after one step.
func TestGrowth(t *testing.T) {
	for _, m := range []int{4, 8, 16} {
		var rows []row
		for i := range m {
			c := int64(1)
			if i%2 == 1 {
				c = -1
			}
			q := ineq(false, int64(i), c, int64(i%3-1), int64(i%5-2))
			rows = append(rows, row{Ineq: q, mult: make([]*big.Rat, 0)})
		}
		counts := []int{len(rows)}
		for j := range 3 {
			rows = eliminate(rows, j)
			counts = append(counts, len(rows))
		}
		t.Logf("m=%d rows per step %v", m, counts)
	}
}

// The system of Section 7.6, 27 <= 11x + 13y <= 45 and -10 <= 7x - 9y <= 4:
// it has rational solutions, but no integer solution.
func TestPugh(t *testing.T) {
	// region pugh
	sys := []Ineq{
		ineq(false, -27, -11, -13), // 27 <= 11x + 13y
		ineq(false, 45, 11, 13),    // 11x + 13y <= 45
		ineq(false, 10, -7, 9),     // -10 <= 7x - 9y
		ineq(false, 4, 7, -9),      // 7x - 9y <= 4
	}
	x, _ := Solve(sys, 2)
	t.Logf("rational solution %v", x)
	// eliminate y and print the inequalities without y
	rows := make([]row, len(sys))
	for i, q := range sys {
		rows[i] = row{Ineq: q}
	}
	for _, r := range eliminate(rows, 1) {
		t.Logf("%v x <= %v", r.A[0], r.B)
	}
	// search the integer points with x in [0, 3] and y in [-5, 5]
	found := 0
	for i := int64(0); i <= 3; i++ {
		for j := int64(-5); j <= 5; j++ {
			if Satisfies(sys, []*big.Rat{rat(i), rat(j)}) {
				found++
			}
		}
	}
	t.Logf("integer solutions: %d", found)
	// endregion
	if x == nil || !Satisfies(sys, x) || found != 0 {
		t.Fatalf("x=%v found=%d", x, found)
	}
}
