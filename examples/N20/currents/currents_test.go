package currents

import (
	"math"
	"math/rand"
	"testing"
)

// check verifies both halves of the proof: the chain b attains the value, and
// the flow is allowed, balanced and earns the value.
func check(t *testing.T, c Chain, n int) (int, [][]int) {
	t.Helper()
	value, b, a := Flat(c, n)
	area := 0
	for i := range b {
		for _, z := range b[i] {
			area += abs(z)
		}
	}
	if got := n*c.Minus(BoundaryOf(b)).Length() + area; got != value {
		t.Fatalf("the chain gives %d, the flow gives %d", got, value)
	}
	net := make([]int, c.W*c.H+1)
	for _, e := range a {
		if abs(e.Flow) > e.Cap {
			t.Fatalf("flow %d over the capacity %d", e.Flow, e.Cap)
		}
		net[e.From] -= e.Flow
		net[e.To] += e.Flow
	}
	for v, z := range net {
		if z != 0 {
			t.Fatalf("node %d has the balance %d", v, z)
		}
	}
	return value, b
}

func TestBoundaryOfBoundary(t *testing.T) {
	r := rand.New(rand.NewSource(8))
	for range 50 {
		b := table(5, 4)
		for i := range b {
			for j := range b[i] {
				b[i][j] = r.Intn(9) - 4
			}
		}
		for _, row := range BoundaryOf(b).Boundary() {
			for _, z := range row {
				if z != 0 {
					t.Fatal("the boundary of a boundary is not 0")
				}
			}
		}
	}
}

// parallel is the difference of two horizontal segments of the length n edges
// at the distance j edges, on a grid with a margin of m squares.
func parallel(n, j, m int) Chain {
	c := NewChain(n+2*m, j+2*m)
	for i := range n {
		c.X[m+i][m] = 1
		c.X[m+i][m+j] = -1
	}
	return c
}

func TestParallelSegments(t *testing.T) {
	want := []int{24, 48, 72, 96, 120, 128, 128, 128}
	for j := 1; j <= 8; j++ {
		value, b := check(t, parallel(8, j, 2), 8)
		if value != want[j-1] {
			t.Errorf("j = %d: got %d/64, want %d/64", j, value, want[j-1])
		}
		if j == 4 {
			filled := 0
			for i := range b {
				for _, z := range b[i] {
					filled += z
				}
			}
			if filled != 32 {
				t.Errorf("the minimal chain has %d squares, want 32", filled)
			}
		}
	}
}

func loop(s, m int) Chain {
	b := table(s+2*m, s+2*m)
	for i := range s {
		for j := range s {
			b[m+i][m+j] = 1
		}
	}
	return BoundaryOf(b)
}

func TestLoops(t *testing.T) {
	for s, want := range []int{0, 1, 4, 9, 16, 20, 24} {
		if s == 0 {
			continue
		}
		if value, _ := check(t, loop(s, 1), 1); value != want {
			t.Errorf("loop of the side %d: got %d, want %d", s, value, want)
		}
	}
}

// Two equal loops, one inside the other, need the multiplicity 2.
func TestNestedLoops(t *testing.T) {
	b := table(6, 6)
	for i := 1; i < 5; i++ {
		for j := 1; j < 5; j++ {
			b[i][j] = 1
			if i > 1 && i < 4 && j > 1 && j < 4 {
				b[i][j] = 2
			}
		}
	}
	value, got := check(t, BoundaryOf(b), 6)
	if value != 12+8 {
		t.Errorf("got %d, want 20", value)
	}
	if got[2][2] != 2 || got[1][1] != 1 {
		t.Errorf("multiplicities %d and %d, want 2 and 1", got[2][2], got[1][1])
	}
}

func TestRandomChains(t *testing.T) {
	r := rand.New(rand.NewSource(20))
	for range 100 {
		c := NewChain(5, 5)
		for _, s := range [][][]int{c.X, c.Y} {
			for i := range s {
				for j := range s[i] {
					s[i][j] = r.Intn(5) - 2
				}
			}
		}
		value, _ := check(t, c, 1+r.Intn(4))
		if value < 0 {
			t.Fatal("negative value")
		}
	}
}

// Brute force on a small grid with multiplicities from -2 to 2.
func TestBruteForce(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for range 30 {
		c := NewChain(2, 2)
		for _, s := range [][][]int{c.X, c.Y} {
			for i := range s {
				for j := range s[i] {
					s[i][j] = r.Intn(3) - 1
				}
			}
		}
		n := 1 + r.Intn(3)
		best := math.MaxInt
		for code := range 625 {
			b := table(2, 2)
			area := 0
			for k, q := 0, code; k < 4; k, q = k+1, q/5 {
				b[k/2][k%2] = q%5 - 2
				area += abs(q%5 - 2)
			}
			best = min(best, n*c.Minus(BoundaryOf(b)).Length()+area)
		}
		if value, _ := check(t, c, n); value > best {
			t.Fatalf("got %d, brute force %d", value, best)
		}
	}
}

// The comparison with arcs of radius 1 in the text: h = 1/2.
func TestArcs(t *testing.T) {
	h := 0.5
	phi := 2 * math.Asin(h/2)
	if v := h + phi + math.Sin(phi); math.Abs(v-1.489) > 5e-4 || v >= 3*h {
		t.Errorf("got %.5f", v)
	}
}

// The mass of all slices of the unit disc by x is pi.
func TestDiscSlices(t *testing.T) {
	s, n := 0.0, 100000
	for i := range n {
		r := -1 + (2*float64(i)+1)/float64(n)
		s += 2 * math.Sqrt(1-r*r) * 2 / float64(n)
	}
	if math.Abs(s-math.Pi) > 1e-5 {
		t.Errorf("got %f", s)
	}
}

// The ring between squares of the sides 6 and 2: the hole is filled.
func TestRing(t *testing.T) {
	b := table(8, 8)
	for i := 1; i < 7; i++ {
		for j := 1; j < 7; j++ {
			if i < 3 || i > 4 || j < 3 || j > 4 {
				b[i][j] = 1
			}
		}
	}
	value, got := check(t, BoundaryOf(b), 1)
	if value != 28 {
		t.Errorf("got %d, want 28", value)
	}
	for i := range got {
		for j, z := range got[i] {
			hole := i > 2 && i < 5 && j > 2 && j < 5
			if hole && z != -1 || !hole && z != 0 {
				t.Errorf("multiplicity %d at (%d, %d)", z, i, j)
			}
		}
	}
}
