package prec

import (
	"fmt"
	"testing"
)

func fact(n int) int {
	f := 1
	for i := 2; i <= n; i++ {
		f *= i
	}
	return f
}

func pow(x, y int) int {
	p := 1
	for range y {
		p *= x
	}
	return p
}

// TestArithmetic checks the terms of prop:prec-arithmetic against Go.
func TestArithmetic(t *testing.T) {
	for x := 0; x <= 6; x++ {
		for y := 0; y <= 6; y++ {
			if got := Add.Value(x, y); got != x+y {
				t.Fatalf("add(%d, %d) = %d", x, y, got)
			}
			if got := Mult.Value(x, y); got != x*y {
				t.Fatalf("mult(%d, %d) = %d", x, y, got)
			}
			if got := Pow.Value(x, y); got != pow(x, y) {
				t.Fatalf("pow(%d, %d) = %d", x, y, got)
			}
			if got := Monus.Value(x, y); got != max(x-y, 0) {
				t.Fatalf("monus(%d, %d) = %d", x, y, got)
			}
		}
		if got := Pred.Value(x); got != max(x-1, 0) {
			t.Fatalf("pred(%d) = %d", x, got)
		}
		if got := Fact.Value(x); got != fact(x) {
			t.Fatalf("fact(%d) = %d", x, got)
		}
	}
	for _, f := range []*Term{Add, Mult, Pow, Pred, Monus, Fact} {
		if f.Arity() < 1 {
			t.Fatalf("%s is not well formed", f)
		}
	}
	// The codes of small terms decode back; the codes of Add and the others
	// are too large for an int.
	for _, f := range []*Term{Zero(), Succ(), Proj(1, 1), Proj(3, 2), Comp(Succ(), Succ()), Comp(Succ(), Zero())} {
		if g := Decode(f.Code()); g == nil || g.String() != f.String() {
			t.Fatalf("%s does not decode", f)
		}
	}
}

// TestCalls checks the number of calls of alg:prec-eval stated in the text:
// add(x, y) takes 3y + 2 calls, and mult(3, 4) the number logged.
func TestCalls(t *testing.T) {
	for x := 0; x <= 5; x++ {
		for y := 0; y <= 5; y++ {
			var c int
			Add.Eval(&c, x, y)
			if c != 3*y+2 {
				t.Fatalf("add(%d, %d): %d calls", x, y, c)
			}
		}
	}
	for x := 0; x <= 5; x++ {
		for y := 0; y <= 5; y++ {
			var c int
			if v := Mult.Eval(&c, x, y); v != x*y || c != 2+y*(3*x+5) {
				t.Fatalf("mult(%d, %d) = %d with %d calls", x, y, v, c)
			}
		}
	}
	for _, xy := range [][2]int{{3, 4}, {2, 3}} {
		var c int
		v := Mult.Eval(&c, xy[0], xy[1])
		t.Logf("mult(%d, %d) = %d with %d calls", xy[0], xy[1], v, c)
	}
	var c int
	if v := Fact.Eval(&c, 4); v != 24 || c != 178 {
		t.Fatalf("fact(4) = %d with %d calls", v, c)
	}
}

// TestLoop checks the LOOP programs and their depths.
func TestLoop(t *testing.T) {
	for x := 0; x <= 7; x++ {
		for y := 0; y <= 7; y++ {
			if v, _ := Compute(AddL, x, y); v != x+y {
				t.Fatalf("AddL(%d, %d) = %d", x, y, v)
			}
			if v, _ := Compute(MultL, x, y); v != x*y {
				t.Fatalf("MultL(%d, %d) = %d", x, y, v)
			}
		}
		if v, _ := Compute(Pow2L, x); v != 1<<x {
			t.Fatalf("Pow2L(%d) = %d", x, v)
		}
		if v, _ := Compute(FactL, x); v != fact(x) {
			t.Fatalf("FactL(%d) = %d", x, v)
		}
	}
	if Depth(AddL) != 1 || Depth(MultL) != 2 || Depth(Pow2L) != 2 || Depth(FactL) != 3 {
		t.Fatal("depths")
	}
	_, s := Compute(FactL, 4)
	t.Logf("FactL(4): %d steps\n%s", s, WriteLoop(FactL))
}

// TestAckermann checks the closed forms of the rows m <= 3, the stack
// program against the recursion, and its step counts.
func TestAckermann(t *testing.T) {
	for m := 0; m <= 3; m++ {
		for n := 0; n <= 6; n++ {
			a := Ack(m, n)
			if a != AckRow(m, n) {
				t.Fatalf("A(%d, %d) = %d, row gives %d", m, n, a, AckRow(m, n))
			}
			v, s, _ := AckStack(m, n, nil)
			if v != a || s != AckSteps(m, n) {
				t.Fatalf("stack on (%d, %d): %d in %d steps, want %d in %d", m, n, v, s, a, AckSteps(m, n))
			}
		}
	}
	if Ack(4, 0) != 13 {
		t.Fatal("A(4, 0)")
	}
	t.Logf("A(4, 1) = 65533 in %d steps of the stack program", AckSteps(4, 1))
	if testing.Short() {
		return
	}
	if v, s, h := AckStack(4, 1, nil); v != 65533 || s != AckSteps(4, 1) {
		t.Fatalf("A(4, 1) = %d in %d steps", v, s)
	} else {
		t.Logf("stack height %d", h)
	}
}

// TestStackTrace prints the stack of the run on (2, 1), as in
// fig:prec-ackermann-stack.
func TestStackTrace(t *testing.T) {
	var lines []string
	v, s, h := AckStack(2, 1, func(st []int) { lines = append(lines, StackString(st)) })
	if v != 5 {
		t.Fatalf("A(2, 1) = %d", v)
	}
	t.Logf("A(2, 1) = %d in %d steps, height %d: %v", v, s, h, lines)
	for m := 0; m <= 3; m++ {
		row := ""
		for n := 0; n <= 5; n++ {
			_, s, h := AckStack(m, n, nil)
			row += fmt.Sprintf(" (%d: %d, %d, %d)", n, AckRow(m, n), s, h)
		}
		t.Logf("m = %d:%s", m, row)
	}
}

// TestDiagonal lists the first terms of arity 1 and checks that the
// diagonal differs from each of them.
func TestDiagonal(t *testing.T) {
	ts, cs := Unary(7)
	for e, f := range ts {
		d := Diagonal(e)
		if d == f.Value(e) {
			t.Fatalf("diagonal agrees with f_%d", e)
		}
		t.Logf("f_%d = %s, code %d, values %d %d %d %d, d(%d) = %d", e, f, cs[e],
			f.Value(0), f.Value(1), f.Value(2), f.Value(3), e, d)
	}
}

// TestDominate checks fig:prec-domination, n! < A(3, n) exactly for n <= 5,
// and the step 2t < A(2, t) of the proof of thm:prec-ackermann-dominates.
func TestDominate(t *testing.T) {
	for n := 0; n <= 6; n++ {
		if fact(n) >= AckRow(3, n) && n < 6 {
			t.Fatalf("n! >= A(3, n) at %d", n)
		}
	}
	if fact(6) < AckRow(3, 6) {
		t.Fatal("6! < A(3, 6)")
	}
	for x := 0; x <= 5; x++ {
		for y := 0; y <= 5; y++ {
			if x+y+x+y >= AckRow(2, x+y) {
				t.Fatalf("add at %d, %d", x, y)
			}
		}
	}
}
