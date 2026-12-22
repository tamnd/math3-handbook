// Package weights computes with weights of the classes A_p on tables: the
// characteristic over all intervals, the algorithm of Rubio de Francia, and
// lower bounds for operator norms on weighted L^2 spaces.
package weights

import "math"

// Characteristic returns the largest value of (mean of w)(mean of v)^(p-1)
// over all blocks of neighboring cells, and the first and the last cell of a
// best block. The tables hold the means of w and of v = w^(-1/(p-1)) over
// cells of equal length.
func Characteristic(w, v []float64, p float64) (best float64, from, to int) {
	// region characteristic
	for i := range w {
		sumW, sumV := 0.0, 0.0
		for j := i; j < len(w); j++ {
			sumW += w[j]
			sumV += v[j]
			cells := float64(j - i + 1)
			c := sumW / cells * math.Pow(sumV/cells, p-1)
			if c > best {
				best, from, to = c, i, j
			}
		}
	}
	return best, from, to
	// endregion
}

// Dual returns the table of w^(-1/(p-1)).
func Dual(w []float64, p float64) []float64 {
	v := make([]float64, len(w))
	for i, x := range w {
		v[i] = math.Pow(x, -1/(p-1))
	}
	return v
}

// Maximal returns for each cell the largest mean of h >= 0 over the blocks of
// neighboring cells that contain it.
func Maximal(h []float64) []float64 {
	n := len(h)
	out := make([]float64, n)
	mean := make([]float64, n)
	for i := 0; i < n; i++ {
		sum := 0.0
		for j := i; j < n; j++ {
			sum += h[j]
			mean[j] = sum / float64(j-i+1)
		}
		best := 0.0
		for j := n - 1; j >= i; j-- {
			best = math.Max(best, mean[j])
			out[j] = math.Max(out[j], best)
		}
	}
	return out
}

// Majorant returns the first terms of the algorithm of Rubio de Francia for
// the operator S with the bound b on l^2.
func Majorant(h []float64, s func([]float64) []float64, b float64, terms int) []float64 {
	// region algorithm
	g := append([]float64(nil), h...)
	term := h
	for k := 1; k <= terms; k++ {
		term = s(term)
		for i := range term {
			term[i] /= 2 * b
			g[i] += term[i]
		}
	}
	return g
	// endregion
}

// Norm returns the norm of a table in l^2.
func Norm(h []float64) float64 {
	sum := 0.0
	for _, x := range h {
		sum += x * x
	}
	return math.Sqrt(sum)
}

// DyadicNorm returns a lower bound for the norm of the dyadic maximal
// function on L^2 with the weight |x|^a. It uses functions that are constant
// on the intervals I_j = [2^(-j-1), 2^(-j)) for j = 0, ..., levels-1. In each
// step the maximal function is replaced by the linear operator of the best
// dyadic intervals, and one step of the power method follows. So the quotient
// grows. The unknown is g(j) = f(j) sqrt(w(I_j)), with the norm of l^2.
func DyadicNorm(a float64, levels, steps int) float64 {
	spread := make([]float64, levels)
	for j := range spread {
		spread[j] = math.Sin(math.Pi * float64(j+1) / float64(levels+1))
	}
	first := make([]float64, levels)
	first[0] = 1
	best := 0.0
	for _, g := range [][]float64{spread, first} {
		for s := 0; s < steps; s++ {
			n := Norm(g)
			for j := range g {
				g[j] /= n
			}
			var out []float64
			out, g = dyadicStep(a, g)
			best = math.Max(best, Norm(out))
		}
	}
	return best
}

// dyadicStep returns the maximal function of g, and the transpose of its
// linear operator applied to it.
func dyadicStep(a float64, g []float64) (out, next []float64) {
	n := len(g)
	q := math.Pow(2, (a-1)/2)
	u := math.Pow(2, -(1+a)/2)
	// mean[j] is the mean over [0, 2^(-j)), times sqrt(w(I_j)).
	mean := make([]float64, n+1)
	for j := n - 1; j >= 0; j-- {
		mean[j] = g[j]/2 + q*mean[j+1]
	}
	out, next = make([]float64, n), make([]float64, n)
	load := make([]float64, n)
	run, at, factor := 0.0, -1, 1.0
	for j := range g {
		run *= u
		factor *= u
		if mean[j] >= run {
			run, at, factor = mean[j], j, 1
		}
		if g[j] > run {
			out[j] = g[j]
			next[j] += g[j]
		} else {
			out[j] = run
			load[at] += run * factor
		}
	}
	sum := 0.0
	for j := range load {
		sum = sum*q + load[j]
		next[j] += sum / 2
	}
	return out, next
}

// HilbertNorm returns a lower bound for the norm of the discrete Hilbert
// transform divided by pi on l^2 with the weight |m|^a (and 1 for m = 0). It
// uses the sequences on -size, ..., size and the power method.
func HilbertNorm(a float64, size, steps int) float64 {
	n := 2*size + 1
	root, inverse := make([]float64, n), make([]float64, n)
	x := make([]float64, n)
	for i := range root {
		m := math.Abs(float64(i - size))
		root[i] = math.Pow(math.Max(m, 1), a/2)
		inverse[i] = 1 / root[i]
		x[i] = 1 / (1 + math.Abs(float64(i-size)-0.3))
	}
	kernel := make([]float64, n)
	for k := 1; k < n; k++ {
		kernel[k] = 1 / (math.Pi * float64(k))
	}
	apply := func(x, in, out []float64) []float64 {
		y := make([]float64, n)
		for i := range y {
			sum := 0.0
			for j := 0; j < i; j++ {
				sum += x[j] * in[j] * kernel[i-j]
			}
			for j := i + 1; j < n; j++ {
				sum -= x[j] * in[j] * kernel[j-i]
			}
			y[i] = sum * out[i]
		}
		return y
	}
	best := 0.0
	for s := 0; s < steps; s++ {
		norm := Norm(x)
		for i := range x {
			x[i] /= norm
		}
		y := apply(x, inverse, root)
		best = math.Max(best, Norm(y))
		x = apply(y, root, inverse)
	}
	return best
}
