package equivalences

import (
	"fmt"
	"math/rand"
	"testing"
)

// The map Fin(4) -> Fin(3) of the worked example has fibers of sizes 3, 0 and 1.
func TestFinFour(t *testing.T) {
	f := []int{0, 2, 0, 0}
	if got := fmt.Sprint(Fibers(f, 3)); got != "[[0 2 3] [] [1]]" {
		t.Errorf("fibers %s, want [[0 2 3] [] [1]]", got)
	}
	if ContractibleFibers(f, 3) || BiInvertible(f, 3) {
		t.Errorf("the map passes a test for an equivalence")
	}
}

// The map Fin(5) -> Fin(3) of the exercise has fibers {1, 4}, {3} and {0, 2}.
func TestFinFive(t *testing.T) {
	f := []int{2, 0, 2, 1, 0}
	if got := fmt.Sprint(Fibers(f, 3)); got != "[[1 4] [3] [0 2]]" {
		t.Errorf("fibers %s, want [[1 4] [3] [0 2]]", got)
	}
	if ContractibleFibers(f, 3) {
		t.Errorf("the map has one point in each fiber")
	}
	if _, ok := RightInverse(f, 3); !ok {
		t.Errorf("the map has no right inverse")
	}
	if _, ok := LeftInverse(f, 3); ok {
		t.Errorf("the map has a left inverse")
	}
}

// The swap of 2 is its own inverse, and its fibers are {1} and {0}.
func TestSwap(t *testing.T) {
	s := []int{1, 0}
	if got := fmt.Sprint(Fibers(s, 2)); got != "[[1] [0]]" {
		t.Errorf("fibers %s, want [[1] [0]]", got)
	}
	g, ok := HasInverse(s, 2)
	if !ok || fmt.Sprint(g) != "[1 0]" {
		t.Errorf("inverse %v, %v, want [1 0], true", g, ok)
	}
}

func TestRetractPairs(t *testing.T) {
	if got := RetractPairs(2, 3); got != 12 {
		t.Errorf("RetractPairs(2, 3) = %d, want 12", got)
	}
	// With a = b each s is a bijection and r is its inverse, so there are a! pairs.
	for a, want := range map[int]int{0: 1, 1: 1, 2: 2, 3: 6} {
		if got := RetractPairs(a, a); got != want {
			t.Errorf("RetractPairs(%d, %d) = %d, want %d", a, a, got, want)
		}
	}
}

// Among the 256 maps Fin(4) -> Fin(4) the test by fibers finds 24 equivalences, and the three tests
// agree on every map between small sets.
func TestThreeTests(t *testing.T) {
	if got := len(AllMaps(4, 4)); got != 256 {
		t.Fatalf("%d maps, want 256", got)
	}
	if got := CountEquivalences(4); got != 24 {
		t.Errorf("CountEquivalences(4) = %d, want 24", got)
	}
	for n := 0; n <= 3; n++ {
		for m := 0; m <= 3; m++ {
			for _, f := range AllMaps(n, m) {
				c := ContractibleFibers(f, m)
				b := BiInvertible(f, m)
				_, h := HasInverse(f, m)
				if c != b || b != h {
					t.Errorf("map %v into %d: fibers %v, bi-invertible %v, inverse %v", f, m, c, b, h)
				}
			}
		}
	}
}

// randomFamily returns a family of maps over a base with at most 4 points and fibers with at most 3 points.
// A fiber P(x) with points has a target Q(x) with points.
func randomFamily(r *rand.Rand) Family {
	k := r.Intn(5)
	F := Family{P: make([]int, k), Q: make([]int, k), G: make([][]int, k)}
	for x := 0; x < k; x++ {
		F.P[x] = r.Intn(4)
		F.Q[x] = r.Intn(4)
		if F.P[x] > 0 && F.Q[x] == 0 {
			F.Q[x] = 1 + r.Intn(3)
		}
		F.G[x] = make([]int, F.P[x])
		for u := range F.G[x] {
			F.G[x][u] = r.Intn(F.Q[x])
		}
	}
	return F
}

// For 1000 random families the fiber of tot(g) over (x, v) has as many points as the fiber of g_x over v,
// and tot(g) passes the test by fibers exactly when every g_x passes it.
func TestTotFibers(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for trial := 0; trial < 1000; trial++ {
		F := randomFamily(r)
		tot := F.Tot()
		target := Total(F.Q)
		fibs := Fibers(tot, len(target))
		all := true
		for x := range F.P {
			gx := Fibers(F.G[x], F.Q[x])
			for v := 0; v < F.Q[x]; v++ {
				i := 0
				for target[i] != (Pair{x, v}) {
					i++
				}
				if len(fibs[i]) != len(gx[v]) {
					t.Fatalf("family %v: fiber over (%d, %d) has %d points, want %d", F, x, v, len(fibs[i]), len(gx[v]))
				}
			}
			all = all && ContractibleFibers(F.G[x], F.Q[x])
		}
		if all != ContractibleFibers(tot, len(target)) {
			t.Fatalf("family %v: the total test and the fiberwise test differ", F)
		}
	}
}

// Over 2, the families with sizes (1, 0) and (0, 1) have total spaces with one point each, and no family of
// maps P(x) -> Q(x) exists, since there is no map from a point to the empty set.
func TestCounterexample(t *testing.T) {
	P, Q := []int{1, 0}, []int{0, 1}
	if len(Total(P)) != 1 || len(Total(Q)) != 1 {
		t.Errorf("total spaces of sizes %d and %d, want 1 and 1", len(Total(P)), len(Total(Q)))
	}
	if got := len(AllMaps(P[0], Q[0])); got != 0 {
		t.Errorf("%d maps from P(0) to Q(0), want 0", got)
	}
}

func TestPullback(t *testing.T) {
	cases := []struct {
		f, g []int
		want string
	}{
		{[]int{0, 1, 1}, []int{1, 1, 0}, "[[0 2] [1 0] [1 1] [2 0] [2 1]]"},
		{[]int{0, 0, 1}, []int{0, 1, 1}, "[[0 0] [1 0] [2 1] [2 2]]"},
	}
	for _, c := range cases {
		if got := fmt.Sprint(Pullback(c.f, c.g)); got != c.want {
			t.Errorf("Pullback(%v, %v) = %s, want %s", c.f, c.g, got, c.want)
		}
		// The size is the sum over c of the products of the fiber sizes.
		sum := 0
		ff, gf := Fibers(c.f, 2), Fibers(c.g, 2)
		for i := range ff {
			sum += len(ff[i]) * len(gf[i])
		}
		if sum != len(Pullback(c.f, c.g)) {
			t.Errorf("sum of products %d, pullback size %d", sum, len(Pullback(c.f, c.g)))
		}
	}
}

// For 1000 random commuting squares the gap map is a bijection exactly when every map on fibers is one.
func TestPullbackFibers(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	for trial := 0; trial < 1000; trial++ {
		c := 1 + r.Intn(3)
		f := make([]int, r.Intn(4))
		g := make([]int, r.Intn(4))
		for i := range f {
			f[i] = r.Intn(c)
		}
		for i := range g {
			g[i] = r.Intn(c)
		}
		pb := Pullback(f, g)
		// Build X from random points of the pullback, so that the square commutes. Half of the time X is
		// the pullback with its points in a random order.
		var s Square
		s.F, s.G = f, g
		if r.Intn(2) == 0 {
			for _, i := range r.Perm(len(pb)) {
				s.P1 = append(s.P1, pb[i][0])
				s.P2 = append(s.P2, pb[i][1])
			}
		} else if len(pb) > 0 {
			for x := r.Intn(5); x > 0; x-- {
				w := pb[r.Intn(len(pb))]
				s.P1 = append(s.P1, w[0])
				s.P2 = append(s.P2, w[1])
			}
		}
		gap := s.Gap()
		bij := ContractibleFibers(gap, len(pb))
		if bij != s.FiberMapsBijective() {
			t.Fatalf("square %v: gap bijective %v, fiber maps bijective %v", s, bij, s.FiberMapsBijective())
		}
	}
}
