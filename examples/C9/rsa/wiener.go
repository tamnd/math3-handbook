package rsa

import "math/big"

// Convergent is a convergent k/d of a continued fraction.
type Convergent struct {
	K, D *big.Int
}

// Convergents returns the partial quotients of a/b and its convergents, by
// the recurrence h_n = a_n h_(n-1) + h_(n-2), and the same for the
// denominators.
func Convergents(a, b *big.Int) ([]*big.Int, []Convergent) {
	var qs []*big.Int
	var cs []Convergent
	x, y := new(big.Int).Set(a), new(big.Int).Set(b)
	h1, h2 := big.NewInt(1), big.NewInt(0) // h_(n-1), h_(n-2)
	k1, k2 := big.NewInt(0), big.NewInt(1) // k_(n-1), k_(n-2)
	for y.Sign() != 0 {
		q, r := new(big.Int).QuoRem(x, y, new(big.Int))
		qs = append(qs, q)
		h := new(big.Int).Mul(q, h1)
		h.Add(h, h2)
		k := new(big.Int).Mul(q, k1)
		k.Add(k, k2)
		cs = append(cs, Convergent{K: h, D: k})
		h2, h1 = h1, h
		k2, k1 = k1, k
		x, y = y, r
	}
	return qs, cs
}

// region wiener

// Wiener runs Wiener's attack on the public key (N, e). It tests each
// convergent k/d of e/N: phi' = (ed - 1)/k must give P + Q = N - phi' + 1
// with PQ = N. It returns d and the factors, or false.
func Wiener(N, e *big.Int) (d, P, Q *big.Int, ok bool) {
	_, cs := Convergents(e, N)
	for _, c := range cs {
		if c.K.Sign() == 0 {
			continue
		}
		ed1 := new(big.Int).Mul(e, c.D)
		ed1.Sub(ed1, one)
		phi, rem := new(big.Int).QuoRem(ed1, c.K, new(big.Int))
		if rem.Sign() != 0 {
			continue
		}
		s := new(big.Int).Sub(N, phi)
		s.Add(s, one)
		D := new(big.Int).Mul(s, s)
		D.Sub(D, new(big.Int).Lsh(N, 2))
		if D.Sign() < 0 {
			continue
		}
		r := new(big.Int).Sqrt(D)
		if new(big.Int).Mul(r, r).Cmp(D) != 0 {
			continue
		}
		P = new(big.Int).Add(s, r)
		Q = new(big.Int).Sub(s, r)
		if P.Bit(0) != 0 || Q.Bit(0) != 0 {
			continue
		}
		P.Rsh(P, 1)
		Q.Rsh(Q, 1)
		if Q.Cmp(one) > 0 && new(big.Int).Mul(P, Q).Cmp(N) == 0 {
			return c.D, P, Q, true
		}
	}
	return nil, nil, nil, false
}

// endregion
