package mesh

import "math"

// This file serves G3, Chapter 10: the Euler characteristic of a closed mesh, the sum of its angle defects,
// and closed meshes of each genus.

// region euler

// EdgeCounts returns each edge {i, j} of m, written with i < j, with the number of triangles that contain it.
func (m Mesh) EdgeCounts() map[[2]int]int {
	c := make(map[[2]int]int)
	for _, t := range m.T {
		for k := 0; k < 3; k++ {
			i, j := t[k], t[(k+1)%3]
			if i > j {
				i, j = j, i
			}
			c[[2]int{i, j}]++
		}
	}
	return c
}

// Closed reports whether every edge of m lies in exactly two triangles.
func (m Mesh) Closed() bool {
	for _, n := range m.EdgeCounts() {
		if n != 2 {
			return false
		}
	}
	return true
}

// EulerCharacteristic returns V - E + F for the vertices, edges and triangles of m.
func (m Mesh) EulerCharacteristic() int {
	return len(m.V) - len(m.EdgeCounts()) + len(m.T)
}

// DefectSum returns the sum of the angle defects of the vertices of m.
func (m Mesh) DefectSum() float64 {
	_, d, _ := m.Curvatures()
	s := 0.0
	for _, x := range d {
		s += x
	}
	return s
}

// endregion

// region genus

// Slab returns the closed mesh of the boundary of a solid made of unit cubes: the cells (i, j, 0) with
// 0 <= i < 3 and 0 <= j < 2g + 1, without the g cells (1, 2k + 1). The solid has g holes, so its boundary
// has the genus g. Each square of the boundary is cut into two triangles, oriented by the outer normal.
func Slab(g int) Mesh {
	full := func(i, j, k int) bool {
		if i < 0 || i >= 3 || j < 0 || j >= 2*g+1 || k != 0 {
			return false
		}
		return !(i == 1 && j%2 == 1)
	}
	var m Mesh
	index := make(map[[3]int]int)
	vertex := func(p [3]int) int {
		if n, ok := index[p]; ok {
			return n
		}
		index[p] = len(m.V)
		m.V = append(m.V, Vec{float64(p[0]), float64(p[1]), float64(p[2])})
		return index[p]
	}
	for i := 0; i < 3; i++ {
		for j := 0; j < 2*g+1; j++ {
			if !full(i, j, 0) {
				continue
			}
			cell := [3]int{i, j, 0}
			for a := 0; a < 3; a++ {
				for _, s := range []int{1, -1} {
					nb := cell
					nb[a] += s
					if full(nb[0], nb[1], nb[2]) {
						continue
					}
					// The face of the cell across the axis a, with b, c the next axes in cyclic order.
					b, c := (a+1)%3, (a+2)%3
					corner := func(db, dc int) int {
						p := cell
						if s > 0 {
							p[a]++
						}
						p[b] += db
						p[c] += dc
						return vertex(p)
					}
					q := [4]int{corner(0, 0), corner(1, 0), corner(1, 1), corner(0, 1)}
					if s < 0 {
						q[1], q[3] = q[3], q[1]
					}
					m.T = append(m.T, [3]int{q[0], q[1], q[2]}, [3]int{q[0], q[2], q[3]})
				}
			}
		}
	}
	return m
}

// endregion

// GaussBonnetGap returns |sum of defects - 2 pi chi| for a closed mesh, the quantity that the discrete
// Gauss-Bonnet theorem says is 0.
func (m Mesh) GaussBonnetGap() float64 {
	return math.Abs(m.DefectSum() - 2*math.Pi*float64(m.EulerCharacteristic()))
}
