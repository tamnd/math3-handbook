package mu

import (
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

// Terms for the tests and the figures.
var (
	Add   = Named("add", Rec(Proj(1, 1), Comp(Succ(), Proj(3, 3))))
	Mult  = Named("mult", Rec(Zero(), Comp(Add, Proj(3, 1), Proj(3, 3))))
	pred2 = Rec(Zero(), Proj(3, 2)) // pred2(z, y) = y - 1 for y > 0
	Pred  = Named("pred", Comp(pred2, Proj(1, 1), Proj(1, 1)))
	Monus = Named("monus", Rec(Proj(1, 1), Comp(Pred, Proj(3, 3))))
	// Sq(x, y) = (x + 1) - (y + 1)^2, zero exactly when (y + 1)^2 > x.
	Sq = Named("sq", Comp(Monus, Comp(Succ(), Proj(2, 1)),
		Comp(Mult, Comp(Succ(), Proj(2, 2)), Comp(Succ(), Proj(2, 2)))))
	Isqrt = Named("isqrt", Mu(Sq))
	// Never(x, y) = x + 1 is never 0, so Mu(Never) is defined nowhere.
	Never = Named("never", Comp(Succ(), Proj(2, 1)))
)

func TestEval(t *testing.T) {
	for x := 0; x <= 6; x++ {
		for y := 0; y <= 6; y++ {
			if v, ok := Add.Value(1e6, x, y); !ok || v != x+y {
				t.Errorf("add(%d, %d) = %d, %v", x, y, v, ok)
			}
			if v, ok := Mult.Value(1e6, x, y); !ok || v != x*y {
				t.Errorf("mult(%d, %d) = %d, %v", x, y, v, ok)
			}
			if v, ok := Monus.Value(1e6, x, y); !ok || v != max(x-y, 0) {
				t.Errorf("monus(%d, %d) = %d, %v", x, y, v, ok)
			}
		}
	}
	for x := 0; x <= 30; x++ {
		v, ok := Isqrt.Value(1e7, x)
		if !ok || v*v > x || (v+1)*(v+1) <= x {
			t.Errorf("isqrt(%d) = %d, %v", x, v, ok)
		}
	}
	// The budget of the text: 604 calls give isqrt(10) = 3, and 603 do not.
	if v, ok := Isqrt.Value(604, 10); !ok || v != 3 {
		t.Errorf("isqrt(10) with 604 calls: %d, %v", v, ok)
	}
	if _, ok := Isqrt.Value(603, 10); ok {
		t.Error("isqrt(10) with 603 calls is defined")
	}
	if _, ok := Mu(Never).Value(1e5, 3); ok {
		t.Error("mu never is defined")
	}
}

func TestCompile(t *testing.T) {
	for _, f := range []*Term{Add, Mult, Pred, Monus} {
		p := Compile(f)
		for x := 0; x <= 4; x++ {
			for y := 0; y <= 4; y++ {
				in := []int{x, y}
				if f.Arity() == 1 {
					in = in[:1]
				}
				want, _ := f.Value(1e6, in...)
				r := regm.Run(p, 1e7, in...)
				if !r.Halted || r.Out != want {
					t.Errorf("%v%v: program %d, %v; term %d", f, in, r.Out, r.Halted, want)
				}
			}
		}
	}
	p := Compile(Isqrt)
	for x := 0; x <= 10; x++ {
		want, _ := Isqrt.Value(1e7, x)
		if r := regm.Run(p, 1e8, x); !r.Halted || r.Out != want {
			t.Errorf("isqrt(%d): program %d, %v; term %d", x, r.Out, r.Halted, want)
		}
	}
	if r := regm.Run(Compile(Mu(Never)), 1e5, 3); r.Halted {
		t.Error("the program of mu never halts")
	}
}

func TestKleene(t *testing.T) {
	e := ProgramCode(regm.Add)
	// The codes grow with the square at each configuration, so the runs
	// are short: x + y <= 2, at most 9 configurations.
	for x := 0; x <= 2; x++ {
		for y := 0; x+y <= 2; y++ {
			s, ok := History(e, 1000, x, y)
			t.Logf("add(%d, %d): %d configurations, s has %d digits", x, y, len(SeqDecode(s)), len(s.String()))
			if !ok || !T(e, []int{x, y}, s) || U(s) != x+y {
				t.Errorf("T, U on add(%d, %d)", x, y)
			}
			// The other numbers near s are not codes of the computation.
			for d := int64(-3); d <= 3; d++ {
				if d != 0 && T(e, []int{x, y}, new(big.Int).Add(s, big.NewInt(d))) {
					t.Errorf("T holds at s%+d for add(%d, %d)", d, x, y)
				}
			}
		}
	}
}

func TestSizes(t *testing.T) {
	type row struct {
		f  *Term
		in []int
	}
	for _, r := range []row{{Add, []int{3, 2}}, {Mult, []int{3, 2}}, {Pred, []int{3}}, {Monus, []int{3, 2}}, {Isqrt, []int{10}}} {
		p := Compile(r.f)
		res := regm.Run(p, 1e8, r.in...)
		b := 1 << 30
		v, _ := r.f.Eval(&b, r.in...)
		t.Logf("%s%v = %d (run %d): %d lines, %d instructions, registers 0..%d, %d steps, %d calls",
			r.f, r.in, v, res.Out, len(Macro(r.f)), len(p), p.MaxReg(), res.Steps, 1<<30-b)
	}
	// The least budgets (calls) for isqrt(10) and isqrt(20) (exr:murec-compute).
	for _, x := range []int{10, 20} {
		b := 1 << 30
		Isqrt.Eval(&b, x)
		need := 1<<30 - b
		if _, ok := Isqrt.Value(need, x); !ok {
			t.Errorf("isqrt(%d) with %d calls is undefined", x, need)
		}
		if _, ok := Isqrt.Value(need-1, x); ok {
			t.Errorf("isqrt(%d) with %d calls is defined", x, need-1)
		}
		t.Logf("isqrt(%d): least budget %d", x, need)
	}
	// The blocks of the program of mult (fig:murec-compile).
	m := Macro(Mult)
	for j := range m {
		a, b := len(regm.ExpandK(m[:j], 2))+1, len(regm.ExpandK(m[:j+1], 2))
		t.Logf("line %d %v: instructions %d..%d", j+1, m[j], a, b)
	}
	e := ProgramCode(regm.Add)
	s, _ := History(e, 1000, 1, 0)
	t.Logf("e has %d digits, s on (1, 0) has %d digits", len(e.String()), len(s.String()))
	for _, z := range SeqDecode(s) {
		c, _ := ConfigOf(z)
		t.Logf("%v %v", c, z)
	}
	t.Logf("s = %s...%s", s.String()[:12], s.String()[len(s.String())-12:])
}

// TestExpandK checks the example of exr:murec-compile-registers: the macro
// program copy(2, 0), halt for proj^3_2, expanded with the fresh registers
// after R_2 only, puts the third argument into z and goes wrong.
func TestExpandK(t *testing.T) {
	m := Macro(Proj(3, 2))
	bad := regm.Run(regm.Expand(m), 1e4, 5, 7, 9)
	good := regm.Run(regm.ExpandK(m, 3), 1e4, 5, 7, 9)
	t.Logf("Expand: %d after %d steps; ExpandK: %d after %d steps", bad.Out, bad.Steps, good.Out, good.Steps)
	if good.Out != 7 || bad.Out == 7 {
		t.Errorf("Expand %d, ExpandK %d", bad.Out, good.Out)
	}
}
