package su2

import "math"

// Couple returns the coefficients of the copy of V_m in the tensor product
// of V_a and V_b, where m = a+b-2r. Entry [j][i] belongs to the basis vector
// p_j of V_m and to the product of p_i and p_{j+r-i}.
//
// region couple
func Couple(a, b, r int) [][]float64 {
	// step is the factor in F p_i = step(m, i) p_{i+1}.
	step := func(m, i int) float64 { return math.Sqrt(float64((i + 1) * (m - i))) }
	m := a + b - 2*r
	c := make([][]float64, m+1)
	for j := range c {
		c[j] = make([]float64, a+1)
	}
	c[0][0] = 1
	norm := 1.0
	for i := range r {
		c[0][i+1] = -c[0][i] * step(b, r-i-1) / step(a, i)
		norm += c[0][i+1] * c[0][i+1]
	}
	for i := range r + 1 {
		c[0][i] /= math.Sqrt(norm)
	}
	for j := range m {
		for i, x := range c[j] {
			k := j + r - i
			if k < 0 || k > b {
				continue
			}
			if i < a {
				c[j+1][i+1] += x * step(a, i) / step(m, j)
			}
			if k < b {
				c[j+1][i] += x * step(b, k) / step(m, j)
			}
		}
	}
	return c
}

// endregion
