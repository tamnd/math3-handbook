// Package incidence checks the incidence axioms of a finite plane, given as a
// list of lines, and builds the affine plane over a finite field. It goes with
// G2, Chapter 1, Section 1.7.
package incidence

import "fmt"

// A Structure is a finite incidence structure. Its points are 0, 1, ..., N-1,
// and each line is the list of the points on it.
type Structure struct {
	N     int
	Lines [][]int
}

// on reports for each line the set of its points, as a table of booleans.
func (s Structure) on() [][]bool {
	t := make([][]bool, len(s.Lines))
	for i, l := range s.Lines {
		t[i] = make([]bool, s.N)
		for _, p := range l {
			t[i][p] = true
		}
	}
	return t
}

// region check-axioms
// CheckAxioms returns nil when the structure satisfies the three incidence
// axioms: two points lie on exactly one line, a line has two points, and
// three points lie on no line. Otherwise it returns the first failure.
func (s Structure) CheckAxioms() error {
	on := s.on()
	for p := 0; p < s.N; p++ {
		for q := p + 1; q < s.N; q++ {
			k := 0
			for i := range s.Lines {
				if on[i][p] && on[i][q] {
					k++
				}
			}
			if k != 1 {
				return fmt.Errorf("I1: points %d and %d lie on %d lines", p, q, k)
			}
		}
	}
	for i, l := range s.Lines {
		if len(l) < 2 {
			return fmt.Errorf("I2: line %d has %d points", i, len(l))
		}
		if len(l) == s.N {
			return fmt.Errorf("I3: line %d holds every point", i)
		}
	}
	if len(s.Lines) == 0 {
		return fmt.Errorf("I3: there is no line")
	}
	return nil
}

// endregion check-axioms

// region parallels
// Parallels returns the number of lines through the point p that do not
// meet the line l. The point p must not lie on l.
func (s Structure) Parallels(l, p int) int {
	on := s.on()
	k := 0
	for i := range s.Lines {
		if !on[i][p] {
			continue
		}
		meets := false
		for _, q := range s.Lines[l] {
			if on[i][q] {
				meets = true
				break
			}
		}
		if !meets {
			k++
		}
	}
	return k
}

// HasParallelProperty reports whether for each line l and each point p off l
// there is exactly one line through p that does not meet l.
func (s Structure) HasParallelProperty() bool {
	on := s.on()
	for l := range s.Lines {
		for p := 0; p < s.N; p++ {
			if !on[l][p] && s.Parallels(l, p) != 1 {
				return false
			}
		}
	}
	return true
}

// endregion parallels

// A Field is a finite field with the elements 0, 1, ..., Q-1, given by its
// tables of addition and multiplication.
type Field struct {
	Q        int
	Add, Mul [][]int
}

// PrimeField returns the integers modulo the prime p.
func PrimeField(p int) Field {
	f := Field{Q: p, Add: make([][]int, p), Mul: make([][]int, p)}
	for a := 0; a < p; a++ {
		f.Add[a] = make([]int, p)
		f.Mul[a] = make([]int, p)
		for b := 0; b < p; b++ {
			f.Add[a][b] = (a + b) % p
			f.Mul[a][b] = a * b % p
		}
	}
	return f
}

// Four returns the field with the four elements 0, 1, 2 = a and 3 = a + 1,
// where a*a = a + 1. Addition is the exclusive or of the two bits.
func Four() Field {
	f := Field{Q: 4, Add: make([][]int, 4)}
	for a := 0; a < 4; a++ {
		f.Add[a] = []int{a ^ 0, a ^ 1, a ^ 2, a ^ 3}
	}
	f.Mul = [][]int{{0, 0, 0, 0}, {0, 1, 2, 3}, {0, 2, 3, 1}, {0, 3, 1, 2}}
	return f
}

// region affine-plane
// AffinePlane returns the affine plane over the field f. The point (x, y)
// has the number x*q + y. The lines are y = m x + b for all m and b, and
// x = c for all c, so there are q*q + q of them.
func AffinePlane(f Field) Structure {
	q := f.Q
	s := Structure{N: q * q}
	for m := 0; m < q; m++ {
		for b := 0; b < q; b++ {
			var l []int
			for x := 0; x < q; x++ {
				y := f.Add[f.Mul[m][x]][b]
				l = append(l, x*q+y)
			}
			s.Lines = append(s.Lines, l)
		}
	}
	for c := 0; c < q; c++ {
		var l []int
		for y := 0; y < q; y++ {
			l = append(l, c*q+y)
		}
		s.Lines = append(s.Lines, l)
	}
	return s
}

// endregion affine-plane
