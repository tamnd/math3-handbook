// Package postquantum holds the programs of C9 Chapter 11: the number-theoretic
// transform (alg:pqcs-ntt), ML-KEM of FIPS 203 (alg:pqcs-ml-kem), which agrees
// with crypto/mlkem, the Fujisaki-Okamoto transform on a toy scheme and
// the attack without the second encryption (prop:pqcs-reaction-attack), the
// rejection step of thm:pqcs-aborts in one dimension, the signer of
// alg:pqcs-ml-dsa with small parameters, the few-time scheme FORS
// (alg:pqcs-fors), and the sizes of SLH-DSA (prop:pqcs-slh-sizes). The toy
// schemes use small numbers on purpose and protect nothing, and the program for
// ML-KEM is for reading: it does not run in constant time. For real keys use
// the package crypto of the Go standard library, for example crypto/mlkem.
package postquantum

// BitRev returns the number whose binary digits are the lowest bits digits of
// k in the reverse order.
func BitRev(k, bits int) int {
	r := 0
	for i := 0; i < bits; i++ {
		r = r<<1 | (k>>i)&1
	}
	return r
}

// PowMod returns b^e mod q for e >= 0.
func PowMod(b, e, q int64) int64 {
	b %= q
	if b < 0 {
		b += q
	}
	r := int64(1)
	for ; e > 0; e >>= 1 {
		if e&1 == 1 {
			r = r * b % q
		}
		b = b * b % q
	}
	return r
}

func mod(x, q int64) int64 {
	x %= q
	if x < 0 {
		x += q
	}
	return x
}

// Ring is Z_q[X]/(X^n + 1) with a transform of the given number of passes.
// Zeta has order 2^(Levels+1) modulo Q. With Levels = log2 N the transform is
// the full one of thm:pqcs-ntt; with fewer passes it stops at the factors
// X^d - Zeta^(2 BitRev(i) + 1) of degree d = N / 2^Levels, as FIPS 203 does
// with N = 256, Q = 3329, Zeta = 17 and Levels = 7.
type Ring struct {
	N      int
	Q      int64
	Zeta   int64
	Levels int
}

// MulDirect multiplies in the ring by the rule with the sign on the wrap. It
// costs N^2 products.
func (r Ring) MulDirect(a, b []int64) []int64 {
	c := make([]int64, r.N)
	for i := 0; i < r.N; i++ {
		for j := 0; j < r.N; j++ {
			p := a[i] * b[j] % r.Q
			if k := i + j; k < r.N {
				c[k] = mod(c[k]+p, r.Q)
			} else {
				c[k-r.N] = mod(c[k-r.N]-p, r.Q)
			}
		}
	}
	return c
}

// NTT is alg:pqcs-ntt. It returns the remainders of a modulo the leaves of
// the tree, block after block, and the number of products in Z_q it used.
func (r Ring) NTT(a []int64) ([]int64, int) {
	f := append([]int64(nil), a...)
	k, products := 1, 0
	for m := r.N / 2; m >= r.N>>r.Levels; m /= 2 {
		for start := 0; start < r.N; start += 2 * m {
			s := PowMod(r.Zeta, int64(BitRev(k, r.Levels)), r.Q)
			k++
			for j := start; j < start+m; j++ {
				t := s * f[j+m] % r.Q
				products++
				f[j+m] = mod(f[j]-t, r.Q)
				f[j] = mod(f[j]+t, r.Q)
			}
		}
	}
	return f, products
}

// InvNTT undoes NTT: the passes in the reverse order, each from u, v to
// u + v and s^-1 (u - v), then a product with 2^-Levels.
func (r Ring) InvNTT(f []int64) []int64 {
	a := append([]int64(nil), f...)
	k := 1<<r.Levels - 1
	for m := r.N >> r.Levels; m <= r.N/2; m *= 2 {
		for start := r.N - 2*m; start >= 0; start -= 2 * m {
			sInv := PowMod(PowMod(r.Zeta, int64(BitRev(k, r.Levels)), r.Q), r.Q-2, r.Q)
			k--
			for j := start; j < start+m; j++ {
				u, v := a[j], a[j+m]
				a[j] = mod(u+v, r.Q)
				a[j+m] = mod(u-v, r.Q) * sInv % r.Q
			}
		}
	}
	scale := PowMod(PowMod(2, int64(r.Levels), r.Q), r.Q-2, r.Q)
	for i := range a {
		a[i] = a[i] * scale % r.Q
	}
	return a
}

// Leaf returns the constant gamma of the leaf i, X^d - gamma.
func (r Ring) Leaf(i int) int64 {
	return PowMod(r.Zeta, int64(2*BitRev(i, r.Levels)+1), r.Q)
}

// Mul multiplies by the transform: two transforms, a product modulo each
// leaf, and the inverse.
func (r Ring) Mul(a, b []int64) []int64 {
	fa, _ := r.NTT(a)
	fb, _ := r.NTT(b)
	d := r.N >> r.Levels
	h := make([]int64, r.N)
	for i := 0; i < 1<<r.Levels; i++ {
		g := r.Leaf(i)
		for x := 0; x < d; x++ {
			for y := 0; y < d; y++ {
				p := fa[i*d+x] * fb[i*d+y] % r.Q
				if z := x + y; z < d {
					h[i*d+z] = mod(h[i*d+z]+p, r.Q)
				} else {
					h[i*d+z-d] = mod(h[i*d+z-d]+g*p, r.Q)
				}
			}
		}
	}
	return r.InvNTT(h)
}

// Eval returns a(x) mod q.
func Eval(a []int64, x, q int64) int64 {
	v := int64(0)
	for i := len(a) - 1; i >= 0; i-- {
		v = mod(v*x+a[i], q)
	}
	return v
}

// Order returns the order of g modulo the prime q.
func Order(g, q int64) int64 {
	x, k := g%q, int64(1)
	for x != 1 {
		x = x * g % q
		k++
	}
	return k
}
