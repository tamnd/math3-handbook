package rsa

import (
	"math"
	"math/big"
	"math/bits"
)

// Factor is one prime of a relation with its exponent: Base[Index]^Exp.
type Factor struct {
	Index, Exp int
}

// Relation is an x with x^2 - N smooth over the factor base, and the
// factorization of x^2 - N.
type Relation struct {
	X       *big.Int
	Factors []Factor
}

// FactorBase returns the primes p <= B with p = 2 or (N/p) = 1. If a prime
// p <= B divides N, it returns that prime as the second value.
func FactorBase(N *big.Int, B int) ([]int, int) {
	composite := make([]bool, B+1)
	var base []int
	for p := 2; p <= B; p++ {
		if composite[p] {
			continue
		}
		for m := p * p; m <= B; m += p {
			composite[m] = true
		}
		pb := big.NewInt(int64(p))
		if new(big.Int).Mod(N, pb).Sign() == 0 {
			return nil, p
		}
		if p == 2 || big.Jacobi(N, pb) == 1 {
			base = append(base, p)
		}
	}
	return base, 0
}

// region sieve

// SieveRelations finds the relations of alg:rsac-quadratic-sieve among
// x = s+1, ..., s+z, where s = floor(sqrt N), and stops when it has
// len(base) + 20 of them. Step 5 is done in two parts: a sieve adds log2 p at
// each x = t mod p for the roots t of x^2 = N mod p, and only the x whose sum
// comes near log2(x^2 - N) are then divided by the primes of the base.
func SieveRelations(N *big.Int, base []int, z int) []Relation {
	s := new(big.Int).Sqrt(N)
	first := new(big.Int).Add(s, one) // x of index 0
	// For each prime, the indices i in [0, p) with first + i a root.
	offs := make([][]int, len(base))
	logs := make([]uint8, len(base))
	for j, p := range base {
		pb := big.NewInt(int64(p))
		f := int(new(big.Int).Mod(first, pb).Int64())
		t := int(new(big.Int).Mod(N, pb).Int64()) // the root modulo 2
		if p > 2 {
			t = int(new(big.Int).ModSqrt(new(big.Int).Mod(N, pb), pb).Int64())
		}
		for _, r := range []int{t, (p - t) % p} {
			o := ((r-f)%p + p) % p
			if len(offs[j]) == 0 || offs[j][0] != o {
				offs[j] = append(offs[j], o)
			}
		}
		logs[j] = uint8(math.Round(math.Log2(float64(p))))
	}
	slack := 2 * math.Log2(float64(base[len(base)-1]))
	log2s := 1 + float64(s.BitLen()-1) // log2(2 sqrt N), rounded down
	const L = 1 << 16
	sum := make([]uint8, L)
	var rels []Relation
	for lo := 0; lo < z && len(rels) < len(base)+20; lo += L {
		n := min(L, z-lo)
		clear(sum)
		for j, p := range base {
			for _, o := range offs[j] {
				i := o - lo%p
				if i < 0 {
					i += p
				}
				for ; i < n; i += p {
					sum[i] += logs[j]
				}
			}
		}
		target := 0.0
		for i := 0; i < n; i++ {
			if i%64 == 0 {
				// x^2 - N is about 2 sqrt(N) (lo + i + 1) and grows with i,
				// so the bound at the start of 64 places holds for all of them.
				target = log2s + math.Log2(float64(lo+i+1)) - slack
			}
			if float64(sum[i]) < target {
				continue
			}
			x := new(big.Int).Add(first, big.NewInt(int64(lo+i)))
			if r, ok := trialDivide(x, N, base, offs, lo+i); ok {
				rels = append(rels, r)
			}
		}
	}
	return rels
}

// trialDivide divides x^2 - N by the primes of the base whose roots meet the
// index i, as often as possible. It reports whether the rest is 1.
func trialDivide(x, N *big.Int, base []int, offs [][]int, i int) (Relation, bool) {
	v := new(big.Int).Mul(x, x)
	v.Sub(v, N)
	r := Relation{X: x}
	q, m := new(big.Int), new(big.Int)
	for j, p := range base {
		hit := false
		for _, o := range offs[j] {
			if i%p == o {
				hit = true
			}
		}
		if !hit {
			continue
		}
		pb := big.NewInt(int64(p))
		e := 0
		for {
			q.QuoRem(v, pb, m)
			if m.Sign() != 0 {
				break
			}
			v.Set(q)
			e++
		}
		if e > 0 {
			r.Factors = append(r.Factors, Factor{j, e})
		}
	}
	return r, v.Cmp(one) == 0
}

// Dependencies returns sets of relations whose vectors of exponents add to
// zero modulo 2, by Gaussian elimination over F_2. Each row carries a record
// of the relations that were added into it.
func Dependencies(rels []Relation, nbase int) [][]int {
	R := len(rels)
	w := (nbase + R + 63) / 64
	rows := make([][]uint64, R)
	for r, rel := range rels {
		rows[r] = make([]uint64, w)
		for _, f := range rel.Factors {
			if f.Exp%2 == 1 {
				rows[r][f.Index/64] |= 1 << (f.Index % 64)
			}
		}
		c := nbase + r
		rows[r][c/64] |= 1 << (c % 64)
	}
	pivot := make([]bool, R)
	for c := 0; c < nbase; c++ {
		k, b := c/64, uint64(1)<<(c%64)
		pr := -1
		for r := 0; r < R; r++ {
			if !pivot[r] && rows[r][k]&b != 0 {
				pr = r
				break
			}
		}
		if pr < 0 {
			continue
		}
		pivot[pr] = true
		for r := 0; r < R; r++ {
			if r != pr && rows[r][k]&b != 0 {
				for t := range w {
					rows[r][t] ^= rows[pr][t]
				}
			}
		}
	}
	var deps [][]int
	for r := 0; r < R; r++ {
		if pivot[r] {
			continue
		}
		var set []int
		for t := nbase / 64; t < w; t++ {
			word := rows[r][t]
			for word != 0 {
				c := t*64 + bits.TrailingZeros64(word)
				word &= word - 1
				if c >= nbase {
					set = append(set, c-nbase)
				}
			}
		}
		deps = append(deps, set)
	}
	return deps
}

// SquarePair returns X = prod x mod N and Y = sqrt(prod (x^2 - N)) mod N for
// a set of relations whose exponents add to even numbers.
func SquarePair(N *big.Int, base []int, rels []Relation, set []int) (X, Y *big.Int) {
	X = big.NewInt(1)
	exp := make([]int, len(base))
	for _, r := range set {
		X.Mul(X, rels[r].X).Mod(X, N)
		for _, f := range rels[r].Factors {
			exp[f.Index] += f.Exp
		}
	}
	Y = big.NewInt(1)
	for j, e := range exp {
		pe := new(big.Int).Exp(big.NewInt(int64(base[j])), big.NewInt(int64(e/2)), N)
		Y.Mul(Y, pe).Mod(Y, N)
	}
	return X, Y
}

// QuadraticSieve looks for a factor of an odd composite N that is not a prime
// power, with the bound B and the length z.
func QuadraticSieve(N *big.Int, B, z int) (*big.Int, bool) {
	base, p := FactorBase(N, B)
	if p != 0 {
		return big.NewInt(int64(p)), true
	}
	rels := SieveRelations(N, base, z)
	for _, set := range Dependencies(rels, len(base)) {
		X, Y := SquarePair(N, base, rels, set)
		g := new(big.Int).GCD(nil, nil, new(big.Int).Sub(X, Y), N)
		if g.Cmp(one) > 0 && g.Cmp(N) < 0 {
			return g, true
		}
	}
	return nil, false
}

// endregion
