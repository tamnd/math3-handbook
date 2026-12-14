// Package truthtable reads a formula of propositional logic and prints its
// truth table, as in Section 1.2 of F1 Proofs.
//
// A formula uses lower-case letters for statements and these connectives,
// from the weakest binding to the strongest:
//
//	<->   if and only if
//	->    implies (it groups to the right: p -> q -> r is p -> (q -> r))
//	|     or
//	&     and
//	~     not
//
// Brackets group as usual. The text prints the regions between a line
// "// region <name>" and the next line "// endregion".
package truthtable

import (
	"fmt"
	"io"
	"sort"
	"strings"
)

// Formula is a parsed formula: a letter, or a connective applied to parts.
type Formula struct {
	Op    string // "var", "~", "&", "|", "->" or "<->"
	Name  string // the letter, when Op is "var"
	Left  *Formula
	Right *Formula // nil for "~" and "var"
}

// Eval gives the truth value of f when each letter has the value in v.
func (f *Formula) Eval(v map[string]bool) bool {
	// region eval
	switch f.Op {
	case "var":
		return v[f.Name]
	case "~":
		return !f.Left.Eval(v)
	case "&":
		return f.Left.Eval(v) && f.Right.Eval(v)
	case "|":
		return f.Left.Eval(v) || f.Right.Eval(v)
	case "->":
		return !f.Left.Eval(v) || f.Right.Eval(v) // false only for T -> F
	default: // "<->"
		return f.Left.Eval(v) == f.Right.Eval(v)
	}
	// endregion
}

// Letters gives the letters of f in alphabetical order, each once.
func (f *Formula) Letters() []string {
	seen := map[string]bool{}
	var walk func(g *Formula)
	walk = func(g *Formula) {
		if g == nil {
			return
		}
		if g.Op == "var" {
			seen[g.Name] = true
		}
		walk(g.Left)
		walk(g.Right)
	}
	walk(f)
	out := make([]string, 0, len(seen))
	for k := range seen {
		out = append(out, k)
	}
	sort.Strings(out)
	return out
}

// Rows calls visit once for each of the 2^n rows of the truth table of the
// letters, in the order of the book: the first row has all letters true,
// and the last letter changes fastest.
func Rows(letters []string, visit func(v map[string]bool)) {
	// region rows
	n := len(letters)
	v := make(map[string]bool, n)
	for r := 0; r < 1<<n; r++ { // the rows 0, 1, ..., 2^n - 1
		for i, name := range letters {
			bit := (r >> (n - 1 - i)) & 1 // bit i of r, from the left
			v[name] = bit == 0            // 0 stands for T, 1 for F
		}
		visit(v)
	}
	// endregion
}

// Table writes the truth table of the formula s to w.
func Table(w io.Writer, s string) error {
	f, err := Parse(s)
	if err != nil {
		return err
	}
	letters := f.Letters()
	fmt.Fprintf(w, "%s | %s\n", strings.Join(letters, " "), s)
	Rows(letters, func(v map[string]bool) {
		cells := make([]string, len(letters))
		for i, name := range letters {
			cells[i] = tf(v[name])
		}
		fmt.Fprintf(w, "%s | %s\n", strings.Join(cells, " "), tf(f.Eval(v)))
	})
	return nil
}

// Tautology reports whether the formula s is true in every row.
func Tautology(s string) (bool, error) {
	f, err := Parse(s)
	if err != nil {
		return false, err
	}
	all := true
	Rows(f.Letters(), func(v map[string]bool) { all = all && f.Eval(v) })
	return all, nil
}

// Equivalent reports whether the formulas a and b have the same truth value
// in every row of their joint truth table.
func Equivalent(a, b string) (bool, error) {
	return Tautology("(" + a + ") <-> (" + b + ")")
}

func tf(b bool) string {
	if b {
		return "T"
	}
	return "F"
}

// Parse reads a formula. It reports the first place where the text is not a
// formula.
func Parse(s string) (*Formula, error) {
	p := &parser{toks: tokens(s)}
	f, err := p.iff()
	if err != nil {
		return nil, err
	}
	if p.pos < len(p.toks) {
		return nil, fmt.Errorf("unexpected %q", p.toks[p.pos])
	}
	return f, nil
}

func tokens(s string) []string {
	var out []string
	for i := 0; i < len(s); {
		switch {
		case s[i] == ' ':
			i++
		case strings.HasPrefix(s[i:], "<->"):
			out = append(out, "<->")
			i += 3
		case strings.HasPrefix(s[i:], "->"):
			out = append(out, "->")
			i += 2
		default:
			out = append(out, s[i:i+1])
			i++
		}
	}
	return out
}

type parser struct {
	toks []string
	pos  int
}

func (p *parser) peek() string {
	if p.pos < len(p.toks) {
		return p.toks[p.pos]
	}
	return ""
}

// iff := imp { "<->" imp }
func (p *parser) iff() (*Formula, error) {
	f, err := p.imp()
	for err == nil && p.peek() == "<->" {
		p.pos++
		var g *Formula
		if g, err = p.imp(); err == nil {
			f = &Formula{Op: "<->", Left: f, Right: g}
		}
	}
	return f, err
}

// imp := or [ "->" imp ]
func (p *parser) imp() (*Formula, error) {
	f, err := p.or()
	if err == nil && p.peek() == "->" {
		p.pos++
		var g *Formula
		if g, err = p.imp(); err == nil {
			f = &Formula{Op: "->", Left: f, Right: g}
		}
	}
	return f, err
}

// or := and { "|" and }
func (p *parser) or() (*Formula, error) {
	f, err := p.and()
	for err == nil && p.peek() == "|" {
		p.pos++
		var g *Formula
		if g, err = p.and(); err == nil {
			f = &Formula{Op: "|", Left: f, Right: g}
		}
	}
	return f, err
}

// and := not { "&" not }
func (p *parser) and() (*Formula, error) {
	f, err := p.not()
	for err == nil && p.peek() == "&" {
		p.pos++
		var g *Formula
		if g, err = p.not(); err == nil {
			f = &Formula{Op: "&", Left: f, Right: g}
		}
	}
	return f, err
}

// not := "~" not | letter | "(" iff ")"
func (p *parser) not() (*Formula, error) {
	t := p.peek()
	switch {
	case t == "~":
		p.pos++
		f, err := p.not()
		if err != nil {
			return nil, err
		}
		return &Formula{Op: "~", Left: f}, nil
	case t == "(":
		p.pos++
		f, err := p.iff()
		if err != nil {
			return nil, err
		}
		if p.peek() != ")" {
			return nil, fmt.Errorf("missing )")
		}
		p.pos++
		return f, nil
	case len(t) == 1 && t[0] >= 'a' && t[0] <= 'z':
		p.pos++
		return &Formula{Op: "var", Name: t}, nil
	case t == "":
		return nil, fmt.Errorf("the formula ends too early")
	default:
		return nil, fmt.Errorf("unexpected %q", t)
	}
}
