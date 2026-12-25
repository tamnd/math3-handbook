// Package minimizers has the programs of N20, Chapter 11: Newton's method for
// the minimal surface equation on a grid, and the length that a cut through a
// corner saves in the true norm and in the norms of a grid.
package minimizers

import "math"

// Film is a function on the grid of the square [-L, L] x [-L, L] with N steps
// in each direction. U[i][j] is the value at (-L + i h, -L + j h), h = 2L/N.
type Film struct {
	N int
	L float64
	U [][]float64
}

// NewFilm returns the film with the values g on the edge and 0 inside.
func NewFilm(n int, l float64, g func(x, y float64) float64) *Film {
	f := &Film{N: n, L: l, U: make([][]float64, n+1)}
	for i := range f.U {
		f.U[i] = make([]float64, n+1)
		for j := range f.U[i] {
			if i == 0 || j == 0 || i == n || j == n {
				f.U[i][j] = g(f.At(i), f.At(j))
			}
		}
	}
	return f
}

// At returns the coordinate of the grid line i.
func (f *Film) At(i int) float64 { return -f.L + 2*f.L*float64(i)/float64(f.N) }

// region jet

// Jet returns the central differences u_x, u_y, u_xx, u_xy, u_yy at (i, j).
func (f *Film) Jet(i, j int) (p, q, r, s, t float64) {
	u, h := f.U, 2*f.L/float64(f.N)
	p = (u[i+1][j] - u[i-1][j]) / (2 * h)
	q = (u[i][j+1] - u[i][j-1]) / (2 * h)
	r = (u[i+1][j] - 2*u[i][j] + u[i-1][j]) / (h * h)
	s = (u[i+1][j+1] - u[i+1][j-1] - u[i-1][j+1] + u[i-1][j-1]) / (4 * h * h)
	t = (u[i][j+1] - 2*u[i][j] + u[i][j-1]) / (h * h)
	return
}

// Residual returns (1 + q^2) r - 2pqs + (1 + p^2) t at (i, j).
func (f *Film) Residual(i, j int) float64 {
	p, q, r, s, t := f.Jet(i, j)
	return (1+q*q)*r - 2*p*q*s + (1+p*p)*t
}

// endregion

// Kind says which linear equation a step solves.
type Kind int

// The three kinds of steps.
const (
	Harmonic Kind = iota // the equation of Laplace
	Frozen               // the coefficients 1 + q^2, -2pq, 1 + p^2 are kept
	Newton               // the full derivative of the residual
)

// region stencil

// stencil returns the numbers w[a+1][b+1] with which the change of u at
// (i+a, j+b) enters the linear equation at (i, j).
func (f *Film) stencil(i, j int, k Kind) (w [3][3]float64) {
	h := 2 * f.L / float64(f.N)
	p, q, r, s, t := f.Jet(i, j)
	a, b, c, d, e := 1+q*q, -2*p*q, 1+p*p, 0.0, 0.0
	if k == Harmonic {
		a, b, c = 1, 0, 1
	}
	if k == Newton { // the derivatives of the residual in p and in q
		d, e = 2*p*t-2*q*s, 2*q*r-2*p*s
	}
	w[1][1] = -2 * (a + c) / (h * h)
	w[2][1], w[0][1] = a/(h*h)+d/(2*h), a/(h*h)-d/(2*h)
	w[1][2], w[1][0] = c/(h*h)+e/(2*h), c/(h*h)-e/(2*h)
	w[2][2], w[0][0] = b/(4*h*h), b/(4*h*h)
	w[2][0], w[0][2] = -b/(4*h*h), -b/(4*h*h)
	return w
}

// endregion

// Step solves the linear equation of the given kind for the change of the
// film, adds the change, and returns its largest absolute value.
func (f *Film) Step(k Kind) float64 {
	m := f.N - 1
	size, band := m*m, m+1
	a := make([][]float64, size) // row v holds the columns v-band .. v+band
	x := make([]float64, size)
	for i := 1; i <= m; i++ {
		for j := 1; j <= m; j++ {
			v := (i-1)*m + j - 1
			a[v] = make([]float64, 2*band+1)
			w := f.stencil(i, j, k)
			for da := -1; da <= 1; da++ {
				for db := -1; db <= 1; db++ {
					if i+da >= 1 && i+da <= m && j+db >= 1 && j+db <= m {
						a[v][band+da*m+db] += w[da+1][db+1]
					}
				}
			}
			if k == Harmonic {
				_, _, r, _, t := f.Jet(i, j)
				x[v] = -(r + t)
			} else {
				x[v] = -f.Residual(i, j)
			}
		}
	}
	for v := 0; v < size; v++ { // elimination in the band
		for w := v + 1; w <= v+band && w < size; w++ {
			c := a[w][band+v-w] / a[v][band]
			if c == 0 {
				continue
			}
			for z := v; z <= v+band && z < size; z++ {
				a[w][band+z-w] -= c * a[v][band+z-v]
			}
			x[w] -= c * x[v]
		}
	}
	largest := 0.0
	for v := size - 1; v >= 0; v-- {
		for z := v + 1; z <= v+band && z < size; z++ {
			x[v] -= a[v][band+z-v] * x[z]
		}
		x[v] /= a[v][band]
		f.U[v/m+1][v%m+1] += x[v]
		largest = math.Max(largest, math.Abs(x[v]))
	}
	return largest
}

// region solve

// Solve starts with the discrete harmonic function and repeats steps of the
// given kind until the largest change is less than tol. It returns the largest
// change of each step.
func (f *Film) Solve(k Kind, tol float64, most int) (changes []float64) {
	f.Step(Harmonic)
	for len(changes) < most {
		c := f.Step(k)
		changes = append(changes, c)
		if c < tol {
			break
		}
	}
	return changes
}

// endregion

// Error returns the largest distance to the function u at the grid points.
func (f *Film) Error(u func(x, y float64) float64) (e float64) {
	for i := range f.U {
		for j := range f.U[i] {
			e = math.Max(e, math.Abs(f.U[i][j]-u(f.At(i), f.At(j))))
		}
	}
	return e
}

// Scherk is the surface of Scherk over the square with |x|, |y| < pi/2.
func Scherk(x, y float64) float64 { return math.Log(math.Cos(x) / math.Cos(y)) }

// Norm is a price per length that may depend on the direction (x, y).
type Norm func(x, y float64) float64

// Length is the true price. Four and Eight are the prices of the minimum cuts
// of Chapter 6 with four and with eight neighbors.
func Length(x, y float64) float64 { return math.Hypot(x, y) }
func Four(x, y float64) float64   { return math.Abs(x) + math.Abs(y) }
func Eight(x, y float64) float64 {
	return (math.Sqrt2-1)*Four(x, y) + (1-1/math.Sqrt2)*Four(x+y, x-y)
}

// region saving

// Saving returns what a cut through a corner saves per unit of the distance
// from the vertex. The sides have the directions phi and phi + theta.
func Saving(price Norm, phi, theta float64) float64 {
	a, b := math.Cos(phi), math.Sin(phi)
	c, d := math.Cos(phi+theta), math.Sin(phi+theta)
	return price(a, b) + price(c, d) - price(c-a, d-b)
}

// endregion
