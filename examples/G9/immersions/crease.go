package immersions

import (
	"math"
	"sync"
)

// Family is a map of the sphere into space that depends on a parameter t. It
// gets the coordinates a, b, s of a point of the sphere.
type Family func(a, b, s, t Jet) [3]Jet

// Box is a set of points of one face of the cube, times a set of times.
type Box struct {
	Face int        // the coordinate that is 1 or -1 on the face
	Sign float64    // 1 or -1
	Mid  [3]float64 // the middle values of u, v and t
	Rad  [3]float64 // half of the length of each side
}

// normal encloses f_u x f_v and its three partial derivatives on the box,
// when wide is true, and at the middle point only when it is false.
func (b Box) normal(f Family, wide bool) [4][3]Interval {
	var x [3]Jet
	for i := range x {
		a := point(b.Mid[i])
		if wide {
			a = Interval{down(b.Mid[i] - b.Rad[i]), up(b.Mid[i] + b.Rad[i])}
		}
		x[i] = Var(i+1, a)
	}
	k := Num(1).Add(x[0].Sq()).Add(x[1].Sq()).Sqrt().Inv()
	var y [3]Jet
	y[b.Face] = k.Scale(b.Sign)
	y[(b.Face+1)%3] = k.Mul(x[0])
	y[(b.Face+2)%3] = k.Mul(x[1])
	g := f(y[0], y[1], y[2], x[2])
	var out [4][3]Interval
	for i := range 3 {
		p, q := g[(i+1)%3], g[(i+2)%3]
		out[0][i] = p[1].Mul(q[2]).Sub(p[2].Mul(q[1]))
		for j, e := range [3][2]int{{4, 5}, {5, 6}, {7, 8}} {
			out[j+1][i] = p[e[0]].Mul(q[2]).Add(p[1].Mul(q[e[1]])).
				Sub(p[e[1]].Mul(q[1])).Sub(p[2].Mul(q[e[0]]))
		}
	}
	return out
}

func dot(d [3]float64, a [3]Interval) Interval {
	s := point(0)
	for i := range d {
		s = s.Add(a[i].Scale(d[i]))
	}
	return s
}

// Clear proves, when it is true, that the normal vector is not zero on the
// box. The list says how much each side of the box adds to the error.
//
// region clear
func (b Box) Clear(f Family) (bool, [3]float64) {
	mid, box := b.normal(f, false), b.normal(f, true)
	var d [3]float64
	for i := range d {
		d[i] = mid[0][i].Lo
	}
	low := dot(d, mid[0]).Lo
	var part [3]float64
	for j := range part {
		s := dot(d, box[j+1])
		part[j] = up(max(-s.Lo, s.Hi) * b.Rad[j])
		low = down(low - part[j])
	}
	return low > 0, part
}

// endregion

// Report is the result of a test: the number of the boxes that are clear, and
// for each starting box the first box that is still open at the largest depth.
type Report struct {
	Clear int
	Open  []Box
}

// Crease tests the family f on the sphere for the times from t0 to t1. It
// cuts a box that is not clear into halves, at most depth times, and it stops
// at the first box that stays open.
//
// region crease
func (b Box) Crease(f Family, depth int, r *Report) {
	if len(r.Open) > 0 {
		return
	}
	ok, part := b.Clear(f)
	if ok {
		r.Clear++
		return
	}
	if depth == 0 {
		r.Open = append(r.Open, b)
		return
	}
	if sum := part[0] + part[1] + part[2]; math.IsInf(sum, 0) || math.IsNaN(sum) {
		part = b.Rad // no bound yet: cut the longest side
	}
	j := 0
	for i := range part {
		if part[i] > part[j] {
			j = i
		}
	}
	b.Rad[j] /= 2
	left, right := b, b
	left.Mid[j] -= b.Rad[j]
	right.Mid[j] += b.Rad[j]
	left.Crease(f, depth-1, r)
	right.Crease(f, depth-1, r)
}

// endregion

// CreaseTest runs the test on the faces of the cube, each cut into n x n x n
// boxes. The faces with the sign -1 are left out when half is true: this is
// allowed for a family with f(-a, -b, s) equal to f(a, b, s) up to a rotation.
func CreaseTest(f Family, t0, t1 float64, n, depth int, half bool) Report {
	var wg sync.WaitGroup
	var mu sync.Mutex
	var total Report
	limit := make(chan bool, 4)
	for face := range 3 {
		for _, sign := range []float64{1, -1} {
			if half && face < 2 && sign < 0 {
				continue
			}
			for c := range n * n * n {
				h := 1 / float64(n)
				rad := [3]float64{h, h, (t1 - t0) / 2 * h}
				mid := [3]float64{
					-1 + h*float64(2*(c%n)+1),
					-1 + h*float64(2*(c/n%n)+1),
					t0 + rad[2]*float64(2*(c/n/n)+1),
				}
				wg.Add(1)
				limit <- true
				go func() {
					defer func() { <-limit; wg.Done() }()
					var r Report
					Box{face, sign, mid, rad}.Crease(f, depth, &r)
					mu.Lock()
					defer mu.Unlock()
					total.Clear += r.Clear
					total.Open = append(total.Open, r.Open...)
				}()
			}
		}
	}
	wg.Wait()
	return total
}
