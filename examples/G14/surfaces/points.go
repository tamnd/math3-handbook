package surfaces

// This file serves G14, Chapter 7, "Riemann-Roch for surfaces".

// Value returns f(x) modulo p for the polynomial f with the given coefficients, the constant first.
func Value(p, x int, f ...int) int {
	value := 0
	for i := len(f) - 1; i >= 0; i-- {
		value = (value*x + f[i]) % p
	}
	return (value + p) % p
}

// region points

// Symbol returns 1, 0 or -1 if a is a nonzero square, zero or no square modulo the odd prime p. It computes the power
// of a with the exponent (p-1)/2.
func Symbol(a, p int) int {
	power := 1
	for range (p - 1) / 2 {
		power = power * a % p
	}
	if power == p-1 {
		return -1
	}
	return power
}

// Points counts the points of y^2 = f(x) over the field with p elements, with one point at infinity. The degree of f
// is odd.
func Points(p int, f ...int) int {
	count := 1
	for x := range p {
		count += 1 + Symbol(Value(p, x, f...), p)
	}
	return count
}

// endregion

// Smooth reports whether 4a^3 + 27b^2 is not 0 modulo p. Then y^2 = x^3 + ax + b is smooth for p > 3.
func Smooth(p, a, b int) bool {
	return (4*a*a*a+27*b*b)%p != 0
}

// WithinBound reports whether a curve of genus g with n points over the field with q elements satisfies the bound.
func WithinBound(n, q, g int) bool {
	d := n - q - 1
	return d*d <= 4*g*g*q
}
