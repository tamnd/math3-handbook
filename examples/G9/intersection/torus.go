package intersection

// Point is a point of the plane with integer coordinates.
type Point [2]int64

// Loop is a closed polygon on the torus R^2 / (Unit Z)^2, given by the
// corners of a lift to the plane. The last corner minus the first is Unit
// times the class of the loop.
type Loop []Point

// Unit is the side of the square whose opposite sides are glued.
const Unit = 1 << 12

// Class returns the class (a, b) of the loop.
func (l Loop) Class() (a, b int64) {
	p, q := l[0], l[len(l)-1]
	return (q[0] - p[0]) / Unit, (q[1] - p[1]) / Unit
}

// Line returns the straight loop of the class (a, b) from the point p.
func Line(p Point, a, b int64) Loop {
	return Loop{p, {p[0] + a*Unit, p[1] + b*Unit}}
}

// region torus
// turn returns the sign of det(d, w + k t) for t = (e, e*e) and all small
// e > 0. The determinant is d0 w1 - d1 w0 - k d1 e + k d0 e e.
func turn(d, w Point, k int64) int {
	for _, x := range []int64{d[0]*w[1] - d[1]*w[0], -k * d[1], k * d[0]} {
		if x != 0 {
			return sign(x)
		}
	}
	return 0
}

// meet reports whether the segment pq crosses the segment rs, moved by
// (e, e*e), for all small e > 0.
func meet(p, q, r, s Point) bool {
	d, f := minus(q, p), minus(s, r)
	return turn(d, minus(r, p), 1) != turn(d, minus(s, p), 1) &&
		turn(f, minus(p, r), -1) != turn(f, minus(q, r), -1)
}

// endregion

// Crossings counts the crossings of the loop l with the loop m on the torus,
// after a small push of m. The shifts (i, j) run over all copies of a segment
// of m that can meet a segment of l.
func Crossings(l, m Loop) int {
	n := 0
	for a := 1; a < len(l); a++ {
		for b := 1; b < len(m); b++ {
			p, q, r, s := l[a-1], l[a], m[b-1], m[b]
			lo, hi := shifts(p, q, r, s)
			for i := lo[0]; i <= hi[0]; i++ {
				for j := lo[1]; j <= hi[1]; j++ {
					t := Point{i * Unit, j * Unit}
					if meet(p, q, plus(r, t), plus(s, t)) {
						n++
					}
				}
			}
		}
	}
	return n
}

func plus(p, q Point) Point { return Point{p[0] + q[0], p[1] + q[1]} }

func minus(p, q Point) Point { return Point{p[0] - q[0], p[1] - q[1]} }

// shifts returns the smallest and the largest shift for which the bounding
// boxes of pq and of the shifted rs can meet, one step wider on each side.
func shifts(p, q, r, s Point) (lo, hi Point) {
	for i := range lo {
		lo[i] = floorDiv(min(p[i], q[i])-max(r[i], s[i]), Unit) - 1
		hi[i] = floorDiv(max(p[i], q[i])-min(r[i], s[i]), Unit) + 1
	}
	return lo, hi
}
