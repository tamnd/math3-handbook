package gf

// Fourier returns the transform V of v to the element alpha: V_j is the sum of v_i alpha^(ij). It panics unless the
// order of alpha is the length of v.
func (f *Field) Fourier(v []int, alpha int) []int {
	n := len(v)
	if f.Order(alpha) != n {
		panic("gf: the order of alpha is not the length of the word")
	}
	// region fourier
	out := make([]int, n)
	for j := range n {
		out[j] = f.Eval(v, f.Pow(alpha, j)) // V_j is the value of v(x) at alpha^j
	}
	return out
	// endregion
}

// InverseFourier returns the v with Fourier(v, alpha) = w.
func (f *Field) InverseFourier(w []int, alpha int) []int {
	v := f.Fourier(w, f.Inv(alpha))
	c := f.Inv(len(w) % f.P) // n divides q-1, so p does not divide n
	for i := range v {
		v[i] = f.Mul(c, v[i])
	}
	return v
}

// Cosets returns the cyclotomic cosets of q modulo n, each from its least element on, in the order of these elements. It
// panics unless n >= 1 and gcd(n, q) = 1.
func Cosets(q, n int) [][]int {
	if n < 1 || q < 1 || gcd(n, q) != 1 {
		panic("gf: Cosets needs coprime positive q and n")
	}
	var out [][]int
	// region cosets
	seen := make([]bool, n)
	for s := range n {
		var c []int
		for i := s; !seen[i]; i = i * q % n {
			seen[i] = true
			c = append(c, i)
		}
		if c != nil {
			out = append(out, c)
		}
	}
	// endregion
	return out
}

// OrderMod returns the least m >= 1 with q^m = 1 modulo n. It panics unless n >= 1 and gcd(n, q) = 1.
func OrderMod(q, n int) int {
	if n < 1 || q < 1 || gcd(n, q) != 1 {
		panic("gf: OrderMod needs coprime positive q and n")
	}
	m := 1
	for a := q % n; a != 1%n; m++ {
		a = a * (q % n) % n
	}
	return m
}

// PrimeFactors returns the distinct primes that divide n, in increasing order, by trial division. It is empty for
// n <= 1.
func PrimeFactors(n int) []int {
	var out []int
	for l := 2; l <= n/l; l++ {
		if n%l == 0 {
			out = append(out, l)
			for n%l == 0 {
				n /= l
			}
		}
	}
	if n > 1 {
		out = append(out, n)
	}
	return out
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}
