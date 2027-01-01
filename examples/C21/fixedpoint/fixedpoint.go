// Package fixedpoint has the programs of Chapter 3 of C21: the grid V_k of the simplex and its Kuhn cells,
// Sperner labelings and their fully labeled cells, the door walk of Algorithm alg:nfix-door-walk with the extra
// layer of points, the labeling of the proof of Brouwer's theorem, and the Nash map of a game of two players.
package fixedpoint

import "math"

// A point v of V_k is a slice of n+1 integers v_0, ..., v_n >= 0 with the sum k. A Kuhn cell is given by its
// base z and its permutation pi. Here z holds the partial sums y_1, ..., y_n in z[0], ..., z[n-1], and pi holds
// pi(1), ..., pi(n) in pi[0], ..., pi[n-1], with values in 1, ..., n.

// ToPoint returns the point v of V_k with the partial sums y_1, ..., y_n given in y.
func ToPoint(y []int, k int) []int {
	n := len(y)
	v := make([]int, n+1)
	v[0] = y[0]
	for j := 1; j < n; j++ {
		v[j] = y[j] - y[j-1]
	}
	v[n] = k - y[n-1]
	return v
}

// InRegion reports whether 0 <= y_1 <= ... <= y_n <= k.
func InRegion(y []int, k int) bool {
	prev := 0
	for _, a := range y {
		if a < prev {
			return false
		}
		prev = a
	}
	return prev <= k
}

// Chain returns the chain y^0 = z, y^j = y^(j-1) + e_pi(j) of the cell (z, pi).
func Chain(z, pi []int) [][]int {
	n := len(z)
	ys := make([][]int, n+1)
	ys[0] = append([]int(nil), z...)
	for j := 1; j <= n; j++ {
		ys[j] = append([]int(nil), ys[j-1]...)
		ys[j][pi[j-1]-1]++
	}
	return ys
}

// IsCell reports whether (z, pi) is a Kuhn cell of V_k, that is, whether its chain lies in the region Y_k.
func IsCell(z, pi []int, k int) bool {
	for _, y := range Chain(z, pi) {
		if !InRegion(y, k) {
			return false
		}
	}
	return true
}

// Points returns the n+1 points of V_k of the cell (z, pi), in the order of the chain.
func Points(z, pi []int, k int) [][]int {
	ys := Chain(z, pi)
	vs := make([][]int, len(ys))
	for j, y := range ys {
		vs[j] = ToPoint(y, k)
	}
	return vs
}

// Pivot returns the other cell (z', pi') through the facet of (z, pi) without the point y^j, and the position of
// the new point in the chain of the new cell. These are the exchange rules in the proof of lem:nfix-kuhn-cells.
// The new cell may lie outside Y_k; the caller checks this with IsCell.
func Pivot(z, pi []int, j int) (nz, npi []int, pos int) {
	n := len(z)
	nz = append([]int(nil), z...)
	npi = make([]int, n)
	switch {
	case j == 0:
		// The new base is y^1, and pi(1) moves to the end.
		nz[pi[0]-1]++
		copy(npi, pi[1:])
		npi[n-1] = pi[0]
		pos = n
	case j == n:
		// The new base is z - e_pi(n), and pi(n) moves to the front.
		nz[pi[n-1]-1]--
		npi[0] = pi[n-1]
		copy(npi[1:], pi[:n-1])
		pos = 0
	default:
		// Exchange pi(j) and pi(j+1).
		copy(npi, pi)
		npi[j-1], npi[j] = pi[j], pi[j-1]
		pos = j
	}
	return nz, npi, pos
}

// Cells calls visit for every Kuhn cell of V_k, for n >= 1.
func Cells(n, k int, visit func(z, pi []int)) {
	perms := Permutations(n)
	z := make([]int, n)
	var rec func(i, lo int)
	rec = func(i, lo int) {
		if i == n {
			for _, pi := range perms {
				if IsCell(z, pi, k) {
					visit(z, pi)
				}
			}
			return
		}
		for a := lo; a <= k; a++ {
			z[i] = a
			rec(i+1, a)
		}
	}
	rec(0, 0)
}

// Permutations returns all permutations of 1, ..., n.
func Permutations(n int) [][]int {
	if n == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for _, p := range Permutations(n - 1) {
		for i := 0; i <= len(p); i++ {
			q := make([]int, 0, n)
			q = append(q, p[:i]...)
			q = append(q, n)
			q = append(q, p[i:]...)
			out = append(out, q)
		}
	}
	return out
}

// FullyLabeled reports whether the labels are 0, 1, ..., n in some order.
func FullyLabeled(labels []int) bool {
	seen := make([]bool, len(labels))
	for _, l := range labels {
		if l < 0 || l >= len(labels) || seen[l] {
			return false
		}
		seen[l] = true
	}
	return true
}

// BrouwerLabel is the labeling of Step 1 of the proof of thm:nfix-brouwer: for x = v/k, the smallest i with
// v_i > 0 and f_i(x) <= x_i. If rounding leaves no such i, it returns the i in supp v with the smallest
// f_i(x) - x_i.
func BrouwerLabel(f func([]float64) []float64, v []int, k int) int {
	x := make([]float64, len(v))
	for i, a := range v {
		x[i] = float64(a) / float64(k)
	}
	fx := f(x)
	best, bestGap := -1, math.Inf(1)
	for i, a := range v {
		if a == 0 {
			continue
		}
		gap := fx[i] - x[i]
		if gap <= 0 {
			return i
		}
		if gap < bestGap {
			best, bestGap = i, gap
		}
	}
	return best
}

// Result is the output of DoorWalk.
type Result struct {
	X     [][]float64 // the points (w - e_n)/k of the fully labeled cell, in the order of their labels 0, ..., n
	Steps int         // the number of moves from one cell to the next
	Evals int         // the number of evaluations of f
}

// DoorWalk runs Algorithm alg:nfix-door-walk for a map f of the simplex with n+1 coordinates and the grid size k.
// It works on V_(k+1) with the labeling mu of the section "A start for the walk".
func DoorWalk(f func([]float64) []float64, n, k int) Result {
	K := k + 1
	cache := map[string]int{}
	evals := 0
	mu := func(w []int) int {
		if w[n] == 0 {
			for i := n; i >= 0; i-- {
				if w[i] > 0 {
					return i
				}
			}
		}
		key := string(rune(0))
		for _, a := range w {
			key += string(rune(a + 1))
		}
		if l, ok := cache[key]; ok {
			return l
		}
		v := append([]int(nil), w...)
		v[n]--
		evals++
		l := BrouwerLabel(f, v, k)
		cache[key] = l
		return l
	}
	z := make([]int, n)
	pi := make([]int, n)
	for i := range z {
		z[i] = k
		pi[i] = n - i
	}
	pts := Points(z, pi, K)
	labels := make([]int, n+1)
	for i, w := range pts {
		labels[i] = mu(w)
	}
	out := 0 // the point of the cell that is not on the door we came through
	steps := 0
	for !FullyLabeled(labels) {
		// The point out has a label l < n, which some other point of the cell also has; leave through the
		// door without that other point.
		l := labels[out]
		j := -1
		for i := range labels {
			if i != out && labels[i] == l {
				j = i
			}
		}
		nz, npi, pos := Pivot(z, pi, j)
		if !IsCell(nz, npi, K) {
			panic("fixedpoint: the door walk left the grid")
		}
		z, pi = nz, npi
		pts = Points(z, pi, K)
		nl := make([]int, n+1)
		switch {
		case j == 0:
			copy(nl, labels[1:])
		case j == n:
			copy(nl[1:], labels[:n])
		default:
			copy(nl, labels)
		}
		nl[pos] = mu(pts[pos])
		labels, out = nl, pos
		steps++
	}
	X := make([][]float64, n+1)
	for i, w := range pts {
		x := make([]float64, n+1)
		for c, a := range w {
			x[c] = float64(a) / float64(k)
		}
		x[n] -= 1 / float64(k)
		X[labels[i]] = x
	}
	return Result{X: X, Steps: steps, Evals: evals}
}

// NashMap returns the Nash map of def:nfix-nash-map for the bimatrix game (A, B), where player 1 chooses the row
// with the mixed strategy p and player 2 the column with the mixed strategy q.
func NashMap(A, B [][]float64, p, q []float64) (np, nq []float64) {
	m1, m2 := len(A), len(A[0])
	r := make([]float64, m1) // the payoffs of the rows against q
	c := make([]float64, m2) // the payoffs of the columns against p
	for i := 0; i < m1; i++ {
		for j := 0; j < m2; j++ {
			r[i] += A[i][j] * q[j]
			c[j] += B[i][j] * p[i]
		}
	}
	return update(p, r), update(q, c)
}

// update applies the formula (sigma_t + g_t)/(1 + sum of the g_s), with the gains g_t = max(0, pay_t - average).
func update(s, pay []float64) []float64 {
	avg := 0.0
	for t := range s {
		avg += s[t] * pay[t]
	}
	g := make([]float64, len(s))
	sum := 1.0
	for t := range s {
		g[t] = math.Max(0, pay[t]-avg)
		sum += g[t]
	}
	out := make([]float64, len(s))
	for t := range s {
		out[t] = (s[t] + g[t]) / sum
	}
	return out
}

// SymmetricMap returns the map x -> phi(x, x)_1 of the simplex for a symmetric game with the payoff matrix A of
// player 1 (and A transposed for player 2). By prop:nfix-symmetric its fixed points are the symmetric equilibria.
func SymmetricMap(A [][]float64) func([]float64) []float64 {
	return func(x []float64) []float64 {
		pay := make([]float64, len(A))
		for i := range A {
			for j := range A[i] {
				pay[i] += A[i][j] * x[j]
			}
		}
		return update(x, pay)
	}
}

// Regret returns the largest gain max_i (A x)_i - x^T A x of a pure strategy against the profile (x, x).
func Regret(A [][]float64, x []float64) float64 {
	pay := make([]float64, len(A))
	avg := 0.0
	for i := range A {
		for j := range A[i] {
			pay[i] += A[i][j] * x[j]
		}
		avg += x[i] * pay[i]
	}
	best := math.Inf(-1)
	for _, a := range pay {
		best = math.Max(best, a)
	}
	return best - avg
}

// SupDist returns |f(x) - x| in the maximum norm.
func SupDist(f func([]float64) []float64, x []float64) float64 {
	fx := f(x)
	d := 0.0
	for i := range x {
		d = math.Max(d, math.Abs(fx[i]-x[i]))
	}
	return d
}
