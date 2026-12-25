package lattices

import (
	"math"
	"math/rand/v2"
)

// mod returns x modulo q in the range 0, ..., q-1.
func mod(x, q int64) int64 {
	x %= q
	if x < 0 {
		x += q
	}
	return x
}

// RegevKey is a public key of Regev's scheme: an n x m matrix A and the
// vector b = sA + e, all modulo the odd number Q.
type RegevKey struct {
	Q int64
	A [][]int64 // n rows and m columns
	B []int64   // m entries
}

// region regev
// RegevGen draws a secret s, a matrix A and errors e in {-1, 0, 1}, and
// returns the public key (A, b = sA + e) and the secret s.
func RegevGen(rng *rand.Rand, n, m int, q int64) (RegevKey, []int64) {
	s := make([]int64, n)
	for i := range s {
		s[i] = rng.Int64N(q)
	}
	a := make([][]int64, n)
	for i := range a {
		a[i] = make([]int64, m)
		for j := range a[i] {
			a[i][j] = rng.Int64N(q)
		}
	}
	b := make([]int64, m)
	for j := range b {
		sum := rng.Int64N(3) - 1 // the error e_j
		for i := range s {
			sum += s[i] * a[i][j]
		}
		b[j] = mod(sum, q)
	}
	return RegevKey{Q: q, A: a, B: b}, s
}

// RegevEnc encrypts the bit mu. It draws x in {0, 1}^m and returns
// u = Ax and v = <b, x> + mu (q-1)/2, modulo q.
func RegevEnc(rng *rand.Rand, pk RegevKey, mu int64) ([]int64, int64) {
	u := make([]int64, len(pk.A))
	v := mu * (pk.Q - 1) / 2
	for j := range pk.B {
		if rng.IntN(2) == 0 {
			continue
		}
		for i := range u {
			u[i] += pk.A[i][j]
		}
		v += pk.B[j]
	}
	for i := range u {
		u[i] = mod(u[i], pk.Q)
	}
	return u, mod(v, pk.Q)
}

// RegevValue returns c = v - <s, u> modulo q, in the range from -(q-1)/2
// to (q-1)/2.
func RegevValue(s []int64, q int64, u []int64, v int64) int64 {
	c := v
	for i := range s {
		c -= s[i] * u[i]
	}
	c = mod(c, q)
	if c > q/2 {
		c -= q
	}
	return c
}

// RegevDec returns 0 when |c| < q/4 and 1 otherwise.
func RegevDec(s []int64, q int64, u []int64, v int64) int64 {
	c := RegevValue(s, q, u, v)
	if 4*max(c, -c) < q {
		return 0
	}
	return 1
}

// endregion

// LeftoverBound returns the bound (1/2) sqrt(q^(n+1) / 2^m) of the leftover
// hash lemma for the matrix A with the row b below it.
func LeftoverBound(n, m int, q float64) float64 {
	return 0.5 * math.Exp((float64(n+1)*math.Log(q)-float64(m)*math.Ln2)/2)
}

// region gauss
// GaussTail returns the sum of exp(-pi s^2 k^2) over the nonzero integers k.
// It is the mass of the Gaussian of width 1/s on the nonzero points of the
// dual lattice of Z, which is Z again.
func GaussTail(s float64) float64 {
	sum := 0.0
	for k := 1.0; ; k++ {
		term := math.Exp(-math.Pi * s * s * k * k)
		if term < 1e-300 {
			return 2 * sum
		}
		sum += term
	}
}

// endregion
