package filters

import "math"

// Solve solves Ax = b by elimination with partial pivoting. It changes neither A nor b.
func Solve(A [][]float64, b []float64) []float64 {
	n := len(b)
	a := make([][]float64, n)
	for i := range a {
		a[i] = append(append([]float64{}, A[i]...), b[i])
	}
	for k := range a {
		p := k
		for i := k + 1; i < n; i++ {
			if math.Abs(a[i][k]) > math.Abs(a[p][k]) {
				p = i
			}
		}
		a[k], a[p] = a[p], a[k]
		for i := k + 1; i < n; i++ {
			f := a[i][k] / a[k][k]
			for j := k; j <= n; j++ {
				a[i][j] -= f * a[k][j]
			}
		}
	}
	x := make([]float64, n)
	for i := n - 1; i >= 0; i-- {
		s := a[i][n]
		for j := i + 1; j < n; j++ {
			s -= a[i][j] * x[j]
		}
		x[i] = s / a[i][i]
	}
	return x
}

// taps turns A(w) = a[0] + a[1]cos w + ... + a[K]cos Kw into the 2K + 1 symmetric taps.
func taps(a []float64) []float64 {
	K := len(a) - 1
	h := make([]float64, 2*K+1)
	h[K] = a[0]
	for k := 1; k <= K; k++ {
		h[K-k], h[K+k] = a[k]/2, a[k]/2
	}
	return h
}

// LeastSquares returns the 2K + 1 symmetric taps with the smallest weighted square error over the bands, from the
// linear system Qa = c with the integrals of cos jw cos kw.
func LeastSquares(K int, bands []Band) []float64 {
	c := make([]float64, K+1)
	for j := range c {
		for _, b := range bands {
			c[j] += b.Weight * b.Want * integral(j, b)
		}
	}
	return taps(Solve(gram(K, bands), c))
}

// integral is the integral of cos nw over the band.
func integral(n int, b Band) float64 {
	if n == 0 {
		return b.B - b.A
	}
	return (math.Sin(float64(n)*b.B) - math.Sin(float64(n)*b.A)) / float64(n)
}

// gram returns the matrix Q of the weighted integrals of cos jw cos kw over the bands.
func gram(K int, bands []Band) [][]float64 {
	Q := make([][]float64, K+1)
	for j := range Q {
		Q[j] = make([]float64, K+1)
		for _, b := range bands {
			for k := range Q[j] {
				Q[j][k] += b.Weight * (integral(j-k, b) + integral(j+k, b)) / 2
			}
		}
	}
	return Q
}

// Wiener returns the taps h[0], ..., h[len(c)−1] of the best filter for a record with the autocovariance r, where
// c[k] is the covariance of the wanted number with the record k steps back. The error is power − Σ h[k]c[k].
func Wiener(r func(int) float64, c []float64, power float64) (h []float64, err float64) {
	R := make([][]float64, len(c))
	for k := range R {
		R[k] = make([]float64, len(c))
		for j := range R[k] {
			R[k][j] = r(k - j)
		}
	}
	h, err = Solve(R, c), power
	for k := range h {
		err -= h[k] * c[k]
	}
	return h, err
}
