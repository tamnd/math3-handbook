package growth

import "math"

// Ball lists the elements of B(n) in the order of their lengths. The number inner is b(n-1), and next[x] has the places
// of the elements xs in the list for the generators s. For x outside B(n-1) only the elements xs in B(n) are in next[x].
func Ball[E comparable](one E, gens []E, mul func(g, s E) E, n int) (elements []E, inner int, next [][]int) {
	place := map[E]int{one: 0}
	elements = []E{one}
	start := 0
	for k := 1; k <= n; k++ {
		inner = len(elements)
		for _, g := range elements[start:inner] {
			for _, s := range gens {
				h := mul(g, s)
				if _, seen := place[h]; !seen {
					place[h] = len(elements)
					elements = append(elements, h)
				}
			}
		}
		start = inner
	}
	next = make([][]int, len(elements))
	for x, g := range elements {
		for _, s := range gens {
			if y, in := place[mul(g, s)]; in {
				next[x] = append(next[x], y)
			}
		}
	}
	return elements, inner, next
}

func dot(u, v []float64) float64 {
	sum := 0.0
	for i := range u {
		sum += u[i] * v[i]
	}
	return sum
}

// region harmonic

// Extend changes f[0], ..., f[m-1] so that f is harmonic at these points.
// The other values stay. next[x] has the places of the points xs. It makes
// the sum of the squares (f(xs) - f(x))^2 least by conjugate gradients.
func Extend(next [][]int, m int, f []float64, eps float64) {
	slope := func(f []float64) []float64 {
		r := make([]float64, m)
		for x := range r {
			for _, y := range next[x] {
				r[x] += f[y] - f[x]
			}
		}
		return r
	}
	r := slope(f)
	p := make([]float64, len(f)) // the direction of a step, 0 on the sphere
	copy(p, r)
	for size := dot(r, r); size > eps*eps; {
		q := slope(p)
		step := -size / dot(q, p[:m])
		for x := range r {
			f[x] += step * p[x]
			r[x] += step * q[x]
		}
		last := size
		size = dot(r, r)
		for x := range r {
			p[x] = r[x] + size/last*p[x]
		}
	}
}

// endregion

// Slope2 returns the sum of |f(xs) - f(x)|^2 over s and over the first m points x.
func Slope2(next [][]int, m int, f []float64) float64 {
	sum := 0.0
	for x := 0; x < m; x++ {
		for _, y := range next[x] {
			sum += (f[y] - f[x]) * (f[y] - f[x])
		}
	}
	return sum
}

// Profile solves exr:grow-harmonic-dimension. For the first m points x of a ball it returns the matrix of the numbers
// u_y(x) - u_y(1), where u_y is harmonic at the first inner points, and the energy product of u_y with each such f is
// f(y) - f(1). The energy is the mean over the ball of the squares of the slopes, each edge counted once.
func Profile(next [][]int, inner, m int) [][]float64 {
	size := len(next)
	solve := func(y, free int) []float64 {
		// f(xs) - f(x) sums to -1 at y and to 1 at 0, for x < free; f is 0 at the other points.
		f := make([]float64, size)
		r := make([]float64, free)
		if y != 0 {
			r[0] -= 1
			if y < free {
				r[y] += 1
			}
		}
		p := make([]float64, size)
		copy(p, r)
		for s := dot(r, r); s > 1e-14; {
			q := make([]float64, free)
			for x := range q {
				for _, z := range next[x] {
					q[x] += p[x] - p[z]
				}
			}
			step := s / dot(q, p[:free])
			for x := range r {
				f[x] += step * p[x]
				r[x] -= step * q[x]
			}
			last := s
			s = dot(r, r)
			for x := range r {
				p[x] = r[x] + s/last*p[x]
			}
		}
		return f
	}
	g := make([][]float64, m)
	for y := range g {
		all, zero := solve(y, size), solve(y, inner)
		g[y] = make([]float64, m)
		for x := range g[y] {
			g[y][x] = float64(size) * (all[x] - zero[x] - all[0] + zero[0])
		}
	}
	return g
}

// Eigenvalues returns the eigenvalues of a symmetric matrix, the largest first, by Jacobi's rotations.
func Eigenvalues(a [][]float64) []float64 {
	n := len(a)
	for sweep := 0; sweep < 60; sweep++ {
		off := 0.0
		for i := 0; i < n; i++ {
			for j := 0; j < i; j++ {
				off += a[i][j] * a[i][j]
				if math.Abs(a[i][j]) < 1e-300 {
					continue
				}
				theta := (a[j][j] - a[i][i]) / (2 * a[i][j])
				t := 1 / (math.Abs(theta) + math.Hypot(theta, 1))
				if theta < 0 {
					t = -t
				}
				c := 1 / math.Hypot(t, 1)
				s := t * c
				for k := 0; k < n; k++ {
					a[k][i], a[k][j] = c*a[k][i]-s*a[k][j], s*a[k][i]+c*a[k][j]
				}
				for k := 0; k < n; k++ {
					a[i][k], a[j][k] = c*a[i][k]-s*a[j][k], s*a[i][k]+c*a[j][k]
				}
			}
		}
		if off < 1e-24 {
			break
		}
	}
	d := make([]float64, n)
	for i := range d {
		d[i] = a[i][i]
	}
	for i := range d {
		for j := range d {
			if d[i] > d[j] {
				d[i], d[j] = d[j], d[i]
			}
		}
	}
	return d
}
