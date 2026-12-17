package regm

import (
	"fmt"
	"math/rand"
	"os"
	"slices"
	"testing"
)

// The trace of Add on 3 and 2, as in the table of the text (fig:rgm-opening).
func ExampleWriteTrace() {
	WriteTrace(os.Stdout, Trace(Add, 100, 3, 2), 2)
	// Output:
	//    t    l   R0   R1   R2
	//    0    1    0    3    2
	//    1    2    0    2    2
	//    2    3    1    2    2
	//    3    1    1    2    2
	//    4    2    1    1    2
	//    5    3    2    1    2
	//    6    1    2    1    2
	//    7    2    2    0    2
	//    8    3    3    0    2
	//    9    1    3    0    2
	//   10    4    3    0    2
	//   11    5    3    0    1
	//   12    6    4    0    1
	//   13    4    4    0    1
	//   14    5    4    0    0
	//   15    6    5    0    0
	//   16    4    5    0    0
	//   17    7    5    0    0
}

// PingPong on 1 comes back to its first configuration after 8 steps
// (fig:rgm-never-halts).
func ExampleCycle() {
	WriteTrace(os.Stdout, Trace(PingPong, 8, 1), 2)
	s, q, ok := Cycle(PingPong, 100, 1)
	fmt.Println(s, q, ok)
	// Output:
	//    t    l   R0   R1   R2
	//    0    1    0    1    0
	//    1    2    0    0    0
	//    2    3    0    0    1
	//    3    1    0    0    1
	//    4    4    0    0    1
	//    5    5    0    0    0
	//    6    6    0    1    0
	//    7    4    0    1    0
	//    8    1    0    1    0
	// 0 8 true
}

// The runs whose steps and values the text states.
func TestStatedRuns(t *testing.T) {
	for _, c := range []struct {
		name         string
		p            Program
		in           []int
		steps, value int
	}{
		{"Add", Add, []int{3, 2}, 17, 5},
		{"Mult", Mult, []int{3, 4}, 94, 12},
		{"Monus", Monus, []int{5, 2}, 17, 3},
		{"Div", Div, []int{17, 5}, 124, 3},
		{"Rem", Rem, []int{17, 5}, 138, 2},
		{"UnpairFst", UnpairFst, []int{7}, 47, 2},
		{"UnpairSnd", UnpairSnd, []int{7}, 56, 1},
		{"Max", Max, []int{2, 5}, 19, 5},
		{"IsEven", IsEven, []int{5}, 19, 0},
	} {
		r := Run(c.p, 1_000_000, c.in...)
		if !r.Halted || r.Steps != c.steps || r.Out != c.value {
			t.Errorf("%s%v: halted %v, %d steps, value %d; want %d steps, value %d",
				c.name, c.in, r.Halted, r.Steps, r.Out, c.steps, c.value)
		}
	}
	tr := Trace(Div, 1000, 17, 5)
	if len(tr) != 125 || tr[124].String() != "(9; 3, 0, 2, 2, 0)" {
		t.Errorf("Div on 17, 5: %d configurations, last %v", len(tr), tr[len(tr)-1])
	}
}

// The programs compute what the text says, and Add and Mult take the stated
// numbers of steps (prop:rgm-add, prop:rgm-mult, prop:rgm-div).
func TestPrograms(t *testing.T) {
	const lim = 1_000_000
	for x := 0; x <= 12; x++ {
		for y := 0; y <= 12; y++ {
			check := func(name string, p Program, steps, want int) {
				t.Helper()
				r := Run(p, lim, x, y)
				if !r.Halted || r.Out != want || (steps >= 0 && r.Steps != steps) {
					t.Errorf("%s(%d, %d) = %d in %d steps, want %d in %d", name, x, y, r.Out, r.Steps, want, steps)
				}
			}
			check("Add", Add, 3*x+3*y+2, x+y)
			check("Mult", Mult, x*(7*y+3)+1, x*y)
			check("Monus", Monus, -1, max(x-y, 0))
			check("Max", Max, -1, max(x, y))
			if y > 0 {
				check("Div", Div, -1, x/y)
				check("Rem", Rem, -1, x%y)
				if r := Run(Div, lim, x, y); r.Final.Reg(3) != x%y {
					t.Errorf("Div(%d, %d) leaves %d in R3", x, y, r.Final.Reg(3))
				}
			}
		}
		even := 0
		if x%2 == 0 {
			even = 1
		}
		if v, err := Compute(IsEven, 1000, x); err != nil || v != even {
			t.Errorf("IsEven(%d) = %d, %v", x, v, err)
		}
		if v, err := Compute(Double, 1000, x); err != nil || v != 2*x {
			t.Errorf("Double(%d) = %d, %v", x, v, err)
		}
		if r := Run(HaltsIfEven, 1000, x); r.Halted != (x%2 == 0) {
			t.Errorf("HaltsIfEven(%d) halted = %v", x, r.Halted)
		}
		m, n := Unpair(x)
		if v, _ := Compute(UnpairFst, 10_000, x); v != m {
			t.Errorf("UnpairFst(%d) = %d, want %d", x, v, m)
		}
		if v, _ := Compute(UnpairSnd, 10_000, x); v != n {
			t.Errorf("UnpairSnd(%d) = %d, want %d", x, v, n)
		}
	}
}

// Runs that never halt: Loop and PingPong repeat a configuration, and Div
// with y = 0 does not halt but never repeats, since R0 grows.
func TestNeverHalts(t *testing.T) {
	for x := 0; x < 5; x++ {
		if s, q, ok := Cycle(Loop, 100, x); !ok || s != 0 || q != 1 {
			t.Errorf("Loop on %d: %d %d %v", x, s, q, ok)
		}
	}
	if s, q, ok := Cycle(PingPong, 100, 1); !ok || s != 0 || q != 8 {
		t.Errorf("PingPong on 1: %d %d %v", s, q, ok)
	}
	r := Run(Div, 3000, 3, 0)
	if r.Halted || r.Final.Reg(0) < 500 {
		t.Errorf("Div on 3, 0: %+v", r)
	}
	if _, _, ok := Cycle(Div, 3000, 3, 0); ok {
		t.Error("Div on 3, 0 repeats a configuration")
	}
	if _, err := Compute(Loop, 50); err != ErrLimit {
		t.Errorf("Compute(Loop) error %v", err)
	}
}

// The text of a program parses back to the same program.
func TestParse(t *testing.T) {
	for _, p := range []Program{Add, Mult, Monus, Div, Rem, Loop, PingPong, UnpairFst, UnpairSnd, Max, IsEven} {
		q, err := Parse(p.String())
		if err != nil || !slices.Equal(p, q) {
			t.Errorf("Parse(%q) = %v, %v", p.String(), q, err)
		}
	}
	for _, bad := range []string{"1 inc(1, 2)", "2 halt", "1 jump(3)", "1 dec(1)"} {
		if _, err := Parse(bad); err == nil {
			t.Errorf("Parse(%q) gave no error", bad)
		}
	}
}

// Expand agrees with the meaning of the macro lines (prop:rgm-macro), and the
// copy block takes 2y + 7x + 3 steps.
func TestExpand(t *testing.T) {
	cp := Expand(MacroProgram{CopyL(1, 2)})
	if len(cp) != 9 {
		t.Fatalf("copy(1, 2) expands to %d instructions", len(cp))
	}
	for x := 0; x <= 8; x++ {
		for y := 0; y <= 8; y++ {
			r := Run(cp, 1000, x, y)
			if !r.Halted || r.Steps != 2*y+7*x+3 || r.Final.Reg(1) != x || r.Final.Reg(2) != x {
				t.Errorf("copy on %d, %d: %+v", x, y, r)
			}
		}
	}
	pm := Expand(PairMacro)
	if len(pm) != 96 {
		t.Errorf("PairMacro expands to %d instructions, want 96", len(pm))
	}
	for _, c := range []struct{ m, n, v, steps int }{{3, 4, 32, 4389}, {2, 3, 18, 2014}, {1, 15, 151, -1}} {
		r := Run(pm, 10_000_000, c.m, c.n)
		if !r.Halted || r.Out != c.v || (c.steps >= 0 && r.Steps != c.steps) {
			t.Errorf("pair(%d, %d) = %d in %d steps", c.m, c.n, r.Out, r.Steps)
		}
	}
	if n := len(Expand(IsPrimeMacro)); n != 73 {
		t.Errorf("IsPrimeMacro expands to %d instructions, want 73", n)
	}
	np := NthPrimeMacro()
	if n := len(Expand(np)); n != 131 {
		t.Errorf("NthPrimeMacro expands to %d instructions, want 131", n)
	}
	rng := rand.New(rand.NewSource(1))
	for _, c := range []struct {
		name string
		m    MacroProgram
		k    int
		want func(a []int) int
	}{
		{"pair", PairMacro, 2, func(a []int) int { return Pair(a[0], a[1]) }},
		{"lh", LhMacro, 1, func(a []int) int { return Lh(a[0]) }},
		{"entry", EntryMacro, 2, func(a []int) int { return Entry(a[0], a[1]) }},
		{"isprime", IsPrimeMacro, 1, func(a []int) int {
			if IsPrime(a[0]) {
				return 1
			}
			return 0
		}},
		{"nthprime", np, 1, func(a []int) int {
			if a[0] == 0 {
				return 0
			}
			return Primes(a[0])[a[0]-1]
		}},
	} {
		p := Expand(c.m)
		for i := 0; i < 25; i++ {
			a := make([]int, c.k)
			for j := range a {
				a[j] = rng.Intn(9)
			}
			if c.name == "nthprime" {
				a[0] = i % 6
			}
			mc, ok := RunMacro(c.m, 10_000_000, a...)
			r := Run(p, 50_000_000, a...)
			if !ok || !r.Halted || r.Out != mc.Reg(0) || r.Out != c.want(a) {
				t.Errorf("%s%v: macro %d (%v), expanded %d (%v), want %d",
					c.name, a, mc.Reg(0), ok, r.Out, r.Halted, c.want(a))
			}
		}
	}
}

// The codes of the text (thm:rgm-pairing-computable, thm:rgm-sequence-coding,
// prop:rgm-strings) and the numbering of programs.
func TestCodes(t *testing.T) {
	want := [][2]int{{0, 0}, {1, 0}, {0, 1}, {2, 0}, {1, 1}, {0, 2}, {3, 0}, {2, 1}, {1, 2}, {0, 3}, {4, 0}, {3, 1}}
	for z, w := range want {
		if m, n := Unpair(z); m != w[0] || n != w[1] {
			t.Errorf("Unpair(%d) = %d, %d", z, m, n)
		}
	}
	m, n := 0, 0
	for z := 0; z < 2000; z++ {
		if Pair(m, n) != z {
			t.Fatalf("the walk reaches (%d, %d) at %d", m, n, z)
		}
		if a, b := Unpair(z); a != m || b != n {
			t.Fatalf("Unpair(%d) = %d, %d", z, a, b)
		}
		m, n = NextPair(m, n)
		if got := SeqCode(SeqDecode(z)...); got != z {
			t.Fatalf("SeqCode(SeqDecode(%d)) = %d", z, got)
		}
		if InstrCode(InstrOf(z)) != z {
			t.Fatalf("InstrCode(InstrOf(%d)) = %d", z, InstrCode(InstrOf(z)))
		}
		if ProgramCode(ProgramOf(z)) != z {
			t.Fatalf("ProgramCode(ProgramOf(%d)) = %d", z, ProgramCode(ProgramOf(z)))
		}
		for _, b := range []int{1, 2, 3, 10} {
			if b == 1 && z > 100 {
				continue // in base 1 the string of z has z letters
			}
			if StrCode(b, StrDecode(b, z)) != z {
				t.Fatalf("StrCode(%d, StrDecode(%d, %d))", b, b, z)
			}
		}
	}
	if Pair(3, 4) != 32 || Pair(2, 3) != 18 || Pair(1, 15) != 151 || Pair(3, 5) != 41 {
		t.Error("pi(3, 4), pi(2, 3), pi(1, 15) or pi(3, 5)")
	}
	if SeqCode(1, 0, 2) != 152 || PrimeCode(1, 0, 2) != 1500 || !slices.Equal(SeqDecode(152), []int{1, 0, 2}) {
		t.Error("the codes of (1, 0, 2)")
	}
	if a, err := PrimeDecode(1500); err != nil || !slices.Equal(a, []int{1, 0, 2}) {
		t.Errorf("PrimeDecode(1500) = %v, %v", a, err)
	}
	if _, err := PrimeDecode(10); err != ErrNotCode {
		t.Errorf("PrimeDecode(10) error %v", err)
	}
	if Lh(152) != 3 || Entry(152, 3) != 2 || Entry(152, 4) != 0 {
		t.Error("Lh or Entry on 152")
	}
	if StrCode(2, []int{1, 2, 1}) != 9 || StrCode(3, []int{3, 1}) != 10 || !slices.Equal(StrDecode(2, 9), []int{1, 2, 1}) {
		t.Error("the strings of the text")
	}
	if !slices.Equal(Primes(5), []int{2, 3, 5, 7, 11}) {
		t.Error("Primes(5)")
	}
	for e, p := range map[int]string{0: "", 1: "1 halt\n", 2: "1 inc(0)\n", 22: "1 dec(0, 1)\n",
		24: "1 dec(1, 0)\n2 inc(0)\n"} {
		if ProgramOf(e).String() != p {
			t.Errorf("P_%d = %q, want %q", e, ProgramOf(e).String(), p)
		}
	}
	if ProgramCode(Loop) != 22 {
		t.Errorf("the number of Loop is %d", ProgramCode(Loop))
	}
}

// The diagonal function differs from the function of P_e at e, on the rows of
// fig:rgm-counting (thm:rgm-uncomputable-exists).
func TestDiagonal(t *testing.T) {
	for _, e := range []int{0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 22, 24} {
		p := ProgramOf(e)
		r := Run(p, 500, e)
		d := 0
		if r.Halted && r.Out == 0 {
			d = 1
		}
		if r.Halted && r.Out == d {
			t.Errorf("d(%d) = %d = P_%d(%d)", e, d, e, e)
		}
		if !r.Halted {
			if _, _, ok := Cycle(p, 500, e); !ok {
				t.Errorf("P_%d on %d: no halt and no repeat in 500 steps", e, e)
			}
		}
	}
}
