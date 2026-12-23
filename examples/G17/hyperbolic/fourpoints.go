package hyperbolic

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/G17/quasiisometry"
)

// region fourpoints

// FourPoints returns the least constant in the condition with four points for the finite metric space with the distance
// table d.
func FourPoints(d [][]int) float64 {
	worst := 0
	for x := range d {
		for y := range x {
			for z := range y {
				for t := range z {
					a, b, c := d[x][y]+d[z][t], d[x][z]+d[y][t], d[x][t]+d[y][z]
					a, b = max(a, b), min(a, b)
					a, b = max(a, c), max(b, min(a, c))
					worst = max(worst, a-b)
				}
			}
		}
	}
	return float64(worst) / 2
}

// endregion

// GraphTable returns the table of distances in the connected graph with n vertices and the given edges.
func GraphTable(n int, edges [][2]int) [][]int {
	next := make([][]int, n)
	for _, e := range edges {
		next[e[0]] = append(next[e[0]], e[1])
		next[e[1]] = append(next[e[1]], e[0])
	}
	d := make([][]int, n)
	for s := range d {
		d[s] = make([]int, n)
		for i := range d[s] {
			d[s][i] = -1
		}
		d[s][s] = 0
		for list := []int{s}; len(list) > 0; list = list[1:] {
			for _, v := range next[list[0]] {
				if d[s][v] < 0 {
					d[s][v] = d[s][list[0]] + 1
					list = append(list, v)
				}
			}
		}
	}
	return d
}

// Grid returns the edges of the grid with n times n points.
func Grid(n int) (int, [][2]int) {
	var e [][2]int
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			if i+1 < n {
				e = append(e, [2]int{i*n + j, (i+1)*n + j})
			}
			if j+1 < n {
				e = append(e, [2]int{i*n + j, i*n + j + 1})
			}
		}
	}
	return n * n, e
}

// Cycle returns the edges of the cycle with n points.
func Cycle(n int) (int, [][2]int) {
	e := make([][2]int, n)
	for i := range e {
		e[i] = [2]int{i, (i + 1) % n}
	}
	return n, e
}

// OctagonBall returns the table of word distances between the elements of length at most r in the group of the regular
// octagon, for the eight side pairings as generators.
func OctagonBall(r int) [][]int {
	list := quasiisometry.Orbit(2, 2*r, 1<<20)
	type cell struct{ x, y int }
	at := func(m quasiisometry.Motion) (complex128, cell) {
		p := 2 * m.A * m.B
		return p, cell{int(math.Floor(real(p) / 4)), int(math.Floor(imag(p) / 4))}
	}
	index := map[cell][]int{}
	for i, e := range list {
		_, c := at(e.M)
		index[c] = append(index[c], i)
	}
	length := func(m quasiisometry.Motion) int {
		p, c := at(m)
		for x := c.x - 1; x <= c.x+1; x++ {
			for y := c.y - 1; y <= c.y+1; y++ {
				for _, i := range index[cell{x, y}] {
					q, _ := at(list[i].M)
					if e := p - q; real(e)*real(e)+imag(e)*imag(e) < 0.25 {
						return list[i].Len
					}
				}
			}
		}
		panic("no such element")
	}
	n := 0
	for n < len(list) && list[n].Len <= r {
		n++
	}
	d := make([][]int, n)
	for i := range d {
		d[i] = make([]int, n)
		inv := list[i].M.Inverse()
		for j := range d {
			d[i][j] = length(inv.Mul(list[j].M))
		}
	}
	return d
}
