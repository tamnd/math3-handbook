// Package npsets has the programs of Chapter 2 of D14: a short formula for a small oblivious
// machine, padding functions, and the pruned search in the proof of Mahaney's theorem.
package npsets

// The states of the machine Mult. A state 1 + c means "multiplier 3, carry c", and a state 4 + c
// means "multiplier 5, carry c".
const (
	Guess = 0
	Three = 1
	Five  = 4
	Bad   = 9
	Acc   = 10
	Rej   = 11
	// States is the number of states, and Symbols counts the symbols 0, 1 and Blank.
	States  = 12
	Blank   = 2
	Symbols = 3
)

// Rule is what the machine does in one step: the new state, the new symbol on the work tape, and
// one move for both heads.
type Rule struct{ State, Write, Move int }

// region mult

// Mult is a nondeterministic machine with one work tape. It accepts the numerals of the multiples
// of 3 and of 5. It guesses a word y while both heads go right, guesses the multiplier 3 or 5 at
// the blank after the input, and checks the product on the way back. The argument b is the choice.
func Mult(state, in, work, b int) Rule {
	switch {
	case state == Guess && in != Blank:
		return Rule{Guess, b, 1} // write the next letter of y
	case state == Guess:
		return Rule{[2]int{Three, Five}[b], Blank, -1} // the end of the input: choose 3 or 5
	case state == Acc || state == Rej:
		return Rule{state, work, 0}
	case in == Blank: // cell 0: the product is right if no carry is left
		if state == Three || state == Five {
			return Rule{Acc, Blank, 0}
		}
		return Rule{Rej, Blank, 0}
	case state == Bad || work == Blank:
		return Rule{Bad, work, -1}
	}
	m, start := 3, Three
	if state >= Five {
		m, start = 5, Five
	}
	sum := m*work + state - start
	if sum%2 != in {
		return Rule{Bad, work, -1}
	}
	return Rule{start + sum/2, work, -1}
}

// endregion mult

// Steps is the number of steps of Mult on each input of length n.
func Steps(n int) int { return 2*n + 2 }

// Pos is the cell of both heads before step s, for s = 1, ..., Steps(n).
func Pos(n, s int) int {
	if s <= n+1 {
		return s
	}
	return 2*n + 2 - s
}

// Last is the last step before s at which the head was on the cell Pos(n, s), or 0.
func Last(n, s int) int {
	if s <= n+1 || s == 2*n+2 {
		return 0
	}
	return 2*n + 2 - s
}

// Snapshot is what the machine sees before a step, and the choice that it makes.
type Snapshot struct{ State, In, Work, Choice int }

// IsGuess reports whether the two choices give different steps.
func IsGuess(state, in, work int) bool { return Mult(state, in, work, 0) != Mult(state, in, work, 1) }

// Paths calls visit for each accepting path of Mult on x and returns the number of these paths. A
// path has the choice 0 at each step that is not a guess step.
func Paths(x []int, visit func([]Snapshot)) int {
	n := len(x)
	tape := map[int]int{}
	count := 0
	var run func(s, state int, path []Snapshot)
	run = func(s, state int, path []Snapshot) {
		if s > Steps(n) {
			if state == Acc {
				count++
				if visit != nil {
					visit(path)
				}
			}
			return
		}
		pos, in := Pos(n, s), Blank
		if 1 <= pos && pos <= n {
			in = x[pos-1]
		}
		old, ok := tape[pos]
		if !ok {
			old = Blank
		}
		for b := range 2 {
			if b == 1 && !IsGuess(state, in, old) {
				break
			}
			r := Mult(state, in, old, b)
			tape[pos] = r.Write
			run(s+1, r.State, append(path[:len(path):len(path)], Snapshot{state, in, old, b}))
			tape[pos] = old
		}
	}
	run(1, Guess, nil)
	return count
}
