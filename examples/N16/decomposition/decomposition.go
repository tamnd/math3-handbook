// Package decomposition finds the ergodic parts of finite systems and
// estimates conditional measures from points, for Chapter 10 of N16.
package decomposition

import (
	"math"
	"math/rand/v2"
)

// region components

// Components returns the ergodic parts of the map t of {0, ..., n-1} that
// keeps the weights w. part[x] is the number of the part of x, or -1 if
// w[x] = 0, and size[p] is the number of points of the part p.
func Components(t []int, w []float64) (part, size []int) {
	part = make([]int, len(t))
	for x := range part {
		part[x] = -1
	}
	for x := range t {
		if w[x] == 0 || part[x] >= 0 {
			continue
		}
		p := len(size)
		size = append(size, 0)
		for y := x; part[y] < 0; y = t[y] {
			part[y] = p
			size[p]++
		}
	}
	return part, size
}

// endregion

// CatGrid returns the cat map (x, y) -> (2x + y, x + y) on the grid of the
// n^2 points modulo n, where the point (x, y) has the number nx + y, and the
// equal weights 1/n^2.
func CatGrid(n int) (t []int, w []float64) {
	t = make([]int, n*n)
	w = make([]float64, n*n)
	for x := range n {
		for y := range n {
			t[n*x+y] = n*((2*x+y)%n) + (x+y)%n
			w[n*x+y] = 1 / float64(n*n)
		}
	}
	return t, w
}

// Order returns the order of the matrix of the cat map modulo n.
func Order(n int) int {
	one := [4]int{1 % n, 0, 0, 1 % n}
	m, k := [4]int{2 % n, 1 % n, 1 % n, 1 % n}, 1
	for ; m != one; k++ {
		m = [4]int{(2*m[0] + m[2]) % n, (2*m[1] + m[3]) % n, (m[0] + m[2]) % n, (m[1] + m[3]) % n}
	}
	return k
}

// Points returns n independent points of the unit square with the density
// x + y, or the uniform density if flat is true, from the generator with the
// given seed. The density x + y is the mean of the densities 2x and 2y, so a
// fair coin chooses the coordinate that is the square root of a uniform number.
func Points(n int, seed uint64, flat bool) [][2]float64 {
	r := rand.New(rand.NewPCG(seed, 0))
	p := make([][2]float64, n)
	for i := range p {
		x, y := r.Float64(), r.Float64()
		if !flat {
			if r.IntN(2) == 0 {
				x = math.Sqrt(x)
			} else {
				y = math.Sqrt(y)
			}
		}
		p[i] = [2]float64{x, y}
	}
	return p
}

// Histogram cuts the square into strips vertical strips of equal width, and
// each strip into cells. It returns the number of the points of each strip,
// and the density of the points of a strip in each of its cells.
func Histogram(p [][2]float64, strips, cells int) (count []int, density [][]float64) {
	count = make([]int, strips)
	density = make([][]float64, strips)
	for s := range density {
		density[s] = make([]float64, cells)
	}
	for _, q := range p {
		s := min(int(q[0]*float64(strips)), strips-1)
		c := min(int(q[1]*float64(cells)), cells-1)
		count[s]++
		density[s][c]++
	}
	for s, n := range count {
		for c := range density[s] {
			density[s][c] *= float64(cells) / float64(n)
		}
	}
	return count, density
}
