package tori

import (
	"errors"
	"fmt"
	"math"
	"math/rand"

	"github.com/tamnd/math3-handbook/examples/A1/jacobi"
	"github.com/tamnd/math3-handbook/examples/A2/cmat"
)

// ErrBadElement reports a random element for which the algorithm fails.
var ErrBadElement = errors.New("tori: choose another random element")

// A Torus is a maximal abelian subalgebra t with its roots. The matrices H are
// an orthonormal basis of t. The root number k takes the value Roots[k][j] on
// the element -i H[j] of it.
type Torus struct {
	H     []cmat.Matrix
	Roots [][]float64
}

// MaximalTorus finds a maximal abelian subalgebra of the Lie algebra with the
// given orthonormal basis, as the null space of ad X for a random X.
func MaximalTorus(r *rand.Rand, basis []cmat.Matrix) (Torus, error) {
	d := len(basis)
	c := make([]float64, d)
	for i := range c {
		c[i] = r.NormFloat64()
	}
	a := adjoint(combine(c, basis), basis)
	square := make(jacobi.Matrix, d)
	for i := range square {
		square[i] = make([]float64, d)
		for j := range square[i] {
			square[i][j] = -dot(a[i], a[j]) // (ad X)^2 = -A A^T
		}
	}
	values, v, _ := jacobi.Eigen(square, 1e-15)
	column := func(k int) []float64 {
		x := make([]float64, d)
		for i := range x {
			x[i] = v[i][k]
		}
		return x
	}
	var t Torus
	// region torus
	var used [][]float64
	for k, value := range values {
		if math.Abs(value) < 1e-9 { // the null space of ad X
			used = append(used, column(k))
			t.H = append(t.H, combine(column(k), basis))
		}
	}
	for len(used) < d {
		y := largest(v, used) // a unit vector of a plane that ad X keeps
		z := apply(a, y)
		scale(z, 1/length(z))
		used = append(used, y, z)
		root := make([]float64, len(t.H))
		for j, h := range t.H {
			hy := bracket(h, combine(y, basis))
			root[j] = inner(combine(z, basis), hy) // [H_j, y] = root[j] z
		}
		t.Roots = append(t.Roots, root, negative(root))
	}
	// endregion
	return t, t.check(basis)
}

func negative(x []float64) []float64 {
	y := make([]float64, len(x))
	for i := range x {
		y[i] = -x[i]
	}
	return y
}

// check tests that the H[j] commute and that ad H[j]^2 has the eigenvalues
// -Roots[k][j]^2, by the trace.
func (t Torus) check(basis []cmat.Matrix) error {
	for j, h := range t.H {
		for _, g := range t.H {
			if b := bracket(h, g); inner(b, b) > 1e-20 {
				return ErrBadElement
			}
		}
		var s float64
		for _, row := range adjoint(h, basis) {
			s += dot(row, row)
		}
		for _, root := range t.Roots {
			s -= root[j] * root[j]
		}
		if math.Abs(s) > 1e-9 {
			return ErrBadElement
		}
	}
	return nil
}

// Integer returns beta(alpha^vee) = 2 (beta, alpha)/(alpha, alpha).
func Integer(beta, alpha []float64) float64 { return 2 * dot(beta, alpha) / dot(alpha, alpha) }

// WeylOrder counts the permutations of the roots that the reflections
// generate.
func (t Torus) WeylOrder() int {
	if len(t.Roots) == 0 {
		return 1
	}
	// region weyl
	n := len(t.Roots)
	reflections := make([][]int, n) // as permutations of the roots
	for a, alpha := range t.Roots {
		reflections[a] = make([]int, n)
		for b, beta := range t.Roots {
			image := append([]float64(nil), beta...)
			for i := range image {
				image[i] -= Integer(beta, alpha) * alpha[i]
			}
			reflections[a][b] = nearest(t.Roots, image)
		}
	}
	start := make([]int, n)
	for i := range start {
		start[i] = i
	}
	seen := map[string]bool{fmt.Sprint(start): true}
	for queue := [][]int{start}; len(queue) > 0; queue = queue[1:] {
		for _, s := range reflections {
			w := make([]int, n) // first queue[0], then s
			for i, b := range queue[0] {
				w[i] = s[b]
			}
			if key := fmt.Sprint(w); !seen[key] {
				seen[key] = true
				queue = append(queue, w)
			}
		}
	}
	// endregion
	return len(seen)
}

// nearest returns the index of the root that is nearest to x.
func nearest(roots [][]float64, x []float64) int {
	best, index := math.Inf(1), 0
	for k, r := range roots {
		var s float64
		for i := range r {
			s += (r[i] - x[i]) * (r[i] - x[i])
		}
		if s < best {
			best, index = s, k
		}
	}
	return index
}
