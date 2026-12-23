// Package symmetric computes in the symmetric space of the positive definite matrices with the metric
// tr(A^-1 V A^-1 W): distances, geodesics, curvature, and the centre of mass of given matrices (Sections 11.7 and 11.9
// of G8).
//
// A tangent vector at A is given by the symmetric matrix S = A^(-1/2) V A^(-1/2). Its length is the norm of S.
package symmetric

import "math"

// region spd

// Fn returns f(A) for a symmetric matrix A: it applies f to the eigenvalues.
func Fn(A Mat, f func(float64) float64) Mat {
	x, U := Eigen(A)
	for i := range x {
		x[i] = f(x[i])
	}
	return Mul(U, Diag(x...), U.T())
}

func invRoot(x float64) float64 { return 1 / math.Sqrt(x) }

// Log returns S = log(A^(-1/2) B A^(-1/2)), the velocity at A of the geodesic [0, 1] from A to B.
func Log(A, B Mat) Mat {
	r := Fn(A, invRoot)
	return Fn(Mul(r, B, r), math.Log)
}

// Exp returns the end A^(1/2) exp(S) A^(1/2) of the geodesic [0, 1] from A with the velocity S.
func Exp(A, S Mat) Mat {
	r := Fn(A, math.Sqrt)
	return Mul(r, Fn(S, math.Exp), r)
}

// Dist returns the distance from A to B.
func Dist(A, B Mat) float64 { return Norm(Log(A, B)) }

// Geodesic returns the point at the time t of the geodesic from A at the time 0 to B at the time 1.
func Geodesic(A, B Mat, t float64) Mat {
	return Exp(A, Fn(Log(A, B), func(x float64) float64 { return t * x }))
}

// endregion

// Act returns g A g^T.
func Act(g, A Mat) Mat { return Mul(g, A, g.T()) }

// bracket returns VW - WV.
func bracket(V, W Mat) Mat { return Add(Mul(V, W), -1, Mul(W, V)) }

// Curvature returns <R(V, W)W, V> = -tr([[V, W], W] V)/4 for tangent vectors V, W in the frame of their point.
func Curvature(V, W Mat) float64 { return -Tr(Mul(bracket(bracket(V, W), W), V)) / 4 }

// region mean

// Pull returns the sum of w_i Log(X, A_i). This is minus the gradient at X of the function whose least point is the mean.
func Pull(X Mat, A []Mat, w []float64) Mat {
	S := Zero(len(X))
	for i := range A {
		S = Add(S, w[i], Log(X, A[i]))
	}
	return S
}

// Mean goes from X in the direction Pull, until this vector has length at most eps, or for at most limit steps. It returns
// the last point, the length there, which bounds the distance to the mean, and the number of steps.
func Mean(X Mat, A []Mat, w []float64, eps float64, limit int) (Mat, float64, int) {
	for n := 0; ; n++ {
		S := Pull(X, A, w)
		if r := Norm(S); r <= eps || n == limit {
			return X, r, n
		}
		X = Exp(X, S)
	}
}

// endregion

// Newton does the same with the steps of Newton. The Hessian of d(., A_i)^2/2 at X multiplies the entry (a, b) of a tangent
// vector in an eigenbasis of L_i = Log(X, A_i) by k coth k, where k is half the difference of the two eigenvalues of L_i.
func Newton(X Mat, A []Mat, w []float64, eps float64, limit int) (Mat, float64, int) {
	n := len(X)
	var basis []Mat
	for a := range n {
		for b := a; b < n; b++ {
			E := Zero(n)
			E[a][b], E[b][a] = 1, 1
			basis = append(basis, E)
		}
	}
	for step := 0; ; step++ {
		S := Pull(X, A, w)
		if r := Norm(S); r <= eps || step == limit {
			return X, r, step
		}
		images := make([]Mat, len(basis))
		for j := range images {
			images[j] = Zero(n)
		}
		for i := range A {
			x, U := Eigen(Log(X, A[i]))
			for j, E := range basis {
				W := Mul(U.T(), E, U)
				for a := range n {
					for b := range n {
						if k := (x[a] - x[b]) / 2; math.Abs(k) > 1e-8 {
							W[a][b] *= k / math.Tanh(k)
						}
					}
				}
				images[j] = Add(images[j], w[i], Mul(U, W, U.T()))
			}
		}
		M, b := make([][]float64, len(basis)), make([]float64, len(basis))
		for r, E := range basis {
			b[r] = Tr(Mul(E, S))
			for j := range basis {
				M[r] = append(M[r], Tr(Mul(E, images[j])))
			}
		}
		W := Zero(n)
		for j, c := range solve(M, b) {
			W = Add(W, c, basis[j])
		}
		X = Exp(X, W)
	}
}

// Five holds the five ellipses of the figure in Section 11.9: the half axes and the angle of the first one in degrees.
var Five = [][3]float64{{1.8, 0.5, 20}, {1.5, 0.6, 75}, {1.2, 1.0, 0}, {2.2, 0.7, 45}, {0.9, 0.4, 130}}

// Ellipse returns the matrix A for which the points A^(1/2)u with |u| = 1 are the ellipse with the half axes p, q, where the
// first one has the angle deg.
func Ellipse(p, q, deg float64) Mat {
	c, s := math.Cos(deg*math.Pi/180), math.Sin(deg*math.Pi/180)
	U := Mat{{c, -s}, {s, c}}
	return Mul(U, Diag(p*p, q*q), U.T())
}
