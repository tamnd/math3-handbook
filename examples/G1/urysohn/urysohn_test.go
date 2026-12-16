package urysohn

import (
	"fmt"
	"os"
	"testing"
)

// sets returns the grid and the two sets of the opening figure of Chapter 7:
// A is a disc and B is a ring round a second disc.
func sets() (Grid, Set, Set) {
	g := Grid{W: 120, H: 60}
	a := g.NewSet(func(x, y int) bool {
		return (x-30)*(x-30)+(y-30)*(y-30) <= 12*12
	})
	b := g.NewSet(func(x, y int) bool {
		r := (x-88)*(x-88) + (y-30)*(y-30)
		return r <= 6*6 || (r >= 20*20 && r <= 23*23)
	})
	return g, a, b
}

func TestLevels(t *testing.T) {
	g, a, b := sets()
	for n := 1; n <= 4; n++ {
		level, u, err := g.Levels(a, b, n)
		if err != nil {
			t.Fatal(err)
		}
		m := 1 << n
		for i := range level {
			if a[i] && level[i] != 0 {
				t.Fatalf("n=%d: f is not 0 on A", n)
			}
			if b[i] && level[i] != m {
				t.Fatalf("n=%d: f is not 1 on B", n)
			}
		}
		for k := 0; k < m; k++ {
			if !Subset(g.Closure(u[k]), u[k+1]) {
				t.Fatalf("n=%d: U[%d] is not well inside U[%d]", n, k, k+1)
			}
		}
		// The jump between neighbours is one step of 1/2^n.
		if j := g.MaxJump(level); j != 1 {
			t.Fatalf("n=%d: max jump %d steps", n, j)
		}
	}
}

func TestTooFine(t *testing.T) {
	g, a, b := sets()
	if _, _, err := g.Levels(a, b, 5); err == nil {
		t.Fatal("depth 5 should be too fine for a gap of about 25 pixels")
	}
}

// TestStrips runs the construction for two vertical strips, A = {x <= 5} and
// B = {x >= 114}. The function depends only on x. Depth 6 works; depth 7 needs
// 128 nested sets, each with at least one more column than the one before,
// and the gap has only 107 columns.
func TestStrips(t *testing.T) {
	g := Grid{W: 120, H: 60}
	a := g.NewSet(func(x, y int) bool { return x <= 5 })
	b := g.NewSet(func(x, y int) bool { return x >= 114 })
	level, _, err := g.Levels(a, b, 6)
	if err != nil {
		t.Fatal(err)
	}
	for y := 1; y < g.H; y++ {
		for x := 0; x < g.W; x++ {
			if level[y*g.W+x] != level[x] {
				t.Fatalf("the level at (%d, %d) differs from row 0", x, y)
			}
		}
	}
	if _, _, err := g.Levels(a, b, 7); err == nil {
		t.Fatal("depth 7 should be too fine for a gap of 107 columns")
	}
}

func TestTooClose(t *testing.T) {
	g := Grid{W: 10, H: 1}
	a := g.NewSet(func(x, y int) bool { return x <= 4 })
	b := g.NewSet(func(x, y int) bool { return x >= 6 })
	if _, _, err := g.Levels(a, b, 1); err == nil {
		t.Fatal("A and B one pixel apart should fail")
	}
}

// TestPrintLevels prints the levels at depth 3 as CSV rows. It runs only when
// URYSOHN_CSV is set: URYSOHN_CSV=1 go test -run TestPrintLevels -v ./G1/urysohn
func TestPrintLevels(t *testing.T) {
	if os.Getenv("URYSOHN_CSV") == "" {
		t.Skip("set URYSOHN_CSV=1 to print the levels")
	}
	g, a, b := sets()
	level, _, err := g.Levels(a, b, 3)
	if err != nil {
		t.Fatal(err)
	}
	for y := 0; y < g.H; y++ {
		for x := 0; x < g.W; x++ {
			if x > 0 {
				fmt.Print(",")
			}
			fmt.Print(level[y*g.W+x])
		}
		fmt.Println()
	}
}
