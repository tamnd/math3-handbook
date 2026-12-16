package finitetop

import (
	"fmt"
	"os"
	"sort"
	"testing"
)

func TestCount(t *testing.T) {
	// OEIS A000798: 1, 1, 4, 29, 355, 6942, 209527, 9535241.
	want := []int{1, 1, 4, 29, 355, 6942, 209527}
	for n, w := range want {
		if got := Count(n); got != w {
			t.Errorf("Count(%d) = %d, want %d", n, got, w)
		}
	}
}

func TestEachGivesTopologies(t *testing.T) {
	// Every space from Each has open sets closed under union and
	// intersection, and the empty set and the whole set are open.
	Each(4, func(s Space) bool {
		if !s.IsOpen(0) || !s.IsOpen(s.Full()) {
			t.Fatalf("U = %v: empty or full set not open", s.U)
		}
		for a := uint32(0); a <= s.Full(); a++ {
			for b := uint32(0); b <= s.Full(); b++ {
				if s.IsOpen(a) && s.IsOpen(b) && (!s.IsOpen(a|b) || !s.IsOpen(a&b)) {
					t.Fatalf("U = %v: not closed under union or intersection", s.U)
				}
			}
		}
		return true
	})
}

func TestClosureAxioms(t *testing.T) {
	Each(4, func(s Space) bool {
		for a := uint32(0); a <= s.Full(); a++ {
			c := s.Closure(a)
			if c&a != a || s.Closure(c) != c || s.IsOpen(s.Complement(c)) == false {
				t.Fatalf("U = %v, a = %b: closure fails", s.U, a)
			}
			for b := uint32(0); b <= s.Full(); b++ {
				if s.Closure(a|b) != c|s.Closure(b) {
					t.Fatalf("U = %v: closure of a union", s.U)
				}
			}
		}
		return s.Closure(0) == 0
	})
}

func sizes(m map[int]bool) []int {
	var out []int
	for k := range m {
		out = append(out, k)
	}
	sort.Ints(out)
	return out
}

func TestOrbitSizes(t *testing.T) {
	// On at most six points no set has 14 members in its orbit.
	// The sizes on six points include those on fewer points, since a
	// point can be added in its own open set.
	got := fmt.Sprint(sizes(OrbitSizes(6)))
	if got != "[2 4 6 8 10 12]" {
		t.Errorf("orbit sizes on 6 points: %s", got)
	}
}

func TestFourteenOnSeven(t *testing.T) {
	if _, _, ok := FirstFourteen(6); ok {
		t.Fatal("a 14-set on 6 points")
	}
	s, a, ok := FirstFourteen(7)
	if !ok {
		t.Fatal("no 14-set on 7 points")
	}
	if len(s.Orbit(a)) != 14 {
		t.Fatal("orbit size")
	}
	t.Logf("U = %v, A = %07b", s.U, a)
}

// TestCountTable prints the counts of Section 1.4 as CSV. It runs only
// when FINITETOP_CSV is set:
// FINITETOP_CSV=1 go test -run TestCountTable -v ./G1/finitetop
func TestCountTable(t *testing.T) {
	if os.Getenv("FINITETOP_CSV") == "" {
		t.Skip("set FINITETOP_CSV=1 to print the table")
	}
	fmt.Println("n,topologies")
	for n := 0; n <= 7; n++ {
		fmt.Printf("%d,%d\n", n, Count(n))
	}
}

func TestClassify(t *testing.T) {
	// T0 topologies are the partial orders (OEIS A001035); the topologies
	// that separate points from closed sets are the partitions (Bell
	// numbers); only the discrete topology is T1.
	t0 := []int{1, 1, 3, 19, 219, 4231}
	bell := []int{1, 1, 2, 5, 15, 52}
	for n := 0; n <= 5; n++ {
		c := Classify(n)
		if c.T0 != t0[n] || c.PointClosed != bell[n] || c.T1 != 1 {
			t.Errorf("n = %d: %+v", n, c)
		}
		if c.Closed < c.PointClosed {
			t.Errorf("n = %d: fewer normal than regular", n)
		}
	}
}

func TestT1IsDiscrete(t *testing.T) {
	Each(5, func(s Space) bool {
		if s.T1() {
			for a := uint32(0); a <= s.Full(); a++ {
				if !s.IsOpen(a) {
					t.Fatalf("U = %v: a T1 space with a set that is not open", s.U)
				}
			}
		}
		if s.T0() && s.SeparatesPointsAndClosed() && !s.T1() {
			t.Fatalf("U = %v: T0 and regular without T1", s.U)
		}
		return true
	})
}

// TestClassifyTable prints the counts of Section 6.2 as CSV. It runs only
// when FINITETOP_CSV is set:
// FINITETOP_CSV=1 go test -run TestClassifyTable -v ./G1/finitetop
func TestClassifyTable(t *testing.T) {
	if os.Getenv("FINITETOP_CSV") == "" {
		t.Skip("set FINITETOP_CSV=1 to print the table")
	}
	fmt.Println("n,topologies,t0,t1,regular,normal")
	for n := 1; n <= 5; n++ {
		c := Classify(n)
		fmt.Printf("%d,%d,%d,%d,%d,%d\n", n, c.All, c.T0, c.T1, c.PointClosed, c.Closed)
	}
}
