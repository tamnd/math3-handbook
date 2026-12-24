// Package propertyt computes the numbers of the chapter on Kazhdan's
// property (T): link graphs, gaps of Cayley graphs and sums of squares
// in group rings.
package propertyt

import (
	"math"
	"sort"
)

// A relation xyz = 1 of length three. The letter j stands for the generator
// number j, with j = 1, ..., k, and -j stands for its inverse.
type Relation [3]int

// vertex gives the letters 1, ..., k the numbers 0, ..., k-1 and the letters
// -1, ..., -k the numbers k, ..., 2k-1.
func vertex(letter, k int) int {
	if letter > 0 {
		return letter - 1
	}
	return k - letter - 1
}

// region link
// LinkGraph returns the matrix W of the link graph: W[a][b] is the number of
// the edges between a and b.
func LinkGraph(k int, relations []Relation) [][]float64 {
	w := newMatrix(2 * k)
	for _, r := range relations {
		for i := range r {
			a := vertex(-r[i], k)
			b := vertex(r[(i+1)%3], k)
			w[a][b]++
			w[b][a]++
		}
	}
	return w
}

// endregion

// Lambda1 returns the second smallest eigenvalue of 1 - A for the averaging
// operator A of the graph with the matrix w. It is 0 if the graph is not
// connected, and so it is the least positive eigenvalue if the graph is.
func Lambda1(w [][]float64) float64 {
	n := make([]float64, len(w))
	for a := range w {
		for _, x := range w[a] {
			n[a] += x
		}
		if n[a] == 0 {
			return 0
		}
	}
	c := newMatrix(len(w))
	for a := range w {
		for b := range w {
			c[a][b] = w[a][b] / math.Sqrt(n[a]*n[b])
		}
	}
	values, _ := Eigen(c)
	return 1 - values[len(values)-2]
}

// Constant returns the number sqrt(2(2 - 1/lambda)) and true if lambda is more
// than 1/2.
func Constant(lambda float64) (float64, bool) {
	if lambda <= 0.5 {
		return 0, false
	}
	return math.Sqrt(2 * (2 - 1/lambda)), true
}

// SevenGenerators is the list of the relations x_i x_{i+1} x_{i+3} = 1 with
// indices mod 7. The generator x_i has the letter i + 1.
func SevenGenerators() []Relation {
	var r []Relation
	for i := range 7 {
		r = append(r, Relation{i + 1, (i+1)%7 + 1, (i+3)%7 + 1})
	}
	return r
}

func newMatrix(n int) [][]float64 {
	m := make([][]float64, n)
	for i := range m {
		m[i] = make([]float64, n)
	}
	return m
}

// Eigen returns the eigenvalues of a symmetric matrix in increasing order and
// an orthonormal system of eigenvectors, by the rotations of Jacobi.
func Eigen(m [][]float64) ([]float64, [][]float64) {
	n := len(m)
	a, v := newMatrix(n), newMatrix(n)
	for i := range n {
		copy(a[i], m[i])
		v[i][i] = 1
	}
	for sweep := 0; sweep < 100; sweep++ {
		off := 0.0
		for i := range n {
			for j := range i {
				off += a[i][j] * a[i][j]
			}
		}
		if off < 1e-28 {
			break
		}
		for p := range n {
			for q := p + 1; q < n; q++ {
				if a[p][q] == 0 {
					continue
				}
				theta := (a[q][q] - a[p][p]) / (2 * a[p][q])
				t := 1 / (math.Abs(theta) + math.Hypot(theta, 1))
				if theta < 0 {
					t = -t
				}
				c := 1 / math.Hypot(t, 1)
				s := t * c
				for i := range n {
					x, y := a[i][p], a[i][q]
					a[i][p], a[i][q] = c*x-s*y, s*x+c*y
				}
				for i := range n {
					x, y := a[p][i], a[q][i]
					a[p][i], a[q][i] = c*x-s*y, s*x+c*y
					x, y = v[p][i], v[q][i]
					v[p][i], v[q][i] = c*x-s*y, s*x+c*y
				}
			}
		}
	}
	order := make([]int, n)
	for i := range order {
		order[i] = i
	}
	sort.Slice(order, func(i, j int) bool { return a[order[i]][order[i]] < a[order[j]][order[j]] })
	values, vectors := make([]float64, n), make([][]float64, n)
	for i, k := range order {
		values[i], vectors[i] = a[k][k], v[k]
	}
	return values, vectors
}
