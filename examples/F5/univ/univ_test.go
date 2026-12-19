package univ

import (
	"fmt"
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F5/mu"
	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

// gcode is the code 2^R0 3^R1 5^R2 ... of the registers of c.
func gcode(c regm.Config) *big.Int {
	g := big.NewInt(1)
	for r, v := range c.R {
		p := big.NewInt(int64(Prime(r + 1)))
		g.Mul(g, new(big.Int).Exp(p, big.NewInt(int64(v)), nil))
	}
	return g
}

// TestEncode checks alg:halt-encode: every number below 10^5 is the
// number of the program it decodes to, and every program with at most 4
// instructions over the registers 0, 1 and the targets 0, ..., 3 is the
// program of its number.
func TestEncode(t *testing.T) {
	for e := 0; e < 100000; e++ {
		if c := regm.ProgramCode(regm.ProgramOf(e)); c != e {
			t.Fatalf("code(P_%d) = %d", e, c)
		}
	}
	instrs := []regm.Instr{regm.H(), regm.I(0), regm.I(1)}
	for r := 0; r <= 1; r++ {
		for k := 0; k <= 3; k++ {
			instrs = append(instrs, regm.D(r, k))
		}
	}
	var progs []regm.Program
	cur := []regm.Program{{}}
	for n := 0; n <= 4; n++ {
		progs = append(progs, cur...)
		var next []regm.Program
		for _, p := range cur {
			for _, in := range instrs {
				next = append(next, append(append(regm.Program{}, p...), in))
			}
		}
		cur = next
	}
	seen := map[string]bool{}
	for _, p := range progs {
		e := mu.ProgramCode(p)
		if seen[e.String()] {
			t.Fatalf("two programs with the number %v", e)
		}
		seen[e.String()] = true
		if q := mu.ProgramOf(e); q.String() != p.String() {
			t.Fatalf("P_%v = %v, want %v", e, q, p)
		}
	}
	if len(progs) != 16105 {
		t.Errorf("%d programs", len(progs))
	}
}

// TestUniversal compares the interpreter with direct runs, cycle for step.
func TestUniversal(t *testing.T) {
	for e := 0; e < 3000; e++ {
		p := regm.ProgramOf(e)
		for x := 0; x <= 3; x++ {
			d := regm.Run(p, 200, x)
			out, cycles, ok := Universal(big.NewInt(int64(e)), 201, x)
			if ok != d.Halted || ok && (out != d.Out || cycles != d.Steps+1) {
				t.Fatalf("e = %d, x = %d: universal %d %d %v, direct %+v", e, x, out, cycles, ok, d)
			}
		}
	}
	for _, p := range []regm.Program{regm.Add, regm.Mult, regm.Monus, regm.Rem} {
		e := mu.ProgramCode(p)
		for x := 0; x <= 4; x++ {
			for y := 1; y <= 4; y++ {
				d := regm.Run(p, 1000, x, y)
				out, cycles, ok := Universal(e, 1001, x, y)
				if !ok || out != d.Out || cycles != d.Steps+1 {
					t.Fatalf("%v on %d, %d: %d %d %v, want %+v", p, x, y, out, cycles, ok, d)
				}
			}
		}
	}
}

// TestUniversalMacro runs the universal program, by the meaning of its
// macro lines and as the plain program of its expansion, on the programs
// P_e, e < 400, and the inputs whose runs halt within 12 steps with the
// code of the registers at most 2000.
func TestUniversalMacro(t *testing.T) {
	u := UniversalMacro(1)
	plain := regm.Expand(u)
	tested := 0
	for e := 0; e < 400; e++ {
		p := regm.ProgramOf(e)
		for x := 0; x <= 2; x++ {
			tr := regm.Trace(p, 12, x)
			if !p.Halted(tr[len(tr)-1]) {
				continue
			}
			small := true
			for _, c := range tr {
				if gcode(c).Cmp(big.NewInt(2000)) > 0 {
					small = false
				}
			}
			if !small {
				continue
			}
			c, ok := regm.RunMacro(u, 1e8, e, x)
			want := regm.Run(p, 12, x).Out
			if !ok || c.Reg(0) != want {
				t.Fatalf("e = %d, x = %d: %v %v", e, x, c, ok)
			}
			if r := regm.Run(plain, 1e9, e, x); !r.Halted || r.Out != want {
				t.Fatalf("plain, e = %d, x = %d: %+v", e, x, r)
			}
			tested++
		}
	}
	t.Logf("%d runs", tested)
}

// The universal program on P_24, which computes the sign of x, as in the
// text.
func ExampleUniversalMacro() {
	u := UniversalMacro(1)
	plain := regm.Expand(u)
	fmt.Println(len(u), len(plain), plain.MaxReg()+1)
	for x := 0; x <= 3; x++ {
		r, d := regm.Run(plain, 1e9, 24, x), regm.Run(regm.ProgramOf(24), 100, x)
		fmt.Println(x, r.Out, r.Steps, d.Steps)
	}
	// Output:
	// 40 1234 137
	// 0 0 1988 1
	// 1 1 3806 2
	// 2 1 4492 2
	// 3 1 6460 2
}

// TestSmn checks phi_(s(e, a))(y) = phi_e(a, y) and its forms with more
// arguments.
func TestSmn(t *testing.T) {
	for _, p := range []regm.Program{regm.Add, regm.Mult, regm.Monus, regm.Rem} {
		for a := 0; a <= 4; a++ {
			q := Smn(p, 1, a)
			for y := 1; y <= 5; y++ {
				d, s := regm.Run(p, 1e5, a, y), regm.Run(q, 1e5, y)
				if !d.Halted || !s.Halted || d.Out != s.Out {
					t.Fatalf("%v with %d on %d: %+v %+v", p, a, y, d, s)
				}
			}
		}
	}
	for e := 0; e < 5000; e++ {
		p := regm.ProgramOf(e)
		for a := 0; a <= 2; a++ {
			for b := 0; b <= 2; b++ {
				for y := 0; y <= 2; y++ {
					d := regm.Run(p, 100, a, b, y)
					s1 := regm.Run(Smn(p, 1, a, b), 200, y)
					s2 := regm.Run(Smn(p, 2, a), 200, b, y)
					if d.Halted && (!s1.Halted || s1.Out != d.Out || !s2.Halted || s2.Out != d.Out) {
						t.Fatalf("e = %d on %d %d %d: %+v %+v %+v", e, a, b, y, d, s1, s2)
					}
					if !d.Halted && (regm.Run(Smn(p, 1, a, b), 100, y).Halted || regm.Run(Smn(p, 2, a), 100, b, y).Halted) {
						t.Fatalf("e = %d on %d %d %d halts", e, a, b, y)
					}
				}
			}
		}
	}
}

// TestPad checks that padding keeps the function and makes the number larger.
func TestPad(t *testing.T) {
	for e := 0; e < 2000; e++ {
		be := big.NewInt(int64(e))
		f := Pad(be)
		if f.Cmp(be) <= 0 {
			t.Fatalf("pad(%d) = %v", e, f)
		}
		p, q := regm.ProgramOf(e), mu.ProgramOf(f)
		for x := 0; x <= 3; x++ {
			r, s := regm.Run(p, 100, x), regm.Run(q, 100, x)
			if r.Halted != s.Halted || r.Halted && (r.Out != s.Out || r.Steps != s.Steps) {
				t.Fatalf("e = %d, x = %d: %+v %+v", e, x, r, s)
			}
		}
	}
}

// TestDovetail checks that Dovetail lists the even numbers for HaltsIfEven,
// each at the stage x + 3x/2 + 1, and that DovetailK finds each x below 40
// that halts on itself within 100 steps, and only those.
func TestDovetail(t *testing.T) {
	found := Dovetail(regm.HaltsIfEven, 60)
	for i, f := range found {
		if f.X != 2*i || f.Steps != 3*i+1 || f.Stage != f.X+f.Steps {
			t.Fatalf("%+v", f)
		}
	}
	if len(found) != 12 {
		t.Errorf("%d found", len(found))
	}
	in := map[int]bool{}
	for _, f := range DovetailK(200) {
		in[f.X] = true
		if r := regm.Run(regm.ProgramOf(f.X), 1000, f.X); !r.Halted || r.Steps != f.Steps {
			t.Fatalf("%+v: %+v", f, r)
		}
	}
	for x := 0; x < 40; x++ {
		if in[x] != regm.Run(regm.ProgramOf(x), 100, x).Halted {
			t.Errorf("%d", x)
		}
	}
}

// The numbers of the text.
func TestNumbers(t *testing.T) {
	e := mu.ProgramCode(regm.Add)
	t.Logf("e_Add has %d digits: %v", len(e.String()), e)
	rows, _ := UniversalTrace(e, 100, 1, 1)
	for _, r := range rows {
		t.Logf("l=%d c=%v %v G=%v %v", r.L, r.C, regm.InstrOf(int(r.C.Int64())), r.G, Decode(r.G, 3))
	}
	u := UniversalMacro(1)
	t.Logf("macro lines %d, plain instructions %d, registers %d", len(u), len(regm.Expand(u)), regm.Expand(u).MaxReg()+1)
	for e := 0; e < 20; e++ {
		t.Logf("P_%d = %v", e, regm.ProgramOf(e))
	}
	q := Smn(regm.Add, 1, 2)
	t.Logf("s(Add, 2):\n%v number %v", q, mu.ProgramCode(q))
	for _, f := range Dovetail(regm.HaltsIfEven, 30) {
		t.Logf("%+v", f)
	}
	for _, f := range DovetailK(60) {
		t.Logf("K: %+v", f)
	}
}
