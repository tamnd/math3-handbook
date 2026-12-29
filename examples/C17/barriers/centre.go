package barriers

import "math"

// Polygon is the set of x in ℝ² with ⟨a_i, x⟩ < b_i for all rows, and its barrier is φ(x) = −Σ log(b_i − ⟨a_i, x⟩)
// with ν equal to the number of rows.
type Polygon struct {
	A [][2]float64
	B []float64
}

// Volume is the polygon of the volume: x₁ + x₂ ≤ 4, x₁ + 3x₂ ≤ 6, x₁ ≤ 3, x₁ ≥ 0, x₂ ≥ 0.
func Volume() Polygon {
	return Polygon{
		A: [][2]float64{{1, 1}, {1, 3}, {1, 0}, {-1, 0}, {0, -1}},
		B: []float64{4, 6, 3, 0, 0},
	}
}

// Slacks returns the numbers b_i − ⟨a_i, x⟩.
func (p Polygon) Slacks(x [2]float64) []float64 {
	s := make([]float64, len(p.B))
	for i, a := range p.A {
		s[i] = p.B[i] - a[0]*x[0] - a[1]*x[1]
	}
	return s
}

// In reports whether x lies in the open polygon.
func (p Polygon) In(x [2]float64) bool {
	for _, s := range p.Slacks(x) {
		if s <= 0 {
			return false
		}
	}
	return true
}

// Value returns φ(x).
func (p Polygon) Value(x [2]float64) float64 {
	v := 0.0
	for _, s := range p.Slacks(x) {
		v -= math.Log(s)
	}
	return v
}

// Derivs returns the gradient Σ a_i/s_i and the Hessian Σ a_i a_iᵀ/s_i² of φ at x.
func (p Polygon) Derivs(x [2]float64) (g [2]float64, h [2][2]float64) {
	for i, s := range p.Slacks(x) {
		a := p.A[i]
		for r := 0; r < 2; r++ {
			g[r] += a[r] / s
			for c := 0; c < 2; c++ {
				h[r][c] += a[r] * a[c] / (s * s)
			}
		}
	}
	return g, h
}

// Step is one record of the method: the point, φ there, and the Newton decrement λ there.
type Step struct {
	X      [2]float64
	Phi    float64
	Lambda float64
}

// Centre runs Newton's method from x0 for the analytic centre. While λ(x) > 1/4 it takes the damped step
// x + n(x)/(1 + λ(x)), and after that the full step x + n(x). It stops when λ < tol or after max steps, and it
// returns the records of all points, the last one included.
func (p Polygon) Centre(x0 [2]float64, tol float64, max int) []Step {
	x := x0
	var tr []Step
	for k := 0; ; k++ {
		g, h := p.Derivs(x)
		det := h[0][0]*h[1][1] - h[0][1]*h[1][0]
		// n = −H⁻¹ g, with the inverse of the 2 × 2 matrix H
		n := [2]float64{-(h[1][1]*g[0] - h[0][1]*g[1]) / det, -(-h[1][0]*g[0] + h[0][0]*g[1]) / det}
		lam := math.Sqrt(-(g[0]*n[0] + g[1]*n[1]))
		tr = append(tr, Step{x, p.Value(x), lam})
		if lam < tol || k == max {
			return tr
		}
		// region damped
		t := 1.0
		if lam > 0.25 {
			t = 1 / (1 + lam) // the damped step: φ falls by at least λ − log(1 + λ)
		}
		x = [2]float64{x[0] + t*n[0], x[1] + t*n[1]}
		// endregion
	}
}

// Omega is ω(r) = r − log(1 + r).
func Omega(r float64) float64 { return r - math.Log1p(r) }

// RandomPolygon returns the polygon of the m lines ⟨a_i, x⟩ = 1 with the unit normals a_i at the angles θ_i =
// 2π(i + u_i)/m, where u_i are numbers in [0, 1) from a linear congruential generator with the given seed. The
// unit disc lies in it, and it is bounded because two consecutive angles differ by less than π.
func RandomPolygon(m int, seed uint64) Polygon {
	var p Polygon
	s := seed
	for i := 0; i < m; i++ {
		s = s*6364136223846793005 + 1442695040888963407
		u := float64(s>>11) / float64(uint64(1)<<53)
		th := 2 * math.Pi * (float64(i) + u) / float64(m)
		p.A = append(p.A, [2]float64{math.Cos(th), math.Sin(th)})
		p.B = append(p.B, 1)
	}
	return p
}
