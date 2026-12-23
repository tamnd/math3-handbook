// Package units computes in the group of units of Z_p: Teichmueller
// representatives and digits, the p-adic logarithm and exponential, and the
// index of the m-th powers.
package units

import "math/big"

// Pow returns p^n.
func Pow(p int64, n int) *big.Int {
	return new(big.Int).Exp(big.NewInt(p), big.NewInt(int64(n)), nil)
}

// Valuation returns v_p(x) for x != 0.
func Valuation(x *big.Int, p int64) (v int) {
	bp, r := big.NewInt(p), new(big.Int)
	x = new(big.Int).Set(x)
	for {
		q, _ := new(big.Int).QuoRem(x, bp, r)
		if r.Sign() != 0 {
			return v
		}
		x, v = q, v+1
	}
}

// region teichmuller

// Teichmuller returns the representative [a] in Z_p modulo p^n.
func Teichmuller(a, p int64, n int) *big.Int {
	q := Pow(p, n)
	x := new(big.Int).Mod(big.NewInt(a), q)
	for i := 1; i < n; i++ {
		x.Exp(x, big.NewInt(p), q)
	}
	return x
}

// TeichmullerDigits returns a_0, ..., a_(n-1) with x = sum [a_i] p^i mod p^n.
func TeichmullerDigits(x *big.Int, p int64, n int) []int64 {
	bp, digits := big.NewInt(p), make([]int64, n)
	x = new(big.Int).Mod(x, Pow(p, n))
	for i := range digits {
		digits[i] = new(big.Int).Mod(x, bp).Int64()
		x.Sub(x, Teichmuller(digits[i], p, n-i))
		x.Div(x, bp)
	}
	return digits
}

// endregion

// Guard returns the largest g with p^g <= k, for k >= 1.
func Guard(k int, p int64) (g int) {
	for r := int64(k); r >= p; r /= p {
		g++
	}
	return g
}

// Divide returns x/k modulo q = p^n, for an integer x that is known modulo a
// higher power of p and divisible by the power of p in k.
func Divide(x *big.Int, k, p int64, q *big.Int) *big.Int {
	x = new(big.Int).Set(x)
	for ; k%p == 0; k /= p {
		x.Quo(x, big.NewInt(p))
	}
	x.Mul(x, new(big.Int).ModInverse(big.NewInt(k), q))
	return x.Mod(x, q)
}

// region log

// Log returns log(u) modulo p^n for u = 1 modulo p.
func Log(u *big.Int, p int64, n int) *big.Int {
	x := new(big.Int).Sub(u, big.NewInt(1))
	sum, q := new(big.Int), Pow(p, n)
	if x.Sign() == 0 {
		return sum
	}
	last := LastTerm(Valuation(x, p), p, n)
	guard, power := Pow(p, n+Guard(last, p)), big.NewInt(1)
	for k := 1; k <= last; k++ {
		power.Mul(power, x).Mod(power, guard)
		term := Divide(power, int64(k), p, q)
		if k%2 == 0 {
			term.Neg(term)
		}
		sum.Add(sum, term)
	}
	return sum.Mod(sum, q)
}

// LastTerm returns the largest k with k m - v_p(k) < n, or 0. For k > 2 n + 1
// we have k - log_2(k) >= n, so the search can stop there.
func LastTerm(m int, p int64, n int) (last int) {
	for k := 1; k <= 2*n+1; k++ {
		if k*m-Valuation(big.NewInt(int64(k)), p) < n {
			last = k
		}
	}
	return last
}

// endregion

// region exp

// Exp returns exp(x) modulo p^n for v_p(x) > 1/(p-1).
func Exp(x *big.Int, p int64, n int) *big.Int {
	if x.Sign() == 0 {
		return big.NewInt(1)
	}
	m, last := Valuation(x, p), 0
	for k := 1; k*m-(k-1)/int(p-1) < n; k++ {
		last = k
	}
	q := Pow(p, n)
	guard := Pow(p, n+last/int(p-1)+1)
	sum, power, fact, lost := big.NewInt(1), big.NewInt(1), big.NewInt(1), 0
	for k := 1; k <= last; k++ {
		power.Mul(power, x).Mod(power, guard)
		r := int64(k)
		for ; r%p == 0; r /= p {
			lost++
		}
		fact.Mul(fact, big.NewInt(r)).Mod(fact, q)
		term := new(big.Int).Quo(power, Pow(p, lost))
		sum.Add(sum, term.Mul(term, new(big.Int).ModInverse(fact, q)))
	}
	return sum.Mod(sum, q)
}

// endregion

// CountIndex returns the index of the m-th powers in the multiplicative group
// of Q_p by a count of the units modulo p^n. It is right if n >= 2 v_p(m) + 1.
func CountIndex(p int64, m int64, n int) int64 {
	q := Pow(p, n).Int64()
	seen, units := map[int64]bool{}, int64(0)
	for u := int64(1); u < q; u++ {
		if u%p == 0 {
			continue
		}
		units++
		w := int64(1)
		for i := int64(0); i < m; i++ {
			w = w * u % q
		}
		seen[w] = true
	}
	return m * units / int64(len(seen))
}

// Index returns m |mu_m(Q_p)| / |m| for Q_p.
func Index(p, m int64) int64 {
	mu := p - 1
	if p == 2 {
		mu = 2
	}
	a, b := m, mu
	for b != 0 {
		a, b = b, a%b
	}
	index := m * a
	for r := m; r%p == 0; r /= p {
		index *= p
	}
	return index
}
