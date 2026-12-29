// Package splitting has the programs of Chapter 5 of C17: the proximal point method, forward-backward steps,
// the method of Douglas and Rachford, the iteration of Krasnosel'skii and Mann and implicit Euler steps for the
// flow of a monotone operator, all on R^n. A monotone operator enters only through its resolvent
// J(x, lambda) = (I + lambda A)^{-1} x, and a single-valued operator through its values.
package splitting

import "math"

// Vec is a point of R^n.
type Vec []float64

// Resolvent is the resolvent of a maximally monotone operator A: it returns (I + lambda A)^{-1} x.
type Resolvent func(x Vec, lambda float64) Vec

// Map is a single-valued map of R^n into itself.
type Map func(x Vec) Vec

// Sub returns x - y.
func Sub(x, y Vec) Vec {
	z := make(Vec, len(x))
	for i := range x {
		z[i] = x[i] - y[i]
	}
	return z
}

// Axpy returns x + a y.
func Axpy(x Vec, a float64, y Vec) Vec {
	z := make(Vec, len(x))
	for i := range x {
		z[i] = x[i] + a*y[i]
	}
	return z
}

// Dot returns the inner product of x and y.
func Dot(x, y Vec) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

// Norm returns the Euclidean norm of x.
func Norm(x Vec) float64 { return math.Sqrt(Dot(x, x)) }

// ProximalPoint returns x_0, x_1, ..., x_n with x_k = J(x_{k-1}, lambda_k), for the steps lambdas[0], ...,
// lambdas[n-1].
func ProximalPoint(j Resolvent, x0 Vec, lambdas []float64) []Vec {
	xs := []Vec{x0}
	// region proximal-point
	x := x0
	for _, lam := range lambdas {
		x = j(x, lam) // x_k solves x_{k-1} in x_k + lambda_k A x_k
		xs = append(xs, x)
	}
	// endregion
	return xs
}

// ImplicitEuler returns the implicit Euler steps u_k = J(u_{k-1}, h) for the flow u' + A u = 0 with the step h.
// They are proximal point steps with constant steps.
func ImplicitEuler(j Resolvent, x0 Vec, h float64, n int) []Vec {
	steps := make([]float64, n)
	for k := range steps {
		steps[k] = h
	}
	return ProximalPoint(j, x0, steps)
}

// ForwardBackward returns n + 1 iterates of x_{k+1} = J(x_k - gamma B x_k, gamma) for A + B, where j is the
// resolvent of A and b is a co-coercive map.
func ForwardBackward(j Resolvent, b Map, x0 Vec, gamma float64, n int) []Vec {
	xs := []Vec{x0}
	// region forward-backward
	x := x0
	for k := 0; k < n; k++ {
		x = j(Axpy(x, -gamma, b(x)), gamma) // a forward step on B, then a backward step on A
		xs = append(xs, x)
	}
	// endregion
	return xs
}

// DouglasRachford returns n + 1 iterates z_k of z_{k+1} = z_k + J_A(2 J_B z_k - z_k) - J_B z_k, with the step
// 1 in both resolvents, and the shadows x_k = J_B z_k.
func DouglasRachford(ja, jb Map, z0 Vec, n int) (zs, xs []Vec) {
	// region douglas-rachford
	z := z0
	for k := 0; k <= n; k++ {
		x := jb(z) // the shadow x_k
		zs, xs = append(zs, z), append(xs, x)
		y := ja(Sub(Axpy(x, 1, x), z)) // y_{k+1} = J_A(2 x_k - z_k)
		z = Axpy(z, 1, Sub(y, x))      // z_{k+1} = z_k + y_{k+1} - x_k
	}
	// endregion
	return zs, xs
}

// KrasnoselskiiMann returns n + 1 iterates of x_{k+1} = (1 - alpha) x_k + alpha N x_k.
func KrasnoselskiiMann(nmap Map, alpha float64, x0 Vec, n int) []Vec {
	xs := []Vec{x0}
	x := x0
	for k := 0; k < n; k++ {
		x = Axpy(Axpy(x, -alpha, x), alpha, nmap(x))
		xs = append(xs, x)
	}
	return xs
}
