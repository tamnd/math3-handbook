package singular

// A Laurent is a finite sum of c[k] t^k on the unit circle, with k from
// negative to positive numbers.
type Laurent map[int]complex128

// Mul returns the product of two sums.
func (p Laurent) Mul(q Laurent) Laurent {
	out := Laurent{}
	for i, a := range p {
		for j, b := range q {
			out[i+j] += a * b
		}
	}
	return out.trim()
}

// Add returns p + c q.
func (p Laurent) Add(c complex128, q Laurent) Laurent {
	out := Laurent{}
	for k, a := range p {
		out[k] += a
	}
	for k, b := range q {
		out[k] += c * b
	}
	return out.trim()
}

func (p Laurent) trim() Laurent {
	for k, a := range p {
		if a == 0 {
			delete(p, k)
		}
	}
	return p
}

// S returns the singular Cauchy operator of the unit circle: the terms with
// k < 0 change their signs.
func (p Laurent) S() Laurent {
	out := Laurent{}
	for k, a := range p {
		if k < 0 {
			a = -a
		}
		out[k] = a
	}
	return out
}

// Apply returns a phi + b S phi.
func Apply(a, b, phi Laurent) Laurent { return a.Mul(phi).Add(1, b.Mul(phi.S())) }

// Transposed returns a psi - S(b psi).
func Transposed(a, b, psi Laurent) Laurent { return a.Mul(psi).Add(-1, b.Mul(psi).S()) }

// At returns the value of the sum at t.
func (p Laurent) At(t complex128) complex128 {
	sum := 0i
	for k, a := range p {
		term := a
		for i := 0; i < k; i++ {
			term *= t
		}
		for i := 0; i > k; i-- {
			term /= t
		}
		sum += term
	}
	return sum
}
