package slides

import (
	"errors"

	"github.com/tamnd/math3-handbook/examples/D6/rsk"
)

// Star returns w^*: the word w read from right to left, with each letter a
// replaced by m + 1 - a.
func Star(w []int, m int) []int {
	v := make([]int, len(w))
	for i, a := range w {
		v[len(w)-1-i] = m + 1 - a
	}
	return v
}

// Reverse returns w^r, the word w read from right to left.
func Reverse(w []int) []int {
	v := make([]int, len(w))
	for i, a := range w {
		v[len(w)-1-i] = a
	}
	return v
}

// Evacuation returns ev(T) = P(w(T)^*) for the letters 1, ..., m.
func Evacuation(t rsk.Tableau, m int) rsk.Tableau {
	p, _ := rsk.RS(Star(t.ReadingWord(), m))
	return p
}

// EvacuationBySlides computes ev(T) by slides alone. It deletes the letters
// 1, 2, ..., m of T one value at a time and rectifies what is left. The cells
// that leave the shape when the letter j is deleted get the entry m + 1 - j.
func EvacuationBySlides(t rsk.Tableau, m int) rsk.Tableau {
	ev := make(rsk.Tableau, len(t))
	for i, row := range t {
		ev[i] = make([]int, len(row))
	}
	cur := t
	// region evacuation
	for j := 1; j <= m; j++ {
		next := Rectify(Restrict(FromTableau(cur), j+1, m))
		for i, row := range cur {
			for c := range row {
				if i >= len(next) || c >= len(next[i]) {
					ev[i][c] = m + 1 - j // the cell has left the shape
				}
			}
		}
		cur = next
	}
	// endregion
	return ev
}

// Promotion returns ∂T for a standard tableau T with n cells: delete the
// entry 1, slide into the cell (1, 1), subtract 1 from each entry, and put n
// into the cell that the hole leaves.
func Promotion(t rsk.Tableau) (rsk.Tableau, error) {
	if len(t) == 0 {
		return t, nil
	}
	if !t.IsStandard() {
		return nil, errors.New("slides: promotion needs a standard tableau")
	}
	n := t.Size()
	s := FromTableau(t)
	s[0][0] = 0
	u, d, _ := Slide(s, Cell{0, 0})
	if d.Row == len(u) {
		u = append(u, nil)
	}
	u[d.Row] = append(u[d.Row], n+1)
	p, _ := u.Tableau()
	for _, row := range p {
		for c := range row {
			row[c]--
		}
	}
	return p, nil
}

// Matching returns the partner of each point 1, ..., n of a standard tableau
// T with at most two rows, and 0 for a point without a partner. An entry of
// the first row opens and an entry of the second row closes; each closing
// point is matched with the nearest open point on its left, as parentheses.
func Matching(t rsk.Tableau) []int {
	n := t.Size()
	row := make([]int, n+1)
	for i, r := range t {
		for _, x := range r {
			row[x] = i
		}
	}
	partner := make([]int, n+1)
	var stack []int
	for x := 1; x <= n; x++ {
		if row[x] == 0 {
			stack = append(stack, x)
		} else {
			y := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			partner[x], partner[y] = y, x
		}
	}
	return partner
}
