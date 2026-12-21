// Package nonconvex has the programs of Chapter 12 of C4: gradient descent stopped at an ε-stationary point, the
// saddle example ½x² − ½y² + ¼y⁴ with Newton's method beside it, perturbed gradient descent, Piyavskii's algorithm
// for a Lipschitz function of one variable, branch and bound for a small integer program with the linear
// relaxations solved by the simplex method of Chapter 5, and the power method with gradient ascent on the Rayleigh
// quotient. Random starts come from the generator SplitMix64 of examples/C4/proximal, which the figure programs in
// figs/C4 copy.
package nonconvex

import (
	"math"
	"math/big"
	"sort"

	"github.com/tamnd/math3-handbook/examples/C4/proximal"
	"github.com/tamnd/math3-handbook/examples/C4/simplex"
)

// Norm returns the Euclidean norm of x.
func Norm(x []float64) float64 { return math.Sqrt(proximal.Dot(x, x)) }

// GD runs gradient descent with the fixed step t from x0 and stops at the first iterate with ‖∇f(x)‖ ≤ eps, or
// after limit steps. It returns the last iterate and the number of steps.
func GD(grad func([]float64) []float64, x0 []float64, t, eps float64, limit int) ([]float64, int) {
	x := append([]float64(nil), x0...)
	for k := 0; k < limit; k++ {
		// region gd-stationary
		g := grad(x)
		if Norm(g) <= eps {
			return x, k
		}
		for i := range x {
			x[i] -= t * g[i]
		}
		// endregion
	}
	return x, limit
}

// Saddle is f(x, y) = ½x² − ½y² + ¼y⁴, with a strict saddle at 0 and minima at (0, ±1).
func Saddle(p []float64) float64 {
	x, y := p[0], p[1]
	return x*x/2 - y*y/2 + y*y*y*y/4
}

// SaddleGrad is the gradient (x, y³ − y) of Saddle.
func SaddleGrad(p []float64) []float64 { return []float64{p[0], p[1]*p[1]*p[1] - p[1]} }

// Run is gradient descent on Saddle from p with the step t, stopped at ‖∇f‖ ≤ eps. It returns the last point, the
// number of steps, and the number of iterates in the disc of radius ½ about the saddle.
func Run(p []float64, t, eps float64, limit int) (x []float64, k, near int) {
	x = append([]float64(nil), p...)
	for k = 0; k < limit; k++ {
		if Norm(x) < 0.5 {
			near++
		}
		g := SaddleGrad(x)
		if Norm(g) <= eps {
			return x, k, near
		}
		x[0] -= t * g[0]
		x[1] -= t * g[1]
	}
	return x, limit, near
}

// NewtonSaddle runs k steps of Newton's method for minimization on Saddle from p. The Hessian is diag(1, 3y² − 1),
// so the step is (x, (y³ − y)/(3y² − 1)).
func NewtonSaddle(p []float64, k int) []float64 {
	x, y := p[0], p[1]
	for i := 0; i < k; i++ {
		x, y = 0, y-(y*y*y-y)/(3*y*y-1)
	}
	return []float64{x, y}
}

// PGD holds the parameters of perturbed gradient descent: the step, the gradient threshold Eps, the radius of the
// perturbation, the decrease Drop that a perturbation must bring within Wait steps, and a limit on the steps.
type PGD struct {
	Step, Eps, Radius, Drop float64
	Wait, Limit             int
}

// Run runs perturbed gradient descent from x0. When ‖∇f(x)‖ ≤ Eps and no perturbation was made in the last Wait
// steps, it adds a point drawn uniformly from the ball of radius Radius. If Wait steps after a perturbation f has not
// fallen by Drop below its value at the perturbation, it stops and returns the point of the perturbation. It returns
// that point, the number of steps and the number of perturbations.
func (p PGD) Run(f func([]float64) float64, grad func([]float64) []float64, x0 []float64, r *proximal.Rand) ([]float64, int, int) {
	n := len(x0)
	x := append([]float64(nil), x0...)
	var base []float64
	last, kicks, fbase := -p.Wait-1, 0, 0.0
	for k := 0; k < p.Limit; k++ {
		// region perturbed
		if k-last == p.Wait && f(x) > fbase-p.Drop {
			return base, k, kicks // the perturbation did not help: base is nearly second-order stationary
		}
		g := grad(x)
		if Norm(g) <= p.Eps && k-last > p.Wait {
			base, fbase, last = append([]float64(nil), x...), f(x), k
			kicks++
			u := make([]float64, n)
			for { // a uniform point of the unit ball, by rejection from the cube
				for i := range u {
					u[i] = r.Uniform()
				}
				if Norm(u) <= 1 {
					break
				}
			}
			for i := range x {
				x[i] += p.Radius * u[i]
			}
			continue
		}
		for i := range x {
			x[i] -= p.Step * g[i]
		}
		// endregion
	}
	return x, p.Limit, kicks
}

// Piyavskii minimizes a function f with the Lipschitz constant L on [a, b]. It keeps the evaluated points in order,
// and the sawtooth lower bound max_i (f(x_i) − L|x − x_i|) has on [x_i, x_{i+1}] its least value at
// (x_i + x_{i+1})/2 + (f(x_i) − f(x_{i+1}))/(2L). It evaluates f at the least point of the sawtooth until the best
// value found is within eps of the least value of the sawtooth. It returns the best point and value, the least value
// of the sawtooth, and the evaluated points in the order of evaluation.
func Piyavskii(f func(float64) float64, a, b, L, eps float64, limit int) (xbest, fbest, lower float64, pts []float64) {
	type node struct{ x, y float64 }
	nodes := []node{{a, f(a)}, {b, f(b)}}
	pts = []float64{a, b}
	for len(pts) < limit {
		// region piyavskii
		xbest, fbest = nodes[0].x, nodes[0].y
		for _, q := range nodes {
			if q.y < fbest {
				xbest, fbest = q.x, q.y
			}
		}
		lower, s := math.Inf(1), 0
		for i := 0; i+1 < len(nodes); i++ {
			l := (nodes[i].y+nodes[i+1].y)/2 - L*(nodes[i+1].x-nodes[i].x)/2
			if l < lower {
				lower, s = l, i
			}
		}
		if fbest-lower <= eps {
			return xbest, fbest, lower, pts
		}
		x := (nodes[s].x+nodes[s+1].x)/2 + (nodes[s].y-nodes[s+1].y)/(2*L)
		nodes = append(nodes, node{x, f(x)})
		sort.Slice(nodes, func(i, j int) bool { return nodes[i].x < nodes[j].x })
		pts = append(pts, x)
		// endregion
	}
	return xbest, fbest, lower, pts
}

// Node is a node of a branch and bound tree: its parent (−1 at the root), the bounds lo ≤ x_j ≤ hi on the integer
// variables (hi < 0 for no upper bound), the solution and value of its linear relaxation when it is feasible, and
// its fate: "integer", "bound", "infeasible" or "branch".
type Node struct {
	Parent int
	Lo, Hi []int64
	Feas   bool
	X      []*big.Rat
	Value  *big.Rat
	Fate   string
}

// BranchBound maximizes ⟨c, x⟩ over the integer points x ≥ 0 with Ax ≤ b, by depth-first branch and bound. Each node
// solves its relaxation, the linear program with the bounds of the node, by the two-phase simplex method in exact
// arithmetic, after slack variables bring it to standard form. A node is pruned when its relaxation is infeasible,
// when its value is not above the best integer value found, or when its solution is an integer point; otherwise it
// branches on the first fractional variable x_j = v into x_j ≤ ⌊v⌋, explored first, and x_j ≥ ⌈v⌉. It returns the
// best point and value and the nodes in the order of exploration.
func BranchBound(A [][]int64, b, c []int64) (best []*big.Rat, value *big.Rat, tree []Node) {
	n := len(c)
	type item struct {
		parent int
		lo, hi []int64
	}
	lo0, hi0 := make([]int64, n), make([]int64, n)
	for j := range hi0 {
		hi0[j] = -1
	}
	stack := []item{{-1, lo0, hi0}}
	for len(stack) > 0 {
		// region branch-bound
		it := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		x, v, ok := relax(A, b, c, it.lo, it.hi)
		nd := Node{Parent: it.parent, Lo: it.lo, Hi: it.hi, Feas: ok, X: x, Value: v}
		id := len(tree)
		j := -1
		switch {
		case !ok:
			nd.Fate = "infeasible"
		case value != nil && v.Cmp(value) <= 0:
			nd.Fate = "bound"
		default:
			for k := 0; k < n && j < 0; k++ {
				if !x[k].IsInt() {
					j = k
				}
			}
			if j < 0 {
				nd.Fate = "integer"
				best, value = x, v
			} else {
				nd.Fate = "branch"
			}
		}
		tree = append(tree, nd)
		if j >= 0 {
			fl := new(big.Int).Quo(x[j].Num(), x[j].Denom()).Int64() // ⌊x_j⌋, as x_j > 0
			down, up := append([]int64(nil), it.hi...), append([]int64(nil), it.lo...)
			down[j], up[j] = fl, fl+1
			stack = append(stack, item{id, up, it.hi}, item{id, it.lo, down}) // x_j ≤ ⌊v⌋ is popped first
		}
		// endregion
	}
	return best, value, tree
}

// relax solves the linear relaxation max ⟨c, x⟩ subject to Ax ≤ b, lo ≤ x ≤ hi (no upper bound where hi_j < 0),
// x ≥ 0, in standard form with one slack variable for each row of A, each upper bound and each positive lower bound.
func relax(A [][]int64, b, c []int64, lo, hi []int64) ([]*big.Rat, *big.Rat, bool) {
	n := len(c)
	var rows [][]int64
	var rhs, sign []int64
	for i := range A {
		rows, rhs, sign = append(rows, A[i]), append(rhs, b[i]), append(sign, 1)
	}
	for j := 0; j < n; j++ {
		e := make([]int64, n)
		e[j] = 1
		if hi[j] >= 0 {
			rows, rhs, sign = append(rows, e), append(rhs, hi[j]), append(sign, 1)
		}
		if lo[j] > 0 {
			rows, rhs, sign = append(rows, e), append(rhs, lo[j]), append(sign, -1)
		}
	}
	m := len(rows)
	M := make([][]int64, m)
	for i := range rows {
		M[i] = make([]int64, n+m)
		copy(M[i], rows[i])
		M[i][n+i] = sign[i] // a slack for ≤, a surplus for ≥
	}
	cost := make([]int64, n+m)
	for j := 0; j < n; j++ {
		cost[j] = -c[j] // maximize ⟨c, x⟩ by minimizing ⟨−c, x⟩
	}
	st, tab, _, _ := simplex.TwoPhase(simplex.Ints(M), simplex.Vec(rhs), simplex.Vec(cost), simplex.Bland, 1000)
	if st != simplex.Optimal {
		return nil, nil, false
	}
	return tab.Point()[:n], new(big.Rat).Neg(tab.Value()), true
}

// Rayleigh returns the Rayleigh quotient ⟨x, Ax⟩/⟨x, x⟩.
func Rayleigh(A [][]float64, x []float64) float64 {
	return proximal.Dot(x, mul(A, x)) / proximal.Dot(x, x)
}

func mul(A [][]float64, x []float64) []float64 {
	y := make([]float64, len(A))
	for i := range A {
		y[i] = proximal.Dot(A[i], x)
	}
	return y
}

func unit(x []float64) []float64 {
	s := Norm(x)
	for i := range x {
		x[i] /= s
	}
	return x
}

// Power runs the power method x ← Ax/‖Ax‖ from x0 until ‖Ax − R(x)x‖ ≤ tol. It returns R(x), x and the steps.
func Power(A [][]float64, x0 []float64, tol float64, limit int) (float64, []float64, int) {
	x := unit(append([]float64(nil), x0...))
	for k := 0; k < limit; k++ {
		// region power
		y := mul(A, x)
		r := proximal.Dot(x, y)
		res := 0.0
		for i := range y {
			res += (y[i] - r*x[i]) * (y[i] - r*x[i])
		}
		if math.Sqrt(res) <= tol {
			return r, x, k
		}
		x = unit(y)
		// endregion
	}
	return Rayleigh(A, x), x, limit
}

// Ascent runs gradient ascent on the Rayleigh quotient over the unit sphere: x ← (x + t·2(Ax − R(x)x))/‖·‖, from x0
// until ‖Ax − R(x)x‖ ≤ tol. It returns R(x), x and the steps.
func Ascent(A [][]float64, x0 []float64, t, tol float64, limit int) (float64, []float64, int) {
	x := unit(append([]float64(nil), x0...))
	for k := 0; k < limit; k++ {
		y := mul(A, x)
		r := proximal.Dot(x, y)
		g := make([]float64, len(x))
		for i := range g {
			g[i] = 2 * (y[i] - r*x[i])
		}
		if Norm(g)/2 <= tol {
			return r, x, k
		}
		for i := range x {
			x[i] += t * g[i]
		}
		x = unit(x)
	}
	return Rayleigh(A, x), x, limit
}
