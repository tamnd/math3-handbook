package tm

import "fmt"

// BB is a machine with n states and the two symbols _ and 1, in the form of
// Radó: state i reading s (0 for the blank, 1 for 1) writes W[2i+s], moves
// M[2i+s] and goes to N[2i+s], where N = n is the halting state. The step
// into the halting state counts, and it writes and moves as the others do.
type BB struct {
	N     int
	W, N2 []uint8
	M     []Dir
}

// Machine is the machine as a Machine, with the states A, B, C, ... and H.
func (b BB) Machine() *Machine {
	name := func(q int) string {
		if q == b.N {
			return "H"
		}
		return string(rune('A' + q))
	}
	var rows []string
	for q := range b.N {
		for s := range 2 {
			i := 2*q + s
			sym, w := byte(Blank), byte(Blank)
			if s == 1 {
				sym = '1'
			}
			if b.W[i] == 1 {
				w = '1'
			}
			rows = append(rows, fmt.Sprintf("%s %c %c %v %s", name(q), sym, w, b.M[i], name(int(b.N2[i]))))
		}
	}
	return New(fmt.Sprintf("BB%d", b.N), "A", "H", rows...)
}

// region beaver
// run runs the machine on the blank tape for at most limit steps, and returns
// the steps, the ones on the tape at the end, and whether it halted.
func (b BB) run(limit int, tape []uint8) (steps, ones int, halted bool) {
	clear(tape)
	pos, q := len(tape)/2, 0
	for steps < limit {
		i := 2*q + int(tape[pos])
		ones += int(b.W[i]) - int(tape[pos])
		tape[pos] = b.W[i]
		pos += int(b.M[i])
		q = int(b.N2[i])
		steps++
		if q == b.N {
			return steps, ones, true
		}
	}
	return steps, ones, false
}

// endregion beaver

// Search runs every machine with n states on the blank tape for at most
// limit steps (alg:turm-busy-beaver). It returns the most ones and the most
// steps among the machines that halt within the limit, a machine for each,
// the number of machines, and the number that halt within the limit.
// Machines that have not halted within the limit are left out: the limit
// gives lower bounds for Σ(n) and S(n), and they are the values only when
// every machine left out never halts, which the search does not check.
func Search(n, limit int) (sigma, s int, champSigma, champS BB, total, halting int) {
	k := 4 * (n + 1) // the choices for one entry of the table
	b := BB{N: n, W: make([]uint8, 2*n), N2: make([]uint8, 2*n), M: make([]Dir, 2*n)}
	tape := make([]uint8, 2*limit+3)
	idx := make([]int, 2*n)
	set := func(i int) {
		c := idx[i]
		b.W[i] = uint8(c % 2)
		b.M[i] = []Dir{L, R}[(c/2)%2]
		b.N2[i] = uint8(c / 4)
	}
	for i := range idx {
		set(i)
	}
	snap := func() BB {
		return BB{N: n, W: append([]uint8(nil), b.W...), N2: append([]uint8(nil), b.N2...),
			M: append([]Dir(nil), b.M...)}
	}
	for {
		total++
		steps, ones, ok := b.run(limit, tape)
		if ok {
			halting++
			if halting == 1 || ones > sigma {
				sigma, champSigma = ones, snap()
			}
			if steps > s {
				s, champS = steps, snap()
			}
		}
		// The next table, as a number in base k.
		i := 0
		for i < len(idx) && idx[i] == k-1 {
			idx[i] = 0
			set(i)
			i++
		}
		if i == len(idx) {
			break
		}
		idx[i]++
		set(i)
	}
	return
}
