package layers

import "math"

// Phi returns the fundamental solution (1/2 pi) log(1/|x|) of the plane.
func Phi(x, y float64) float64 {
	return -math.Log(x*x+y*y) / (4 * math.Pi)
}

// region nystrom

// Kernel returns the kernel of K for the nodes i and j: the derivative of
// Phi(x - y) along the normal at y, and its limit for i = j.
func (q Nodes) Kernel(i, j int) float64 {
	if i == j {
		return -q.Kappa[i] / (4 * math.Pi)
	}
	return q.dipole(q.X[i], q.Y[i], j)
}

// dipole returns (x - y).n(y)/(2 pi |x - y|^2) for the node y with index j.
func (q Nodes) dipole(x, y float64, j int) float64 {
	dx, dy := x-q.X[j], y-q.Y[j]
	return (dx*q.NX[j] + dy*q.NY[j]) / (2 * math.Pi * (dx*dx + dy*dy))
}

// Dirichlet solves (K - 1/2) phi = f at the nodes.
func (q Nodes) Dirichlet(f []float64) []float64 {
	a := make([][]float64, len(f))
	for i := range a {
		a[i] = make([]float64, len(f))
		for j := range a[i] {
			a[i][j] = q.Kernel(i, j) * q.W[j]
		}
		a[i][i] -= 0.5
	}
	return Solve(a, f)
}

// Double returns the double layer potential of phi at a point off the curve.
func (q Nodes) Double(phi []float64, x, y float64) float64 {
	u := 0.0
	for j := range phi {
		u += q.dipole(x, y, j) * phi[j] * q.W[j]
	}
	return u
}

// endregion

// Single returns the single layer potential of psi at a point off the curve.
func (q Nodes) Single(psi []float64, x, y float64) float64 {
	u := 0.0
	for j := range psi {
		u += Phi(x-q.X[j], y-q.Y[j]) * psi[j] * q.W[j]
	}
	return u
}

// Neumann solves (K' + 1/2) psi = g with the integral 0 of psi, for data g
// with the integral 0. It adds the integral of psi to the left side, which
// makes the matrix invertible.
func (q Nodes) Neumann(g []float64) []float64 {
	n := len(g)
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
		for j := range a[i] {
			a[i][j] = (q.Kernel(j, i) + 1) * q.W[j]
		}
		a[i][i] += 0.5
	}
	return Solve(a, g)
}

// Exterior solves (K + 1/2) phi + (integral of phi) = f. The function
// D phi + (integral of phi) is the bounded solution outside the curve.
func (q Nodes) Exterior(f []float64) (phi []float64, limit float64) {
	n := len(f)
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
		for j := range a[i] {
			a[i][j] = (q.Kernel(i, j) + 1) * q.W[j]
		}
		a[i][i] += 0.5
	}
	phi = Solve(a, f)
	return phi, q.Integral(phi)
}

// Integral returns the integral of f over the curve by the trapezoid rule.
func (q Nodes) Integral(f []float64) float64 {
	s := 0.0
	for j := range f {
		s += f[j] * q.W[j]
	}
	return s
}

// Solve returns the solution of ax = b by elimination with row pivots. It
// changes a and keeps b.
func Solve(a [][]float64, b []float64) []float64 {
	n := len(b)
	x := append([]float64(nil), b...)
	for k := range n {
		p := k
		for i := k + 1; i < n; i++ {
			if math.Abs(a[i][k]) > math.Abs(a[p][k]) {
				p = i
			}
		}
		a[k], a[p], x[k], x[p] = a[p], a[k], x[p], x[k]
		for i := k + 1; i < n; i++ {
			m := a[i][k] / a[k][k]
			for j := k; j < n; j++ {
				a[i][j] -= m * a[k][j]
			}
			x[i] -= m * x[k]
		}
	}
	for k := n - 1; k >= 0; k-- {
		for j := k + 1; j < n; j++ {
			x[k] -= a[k][j] * x[j]
		}
		x[k] /= a[k][k]
	}
	return x
}
