// Package slides computes the jeu de taquin of Schützenberger, as in D6,
// Chapter 7. It does forward and reverse slides in skew tableaux, rectifies a
// skew tableau in one order or in all orders, multiplies tableaux in three
// ways, and computes evacuation and promotion.
//
// A skew tableau is stored as its list of rows, from the top row down. Row i
// has λ_i entries. The first μ_i of them are 0 and stand for the cells of the
// inner shape μ; the others are positive letters. Rows and columns are
// counted from 0 in the code and from 1 in the text.
package slides

import (
	"errors"
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/D6/rsk"
)

// A Cell is a row and a column, both counted from 0.
type Cell struct{ Row, Col int }

// A Skew is a skew tableau λ/μ. The entry 0 marks a cell of μ.
type Skew [][]int

// FromTableau returns the skew tableau λ/∅ with the entries of t.
func FromTableau(t rsk.Tableau) Skew {
	s := make(Skew, len(t))
	for i, row := range t {
		s[i] = append([]int(nil), row...)
	}
	return s
}

// Copy returns a deep copy of s.
func (s Skew) Copy() Skew {
	u := make(Skew, len(s))
	for i, row := range s {
		u[i] = append([]int(nil), row...)
	}
	return u
}

// Outer returns the outer shape λ.
func (s Skew) Outer() rsk.Partition {
	p := rsk.Partition{}
	for _, row := range s {
		if len(row) > 0 {
			p = append(p, len(row))
		}
	}
	return p
}

// Inner returns the inner shape μ.
func (s Skew) Inner() rsk.Partition {
	p := rsk.Partition{}
	for _, row := range s {
		k := 0
		for k < len(row) && row[k] == 0 {
			k++
		}
		if k > 0 {
			p = append(p, k)
		}
	}
	return p
}

// Size returns the number of cells of λ/μ.
func (s Skew) Size() int {
	n := 0
	for _, row := range s {
		for _, x := range row {
			if x != 0 {
				n++
			}
		}
	}
	return n
}

// IsValid reports whether λ and μ are partitions and the zeros of each row
// come before its letters.
func (s Skew) IsValid() bool {
	lam, mu := -1, -1
	for _, row := range s {
		k := 0
		for k < len(row) && row[k] == 0 {
			k++
		}
		for _, x := range row[k:] {
			if x <= 0 {
				return false
			}
		}
		if (lam >= 0 && len(row) > lam) || (mu >= 0 && k > mu) {
			return false
		}
		lam, mu = len(row), k
	}
	return true
}

// IsSemistandard reports whether s is valid and its letters weakly increase
// along each row and strictly increase down each column.
func (s Skew) IsSemistandard() bool {
	if !s.IsValid() {
		return false
	}
	for i, row := range s {
		for j, x := range row {
			if x == 0 {
				continue
			}
			if j+1 < len(row) && row[j+1] < x {
				return false
			}
			if i+1 < len(s) && j < len(s[i+1]) && s[i+1][j] <= x {
				return false
			}
		}
	}
	return true
}

// ReadingWord returns the reading word of s: the rows from the bottom row
// up, each read from left to right, with the cells of μ left out.
func (s Skew) ReadingWord() []int {
	var w []int
	for i := len(s) - 1; i >= 0; i-- {
		for _, x := range s[i] {
			if x != 0 {
				w = append(w, x)
			}
		}
	}
	return w
}

// Tableau returns s as a tableau. It fails if μ is not empty.
func (s Skew) Tableau() (rsk.Tableau, error) {
	var t rsk.Tableau
	for _, row := range s {
		if len(row) == 0 {
			continue
		}
		if row[0] == 0 {
			return nil, errors.New("slides: the inner shape is not empty")
		}
		t = append(t, append([]int(nil), row...))
	}
	return t, nil
}

// String writes s with a dot for each cell of μ and a bar between rows.
func (s Skew) String() string {
	var rows []string
	for _, row := range s {
		var f []string
		for _, x := range row {
			if x == 0 {
				f = append(f, ".")
			} else {
				f = append(f, fmt.Sprint(x))
			}
		}
		rows = append(rows, strings.Join(f, " "))
	}
	return strings.Join(rows, " | ")
}

// InnerCorners returns the cells c of μ for which μ without c is a diagram,
// from the top row down.
func (s Skew) InnerCorners() []Cell {
	mu := s.Inner()
	var out []Cell
	for i, m := range mu {
		if i+1 == len(mu) || mu[i+1] < m {
			out = append(out, Cell{i, m - 1})
		}
	}
	return out
}

// OuterCells returns the cells c outside λ for which λ with c is a diagram,
// from the top row down.
func (s Skew) OuterCells() []Cell {
	lam := s.Outer()
	var out []Cell
	for i := 0; i <= len(lam); i++ {
		if i == 0 || lam[i-1] > lamPart(lam, i) {
			out = append(out, Cell{i, lamPart(lam, i)})
		}
	}
	return out
}

func lamPart(p rsk.Partition, i int) int {
	if i < len(p) {
		return p[i]
	}
	return 0
}

// trim removes the empty rows at the bottom.
func (s Skew) trim() Skew {
	for len(s) > 0 && len(s[len(s)-1]) == 0 {
		s = s[:len(s)-1]
	}
	return s
}

// ErrNotInnerCorner reports a slide from a cell that is not an inner corner.
var ErrNotInnerCorner = errors.New("slides: the cell is not an inner corner")

// ErrNotOuterCell reports a reverse slide from a cell that cannot be added.
var ErrNotOuterCell = errors.New("slides: the cell cannot be added to the outer shape")

// slide does the forward slide into the inner corner c and calls step, if it
// is not nil, after each move, with the hole marked by 0. It returns the new
// skew tableau and the cell of λ that the hole leaves.
func slide(s Skew, c Cell, step func(Skew, Cell)) (Skew, Cell, error) {
	ok := false
	for _, d := range s.InnerCorners() {
		ok = ok || d == c
	}
	if !ok {
		return nil, Cell{}, ErrNotInnerCorner
	}
	u := s.Copy()
	i, j := c.Row, c.Col
	// region forward-slide
	for {
		right, below := 0, 0
		if j+1 < len(u[i]) {
			right = u[i][j+1]
		}
		if i+1 < len(u) && j < len(u[i+1]) {
			below = u[i+1][j]
		}
		if right == 0 && below == 0 {
			break // no neighbor is left: the hole is a corner of λ
		}
		if right != 0 && (below == 0 || right < below) {
			u[i][j], u[i][j+1] = right, 0 // the smaller one moves left
			j++
		} else {
			u[i][j], u[i+1][j] = below, 0 // ties: the one below moves up
			i++
		}
		if step != nil {
			step(u, Cell{i, j})
		}
	}
	// endregion
	u[i] = u[i][:j]
	return u.trim(), Cell{i, j}, nil
}

// Slide does the forward slide into the inner corner c. It returns the new
// skew tableau and the cell that leaves the outer shape.
func Slide(s Skew, c Cell) (Skew, Cell, error) { return slide(s, c, nil) }

// SlideSteps returns the skew tableaux with a hole, marked by 0, after each
// move of the forward slide into c, starting with the hole at c.
func SlideSteps(s Skew, c Cell) ([]Skew, []Cell, error) {
	steps := []Skew{s.Copy()}
	holes := []Cell{c}
	_, _, err := slide(s, c, func(u Skew, h Cell) {
		steps = append(steps, u.Copy())
		holes = append(holes, h)
	})
	return steps, holes, err
}

// ReverseSlide adds the cell c to the outer shape, moves the hole up and to
// the left, and puts the cell where it stops into the inner shape. At each
// move the greater of the left and upper neighbors moves; if they are equal,
// the upper one moves. It returns the new skew tableau and that cell.
func ReverseSlide(s Skew, c Cell) (Skew, Cell, error) {
	ok := false
	for _, d := range s.OuterCells() {
		ok = ok || d == c
	}
	if !ok {
		return nil, Cell{}, ErrNotOuterCell
	}
	u := s.Copy()
	if c.Row == len(u) {
		u = append(u, nil)
	}
	u[c.Row] = append(u[c.Row], 0)
	i, j := c.Row, c.Col
	// region reverse-slide
	for {
		left, above := 0, 0
		if j > 0 {
			left = u[i][j-1]
		}
		if i > 0 {
			above = u[i-1][j]
		}
		if left == 0 && above == 0 {
			break
		}
		if left > above {
			u[i][j], u[i][j-1] = left, 0 // the greater one moves right
			j--
		} else {
			u[i][j], u[i-1][j] = above, 0 // ties: the upper one moves down
			i--
		}
	}
	// endregion
	return u, Cell{i, j}, nil
}

// Rectify slides into the first inner corner, from the top, until μ is
// empty, and returns the tableau that is left.
func Rectify(s Skew) rsk.Tableau {
	t, _ := RectifyBy(s, func(c []Cell) int { return 0 })
	return t
}

// RectifyBy rectifies s and lets choose pick the inner corner of each slide.
// It also returns the cells that leave the outer shape, in order.
func RectifyBy(s Skew, choose func([]Cell) int) (rsk.Tableau, []Cell) {
	var out []Cell
	for {
		cs := s.InnerCorners()
		if len(cs) == 0 {
			break
		}
		var d Cell
		s, d, _ = Slide(s, cs[choose(cs)])
		out = append(out, d)
	}
	t, _ := s.Tableau()
	return t, out
}

// AllRectifications follows every order of slides from s. It returns the set
// of tableaux at the ends, keyed by String, and the number of orders.
func AllRectifications(s Skew) (map[string]rsk.Tableau, int64) {
	ends := map[string]rsk.Tableau{}
	memo := map[string]int64{}
	var rec func(s Skew) int64
	rec = func(s Skew) int64 {
		key := s.String()
		if n, ok := memo[key]; ok {
			return n
		}
		cs := s.InnerCorners()
		if len(cs) == 0 {
			t, _ := s.Tableau()
			ends[FromTableau(t).String()] = t
			memo[key] = 1
			return 1
		}
		var n int64
		for _, c := range cs {
			u, _, _ := Slide(s, c)
			n += rec(u)
		}
		memo[key] = n
		return n
	}
	n := rec(s)
	return ends, n
}

// Restrict keeps the letters in lo, ..., hi. The cells with smaller letters
// join the inner shape, and the cells with greater letters are removed.
func Restrict(s Skew, lo, hi int) Skew {
	u := make(Skew, len(s))
	for i, row := range s {
		for _, x := range row {
			switch {
			case x == 0 || x < lo:
				u[i] = append(u[i], 0)
			case x <= hi:
				u[i] = append(u[i], x)
			}
		}
	}
	return u.trim()
}
