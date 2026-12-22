package projective

import (
	"maps"
	"testing"
)

func TestThroughFive(t *testing.T) {
	pts := [5][3]int{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}, {1, 1, 1}, {1, 2, 3}}
	q, ok := ThroughFive(pts)
	if !ok {
		t.Fatal("no conic")
	}
	// 3xy + yz - 4xz, up to the sign.
	if want := (Conic{0, 3, 0, -4, 1, 0}); q != want && q != (Conic{0, -3, 0, 4, -1, 0}) {
		t.Errorf("conic %v, want %v up to sign", q, want)
	}
	for _, p := range pts {
		if q.At(p) != 0 {
			t.Errorf("%v is not on %v", p, q)
		}
	}
	// Three points on the line z = 0: the conic is z(x - y).
	q, ok = ThroughFive([5][3]int{{1, 0, 0}, {0, 1, 0}, {1, 1, 0}, {0, 0, 1}, {1, 1, 1}})
	if !ok || q != (Conic{0, 0, 0, 1, -1, 0}) && q != (Conic{0, 0, 0, -1, 1, 0}) {
		t.Errorf("three on a line: %v, %v", q, ok)
	}
	if _, ok = ThroughFive([5][3]int{{1, 0, 0}, {0, 1, 0}, {1, 1, 0}, {1, 2, 0}, {1, 1, 1}}); ok {
		t.Error("four points on a line must give no unique conic")
	}
}

func TestCount(t *testing.T) {
	zero := func([]int) int { return 0 }
	rank3 := func(a []int) int { return a[0]*a[2] - a[1]*a[1] }
	five := func(a []int) int { return Conic{0, 3, 0, -4, 1, 0}.At([3]int(a)) }
	for _, p := range []int{3, 5, 7, 11} {
		if got := Count(2, p, zero); got != p*p+p+1 {
			t.Errorf("plane over F_%d: %d points", p, got)
		}
		if got := Count(2, p, rank3); got != p+1 {
			t.Errorf("xz = y^2 over F_%d: %d points", p, got)
		}
		if (Conic{0, 3, 0, -4, 1, 0}).Rank(p) == 3 {
			if got := Count(2, p, five); got != p+1 {
				t.Errorf("3xy + yz - 4xz over F_%d: %d points", p, got)
			}
		}
	}
	if got := Count(2, 2, zero); got != 7 {
		t.Errorf("plane over F_2: %d points", got)
	}
	if got := Count(3, 3, zero); got != 40 {
		t.Errorf("P^3 over F_3: %d points", got)
	}
}

func TestTwistedCubic(t *testing.T) {
	q1 := func(a []int) int { return a[0]*a[2] - a[1]*a[1] }
	q2 := func(a []int) int { return a[0]*a[3] - a[1]*a[2] }
	q3 := func(a []int) int { return a[1]*a[3] - a[2]*a[2] }
	// All of the given forms vanish modulo p.
	all := func(p int, fs ...func([]int) int) func([]int) int {
		return func(a []int) int {
			for _, f := range fs {
				if f(a)%p != 0 {
					return 1
				}
			}
			return 0
		}
	}
	for _, p := range []int{3, 5, 7} {
		if got := Count(3, p, all(p, q1, q2, q3)); got != p+1 {
			t.Errorf("twisted cubic over F_%d: %d points", p, got)
		}
		// The cubic and the line x0 = x1 = 0 share one point.
		if got := Count(3, p, all(p, q1, q2)); got != 2*p+1 {
			t.Errorf("two quadrics over F_%d: %d points", p, got)
		}
		// The cubic and the line x1 = x2 = 0 share two points.
		if got := Count(3, p, all(p, q1, q3)); got != 2*p {
			t.Errorf("two other quadrics over F_%d: %d points", p, got)
		}
	}
}

func TestByRank(t *testing.T) {
	want := map[Class]int{{1, 6}: 31, {2, 11}: 465, {2, 1}: 310, {3, 6}: 3100}
	if got := ByRank(5); !maps.Equal(got, want) {
		t.Errorf("conics over F_5: %v, want %v", got, want)
	}
	for _, p := range []int{3, 7} {
		n := 0
		for c, k := range ByRank(p) {
			n += k
			if c.Rank == 3 && c.Points != p+1 {
				t.Errorf("a conic of rank 3 over F_%d has %d points", p, c.Points)
			}
		}
		if n != (p*p*p*p*p*p-1)/(p-1) {
			t.Errorf("%d conics over F_%d", n, p)
		}
	}
}
