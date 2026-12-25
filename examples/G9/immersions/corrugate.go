package immersions

import (
	"math"
	"math/cmplx"
)

// Loops gives, for each x, a loop in the plane as a function of its time s.
type Loops func(x, s float64) complex128

// integral is the rule of Simpson for g on [0, u].
func integral(g func(float64) complex128, u float64) complex128 {
	const n = 64
	h := u / n
	sum := g(0) + g(u)
	for i := 1; i < n; i++ {
		sum += complex(float64(2+2*(i%2)), 0) * g(float64(i)*h)
	}
	return sum * complex(h/3, 0)
}

// Corrugate gives the curve f with N waves for each unit of x.
//
// region corrugate
func Corrugate(f func(float64) complex128, gamma Loops, N int) func(float64) complex128 {
	n := float64(N)
	return func(x float64) complex128 {
		g := func(s float64) complex128 { return gamma(x, s) }
		u := n*x - math.Floor(n*x)
		wave := integral(g, u) - complex(u, 0)*integral(g, 1)
		return f(x) + wave/complex(n, 0)
	}
}

// endregion

// bessel is the mean of cos(alpha cos(2 pi u)) for u from 0 to 1.
func bessel(alpha float64) float64 {
	return real(integral(func(u float64) complex128 {
		return complex(math.Cos(alpha*math.Cos(2*math.Pi*u)), 0)
	}, 1))
}

// Swing finds, by bisection, the number alpha in [0, 2.4] with J(alpha) = c.
func Swing(c float64) float64 {
	lo, hi := 0.0, 2.4
	for hi-lo > 1e-14 {
		if mid := (lo + hi) / 2; bessel(mid) > c {
			lo = mid
		} else {
			hi = mid
		}
	}
	return lo
}

// Circle is the unit circle with period 1.
func Circle(x float64) complex128 { return cmplx.Exp(complex(0, 2*math.Pi*x)) }

// LongLoops are the loops of the text for the unit circle and the speed l.
func LongLoops(l float64) Loops {
	alpha := Swing(2 * math.Pi / l)
	return func(x, s float64) complex128 {
		turn := math.Pi/2 + 2*math.Pi*x + alpha*math.Cos(2*math.Pi*s)
		return cmplx.Rect(l, turn)
	}
}

// Turning is the turning number of a closed curve that is given by the values
// d of its derivative at many points of one period, in order. It adds the
// angles between neighbours and also gives the least length of a value.
func Turning(d []complex128) (turns, least float64) {
	least = math.Inf(1)
	for i, v := range d {
		turns += cmplx.Phase(d[(i+1)%len(d)] / v)
		least = min(least, cmplx.Abs(v))
	}
	return turns / (2 * math.Pi), least
}

// Angles gives the angle of the derivative of a closed curve c of period 1 at
// n points that are at equal distances along the curve. The first angle is 0.
func Angles(c func(float64) complex128, n int) []float64 {
	const fine = 40
	m := n * fine
	length := make([]float64, m+1)
	for i := range m {
		p, q := c(float64(i)/float64(m)), c(float64(i+1)/float64(m))
		length[i+1] = length[i] + cmplx.Abs(q-p)
	}
	u := make([]float64, n)
	last, j := complex(0, 0), 0
	for i := range n {
		for length[j+1] <= length[m]*float64(i)/float64(n) {
			j++
		}
		d := c(float64(j+1)/float64(m)) - c(float64(j)/float64(m))
		if i > 0 {
			u[i] = u[i-1] + cmplx.Phase(d/last)
		}
		last = d
	}
	return u
}

// Between is the derivative of the curve at the time r of the homotopy of
// Whitney and Graustein, from the angles u and v of two curves.
func Between(u, v []float64, r float64) []complex128 {
	d := make([]complex128, len(u))
	var mean complex128
	for i := range d {
		d[i] = cmplx.Rect(1, (1-r)*u[i]+r*v[i])
		mean += d[i] / complex(float64(len(u)), 0)
	}
	for i := range d {
		d[i] -= mean
	}
	return d
}
