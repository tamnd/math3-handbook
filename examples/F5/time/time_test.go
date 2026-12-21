package time

import (
	"math/big"
	"strings"
	"testing"

	d12 "github.com/tamnd/math3-handbook/examples/D12/np"
	d12sat "github.com/tamnd/math3-handbook/examples/D12/sat"
	"github.com/tamnd/math3-handbook/examples/F5/tm"
)

// The worst case of the binary successor is 1^n, with 2n + 3 steps
// (prop:turm-binary-successor), and the worst case of Pal is a palindrome,
// with (n + 1)(n + 2)/2 + 1 steps (prop:turm-palindromes). Both hold for the
// empty word too, as def:pnp-time needs.
func TestWorst(t *testing.T) {
	for n := 0; n <= 10; n++ {
		if s, ok := Worst(tm.Succ(), n, 1000); !ok || s != 2*n+3 {
			t.Errorf("Succ, n = %d: %d steps, want %d", n, s, 2*n+3)
		}
		if s, ok := Worst(tm.Pal(), n, 1000); !ok || s != (n+1)*(n+2)/2+1 {
			t.Errorf("Pal, n = %d: %d steps, want %d", n, s, (n+1)*(n+2)/2+1)
		}
	}
	// Exercise: Pal on 0110 needs 16 steps, so <Pal, 0110, 1^10> is not in BH.
	if r := tm.Pal().Run("0110", 10); r.Halted {
		t.Error("Pal halts on 0110 within 10 steps")
	}
	if r := tm.Pal().Run("0110", 100); !r.Halted || r.Steps != 16 {
		t.Errorf("Pal on 0110: %d steps", r.Steps)
	}
}

// The step counts on 0^n: Pal takes (n + 1)(n + 2)/2 + 1 steps, Pal2 takes
// 3n + 4, and the one-tape simulation of Pal2 takes the counts of the table.
func TestStepTable(t *testing.T) {
	rows := StepTable([]int{1, 2, 4, 8, 16, 32, 40, 64})
	for _, r := range rows {
		if r.One != (r.N+1)*(r.N+2)/2+1 || r.Two != 3*r.N+4 {
			t.Errorf("n = %d: %+v", r.N, r)
		}
		if r.Sim > 8*r.Two*r.Two || r.Sim < r.Two {
			t.Errorf("n = %d: the simulation takes %d steps", r.N, r.Sim)
		}
		t.Logf("%+v", r)
	}
	if r := rows[6]; r.N != 40 || r.Two != 124 || r.Sim != 10795 {
		t.Errorf("n = 40: %+v, want the counts of fig:turm-slowdown", r)
	}
}

// Square takes 3n + 4 unit steps, writes 2^(2^n), and its registers reach
// 2^n + 1 binary digits. Its log cost is 4 * 2^n + 6n + 3 + sum of the
// lengths of 1, ..., n.
func TestSquare(t *testing.T) {
	for n := 0; n <= 12; n++ {
		out, c, ok := Run(Square(), 1<<20, big.NewInt(int64(n)))
		want := new(big.Int).Lsh(big.NewInt(1), 1<<n)
		if !ok || out.Cmp(want) != 0 || c.Unit != 3*n+4 || c.MaxLen != 1<<n+1 {
			t.Errorf("n = %d: %v %+v", n, ok, c)
		}
		log := 4<<n + 6*n + 3
		for j := 1; j <= n; j++ {
			log += big.NewInt(int64(j)).BitLen()
		}
		if c.Log != log {
			t.Errorf("n = %d: log cost %d, want %d", n, c.Log, log)
		}
	}
}

// The operations of Run: sub is monus, half rounds down, and a run that is
// cut off reports false.
func TestRun(t *testing.T) {
	p := []Instr{{Sub, 0, 1, 2}, {Half, 3, 0, 0}, {Add, 0, 0, 3}, {Halt, 0, 0, 0}}
	for _, c := range [][3]int64{{7, 2, 7}, {2, 7, 0}, {9, 0, 13}} {
		out, _, ok := Run(p, 10, big.NewInt(c[0]), big.NewInt(c[1]))
		if !ok || out.Int64() != c[2] {
			t.Errorf("%v: %v", c, out)
		}
	}
	if _, _, ok := Run(Square(), 5, big.NewInt(3)); ok {
		t.Error("a run cut off after 5 steps halts")
	}
}

// The parity machine halts on w exactly when w has an odd number of 1s,
// after len(w) + 1 steps.
func TestParity(t *testing.T) {
	for n := 0; n <= 6; n++ {
		for _, w := range Words(n) {
			s, ok := OneWay(Parity(), w, 50)
			odd := strings.Count(w, "1")%2 == 1
			if ok != odd || (ok && s != n+1) {
				t.Errorf("%q: %d %v", w, s, ok)
			}
		}
	}
}

// The tableau is satisfiable exactly when the one-way run halts within T
// steps, and it has Count(g, q, T) clauses.
func TestTableau(t *testing.T) {
	for _, m := range []*tm.Machine{Parity(), tm.Succ()} {
		for T := 1; T <= 4; T++ {
			for n := 0; n <= min(3, T+1); n++ {
				for _, w := range Words(n) {
					tb := Build(m, w, 0, T)
					_, sat, _ := tb.Solve()
					_, halts := OneWay(m, w, T)
					if sat != halts {
						t.Errorf("%s on %q, T = %d: satisfiable %v, halts %v", m.Name, w, T, sat, halts)
					}
					if g, q := len(tb.Gamma), len(tb.States); len(tb.CNF) != Count(g, q, T) {
						t.Errorf("%s, T = %d: %d clauses, Count %d", m.Name, T, len(tb.CNF), Count(g, q, T))
					}
				}
			}
		}
	}
}

// The tableau of the parity machine on four free cells with T = 5 finds a
// word with an odd number of 1s. With three free cells it is satisfiable for
// T = 4 but not for T = 3, since a halting run on a word of length 3 takes 4
// steps.
func TestTableauFree(t *testing.T) {
	tb := Build(Parity(), "", 4, 5)
	y, ok, calls := tb.Solve()
	if !ok || len(y) != 4 || strings.Count(y, "1")%2 != 1 {
		t.Errorf("free cells: %q %v", y, ok)
	}
	if tb.N() != 432 || len(tb.CNF) != 8449 {
		t.Errorf("free cells: %d variables, %d clauses", tb.N(), len(tb.CNF))
	}
	t.Logf("y = %s, %d variables, %d clauses, %d calls", y, tb.N(), len(tb.CNF), calls)
	if _, ok, _ := Build(Parity(), "", 3, 3).Solve(); ok {
		t.Error("three free cells, T = 3: satisfiable")
	}
	if _, ok, _ := Build(Parity(), "", 3, 4).Solve(); !ok {
		t.Error("three free cells, T = 4: not satisfiable")
	}
}

// The tableau of D12 (def:ckl-tableau) agrees with ours on the parity
// machine, read with the accepting state H.
func TestD12(t *testing.T) {
	d := map[d12.Key]d12.Action{}
	for k, a := range Parity().Delta {
		d[d12.Key{State: k.State, Sym: k.Sym}] = d12.Action{State: a.Next, Write: a.Write, Move: int(a.Move)}
	}
	m := d12.TM{Start: "E", Accept: "H", Reject: "X", Delta: d}
	for _, w := range Words(4) {
		d := d12sat.NewTableau(m, w, 0, 5)
		_, a := d12sat.DPLL(d.CNF)
		_, b, _ := Build(Parity(), w, 0, 5).Solve()
		acc, _, _ := m.Run(w, 5)
		if a != b || a != acc {
			t.Errorf("%q: D12 %v, here %v, run %v", w, a, b, acc)
		}
	}
	f := d12sat.NewTableau(m, "", 4, 5)
	if f.N != 540 || len(f.Clauses) != 11653 {
		t.Errorf("D12 tableau, four free cells, T = 5: %d variables, %d clauses", f.N, len(f.Clauses))
	}
	sat := 0
	for _, w := range Words(4) {
		if _, ok := OneWay(Parity(), w, 5); ok {
			sat++
		}
	}
	if sat != 8 {
		t.Errorf("%d words of length 4 halt within 5 steps", sat)
	}
}

// Pal2 takes exactly 3n + 4 steps on every word of length n (Exercise
// exr:pnp-pal-two-tapes).
func TestPal2Worst(t *testing.T) {
	pal2 := tm.PalTwoTapes()
	for n := 0; n <= 12; n++ {
		worst := 0
		for _, w := range Words(n) {
			_, s, ok := pal2.Run(w, 1000)
			if !ok {
				t.Fatalf("Pal2 does not halt on %q", w)
			}
			if s != 3*n+4 {
				t.Fatalf("Pal2 takes %d steps on %q", s, w)
			}
			worst = max(worst, s)
		}
		if worst != 3*n+4 {
			t.Errorf("n = %d: worst %d", n, worst)
		}
	}
}

// The numbers of the text of Chapter 14 and of its exercises.
func TestNumbers(t *testing.T) {
	rows := StepTable([]int{64})
	if r := rows[0]; r.One != 2146 || r.Two != 196 || r.Sim != 26467 {
		t.Errorf("n = 64: %+v", r)
	}
	out, c, _ := Run(Square(), 1000, big.NewInt(10))
	if c.Unit != 34 || c.Log != 4188 || c.MaxLen != 1025 || out.BitLen() != 1025 {
		t.Errorf("Square on 10: %+v", c)
	}
	// Exercise exr:pnp-simulation: the bound of eq:turm-square-bound for Pal2 at n = 64.
	if n, s := 64, 3*64+4; s != 196 || (s+1)*(2*n+2*s+2*2+5)+2*n+3 != 104344 {
		t.Error("the bound for n = 64")
	}
	// Check chk:pnp-invariance: Square on 3.
	if out, c, _ := Run(Square(), 1000, big.NewInt(3)); c.Unit != 13 || out.Int64() != 256 {
		t.Errorf("Square on 3: %v, %+v", out, c)
	}
	// Check chk:pnp-time: the logarithmic cost of mul(1, 1, 1) with R1 = 12.
	p := []Instr{{Op: Mul, I: 1, J: 1, K: 1}, {Op: Halt}}
	if _, c, _ := Run(p, 10, big.NewInt(12)); c.Log != 13 || c.Unit != 1 {
		t.Errorf("mul(1, 1, 1) on 12: %+v", c)
	}
	// The clauses at each cell: exactly one symbol, and the windows inside and at the ends.
	if g, q := 3, 3; 1+12*11/2 != 67 || g*g*g*(1+3*q) != 270 || g*g*(1+2*q) != 63 {
		t.Error("the clauses per cell")
	}
	want := map[int]int{2: 1399, 5: 8449, 6: 12147, 7: 16519, 8: 21565, 9: 27285, 10: 33679}
	for T, n := range want {
		if Count(3, 3, T) != n {
			t.Errorf("Count(3, 3, %d) = %d, want %d", T, Count(3, 3, T), n)
		}
	}
	for g := 2; g <= 6; g++ {
		for q := 1; q <= 8; q++ {
			s := g * (q + 1)
			for T := 1; T <= 40; T++ {
				if Count(g, q, T) > (T+1)*(T+1)*(s*s+g*g*g*(1+3*q)) {
					t.Errorf("the bound fails for g = %d, q = %d, T = %d", g, q, T)
				}
			}
		}
	}
	if tb := Build(Parity(), "1", 0, 2); len(tb.CNF) != 1399 || tb.N() != 108 {
		t.Errorf("Parity on 1 with T = 2: %d clauses", len(tb.CNF))
	} else if _, ok, _ := tb.Solve(); !ok {
		t.Error("Parity on 1 with T = 2 is unsatisfiable")
	}
	// Exercise exr:pnp-compute: N / (T + 1)^2 tends to 67 + 270.
	for T := 1; T <= 40; T++ {
		if 337*(T+1)*(T+1)-Count(3, 3, T) != 683*T+268 {
			t.Errorf("T = %d: 337 (T + 1)^2 - N", T)
		}
	}
	if s, ok := OneWay(Parity(), "1011", 5); !ok || s != 5 {
		t.Errorf("Parity on 1011: %d steps", s)
	}
}
