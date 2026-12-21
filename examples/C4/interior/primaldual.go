package interior

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C4/convex"
	"github.com/tamnd/math3-handbook/examples/C4/newton"
)

// Factor returns the Cholesky factor L of the matrix A D Aᵀ of the normal equations, with D = X S⁻¹ diagonal.
func Factor(A [][]float64, x, s []float64) [][]float64 {
	m := len(A)
	W := make([][]float64, m) // the rows of A D
	for i := range A {
		W[i] = make([]float64, len(x))
		for j := range x {
			W[i][j] = A[i][j] * x[j] / s[j]
		}
	}
	M := zeros(m, m)
	for i := 0; i < m; i++ {
		for k := 0; k <= i; k++ {
			M[i][k] = convex.Dot(W[i], A[k])
			M[k][i] = M[i][k]
		}
	}
	L, _ := newton.Cholesky(M)
	return L
}

// Newton solves the Newton system of the primal-dual conditions at (x, y, s) with x, s > 0:
//
//	A Δx = rp,  Aᵀ Δy + Δs = rd,  S Δx + X Δs = rc,
//
// by the normal equations A D Aᵀ Δy = rp − A S⁻¹ (rc − X rd), with the factor L of A D Aᵀ from Factor.
func Newton(A, L [][]float64, x, s, rp, rd, rc []float64) (dx, dy, ds []float64) {
	n := len(x)
	// region normal-equations
	u := make([]float64, n) // S⁻¹ (rc − X rd)
	for j := range u {
		u[j] = (rc[j] - x[j]*rd[j]) / s[j]
	}
	r := mulVec(A, u)
	for i := range r {
		r[i] = rp[i] - r[i]
	}
	dy = newton.CholSolve(L, r) // A D Aᵀ Δy = r
	ds = mulTVec(A, dy)
	dx = make([]float64, n)
	for j := range ds {
		ds[j] = rd[j] - ds[j]               // Δs = rd − Aᵀ Δy
		dx[j] = (rc[j] - x[j]*ds[j]) / s[j] // Δx = S⁻¹ (rc − X Δs)
	}
	// endregion
	return dx, dy, ds
}

// Iterate is one point of a primal-dual method with its duality measure Mu = ⟨x, s⟩/n and the step lengths of the
// primal and the dual variables that lead to the next point.
type Iterate struct {
	X, Y, S        []float64
	Mu             float64
	AlphaP, AlphaD float64
}

func clone(v []float64) []float64 { return append([]float64(nil), v...) }

func step(x []float64, a float64, d []float64) []float64 {
	y := make([]float64, len(x))
	for i := range x {
		y[i] = x[i] + a*d[i]
	}
	return y
}

// ShortStep runs the short-step path-following method from a strictly feasible (x, y, s) in the neighbourhood
// N₂(θ) = {‖XSe − μe‖ ≤ θμ}: each step is the full Newton step to the target σμ with σ = 1 − θ/√n. It stops when
// μ < eps or after limit steps.
func ShortStep(lp LP, x, y, s []float64, theta, eps float64, limit int) []Iterate {
	n := float64(len(x))
	sigma := 1 - theta/math.Sqrt(n)
	zp, zd := make([]float64, len(lp.B)), make([]float64, len(x))
	var out []Iterate
	for k := 0; ; k++ {
		mu := convex.Dot(x, s) / n
		out = append(out, Iterate{clone(x), clone(y), clone(s), mu, 1, 1})
		if mu < eps || k == limit {
			return out
		}
		// region short-step
		rc := make([]float64, len(x)) // σμe − XSe
		for j := range rc {
			rc[j] = sigma*mu - x[j]*s[j]
		}
		dx, dy, ds := Newton(lp.A, Factor(lp.A, x, s), x, s, zp, zd, rc) // rp = 0, rd = 0
		x, y, s = step(x, 1, dx), step(y, 1, dy), step(s, 1, ds)
		// endregion
	}
}

// Proximity returns ‖XSe − μe‖/μ, which is at most θ in the neighbourhood N₂(θ).
func Proximity(x, s []float64) float64 {
	n := float64(len(x))
	mu := convex.Dot(x, s) / n
	d := 0.0
	for j := range x {
		d += (x[j]*s[j] - mu) * (x[j]*s[j] - mu)
	}
	return math.Sqrt(d) / mu
}

// maxStep returns the largest a ≤ 1 with x + a d ≥ 0.
func maxStep(x, d []float64) float64 {
	a := 1.0
	for j := range x {
		if d[j] < 0 {
			a = math.Min(a, -x[j]/d[j])
		}
	}
	return a
}

// PrimalDual runs Mehrotra's predictor-corrector method from the infeasible start x = s = e, y = 0. Each step
// solves the Newton system twice with one matrix A D Aᵀ: the affine step to μ = 0 predicts how far μ can fall,
// σ = (μ_aff/μ)³ sets the target, and the corrector step adds −ΔX_aff ΔS_aff e. Both variables move 0.99 of the
// way to the boundary, with at most the step 1. It stops when μ and the relative residuals are below eps.
func PrimalDual(lp LP, eps float64, limit int) []Iterate {
	m, n := len(lp.B), len(lp.C)
	x, y, s := make([]float64, n), make([]float64, m), make([]float64, n)
	for j := range x {
		x[j], s[j] = 1, 1
	}
	nb, nc := 1+norm(lp.B), 1+norm(lp.C)
	var out []Iterate
	for k := 0; ; k++ {
		rp, rd := lp.Residuals(x, y, s)
		mu := convex.Dot(x, s) / float64(n)
		it := Iterate{X: clone(x), Y: clone(y), S: clone(s), Mu: mu}
		if (mu < eps && norm(rp) < eps*nb && norm(rd) < eps*nc) || k == limit {
			return append(out, it)
		}
		// region mehrotra
		rc := make([]float64, n)
		for j := range rc {
			rc[j] = -x[j] * s[j]
		}
		L := Factor(lp.A, x, s)                        // one factorization for both solves
		ax, _, as := Newton(lp.A, L, x, s, rp, rd, rc) // the affine step
		ap, ad := maxStep(x, ax), maxStep(s, as)
		muAff := convex.Dot(step(x, ap, ax), step(s, ad, as)) / float64(n)
		sigma := math.Pow(muAff/mu, 3) // the centering parameter
		for j := range rc {
			rc[j] = sigma*mu - x[j]*s[j] - ax[j]*as[j]
		}
		dx, dy, ds := Newton(lp.A, L, x, s, rp, rd, rc) // the corrector step
		ap = math.Min(1, 0.99*maxStep2(x, dx))
		ad = math.Min(1, 0.99*maxStep2(s, ds))
		x, y, s = step(x, ap, dx), step(y, ad, dy), step(s, ad, ds)
		// endregion
		it.AlphaP, it.AlphaD = ap, ad
		out = append(out, it)
	}
}

// maxStep2 returns the largest a with x + a d ≥ 0, which may be more than 1.
func maxStep2(x, d []float64) float64 {
	a := math.Inf(1)
	for j := range x {
		if d[j] < 0 {
			a = math.Min(a, -x[j]/d[j])
		}
	}
	return a
}

// CentralPoint returns the point of the central path where x_j s_j = mu for every j. It takes Newton steps on the
// equations Ax = b, Aᵀy + s = c, XSe = μe from x = s = e, y = 0, each at most 0.99 of the way to the boundary.
func CentralPoint(lp LP, mu float64) (x, y, s []float64) {
	m, n := len(lp.B), len(lp.C)
	x, y, s = make([]float64, n), make([]float64, m), make([]float64, n)
	for j := range x {
		x[j], s[j] = 1, 1
	}
	for k := 0; k < 100; k++ {
		rp, rd := lp.Residuals(x, y, s)
		rc := make([]float64, n)
		for j := range rc {
			rc[j] = mu - x[j]*s[j]
		}
		if norm(rp)+norm(rd)+norm(rc) < 1e-14*(1+mu) {
			break
		}
		dx, dy, ds := Newton(lp.A, Factor(lp.A, x, s), x, s, rp, rd, rc)
		a := math.Min(1, 0.99*math.Min(maxStep2(x, dx), maxStep2(s, ds)))
		x, y, s = step(x, a, dx), step(y, a, dy), step(s, a, ds)
	}
	return x, y, s
}
