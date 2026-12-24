package hermite

import (
	"math"
	"math/big"
)

// Beukers returns a and b with I_n = b zeta(2) - a, from the expansion of the
// double integral.
func Beukers(n int64) (a *big.Rat, b *big.Int) {
	a, b = new(big.Rat), new(big.Int)
	for r := int64(0); r <= n; r++ {
		p := new(big.Int).Mul(new(big.Int).Binomial(n, r), new(big.Int).Binomial(n+r, r))
		for s := int64(0); s <= n; s++ {
			c := new(big.Int).Mul(p, new(big.Int).Binomial(n, s))
			if (r+s)%2 == 1 {
				c.Neg(c)
			}
			// The integral of x^r y^s/(1-xy) is zeta(2) - v for r = s, and v if not.
			v := new(big.Rat)
			if r == s {
				b.Add(b, c)
				for i := int64(1); i <= r; i++ {
					v.Add(v, big.NewRat(1, i*i))
				}
				a.Add(a, v.Mul(v, new(big.Rat).SetInt(c)))
				continue
			}
			for i := min(r, s) + 1; i <= max(r, s); i++ {
				v.Add(v, big.NewRat(1, i*(max(r, s)-min(r, s))))
			}
			a.Sub(a, v.Mul(v, new(big.Rat).SetInt(c)))
		}
	}
	return a, b
}

// Psi returns the values psi(0), ..., psi(n) of Chebyshev's function.
func Psi(n int) []float64 {
	out := make([]float64, n+1)
	composite := make([]bool, n+1)
	for p := 2; p <= n; p++ {
		if composite[p] {
			continue
		}
		for j := p * p; j <= n; j += p {
			composite[j] = true
		}
		for q := p; q <= n; q *= p {
			out[q] = math.Log(float64(p))
		}
	}
	for i := 1; i <= n; i++ {
		out[i] += out[i-1]
	}
	return out
}

// LCM returns the least common multiple of 1, ..., n.
func LCM(n int64) *big.Int {
	d := big.NewInt(1)
	for i := int64(2); i <= n; i++ {
		x := big.NewInt(i)
		d.Mul(d, x.Quo(x, new(big.Int).GCD(nil, nil, d, x)))
	}
	return d
}

// CoverLength returns the length of the part in [0, 1] of the union of the
// intervals with the radius q^(-n) around the fractions p/q, 2 <= q <= last.
func CoverLength(n, last int) float64 {
	const cells = 1 << 21
	diff := make([]int, cells+1)
	for q := 2; q <= last; q++ {
		r := math.Pow(float64(q), -float64(n))
		for p := 0; p <= q; p++ {
			x := float64(p) / float64(q)
			lo, hi := math.Max(0, x-r), math.Min(1, x+r)
			diff[int(math.Round(lo*cells))]++
			diff[int(math.Round(hi*cells))]--
		}
	}
	depth, covered := 0, 0
	for _, d := range diff[:cells] {
		if depth += d; depth > 0 {
			covered++
		}
	}
	return float64(covered) / cells
}
