// Package sinegordon solves the sine-Gordon equation theta_uv = sin theta on a grid from its values on two
// characteristic lines (G3 Chapter 12, alg:ccs-goursat), and builds the surface with K = -1 whose asymptotic
// curves form a Chebyshev net with the angle theta (alg:ccs-surface).
package sinegordon

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/G3/frenet"
)

// Vec is a vector of R^3, the type of package frenet.
type Vec = frenet.Vec

// region goursat

// Goursat solves theta_uv = sin theta on the grid of (n+1) x (n+1) points (u0 + i h, v0 + j h), from the
// values a[i] = theta(u0 + i h, v0) and b[j] = theta(u0, v0 + j h), with a[0] = b[0]. Each cell is closed by
// t = theta(i+1, j) + theta(i, j+1) - theta(i, j) + h^2 sin m, where m is the mean of the four corners of the
// cell; three fixed-point steps solve this for the new corner t. The error is of order h^2.
func Goursat(a, b []float64, h float64) [][]float64 {
	n := len(a) - 1
	th := make([][]float64, n+1)
	for i := range th {
		th[i] = make([]float64, n+1)
		th[i][0] = a[i]
	}
	for j := 0; j <= n; j++ {
		th[0][j] = b[j]
	}
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			base := th[i+1][j] + th[i][j+1] - th[i][j]
			t := base
			for k := 0; k < 3; k++ {
				m := (th[i][j] + th[i+1][j] + th[i][j+1] + t) / 4
				t = base + h*h*math.Sin(m)
			}
			th[i+1][j+1] = t
		}
	}
	return th
}

// endregion

// Kink returns the solution theta = 4 arctan(exp(u + v)) of theta_uv = sin theta, whose surface is the
// pseudosphere.
func Kink(u, v float64) float64 { return 4 * math.Atan(math.Exp(u+v)) }

// frame is a point x of the surface with the unit vectors x_u, x_v and the unit normal N.
type frame struct{ X, Xu, Xv, N Vec }

func (f frame) add(d frame, h float64) frame {
	return frame{f.X.Add(d.X.Scale(h)), f.Xu.Add(d.Xu.Scale(h)), f.Xv.Add(d.Xv.Scale(h)), f.N.Add(d.N.Scale(h))}
}

// alongU is the derivative of the frame in u, from the Gauss and Weingarten equations with E = G = 1,
// F = cos t, e = g = 0 and f = sin t, where t is the angle and tu its derivative in u.
func alongU(f frame, t, tu float64) frame {
	c, s := math.Cos(t)/math.Sin(t), 1/math.Sin(t)
	return frame{f.Xu, f.Xu.Scale(c * tu).Sub(f.Xv.Scale(s * tu)), f.N.Scale(math.Sin(t)), f.Xu.Scale(c).Sub(f.Xv.Scale(s))}
}

// alongV is the derivative of the frame in v; tv is the derivative of the angle in v.
func alongV(f frame, t, tv float64) frame {
	c, s := math.Cos(t)/math.Sin(t), 1/math.Sin(t)
	return frame{f.Xv, f.N.Scale(math.Sin(t)), f.Xv.Scale(c * tv).Sub(f.Xu.Scale(s * tv)), f.Xv.Scale(c).Sub(f.Xu.Scale(s))}
}

// region surface

// Surface builds the points x(u0 + i h, v0 + j h) of a surface whose coordinate curves are asymptotic curves
// parametrized by arc length at the angle th[i][j], with 0 < th < pi. It starts from the frame x = 0,
// x_u = e1, x_v = (cos t, sin t, 0), N = e3 at the corner, integrates the frame along the first row in u and
// then up each column in v, by the midpoint method with the angle and its derivative at the middle of each
// step taken from the grid.
func Surface(th [][]float64, h float64) [][]Vec {
	n := len(th) - 1
	t0 := th[0][0]
	start := frame{Vec{}, Vec{1, 0, 0}, Vec{math.Cos(t0), math.Sin(t0), 0}, Vec{0, 0, 1}}
	x := make([][]Vec, n+1)
	row := make([]frame, n+1)
	row[0] = start
	for i := 0; i < n; i++ {
		tm, tu := (th[i][0]+th[i+1][0])/2, (th[i+1][0]-th[i][0])/h
		half := row[i].add(alongU(row[i], th[i][0], tu), h/2)
		row[i+1] = row[i].add(alongU(half, tm, tu), h)
	}
	for i := 0; i <= n; i++ {
		x[i] = make([]Vec, n+1)
		f := row[i]
		x[i][0] = f.X
		for j := 0; j < n; j++ {
			tm, tv := (th[i][j]+th[i][j+1])/2, (th[i][j+1]-th[i][j])/h
			half := f.add(alongV(f, th[i][j], tv), h/2)
			f = f.add(alongV(half, tm, tv), h)
			x[i][j+1] = f.X
		}
	}
	return x
}

// endregion

// Curvature returns the Gauss curvature (eg - f^2)/(EG - F^2) at the inner grid point (i, j) of the points x
// with the step h, from central differences, and the coefficients E, F and G.
func Curvature(x [][]Vec, i, j int, h float64) (k, e, f, g float64) {
	xu := x[i+1][j].Sub(x[i-1][j]).Scale(1 / (2 * h))
	xv := x[i][j+1].Sub(x[i][j-1]).Scale(1 / (2 * h))
	xuu := x[i+1][j].Sub(x[i][j].Scale(2)).Add(x[i-1][j]).Scale(1 / (h * h))
	xvv := x[i][j+1].Sub(x[i][j].Scale(2)).Add(x[i][j-1]).Scale(1 / (h * h))
	xuv := x[i+1][j+1].Sub(x[i+1][j-1]).Sub(x[i-1][j+1]).Add(x[i-1][j-1]).Scale(1 / (4 * h * h))
	c := xu.Cross(xv)
	nn := c.Scale(1 / c.Norm())
	E, F, G := xu.Dot(xu), xu.Dot(xv), xv.Dot(xv)
	l, m, q := nn.Dot(xuu), nn.Dot(xuv), nn.Dot(xvv)
	return (l*q - m*m) / (E*G - F*F), E, F, G
}
