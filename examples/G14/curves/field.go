package curves

// This file serves G14, Chapter 6, "Riemann-Roch for curves".

// Field is a field of order P^n. Its elements are the numbers from 0 to Order - 1. The digits of a number in base P are
// the coefficients of a polynomial in one variable, and the product is taken modulo an irreducible polynomial.
type Field struct {
	P, Order int
	modulus  []int // the coefficients below the leading term 1, the constant first
}

// NewField returns the field of order p^n. It tries the monic polynomials of degree n, until 1 is not a power of the
// variable with an exponent below p^n - 1. Then all nonzero elements are powers of the variable, and the ring is a
// field.
func NewField(p, n int) *Field {
	order := 1
	for range n {
		order *= p
	}
	for code := 1; code < order; code++ {
		f := &Field{p, order, digits(p, n, code)}
		x := p // the variable itself
		if n == 1 {
			x = f.reduce([]int{0, 1})
		}
		exponent := 1
		for v := x; v != 1 && v != 0 && exponent < order; exponent++ {
			v = f.Mul(v, x)
		}
		if exponent == order-1 {
			return f
		}
	}
	panic("p is not a prime number")
}

// Add returns a + b.
func (f *Field) Add(a, b int) int {
	sum := 0
	for unit := 1; unit < f.Order; unit *= f.P {
		sum += (a/unit + b/unit) % f.P * unit
	}
	return sum
}

// Mul returns ab.
func (f *Field) Mul(a, b int) int {
	n := len(f.modulus)
	u, v := digits(f.P, n, a), digits(f.P, n, b)
	product := make([]int, 2*n)
	for i := range u {
		for j := range v {
			product[i+j] += u[i] * v[j]
		}
	}
	return f.reduce(product)
}

// Power returns a^e for e >= 0.
func (f *Field) Power(a, e int) int {
	v := 1
	for range e {
		v = f.Mul(v, a)
	}
	return v
}

// reduce returns the element of a polynomial, modulo the irreducible polynomial.
func (f *Field) reduce(a []int) int {
	n := len(f.modulus)
	for i := len(a) - 1; i >= n; i-- {
		for j, c := range f.modulus {
			a[i-n+j] += a[i] % f.P * (f.P - c)
		}
	}
	value := 0
	for i := n - 1; i >= 0; i-- {
		value = value*f.P + a[i]%f.P
	}
	return value
}

func digits(p, n, a int) []int {
	out := make([]int, n)
	for i := range out {
		out[i], a = a%p, a/p
	}
	return out
}

// gcd returns the greatest common divisor of two polynomials over F_p, up to a constant factor. The first one is not 0.
func gcd(p int, a, b []int) []int {
	a, b = trim(p, a), trim(p, b)
	for len(b) > 0 {
		for len(a) >= len(b) {
			// Cancel the leading term of a: multiply a by the leading coefficient of b, which is not 0.
			lead, factor, shift := b[len(b)-1], a[len(a)-1], len(a)-len(b)
			next := make([]int, len(a))
			for i, c := range a {
				next[i] = lead * c
			}
			for i, c := range b {
				next[i+shift] += (p - factor) * c
			}
			a = trim(p, next)
		}
		a, b = b, a
	}
	return a
}

// trim reduces the coefficients modulo p and removes the zeros at the end.
func trim(p int, a []int) []int {
	out := make([]int, len(a))
	for i, c := range a {
		out[i] = c % p
	}
	for len(out) > 0 && out[len(out)-1] == 0 {
		out = out[:len(out)-1]
	}
	return out
}
