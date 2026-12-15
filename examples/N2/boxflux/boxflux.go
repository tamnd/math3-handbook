// Package boxflux checks Gauss's theorem on a box, as in N2 Chapter 15: the
// flux of a vector field out of a box, computed face by face, against the
// triple integral of its divergence over the box.
package boxflux

// Field is a vector field in space.
type Field func(x [3]float64) [3]float64

// h is the step of the central differences for the divergence.
const h = 1e-5

// FluxOut returns an approximation of the flux of F out of the box with the
// corners a and b, with the outward normal: the midpoint rule with m x m
// cells on each face. The two faces with the normals e_k and -e_k see only
// the coordinate F_k, with the signs + and -.
func FluxOut(F Field, a, b [3]float64, m int) float64 {
	// region flux
	sum := 0.0
	for k := 0; k < 3; k++ {
		i, j := (k+1)%3, (k+2)%3 // the coordinates along the two faces
		hi, hj := (b[i]-a[i])/float64(m), (b[j]-a[j])/float64(m)
		for s := 0; s < m; s++ {
			for t := 0; t < m; t++ {
				var p, q [3]float64 // the matching points on the two faces
				p[i] = a[i] + (float64(s)+0.5)*hi
				p[j] = a[j] + (float64(t)+0.5)*hj
				q = p
				p[k], q[k] = b[k], a[k]
				sum += (F(p)[k] - F(q)[k]) * hi * hj
			}
		}
	}
	return sum
	// endregion
}

// Div returns the divergence of F at x, by central differences.
func Div(F Field, x [3]float64) float64 {
	d := 0.0
	for k := 0; k < 3; k++ {
		p, q := x, x
		p[k] += h
		q[k] -= h
		d += (F(p)[k] - F(q)[k]) / (2 * h)
	}
	return d
}

// DivIntegral returns an approximation of the integral of div F over the box
// with the corners a and b: the midpoint rule with m x m x m small boxes.
func DivIntegral(F Field, a, b [3]float64, m int) float64 {
	var w [3]float64
	for k := range w {
		w[k] = (b[k] - a[k]) / float64(m)
	}
	sum := 0.0
	for s := 0; s < m; s++ {
		for t := 0; t < m; t++ {
			for u := 0; u < m; u++ {
				x := [3]float64{
					a[0] + (float64(s)+0.5)*w[0],
					a[1] + (float64(t)+0.5)*w[1],
					a[2] + (float64(u)+0.5)*w[2],
				}
				sum += Div(F, x)
			}
		}
	}
	return sum * w[0] * w[1] * w[2]
}
