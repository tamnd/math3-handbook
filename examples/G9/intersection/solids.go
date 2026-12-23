package intersection

import "math"

// Cells is a set of unit cubes. The cube k consists of the points x with
// k[i] <= x[i] <= k[i] + 1.
type Cells map[Vec]bool

// OneCube is a single cube.
func OneCube() Cells { return Cells{{0, 0, 0}: true} }

// SquareRing is a ring of eight cubes. Its boundary is a torus.
func SquareRing() Cells {
	c := Cells{}
	for i := int64(0); i < 3; i++ {
		for j := int64(0); j < 3; j++ {
			if i != 1 || j != 1 {
				c[Vec{i, j, 0}] = true
			}
		}
	}
	return c
}

// Boundary returns the squares between a cube of the set and a cube outside
// it, each cut into two triangles, with the edge length unit.
func (c Cells) Boundary(unit int64) Mesh {
	var m Mesh
	for k := range c {
		for axis := 0; axis < 3; axis++ {
			for step := int64(0); step < 2; step++ {
				next := k
				next[axis] += 2*step - 1
				if c[next] {
					continue
				}
				i, j := (axis+1)%3, (axis+2)%3
				p := k
				p[axis] += step
				q, r, s := p, p, p
				q[i]++
				r[i]++
				r[j]++
				s[j]++
				for _, v := range []*Vec{&p, &q, &r, &s} {
					for l := range v {
						v[l] *= unit
					}
				}
				m = append(m, Triangle{p, q, r}, Triangle{p, r, s})
			}
		}
	}
	return m
}

// Contains says where the point y lies for the edge length unit: 1 for the
// interior of the union of the cubes, 0 for its boundary, -1 for the outside.
func (c Cells) Contains(y Vec, unit int64) int {
	in, out := false, false
	for i := int64(0); i < 8; i++ {
		var k Vec
		for l := range k {
			back := i >> l & 1
			k[l] = floorDiv(y[l], unit)
			if back == 1 && y[l] == k[l]*unit {
				k[l]--
			}
		}
		if c[k] {
			in = true
		} else {
			out = true
		}
	}
	switch {
	case !out:
		return 1
	case in:
		return 0
	}
	return -1
}

func floorDiv(a, b int64) int64 {
	q := a / b
	if a%b < 0 {
		q--
	}
	return q
}

// RoundTorus returns a mesh with corners near the torus of revolution with
// the radii R > r > 0. The parameters u and v are cut into n and k steps, and
// the corners are rounded to multiples of 1/scale.
func RoundTorus(R, r float64, n, k int, scale float64) Mesh {
	at := func(i, j int) Vec {
		u := 2 * math.Pi * float64(i%n) / float64(n)
		v := 2 * math.Pi * float64(j%k) / float64(k)
		p := R + r*math.Cos(v)
		return Vec{
			int64(math.Round(scale * p * math.Cos(u))),
			int64(math.Round(scale * p * math.Sin(u))),
			int64(math.Round(scale * r * math.Sin(v))),
		}
	}
	var m Mesh
	for i := 0; i < n; i++ {
		for j := 0; j < k; j++ {
			a, b, c, d := at(i, j), at(i+1, j), at(i+1, j+1), at(i, j+1)
			m = append(m, Triangle{a, b, c}, Triangle{a, c, d})
		}
	}
	return m
}

// Sag bounds the distance between a point of the mesh RoundTorus with the
// same numbers and the point of the smooth torus with the same parameters.
func Sag(R, r float64, n, k int, scale float64) float64 {
	du, dv := 2*math.Pi/float64(n), 2*math.Pi/float64(k)
	return ((R+r)*du*du+2*r*du*dv+r*dv*dv)/8 + 1/scale
}
