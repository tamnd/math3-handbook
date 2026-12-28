package multipole

import "math/cmplx"

// Direct returns for each i the sum over j != i of q_j log(z_i - z_j) and the
// sum of q_j/(z_i - z_j), by a double loop.
func Direct(z, q []complex128) (value, slope []complex128) {
	value, slope = make([]complex128, len(z)), make([]complex128, len(z))
	for i := range z {
		for j := range z {
			if i != j {
				value[i] += q[j] * cmplx.Log(z[i]-z[j])
				slope[i] += q[j] / (z[i] - z[j])
			}
		}
	}
	return value, slope
}

// A Count has the numbers of operations of the fast method: the pairs of points
// in near squares, the changes from a multipole to a local expansion, and the
// largest numbers of points and of far squares of one square.
type Count struct{ Pairs, Changes, Points, Far int }

// Levels returns the largest L >= 2 with 4^L <= n/p, and 2 if there is none.
func Levels(n, p int) int {
	L := 2
	for p<<(2*(L+1)) <= n {
		L++
	}
	return L
}

// A square is given by its column and its row at a level.
type square struct{ x, y int }

func abs(n int) int { return max(n, -n) }

// near says whether two squares of one level touch or are equal.
func (s square) near(t square) bool { return abs(s.x-t.x) <= 1 && abs(s.y-t.y) <= 1 }

// NearFar returns the near squares and the far squares of the square (x, y) at
// the level l. The far squares are not near, but their parents are near.
func NearFar(l, x, y int) (near, far [][2]int) {
	// region lists
	s, side := square{x, y}, 1<<l
	px, py := x/2, y/2
	for u := max(0, 2*px-2); u < min(side, 2*px+4); u++ {
		for v := max(0, 2*py-2); v < min(side, 2*py+4); v++ {
			if s.near(square{u, v}) {
				near = append(near, [2]int{u, v})
			} else {
				far = append(far, [2]int{u, v})
			}
		}
	}
	return near, far
	// endregion
}

// Sum returns the same sums as Direct up to an error that depends on p. All
// points lie in the square with the lower left corner c and the given side, and
// L is the number of times that this square is divided. Empty squares cost
// nothing.
func Sum(z, q []complex128, c complex128, side float64, p, L int) (value, slope []complex128, n Count) {
	at := func(l, x, y int) int { return y<<l + x }
	center := func(l, x, y int) complex128 {
		s := side / float64(int(1)<<l)
		return c + complex((float64(x)+0.5)*s, (float64(y)+0.5)*s)
	}
	size := 1 << L
	points := make([][]int, size*size)
	for i, w := range z {
		x := min(size-1, int(real(w-c)/side*float64(size)))
		y := min(size-1, int(imag(w-c)/side*float64(size)))
		points[at(L, x, y)] = append(points[at(L, x, y)], i)
	}
	// region up
	multi := make([][]Expansion, L+1)
	for l := L; l >= 2; l-- {
		multi[l] = make([]Expansion, 1<<(2*l))
		for y := range 1 << l {
			for x := range 1 << l {
				m := center(l, x, y)
				if l == L {
					if s := points[at(l, x, y)]; len(s) > 0 {
						zs, qs := pick(z, q, s)
						multi[l][at(l, x, y)] = Multipole(zs, qs, m, p)
						n.Points = max(n.Points, len(s))
					}
					continue
				}
				for i := range 4 {
					u, v := 2*x+i%2, 2*y+i/2
					if a := multi[l+1][at(l+1, u, v)]; a != nil {
						add(&multi[l][at(l, x, y)], a.Shift(center(l+1, u, v)-m))
					}
				}
			}
		}
	}
	// endregion
	value, slope = make([]complex128, len(z)), make([]complex128, len(z))
	// region down
	var last []Expansion
	for l := 2; l <= L; l++ {
		local := make([]Expansion, 1<<(2*l))
		for y := range 1 << l {
			for x := range 1 << l {
				if multi[l][at(l, x, y)] == nil {
					continue // no point lies in this square
				}
				m := center(l, x, y)
				b := &local[at(l, x, y)]
				if l > 2 {
					if a := last[at(l-1, x/2, y/2)]; a != nil {
						add(b, a.ShiftLocal(m-center(l-1, x/2, y/2)))
					}
				}
				near, far := NearFar(l, x, y)
				n.Far = max(n.Far, len(far))
				for _, f := range far {
					if a := multi[l][at(l, f[0], f[1])]; a != nil {
						add(b, a.ToLocal(center(l, f[0], f[1])-m))
						n.Changes++
					}
				}
				if l == L {
					for _, i := range points[at(l, x, y)] {
						value[i], slope[i] = b.Inside(m, z[i])
						for _, t := range near {
							for _, j := range points[at(l, t[0], t[1])] {
								if i != j {
									value[i] += q[j] * cmplx.Log(z[i]-z[j])
									slope[i] += q[j] / (z[i] - z[j])
									n.Pairs++
								}
							}
						}
					}
				}
			}
		}
		last = local
	}
	// endregion
	return value, slope, n
}

func pick(z, q []complex128, s []int) (zs, qs []complex128) {
	for _, i := range s {
		zs, qs = append(zs, z[i]), append(qs, q[i])
	}
	return zs, qs
}

// add adds a to *b, where nil stands for the expansion 0.
func add(b *Expansion, a Expansion) {
	if *b == nil {
		*b = a
		return
	}
	for k := range a {
		(*b)[k] += a[k]
	}
}
