// Package gaussint does arithmetic in the ring Z[i] of the Gaussian integers,
// as in Chapter 4 of A4: division with remainder by rounding, the extended
// Euclidean algorithm, the Gaussian primes, and factorization into Gaussian
// primes through the primes of Z that divide the norm.
//
// The coordinates are int64. The products in the package stay exact when
// the norms of the inputs are below 2^60, so the coordinates should stay
// below 2^30 in absolute value.
package gaussint

import "fmt"

// Int is the Gaussian integer Re + Im i.
type Int struct {
	Re, Im int64
}

// New returns the Gaussian integer a + bi.
func New(a, b int64) Int { return Int{a, b} }

// One and I are the units 1 and i.
var (
	One = Int{1, 0}
	I   = Int{0, 1}
)

// Units holds the four units 1, i, -1 and -i of Z[i].
var Units = [4]Int{{1, 0}, {0, 1}, {-1, 0}, {0, -1}}

// Add returns z + w.
func (z Int) Add(w Int) Int { return Int{z.Re + w.Re, z.Im + w.Im} }

// Sub returns z - w.
func (z Int) Sub(w Int) Int { return Int{z.Re - w.Re, z.Im - w.Im} }

// Neg returns -z.
func (z Int) Neg() Int { return Int{-z.Re, -z.Im} }

// Mul returns z w.
func (z Int) Mul(w Int) Int {
	return Int{z.Re*w.Re - z.Im*w.Im, z.Re*w.Im + z.Im*w.Re}
}

// Conj returns the conjugate a - bi of z = a + bi.
func (z Int) Conj() Int { return Int{z.Re, -z.Im} }

// Norm returns N(z) = a^2 + b^2 = z times its conjugate.
func (z Int) Norm() int64 { return z.Re*z.Re + z.Im*z.Im }

// IsZero reports whether z = 0.
func (z Int) IsZero() bool { return z.Re == 0 && z.Im == 0 }

// IsUnit reports whether z is one of 1, i, -1, -i, that is, N(z) = 1.
func (z Int) IsUnit() bool { return z.Norm() == 1 }

// Pow returns z^n for n >= 0.
func (z Int) Pow(n int) Int {
	r := One
	for range n {
		r = r.Mul(z)
	}
	return r
}

// Associates returns the four associates z, iz, -z and -iz.
func (z Int) Associates() [4]Int {
	var a [4]Int
	for k, u := range Units {
		a[k] = u.Mul(z)
	}
	return a
}

// Normal returns the associate of z with Re > 0 and Im >= 0, the one in the
// first quadrant. The zero element is its own normal form.
func (z Int) Normal() Int {
	if z.IsZero() {
		return z
	}
	for _, w := range z.Associates() {
		if w.Re > 0 && w.Im >= 0 {
			return w
		}
	}
	panic("gaussint: no associate in the first quadrant")
}

// IsAssociate reports whether z = u w for a unit u.
func (z Int) IsAssociate(w Int) bool { return z.Normal() == w.Normal() }

func (z Int) String() string {
	switch {
	case z.Im == 0:
		return fmt.Sprint(z.Re)
	case z.Re == 0:
		return imag(z.Im)
	case z.Im < 0:
		return fmt.Sprintf("%d - %s", z.Re, imag(-z.Im))
	default:
		return fmt.Sprintf("%d + %s", z.Re, imag(z.Im))
	}
}

func imag(b int64) string {
	switch b {
	case 1:
		return "i"
	case -1:
		return "-i"
	}
	return fmt.Sprintf("%di", b)
}

// nearest returns the integer nearest to x/n for n > 0, with halves rounded
// up, so that |x/n - q| <= 1/2.
func nearest(x, n int64) int64 {
	y, m := 2*x+n, 2*n
	q := y / m
	if y%m != 0 && y < 0 {
		q-- // the floor of y/m
	}
	return q
}

// DivMod divides a by b != 0 with remainder: a = q b + r with N(r) <= N(b)/2.
// The quotient q is a/b rounded to the nearest lattice point.
func DivMod(a, b Int) (q, r Int) {
	if b.IsZero() {
		panic("gaussint: division by zero")
	}
	// region divmod
	n := b.Norm()
	x := a.Mul(b.Conj())                        // a/b = x/n
	q = Int{nearest(x.Re, n), nearest(x.Im, n)} // round each coordinate
	r = a.Sub(q.Mul(b))                         // N(r) <= N(b)/2
	// endregion
	return q, r
}

// Divides reports whether b divides a in Z[i].
func Divides(b, a Int) bool {
	if b.IsZero() {
		return a.IsZero()
	}
	_, r := DivMod(a, b)
	return r.IsZero()
}

// Quo returns a/b when b divides a, and false when it does not.
func Quo(a, b Int) (Int, bool) {
	if b.IsZero() {
		return Int{}, false
	}
	q, r := DivMod(a, b)
	return q, r.IsZero()
}

// GCD returns the greatest common divisor of a and b in its normal form.
// GCD(0, 0) = 0.
func GCD(a, b Int) Int {
	d, _, _ := ExtGCD(a, b)
	return d
}

// ExtGCD runs the extended Euclidean algorithm. It returns the gcd d in its
// normal form and s, t with s a + t b = d.
func ExtGCD(a, b Int) (d, s, t Int) {
	// region extgcd
	r0, s0, t0 := a, One, Int{}
	r1, s1, t1 := b, Int{}, One
	for !r1.IsZero() {
		q, r := DivMod(r0, r1) // N(r) < N(r1), so the loop ends
		r0, r1 = r1, r
		s0, s1 = s1, s0.Sub(q.Mul(s1))
		t0, t1 = t1, t0.Sub(q.Mul(t1))
	}
	// endregion
	if r0.IsZero() {
		return r0, s0, t0
	}
	// r0 = s0 a + t0 b; multiply by the unit that makes r0 normal
	for _, u := range Units {
		if w := u.Mul(r0); w == r0.Normal() {
			return w, u.Mul(s0), u.Mul(t0)
		}
	}
	panic("gaussint: no normal associate")
}
