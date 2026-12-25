package filters

import "math"

// Exchange finds the 2K + 1 symmetric taps with the smallest largest weighted error over a grid with about dense(K + 1)
// points in the bands. It returns the taps, the level |δ| of the error, the frequencies of the K + 2 alternating
// extrema and the number of steps.
func Exchange(K int, bands []Band, dense int) (h []float64, level float64, ref []float64, steps int) {
	total := 0.0
	for _, b := range bands {
		total += b.B - b.A
	}
	var w, x, f, v []float64 // frequency, cos of it, wanted value, weight
	for _, b := range bands {
		m := int(math.Ceil(float64(dense*(K+1)) * (b.B - b.A) / total))
		for j := 0; j <= m; j++ {
			t := b.A + (b.B-b.A)*float64(j)/float64(m)
			w, x, f, v = append(w, t), append(x, math.Cos(t)), append(f, b.Want), append(v, b.Weight)
		}
	}
	idx := make([]int, K+2)
	for i := range idx {
		idx[i] = i * (len(w) - 1) / (K + 1)
	}
	for {
		steps++
		p, d := levelled(x, f, v, idx)
		e, big := make([]float64, len(w)), 0.0
		for i := range e {
			e[i] = v[i] * (f[i] - p(x[i]))
			big = math.Max(big, math.Abs(e[i]))
		}
		d = math.Abs(d)
		if big <= d*(1+1e-9) || steps == 100 {
			for _, i := range idx {
				ref = append(ref, w[i])
			}
			return interpolate(K, p), d, ref, steps
		}
		idx = extrema(e, d*(1-1e-7), K+2)
	}
}

// levelled solves v(x_i)(f(x_i) − p(x_i)) = (−1)^i d on the reference for the polynomial p of degree len(idx) − 2 and
// the number d. The polynomial is returned in its barycentric form.
func levelled(x, f, v []float64, idx []int) (p func(float64) float64, d float64) {
	// region level
	m := len(idx)
	mu, y := make([]float64, m), make([]float64, m)
	num, den, s := 0.0, 0.0, 1.0
	for i, a := range idx {
		mu[i] = 1
		for j, b := range idx {
			if j != i {
				mu[i] /= 2 * (x[a] - x[b])
			}
		}
		num += mu[i] * f[a]
		den += mu[i] * s / v[a]
		s = -s
	}
	d = num / den
	// endregion
	s = 1.0
	for i, a := range idx {
		y[i] = f[a] - s*d/v[a]
		s = -s
	}
	nodes := make([]float64, m)
	for i, a := range idx {
		nodes[i] = x[a]
	}
	return func(t float64) float64 {
		n, q := 0.0, 0.0
		for i := range nodes {
			if math.Abs(t-nodes[i]) < 1e-15 {
				return y[i]
			}
			c := mu[i] / (t - nodes[i])
			n, q = n+c*y[i], q+c
		}
		return n / q
	}, d
}

// extrema keeps the points with |e| ≥ d, takes the largest |e| in each run of one sign, and drops the smaller of the
// two ends until m points are left.
func extrema(e []float64, d float64, m int) []int {
	// region extrema
	var run []int
	for i := range e {
		if math.Abs(e[i]) < d {
			continue
		}
		if k := len(run) - 1; k >= 0 && e[run[k]]*e[i] > 0 {
			if math.Abs(e[i]) > math.Abs(e[run[k]]) {
				run[k] = i
			}
		} else {
			run = append(run, i)
		}
	}
	for len(run) > m {
		if math.Abs(e[run[0]]) < math.Abs(e[run[len(run)-1]]) {
			run = run[1:]
		} else {
			run = run[:len(run)-1]
		}
	}
	return run
	// endregion
}

// interpolate returns the taps of the amplitude p(cos w) of degree K, from its values at 2K + 1 equal steps.
func interpolate(K int, p func(float64) float64) []float64 {
	N := 2*K + 1
	a := make([]float64, K+1)
	for j := 0; j < N; j++ {
		w := 2 * math.Pi * float64(j) / float64(N)
		q := p(math.Cos(w))
		for k := range a {
			a[k] += 2 * q * math.Cos(float64(k)*w) / float64(N)
		}
	}
	a[0] /= 2
	return taps(a)
}
