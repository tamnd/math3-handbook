package approx

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/C7/polyhedra"
)

// Jobs[i][j] is the time that machine i needs for job j, an integer that is not negative.
type Jobs [][]int

// Corner returns a corner x of the program of Section 10.8 for the limit T, or false if the program has no solution.
// The number x[i][j] is the part of job j on machine i.
func (p Jobs) Corner(T int) (x [][]*big.Rat, ok bool) {
	type pair struct{ i, j int }
	var pairs []pair
	for i := range p {
		for j, t := range p[i] {
			if t <= T {
				pairs = append(pairs, pair{i, j})
			}
		}
	}
	row := func(right int, entry func(q pair) int) polyhedra.Row {
		a := make([]int64, len(pairs))
		for k, q := range pairs {
			a[k] = int64(entry(q))
		}
		return polyhedra.R(int64(right), a...)
	}
	var rows []polyhedra.Row
	for j := range p[0] { // the parts of a job have the sum 1
		for _, sign := range []int{1, -1} {
			rows = append(rows, row(sign, func(q pair) int {
				if q.j == j {
					return sign
				}
				return 0
			}))
		}
	}
	for i := range p { // a machine works at most T
		rows = append(rows, row(T, func(q pair) int {
			if q.i == i {
				return p[i][q.j]
			}
			return 0
		}))
	}
	t, err := polyhedra.Solve(polyhedra.Vec(make([]int64, len(pairs))...), rows)
	if err != nil {
		return nil, false
	}
	for range p {
		x = append(x, polyhedra.Vec(make([]int64, len(p[0]))...))
	}
	for k, v := range t.X() {
		x[pairs[k].i][pairs[k].j] = v
	}
	return x, true
}

// Limit returns the smallest integer T for which the program has a solution, by binary search, and a corner for it.
func (p Jobs) Limit() (T int, x [][]*big.Rat) {
	low, high := 0, 0 // the program has a solution for high
	for j := range p[0] {
		best := p[0][j]
		for i := range p {
			best = min(best, p[i][j])
		}
		high += best
	}
	for low < high {
		mid := (low + high) / 2
		if _, ok := p.Corner(mid); ok {
			high = mid
		} else {
			low = mid + 1
		}
	}
	x, _ = p.Corner(low)
	return low, x
}

// Assign gives each whole job to its machine, and each fractional job to a machine that has a part of it. No machine
// gets two fractional jobs.
func (p Jobs) Assign(x [][]*big.Rat) (machine []int) {
	machine = make([]int, len(p[0]))
	guest := make([]int, len(p)) // the fractional job of a machine, or −1
	for i := range p {
		guest[i] = -1
	}
	seen := make([]bool, len(p))
	// region place
	var place func(j int) bool // finds a machine for job j, and moves other fractional jobs if this helps
	place = func(j int) bool {
		for i := range p {
			if x[i][j].Sign() > 0 && !seen[i] {
				seen[i] = true
				if guest[i] < 0 || place(guest[i]) {
					guest[i], machine[j] = j, i
					return true
				}
			}
		}
		return false
	}
	// endregion place
	for j := range p[0] {
		whole := false
		for i := range p {
			if x[i][j].Cmp(rat(1)) == 0 {
				machine[j], whole = i, true
			}
		}
		if !whole {
			clear(seen)
			if !place(j) {
				panic("approx: x is not a corner")
			}
		}
	}
	return machine
}

// Makespan returns the time at which the last machine stops.
func (p Jobs) Makespan(machine []int) int {
	load := make([]int, len(p))
	most := 0
	for j, i := range machine {
		load[i] += p[i][j]
		most = max(most, load[i])
	}
	return most
}

// Best returns the smallest makespan among all plans.
func (p Jobs) Best() int {
	machine := make([]int, len(p[0]))
	best := -1
	var choose func(j int)
	choose = func(j int) {
		if j == len(machine) {
			if m := p.Makespan(machine); best < 0 || m < best {
				best = m
			}
			return
		}
		for i := range p {
			machine[j] = i
			choose(j + 1)
		}
	}
	choose(0)
	return best
}
