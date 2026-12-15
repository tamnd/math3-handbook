package doublecount

import (
	"math/rand"
	"testing"
)

// The Fano plane of the opening figure, with the points 1 to 7 renamed 0 to 6.
var fano = [][]int{{0, 1, 3}, {0, 2, 4}, {0, 5, 6}, {1, 2, 5}, {1, 4, 6}, {2, 3, 6}, {3, 4, 5}}

// The 12 lines of the 3 by 3 grid modulo 3: the point (x, y) is 3x + y.
func grid() [][]int {
	var lines [][]int
	for _, d := range [][2]int{{0, 1}, {1, 0}, {1, 1}, {1, 2}} {
		seen := map[[3]int]bool{}
		for x := 0; x < 3; x++ {
			for y := 0; y < 3; y++ {
				var l [3]int
				for t := 0; t < 3; t++ {
					l[t] = 3*((x+t*d[0])%3) + (y+t*d[1])%3
				}
				for i := 0; i < 3; i++ { // sort the three points
					for j := i + 1; j < 3; j++ {
						if l[j] < l[i] {
							l[i], l[j] = l[j], l[i]
						}
					}
				}
				if !seen[l] {
					seen[l] = true
					lines = append(lines, l[:])
				}
			}
		}
	}
	return lines
}

func TestFano(t *testing.T) {
	rows, cols := Sums(Matrix(7, fano), 7)
	for i := range rows {
		if rows[i] != 3 || cols[i] != 3 {
			t.Fatalf("row %d: %d, column %d: %d", i, rows[i], i, cols[i])
		}
	}
	a, b, least, most := Pairs(7, fano)
	if a != 21 || b != 21 || least != 1 || most != 1 {
		t.Fatalf("Fano: %d %d %d %d", a, b, least, most)
	}
}

func TestGrid(t *testing.T) {
	lines := grid()
	if len(lines) != 12 {
		t.Fatalf("%d lines", len(lines))
	}
	_, cols := Sums(Matrix(9, lines), 9)
	for p, c := range cols {
		if c != 4 {
			t.Fatalf("point %d lies on %d lines", p, c)
		}
	}
	a, b, least, most := Pairs(9, lines)
	if a != 36 || b != 36 || least != 1 || most != 1 {
		t.Fatalf("grid: %d %d %d %d", a, b, least, most)
	}
}

func TestRandomPairs(t *testing.T) {
	r := rand.New(rand.NewSource(6))
	for trial := 0; trial < 500; trial++ {
		n := 2 + r.Intn(10)
		sets := make([][]int, 1+r.Intn(8))
		for i := range sets {
			for p := 0; p < n; p++ {
				if r.Intn(2) == 0 {
					sets[i] = append(sets[i], p)
				}
			}
		}
		rows, cols := Sums(Matrix(n, sets), n)
		sr, sc := 0, 0
		for _, x := range rows {
			sr += x
		}
		for _, x := range cols {
			sc += x
		}
		a, b, _, _ := Pairs(n, sets)
		if sr != sc || a != b {
			t.Fatalf("trial %d: %d %d %d %d", trial, sr, sc, a, b)
		}
	}
}

// IMO 1998, Problem 2: with b judges, b odd, and a contestants, some two judges agree on at least
// a(b - 1)/(2b) contestants. The test checks k * 2b >= a(b - 1) on random tables.
func TestJudges(t *testing.T) {
	r := rand.New(rand.NewSource(1998))
	for trial := 0; trial < 2000; trial++ {
		b := 3 + 2*r.Intn(4)
		a := 1 + r.Intn(12)
		tab := make([][]bool, b)
		for j := range tab {
			tab[j] = make([]bool, a)
			for c := range tab[j] {
				tab[j][c] = r.Intn(2) == 0
			}
		}
		if k := Agreement(tab); k*2*b < a*(b-1) {
			t.Fatalf("trial %d: a = %d, b = %d, k = %d", trial, a, b, k)
		}
	}
}

// The table of the figure of the judges: five judges, eight contestants, k = 4.
func TestFigure(t *testing.T) {
	cols := [][5]bool{
		{false, true, true, false, false}, {false, false, false, true, true}, {true, false, false, true, true},
		{false, true, false, false, true}, {false, false, true, false, true}, {false, true, false, true, false},
		{true, false, true, false, true}, {true, true, false, false, false},
	}
	tab := make([][]bool, 5)
	for j := range tab {
		for _, c := range cols {
			tab[j] = append(tab[j], c[j])
		}
	}
	if k := Agreement(tab); k != 4 {
		t.Fatalf("k = %d", k)
	}
}
