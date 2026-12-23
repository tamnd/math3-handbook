package haar

import "math"

func identity(n int) [][]float64 {
	q := make([][]float64, n)
	for i := range q {
		q[i] = make([]float64, n)
		q[i][i] = 1
	}
	return q
}

func norm(w []float64) float64 {
	var s float64
	for _, x := range w {
		s += x * x
	}
	return math.Sqrt(s)
}

// Defect returns the largest absolute value of an entry of q^T q - I.
func Defect(q [][]float64) float64 {
	var d float64
	for i := range q {
		for j := range q {
			var s float64
			for k := range q {
				s += q[k][i] * q[k][j]
			}
			if i == j {
				s--
			}
			d = max(d, math.Abs(s))
		}
	}
	return d
}

// Determinant returns the determinant of q by elimination on a copy.
func Determinant(q [][]float64) float64 {
	n := len(q)
	a := make([][]float64, n)
	for i := range q {
		a[i] = append([]float64(nil), q[i]...)
	}
	det := 1.0
	for c := range n {
		p := c
		for i := c + 1; i < n; i++ {
			if math.Abs(a[i][c]) > math.Abs(a[p][c]) {
				p = i
			}
		}
		if a[p][c] == 0 {
			return 0
		}
		if p != c {
			a[p], a[c] = a[c], a[p]
			det = -det
		}
		det *= a[c][c]
		for i := c + 1; i < n; i++ {
			f := a[i][c] / a[c][c]
			for j := c; j < n; j++ {
				a[i][j] -= f * a[c][j]
			}
		}
	}
	return det
}
