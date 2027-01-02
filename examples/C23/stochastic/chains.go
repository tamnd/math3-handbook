package stochastic

import (
	"math"
	"math/rand/v2"
)

// Point is a state of a chain at a time.
type Point struct {
	T    float64
	S, I int
}

// region sirchain
// SIRChain runs the Markov SIR chain from (n, m) up to the time tmax or to the end, with the
// rate lambda S I / n of an infection and the rate I of a recovery. It returns the jump states.
func SIRChain(n, m int, lambda, tmax float64, r *rand.Rand) []Point {
	t, s, i, path := 0.0, n, m, []Point{{0, n, m}}
	for i > 0 {
		up := lambda * float64(s) * float64(i) / float64(n)
		total := up + float64(i)
		t += r.ExpFloat64() / total
		if t > tmax {
			break
		}
		if r.Float64()*total < up {
			s, i = s-1, i+1
		} else {
			i--
		}
		path = append(path, Point{t, s, i})
	}
	return path
}

// endregion

// SIR solves s' = -lambda s i, i' = lambda s i - i with the classical Runge-Kutta method and
// the step h, and returns i at the times 0, h, 2h, ... up to tmax.
func SIR(lambda, s0, i0, h, tmax float64) []float64 {
	f := func(s, i float64) (float64, float64) { return -lambda * s * i, lambda*s*i - i }
	s, i := s0, i0
	out := []float64{i}
	for k := 0; float64(k+1)*h <= tmax+1e-12; k++ {
		a1, b1 := f(s, i)
		a2, b2 := f(s+h/2*a1, i+h/2*b1)
		a3, b3 := f(s+h/2*a2, i+h/2*b2)
		a4, b4 := f(s+h*a3, i+h*b3)
		s += h / 6 * (a1 + 2*a2 + 2*a3 + a4)
		i += h / 6 * (b1 + 2*b2 + 2*b3 + b4)
		out = append(out, i)
	}
	return out
}

// SISChain runs the SIS chain on {0, ..., n} from i0 up to the time tmax or to extinction: up
// at the rate lambda i (n-i)/n, down at the rate i. It returns the states after each jump.
func SISChain(n, i0 int, lambda, tmax float64, r *rand.Rand) []Point {
	t, i := 0.0, i0
	path := []Point{{0, n - i, i}}
	for i > 0 {
		up := lambda * float64(i) * float64(n-i) / float64(n)
		total := up + float64(i)
		t += r.ExpFloat64() / total
		if t > tmax {
			break
		}
		if r.Float64()*total < up {
			i++
		} else {
			i--
		}
		path = append(path, Point{t, n - i, i})
	}
	return path
}

// region sismean
// SISMean returns the mean time to extinction of the SIS chain from one infected person, by
// the sum of the exact formula.
func SISMean(n int, lambda float64) float64 {
	sum, term := 0.0, 1.0 // term = lambda^(i-1) (n-1)! / (n^(i-1) (n-i)!)
	for i := 1; i <= n; i++ {
		sum += term / float64(i)
		term *= lambda * float64(n-i) / float64(n)
	}
	return sum
}

// endregion

// SISMeanLinear returns the mean times to extinction from 0, ..., n infected persons, by the
// linear system (b_i + d_i) t_i - b_i t_{i+1} - d_i t_{i-1} = 1 with t_0 = 0, solved by
// elimination on the tridiagonal matrix.
func SISMeanLinear(n int, lambda float64) []float64 {
	// Row i (1 <= i <= n): -d_i t_{i-1} + (b_i + d_i) t_i - b_i t_{i+1} = 1.
	c := make([]float64, n+2) // the new upper coefficients
	g := make([]float64, n+2) // the new right sides
	for i := 1; i <= n; i++ {
		b := lambda * float64(i) * float64(n-i) / float64(n)
		d := float64(i)
		diag := b + d
		rhs := 1.0
		if i > 1 {
			diag -= d * c[i-1]
			rhs += d * g[i-1]
		}
		c[i] = b / diag
		g[i] = rhs / diag
	}
	t := make([]float64, n+1)
	t[n] = g[n]
	for i := n - 1; i >= 1; i-- {
		t[i] = g[i] + c[i]*t[i+1]
	}
	return t
}

// SISLimit returns the limits of Theorem 5.7: -ln(1 - lambda)/lambda for lambda < 1, and
// ln(lambda) - 1 + 1/lambda for lambda > 1.
func SISLimit(lambda float64) float64 {
	if lambda < 1 {
		return -math.Log(1-lambda) / lambda
	}
	return math.Log(lambda) - 1 + 1/lambda
}
