// Package hopflax computes solutions of two first-order nonlinear equations,
// for Chapter 9 of volume N9: the Hopf-Lax formula for u_t + (u_x)^2/2 = 0 on
// a grid of the line, and the eikonal equation |grad u| = 1 on a square grid.
package hopflax

import "math"

// HopfLax returns the minimum over j of (x_i - x_j)^2/(2t) + g[j] for each grid
// point x_i = i*h, in a time proportional to len(g). It needs h > 0 and t > 0.
func HopfLax(g []float64, h, t float64) []float64 {
	// region envelope
	a := h * h / (2 * t)
	var hull []int     // the parabolas on the envelope, from left to right
	var from []float64 // parabola hull[k] is the lowest one from from[k] on
	for j := range g {
		s := math.Inf(-1)
		for len(hull) > 0 {
			i := hull[len(hull)-1]
			s = float64(i+j)/2 + (g[j]-g[i])/(2*a*float64(j-i))
			if s > from[len(from)-1] {
				break
			}
			hull, from = hull[:len(hull)-1], from[:len(from)-1]
		}
		hull, from = append(hull, j), append(from, s)
	}
	u, k := make([]float64, len(g)), 0
	for i := range u {
		for k+1 < len(hull) && from[k+1] <= float64(i) {
			k++
		}
		d := float64(i - hull[k])
		u[i] = a*d*d + g[hull[k]]
	}
	return u
	// endregion
}

// Direct returns the same minima as HopfLax by trying all pairs (i, j).
func Direct(g []float64, h, t float64) []float64 {
	u := make([]float64, len(g))
	for i := range u {
		u[i] = math.Inf(1)
		for j := range g {
			d := float64(i-j) * h
			u[i] = math.Min(u[i], d*d/(2*t)+g[j])
		}
	}
	return u
}

// region update
func update(a, b, h float64) float64 {
	if a > b {
		a, b = b, a
	}
	if !(b-a < h) { // also true if a and b are infinite
		return a + h
	}
	return (a + b + math.Sqrt(2*h*h-(b-a)*(b-a))) / 2
}

// endregion

// Sweep solves the grid equations of |grad u| = 1 by sweeps in four orders. On
// input u is 0 at the sources and +Inf at the other points. It returns the
// number of rounds of four sweeps, with the last one, which changed nothing.
func Sweep(u [][]float64, h float64) int {
	n, m := len(u), len(u[0])
	at := func(i, j int) float64 {
		if i < 0 || i >= n || j < 0 || j >= m {
			return math.Inf(1)
		}
		return u[i][j]
	}
	// region sweep
	for round := 1; ; round++ {
		changed := false
		for order := 0; order < 4; order++ {
			for r := 0; r < n; r++ {
				for s := 0; s < m; s++ {
					i, j := r, s
					if order&1 != 0 {
						i = n - 1 - r
					}
					if order&2 != 0 {
						j = m - 1 - s
					}
					a := math.Min(at(i-1, j), at(i+1, j))
					b := math.Min(at(i, j-1), at(i, j+1))
					if v := update(a, b, h); v < u[i][j] {
						u[i][j], changed = v, true
					}
				}
			}
		}
		if !changed {
			return round
		}
	}
	// endregion
}

// Distance returns the computed distance to the points p on the grid with the
// step 1/n of the unit square, the largest error at the grid points, and the
// number of rounds. The coordinates of the points must be multiples of 1/n.
func Distance(p [][2]float64, n int) (u [][]float64, worst float64, rounds int) {
	h := 1 / float64(n)
	u = make([][]float64, n+1)
	for i := range u {
		u[i] = make([]float64, n+1)
		for j := range u[i] {
			u[i][j] = math.Inf(1)
		}
	}
	for _, q := range p {
		u[int(math.Round(q[0]*float64(n)))][int(math.Round(q[1]*float64(n)))] = 0
	}
	rounds = Sweep(u, h)
	for i := range u {
		for j := range u[i] {
			d := math.Inf(1)
			for _, q := range p {
				d = math.Min(d, math.Hypot(float64(i)*h-q[0], float64(j)*h-q[1]))
			}
			worst = math.Max(worst, math.Abs(u[i][j]-d))
		}
	}
	return u, worst, rounds
}
