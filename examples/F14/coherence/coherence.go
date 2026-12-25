// Package coherence works with the bracketed words of Chapter 2 of F14. It
// lists the bracketings of a product, the steps (xy)z → x(yz) between them,
// and the routes from the brackets on the left to the brackets on the right.
// It also multiplies the signs of a 3-cocycle along a route.
package coherence

import "strings"

// Word is a letter (Left and Right are nil) or a product. The letter "I" is
// the unit.
type Word struct {
	Letter      string
	Left, Right *Word
}

// Letter returns the word with the one letter s.
func Letter(s string) *Word { return &Word{Letter: s} }

// Prod returns the word v ⊗ w.
func Prod(v, w *Word) *Word { return &Word{Left: v, Right: w} }

// String returns the word without its outer brackets, for example (ab)c.
func (w *Word) String() string {
	if w.Left == nil {
		return w.Letter
	}
	return w.Left.factor() + w.Right.factor()
}

func (w *Word) factor() string {
	if w.Left == nil {
		return w.Letter
	}
	return "(" + w.String() + ")"
}

// Plain returns the plain word: the letters from left to right without I.
func (w *Word) Plain() []string {
	switch {
	case w.Left != nil:
		return append(w.Left.Plain(), w.Right.Plain()...)
	case w.Letter == "I":
		return nil
	}
	return []string{w.Letter}
}

// Normal returns the normal form of a sequence of letters, with all brackets
// on the right.
func Normal(p []string) *Word {
	switch len(p) {
	case 0:
		return Letter("I")
	case 1:
		return Letter(p[0])
	}
	return Prod(Letter(p[0]), Normal(p[1:]))
}

// LeftBrackets returns the product of the letters with all brackets on the
// left. The sequence must not be empty.
func LeftBrackets(p []string) *Word {
	w := Letter(p[0])
	for _, s := range p[1:] {
		w = Prod(w, Letter(s))
	}
	return w
}

// Steps returns the words that one step (xy)z → x(yz) in w leads to.
func Steps(w *Word) []*Word {
	// region steps
	if w.Left == nil {
		return nil
	}
	var out []*Word
	if v := w.Left; v.Left != nil {
		out = append(out, Prod(v.Left, Prod(v.Right, w.Right)))
	}
	for _, v := range Steps(w.Left) {
		out = append(out, Prod(v, w.Right))
	}
	for _, v := range Steps(w.Right) {
		out = append(out, Prod(w.Left, v))
	}
	return out
	// endregion
}

// Graph returns the words that steps from w reach, each with its next words.
func Graph(w *Word) map[string][]string {
	g := map[string][]string{}
	todo := []*Word{w}
	for len(todo) > 0 {
		v := todo[len(todo)-1]
		todo = todo[:len(todo)-1]
		if _, seen := g[v.String()]; seen {
			continue
		}
		next := []string{}
		for _, u := range Steps(v) {
			next = append(next, u.String())
			todo = append(todo, u)
		}
		g[v.String()] = next
	}
	return g
}

// Routes describes the routes from a word to the normal form: their number,
// and the least and the greatest number of steps.
type Routes struct{ Count, Short, Long int }

// Count returns the routes from the word v to the only word without a step
// in the graph g. The map seen keeps the results for words that come again.
func Count(g map[string][]string, v string, seen map[string]Routes) Routes {
	if len(g[v]) == 0 {
		return Routes{Count: 1}
	}
	if r, ok := seen[v]; ok {
		return r
	}
	var r Routes
	for i, u := range g[v] {
		s := Count(g, u, seen)
		r.Count += s.Count
		if i == 0 || s.Short+1 < r.Short {
			r.Short = s.Short + 1
		}
		r.Long = max(r.Long, s.Long+1)
	}
	seen[v] = r
	return r
}

// Measure returns the sum, over all products in w, of the number of letters
// of the left factor. Each step makes it smaller.
func Measure(w *Word) int {
	if w.Left == nil {
		return 0
	}
	return Leaves(w.Left) + Measure(w.Left) + Measure(w.Right)
}

// Leaves returns the number of letters of w, with the units.
func Leaves(w *Word) int {
	if w.Left == nil {
		return 1
	}
	return Leaves(w.Left) + Leaves(w.Right)
}

// Sign returns the product of the signs (-1)^(xyz) along a route, where the
// letters in the string odd have degree 1 and the others have degree 0. It
// panics if two neighbours of the route are not joined by a step.
func Sign(route []*Word, odd string) int {
	sign := 1
	for i := 1; i < len(route); i++ {
		x, y, z := block(route[i-1], route[i])
		sign *= 1 - 2*(degree(x, odd)*degree(y, odd)*degree(z, odd))
	}
	return sign
}

// block returns the three blocks of the step from v to w.
func block(v, w *Word) (x, y, z *Word) {
	if v.Left == nil || w.Left == nil {
		panic("coherence: not a step")
	}
	if u := v.Left; u.Left != nil && Prod(u.Left, Prod(u.Right, v.Right)).String() == w.String() {
		return u.Left, u.Right, v.Right
	}
	if v.Left.String() == w.Left.String() {
		return block(v.Right, w.Right)
	}
	if v.Right.String() == w.Right.String() {
		return block(v.Left, w.Left)
	}
	panic("coherence: not a step")
}

func degree(w *Word, odd string) int {
	d := 0
	for _, s := range w.Plain() {
		if strings.Contains(odd, s) {
			d ^= 1
		}
	}
	return d
}
