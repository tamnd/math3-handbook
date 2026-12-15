package catalan

import (
	"math/rand"
	"testing"
)

// catalanNumbers holds C_0, ..., C_10.
var catalanNumbers = []int{1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862, 16796}

// crosses reports whether the diagonals (a, b) and (c, d) of a convex polygon cross inside it.
func crosses(a, b, c, d int) bool {
	return (a < c && c < b && b < d) || (c < a && a < d && d < b)
}

func TestBijections(t *testing.T) {
	for n := 0; n <= 10; n++ {
		words := Dycks(n)
		if len(words) != catalanNumbers[n] {
			t.Fatalf("n = %d: %d Dyck words, want %d", n, len(words), catalanNumbers[n])
		}
		seen := map[string]bool{}
		for _, w := range words {
			if !IsDyck(w) {
				t.Fatalf("%s is not a Dyck word", w)
			}
			tree := Parse(w)
			if Size(tree) != n || Word(tree) != w {
				t.Fatalf("Word(Parse(%s)) = %s", w, Word(tree))
			}
			tri := Triangulate(tree)
			if len(tri) != n {
				t.Fatalf("%s: %d triangles, want %d", w, len(tri), n)
			}
			var diag [][2]int // the sides of the triangles that are not sides of the polygon
			for _, x := range tri {
				for _, e := range [][2]int{{x[0], x[1]}, {x[1], x[2]}, {x[0], x[2]}} {
					if e[1]-e[0] > 1 && !(e[0] == 0 && e[1] == n+1) {
						diag = append(diag, e)
					}
				}
			}
			for a := range diag {
				for b := range diag {
					if crosses(diag[a][0], diag[a][1], diag[b][0], diag[b][1]) {
						t.Fatalf("%s: the diagonals %v and %v cross", w, diag[a], diag[b])
					}
				}
			}
			key := ""
			for _, x := range tri {
				key += string(rune('a'+x[0])) + string(rune('a'+x[1])) + string(rune('a'+x[2]))
			}
			if seen[key] {
				t.Fatalf("%s: a triangulation met twice", w)
			}
			seen[key] = true
			back, ok := FromTriangulation(n, tri)
			if !ok || Word(back) != w {
				t.Fatalf("%s: back from the triangulation %v gives %s", w, tri, Word(back))
			}
		}
	}
}

func TestCycleLemma(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	steps := []int{1, 1, 1, 0, -1, -2, -3}
	for trial := 0; trial < 20000; trial++ {
		x := make([]int, 1+r.Intn(12))
		k := 0
		for i := range x {
			x[i] = steps[r.Intn(len(steps))]
			k += x[i]
		}
		if k < 1 {
			continue
		}
		if g := GoodStarts(x); len(g) != k {
			t.Fatalf("%v has sum %d and the good starts %v", x, k, g)
		}
	}
	// With a term above 1 the count can fail: 3, -1 has sum 2 and one good start.
	if g := GoodStarts([]int{3, -1}); len(g) != 1 {
		t.Fatalf("3, -1: good starts %v", g)
	}
}

// The ballot count: the words with a letters +1 and b letters -1, a > b, whose partial sums are all positive.
func TestBallot(t *testing.T) {
	for a := 1; a <= 9; a++ {
		for b := 0; b < a; b++ {
			good, all := 0, 0
			for mask := 0; mask < 1<<(a+b); mask++ {
				x, ones := make([]int, a+b), 0
				for i := range x {
					x[i] = -1
					if mask>>i&1 == 1 {
						x[i] = 1
						ones++
					}
				}
				if ones != a {
					continue
				}
				all++
				g := GoodStarts(x)
				if len(g) > 0 && g[0] == 0 {
					good++
				}
			}
			if good*(a+b) != (a-b)*all {
				t.Fatalf("a = %d, b = %d: %d good words of %d", a, b, good, all)
			}
		}
	}
}
