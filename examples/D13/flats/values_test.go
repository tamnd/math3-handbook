package flats

import (
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D13/matroid"
)

// The graphs of the chapter, with the vertices 0, 1, ... for the vertices 1, 2, ... of the text.
var (
	diamondEdges = [][2]int{{0, 1}, {0, 2}, {1, 2}, {1, 3}, {2, 3}}
	c4Edges      = [][2]int{{0, 1}, {1, 2}, {2, 3}, {0, 3}}
	chordalEdges = [][2]int{{0, 1}, {1, 2}, {2, 3}, {0, 3}, {0, 2}, {2, 4}, {3, 4}}
	wheelEdges   = [][2]int{{0, 1}, {0, 2}, {0, 3}, {0, 4}, {1, 2}, {2, 3}, {3, 4}, {1, 4}}
)

func k33() *matroid.Matroid {
	var e [][2]int
	for i := range 3 {
		for j := 3; j < 6; j++ {
			e = append(e, [2]int{i, j})
		}
	}
	return matroid.Graphic(6, e)
}

// TestValues checks the Whitney numbers and the characteristic polynomials that the chapter, its table and its
// solutions use. Each polynomial is a list of coefficients, the entry k for the power t^k.
func TestValues(t *testing.T) {
	cases := []struct {
		name string
		m    *matroid.Matroid
		W    []int
		chi  []int64
	}{
		{"M(K_4)", matroid.Graphic(4, Complete(4)), []int{1, 6, 7, 1}, Roots([]int64{1, 2, 3})},
		{"M(K_6)", matroid.Graphic(6, Complete(6)), []int{1, 15, 65, 90, 31, 1}, []int64{-120, 274, -225, 85, -15, 1}},
		{"Fano", matroid.Binary([]uint32{1, 2, 4, 3, 5, 6, 7}), []int{1, 7, 7, 1}, Roots([]int64{1, 2, 4})},
		{"non-Fano", nonFano(), []int{1, 7, 9, 1}, Roots([]int64{1, 3, 3})},
		{"C_4", matroid.Graphic(4, c4Edges), []int{1, 4, 6, 1}, []int64{-3, 6, -4, 1}},
		{"diamond", matroid.Graphic(4, diamondEdges), []int{1, 5, 6, 1}, Roots([]int64{1, 2, 2})},
		{"chordal", matroid.Graphic(5, chordalEdges), []int{1, 7, 15, 10, 1}, Roots([]int64{1, 2, 2, 2})},
		{"AG(2,3)", Vectors(3, AffinePoints(3, 2)), []int{1, 9, 12, 1}, Roots([]int64{1, 4, 4})},
		{"PG(3,2)", Vectors(2, Nonzero(2, 4)), []int{1, 15, 35, 15, 1}, Roots([]int64{1, 2, 4, 8})},
		{"Vamos", matroid.Vamos(), []int{1, 8, 28, 41, 1}, []int64{30, -51, 28, -8, 1}},
		{"wheel", matroid.Graphic(5, wheelEdges), []int{1, 8, 20, 13, 1}, []int64{14, -31, 24, -8, 1}},
		{"K_{3,3}", k33(), []int{1, 9, 36, 57, 24, 1}, []int64{-31, 78, -75, 36, -9, 1}},
	}
	for _, c := range cases {
		W, _ := Of(c.m).Whitney()
		if !slices.Equal(W, c.W) || !slices.Equal(CharPoly(c.m), c.chi) {
			t.Errorf("%s: W = %v, χ = %v", c.name, W, CharPoly(c.m))
		}
	}
	if !slices.Equal(Roots([]int64{1, 3, 3}), []int64{-9, 15, -7, 1}) || !slices.Equal(Roots([]int64{1, 2, 2}), []int64{-4, 8, -5, 1}) {
		t.Error("expanded products")
	}
	// The four-cycle: P(C_4, t) = (t - 1)^4 + (t - 1), and the roots of χ are not all real: χ = (t - 1)(t^2 - 3t + 3).
	if !slices.Equal(CharPoly(matroid.Graphic(4, c4Edges)), Mul([]int64{-1, 1}, []int64{3, -3, 1})) {
		t.Error("C_4 factors")
	}
	for k := range 6 {
		x := int64(k - 1)
		if Colorings(4, c4Edges, k) != x*x*x*x+x {
			t.Error("P(C_4)")
		}
	}
	// U_{2,n}: χ = (t - 1)(t - n + 1).
	for n := 2; n <= 7; n++ {
		if !slices.Equal(CharPoly(matroid.Uniform(2, n)), Roots([]int64{1, int64(n - 1)})) {
			t.Errorf("U_{2,%d}", n)
		}
	}
	// U_{k,n} for k < n: the flats are the sets with fewer than k elements and E.
	for n := 1; n <= 7; n++ {
		for k := 1; k < n; k++ {
			W, _ := Of(matroid.Uniform(k, n)).Whitney()
			for i := range k {
				if W[i] != binom(n, i) {
					t.Errorf("U_{%d,%d}", k, n)
				}
			}
			if W[k] != 1 {
				t.Error("one flat of rank k")
			}
		}
	}
	// The lattices of the matroids with three elements and rank 1 are all the chain with two elements; there are
	// three classes of such matroids.
	n := 0
	for _, m := range Classes(3) {
		if m.Rank() == 1 {
			n++
			if Of(m).N != 2 {
				t.Error("rank 1 lattice")
			}
		}
	}
	if n != 3 {
		t.Errorf("%d matroids of rank 1 on three elements", n)
	}
	// χ(M, 1) = 0 for every matroid with a nonempty ground set.
	for _, m := range matroids() {
		if m.N > 0 && Eval(CharPoly(m), 1) != 0 {
			t.Error("χ(M, 1) ≠ 0")
		}
	}
}

func binom(n, k int) int {
	b := 1
	for i := range k {
		b = b * (n - i) / (i + 1)
	}
	return b
}

// TestK4BrokenCircuits checks the example of Section 9.5: with the order 12 < 13 < 14 < 23 < 24 < 34 of the edges
// of K_4, in the lexicographic order and not in the order of Complete(4), the broken circuits of size 2 are four, and the
// numbers of sets with no broken circuit are 1, 6, 11, 6.
func TestK4BrokenCircuits(t *testing.T) {
	lex := [][2]int{{0, 1}, {0, 2}, {0, 3}, {1, 2}, {1, 3}, {2, 3}}
	m := matroid.Graphic(4, lex)
	two := 0
	for _, b := range BrokenCircuits(m) {
		if b.Len() == 2 {
			two++
		}
	}
	if two != 4 || !slices.Equal(NBC(m)[:4], []int64{1, 6, 11, 6}) {
		t.Errorf("K_4: %d broken circuits of size 2, NBC %v", two, NBC(m))
	}
}

// TestCompleteNBC checks the exercise on K_n: with the edges ordered by the larger end, a set has no broken circuit
// exactly when each vertex has at most one edge to a smaller vertex in it.
func TestCompleteNBC(t *testing.T) {
	for n := 1; n <= 6; n++ {
		e := Complete(n)
		m := matroid.Graphic(n, e)
		bc := BrokenCircuits(m)
		for a := range Set(1 << m.N) {
			down := make([]int, n)
			ok := true
			for i, x := range e {
				if a.Has(i) {
					down[x[1]]++
					if down[x[1]] > 1 {
						ok = false
					}
				}
			}
			if ok == HasBroken(a, bc) {
				t.Fatalf("K_%d: set %b", n, a)
			}
		}
	}
}

// TestSupersolvable checks the chains of modular elements of Section 9.6: B_n, the subspaces, Π_n, and the graphs
// with a simplicial vertex v, where E(G - v) is a modular flat.
func TestSupersolvable(t *testing.T) {
	for n := 1; n <= 5; n++ {
		if Of(matroid.Uniform(n, n)).ModularChain() == nil || Of(matroid.Graphic(n+1, Complete(n+1))).ModularChain() == nil {
			t.Error("B_n or Π_n")
		}
	}
	for _, pn := range [][2]int{{2, 2}, {2, 3}, {3, 2}, {2, 4}} {
		if Of(Vectors(pn[0], Nonzero(pn[0], pn[1]))).ModularChain() == nil {
			t.Error("subspaces")
		}
	}
	for _, g := range graphs() {
		nv, e := g[0].(int), g[1].([][2]int)
		m := matroid.Graphic(nv, e)
		if Loops(m) != 0 {
			continue
		}
		F := Of(m)
		adj := make([][]bool, nv)
		for v := range adj {
			adj[v] = make([]bool, nv)
		}
		for _, x := range e {
			adj[x[0]][x[1]], adj[x[1]][x[0]] = true, true
		}
		for v := range nv {
			simplicial := true
			for a := range nv {
				for b := range nv {
					if a != b && a != v && b != v && adj[v][a] && adj[v][b] && !adj[a][b] {
						simplicial = false
					}
				}
			}
			if !simplicial {
				continue
			}
			var s Set
			for i, x := range e {
				if x[0] != v && x[1] != v {
					s |= 1 << uint(i)
				}
			}
			if i := F.Index(s); i < 0 || !F.Modular(i) {
				t.Fatalf("E(G - v) is not a modular flat: %v, v = %d", e, v)
			}
		}
	}
}

// TestNearPencil checks that n points with n - 1 of them on one line have n lines, and the complete quadrilateral:
// M(K_4) has 6 points and 7 lines.
func TestNearPencil(t *testing.T) {
	for n := 3; n <= 7; n++ {
		vs := [][]int{{0, 0, 1}}
		for i := range n - 1 {
			vs = append(vs, []int{1, i, 0})
		}
		W, _ := Of(Vectors(7, vs)).Whitney()
		if W[1] != n || W[2] != n {
			t.Errorf("near pencil %d: %v", n, W)
		}
	}
}

// TestSymmetric checks the exercise: a modular geometric lattice has W_k = W_{r-k}.
func TestSymmetric(t *testing.T) {
	for _, m := range matroids() {
		L := Of(m).Lat
		mod := true
		for x := range L.N {
			mod = mod && L.Modular(x)
		}
		W, _ := L.Whitney()
		r := len(W) - 1
		for k := range W {
			if mod && W[k] != W[r-k] {
				t.Fatalf("modular but W = %v", W)
			}
		}
	}
}

// TestCoefficients checks the two theorems of Section 9.8 on the matroids of the tests: the absolute values of the
// coefficients of χ(M, t) form a log-concave sequence, and W_k ≤ W_{r-k} for k ≤ r/2.
func TestCoefficients(t *testing.T) {
	for _, m := range matroids() {
		c := CharPoly(m)
		for k := 1; k+1 < len(c); k++ {
			if c[k]*c[k] < c[k-1]*c[k+1] {
				t.Fatalf("not log-concave: %v", c)
			}
		}
		W, _ := Of(m).Whitney()
		r := len(W) - 1
		for k := 0; 2*k <= r; k++ {
			if W[k] > W[r-k] {
				t.Fatalf("not top heavy: %v", W)
			}
		}
	}
}
