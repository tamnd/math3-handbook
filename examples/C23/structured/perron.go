package structured

import "math"

// region perron
// Perron returns the Perron root of an irreducible a >= 0, its right vector w with sum 1
// and its left vector v with v^T w = 1, by the power method for the primitive matrix I + a.
func Perron(a Mat) (lambda float64, w, v []float64) {
	n := len(a)
	b := Add(Identity(n), a, 1)
	w, v = normal(ones(n)), normal(ones(n))
	for range 100000 {
		w1, v1 := normal(MulVec(b, w)), normal(VecMul(v, b))
		d := math.Max(dist(w1, w), dist(v1, v))
		w, v = w1, v1
		if d < 1e-16 {
			break
		}
	}
	for _, x := range MulVec(a, w) {
		lambda += x
	}
	return lambda, w, scale(v, 1/dot(v, w))
}

// endregion

func dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

func scale(x []float64, t float64) []float64 {
	y := make([]float64, len(x))
	for i := range x {
		y[i] = t * x[i]
	}
	return y
}

func normal(x []float64) []float64 {
	s := 0.0
	for _, xi := range x {
		s += math.Abs(xi)
	}
	return scale(x, 1/s)
}

// R0 returns the spectral radius of F (I - S)^{-1}, the number of the split A = F + S.
func R0(f, s Mat) float64 {
	return SpectralRadius(Mul(f, Inverse(Add(Identity(len(s)), s, -1))))
}

// Sensitivity returns the matrix of the derivatives v_i w_j of the growth factor, and
// Elasticity the matrix of a_ij v_i w_j / lambda, for v^T w = 1.
func Sensitivity(a Mat) Mat {
	_, w, v := Perron(a)
	s := Zero(len(a))
	for i := range a {
		for j := range a {
			s[i][j] = v[i] * w[j]
		}
	}
	return s
}

// Elasticity returns the elasticities a_ij v_i w_j / lambda of the growth factor.
func Elasticity(a Mat) Mat {
	lambda, _, _ := Perron(a)
	s := Sensitivity(a)
	e := Zero(len(a))
	for i := range a {
		for j := range a {
			e[i][j] = a[i][j] * s[i][j] / lambda
		}
	}
	return e
}

// ones returns the vector of n ones.
func ones(n int) []float64 {
	x := make([]float64, n)
	for i := range x {
		x[i] = 1
	}
	return x
}

// dist returns the largest distance between entries of x and y.
func dist(x, y []float64) float64 {
	d := 0.0
	for i := range x {
		d = math.Max(d, math.Abs(x[i]-y[i]))
	}
	return d
}
