package dioph

import "math/big"

// Packing is the packing of a bounded quantifier in the proof of
// thm:mrdp-bounded: the moduli 1 + kt for k = 1, ..., y, the number c with
// 1 + ct = (1 + t)(1 + 2t) ... (1 + yt), and the least e with e ≡ w_k
// (mod 1 + kt) for each k.
type Packing struct {
	T      int64
	Moduli []*big.Int
	C, E   *big.Int
}

// Pack packs the witnesses w_1, ..., w_y with the number t. The moduli must
// be pairwise coprime, as they are when t is a multiple of (y - 1)!.
func Pack(t int64, w []int64) Packing {
	T := bi(t)
	prod := bi(1)
	var moduli []*big.Int
	for k := range w {
		m := add(bi(1), mul(bi(int64(k+1)), T))
		moduli = append(moduli, m)
		prod = mul(prod, m)
	}
	c := new(big.Int).Quo(sub(prod, bi(1)), T)
	// region pack
	e, m := bi(0), bi(1) // e ≡ w_j (mod 1 + jt) for j < k, m = product
	for k, mk := range moduli {
		// e + m h ≡ w_k (mod m_k), with h = (w_k - e) m^{-1} mod m_k
		h := mod(mul(sub(bi(w[k]), e), new(big.Int).ModInverse(m, mk)), mk)
		e = add(e, mul(m, h))
		m = mul(m, mk)
	}
	// endregion pack
	return Packing{T: t, Moduli: moduli, C: c, E: e}
}
