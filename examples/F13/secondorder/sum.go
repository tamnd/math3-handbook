// Package secondorder has the examples of F13 Chapter 10: the sums of the
// halting problem, whose limit no program computes (alg:soar-specker), trees
// of 0-1 sequences with their dead ends, the covers of the interval that
// belong to a finite tree, and the questions of the low basis theorem.
// All numbers are exact. Every search has a limit.
package secondorder

import (
	"errors"
	"fmt"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

// ErrLimit reports a search that did not end within its limit.
var ErrLimit = errors.New("secondorder: no answer within the limit")

func must(ok bool, format string, a ...any) {
	if !ok {
		panic("secondorder: " + fmt.Sprintf(format, a...))
	}
}

// Language is a numbered language of programs. Run starts program e on the
// input e and stops it after at most steps steps. If the program has halted
// by then, Run gives its output and true.
type Language interface {
	Run(e, steps int) (out int, halted bool)
}

// Never is the time of a program that does not halt.
const Never = -1

// Entry says after how many steps a program halts, and with which output.
type Entry struct{ Time, Out int }

// Table is a made-up language: entry e describes program e, and the programs
// after the end of the table never halt.
type Table []Entry

// Run looks the answer up.
func (t Table) Run(e, steps int) (int, bool) {
	must(e >= 0 && steps >= 0, "program %d and %d steps", e, steps)
	if e >= len(t) || t[e].Time == Never {
		return 0, false
	}
	must(t[e].Time >= 0 && t[e].Out >= 0, "a wrong entry for program %d", e)
	if t[e].Time > steps {
		return 0, false
	}
	return t[e].Out, true
}

// Registers is the language of the register machines of F5, with the
// numbers of F5 Chapter 1.
type Registers struct{}

// maxProgram bounds the numbers of register programs. A larger number could
// name a register with a huge number.
const maxProgram = 1 << 20

// Run runs the register program. It panics for e >= 2^20, so Sum and Decide
// panic with this language from stage 2^20 on.
func (Registers) Run(e, steps int) (int, bool) {
	must(e >= 0 && e < maxProgram && steps >= 0, "program %d and %d steps", e, steps)
	r := regm.Run(regm.ProgramOf(e), steps, e)
	return r.Out, r.Halted
}

// pow is 2^(-n).
func pow(n int) *big.Rat {
	must(n >= 0, "the exponent %d", -n)
	return new(big.Rat).SetFrac(big.NewInt(1), new(big.Int).Lsh(big.NewInt(1), uint(n)))
}

// region sum

// Sum is c_s: the sum of 2^(-e-1) over the programs e <= s that halt on e
// within s steps.
func Sum(l Language, s int) *big.Rat {
	must(l != nil && s >= 0, "no language, or the stage %d", s)
	c := new(big.Rat)
	for e := 0; e <= s; e++ {
		if _, halted := l.Run(e, s); halted {
			c.Add(c, pow(e+1))
		}
	}
	return c
}

// endregion sum

// region decide

// Decide says if program e halts on e. It needs a rational number q with
// |c - q| <= 2^(-e-3), where c is the limit of the sums. The stage is the
// one at which it stops. If limit is below e, no stage is tried and the
// answer is ErrLimit.
func Decide(l Language, e int, q *big.Rat, limit int) (halts bool, stage int, err error) {
	must(l != nil && e >= 0 && q != nil, "no language, no number, or program %d", e)
	low := new(big.Rat).Sub(q, pow(e+2))
	for s := e; s <= limit; s++ {
		if Sum(l, s).Cmp(low) >= 0 {
			_, halts = l.Run(e, s)
			return halts, s, nil
		}
	}
	return false, limit, ErrLimit
}

// endregion decide

// Partial gives the sums c_k of 2^(-f(i)-1) for i <= k, for the first values
// of a one-to-one function f.
func Partial(f []int) []*big.Rat {
	seen := map[int]bool{}
	c, out := new(big.Rat), []*big.Rat{}
	for _, n := range f {
		must(n >= 0 && !seen[n], "the value %d is negative or comes twice", n)
		seen[n] = true
		c = new(big.Rat).Add(c, pow(n+1))
		out = append(out, c)
	}
	return out
}

// InRange says if n is a value of f, from the limit c of all the sums. It
// looks for the first k with c - c_k < 2^(-n-1) and then only at the values
// up to f(k). If the given values do not reach such a k, it gives ErrLimit.
// It refuses a limit below the last of the sums of f.
func InRange(f []int, c *big.Rat, n int) (in bool, k int, err error) {
	must(c != nil && n >= 0, "no limit, or the number %d", n)
	sums := Partial(f)
	if last := len(sums) - 1; last >= 0 {
		must(c.Cmp(sums[last]) >= 0, "the limit is below the sum with number %d", last)
	}
	for k, ck := range sums {
		d := new(big.Rat).Sub(c, ck)
		if d.Cmp(pow(n+1)) < 0 {
			for _, v := range f[:k+1] {
				in = in || v == n
			}
			return in, k, nil
		}
	}
	return false, len(f), ErrLimit
}

// InListTree says if tau is a node of the tree that belongs to f in the
// lemma of König: for m, n below the length of tau, f(m) = n holds exactly
// if tau(n) = m+1, and a value tau(n) > 0 has f(tau(n)-1) = n.
func InListTree(f, tau []int) bool {
	Partial(f)
	must(len(tau) <= len(f), "the node is longer than the list of values")
	for n, v := range tau {
		must(v >= 0 && v <= len(f), "the entry %d", v)
		if v > 0 && f[v-1] != n {
			return false
		}
		if v == 0 {
			for m := range tau {
				if f[m] == n {
					return false
				}
			}
		}
	}
	return true
}
