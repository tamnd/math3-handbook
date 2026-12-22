// Package fft computes the Fourier transform on finite abelian groups for
// Chapter 9 of volume N8: the direct transform on Z/NZ, the radix-2 fast
// transform by recursion and in place, the fast Walsh-Hadamard transform on
// (Z/2Z)^n, and the products of polynomials and of integers by three fast
// transforms.
//
// All transforms here are plain sums: A[k] is the sum of a[j] w^(-jk) over j,
// with w = e^(2 pi i/N). The transform of the chapter is the mean A[k]/N.
package fft

import (
	"math"
	"math/bits"
	"math/cmplx"
)

// root returns e^(-2 pi i k/N).
func root(k, N int) complex128 {
	return cmplx.Rect(1, -2*math.Pi*float64(k)/float64(N))
}

// DFT returns the sums A[k] of a[j] w^(-jk) computed one after the other, and
// the number of complex multiplications, N^2.
func DFT(a []complex128) ([]complex128, int) {
	N := len(a)
	w := make([]complex128, N)
	for k := range w {
		w[k] = root(k, N)
	}
	count := 0
	// region dft
	A := make([]complex128, N)
	for k := range N {
		for j := range N {
			A[k] += a[j] * w[j*k%N]
			count++
		}
	}
	return A, count
	// endregion
}

// FFT returns the transform of a, whose length must be a power of 2, by
// recursion, and the number of complex multiplications in the butterflies.
func FFT(a []complex128) ([]complex128, int) {
	N := len(a)
	if N&(N-1) != 0 || N == 0 {
		panic("fft: the length is not a power of 2")
	}
	// region recursion
	if N == 1 {
		return []complex128{a[0]}, 0
	}
	m := N / 2
	even, odd := make([]complex128, m), make([]complex128, m)
	for j := range m {
		even[j], odd[j] = a[2*j], a[2*j+1]
	}
	E, c1 := FFT(even)
	O, c2 := FFT(odd)
	A := make([]complex128, N)
	for k := range m {
		t := root(k, N) * O[k]
		A[k], A[k+m] = E[k]+t, E[k]-t
	}
	return A, c1 + c2 + m
	// endregion
}

// InPlace replaces a, whose length must be a power of 2, by its transform and
// returns the number of complex multiplications in the butterflies.
func InPlace(a []complex128) int {
	N := len(a)
	if N&(N-1) != 0 || N == 0 {
		panic("fft: the length is not a power of 2")
	}
	n := bits.Len(uint(N)) - 1
	w := make([]complex128, N/2)
	for k := range w {
		w[k] = root(k, N)
	}
	count := 0
	// region inplace
	for j := range N {
		r := int(bits.Reverse64(uint64(j)) >> (64 - n))
		if j < r {
			a[j], a[r] = a[r], a[j]
		}
	}
	for m := 1; m < N; m *= 2 {
		for s := 0; s < N; s += 2 * m {
			for k := range m {
				t := w[k*(N/(2*m))] * a[s+m+k]
				a[s+k], a[s+m+k] = a[s+k]+t, a[s+k]-t
				count++
			}
		}
	}
	return count
	// endregion
}

// Inverse returns the numbers a[j] from their transform A: a is 1/N times the
// conjugate of the transform of the conjugate of A.
func Inverse(A []complex128) []complex128 {
	N := len(A)
	a := make([]complex128, N)
	for k := range A {
		a[k] = cmplx.Conj(A[k])
	}
	InPlace(a)
	for j := range a {
		a[j] = cmplx.Conj(a[j]) / complex(float64(N), 0)
	}
	return a
}

// Walsh replaces f, whose length must be a power of 2, by the sums of
// f[y] (-1)^(x.y) over y, where x.y counts the binary digits 1 that x and y
// share, and returns the number of additions and subtractions.
func Walsh(f []float64) int {
	N := len(f)
	count := 0
	// region walsh
	for m := 1; m < N; m *= 2 {
		for s := 0; s < N; s += 2 * m {
			for k := s; k < s+m; k++ {
				f[k], f[k+m] = f[k]+f[k+m], f[k]-f[k+m]
				count += 2
			}
		}
	}
	return count
	// endregion
}

// Multiply returns the coefficients of the product of the polynomials with
// the coefficients a and b, constant terms first. Both must be nonempty.
func Multiply(a, b []complex128) []complex128 {
	// region multiply
	size := len(a) + len(b) - 1
	N := 1
	for N < size {
		N *= 2
	}
	A, B := make([]complex128, N), make([]complex128, N)
	copy(A, a)
	copy(B, b)
	InPlace(A)
	InPlace(B)
	for k := range A {
		A[k] *= B[k]
	}
	return Inverse(A)[:size]
	// endregion
}

// MultiplyIntegers returns the product of two numbers in decimal digits, and
// the largest distance of a computed coefficient from an integer.
func MultiplyIntegers(x, y string) (string, float64) {
	digits := func(s string) []complex128 {
		d := make([]complex128, len(s))
		for i := range s {
			d[len(s)-1-i] = complex(float64(s[i]-'0'), 0)
		}
		return d
	}
	c := Multiply(digits(x), digits(y))
	worst := 0.0
	out := []byte{}
	carry := 0
	for i := 0; i < len(c) || carry > 0; i++ {
		if i < len(c) {
			v := math.Round(real(c[i]))
			worst = math.Max(worst, cmplx.Abs(c[i]-complex(v, 0)))
			carry += int(v)
		}
		out = append(out, byte('0'+carry%10))
		carry /= 10
	}
	for len(out) > 1 && out[len(out)-1] == '0' {
		out = out[:len(out)-1]
	}
	for i, j := 0, len(out)-1; i < j; i, j = i+1, j-1 {
		out[i], out[j] = out[j], out[i]
	}
	return string(out), worst
}

// Coprime returns the transform of a sequence of length N = p q, for p and q
// without a common factor, by p transforms of length q and q transforms of
// length p, with no factors between them.
func Coprime(a []complex128, p, q int) []complex128 {
	N := p * q
	if len(a) != N {
		panic("fft: the length is not p q")
	}
	rows := make([][]complex128, p)
	for u := range p {
		rows[u] = make([]complex128, q)
		for v := range q {
			rows[u][v] = a[(q*u+p*v)%N]
		}
		rows[u], _ = DFT(rows[u])
	}
	cols := make([][]complex128, q)
	for l := range q {
		cols[l] = make([]complex128, p)
		for u := range p {
			cols[l][u] = rows[u][l]
		}
		cols[l], _ = DFT(cols[l])
	}
	A := make([]complex128, N)
	for k := range N {
		A[k] = cols[k%q][k%p]
	}
	return A
}

// Walk returns the distribution after n steps of the walk on Z/NZ that starts
// at 0, stays with probability stay and else moves by 1 or by -1, each with
// probability (1-stay)/2.
func Walk(N, n int, stay float64) []float64 {
	p := make([]float64, N)
	p[0] = 1
	for range n {
		q := make([]float64, N)
		for x := range N {
			q[x] = stay*p[x] + (1-stay)/2*(p[(x+N-1)%N]+p[(x+1)%N])
		}
		p = q
	}
	return p
}

// Distance returns half the sum of |p(x) - 1/N|.
func Distance(p []float64) float64 {
	s := 0.0
	for _, v := range p {
		s += math.Abs(v - 1/float64(len(p)))
	}
	return s / 2
}

// PrimeCounts returns the number of primes up to x in each class mod q.
func PrimeCounts(x, q int) []int {
	composite := make([]bool, x+1)
	n := make([]int, q)
	for p := 2; p <= x; p++ {
		if composite[p] {
			continue
		}
		n[p%q]++
		for m := p * p; m <= x; m += p {
			composite[m] = true
		}
	}
	return n
}
