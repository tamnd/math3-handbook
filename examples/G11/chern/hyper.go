package chern

import "fmt"

// region hyper
// TangentClass returns the coefficients t_0, ..., t_m of the total Chern
// class c(TX) = sum t_i h^i of a smooth complete intersection X of
// hypersurfaces of the degrees d_1, ..., d_r in CP^n, of complex dimension
// m = n - r. It expands (1 + h)^(n+1) / ((1 + d_1 h) ... (1 + d_r h)) and
// keeps the powers of h up to h^m.
func TangentClass(n int, d []int) []int64 {
	m := n - len(d)
	t := make([]int64, m+1)
	// (1 + h)^(n+1), by binomial coefficients.
	b := int64(1)
	for i := 0; i <= m && i <= n+1; i++ {
		t[i] = b
		b = b * int64(n+1-i) / int64(i+1)
	}
	// Divide by 1 + d h: u_i = t_i - d u_(i-1).
	for _, di := range d {
		for i := 1; i <= m; i++ {
			t[i] -= int64(di) * t[i-1]
		}
	}
	return t
}

// Degree returns <h^m, [X]> = d_1 ... d_r.
func Degree(d []int) int64 {
	p := int64(1)
	for _, di := range d {
		p *= int64(di)
	}
	return p
}

// ChernNumber returns <c_(i_1) ... c_(i_s)(TX), [X]> for a partition
// i_1 + ... + i_s = m of the dimension m of X.
func ChernNumber(n int, d []int, parts []int) (int64, error) {
	m := n - len(d)
	t := TangentClass(n, d)
	sum, v := 0, int64(1)
	for _, i := range parts {
		if i < 1 || i > m {
			return 0, fmt.Errorf("chern: part %d out of range", i)
		}
		sum += i
		v *= t[i]
	}
	if sum != m {
		return 0, fmt.Errorf("chern: the parts add up to %d, not %d", sum, m)
	}
	return v * Degree(d), nil
}

// Euler returns chi(X) = <c_m(TX), [X]>.
func Euler(n int, d []int) int64 {
	m := n - len(d)
	if m == 0 {
		return Degree(d)
	}
	v, _ := ChernNumber(n, d, []int{m})
	return v
}

// endregion
