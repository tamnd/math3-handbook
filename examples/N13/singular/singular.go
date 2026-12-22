// Package singular computes the examples of N13 Chapter 4: the
// Calderón-Zygmund decomposition of a table (alg:hcz-decomposition), and
// the Riesz transforms and other multipliers of degree 0 on a torus by the
// fast Fourier transform (alg:hcz-riesz).
//
// A table of 2^(d*m) numbers stands for a function on the cube [0, 2^m)^d,
// constant on the unit cubes and 0 outside. The unit cubes are numbered so
// that each dyadic cube is a run of consecutive numbers. For d = 1 this is
// the order of the line. For d = 2 it is the order of Morton.
package singular

import (
	"math"
	"math/cmplx"
)

// Run is a dyadic cube: the unit cubes with the numbers Lo, ..., Lo+Size-1.
type Run struct{ Lo, Size int }

// Decompose returns the good part of the table a at the height alpha > 0
// and the stopping cubes. Here kids = 2^d is the number of children of a
// cube. The good part can be longer than a: then the stopping cube is
// larger than the cube of the table.
func Decompose(a []float64, kids int, alpha float64) (g []float64, stop []Run) {
	// region decompose
	F, S := sums(a)
	for F[len(a)] > alpha*float64(len(a)) {
		a = append(a[:len(a):len(a)], make([]float64, (kids-1)*len(a))...)
		F, S = sums(a)
	}
	g = append(g, a...)
	var cut func(lo, size int)
	cut = func(lo, size int) {
		hi, n := lo+size, float64(size)
		if F[hi]-F[lo] > alpha*n {
			for j := lo; j < hi; j++ {
				g[j] = (S[hi] - S[lo]) / n
			}
			stop = append(stop, Run{lo, size})
		} else if size > 1 {
			for q := lo; q < hi; q += size / kids {
				cut(q, size/kids)
			}
		}
	}
	cut(0, len(a))
	// endregion
	return g, stop
}

// sums returns the prefix sums of |a| and of a.
func sums(a []float64) (F, S []float64) {
	F, S = make([]float64, len(a)+1), make([]float64, len(a)+1)
	for j, v := range a {
		F[j+1], S[j+1] = F[j]+math.Abs(v), S[j]+v
	}
	return F, S
}

// Morton returns the number of the unit square with the corner (x, y).
func Morton(x, y int) int {
	j := 0
	for b := 0; x>>b > 0 || y>>b > 0; b++ {
		j |= (x>>b&1)<<(2*b) | (y>>b&1)<<(2*b+1)
	}
	return j
}

// Riesz returns the Riesz transform with the number j = 1 or 2 of the
// n x n table f on the torus, for n a power of 2. The entry f[n*p+q] is the
// value at the point (p/n, q/n).
func Riesz(f []complex128, n, j int) []complex128 {
	// region riesz
	return Multiply(f, n, func(k1, k2 float64) complex128 {
		if k1 == 0 && k2 == 0 {
			return 0
		}
		k := [2]float64{k1, k2}
		return complex(0, -k[j-1]/math.Hypot(k1, k2))
	})
	// endregion
}

// Multiply returns the function on the torus whose coefficients are those of
// f times m(k1, k2). The frequencies are taken from -n/2 to n/2-1.
func Multiply(f []complex128, n int, m func(k1, k2 float64) complex128) []complex128 {
	// region multiply
	F := transform(f, n, -1)
	for i := range F {
		k1, k2 := (i/n+n/2)%n-n/2, (i%n+n/2)%n-n/2
		F[i] *= m(float64(k1), float64(k2)) / complex(float64(n*n), 0)
	}
	return transform(F, n, 1)
	// endregion
}

// transform returns the sums of f[p,q] e^{sign 2 pi i (k1 p + k2 q)/n}.
func transform(f []complex128, n int, sign float64) []complex128 {
	g := append([]complex128(nil), f...)
	line := make([]complex128, n)
	for p := 0; p < n; p++ {
		copy(g[n*p:n*p+n], fft(g[n*p:n*p+n], sign))
	}
	for q := 0; q < n; q++ {
		for p := range line {
			line[p] = g[n*p+q]
		}
		for p, v := range fft(line, sign) {
			g[n*p+q] = v
		}
	}
	return g
}

func fft(a []complex128, sign float64) []complex128 {
	n := len(a)
	if n == 1 {
		return []complex128{a[0]}
	}
	even, odd := make([]complex128, n/2), make([]complex128, n/2)
	for j := range even {
		even[j], odd[j] = a[2*j], a[2*j+1]
	}
	even, odd = fft(even, sign), fft(odd, sign)
	b := make([]complex128, n)
	for k := range even {
		w := cmplx.Rect(1, sign*2*math.Pi*float64(k)/float64(n)) * odd[k]
		b[k], b[k+n/2] = even[k]+w, even[k]-w
	}
	return b
}

// Norm returns the norm of the table f in L^p for the mean over its points.
func Norm(f []complex128, p float64) float64 {
	s := 0.0
	for _, v := range f {
		s += math.Pow(cmplx.Abs(v), p)
	}
	return math.Pow(s/float64(len(f)), 1/p)
}

// Center returns f minus its mean.
func Center(f []complex128) []complex128 {
	var s complex128
	for _, v := range f {
		s += v
	}
	g := make([]complex128, len(f))
	for i, v := range f {
		g[i] = v - s/complex(float64(len(f)), 0)
	}
	return g
}

// Ratios returns the ratios of the norms of the mixed derivative of u and of
// the Laplacian of u in L^p for each p, where f is the Laplacian of u.
func Ratios(f []complex128, n int, ps ...float64) []float64 {
	d := Riesz(Riesz(f, n, 1), n, 2)
	r := make([]float64, len(ps))
	for i, p := range ps {
		r[i] = Norm(d, p) / Norm(f, p)
	}
	return r
}

// Point returns the family f_e = (e^2 + s)^{-2} minus its mean, and Corner
// the family (sin 2 pi x)(sin 2 pi y) / (e^2 + s), where
// s = sin^2(pi x) + sin^2(pi y).
func Point(n int, e float64) []complex128 {
	return Center(table(n, func(s, t float64) float64 { return 1 / (e*e + s) / (e*e + s) }))
}

// Corner is described at Point.
func Corner(n int, e float64) []complex128 {
	return table(n, func(s, t float64) float64 { return t / (e*e + s) })
}

func table(n int, h func(s, t float64) float64) []complex128 {
	f := make([]complex128, n*n)
	for i := range f {
		x, y := math.Pi*float64(i/n)/float64(n), math.Pi*float64(i%n)/float64(n)
		s := math.Pow(math.Sin(x), 2) + math.Pow(math.Sin(y), 2)
		f[i] = complex(h(s, math.Sin(2*x)*math.Sin(2*y)), 0)
	}
	return f
}
