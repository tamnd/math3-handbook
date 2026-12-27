// Package multipole computes the sums of q_j log(z - z_j) over the charges q_j
// at the points z_j of the plane. It has the multipole expansion, the three
// translations and the fast multipole method of volume N24, Section 12.8.
//
// For real charges the real part of the sum is the sum of q_j log|z - z_j|. The
// imaginary part depends on the choice of a branch, and only the real part has
// a meaning then. The derivative, the sum of q_j/(z - z_j), has no such
// problem, and it is also useful for complex charges.
package multipole

import "math/cmplx"

// An Expansion has the numbers a_0, a_1, ..., a_p. As a multipole expansion
// around c it stands for a_0 log(z-c) + a_1/(z-c) + ... + a_p/(z-c)^p. As a
// local expansion it stands for a_0 + a_1 (z-c) + ... + a_p (z-c)^p.
type Expansion []complex128

// Multipole returns the multipole expansion around c of the charges q at z.
func Multipole(z, q []complex128, c complex128, p int) Expansion {
	// region multipole
	a := make(Expansion, p+1)
	for j := range z {
		a[0] += q[j]
		power := q[j]
		for k := 1; k <= p; k++ {
			power *= z[j] - c
			a[k] -= power / complex(float64(k), 0)
		}
	}
	return a
	// endregion
}

// Outside returns the value at z of the multipole expansion a around c.
func (a Expansion) Outside(c, z complex128) complex128 {
	v := 1 / (z - c)
	s := 0i
	for k := len(a) - 1; k >= 1; k-- {
		s = (s + a[k]) * v
	}
	return a[0]*cmplx.Log(z-c) + s
}

// Inside returns the value and the derivative at z of the local expansion a
// around c.
func (a Expansion) Inside(c, z complex128) (value, slope complex128) {
	w := z - c
	for l := len(a) - 1; l >= 0; l-- {
		slope = slope*w + value
		value = value*w + a[l]
	}
	return value, slope
}

// binomial[n][k] is the binomial coefficient, for n <= 2*limit.
const limit = 60

var binomial = func() [2*limit + 1][2*limit + 1]float64 {
	var b [2*limit + 1][2*limit + 1]float64
	for n := range b {
		b[n][0] = 1
		for k := 1; k <= n; k++ {
			b[n][k] = b[n-1][k-1] + b[n-1][k]
		}
	}
	return b
}()

func powers(z complex128, p int) []complex128 {
	w := make([]complex128, p+1)
	w[0] = 1
	for k := 1; k <= p; k++ {
		w[k] = w[k-1] * z
	}
	return w
}

// region translations

// Shift returns the multipole expansion around a new center. The old center
// minus the new center is d.
func (a Expansion) Shift(d complex128) Expansion {
	p := len(a) - 1
	w := powers(d, p)
	b := make(Expansion, p+1)
	b[0] = a[0]
	for l := 1; l <= p; l++ {
		b[l] = -a[0] * w[l] / complex(float64(l), 0)
		for k := 1; k <= l; k++ {
			b[l] += a[k] * w[l-k] * complex(binomial[l-1][k-1], 0)
		}
	}
	return b
}

// ToLocal returns the local expansion around a new center for a multipole
// expansion. The old center minus the new center is d.
func (a Expansion) ToLocal(d complex128) Expansion {
	p := len(a) - 1
	w := powers(1/d, p)
	c := make(Expansion, p+1) // (-1)^k a_k / d^k
	for k := range c {
		c[k] = a[k] * w[k]
		if k%2 == 1 {
			c[k] = -c[k]
		}
	}
	b := make(Expansion, p+1)
	b[0] = a[0] * cmplx.Log(-d)
	for k := 1; k <= p; k++ {
		b[0] += c[k]
	}
	for l := 1; l <= p; l++ {
		s := -a[0] / complex(float64(l), 0)
		for k := 1; k <= p; k++ {
			s += c[k] * complex(binomial[l+k-1][k-1], 0)
		}
		b[l] = s * w[l]
	}
	return b
}

// ShiftLocal returns the local expansion around a new center. The new center
// minus the old center is d.
func (a Expansion) ShiftLocal(d complex128) Expansion {
	p := len(a) - 1
	w := powers(d, p)
	b := make(Expansion, p+1)
	for l := range b {
		for k := l; k <= p; k++ {
			b[l] += a[k] * w[k-l] * complex(binomial[k][l], 0)
		}
	}
	return b
}

// endregion
