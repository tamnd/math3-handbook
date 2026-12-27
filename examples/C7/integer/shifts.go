package integer

import (
	"github.com/tamnd/math3-handbook/examples/C7/polyhedra"
)

// Shift is a block of hours, from First to Last, and the pay for it.
type Shift struct{ First, Last, Pay int }

// Shifts returns the six shifts of the shop, which is open for eight hours.
func Shifts() []Shift {
	return []Shift{{1, 4, 9}, {3, 6, 8}, {5, 8, 9}, {1, 2, 5}, {4, 5, 4}, {6, 8, 7}}
}

// Hours returns the matrix with a row for each hour and a column for each shift.
func Hours(shifts []Shift, hours int) [][]int {
	a := make([][]int, hours)
	for h := range a {
		a[h] = make([]int, len(shifts))
		for j, s := range shifts {
			if s.First <= h+1 && h+1 <= s.Last {
				a[h][j] = 1
			}
		}
	}
	return a
}

// Staff solves the linear program of the cheapest plan with at least need[h] people in each hour. The table maximizes
// the negative cost. Its solution is the plan, and its dual solution has one price for each hour.
func Staff(a [][]int, pay, need []int) (*polyhedra.Tableau, error) {
	minus := func(v []int) []int {
		w := make([]int, len(v))
		for i := range v {
			w[i] = -v[i]
		}
		return w
	}
	var rows []polyhedra.Row
	for h, r := range a {
		rows = append(rows, row(-need[h], minus(r)))
	}
	return polyhedra.Solve(vec(minus(pay)), rows)
}
