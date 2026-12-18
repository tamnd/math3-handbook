package whitney

import "math"

// region trefoil

// Trefoil returns the point gamma(t) = (sin t + 2 sin 2t, cos t - 2 cos 2t, -sin 3t) of a trefoil knot.
func Trefoil(t float64) [3]float64 {
	return [3]float64{math.Sin(t) + 2*math.Sin(2*t), math.Cos(t) - 2*math.Cos(2*t), -math.Sin(3 * t)}
}

// TrefoilTangent returns the unit tangent gamma'(t)/|gamma'(t)| of the trefoil.
func TrefoilTangent(t float64) [3]float64 {
	v := [3]float64{math.Cos(t) + 4*math.Cos(2*t), -math.Sin(t) + 4*math.Sin(2*t), -3 * math.Cos(3*t)}
	n := math.Sqrt(v[0]*v[0] + v[1]*v[1] + v[2]*v[2])
	return [3]float64{v[0] / n, v[1] / n, v[2] / n}
}

// NearTangentFraction returns the fraction of the directions a of a grid of S^2, equal in area, whose angle to the
// line of some tangent gamma'(t) is less than tol. The projection along such a direction is close to failing to be
// an immersion. The grid has n bands of equal height in z and about 2n points in each band; the curve is sampled at
// m points.
func NearTangentFraction(n, m int, tol float64) float64 {
	tangents := make([][3]float64, m)
	for i := range tangents {
		tangents[i] = TrefoilTangent(2 * math.Pi * float64(i) / float64(m))
	}
	near, total := 0, 0
	for i := 0; i < n; i++ {
		z := -1 + (2*float64(i)+1)/float64(n)
		r := math.Sqrt(1 - z*z)
		k := 2 * n
		for j := 0; j < k; j++ {
			phi := 2 * math.Pi * (float64(j) + 0.5) / float64(k)
			a := [3]float64{r * math.Cos(phi), r * math.Sin(phi), z}
			total++
			for _, v := range tangents {
				c := math.Abs(a[0]*v[0] + a[1]*v[1] + a[2]*v[2])
				if c > math.Cos(tol) {
					near++
					break
				}
			}
		}
	}
	return float64(near) / float64(total)
}

// Crossings projects the trefoil, sampled at m points, along the unit direction a to the plane a-perp, and counts
// the pairs of segments of the projected closed polygon that cross.
func Crossings(a [3]float64, m int) int {
	// An orthonormal basis (e1, e2) of the plane orthogonal to a.
	var e1 [3]float64
	if math.Abs(a[2]) < 0.9 {
		e1 = cross(a, [3]float64{0, 0, 1})
	} else {
		e1 = cross(a, [3]float64{1, 0, 0})
	}
	e1 = scale(e1, 1/math.Sqrt(dot(e1, e1)))
	e2 := cross(a, e1)
	p := make([][2]float64, m)
	for i := range p {
		x := Trefoil(2 * math.Pi * float64(i) / float64(m))
		p[i] = [2]float64{dot(x, e1), dot(x, e2)}
	}
	count := 0
	for i := 0; i < m; i++ {
		for j := i + 2; j < m; j++ {
			if i == 0 && j == m-1 {
				continue
			}
			if segmentsCross(p[i], p[(i+1)%m], p[j], p[(j+1)%m]) {
				count++
			}
		}
	}
	return count
}

func dot(u, v [3]float64) float64 { return u[0]*v[0] + u[1]*v[1] + u[2]*v[2] }

func cross(u, v [3]float64) [3]float64 {
	return [3]float64{u[1]*v[2] - u[2]*v[1], u[2]*v[0] - u[0]*v[2], u[0]*v[1] - u[1]*v[0]}
}

func scale(u [3]float64, s float64) [3]float64 { return [3]float64{s * u[0], s * u[1], s * u[2]} }

func orient(a, b, c [2]float64) float64 {
	return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
}

func segmentsCross(a, b, c, d [2]float64) bool {
	return orient(a, b, c)*orient(a, b, d) < 0 && orient(c, d, a)*orient(c, d, b) < 0
}

// endregion
