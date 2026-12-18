package lambda

import (
	"fmt"
	"strings"
)

// CL is a term of combinatory logic: S, K, a variable, or an application.
type CL struct {
	Op   byte   // 'S', 'K', 'v' for a variable, '@' for an application
	Name string // the name of a variable
	F, A *CL    // the function and the argument of an application
}

// CS, CK, CV and CApp build combinatory terms; CApp(f, a, b) is (f a) b.
var (
	CS = &CL{Op: 'S'}
	CK = &CL{Op: 'K'}
)

func CV(name string) *CL { return &CL{Op: 'v', Name: name} }
func CApp(f *CL, args ...*CL) *CL {
	for _, a := range args {
		f = &CL{Op: '@', F: f, A: a}
	}
	return f
}

func (c *CL) occurs(x string) bool {
	switch c.Op {
	case 'v':
		return c.Name == x
	case '@':
		return c.F.occurs(x) || c.A.occurs(x)
	}
	return false
}

// region ski
// Bracket returns [x] c, a term with no x such that ([x] c) a reduces to
// c with a for x (thm:lcalc-bracket): [x] x = S K K, [x] c = K c when x
// does not occur in c, and [x] (c d) = S ([x] c) ([x] d).
func Bracket(x string, c *CL) *CL {
	switch {
	case c.Op == 'v' && c.Name == x:
		return CApp(CS, CK, CK)
	case !c.occurs(x):
		return CApp(CK, c)
	}
	return CApp(CS, Bracket(x, c.F), Bracket(x, c.A))
}

// ToCL translates a λ-term into a combinatory term, inside out: each
// abstraction becomes a bracket abstraction of its translated body.
func ToCL(t *Term) *CL { return toCL(t, 0) }

func toCL(t *Term, depth int) *CL {
	switch t.Kind {
	case KVar: // the bound variable of the λ at the level depth - 1 - I
		return CV(fmt.Sprintf("#%d", depth-1-t.I))
	case KFree:
		return CV(t.Name)
	case KLam:
		return Bracket(fmt.Sprintf("#%d", depth), toCL(t.F, depth+1))
	}
	return CApp(toCL(t.F, depth), toCL(t.A, depth))
}

// CStep contracts the leftmost outermost redex K a b -> a or
// S a b c -> a c (b c) of c, and reports false when there is none.
func CStep(c *CL) (*CL, bool) {
	var args []*CL // the spine c = h args[0] args[1] ...
	h := c
	for ; h.Op == '@'; h = h.F {
		args = append([]*CL{h.A}, args...)
	}
	switch {
	case h.Op == 'K' && len(args) >= 2:
		return CApp(args[0], args[2:]...), true
	case h.Op == 'S' && len(args) >= 3:
		x, y, z := args[0], args[1], args[2]
		return CApp(CApp(x, z, CApp(y, z)), args[3:]...), true
	}
	for i, a := range args {
		if b, ok := CStep(a); ok {
			args[i] = b
			return CApp(h, args...), true
		}
	}
	return c, false
}

// endregion ski

// CNormalize applies CStep until no redex is left or limit steps are
// done, and returns the term, the steps, and false when the limit ran out.
func CNormalize(c *CL, limit int) (*CL, int, bool) {
	for n := 0; n < limit; n++ {
		d, ok := CStep(c)
		if !ok {
			return c, n, true
		}
		c = d
	}
	_, more := CStep(c)
	return c, limit, !more
}

// Size is the number of S, K and variables in c.
func (c *CL) Size() int {
	if c.Op == '@' {
		return c.F.Size() + c.A.Size()
	}
	return 1
}

// String prints c with application to the left, as S (K x) (S K K).
func (c *CL) String() string {
	var b strings.Builder
	c.print(&b, false)
	return b.String()
}

func (c *CL) print(b *strings.Builder, arg bool) {
	switch c.Op {
	case 'v':
		b.WriteString(c.Name)
	case '@':
		if arg {
			b.WriteString("(")
		}
		c.F.print(b, false)
		b.WriteString(" ")
		c.A.print(b, true)
		if arg {
			b.WriteString(")")
		}
	default:
		b.WriteByte(c.Op)
	}
}

// ToLambda reads c as a λ-term, with S and K as the terms of Std.
func (c *CL) ToLambda() *Term {
	switch c.Op {
	case 'S':
		return Std["S"]
	case 'K':
		return Std["K"]
	case 'v':
		return Free(c.Name)
	}
	return App(c.F.ToLambda(), c.A.ToLambda())
}
