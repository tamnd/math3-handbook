// Package convex has the programs of Chapter 1 of C4: the projections onto a box, a ball and the standard simplex,
// the convex hull of points in the plane by Andrew's monotone chain, the vertices of a small polyhedron by the
// enumeration of active sets in exact rational arithmetic, and the projection onto a finitely generated cone by
// nonnegative least squares, which gives a Farkas certificate when a system Ax = b, x ≥ 0 has no solution.
// Later chapters of C4 import this package.
package convex

import (
	"math"
	"math/big"
	"sort"
)

// Dot returns the inner product of x and y.
func Dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

// Norm2 returns the Euclidean norm of x.
func Norm2(x []float64) float64 { return math.Sqrt(Dot(x, x)) }

// ProjectBox returns the nearest point to y in the box lo ≤ x ≤ hi, coordinate by coordinate.
func ProjectBox(y, lo, hi []float64) []float64 {
	// region project-box-ball
	x := make([]float64, len(y))
	for i, v := range y {
		x[i] = math.Min(math.Max(v, lo[i]), hi[i]) // clip each coordinate to [lo_i, hi_i]
	}
	// endregion
	return x
}

// ProjectBall returns the nearest point to y in the closed ball with centre c and radius r.
func ProjectBall(y, c []float64, r float64) []float64 {
	d := make([]float64, len(y))
	for i := range y {
		d[i] = y[i] - c[i]
	}
	nd := Norm2(d)
	x := make([]float64, len(y))
	for i := range y {
		if nd <= r {
			x[i] = y[i] // y is in the ball
		} else {
			x[i] = c[i] + r*d[i]/nd // move y along the ray from c to the sphere
		}
	}
	return x
}

// ProjectSimplex returns the nearest point to y in the standard simplex {x : x ≥ 0, x₁ + ... + xₙ = 1}. The answer is
// x_i = max(y_i − τ, 0), and the threshold τ is found from the sorted coordinates in O(n log n) operations.
func ProjectSimplex(y []float64) []float64 {
	// region project-simplex
	n := len(y)
	u := append([]float64(nil), y...)
	sort.Sort(sort.Reverse(sort.Float64Slice(u))) // u₁ ≥ u₂ ≥ ... ≥ uₙ
	sum, tau := 0.0, 0.0
	for k := 1; k <= n; k++ {
		sum += u[k-1]
		t := (sum - 1) / float64(k) // the threshold if the k largest coordinates stay positive
		if u[k-1]-t > 0 {
			tau = t // the largest such k gives τ
		}
	}
	x := make([]float64, n)
	for i, v := range y {
		x[i] = math.Max(v-tau, 0)
	}
	// endregion
	return x
}

// Point is a point of the plane.
type Point struct{ X, Y float64 }

// cross returns the z-component of (a − o) × (b − o): positive when o, a, b turn counterclockwise.
func cross(o, a, b Point) float64 { return (a.X-o.X)*(b.Y-o.Y) - (a.Y-o.Y)*(b.X-o.X) }

// Hull2D returns the vertices of the convex hull of the points in counterclockwise order, starting from the lowest
// point on the left, by Andrew's monotone chain. Points on an edge between two vertices are left out.
func Hull2D(pts []Point) []Point {
	// region hull-2d
	p := append([]Point(nil), pts...)
	sort.Slice(p, func(i, j int) bool { return p[i].X < p[j].X || (p[i].X == p[j].X && p[i].Y < p[j].Y) })
	if len(p) < 3 {
		return p
	}
	h := make([]Point, 0, 2*len(p))
	for _, q := range p { // the lower hull, from left to right
		for len(h) >= 2 && cross(h[len(h)-2], h[len(h)-1], q) <= 0 {
			h = h[:len(h)-1] // the last point is not a left turn: drop it
		}
		h = append(h, q)
	}
	lower := len(h) + 1
	for i := len(p) - 2; i >= 0; i-- { // the upper hull, from right to left
		for len(h) >= lower && cross(h[len(h)-2], h[len(h)-1], p[i]) <= 0 {
			h = h[:len(h)-1]
		}
		h = append(h, p[i])
	}
	// endregion
	return h[:len(h)-1] // the last point is the first one again
}

// Vertices returns the extreme points of the polyhedron {x ∈ ℝⁿ : Ax ≤ b}, with A of size m × n, in exact rational
// arithmetic. For each set of n rows it solves the n equations of those rows; when the rows are linearly independent
// and the solution satisfies all m inequalities, the solution is a vertex. The work is C(m, n) solves of n × n systems,
// so the method suits small polyhedra only. Each vertex is listed once, in the order in which it is found.
func Vertices(A [][]int64, b []int64) [][]*big.Rat {
	m, n := len(A), len(A[0])
	var out [][]*big.Rat
	seen := map[string]bool{}
	// region vertices
	idx := make([]int, n)
	var choose func(start, depth int)
	choose = func(start, depth int) {
		if depth == n {
			x := solveRows(A, b, idx) // the point where the n chosen constraints are active
			if x == nil || !feasible(A, b, x) {
				return // the rows are dependent, or the point is outside the polyhedron
			}
			if k := key(x); !seen[k] {
				seen[k] = true
				out = append(out, x)
			}
			return
		}
		for i := start; i < m; i++ {
			idx[depth] = i
			choose(i+1, depth+1)
		}
	}
	choose(0, 0)
	// endregion
	return out
}

// solveRows solves the square system formed by the rows idx of Ax = b by Gauss-Jordan elimination over the
// rationals, and returns nil when those rows are linearly dependent.
func solveRows(A [][]int64, b []int64, idx []int) []*big.Rat {
	n := len(idx)
	M := make([][]*big.Rat, n)
	for r, i := range idx {
		M[r] = make([]*big.Rat, n+1)
		for j := 0; j < n; j++ {
			M[r][j] = big.NewRat(A[i][j], 1)
		}
		M[r][n] = big.NewRat(b[i], 1)
	}
	for c := 0; c < n; c++ {
		p := -1
		for r := c; r < n; r++ {
			if M[r][c].Sign() != 0 {
				p = r
				break
			}
		}
		if p < 0 {
			return nil
		}
		M[c], M[p] = M[p], M[c]
		inv := new(big.Rat).Inv(M[c][c])
		for j := c; j <= n; j++ {
			M[c][j] = new(big.Rat).Mul(M[c][j], inv)
		}
		for r := 0; r < n; r++ {
			if r == c || M[r][c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Set(M[r][c])
			for j := c; j <= n; j++ {
				M[r][j] = new(big.Rat).Sub(M[r][j], new(big.Rat).Mul(f, M[c][j]))
			}
		}
	}
	x := make([]*big.Rat, n)
	for i := range x {
		x[i] = M[i][n]
	}
	return x
}

// feasible reports whether Ax ≤ b holds exactly.
func feasible(A [][]int64, b []int64, x []*big.Rat) bool {
	for i := range A {
		s := new(big.Rat)
		for j := range x {
			s.Add(s, new(big.Rat).Mul(big.NewRat(A[i][j], 1), x[j]))
		}
		if s.Cmp(big.NewRat(b[i], 1)) > 0 {
			return false
		}
	}
	return true
}

func key(x []*big.Rat) string {
	s := ""
	for _, v := range x {
		s += v.RatString() + ","
	}
	return s
}

// Active returns the rows of Ax ≤ b that hold with equality at x.
func Active(A [][]int64, b []int64, x []*big.Rat) []int {
	var act []int
	for i := range A {
		s := new(big.Rat)
		for j := range x {
			s.Add(s, new(big.Rat).Mul(big.NewRat(A[i][j], 1), x[j]))
		}
		if s.Cmp(big.NewRat(b[i], 1)) == 0 {
			act = append(act, i)
		}
	}
	return act
}

// col returns the column j of the m × k matrix A, stored by rows.
func col(A [][]float64, j int) []float64 {
	c := make([]float64, len(A))
	for i := range A {
		c[i] = A[i][j]
	}
	return c
}

// mulVec returns Ax.
func mulVec(A [][]float64, x []float64) []float64 {
	y := make([]float64, len(A))
	for i := range A {
		y[i] = Dot(A[i], x)
	}
	return y
}

// lsq returns the least squares solution z of A_P z ≈ b over the columns in P, by the normal equations and Gaussian
// elimination with partial pivoting; the columns in P are assumed linearly independent. The result has length k,
// with zeros outside P.
func lsq(A [][]float64, b []float64, P []int, k int) []float64 {
	p := len(P)
	G := make([][]float64, p)
	for r := 0; r < p; r++ {
		G[r] = make([]float64, p+1)
		cr := col(A, P[r])
		for c := 0; c < p; c++ {
			G[r][c] = Dot(cr, col(A, P[c]))
		}
		G[r][p] = Dot(cr, b)
	}
	for c := 0; c < p; c++ {
		piv := c
		for r := c + 1; r < p; r++ {
			if math.Abs(G[r][c]) > math.Abs(G[piv][c]) {
				piv = r
			}
		}
		G[c], G[piv] = G[piv], G[c]
		for r := c + 1; r < p; r++ {
			f := G[r][c] / G[c][c]
			for j := c; j <= p; j++ {
				G[r][j] -= f * G[c][j]
			}
		}
	}
	zp := make([]float64, p)
	for r := p - 1; r >= 0; r-- {
		s := G[r][p]
		for j := r + 1; j < p; j++ {
			s -= G[r][j] * zp[j]
		}
		zp[r] = s / G[r][r]
	}
	z := make([]float64, k)
	for r, j := range P {
		z[j] = zp[r]
	}
	return z
}

// NNLS returns x ≥ 0 that minimizes ‖Ax − b‖, by the active set method of Lawson and Hanson. Then p = Ax is the
// projection of b onto the cone generated by the columns of A, and r = b − p is the residual. The method assumes that
// each set of columns it uses is linearly independent, which holds for the small examples of the chapter.
func NNLS(A [][]float64, b []float64, tol float64) (x, r []float64) {
	k := len(A[0])
	x = make([]float64, k)
	// region nnls-cone
	inP := make([]bool, k)
	for iter := 0; iter < 3*k+10; iter++ {
		r = sub(b, mulVec(A, x))
		w := make([]float64, k) // w = Aᵀr, the slopes of ‖Ax − b‖²/2 downhill
		for j := range w {
			w[j] = Dot(col(A, j), r)
		}
		j, best := -1, tol
		for i := range w {
			if !inP[i] && w[i] > best {
				j, best = i, w[i]
			}
		}
		if j < 0 {
			break // Aᵀr ≤ tol: x is optimal
		}
		inP[j] = true // free the column with the steepest slope
		for {
			P := members(inP)
			z := lsq(A, b, P, k) // the best point with only the columns of P
			ok := true
			for _, i := range P {
				if z[i] <= tol {
					ok = false
				}
			}
			if ok {
				x = z
				break
			}
			alpha := 1.0 // step from x toward z until a coordinate reaches 0
			for _, i := range P {
				if z[i] <= tol {
					alpha = math.Min(alpha, x[i]/(x[i]-z[i]))
				}
			}
			for _, i := range P {
				x[i] += alpha * (z[i] - x[i])
				if x[i] <= tol {
					x[i], inP[i] = 0, false
				}
			}
		}
	}
	r = sub(b, mulVec(A, x))
	// endregion
	return x, r
}

func sub(a, b []float64) []float64 {
	c := make([]float64, len(a))
	for i := range a {
		c[i] = a[i] - b[i]
	}
	return c
}

func members(in []bool) []int {
	var P []int
	for i, v := range in {
		if v {
			P = append(P, i)
		}
	}
	return P
}

// Farkas decides whether Ax = b has a solution x ≥ 0. It projects b onto the cone of the columns of A. If the
// residual r is 0 (up to tol), it returns the solution x. Otherwise y = −r satisfies Aᵀy ≥ 0 and bᵀy = −‖r‖² < 0,
// and it returns this certificate y.
func Farkas(A [][]float64, b []float64, tol float64) (solvable bool, x, y []float64) {
	x, r := NNLS(A, b, tol)
	if Norm2(r) <= tol*math.Max(1, Norm2(b)) {
		return true, x, nil
	}
	y = make([]float64, len(r))
	for i := range r {
		y[i] = -r[i]
	}
	return false, nil, y
}
