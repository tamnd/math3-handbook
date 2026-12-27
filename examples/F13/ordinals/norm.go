package ordinals

import (
	"math/big"
	"slices"
)

// region norm

// Norm returns N(a), the number of signs w in the code (def:onot-norm).
func Norm(a Code) int {
	n := 0
	for _, e := range a {
		n += 1 + Norm(e)
	}
	return n
}

// Codes returns all codes of norm n in increasing order.
func Codes(n int) []Code { return table(n)[n] }

// table returns the lists of the codes of norm 0, 1, ..., n.
func table(n int) [][]Code {
	t := [][]Code{{Zero}}
	for k := 1; k <= n; k++ {
		var out []Code
		for m := range k { // the first term has an exponent e of norm m, and the rest r has the norm k-1-m
			for _, e := range t[m] {
				for _, r := range t[k-1-m] {
					if len(r) == 0 || !Less(e, r[0]) {
						out = append(out, join(Pow(e), r))
					}
				}
			}
		}
		slices.SortFunc(out, Compare)
		t = append(t, out)
	}
	return t
}

// endregion

// CodesUpTo returns all codes of norm at most n in increasing order.
func CodesUpTo(n int) []Code {
	out := slices.Concat(table(n)...)
	slices.SortFunc(out, Compare)
	return out
}

// Number returns the number of a code by the pairing of F5: the number of 0 is 0, and the number of w^a + z is
// 1 + pi(a, z) with pi(m, n) = (m+n)(m+n+1)/2 + n.
func Number(a Code) *big.Int {
	z := new(big.Int)
	for i := len(a) - 1; i >= 0; i-- {
		d := new(big.Int).Add(Number(a[i]), z)
		t := new(big.Int).Mul(d, new(big.Int).Add(d, big.NewInt(1)))
		t.Rsh(t, 1)
		z = t.Add(t, z).Add(t, big.NewInt(1))
	}
	return z
}

// List returns the nested list with the number z. It is a code only if IsCode says so.
func List(z int) Code {
	a := Code{}
	for z > 0 {
		z--
		d := 0
		for (d+1)*(d+2)/2 <= z {
			d++
		}
		n := z - d*(d+1)/2
		a = append(a, List(d-n))
		z = n
	}
	return a
}

// Count returns the numbers of codes of norm 0 to n by eq:onot-trees, without a list of the codes. It treats the possible
// exponents by their norm: first those of norm 0, then those of norm 1, and so on. After round j the entry c[m] is the
// number of codes of norm m whose exponents have norms at most j. A code with i exponents of norm j has j+1 signs for
// each of them.
func Count(n int) []*big.Int {
	c := make([]*big.Int, n+1)
	for m := range c {
		c[m] = new(big.Int)
	}
	c[0].SetInt64(1)
	for j := range n {
		t := new(big.Int).Set(c[j]) // final, since a code of norm j has exponents of smaller norm
		old := make([]*big.Int, n+1)
		for m := range c {
			old[m], c[m] = c[m], new(big.Int)
		}
		binom := big.NewInt(1) // the number of multisets of i codes among t codes
		for i := 0; i*(j+1) <= n; i++ {
			for m := i * (j + 1); m <= n; m++ {
				c[m].Add(c[m], new(big.Int).Mul(binom, old[m-i*(j+1)]))
			}
			binom.Mul(binom, new(big.Int).Add(t, big.NewInt(int64(i))))
			binom.Quo(binom, big.NewInt(int64(i+1)))
		}
	}
	return c
}
