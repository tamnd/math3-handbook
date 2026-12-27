package layers

import (
	"math"
	"sort"
)

// LogMatrix returns the matrix M of the single layer potential on the curve,
// for an even number n of nodes. If s[j] = psi[j] |P'(t_j)|, then (M s)[i] is
// S_0 psi at the node i. The kernel is split into log(4 sin^2((t-s)/2)), whose
// integrals against trigonometric polynomials are known, and a smooth rest.
// The matrix is symmetric.
func (q Nodes) LogMatrix() [][]float64 {
	n := len(q.X)
	m := n / 2
	r := make([]float64, n)
	for j := range r {
		t := math.Pi * float64(j) / float64(m)
		for k := 1; k < m; k++ {
			r[j] -= 2 * math.Pi / float64(m) * math.Cos(float64(k)*t) / float64(k)
		}
		r[j] -= math.Pi / float64(m*m) * math.Cos(float64(m)*t)
	}
	h := 2 * math.Pi / float64(n)
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
		for j := range a[i] {
			rest := 2 * math.Log(q.Speed[i])
			if i != j {
				dx, dy := q.X[i]-q.X[j], q.Y[i]-q.Y[j]
				s := 2 * math.Sin(h*float64(i-j)/2)
				rest = math.Log((dx*dx + dy*dy) / (s * s))
			}
			a[i][j] = -(r[(i-j+n)%n] + h*rest) / (4 * math.Pi)
		}
	}
	return a
}

// Equilibrium returns the density psi with K' psi = -psi/2 and the integral 1,
// and the value of S_0 psi inside the curve. It solves (K' + 1/2) psi +
// (integral of psi) = 1.
func (q Nodes) Equilibrium() (psi []float64, value float64) {
	one := make([]float64, len(q.X))
	for i := range one {
		one[i] = 1
	}
	psi = q.Neumann(one)
	for i, row := range q.LogMatrix() {
		if i > 0 {
			break
		}
		for j := range row {
			value += row[j] * psi[j] * q.Speed[j]
		}
	}
	return psi, value
}

// Capacity returns the logarithmic capacity exp(-2 pi V) of the curve, where V
// is the value of the equilibrium potential inside.
func (q Nodes) Capacity() float64 {
	_, v := q.Equilibrium()
	return math.Exp(-2 * math.Pi * v)
}

// region spectrum

// Spectrum returns the eigenvalues of the discretized Neumann-Poincare
// operator, in rising order. The capacity of the curve must be less than 1.
// Then for many nodes the matrix m of S_0 is positive definite, m = l l^T. The
// matrix l^{-1} (S_0 K') l^{-T} has the eigenvalues of K'. It is symmetric up
// to the error of the rule, and jacobi takes its symmetric part.
func (q Nodes) Spectrum() []float64 {
	m := q.LogMatrix()
	n := len(m)
	b := make([][]float64, n)
	for i := range b {
		b[i] = make([]float64, n)
		for j := range b[i] {
			for k := range n {
				b[i][j] += m[i][k] * q.Speed[k] * q.Kernel(j, k) * q.W[j] / q.Speed[j]
			}
		}
	}
	l := cholesky(m)
	forward(l, b)
	b = transpose(b)
	forward(l, b)
	return jacobi(b)
}

// endregion

// cholesky returns the lower triangular l with l l^T = m.
func cholesky(m [][]float64) [][]float64 {
	n := len(m)
	l := make([][]float64, n)
	for i := range l {
		l[i] = make([]float64, n)
		for j := 0; j <= i; j++ {
			s := m[i][j]
			for k := range j {
				s -= l[i][k] * l[j][k]
			}
			if i == j {
				l[i][i] = math.Sqrt(s)
			} else {
				l[i][j] = s / l[j][j]
			}
		}
	}
	return l
}

// forward replaces b by l^{-1} b.
func forward(l, b [][]float64) {
	for i := range b {
		for k := range i {
			for j := range b[i] {
				b[i][j] -= l[i][k] * b[k][j]
			}
		}
		for j := range b[i] {
			b[i][j] /= l[i][i]
		}
	}
}

func transpose(a [][]float64) [][]float64 {
	b := make([][]float64, len(a))
	for i := range b {
		b[i] = make([]float64, len(a))
		for j := range b[i] {
			b[i][j] = a[j][i]
		}
	}
	return b
}

// jacobi returns the eigenvalues of the symmetric part of a, by rotations.
func jacobi(a [][]float64) []float64 {
	n := len(a)
	for i := range a {
		for j := range i {
			a[i][j] = (a[i][j] + a[j][i]) / 2
			a[j][i] = a[i][j]
		}
	}
	for range 60 {
		off := 0.0
		for p := range n {
			for r := p + 1; r < n; r++ {
				off += a[p][r] * a[p][r]
				if math.Abs(a[p][r]) < 1e-300 {
					continue
				}
				th := (a[r][r] - a[p][p]) / (2 * a[p][r])
				t := 1 / (math.Abs(th) + math.Hypot(th, 1))
				if th < 0 {
					t = -t
				}
				c := 1 / math.Hypot(t, 1)
				s := t * c
				for k := range n {
					x, y := a[k][p], a[k][r]
					a[k][p], a[k][r] = c*x-s*y, s*x+c*y
				}
				for k := range n {
					x, y := a[p][k], a[r][k]
					a[p][k], a[r][k] = c*x-s*y, s*x+c*y
				}
			}
		}
		if off < 1e-30 {
			break
		}
	}
	v := make([]float64, n)
	for i := range v {
		v[i] = a[i][i]
	}
	sort.Float64s(v)
	return v
}
