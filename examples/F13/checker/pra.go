package checker

import (
	"fmt"
	"slices"
)

// Fun is a definition of a primitive recursive function, one sign of the language of PRA.
type Fun struct {
	Kind string // "zero", "succ", "proj", "comp", "rec" or "recA"
	K, I int    // for "proj": the I-th of K arguments, counted from 1; for "recA": K is the first value
	G    *Fun   // "comp": the outer function; "rec", "recA": the step
	Fs   []*Fun // "comp": the inner functions; "rec": the one function for the start
}

// Value is a line f(args) = val about numerals, with the numbers of the earlier lines that it uses.
type Value struct {
	F    *Fun
	Args []int
	Val  int
	From []int
}

// CheckValues tests a list of lines f(args) = val. Each line must follow from the defining equations of its function and
// from the lines that it names. The program compares numbers and never computes a value of a function.
func CheckValues(d []Value) error {
	for i, l := range d {
		p := make([]Value, len(l.From))
		for k, j := range l.From {
			if j < 0 || j >= i {
				return fmt.Errorf("line %d uses line %d", i, j)
			}
			p[k] = d[j]
		}
		if !valueFollows(l, p) {
			return fmt.Errorf("line %d does not follow", i)
		}
	}
	return nil
}

func valueFollows(l Value, p []Value) bool {
	is := func(v Value, f *Fun, args ...int) bool { return v.F == f && slices.Equal(v.Args, args) }
	n := len(l.Args)
	switch f := l.F; f.Kind {
	case "zero":
		return len(p) == 0 && n == 1 && l.Val == 0
	case "succ":
		return len(p) == 0 && n == 1 && l.Val == l.Args[0]+1
	case "proj":
		return len(p) == 0 && n == f.K && l.Val == l.Args[f.I-1]
	case "comp":
		if len(p) != len(f.Fs)+1 {
			return false
		}
		var mid []int
		for i, h := range f.Fs {
			if !is(p[i], h, l.Args...) {
				return false
			}
			mid = append(mid, p[i].Val)
		}
		last := p[len(f.Fs)]
		return is(last, f.G, mid...) && last.Val == l.Val
	case "rec", "recA":
		x, y := l.Args[:n-1], l.Args[n-1]
		if y == 0 && f.Kind == "recA" {
			return n == 1 && len(p) == 0 && l.Val == f.K
		}
		if y == 0 {
			return len(p) == 1 && is(p[0], f.Fs[0], x...) && p[0].Val == l.Val
		}
		return len(p) == 2 && is(p[0], f, append(slices.Clone(x), y-1)...) &&
			is(p[1], f.G, append(slices.Clone(x), y-1, p[0].Val)...) && p[1].Val == l.Val
	}
	return false
}

// region prove

// Prove returns lines that end with f(args) = val. It follows the proof of Theorem thm:hilp-provable-completeness:
// one case for each way to define a function, and a recursion on the last argument for "rec".
func Prove(f *Fun, args ...int) []Value {
	var d []Value
	prove(f, args, &d)
	return d
}

// prove adds lines for f(args) and returns the number of the last one and its value.
func prove(f *Fun, args []int, d *[]Value) (int, int) {
	val, from := 0, []int(nil)
	n := len(args)
	switch f.Kind {
	case "succ":
		val = args[0] + 1
	case "proj":
		val = args[f.I-1]
	case "comp":
		var mid []int
		for _, h := range f.Fs {
			i, v := prove(h, args, d)
			from, mid = append(from, i), append(mid, v)
		}
		i, v := prove(f.G, mid, d)
		from, val = append(from, i), v
	case "rec", "recA":
		x, y := slices.Clone(args[:n-1]), args[n-1]
		if y > 0 {
			i, v := prove(f, append(x, y-1), d)
			j, w := prove(f.G, append(x, y-1, v), d)
			from, val = []int{i, j}, w
		} else if f.Kind == "recA" {
			val = f.K
		} else {
			i, v := prove(f.Fs[0], x, d)
			from, val = []int{i}, v
		}
	}
	*d = append(*d, Value{f, slices.Clone(args), val, from})
	return len(*d) - 1, val
}

// endregion

// The definitions of addition, multiplication and power, as in Proposition prop:prec-arithmetic of F5.
var (
	ZeroF = &Fun{Kind: "zero"}
	SuccF = &Fun{Kind: "succ"}
	id    = &Fun{Kind: "proj", K: 1, I: 1}
	arg1  = &Fun{Kind: "proj", K: 3, I: 1}
	arg3  = &Fun{Kind: "proj", K: 3, I: 3}
	Plus  = &Fun{Kind: "rec", Fs: []*Fun{id}, G: comp(SuccF, arg3)}
	Times = &Fun{Kind: "rec", Fs: []*Fun{ZeroF}, G: comp(Plus, arg3, arg1)}
	Pow   = &Fun{Kind: "rec", Fs: []*Fun{comp(SuccF, ZeroF)}, G: comp(Times, arg3, arg1)}
)

func comp(g *Fun, fs ...*Fun) *Fun { return &Fun{Kind: "comp", G: g, Fs: fs} }
