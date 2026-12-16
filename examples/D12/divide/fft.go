package divide

import (
	"math"
	"math/cmplx"
)

// DFT computes y_k = sum_j a_j w^(jk) with w = e^(2 pi i s/n) directly,
// with n^2 products. The sign s is 1 or -1.
func DFT(a []complex128, s float64) []complex128 {
	n := len(a)
	y := make([]complex128, n)
	for k := range n {
		for j, v := range a {
			y[k] += v * cmplx.Rect(1, s*2*math.Pi*float64(j*k%n)/float64(n))
		}
	}
	return y
}

// FFT computes the same values as DFT for n a power of 2, by the halving
// lemma: the even and the odd coefficients give two transforms of length
// n/2 at the squares of the roots.
// region fft
func FFT(a []complex128, s float64) []complex128 {
	n := len(a)
	if n == 1 {
		return []complex128{a[0]}
	}
	h := n / 2
	even, odd := make([]complex128, h), make([]complex128, h)
	for j := range h {
		even[j], odd[j] = a[2*j], a[2*j+1]
	}
	ye, yo := FFT(even, s), FFT(odd, s)
	y := make([]complex128, n)
	for k := range h {
		t := cmplx.Rect(1, s*2*math.Pi*float64(k)/float64(n)) * yo[k]
		y[k], y[k+h] = ye[k]+t, ye[k]-t
	}
	return y
}

// endregion

// BitReverse puts a[i] at the place whose binary digits are those of i in
// the reverse order. The length must be a power of 2.
// region bit-reverse
func BitReverse[T any](a []T) {
	n := len(a)
	for i, j := 1, 0; i < n; i++ {
		bit := n >> 1
		for ; j&bit != 0; bit >>= 1 {
			j ^= bit
		}
		j ^= bit
		if i < j {
			a[i], a[j] = a[j], a[i]
		}
	}
}

// endregion

// FFTIter computes FFT(a, s) in place, without recursion.
// region fft-iter
func FFTIter(a []complex128, s float64) {
	n := len(a)
	BitReverse(a)
	for m := 2; m <= n; m *= 2 {
		for k := range m / 2 {
			w := cmplx.Rect(1, s*2*math.Pi*float64(k)/float64(m))
			for b := 0; b < n; b += m { // butterflies of blocks of length m
				u, t := a[b+k], w*a[b+k+m/2]
				a[b+k], a[b+k+m/2] = u+t, u-t
			}
		}
	}
}

// endregion

// PolyMulFFT multiplies two polynomials with real coefficients by the
// transform of length a power of 2 of at least len(a)+len(b)-1.
// region poly-mul
func PolyMulFFT(a, b []float64) []float64 {
	m := len(a) + len(b) - 1
	n := 1
	for n < m {
		n *= 2
	}
	fa, fb := make([]complex128, n), make([]complex128, n)
	for i, v := range a {
		fa[i] = complex(v, 0)
	}
	for i, v := range b {
		fb[i] = complex(v, 0)
	}
	FFTIter(fa, 1)
	FFTIter(fb, 1)
	for k := range n {
		fa[k] *= fb[k] // the product by values
	}
	FFTIter(fa, -1)
	c := make([]float64, m)
	for i := range m {
		c[i] = real(fa[i]) / float64(n)
	}
	return c
}

// endregion

// P is the prime 119 * 2^23 + 1, and G = 3 generates its group of units.
const (
	P = 998244353
	G = 3
)

// PowMod returns a^e mod P.
func PowMod(a, e uint64) uint64 {
	r := uint64(1)
	a %= P
	for ; e > 0; e /= 2 {
		if e%2 == 1 {
			r = r * a % P
		}
		a = a * a % P
	}
	return r
}

// NTT is FFTIter modulo P, with G^((P-1)/m) as the m-th root of unity.
// With invert it computes the inverse transform. The length must be a
// power of 2 that divides 2^23.
// region ntt
func NTT(a []uint64, invert bool) {
	n := len(a)
	BitReverse(a)
	for m := 2; m <= n; m *= 2 {
		w := PowMod(G, (P-1)/uint64(m))
		if invert {
			w = PowMod(w, P-2)
		}
		for b := 0; b < n; b += m {
			x := uint64(1)
			for k := range m / 2 {
				u, t := a[b+k], x*a[b+k+m/2]%P
				a[b+k], a[b+k+m/2] = (u+t)%P, (u+P-t)%P
				x = x * w % P
			}
		}
	}
	if invert {
		inv := PowMod(uint64(n), P-2)
		for i := range a {
			a[i] = a[i] * inv % P
		}
	}
}

// endregion

// MulNTT multiplies two numbers given by decimal digits, the least
// significant first. Each coefficient of the product is below 81n < P.
func MulNTT(x, y []int) []int {
	n := 1
	for n < len(x)+len(y) {
		n *= 2
	}
	a, b := make([]uint64, n), make([]uint64, n)
	for i, v := range x {
		a[i] = uint64(v)
	}
	for i, v := range y {
		b[i] = uint64(v)
	}
	NTT(a, false)
	NTT(b, false)
	for k := range n {
		a[k] = a[k] * b[k] % P
	}
	NTT(a, true)
	c := make([]int, n)
	for i, v := range a {
		c[i] = int(v)
	}
	return Carry(c, 10)
}
