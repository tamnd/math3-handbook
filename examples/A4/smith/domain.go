package smith

import "math/big"

// region domain
// Domain is a Euclidean domain whose elements have the type T. DivMod(a, b)
// returns q and r with a = q b + r, where r is zero or Less(r, b): Less
// compares the Euclidean sizes, the absolute value over Z and the degree over
// Q[x]. Normal(a) returns a unit u such that u a is the chosen representative
// of the associates of a: positive over Z, monic over Q[x]. It returns One for
// a = 0. The functions do not change their arguments.
type Domain[T any] interface {
	Zero() T
	One() T
	IsZero(a T) bool
	Equal(a, b T) bool
	Add(a, b T) T
	Sub(a, b T) T
	Mul(a, b T) T
	DivMod(a, b T) (q, r T)
	Less(a, b T) bool
	Normal(a T) T
	String(a T) string
}

// endregion

// Int is the ring Z, with the elements *big.Int.
type Int struct{}

func (Int) Zero() *big.Int             { return new(big.Int) }
func (Int) One() *big.Int              { return big.NewInt(1) }
func (Int) IsZero(a *big.Int) bool     { return a.Sign() == 0 }
func (Int) Equal(a, b *big.Int) bool   { return a.Cmp(b) == 0 }
func (Int) Add(a, b *big.Int) *big.Int { return new(big.Int).Add(a, b) }
func (Int) Sub(a, b *big.Int) *big.Int { return new(big.Int).Sub(a, b) }
func (Int) Mul(a, b *big.Int) *big.Int { return new(big.Int).Mul(a, b) }
func (Int) Less(a, b *big.Int) bool    { return a.CmpAbs(b) < 0 }
func (Int) String(a *big.Int) string   { return a.String() }

// DivMod rounds the quotient to the nearest integer, so that |r| <= |b|/2.
// Any remainder with |r| < |b| would do; the nearest one makes fewer steps.
func (Int) DivMod(a, b *big.Int) (*big.Int, *big.Int) {
	q, r := new(big.Int).QuoRem(a, b, new(big.Int))
	twice := new(big.Int).Lsh(new(big.Int).Abs(r), 1)
	if twice.CmpAbs(b) > 0 {
		if (r.Sign() > 0) == (b.Sign() > 0) {
			q.Add(q, big.NewInt(1))
			r.Sub(r, b)
		} else {
			q.Sub(q, big.NewInt(1))
			r.Add(r, b)
		}
	}
	return q, r
}

func (Int) Normal(a *big.Int) *big.Int {
	if a.Sign() < 0 {
		return big.NewInt(-1)
	}
	return big.NewInt(1)
}

// Ints turns a matrix of int64 into a matrix of *big.Int.
func Ints(a [][]int64) [][]*big.Int {
	m := make([][]*big.Int, len(a))
	for i, row := range a {
		m[i] = make([]*big.Int, len(row))
		for j, v := range row {
			m[i][j] = big.NewInt(v)
		}
	}
	return m
}
