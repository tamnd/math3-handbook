package cartan

import "math/cmplx"

// The common slab of the two boxes is the segment from -i/2 to i/2, and the
// matrix is known at the distance less than 1 from it in each coordinate.
// In step k we give up the room 1/2^(k+2).

// node is a point of a path with its weight for the integral.
type node struct{ z, w complex128 }

// gauss has the nodes and weights of Gauss for five points on [-1, 1].
var gauss = [5][2]float64{
	{0, 0.5688888888888889},
	{-0.5384693101056831, 0.4786286704993665}, {0.5384693101056831, 0.4786286704993665},
	{-0.9061798459386640, 0.2369268850561891}, {0.9061798459386640, 0.2369268850561891},
}

// side returns nodes on the segment from a to b, in n equal pieces.
func side(a, b complex128, n int) []node {
	var p []node
	h := (b - a) / complex(float64(2*n), 0)
	for i := 0; i < n; i++ {
		mid := a + h*complex(float64(2*i+1), 0)
		for _, g := range gauss {
			p = append(p, node{mid + h*complex(g[0], 0), h * complex(g[1], 0)})
		}
	}
	return p
}

// path is the edge of a rectangle around the slab. The left side comes first.
type path struct{ left, rest []node }

func rectangle(r float64, n int) path {
	a, b := complex(-r, -0.5-r), complex(r, -0.5-r)
	c, d := complex(r, 0.5+r), complex(-r, 0.5+r)
	rest := append(side(a, b, n), side(b, c, n)...)
	return path{side(d, a, n), append(rest, side(c, d, n)...)}
}

func integral(p []node, g []Matrix, z complex128) Matrix {
	var sum Matrix
	for i, q := range p {
		sum = sum.Plus(q.w/(q.z-z)/complex(0, 2*cmplx.Phase(-1)), g[i])
	}
	return sum
}

// BoxErrors runs the iteration with the integrals over the sides of the
// rectangles and returns the largest values of |M_k - I| at the nodes.
func BoxErrors(f func(z complex128) Matrix, steps, n int) []float64 {
	var paths []path
	s := 1.0
	for k := 0; k <= steps; k++ {
		eta := 1 / float64(int(4)<<k)
		paths = append(paths, rectangle(s-eta/2, n))
		s -= eta
	}
	values := func(p []node) []Matrix {
		M := make([]Matrix, len(p))
		for i := range M {
			M[i] = f(p[i].z)
		}
		return M
	}
	left, rest := make([][]Matrix, steps+1), make([][]Matrix, steps+1)
	for k, p := range paths {
		left[k], rest[k] = values(p.left), values(p.rest)
	}
	var errors []float64
	for k, p := range paths {
		all := append(append([]Matrix{}, left[k]...), rest[k]...)
		errors = append(errors, Error(all))
		gl, gr := minusI(left[k]), minusI(rest[k])
		update := func(q []node, M []Matrix) {
			for i := range M {
				x := I.Plus(1, integral(p.rest, gr, q[i].z)).Inverse()
				y := I.Plus(1, integral(p.left, gl, q[i].z)).Inverse()
				M[i] = x.Times(M[i]).Times(y)
			}
		}
		for l := k + 1; l <= steps; l++ {
			update(paths[l].left, left[l])
			update(paths[l].rest, rest[l])
		}
	}
	return errors
}

func minusI(M []Matrix) []Matrix {
	g := make([]Matrix, len(M))
	for i := range M {
		g[i] = M[i].Plus(-1, I)
	}
	return g
}

// Entire is the matrix with the rows (1, t*e^z) and (t*cos z, 1 + t*z).
func Entire(t complex128) func(z complex128) Matrix {
	return func(z complex128) Matrix {
		return Matrix{{1, t * cmplx.Exp(z)}, {t * cmplx.Cos(z), 1 + t*z}}
	}
}
