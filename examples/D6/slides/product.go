package slides

import "github.com/tamnd/math3-handbook/examples/D6/rsk"

// ProductByWord returns T · U as the insertion tableau of w(T)w(U).
func ProductByWord(t, u rsk.Tableau) rsk.Tableau {
	w := append(t.ReadingWord(), u.ReadingWord()...)
	p, _ := rsk.RS(w)
	return p
}

// ProductByInsertion inserts the letters of w(U) into T, one at a time.
func ProductByInsertion(t, u rsk.Tableau) rsk.Tableau {
	p := t.Copy()
	for _, x := range u.ReadingWord() {
		p, _, _ = rsk.Insert(p, x)
	}
	return p
}

// ProductSkew returns the skew tableau with U above T and to the right of
// it: the rows of U, each after λ_1 cells of the inner shape, and then the
// rows of T. Its reading word is w(T)w(U).
func ProductSkew(t, u rsk.Tableau) Skew {
	w := 0
	if len(t) > 0 {
		w = len(t[0])
	}
	var s Skew
	for _, row := range u {
		r := make([]int, w, w+len(row))
		s = append(s, append(r, row...))
	}
	for _, row := range t {
		s = append(s, append([]int(nil), row...))
	}
	return s
}

// ProductBySlides rectifies ProductSkew(t, u).
func ProductBySlides(t, u rsk.Tableau) rsk.Tableau {
	return Rectify(ProductSkew(t, u))
}

// ColumnInsert returns x → T. The letter x replaces the topmost entry of the
// first column that is at least x, or goes below the column if there is
// none; a replaced entry goes into the next column in the same way.
func ColumnInsert(x int, t rsk.Tableau) rsk.Tableau {
	u := t.Copy()
	// region column-insert
	for c := 0; ; c++ {
		r := 0
		for r < len(u) && c < len(u[r]) && u[r][c] < x {
			r++
		}
		if r == len(u) || c == len(u[r]) {
			if r == len(u) {
				u = append(u, nil)
			}
			u[r] = append(u[r], x) // below the column: c == len(u[r])
			return u
		}
		u[r][c], x = x, u[r][c]
	}
	// endregion
}
