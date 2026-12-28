package classical

import (
	"math/bits"

	"github.com/tamnd/math3-handbook/examples/A15/linear"
	"github.com/tamnd/math3-handbook/examples/A3/perm"
)

// EvenSets is the space of the even subsets of n letters modulo complements,
// for an even n. A subset is a number whose binary digits mark its letters.
type EvenSets struct{ Letters int }

// Class returns the smaller of the two numbers for a subset and its
// complement.
func (s EvenSets) Class(set int) int { return min(set, 1<<s.Letters-1-set) }

// Classes lists all classes of even subsets.
func (s EvenSets) Classes() (classes []int) {
	for set := range 1 << (s.Letters - 1) {
		if bits.OnesCount(uint(set))%2 == 0 {
			classes = append(classes, set)
		}
	}
	return classes
}

// Basis returns the classes {0, 1}, {1, 2}, ..., n-2 of them.
func (s EvenSets) Basis() (b []int) {
	for i := range s.Letters - 2 {
		b = append(b, s.Class(3<<i))
	}
	return b
}

// Coordinates returns the coordinates of a class in the basis.
func (s EvenSets) Coordinates(set int) []int {
	if set>>(s.Letters-1)&1 == 1 {
		set = 1<<s.Letters - 1 - set
	}
	v, sum := make([]int, s.Letters-2), 0
	for i := range v {
		sum ^= set >> i & 1
		v[i] = sum
	}
	return v
}

// Form returns the quadratic form |Y|/2 mod 2 for eight letters. For six
// letters |Y|/2 is not the same for Y and its complement, and the form is the
// alternating form |Y n Z| mod 2.
func (s EvenSets) Form() *Form {
	b := s.Basis()
	f := &Form{Field: linear.NewField(2, 1), Kind: Alternating, N: len(b), Gram: linear.Diag(make([]int, len(b))...)}
	for i := range b {
		for j := range b {
			f.Gram[i][j] = bits.OnesCount(uint(b[i]&b[j])) % 2
		}
	}
	if s.Letters%4 == 0 {
		f.Kind = Quadratic
		for _, y := range b {
			f.Diag = append(f.Diag, bits.OnesCount(uint(y))/2%2)
		}
	}
	return f
}

// Matrix returns the matrix of the permutation p of the letters.
func (s EvenSets) Matrix(p perm.Perm) linear.Mat {
	m := linear.Diag(make([]int, s.Letters-2)...)
	for j, y := range s.Basis() {
		image := 0
		for x := range s.Letters {
			if y>>x&1 == 1 {
				image |= 1 << p[x]
			}
		}
		for i, c := range s.Coordinates(image) {
			m[i][j] = c
		}
	}
	return m
}
