// Package cyclotomic has two computations with roots of unity. The first one
// finds the irregular primes from the Bernoulli numbers modulo p. The second
// one computes cubic Jacobi sums and counts the points of x^3 + y^3 = 1.
package cyclotomic

// region irregular

// BernoulliMod returns the classes of the Bernoulli numbers B_0, ..., B_{p-3}
// modulo the odd prime p. None of them has p in its denominator.
func BernoulliMod(p int64) []int64 {
	inv := make([]int64, p) // inv[a]*a = 1 in F_p
	inv[1] = 1
	for a := int64(2); a < p; a++ {
		inv[a] = (p - p/a) * inv[p%a] % p
	}
	b := make([]int64, p-2)
	b[0] = 1
	for k := int64(1); k <= p-3; k++ {
		sum, c := int64(0), int64(1) // c is the binomial (k+1 over j)
		for j := int64(0); j < k; j++ {
			sum = (sum + c*b[j]) % p
			c = c * (k + 1 - j) % p * inv[j+1] % p
		}
		b[k] = (p - sum) * inv[k+1] % p
	}
	return b
}

// Irregular returns the even k with 2 <= k <= p-3 for which p divides the
// numerator of B_k. By Kummer's criterion p is regular if there is none.
func Irregular(p int64) []int64 {
	var ks []int64
	for k, b := range BernoulliMod(p) {
		if k > 0 && k%2 == 0 && b == 0 {
			ks = append(ks, int64(k))
		}
	}
	return ks
}

// endregion

// region jacobi

// Jacobi returns a and b with J(chi, chi) = a + b*omega for a cubic character
// chi of F_p. The prime p must be 1 modulo 3.
func Jacobi(p int64) (a, b int64) {
	g := PrimitiveRoot(p)
	ind := make([]int64, p) // chi(x) = omega^ind[x]
	for k, x := int64(0), int64(1); k < p-1; k++ {
		ind[x] = k % 3
		x = x * g % p
	}
	var n [3]int64 // n[i] counts the t with chi(t)chi(1-t) = omega^i
	for t := int64(2); t < p; t++ {
		n[(ind[t]+ind[p+1-t])%3]++
	}
	return n[0] - n[2], n[1] - n[2] // omega^2 = -1 - omega
}

// CubicCount returns the number of points of x^3 + y^3 = 1 over F_p, and the
// integers A and B with 4p = A^2 + 27B^2 and A = 1 modulo 3.
func CubicCount(p int64) (points, A, B int64) {
	a, b := Jacobi(p)
	A, B = 2*a-b, b/3
	return p - 2 + A, A, B
}

// endregion

// PrimitiveRoot returns the smallest generator of the group of F_p.
func PrimitiveRoot(p int64) int64 {
	for g := int64(1); ; g++ {
		x, order := g%p, int64(1)
		for x != 1 {
			x = x * g % p
			order++
		}
		if order == p-1 {
			return g
		}
	}
}

// PointsByList counts the pairs (x, y) in F_p with x^3 + y^3 = 1 directly.
func PointsByList(p int64) int64 {
	cubes := make([]int64, p) // cubes[c] is the number of x with x^3 = c
	for x := int64(0); x < p; x++ {
		cubes[x*x%p*x%p]++
	}
	var n int64
	for c := int64(0); c < p; c++ {
		n += cubes[c] * cubes[(p+1-c)%p]
	}
	return n
}

// Discriminant returns the discriminant of the field of the n-th roots of
// unity, and false if it does not fit into an int64 on the way.
func Discriminant(n int64) (int64, bool) {
	if n <= 2 {
		return 1, true
	}
	phi := EulerPhi(n)
	d, ok := int64(1), true
	for q, m := int64(2), n; m > 1; q++ {
		if m%q != 0 {
			continue
		}
		a := int64(0)
		for m%q == 0 {
			m /= q
			a++
		}
		for i := int64(0); i < a*phi-phi/(q-1); i++ {
			if d > (1<<62)/q {
				ok = false
			}
			d *= q
		}
	}
	if phi/2%2 == 1 {
		d = -d
	}
	return d, ok
}

// EulerPhi counts the classes modulo n that are prime to n.
func EulerPhi(n int64) int64 {
	var c int64
	for a := int64(1); a <= n; a++ {
		if gcd(a, n) == 1 {
			c++
		}
	}
	return c
}

// Splitting returns e, f and g for the prime p in the field of the n-th roots
// of unity.
func Splitting(p, n int64) (e, f, g int64) {
	q, m := int64(1), n
	for m%p == 0 {
		m /= p
		q *= p
	}
	f = 1
	for x := p % m; m > 1 && x != 1; x = x * p % m {
		f++
	}
	return EulerPhi(q), f, EulerPhi(m) / f
}

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}
