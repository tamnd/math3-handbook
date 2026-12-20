// Package lkern holds the programs of F7 Type Theory, Chapter 12: a reader
// of the text export format of Lean 4 (lean4export, format 3.1), the axiom
// closure of each declaration, printed in the form of #print axioms, and a
// checker for the fragment of an export with no inductive declarations,
// which hands each declaration to the kernel of examples/F7/cic.
package lkern

import (
	"fmt"
	"math/big"
	"strconv"
	"strings"
)

// Name is a hierarchical name of Lean, such as Classical.choice. Each part
// is a string or a number; a number part is kept with IsNum set.
type Name struct {
	Parts []Part
}

// Part is one component of a name.
type Part struct {
	S     string
	N     int
	IsNum bool
}

// String prints the parts of n joined by dots.
func (n Name) String() string {
	ss := make([]string, len(n.Parts))
	for i, p := range n.Parts {
		if p.IsNum {
			ss[i] = strconv.Itoa(p.N)
		} else {
			ss[i] = p.S
		}
	}
	return strings.Join(ss, ".")
}

// Cmp orders names as Lean's Name.cmp does: the prefixes are compared
// first, so a shorter name comes first, and at the same place a number
// comes before a string.
func Cmp(a, b Name) int {
	if len(a.Parts) != len(b.Parts) {
		if len(a.Parts) < len(b.Parts) {
			return -1
		}
		return 1
	}
	for i := range a.Parts {
		p, q := a.Parts[i], b.Parts[i]
		switch {
		case p.IsNum && !q.IsNum:
			return -1
		case !p.IsNum && q.IsNum:
			return 1
		case p.IsNum && p.N != q.N:
			if p.N < q.N {
				return -1
			}
			return 1
		case !p.IsNum && p.S != q.S:
			if p.S < q.S {
				return -1
			}
			return 1
		}
	}
	return 0
}

// Level is a universe level: zero, succ l, max l m, imax l m or a
// parameter u.
type Level struct {
	Op   string // "zero", "succ", "max", "imax" or "param"
	L, M *Level
	U    string
}

// Concrete gives the value of a level with no parameters.
func (l *Level) Concrete() (int, bool) {
	switch l.Op {
	case "zero":
		return 0, true
	case "succ":
		n, ok := l.L.Concrete()
		return n + 1, ok
	case "max", "imax":
		a, ok1 := l.L.Concrete()
		b, ok2 := l.M.Concrete()
		if l.Op == "imax" && b == 0 {
			return 0, ok1 && ok2
		}
		return max(a, b), ok1 && ok2
	}
	return 0, false
}

func (l *Level) String() string {
	if n, ok := l.Concrete(); ok {
		return strconv.Itoa(n)
	}
	switch l.Op {
	case "succ":
		return l.L.String() + "+1"
	case "max", "imax":
		return "(" + l.Op + " " + l.L.String() + " " + l.M.String() + ")"
	}
	return l.U
}

// Expr is a kernel expression of Lean 4. An export holds no free
// variables and no metavariables, and it drops metadata unless asked, so
// the reader builds the nine kinds below.
type Expr interface{ isExpr() }

// BVar is a bound variable, by its de Bruijn index.
type BVar struct{ I int }

// Sort is Sort l.
type Sort struct{ L *Level }

// Const is a constant with its universe levels.
type Const struct {
	Name Name
	Us   []*Level
}

// App applies F to A.
type App struct{ F, A Expr }

// Lam is fun (x : Ty) => Body, and Pi is (x : Ty) → Body; the variable
// is BVar 0 in Body.
type Lam struct {
	X        string
	Ty, Body Expr
	Info     string
}

// Pi is the dependent function type, forallE in Lean.
type Pi struct {
	X        string
	Ty, Body Expr
	Info     string
}

// Let is let x : Ty := Val; Body, letE in Lean.
type Let struct {
	X             string
	Ty, Val, Body Expr
}

// NatLit and StrLit are the two kinds of literal.
type NatLit struct{ N *big.Int }

// StrLit is a string literal.
type StrLit struct{ S string }

// Proj is the projection with index Idx of a term E of the structure
// Struct.
type Proj struct {
	Struct Name
	Idx    int
	E      Expr
}

func (*BVar) isExpr()   {}
func (*Sort) isExpr()   {}
func (*Const) isExpr()  {}
func (*App) isExpr()    {}
func (*Lam) isExpr()    {}
func (*Pi) isExpr()     {}
func (*Let) isExpr()    {}
func (*NatLit) isExpr() {}
func (*StrLit) isExpr() {}
func (*Proj) isExpr()   {}

// Consts calls f on the name of each constant in e, in the order in which
// they occur, and once for each occurrence.
func Consts(e Expr, f func(Name)) {
	switch e := e.(type) {
	case *Const:
		f(e.Name)
	case *App:
		Consts(e.F, f)
		Consts(e.A, f)
	case *Lam:
		Consts(e.Ty, f)
		Consts(e.Body, f)
	case *Pi:
		Consts(e.Ty, f)
		Consts(e.Body, f)
	case *Let:
		Consts(e.Ty, f)
		Consts(e.Val, f)
		Consts(e.Body, f)
	case *Proj:
		Consts(e.E, f)
	}
}

// Tree prints e as a tree of constructors, one node a line, in the form
// of Figure fig:lkern-expr.
func Tree(e Expr) string {
	var b strings.Builder
	var walk func(e Expr, d int)
	line := func(d int, s string) { fmt.Fprintf(&b, "%s%s\n", strings.Repeat("  ", d), s) }
	walk = func(e Expr, d int) {
		switch e := e.(type) {
		case *BVar:
			line(d, fmt.Sprintf("bvar %d", e.I))
		case *Sort:
			line(d, "sort "+e.L.String())
		case *Const:
			us := make([]string, len(e.Us))
			for i, u := range e.Us {
				us[i] = u.String()
			}
			line(d, "const "+e.Name.String()+" ["+strings.Join(us, ", ")+"]")
		case *App:
			line(d, "app")
			walk(e.F, d+1)
			walk(e.A, d+1)
		case *Lam:
			line(d, "lam "+e.X)
			walk(e.Ty, d+1)
			walk(e.Body, d+1)
		case *Pi:
			line(d, "forallE "+e.X)
			walk(e.Ty, d+1)
			walk(e.Body, d+1)
		case *Let:
			line(d, "letE "+e.X)
			walk(e.Ty, d+1)
			walk(e.Val, d+1)
			walk(e.Body, d+1)
		case *NatLit:
			line(d, "lit "+e.N.String())
		case *StrLit:
			line(d, "lit "+strconv.Quote(e.S))
		case *Proj:
			line(d, fmt.Sprintf("proj %s %d", e.Struct, e.Idx))
			walk(e.E, d+1)
		}
	}
	walk(e, 0)
	return b.String()
}
