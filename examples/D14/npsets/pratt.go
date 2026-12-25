package npsets

import "math/big"

// Cert is a proof that P is a prime: a number G and the primes that divide P - 1, each once and
// with a proof of its own. The prime 2 needs no proof.
type Cert struct {
	P, G    int64
	Factors []Cert
}

// Pow returns g^e modulo p.
func Pow(g, e, p int64) int64 {
	return new(big.Int).Exp(big.NewInt(g), big.NewInt(e), big.NewInt(p)).Int64()
}

// Check verifies the proof.
func (c Cert) Check() bool {
	if c.P == 2 {
		return true
	}
	if c.P < 2 || Pow(c.G, c.P-1, c.P) != 1 {
		return false
	}
	rest := c.P - 1
	for _, q := range c.Factors {
		if !q.Check() || rest%q.P != 0 || Pow(c.G, (c.P-1)/q.P, c.P) == 1 {
			return false
		}
		for rest%q.P == 0 {
			rest /= q.P
		}
	}
	return rest == 1
}

// Prove finds the proof with the least G for each prime. It takes exponential time.
func Prove(p int64) (Cert, bool) {
	if p == 2 {
		return Cert{P: 2}, true
	}
	var factors []Cert
	rest := p - 1
	for q := int64(2); rest > 1; q++ {
		if rest%q == 0 {
			c, _ := Prove(q)
			factors = append(factors, c)
			for rest%q == 0 {
				rest /= q
			}
		}
	}
	for g := int64(2); g < p; g++ {
		if c := (Cert{p, g, factors}); c.Check() {
			return c, true
		}
	}
	return Cert{}, false
}

// Numbers counts the primes in the proof, with repetitions.
func (c Cert) Numbers() int {
	n := 1
	for _, q := range c.Factors {
		n += q.Numbers()
	}
	return n
}
