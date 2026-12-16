// Package mesh holds triangle meshes and their discrete curvatures for G3, Chapter 6: the angle defect as a
// discrete Gauss curvature and the cotangent formula for the mean curvature vector.
package mesh

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/G3/frenet"
)

// Vec is a vector of R^3.
type Vec = frenet.Vec

// region mesh

// Mesh is a triangle mesh: the vertices V and the triangles T, each a triple of indices into V. On a closed
// mesh every edge lies in exactly two triangles.
type Mesh struct {
	V []Vec
	T [][3]int
}

// angle returns the angle at a of the triangle a, b, c, and its cotangent.
func angle(a, b, c Vec) (theta, cot float64) {
	p, q := b.Sub(a), c.Sub(a)
	cos, sin := p.Dot(q), p.Cross(q).Norm()
	return math.Atan2(sin, cos), cos / sin
}

// endregion

// region discrete

// Curvatures returns, at each vertex i, the barycentric area A_i (a third of the areas of the triangles at i),
// the angle defect D_i = 2 pi minus the sum of the angles at i, and the cotangent vector
// L_i = (1/2) sum_j (cot alpha_ij + cot beta_ij) (x_j - x_i), where alpha_ij and beta_ij are the angles opposite
// the edge ij. D_i / A_i approximates K, and L_i / A_i approximates 2 H N.
func (m Mesh) Curvatures() (area, defect []float64, lap []Vec) {
	n := len(m.V)
	area, defect, lap = make([]float64, n), make([]float64, n), make([]Vec, n)
	for i := range defect {
		defect[i] = 2 * math.Pi
	}
	for _, t := range m.T {
		x := [3]Vec{m.V[t[0]], m.V[t[1]], m.V[t[2]]}
		a := x[1].Sub(x[0]).Cross(x[2].Sub(x[0])).Norm() / 2
		for k := 0; k < 3; k++ {
			i, j, l := k, (k+1)%3, (k+2)%3
			theta, cot := angle(x[l], x[i], x[j]) // the angle at l, opposite the edge ij
			defect[t[l]] -= theta
			area[t[l]] += a / 3
			d := x[j].Sub(x[i]).Scale(cot / 2)
			lap[t[i]] = lap[t[i]].Add(d)
			lap[t[j]] = lap[t[j]].Sub(d)
		}
	}
	return area, defect, lap
}

// endregion

// Torus returns the mesh of the torus ((a + r cos v) cos u, (a + r cos v) sin u, r sin v) on the n by m grid
// u = 2 pi i/n, v = 2 pi j/m. Each grid square is cut into two triangles along a diagonal. With alternate false
// all diagonals run the same way and every vertex has six triangles; with alternate true the diagonals alternate
// like the squares of a chessboard, and the vertices have four or eight triangles. Vertex (i, j) has index i*m + j.
func Torus(a, r float64, n, m int, alternate bool) Mesh {
	var t Mesh
	for i := 0; i < n; i++ {
		u := 2 * math.Pi * float64(i) / float64(n)
		for j := 0; j < m; j++ {
			v := 2 * math.Pi * float64(j) / float64(m)
			t.V = append(t.V, Vec{(a + r*math.Cos(v)) * math.Cos(u), (a + r*math.Cos(v)) * math.Sin(u), r * math.Sin(v)})
		}
	}
	for i := 0; i < n; i++ {
		for j := 0; j < m; j++ {
			p, q := i*m+j, ((i+1)%n)*m+j
			w, z := ((i+1)%n)*m+(j+1)%m, i*m+(j+1)%m // the corners p, q, w, z in turn
			if alternate && (i+j)%2 == 1 {
				t.T = append(t.T, [3]int{p, q, z}, [3]int{q, w, z})
			} else {
				t.T = append(t.T, [3]int{p, q, w}, [3]int{p, w, z})
			}
		}
	}
	return t
}
