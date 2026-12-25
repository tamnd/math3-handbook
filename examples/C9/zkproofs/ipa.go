package zkproofs

// MultiExp returns the product of gs[i]^xs[i] modulo P.
func MultiExp(gs, xs []int64) int64 {
	r := int64(1)
	for i := range gs {
		r = Mul(r, Exp(gs[i], xs[i]))
	}
	return r
}

// Inner returns the inner product of a and b modulo Q.
func Inner(a, b []int64) int64 {
	s := int64(0)
	for i := range a {
		s = Mod(s+a[i]*b[i], Q)
	}
	return s
}

// IPACommit returns P = g^a h^b u^<a,b>.
func IPACommit(g, h []int64, u int64, a, b []int64) int64 {
	return Mul(MultiExp(g, a), MultiExp(h, b), Exp(u, Inner(a, b)))
}

// Challenge derives a nonzero challenge from the numbers sent so far.
func Challenge(xs ...int64) int64 {
	return Mod(Hash(xs...), Q-1) + 1
}

// IPAProof is the folding proof: the pairs (L, R) of each level, and the
// two numbers a and b that are left at the end.
type IPAProof struct {
	L, R []int64
	A, B int64
}

// region folding
// IPAProve folds the vectors a and b, of length a power of two, until one
// number of each is left. At each level it sends L and R; the challenge x
// is the hash of P, L and R. The generators and the vectors fold by x and
// 1/x, and P becomes L^(x^2) P R^(x^-2).
func IPAProve(g, h []int64, u, p int64, a, b []int64) IPAProof {
	var pf IPAProof
	for len(a) > 1 {
		n := len(a) / 2
		aL, aR, bL, bR := a[:n], a[n:], b[:n], b[n:]
		gL, gR, hL, hR := g[:n], g[n:], h[:n], h[n:]
		L := Mul(MultiExp(gR, aL), MultiExp(hL, bR), Exp(u, Inner(aL, bR)))
		R := Mul(MultiExp(gL, aR), MultiExp(hR, bL), Exp(u, Inner(aR, bL)))
		pf.L, pf.R = append(pf.L, L), append(pf.R, R)
		x := Challenge(p, L, R)
		xi := Inv(x, Q)
		g2, h2 := make([]int64, n), make([]int64, n)
		a2, b2 := make([]int64, n), make([]int64, n)
		for i := 0; i < n; i++ {
			g2[i] = Mul(Exp(gL[i], xi), Exp(gR[i], x))
			h2[i] = Mul(Exp(hL[i], x), Exp(hR[i], xi))
			a2[i] = Mod(aL[i]*x+aR[i]*xi, Q)
			b2[i] = Mod(bL[i]*xi+bR[i]*x, Q)
		}
		p = Mul(Exp(L, x*x), p, Exp(R, xi*xi))
		g, h, a, b = g2, h2, a2, b2
	}
	pf.A, pf.B = a[0], b[0]
	return pf
}

// IPAVerify folds the generators and P in the same way, and at the end
// checks P = g^a h^b u^(ab) with one generator of each kind.
func IPAVerify(g, h []int64, u, p int64, pf IPAProof) bool {
	for k := range pf.L {
		L, R := pf.L[k], pf.R[k]
		x := Challenge(p, L, R)
		xi := Inv(x, Q)
		n := len(g) / 2
		g2, h2 := make([]int64, n), make([]int64, n)
		for i := 0; i < n; i++ {
			g2[i] = Mul(Exp(g[i], xi), Exp(g[n+i], x))
			h2[i] = Mul(Exp(h[i], x), Exp(h[n+i], xi))
		}
		p = Mul(Exp(L, x*x), p, Exp(R, xi*xi))
		g, h = g2, h2
	}
	return len(g) == 1 && p == Mul(Exp(g[0], pf.A), Exp(h[0], pf.B), Exp(u, pf.A*pf.B))
}

// endregion

// Generators returns the squares modulo P of the primes 2, ..., 19 as g,
// of 23, ..., 53 as h, and of 59 as u.
func Generators() (g, h []int64, u int64) {
	primes := []int64{2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59}
	for i, p := range primes {
		s := p * p % P
		switch {
		case i < 8:
			g = append(g, s)
		case i < 16:
			h = append(h, s)
		default:
			u = s
		}
	}
	return g, h, u
}
