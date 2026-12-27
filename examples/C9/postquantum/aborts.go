package postquantum

// This file belongs to Section 11.6. It holds the rejection step of
// thm:pqcs-aborts in one dimension: the answer z = y + v with y uniform on
// {-gamma, ..., gamma} is kept only when |z| <= gamma - beta. It is a lesson:
// it is not the signing loop of FIPS 204.

import "math/rand/v2"

// AbortParams holds the bound gamma of the nonce and the bound beta of the
// shift v = c s, with 0 <= beta < gamma.
type AbortParams struct {
	Gamma, Beta int
}

// Accepts reports whether the answer z passes the check |z| <= gamma - beta.
func (p AbortParams) Accepts(z int) bool {
	return z >= -(p.Gamma-p.Beta) && z <= p.Gamma-p.Beta
}

// Answer draws nonces until the answer y + v passes the check. It returns the
// answer and the number of tries.
func (p AbortParams) Answer(v int, rng *rand.Rand) (z, tries int) {
	for {
		tries++
		y := rng.IntN(2*p.Gamma+1) - p.Gamma
		z = y + v
		if p.Accepts(z) {
			return z, tries
		}
	}
}

// Counts returns, for the shift v, the number of nonces y in
// {-gamma, ..., gamma} that give each accepted answer, and the number of
// accepted nonces. Divided by 2 gamma + 1, these are the exact probabilities.
func (p AbortParams) Counts(v int) (counts map[int]int, accepted int) {
	counts = make(map[int]int)
	for y := -p.Gamma; y <= p.Gamma; y++ {
		if z := y + v; p.Accepts(z) {
			counts[z]++
			accepted++
		}
	}
	return counts, accepted
}
