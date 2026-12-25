package ztransform

import "math/cmplx"

// SchurCohn returns the test numbers of the monic polynomial zᴺ + c[1]zᴺ⁻¹ + ... + c[N], with c[0] = 1, and reports
// whether all its roots lie inside the unit circle. The test stops at the first number with a modulus of 1 or more.
func SchurCohn(c []complex128) (test []complex128, stable bool) {
	// region schur-cohn
	c = append([]complex128(nil), c...)
	for n := len(c) - 1; n > 0; n-- {
		k := c[n]
		test = append(test, k)
		m := real(k)*real(k) + imag(k)*imag(k)
		if m >= 1 {
			return test, false
		}
		q := make([]complex128, n)
		for j := range q {
			q[j] = (c[j] - k*cmplx.Conj(c[n-j])) / complex(1-m, 0)
		}
		c = q
	}
	return test, true
	// endregion
}
