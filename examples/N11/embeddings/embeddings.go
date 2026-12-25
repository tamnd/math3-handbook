// Package embeddings computes the constants of Chapter 2 of N11: the quotient
// of Sobolev's inequality for radial functions, and the constant of the
// Poincaré-Wirtinger inequality on two rooms with a corridor.
package embeddings

import "math"

// Radial is a radial function on R^n with its derivative in r.
type Radial struct {
	U, DU func(r float64) float64
}

// region quotient

// RadialQuotient returns the norm of u in L^{p*}(R^n) divided by the norm of
// its gradient in L^p(R^n), for 1 <= p < n. It uses r = e^s and the
// trapezoidal rule in s with the step 1/m on [-span, span].
func RadialQuotient(u Radial, n int, p float64, m int, span float64) float64 {
	d := float64(n)
	q := d * p / (d - p)
	steps := int(span) * m
	var top, bottom float64
	for i := -steps; i <= steps; i++ {
		r := math.Exp(float64(i) / float64(m))
		w := math.Pow(r, d) / float64(m) // r^{n-1} dr = r^n ds
		top += w * math.Pow(math.Abs(u.U(r)), q)
		bottom += w * math.Pow(math.Abs(u.DU(r)), p)
	}
	area := d * BallVolume(n) // the area of the unit sphere
	return math.Pow(area*top, 1/q) / math.Pow(area*bottom, 1/p)
}

// endregion

// BallVolume returns the volume of the unit ball in R^n.
func BallVolume(n int) float64 {
	h := float64(n) / 2
	return math.Pow(math.Pi, h) / math.Gamma(h+1)
}

// BestConstant returns the constant of Aubin and Talenti for p = 2, n >= 3.
func BestConstant(n int) float64 {
	d := float64(n)
	return math.Pow(math.Gamma(d)/math.Gamma(d/2), 1/d) / math.Sqrt(math.Pi*d*(d-2))
}

// Extremal returns the function (1 + r^2)^{-(n-2)/2}.
func Extremal(n int) Radial { return Power(float64(n-2) / 2) }

// Power returns the function (1 + r^2)^{-a}.
func Power(a float64) Radial {
	return Radial{
		U:  func(r float64) float64 { return math.Pow(1+r*r, -a) },
		DU: func(r float64) float64 { return -2 * a * r * math.Pow(1+r*r, -a-1) },
	}
}

// Scale returns the function u(tr).
func Scale(u Radial, t float64) Radial {
	return Radial{
		U:  func(r float64) float64 { return u.U(t * r) },
		DU: func(r float64) float64 { return t * u.DU(t*r) },
	}
}

// Cells is a plane domain made of square cells with m cells on a unit length.
type Cells struct {
	M    int
	Next [][]int // for each cell the cells that share a side with it
	X    []float64
}

// Dumbbell returns two unit squares joined by a corridor of length 1 and
// width w. The number w m must be an integer with the parity of m.
func Dumbbell(w float64, m int) Cells {
	k := int(math.Round(w * float64(m)))
	low := (m - k) / 2
	index := map[[2]int]int{}
	var list [][2]int
	for i := 0; i < 3*m; i++ {
		for j := 0; j < m; j++ {
			if i < m || i >= 2*m || (j >= low && j < low+k) {
				index[[2]int{i, j}] = len(list)
				list = append(list, [2]int{i, j})
			}
		}
	}
	c := Cells{M: m, Next: make([][]int, len(list)), X: make([]float64, len(list))}
	for a, p := range list {
		c.X[a] = (float64(p[0]) + 0.5) / float64(m)
		for _, e := range [][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}} {
			if b, ok := index[[2]int{p[0] + e[0], p[1] + e[1]}]; ok {
				c.Next[a] = append(c.Next[a], b)
			}
		}
	}
	return c
}

// apply writes minus the discrete Laplacian of v, with no flow through the
// boundary, into out.
func (c Cells) apply(v, out []float64) {
	s := float64(c.M * c.M)
	for a, next := range c.Next {
		sum := 0.0
		for _, b := range next {
			sum += v[a] - v[b]
		}
		out[a] = s * sum
	}
}

func dot(v, w []float64) float64 {
	sum := 0.0
	for i := range v {
		sum += v[i] * w[i]
	}
	return sum
}

// center subtracts the mean and divides by the norm.
func center(v []float64) {
	mean := 0.0
	for _, x := range v {
		mean += x
	}
	mean /= float64(len(v))
	for i := range v {
		v[i] -= mean
	}
	size := math.Sqrt(dot(v, v))
	for i := range v {
		v[i] /= size
	}
}

// solve returns the solution with mean 0 of the discrete Neumann problem with
// the right-hand side f of mean 0, by conjugate gradients.
func (c Cells) solve(f []float64) []float64 {
	x := make([]float64, len(f))
	r := append([]float64(nil), f...)
	p := append([]float64(nil), f...)
	q := make([]float64, len(f))
	rr := dot(r, r)
	stop := 1e-20 * rr
	for k := 0; k < 10*len(f) && rr > stop; k++ {
		c.apply(p, q)
		t := rr / dot(p, q)
		for i := range x {
			x[i] += t * p[i]
			r[i] -= t * q[i]
		}
		old := rr
		rr = dot(r, r)
		for i := range p {
			p[i] = r[i] + rr/old*p[i]
		}
	}
	return x
}

// region neumann

// FirstNeumann returns the least eigenvalue > 0 of minus the discrete
// Laplacian on c, and its eigenvector v, by steps of inverse iteration on the
// vectors of mean 0. Then 1/sqrt(lambda) is the constant of
// Poincaré-Wirtinger for p = 2.
func (c Cells) FirstNeumann(steps int) (lambda float64, v []float64) {
	v = append([]float64(nil), c.X...)
	center(v) // subtract the mean, then divide by the norm
	w := make([]float64, len(v))
	for k := 0; k < steps; k++ {
		v = c.solve(v) // the Neumann problem, by conjugate gradients
		center(v)
		c.apply(v, w)
		lambda = dot(v, w)
	}
	return lambda, v
}

// endregion
