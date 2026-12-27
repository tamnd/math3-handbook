package pgroup

import "math/big"

// Subspaces returns the number of subspaces of dimension s in a space of
// dimension m over the field with p elements.
func Subspaces(p, m, s int) *big.Int {
	a, b := big.NewInt(1), big.NewInt(1)
	one := big.NewInt(1)
	pow := func(k int) *big.Int { return new(big.Int).Exp(big.NewInt(int64(p)), big.NewInt(int64(k)), nil) }
	for i := range s {
		a.Mul(a, new(big.Int).Sub(pow(m-i), one))
		b.Mul(b, new(big.Int).Sub(pow(i+1), one))
	}
	return a.Div(a, b)
}

// GL returns the order of GL_r(p).
func GL(p, r int) *big.Int {
	n := big.NewInt(1)
	pow := func(k int) *big.Int { return new(big.Int).Exp(big.NewInt(int64(p)), big.NewInt(int64(k)), nil) }
	for i := range r {
		n.Mul(n, new(big.Int).Sub(pow(r), pow(i)))
	}
	return n
}

// Orbits returns the smallest integer that is at least the number of the
// subspaces of codimension n-r in W, divided by |GL_r(p)|. So there are at
// least this many groups of order p^n with r generators and a central
// elementary abelian Frattini subgroup.
func Orbits(p, n, r int) *big.Int {
	m, s := r*(r+1)/2, n-r
	if s > m {
		return new(big.Int)
	}
	gl := GL(p, r)
	q := new(big.Int).Add(Subspaces(p, m, s), new(big.Int).Sub(gl, big.NewInt(1)))
	return q.Div(q, gl)
}

// Higman returns the sum of Orbits over r.
func Higman(p, n int) *big.Int {
	t := new(big.Int)
	for r := 1; r <= n; r++ {
		t.Add(t, Orbits(p, n, r))
	}
	return t
}
