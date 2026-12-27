package abel

import (
	"math"
	"sort"
)

// SingularValues returns approximations of the singular values of the
// integral J^b of order b on L^2(0, 1), in falling order. The matrix of J^b is
// taken for the first m Legendre polynomials.
func SingularValues(b float64, m int) []float64 {
	// The substitution t = w^p makes the integrand smooth enough for the rule
	// of Gauss. For b = 1/2 and p = 2 it is a polynomial of degree at most 4m.
	const p = 2
	x, w := gauss(2*m + 4)
	jac := make([][]float64, len(x)) // t^b times a Jacobi polynomial
	leg := make([][]float64, len(x))
	wt := make([]float64, len(x))
	for i := range x {
		v := (x[i] + 1) / 2
		t := math.Pow(v, p)
		wt[i] = w[i] / 2 * p * math.Pow(v, p-1) * math.Pow(t, b)
		jac[i] = jacobi(m, -b, b, 2*t-1)
		leg[i] = jacobi(m, 0, 0, 2*t-1)
	}
	a := make([][]float64, m)
	for r := range a {
		a[r] = make([]float64, m)
		for c := range a[r] {
			lc, _ := math.Lgamma(float64(c) + 1)
			lb, _ := math.Lgamma(float64(c) + 1 + b)
			sum := 0.0
			for i := range x {
				sum += wt[i] * jac[i][c] * leg[i][r]
			}
			a[r][c] = sum * math.Exp(lc-lb) * math.Sqrt(float64((2*r+1)*(2*c+1)))
		}
	}
	return singular(a)
}

// jacobi returns the values at x of the first m Jacobi polynomials with the
// exponents a and b.
func jacobi(m int, a, b, x float64) []float64 {
	v := make([]float64, m)
	v[0] = 1
	if m > 1 {
		v[1] = (a + 1) + (a+b+2)*(x-1)/2
	}
	for n := 2; n < m; n++ {
		k := float64(n)
		c := 2*k + a + b
		v[n] = ((c-1)*(c*(c-2)*x+a*a-b*b)*v[n-1] - 2*(k+a-1)*(k+b-1)*c*v[n-2]) / (2 * k * (k + a + b) * (c - 2))
	}
	return v
}

// gauss returns the nodes and the weights of the rule of Gauss on [-1, 1].
func gauss(n int) (x, w []float64) {
	x, w = make([]float64, n), make([]float64, n)
	for i := range x {
		z := math.Cos(math.Pi * (float64(i) + 0.75) / (float64(n) + 0.5))
		d := 0.0
		for step := 0; step < 100; step++ {
			p0, p1 := 1.0, z
			for k := 2; k <= n; k++ {
				p0, p1 = p1, (float64(2*k-1)*z*p1-float64(k-1)*p0)/float64(k)
			}
			d = float64(n) * (z*p1 - p0) / (z*z - 1)
			dz := p1 / d
			z -= dz
			if math.Abs(dz) < 1e-15 {
				break
			}
		}
		x[i], w[i] = z, 2/((1-z*z)*d*d)
	}
	return x, w
}

// singular returns the singular values of a square matrix by rotations of
// pairs of columns.
func singular(a [][]float64) []float64 {
	n := len(a)
	for sweep := 0; sweep < 60; sweep++ {
		off := 0.0
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				var pp, qq, pq float64
				for i := range a {
					pp += a[i][p] * a[i][p]
					qq += a[i][q] * a[i][q]
					pq += a[i][p] * a[i][q]
				}
				if math.Abs(pq) < 1e-16*math.Sqrt(pp*qq) || pq == 0 {
					continue
				}
				off = math.Max(off, math.Abs(pq)/math.Sqrt(pp*qq))
				z := (qq - pp) / (2 * pq)
				t := 1 / (math.Abs(z) + math.Sqrt(1+z*z))
				if z < 0 {
					t = -t
				}
				c := 1 / math.Sqrt(1+t*t)
				s := c * t
				for i := range a {
					a[i][p], a[i][q] = c*a[i][p]-s*a[i][q], s*a[i][p]+c*a[i][q]
				}
			}
		}
		if off < 1e-14 {
			break
		}
	}
	s := make([]float64, n)
	for q := range s {
		for i := range a {
			s[q] += a[i][q] * a[i][q]
		}
		s[q] = math.Sqrt(s[q])
	}
	sort.Sort(sort.Reverse(sort.Float64Slice(s)))
	return s
}
