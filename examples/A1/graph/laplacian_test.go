package graph

import (
	"math"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A1/rref"
)

// The square with one diagonal of Chapter 3, vertices 1 to 4 as 0 to 3.
var square = []Edge{{0, 1}, {1, 2}, {2, 3}, {3, 0}, {0, 2}}

func TestLaplacianSquare(t *testing.T) {
	l := Laplacian(4, square)
	want := Matrix{{3, -1, -1, -1}, {-1, 2, -1, 0}, {-1, -1, 3, -1}, {-1, 0, -1, 2}}
	for i := range want {
		for j := range want[i] {
			if l[i][j] != want[i][j] {
				t.Fatalf("L = %v, want %v", l, want)
			}
		}
	}
	// L = B^T B
	b := Incidence(4, square)
	for i := range 4 {
		for j := range 4 {
			s := 0.0
			for k := range b {
				s += b[k][i] * b[k][j]
			}
			if s != l[i][j] {
				t.Errorf("(B^T B)[%d][%d] = %v, want %v", i, j, s, l[i][j])
			}
		}
	}
	// the eigenvectors of Section 9.3: 0 for 1, 2 for (0,1,0,-1), 4 for (1,0,-1,0) and (1,-1,1,-1)
	vecs := map[float64][][]float64{0: {{1, 1, 1, 1}}, 2: {{0, 1, 0, -1}}, 4: {{1, 0, -1, 0}, {1, -1, 1, -1}}}
	for lam, vs := range vecs {
		for _, v := range vs {
			for i := range 4 {
				s := 0.0
				for j := range 4 {
					s += l[i][j] * v[j]
				}
				if s != lam*v[i] {
					t.Errorf("L%v is not %v times it", v, lam)
				}
			}
		}
	}
}

// x^T L x is the sum over the edges, and the number of components is the
// dimension of the null space of L, on random graphs.
func TestFormAndComponents(t *testing.T) {
	r := rand.New(rand.NewSource(9))
	for range 200 {
		n := 2 + r.Intn(9)
		var edges []Edge
		for i := range n {
			for j := i + 1; j < n; j++ {
				if r.Float64() < 0.2 {
					edges = append(edges, Edge{i, j})
				}
			}
		}
		l := Laplacian(n, edges)
		x := make([]float64, n)
		for i := range x {
			x[i] = r.NormFloat64()
		}
		q := 0.0
		for i := range n {
			for j := range n {
				q += x[i] * l[i][j] * x[j]
			}
		}
		if math.Abs(q-Form(x, edges)) > 1e-9 {
			t.Fatalf("x^T L x = %v, but the sum over the edges is %v", q, Form(x, edges))
		}
		c, comp := Components(n, edges)
		pivots, _ := rref.PivotColumns(rref.Matrix(l), 1e-9)
		if n-len(pivots) != c {
			t.Fatalf("%d components, but N(L) has dimension %d", c, n-len(pivots))
		}
		// the indicator vector of each component is in N(L)
		for k := range c {
			for i := range n {
				s := 0.0
				for j := range n {
					if comp[j] == k {
						s += l[i][j]
					}
				}
				if s != 0 {
					t.Fatalf("L times the indicator of component %d is not 0", k)
				}
			}
		}
	}
}
