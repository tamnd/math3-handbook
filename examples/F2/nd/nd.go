// Package nd gives the natural deduction of F2, Chapter 3: derivations as trees, a text format for them, the checker
// of Algorithm alg:pnd-check, Hilbert derivations, and the translation of Algorithm alg:pnd-hilbert-to-nd. Chapter 6
// adds the rules for the quantifiers.
package nd

import (
	"fmt"
	"strconv"
	"strings"
	"unicode"

	"github.com/tamnd/math3-handbook/examples/F2/formula"
)

// A Derivation is a node of a derivation tree: the rule of its last step, the labels of the assumptions that the
// rule discharges (for hyp, the label of the assumption itself), the conclusion, and the derivations of the premises.
type Derivation struct {
	Rule   string
	Labels []int
	Concl  *formula.Formula
	Sub    []*Derivation
}

// The rules, with the number of premises and of labels of each.
var arity = map[string][2]int{
	"hyp": {0, 1}, "andI": {2, 0}, "andE1": {1, 0}, "andE2": {1, 0}, "impI": {1, 1}, "impE": {2, 0},
	"orI1": {1, 0}, "orI2": {1, 0}, "orE": {3, 2}, "botE": {1, 0}, "raa": {1, 1},
}

// Norm reads ¬φ as φ → ⊥ and φ ↔ ψ as (φ → ψ) ∧ (ψ → φ), as Section 3.4 does, everywhere in a formula.
func Norm(f *formula.Formula) *formula.Formula {
	switch f.Kind {
	case formula.Var, formula.Bot:
		return f
	case formula.Not:
		return formula.Impl(Norm(f.A), formula.Falsum())
	case formula.Iff:
		a, b := Norm(f.A), Norm(f.B)
		return formula.Conj(formula.Impl(a, b), formula.Impl(b, a))
	}
	return formula.Binary(f.Kind, Norm(f.A), Norm(f.B))
}

// Same reports whether two formulas are equal after Norm.
func Same(f, g *formula.Formula) bool { return formula.Equal(Norm(f), Norm(g)) }

// Size is the number of nodes of the derivation tree.
func (d *Derivation) Size() int {
	n := 1
	for _, s := range d.Sub {
		n += s.Size()
	}
	return n
}

// String writes a derivation in the text format that Parse reads: (rule labels {conclusion} premises).
func (d *Derivation) String() string {
	var b strings.Builder
	b.WriteString("(" + d.Rule)
	for _, l := range d.Labels {
		b.WriteString(" " + strconv.Itoa(l))
	}
	b.WriteString(" {" + d.Concl.String() + "}")
	for _, s := range d.Sub {
		b.WriteString(" " + s.String())
	}
	return b.String() + ")"
}

// Parse reads a derivation in the text format, as
//
//	(impI 1 {p → (q → p)} (impI 2 {q → p} (hyp 1 {p})))
//
// A node is a rule name, its labels, its conclusion in braces, and the derivations of its premises.
func Parse(s string) (*Derivation, error) {
	r, err := parseRaw(s, arity)
	if err != nil {
		return nil, err
	}
	var conv func(r *raw) (*Derivation, error)
	conv = func(r *raw) (*Derivation, error) {
		f, err := formula.Parse(r.concl)
		if err != nil {
			return nil, err
		}
		d := &Derivation{Rule: r.rule, Labels: r.labels, Concl: f}
		for _, x := range r.sub {
			s, err := conv(x)
			if err != nil {
				return nil, err
			}
			d.Sub = append(d.Sub, s)
		}
		return d, nil
	}
	return conv(r)
}

// A raw node is a node of the text format with its conclusion still as text. Parse and ParseFO read the formulas of
// a raw tree, each with its own parser.
type raw struct {
	rule   string
	labels []int
	concl  string
	sub    []*raw
}

// parseRaw reads the text format, with the rules of the map ar and the number of premises and labels of each.
func parseRaw(s string, ar map[string][2]int) (*raw, error) {
	toks, err := tokens(s)
	if err != nil {
		return nil, err
	}
	pos := 0
	var node func() (*raw, error)
	node = func() (*raw, error) {
		if pos >= len(toks) || toks[pos] != "(" {
			return nil, fmt.Errorf("nd: ( expected at token %d", pos+1)
		}
		pos++
		if pos >= len(toks) {
			return nil, fmt.Errorf("nd: the text ends inside a node")
		}
		d := &raw{rule: toks[pos]}
		n, ok := ar[d.rule]
		if !ok {
			return nil, fmt.Errorf("nd: there is no rule %q", d.rule)
		}
		pos++
		for pos < len(toks) && toks[pos] != "(" && !strings.HasPrefix(toks[pos], "{") && toks[pos] != ")" {
			l, err := strconv.Atoi(toks[pos])
			if err != nil {
				return nil, fmt.Errorf("nd: %q is not a label", toks[pos])
			}
			d.labels = append(d.labels, l)
			pos++
		}
		if pos >= len(toks) || !strings.HasPrefix(toks[pos], "{") {
			return nil, fmt.Errorf("nd: the rule %s has no conclusion in braces", d.rule)
		}
		d.concl = strings.TrimSuffix(strings.TrimPrefix(toks[pos], "{"), "}")
		pos++
		for pos < len(toks) && toks[pos] == "(" {
			s, err := node()
			if err != nil {
				return nil, err
			}
			d.sub = append(d.sub, s)
		}
		if pos >= len(toks) || toks[pos] != ")" {
			return nil, fmt.Errorf("nd: ) expected after the rule %s", d.rule)
		}
		pos++
		if len(d.sub) != n[0] || len(d.labels) != n[1] {
			return nil, fmt.Errorf("nd: the rule %s needs %d premises and %d labels", d.rule, n[0], n[1])
		}
		return d, nil
	}
	d, err := node()
	if err != nil {
		return nil, err
	}
	if pos != len(toks) {
		return nil, fmt.Errorf("nd: text is left after the derivation")
	}
	return d, nil
}

// tokens cuts the text into (, ), words and formulas in braces.
func tokens(s string) ([]string, error) {
	var out []string
	rs := []rune(s)
	for i := 0; i < len(rs); {
		switch r := rs[i]; {
		case unicode.IsSpace(r):
			i++
		case r == '(' || r == ')':
			out = append(out, string(r))
			i++
		case r == '{':
			j := i
			for j < len(rs) && rs[j] != '}' {
				j++
			}
			if j == len(rs) {
				return nil, fmt.Errorf("nd: a formula has no closing brace")
			}
			out = append(out, string(rs[i:j+1]))
			i = j + 1
		default:
			j := i
			for j < len(rs) && !unicode.IsSpace(rs[j]) && !strings.ContainsRune("(){", rs[j]) {
				j++
			}
			out = append(out, string(rs[i:j]))
			i = j
		}
	}
	return out, nil
}
