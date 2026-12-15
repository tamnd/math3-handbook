package perron

// A2, Chapter 13: Matrix analysis. This file computes the Perron root
// and the Perron vector of an irreducible nonnegative matrix (Section
// 13.6) by the power method, with the bounds of Collatz and Wielandt
// as the test to stop. It also tests a nonnegative matrix for being
// irreducible and for being primitive through its graph.

import (
	"errors"
	"math"
)

// ErrShape reports a matrix that is not square or that is empty.
var ErrShape = errors.New("perron: the matrix is not square")

// ErrNegative reports a matrix with a negative entry.
var ErrNegative = errors.New("perron: the matrix has a negative entry")

// ErrNoConvergence reports that the bounds did not meet within the
// allowed number of steps.
var ErrNoConvergence = errors.New("perron: no convergence")

// Result is the output of Vector. The Perron root r satisfies
// Lower <= r <= Upper, and X is a positive vector with sum 1.
type Result struct {
	Lower, Upper float64
	X            []float64
	Steps        int
}

func check(a [][]float64) error {
	n := len(a)
	if n == 0 {
		return ErrShape
	}
	for _, row := range a {
		if len(row) != n {
			return ErrShape
		}
		for _, v := range row {
			if v < 0 {
				return ErrNegative
			}
		}
	}
	return nil
}

// Bounds returns the smallest and the largest of the ratios
// (Ax)_i / x_i for a positive vector x. For an irreducible
// nonnegative matrix the Perron root lies between them.
func Bounds(a [][]float64, x []float64) (lo, hi float64) {
	lo, hi = math.Inf(1), math.Inf(-1)
	for i, row := range a {
		s := 0.0
		for j, v := range row {
			s += v * x[j]
		}
		q := s / x[i]
		lo = math.Min(lo, q)
		hi = math.Max(hi, q)
	}
	return lo, hi
}

// Vector runs the power method on A + I from the vector with equal
// entries, and stops when the Collatz-Wielandt bounds for A differ by
// at most tol times the upper bound. The shift by I makes the method
// work for matrices that are irreducible but not primitive.
func Vector(a [][]float64, tol float64, maxSteps int) (Result, error) {
	if err := check(a); err != nil {
		return Result{}, err
	}
	n := len(a)
	// region power
	x := make([]float64, n)
	for i := range x {
		x[i] = 1 / float64(n)
	}
	y := make([]float64, n)
	for step := 1; step <= maxSteps; step++ {
		sum := 0.0
		for i, row := range a {
			s := x[i] // the shift: (A + I)x
			for j, v := range row {
				s += v * x[j]
			}
			y[i] = s
			sum += s
		}
		for i := range x {
			x[i] = y[i] / sum
		}
		lo, hi := Bounds(a, x)
		if hi-lo <= tol*hi {
			return Result{Lower: lo, Upper: hi, X: x, Steps: step}, nil
		}
	}
	// endregion
	lo, hi := Bounds(a, x)
	return Result{Lower: lo, Upper: hi, X: x, Steps: maxSteps}, ErrNoConvergence
}

// reach returns the boolean matrix of the pairs (i, j) with a walk of
// length at least 1 from i to j in the graph of a.
func reach(a [][]float64) [][]bool {
	n := len(a)
	r := make([][]bool, n)
	for i := range r {
		r[i] = make([]bool, n)
		for j := range r[i] {
			r[i][j] = a[i][j] > 0
		}
	}
	for k := 0; k < n; k++ { // Warshall's closure
		for i := 0; i < n; i++ {
			if r[i][k] {
				for j := 0; j < n; j++ {
					if r[k][j] {
						r[i][j] = true
					}
				}
			}
		}
	}
	return r
}

// IsIrreducible reports whether for all i and j some power A^k with
// k >= 1 has a positive entry (i, j): the graph of A is strongly
// connected and, for n = 1, the entry is positive.
func IsIrreducible(a [][]float64) (bool, error) {
	if err := check(a); err != nil {
		return false, err
	}
	for _, row := range reach(a) {
		for _, ok := range row {
			if !ok {
				return false, nil
			}
		}
	}
	return true, nil
}

// IsPrimitive reports whether some power of A is positive, and returns
// the least such power. It tests the powers up to Wielandt's bound
// (n - 1)^2 + 1.
func IsPrimitive(a [][]float64) (bool, int, error) {
	if err := check(a); err != nil {
		return false, 0, err
	}
	n := len(a)
	pat := make([][]bool, n)
	for i := range pat {
		pat[i] = make([]bool, n)
		for j := range pat[i] {
			pat[i][j] = a[i][j] > 0
		}
	}
	p := pat
	for k := 1; k <= (n-1)*(n-1)+1; k++ {
		all := true
		for i := 0; i < n && all; i++ {
			for j := 0; j < n; j++ {
				if !p[i][j] {
					all = false
					break
				}
			}
		}
		if all {
			return true, k, nil
		}
		q := make([][]bool, n)
		for i := range q {
			q[i] = make([]bool, n)
			for l := 0; l < n; l++ {
				if p[i][l] {
					for j := 0; j < n; j++ {
						if pat[l][j] {
							q[i][j] = true
						}
					}
				}
			}
		}
		p = q
	}
	return false, 0, nil
}
