// Package different computes the exponent of the different of a totally ramified
// extension of Q_p, and the discriminant of a cubic number field prime by prime.
package different

// inf stands for the valuation of 0.
const inf = 1 << 30

// val returns the p-adic valuation of c.
func val(c, p int64) int {
	if c == 0 {
		return inf
	}
	v := 0
	for ; c%p == 0; c /= p {
		v++
	}
	return v
}

// region exponent

// Exponent returns the exponent of the different for the field of a root of
// the Eisenstein polynomial a[0] + a[1]x + ... + a[n]x^n over Z_p.
func Exponent(p int64, a []int64) int {
	n := len(a) - 1
	d := n*val(int64(n), p) + n - 1 // the term with i = n
	for i := 1; i < n; i++ {
		if a[i] != 0 {
			d = min(d, n*val(int64(i)*a[i], p)+i-1)
		}
	}
	return d
}

// endregion

// mod returns the residue of a modulo p between 0 and p - 1.
func mod(a, p int64) int64 {
	return (a%p + p) % p
}

// inverse returns the inverse of a modulo the prime p.
func inverse(a, p int64) int64 {
	r, s, x, y := p, mod(a, p), int64(0), int64(1)
	for s != 0 {
		q := r / s
		r, s, x, y = s, r-q*s, y, x-q*y
	}
	return mod(x, p)
}

// power returns p^k.
func power(p int64, k int) int64 {
	q := int64(1)
	for ; k > 0; k-- {
		q *= p
	}
	return q
}

// Disc returns the discriminant of x^3 + bx^2 + cx + d.
func Disc(b, c, d int64) int64 {
	return b*b*c*c - 4*c*c*c - 4*b*b*b*d - 27*d*d + 18*b*c*d
}

// quadratic returns the exponent of p in the discriminant of the algebra of
// the square root of D over Q_p.
func quadratic(D, p int64) int {
	if p != 2 {
		return val(D, p) % 2
	}
	for D%4 == 0 {
		D /= 4
	}
	switch mod(D, 4) {
	case 1:
		return 0
	case 3:
		return 2
	}
	return 3
}

// region cubic

// local returns the exponent of p in the discriminant of the field of a root
// of x^3 + bx^2 + cx + d.
func local(b, c, d, p int64) int {
	for {
		a := mod(-d, p) // for p = 3 the cube root of -d modulo 3 is -d
		if p != 3 {
			a = mod(-b*inverse(3, p), p)
		}
		b, c, d = b+3*a, c+2*a*b+3*a*a, d+a*(c+a*(b+a))
		r := val(d, p)
		if b%p != 0 || c%p != 0 || d%p != 0 || 3*val(b, p) < r || 3*val(c, p) < 2*r {
			return quadratic(Disc(b, c, d), p) // step 5
		}
		if r%3 == 0 {
			q := power(p, r/3)
			b, c, d = b/q, c/(q*q), d/(q*q*q)
			continue
		}
		if p != 3 {
			return 2
		}
		if r%3 == 2 { // pass to the square of the root
			b, c, d = 2*c-b*b, c*c-2*b*d, -d*d
			r *= 2
		}
		q := power(p, r/3)
		return Exponent(p, []int64{d / (q * q * q), c / (q * q), b / q, 1})
	}
}

// endregion

// Discriminant returns the discriminant of the field of a root of the
// irreducible polynomial x^3 + bx^2 + cx + d.
func Discriminant(b, c, d int64) int64 {
	D := Disc(b, c, d)
	out, rest := D, D
	for p := int64(2); p*p <= max(rest, -rest); p++ {
		v := val(rest, p)
		if v == 0 {
			continue
		}
		q := power(p, v)
		rest /= q
		if v > 1 {
			out = out / q * power(p, local(b, c, d, p))
		}
	}
	return out
}

// Irreducible says whether x^3 + bx^2 + cx + d has no rational root.
func Irreducible(b, c, d int64) bool {
	for x := int64(0); x <= max(d, -d); x++ {
		if x*(x*(x+b)+c)+d == 0 || -x*(-x*(-x+b)+c)+d == 0 {
			return false
		}
	}
	return true
}
