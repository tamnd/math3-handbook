package sampling

import "math"

// SigmaDelta returns the bits q[n], each 1 or -1, for the samples f[n] with
// |f[n]| <= 1, and the states u[n]. The state before the first sample is u0.
func SigmaDelta(f []float64, u0 float64) (q, u []float64) {
	// region sigmadelta
	q = make([]float64, len(f))
	u = make([]float64, len(f))
	state := u0
	for n, x := range f {
		v := state + x
		q[n] = 1
		if v < 0 {
			q[n] = -1
		}
		state = v - q[n]
		u[n] = state
	}
	return q, u
	// endregion
}

// Kernel is g(t) = 2 sinc(2t) sinc(t). Its transform is 1 on [-1/2, 1/2] and
// 0 outside [-3/2, 3/2], with a line between.
func Kernel(t float64) float64 {
	return 2 * Sinc(2*t) * Sinc(t)
}

// Decode returns (1/F) times the sum of q[n] g(t - (n-n0)/F), the function made
// from the bits. The bit q[n] belongs to the time (n-n0)/F.
func Decode(q []float64, n0 int, F, t float64) float64 {
	// region decode
	s := 0.0
	for n, bit := range q {
		s += bit * Kernel(t-float64(n-n0)/F)
	}
	return s / F
	// endregion
}

// SigmaDeltaError samples f at the rate F on [-T, T], converts the samples to
// bits, and returns the largest error of Decode on a grid in [-4, 4].
func SigmaDeltaError(f func(float64) float64, F, T float64) float64 {
	n0 := int(F * T)
	x := make([]float64, 2*n0+1)
	for n := range x {
		x[n] = f(float64(n-n0) / F)
	}
	q, _ := SigmaDelta(x, 0)
	worst := 0.0
	const grid = 801
	for i := range grid {
		t := -4 + 8*float64(i)/(grid-1)
		worst = math.Max(worst, math.Abs(f(t)-Decode(q, n0, F, t)))
	}
	return worst
}
