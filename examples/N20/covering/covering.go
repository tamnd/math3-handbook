// Package covering has the programs of N20, Chapter 1: the greedy choice of
// balls in the covering theorem of Besicovitch, for discs in the plane, and the
// sums of squared diameters for covers of a disc of area 1.
package covering

import (
	"math"
	"sort"
)

// region greedy
// Disc is the closed disc with the center (X, Y) and the radius R.
type Disc struct{ X, Y, R float64 }

func dist(a, b Disc) float64 { return math.Hypot(a.X-b.X, a.Y-b.Y) }

// Greedy returns families of disjoint discs, as indices into d. The discs of
// all families together contain every center.
func Greedy(d []Disc) (families [][]int) {
	order := make([]int, len(d))
	for i := range order {
		order[i] = i
	}
	sort.SliceStable(order, func(a, b int) bool { return d[order[a]].R > d[order[b]].R })
next:
	for _, i := range order {
		for _, f := range families {
			for _, k := range f {
				if dist(d[i], d[k]) <= d[k].R {
					continue next // the center i is covered already
				}
			}
		}
		for j, f := range families {
			if !meets(d, i, f) {
				families[j] = append(f, i)
				continue next
			}
		}
		families = append(families, []int{i})
	}
	return families
}

// meets says if the disc i has a common point with a disc of the family f.
func meets(d []Disc, i int, f []int) bool {
	for _, k := range f {
		if dist(d[i], d[k]) <= d[i].R+d[k].R {
			return true
		}
	}
	return false
}

// endregion

// Random gives m discs with centers in the unit square and radii between a and
// b, from the generator x -> 48271 x mod 2^31 - 1 with the given start.
func Random(m int, start int64, a, b float64) []Disc {
	next := func() float64 {
		start = start * 48271 % (1<<31 - 1)
		return float64(start) / (1<<31 - 1)
	}
	d := make([]Disc, m)
	for i := range d {
		d[i].X = next()
		d[i].Y = next()
		d[i].R = a + (b-a)*next()
	}
	return d
}

// rho is the radius of the disc of area 1.
var rho = 1 / math.Sqrt(math.Pi)

// Squares adds the squared diameters of the grid squares of side h that meet
// the disc of area 1 around 0.
func Squares(h float64) float64 {
	n, count := int(rho/h)+2, 0
	for i := 0; i < n; i++ { // one quarter of the plane
		for j := 0; j < n; j++ {
			if math.Hypot(float64(i)*h, float64(j)*h) <= rho {
				count += 4
			}
		}
	}
	return 2 * h * h * float64(count)
}

// Hexagons does the same for the tiling by regular hexagons of side h, with
// one hexagon centered at 0.
func Hexagons(h float64) float64 {
	n, count := int(rho/h)+3, 0
	for i := -n; i <= n; i++ {
		for j := -2 * n; j <= 2*n; j++ {
			x := 1.5 * h * float64(i)
			y := math.Sqrt(3) * h * (float64(j) + math.Abs(float64(i%2))/2)
			if s := math.Hypot(x, y); s <= rho || s <= rho+h && toHexagon(x, y, h) <= rho {
				count++
			}
		}
	}
	return 4 * h * h * float64(count)
}

// toHexagon is the distance from 0 to the boundary of the hexagon of side h
// around (x, y).
func toHexagon(x, y, h float64) float64 {
	best := math.Inf(1)
	for k := 0; k < 6; k++ {
		s, c := math.Sincos(float64(k) * math.Pi / 3)
		s1, c1 := math.Sincos(float64(k+1) * math.Pi / 3)
		ax, ay, ux, uy := x+h*c, y+h*s, h*(c1-c), h*(s1-s)
		t := math.Max(0, math.Min(1, -(ax*ux+ay*uy)/(h*h)))
		best = math.Min(best, math.Hypot(ax+t*ux, ay+t*uy))
	}
	return best
}

// Omega is the constant pi^(s/2) / Gamma(s/2 + 1).
func Omega(s float64) float64 { return math.Pow(math.Pi, s/2) / math.Gamma(s/2+1) }
