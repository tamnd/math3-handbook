package descent

import (
	"math/big"
	"sort"

	"github.com/tamnd/math3-handbook/examples/T1/qres"
)

// class is a square class of Q_p: the parity of the valuation and the unit
// part, the Legendre symbol for odd p and the residue modulo 8 for p = 2.
type class struct {
	odd  bool
	unit int64
}

type localPair [2]class

func mulClass(a, b class, p int64) class {
	u := a.unit * b.unit
	if p == 2 {
		u %= 8
	}
	return class{a.odd != b.odd, u}
}

func (a localPair) mul(b localPair, p int64) localPair {
	return localPair{mulClass(a[0], b[0], p), mulClass(a[1], b[1], p)}
}

// classOf returns the square class of the nonzero rational q in Q_p.
func classOf(q *big.Rat, p int64) class {
	P := big.NewInt(p)
	num, den := new(big.Int).Set(q.Num()), new(big.Int).Set(q.Denom())
	v := 0
	m := new(big.Int)
	for m.Mod(num, P).Sign() == 0 {
		num.Quo(num, P)
		v++
	}
	for m.Mod(den, P).Sign() == 0 {
		den.Quo(den, P)
		v--
	}
	mod := P
	if p == 2 {
		mod = big.NewInt(8)
	}
	u := new(big.Int).ModInverse(den, mod)
	u.Mul(u, num).Mod(u, mod)
	odd := v%2 != 0
	if p == 2 {
		return class{odd, u.Int64()}
	}
	return class{odd, int64(qres.Legendre(u.Uint64(), uint64(p)))}
}

// isSquare reports whether the nonzero rational q is a square in Q_p.
func isSquare(q *big.Rat, p int64) bool {
	c := classOf(q, p)
	return !c.odd && c.unit == 1
}

// localImage returns the image of E(Q_p) under the descent map. It closes the
// images of the points of order 2 and of points with x = a p^j under
// products, until the group has the size 4 (odd p) or 8 (p = 2) of the
// local image. It returns nil if the sample is too small.
func (c Curve) localImage(p int64) map[localPair]bool {
	size := 4
	if p == 2 {
		size = 8
	}
	one := class{false, 1}
	g := map[localPair]bool{{one, one}: true}
	add := func(x *big.Rat) {
		s := localPair{classOf(c.phi(0, x), p), classOf(c.phi(1, x), p)}
		if g[s] {
			return
		}
		for h := range g {
			g[h.mul(s, p)] = true
		}
	}
	for _, e := range c.E {
		add(big.NewRat(e, 1))
	}
	P := big.NewRat(p, 1)
	for a := int64(1); a <= 400 && len(g) < size; a++ {
		for j := -4; j <= 4; j++ {
			pj := big.NewRat(1, 1)
			for k := 0; k < j; k++ {
				pj.Mul(pj, P)
			}
			for k := 0; k > j; k-- {
				pj.Quo(pj, P)
			}
			for _, s := range []int64{a, -a} {
				x := new(big.Rat).Mul(big.NewRat(s, 1), pj)
				if fx := c.f(x); fx.Sign() != 0 && isSquare(fx, p) {
					add(x)
				}
			}
		}
	}
	if len(g) != size {
		return nil
	}
	return g
}

// realImage returns the sign pairs of phi_1 and phi_2 on E(R): the images of
// the points of order 2 and of one point inside each real interval of x
// where f(x) > 0.
func (c Curve) realImage() map[[2]int]bool {
	r := []int64{c.E[0], c.E[1], c.E[2]}
	sort.Slice(r, func(i, j int) bool { return r[i] < r[j] })
	xs := []*big.Rat{big.NewRat(r[0]+r[1], 2), big.NewRat(r[2]+1, 1)}
	for _, e := range c.E {
		xs = append(xs, big.NewRat(e, 1))
	}
	img := map[[2]int]bool{}
	for _, x := range xs {
		if c.f(x).Sign() < 0 {
			continue
		}
		img[[2]int{c.phi(0, x).Sign(), c.phi(1, x).Sign()}] = true
	}
	return img
}

func sign(n int64) int {
	if n < 0 {
		return -1
	}
	return 1
}

// region grid
// Selmer returns the candidate pairs whose covering has a real point and a
// point over Q_p for each p in BadPrimes. The images of E(Q) lie among them.
func (c Curve) Selmer() []Pair {
	real := c.realImage()
	local := map[int64]map[localPair]bool{}
	for _, p := range c.BadPrimes() {
		if local[p] = c.localImage(p); local[p] == nil {
			panic("descent: local image not found")
		}
	}
	var out []Pair
	for _, d := range c.Candidates() {
		if !real[[2]int{sign(d.D1), sign(d.D2)}] {
			continue // no real point
		}
		ok := true
		for p, img := range local {
			s := localPair{classOf(big.NewRat(d.D1, 1), p), classOf(big.NewRat(d.D2, 1), p)}
			if !img[s] {
				ok = false // no point over Q_p
				break
			}
		}
		if ok {
			out = append(out, d)
		}
	}
	return out
}

// endregion
