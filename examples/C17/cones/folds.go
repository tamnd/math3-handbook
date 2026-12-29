package cones

import "math"

// FoldFeasible reports whether the system of k folds of Section 8.4 holds
// for (x1, x2, t) with the choice of equality in each inequality: xi_0 =
// |x1|, eta_0 = |x2| and eta_j = |-sin(phi_j) xi_{j-1} + cos(phi_j) eta_{j-1}|,
// with phi_j = pi/2^(j+1). It needs k >= 1.
func FoldFeasible(k int, x1, x2, t, tol float64) bool {
	// region folds
	xi, eta := math.Abs(x1), math.Abs(x2)
	for j := 1; j <= k; j++ {
		phi := math.Pi / math.Ldexp(1, j+1)
		c, s := math.Cos(phi), math.Sin(phi)
		xi, eta = c*xi+s*eta, math.Abs(-s*xi+c*eta) // rotate by -phi, then fold
	}
	phik := math.Pi / math.Ldexp(1, k+1)
	return xi <= t+tol && eta <= math.Tan(phik)*xi+tol
	// endregion
}

// InPolygon reports whether x lies in the regular polygon with N = 2^(k+1)
// sides whose edges have the outer normals at the angles (2j + 1) pi/N and
// the distance t from 0.
func InPolygon(k int, x1, x2, t, tol float64) bool {
	n := 1 << (k + 1)
	for j := 0; j < n; j++ {
		th := float64(2*j+1) * math.Pi / float64(n)
		if x1*math.Cos(th)+x2*math.Sin(th) > t+tol {
			return false
		}
	}
	return true
}

// FoldError returns 1/cos(pi/2^(k+1)) - 1, the exact error of the polygon of
// k folds.
func FoldError(k int) float64 {
	return 1/math.Cos(math.Pi/math.Ldexp(1, k+1)) - 1
}

// MeasuredError finds, for many directions u, the largest r with r u in the
// set of k folds at t = 1 by bisection, and returns the largest r - 1.
func MeasuredError(k, directions int) float64 {
	worst := 0.0
	for d := 0; d < directions; d++ {
		th := 2 * math.Pi * float64(d) / float64(directions)
		u1, u2 := math.Cos(th), math.Sin(th)
		lo, hi := 0.5, 2.0
		for it := 0; it < 60; it++ {
			mid := (lo + hi) / 2
			if FoldFeasible(k, mid*u1, mid*u2, 1, 0) {
				lo = mid
			} else {
				hi = mid
			}
		}
		worst = math.Max(worst, lo-1)
	}
	return worst
}

// Gauge returns the least t with x in the polygon of k folds at t, the
// largest of the inner products of x with the outer unit normals.
func Gauge(k int, x1, x2 float64) float64 {
	n := float64(int(1) << (k + 1))
	// the best normal is one of the two next to the angle of x
	j := math.Floor((math.Atan2(x2, x1)*n/math.Pi - 1) / 2)
	g := math.Inf(-1)
	for _, i := range []float64{j - 1, j, j + 1, j + 2} {
		th := (2*i + 1) * math.Pi / n
		g = math.Max(g, x1*math.Cos(th)+x2*math.Sin(th))
	}
	return g
}

// TowerCount holds the counts of the tower of Section 8.4 for R^n and eps.
type TowerCount struct {
	Levels    int     // the number L of levels
	Polygons  []int   // c_l, the polygons on level l = 1, ..., L
	Folds     []int   // k_l, the folds of each polygon on level l
	Variables int     // the variables added to (x, t)
	Ineqs     int     // the linear inequalities
	Factor    float64 // the product of the factors 1 + delta(k_l) over the levels
}

// Folds returns k_l = ceil(log2(pi) + (l+1)/2 + log2(1/eps)/2) - 1, the
// number of folds on level l.
func Folds(l int, eps float64) int {
	return int(math.Ceil(math.Log2(math.Pi)+float64(l+1)/2+math.Log2(1/eps)/2)) - 1
}

// Tower counts the variables and inequalities of the tower for R^n, n >= 2,
// and the accuracy eps in (0, 1].
func Tower(n int, eps float64) TowerCount {
	var tc TowerCount
	tc.Factor = 1
	m := n
	for l := 1; m > 1; l++ {
		c := m / 2 // the pairs on this level; an odd entry moves up
		k := Folds(l, eps)
		tc.Levels = l
		tc.Polygons = append(tc.Polygons, c)
		tc.Folds = append(tc.Folds, k)
		tc.Variables += c * (k + 2)
		tc.Ineqs += c * (2*k + 6)
		tc.Factor *= 1 + FoldError(k) // the errors multiply level by level
		m -= c
	}
	tc.Variables += n - 2 // the outputs y of the polygons, except t
	return tc
}

// TowerValue returns the value of the tower at x with the choice of
// equality: each pair is replaced by its gauge, an odd entry moves up, and
// the last value is compared with t. Then |x| <= t implies TowerValue <= t,
// and TowerValue <= t implies |x| <= (1 + eps) t.
func TowerValue(x []float64, eps float64) float64 {
	y := append([]float64(nil), x...)
	for l := 1; len(y) > 1; l++ {
		k := Folds(l, eps)
		var next []float64
		for i := 0; i+1 < len(y); i += 2 {
			next = append(next, Gauge(k, y[i], y[i+1]))
		}
		if len(y)%2 == 1 {
			next = append(next, y[len(y)-1])
		}
		y = next
	}
	return math.Abs(y[0])
}
