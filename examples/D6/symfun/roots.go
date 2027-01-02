package symfun

import "math/big"

// RootPowerSums returns p_0, p_1, ..., p_K for the roots of the monic
// polynomial x^n + c[0] x^{n-1} + ... + c[n-1]. It uses e_i = (-1)^i c[i-1]
// and Newton's identities, so all the numbers are integers.
func RootPowerSums(c []int64, K int) []*big.Int {
	n := len(c)
	e := make([]*big.Int, n+1)
	e[0] = big.NewInt(1)
	for i := 1; i <= n; i++ {
		e[i] = big.NewInt(c[i-1])
		if i%2 == 1 {
			e[i].Neg(e[i])
		}
	}
	p := []*big.Int{big.NewInt(int64(n))}
	for k := 1; k <= K; k++ {
		s := new(big.Int)
		for i := 1; i <= min(k-1, n); i++ {
			t := new(big.Int).Mul(e[i], p[k-i])
			if i%2 == 0 {
				t.Neg(t)
			}
			s.Add(s, t)
		}
		if k <= n {
			t := new(big.Int).Mul(big.NewInt(int64(k)), e[k])
			if k%2 == 0 {
				t.Neg(t)
			}
			s.Add(s, t)
		}
		p = append(p, s)
	}
	return p
}

// Perrin returns p_n for the roots of x^3 - x - 1 as the trace of A^n,
// where A is the companion matrix. If mod is not nil, the work is done
// modulo mod; otherwise the result is exact.
func Perrin(n int64, mod *big.Int) *big.Int {
	A := [3][3]*big.Int{}
	R := [3][3]*big.Int{}
	for i := range 3 {
		for j := range 3 {
			A[i][j], R[i][j] = new(big.Int), new(big.Int)
		}
		R[i][i].SetInt64(1)
	}
	A[0][1].SetInt64(1)
	A[0][2].SetInt64(1)
	A[1][0].SetInt64(1)
	A[2][1].SetInt64(1)
	// region perrin
	for ; n > 0; n >>= 1 {
		if n&1 == 1 {
			R = mul3(R, A, mod)
		}
		A = mul3(A, A, mod)
	}
	t := new(big.Int).Add(R[0][0], R[1][1])
	t.Add(t, R[2][2])
	// endregion
	if mod != nil {
		t.Mod(t, mod)
	}
	return t
}

func mul3(X, Y [3][3]*big.Int, mod *big.Int) [3][3]*big.Int {
	var Z [3][3]*big.Int
	for i := range 3 {
		for j := range 3 {
			Z[i][j] = new(big.Int)
			for k := range 3 {
				Z[i][j].Add(Z[i][j], new(big.Int).Mul(X[i][k], Y[k][j]))
			}
			if mod != nil {
				Z[i][j].Mod(Z[i][j], mod)
			}
		}
	}
	return Z
}
