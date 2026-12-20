package dioph

import "math/big"

// PellSystem is a solution in natural numbers of the eight equations of
// the proof of thm:mrdp-exponential for y = y_k(a):
//
//	x^2 - (a^2 - 1) y^2 = 1,  u^2 - (a^2 - 1) v^2 = 1,  s^2 - (b^2 - 1) t^2 = 1,
//	v = (r + 1) y^2,  b = 1 + 4py = a + qu,  s = x + cu,  t = k + 4wy,  y = k + e.
type PellSystem struct {
	A, K                                  int64
	N                                     int // the index of u = x_N(a)
	X, Y, U, V, S, T, B, R, P, Q, C, W, E *big.Int
}

// PellWitness builds the solution of the proof for y = y_k(a), with
// a >= 2 and k >= 1: N = 2k y, u = x_N(a), v = y_N(a), b the least number
// at least a with b ≡ 1 (mod 4y) and b ≡ a (mod u), s = x_k(b), t = y_k(b).
func PellWitness(a int64, k int) PellSystem {
	xa, ya := Pell(a, k)
	x, y := xa[k], ya[k]
	n := 2 * k * int(y.Int64())
	xn, yn := Pell(a, n)
	u, v := xn[n], yn[n]
	fy := mul(bi(4), y)
	// b = 1 + 4y p with 4y p ≡ a - 1 (mod u); 4y is invertible modulo u
	inv := new(big.Int).ModInverse(fy, u)
	p := mod(mul(inv, bi(a-1)), u)
	b := add(bi(1), mul(fy, p))
	if b.Cmp(bi(a)) < 0 {
		p.Add(p, u)
		b = add(bi(1), mul(fy, p))
	}
	xb, yb := PellBig(b, k)
	s, t := xb[k], yb[k]
	K := bi(int64(k))
	quo := func(a, b *big.Int) *big.Int { return new(big.Int).Quo(a, b) }
	return PellSystem{
		A: a, K: int64(k), N: n,
		X: x, Y: y, U: u, V: v, S: s, T: t, B: b,
		R: sub(quo(v, mul(y, y)), bi(1)),
		P: p,
		Q: quo(sub(b, bi(a)), u),
		C: quo(sub(s, x), u),
		W: quo(sub(t, K), fy),
		E: sub(y, K),
	}
}

// Holds checks the eight equations, with every number at least 0.
func (w PellSystem) Holds() bool {
	for _, z := range []*big.Int{w.X, w.Y, w.U, w.V, w.S, w.T, w.B, w.R, w.P, w.Q, w.C, w.W, w.E} {
		if z.Sign() < 0 {
			return false
		}
	}
	a, k := bi(w.A), bi(w.K)
	one, four := bi(1), bi(4)
	pellEq := func(a, x, y *big.Int) bool {
		d := sub(mul(a, a), one)
		return sub(mul(x, x), mul(d, mul(y, y))).Cmp(one) == 0
	}
	eq := func(l, r *big.Int) bool { return l.Cmp(r) == 0 }
	return pellEq(a, w.X, w.Y) && pellEq(a, w.U, w.V) && pellEq(w.B, w.S, w.T) &&
		eq(w.V, mul(add(w.R, one), mul(w.Y, w.Y))) &&
		eq(w.B, add(one, mul(four, mul(w.P, w.Y)))) && eq(w.B, add(a, mul(w.Q, w.U))) &&
		eq(w.S, add(w.X, mul(w.C, w.U))) && eq(w.T, add(k, mul(four, mul(w.W, w.Y)))) &&
		eq(w.Y, add(k, w.E))
}

// PowSystem is a solution of the system of the proof of thm:mrdp-exponential
// for m = n^k with n, k >= 1:
//
//	z = y_{k+1}(n + 1),  a = z + n^2 + 1,  x = x_k(a),  y = y_k(a),
//	x + yn + Mf = m + ya + Mg,  m + h + 1 = M,  where M = 2an - n^2 - 1.
type PowSystem struct {
	N, K                       int64
	Z, A, X, Y, M, F, G, H, Mm *big.Int // Mm is the modulus M
}

// PowWitness builds the solution for m = n^k.
func PowWitness(n int64, k int) PowSystem {
	_, yz := Pell(n+1, k+1)
	z := yz[k+1]
	N := bi(n)
	a := add(z, add(mul(N, N), bi(1)))
	xa, ya := PellBig(a, k)
	x, y := xa[k], ya[k]
	M := sub(sub(mul(bi(2), mul(a, N)), mul(N, N)), bi(1))
	m := pow(N, k)
	// region power
	diff := sub(add(x, mul(y, N)), add(m, mul(y, a))) // x + yn - (m + ya)
	f, g := bi(0), new(big.Int).Quo(diff, M)
	if diff.Sign() < 0 {
		f, g = new(big.Int).Neg(g), bi(0)
	}
	// endregion power
	return PowSystem{N: n, K: int64(k), Z: z, A: a, X: x, Y: y, M: m, F: f, G: g,
		H: sub(sub(M, m), bi(1)), Mm: M}
}

// Holds checks the equations of the system, with every number at least 0.
func (w PowSystem) Holds() bool {
	for _, v := range []*big.Int{w.Z, w.A, w.X, w.Y, w.M, w.F, w.G, w.H} {
		if v.Sign() < 0 {
			return false
		}
	}
	N := bi(w.N)
	_, yz := Pell(w.N+1, int(w.K)+1)
	xa, ya := PellBig(w.A, int(w.K))
	M := sub(sub(mul(bi(2), mul(w.A, N)), mul(N, N)), bi(1))
	return w.Z.Cmp(yz[w.K+1]) == 0 && w.A.Cmp(add(w.Z, add(mul(N, N), bi(1)))) == 0 &&
		w.X.Cmp(xa[w.K]) == 0 && w.Y.Cmp(ya[w.K]) == 0 && M.Cmp(w.Mm) == 0 &&
		add(add(w.X, mul(w.Y, N)), mul(M, w.F)).Cmp(add(add(w.M, mul(w.Y, w.A)), mul(M, w.G))) == 0 &&
		add(w.M, add(w.H, bi(1))).Cmp(M) == 0
}

// Binomial computes C(n, k) as the digit k of (u + 1)^n in base u = 2^n + 1.
func Binomial(n, k int) *big.Int {
	u := add(pow(bi(2), n), bi(1))
	// region binomial
	v := pow(add(u, bi(1)), n)
	v.Quo(v, pow(u, k))
	return v.Mod(v, u)
	// endregion binomial
}

// Factorial computes x! as the integer part of r^x / C(r, x), with
// r = (2x)^(x+1) + 1.
func Factorial(x int) *big.Int {
	r := add(pow(bi(int64(2*x)), x+1), bi(1))
	c := new(big.Int).Binomial(r.Int64(), int64(x))
	if !r.IsInt64() {
		panic("dioph: r too large")
	}
	return new(big.Int).Quo(pow(r, x), c)
}

// Product computes (a + b)(a + 2b) ... (a + yb), for b >= 1, as the remainder
// modulo M = b (a + by)^y + 1 of b^y y! C(q + y, y), where bq ≡ a (mod M).
func Product(a, b int64, y int) *big.Int {
	A, B := bi(a), bi(b)
	M := add(mul(B, pow(add(A, mul(B, bi(int64(y)))), y)), bi(1))
	q := mod(mul(A, new(big.Int).ModInverse(B, M)), M)
	c := binomBig(add(q, bi(int64(y))), y)
	v := mul(pow(B, y), mul(new(big.Int).MulRange(1, int64(y)), c))
	if y == 0 {
		v = mul(pow(B, 0), c)
	}
	return v.Mod(v, M)
}

// binomBig is C(n, k) for a big n and a small k.
func binomBig(n *big.Int, k int) *big.Int {
	num := bi(1)
	for j := 0; j < k; j++ {
		num.Mul(num, sub(n, bi(int64(j))))
	}
	return num.Quo(num, new(big.Int).MulRange(1, int64(k)))
}
