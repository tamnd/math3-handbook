// Package labelled holds the programs of Chapter 8 of D2: the counting
// sequences of labelled classes by exponential generating functions, the
// connected labelled graphs, permutations and set partitions with
// restrictions, rooted labelled trees and mappings, and the Euler zigzag
// numbers by the boustrophedon.
//
// A counting sequence is a slice a of big integers, where a[n] is the number
// of objects on the labels 1 to n. EGF turns it into the series of the
// numbers a[n]/n!, and Counts turns such a series back.
package labelled

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/D2/series"
)

func zeros(n int) []*big.Int {
	a := make([]*big.Int, n)
	for i := range a {
		a[i] = new(big.Int)
	}
	return a
}

func factorial(n int) *big.Int {
	return new(big.Int).MulRange(1, int64(max(n, 1)))
}

func binom(n, k int) *big.Int {
	return new(big.Int).Binomial(int64(n), int64(k))
}

// EGF returns the exponential generating function of a: the series with the
// coefficients a[n]/n!.
func EGF(a []*big.Int) series.Series {
	s := series.Zero(len(a))
	for n, x := range a {
		s[n].SetFrac(x, factorial(n))
	}
	return s
}

// Counts returns the numbers n! s_n, and false if one of them is not an
// integer.
func Counts(s series.Series) ([]*big.Int, bool) {
	a := make([]*big.Int, len(s))
	t := new(big.Rat)
	for n, x := range s {
		t.Mul(x, new(big.Rat).SetInt(factorial(n)))
		if !t.IsInt() {
			return nil, false
		}
		a[n] = new(big.Int).Set(t.Num())
	}
	return a, true
}

// Graphs returns the numbers 2^(n choose 2) of the graphs on the labels 1
// to n, for n < size.
func Graphs(size int) []*big.Int {
	g := zeros(size)
	for n := range g {
		g[n].Lsh(big.NewInt(1), uint(n*(n-1)/2))
	}
	return g
}

// ConnectedGraphs returns the numbers of connected graphs on the labels 1 to
// n, for n < size, as the coefficients of the logarithm of the series of all
// graphs. The entry for n = 0 is 0.
func ConnectedGraphs(size int) []*big.Int {
	c, ok := Counts(series.Log(EGF(Graphs(size))))
	if !ok {
		panic("labelled: the logarithm has a coefficient that is not an integer")
	}
	return c
}

// ConnectedRec returns the same numbers by the recurrence of the component
// of the vertex n: g_n is the sum over k of C(n-1, k-1) c_k g_{n-k}.
func ConnectedRec(size int) []*big.Int {
	g := Graphs(size)
	c := zeros(size)
	t := new(big.Int)
	// region connected
	for n := 1; n < size; n++ {
		c[n].Set(g[n])
		for k := 1; k < n; k++ {
			t.Mul(binom(n-1, k-1), c[k])
			c[n].Sub(c[n], t.Mul(t, g[n-k])) // remove the graphs where the part of n has k vertices
		}
	}
	// endregion
	return c
}

// BruteConnected counts the connected graphs on the labels 0 to n-1 by
// listing all 2^(n choose 2) graphs. It is meant for n <= 6.
func BruteConnected(n int) int {
	var pairs [][2]int
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			pairs = append(pairs, [2]int{i, j})
		}
	}
	count := 0
	for mask := 0; mask < 1<<len(pairs); mask++ {
		parent := make([]int, n)
		for i := range parent {
			parent[i] = i
		}
		var find func(int) int
		find = func(i int) int {
			for parent[i] != i {
				i = parent[i]
			}
			return i
		}
		parts := n
		for e, p := range pairs {
			if mask>>e&1 == 1 {
				a, b := find(p[0]), find(p[1])
				if a != b {
					parent[a] = b
					parts--
				}
			}
		}
		if parts == 1 || n == 0 {
			count++
		}
	}
	return count
}

// CyclesIn returns the numbers of permutations of 1 to n with every cycle
// length in the set s, for n < size: the coefficients of exp(sum of x^k/k
// over k in s).
func CyclesIn(s []int, size int) []*big.Int {
	a := series.Zero(size)
	for _, k := range s {
		if k >= 1 && k < size {
			a[k].SetFrac64(1, int64(k))
		}
	}
	c, _ := Counts(series.Exp(a))
	return c
}

// BlocksIn returns the numbers of partitions of 1 to n with every block size
// in the set s, for n < size: the coefficients of exp(sum of x^k/k! over k
// in s).
func BlocksIn(s []int, size int) []*big.Int {
	a := series.Zero(size)
	for _, k := range s {
		if k >= 1 && k < size {
			a[k].SetFrac(big.NewInt(1), factorial(k))
		}
	}
	c, _ := Counts(series.Exp(a))
	return c
}

// RootedTrees returns the coefficients of the series T(x) of the rooted
// labelled trees, from T = x exp(T). Each round of the iteration fixes one
// more coefficient.
func RootedTrees(size int) series.Series {
	t := series.Zero(size)
	x := series.X(size)
	for range size {
		t = series.Mul(x, series.Exp(t))
	}
	return t
}

// Mappings returns the numbers of maps from 1 to n into itself, for n <
// size, as the coefficients of 1/(1 - T(x)).
func Mappings(size int) []*big.Int {
	t := RootedTrees(size)
	m, _ := Counts(series.Inv(series.Sub(series.One(size), t)))
	return m
}

// Boustrophedon returns the Euler zigzag numbers E_0, ..., E_{size-1}. Row n
// of the triangle has the entries T(n, 0), ..., T(n, n), with T(n, 0) = 0
// for n >= 1 and T(n, k) = T(n, k-1) + T(n-1, n-k); then E_n = T(n, n).
func Boustrophedon(size int) []*big.Int {
	e := zeros(size)
	if size == 0 {
		return e
	}
	e[0].SetInt64(1)
	prev := []*big.Int{big.NewInt(1)}
	// region boustrophedon
	for n := 1; n < size; n++ {
		row := zeros(n + 1) // row[0] = T(n, 0) = 0
		for k := 1; k <= n; k++ {
			row[k].Add(row[k-1], prev[n-k]) // read the row above backwards
		}
		e[n].Set(row[n])
		prev = row
	}
	// endregion
	return e
}

// ZigzagSeries returns sec x + tan x = (1 + sin x)/cos x as a series, from
// the series of sin and cos.
func ZigzagSeries(size int) series.Series {
	sin, cos := series.Zero(size), series.Zero(size)
	for n := 0; n < size; n++ {
		f := new(big.Rat).SetFrac(big.NewInt(1), factorial(n))
		if n%4 == 2 || n%4 == 3 {
			f.Neg(f)
		}
		if n%2 == 0 {
			cos[n].Set(f)
		} else {
			sin[n].Set(f)
		}
	}
	return series.Quo(series.Add(series.One(size), sin), cos)
}

// UpDown reports whether w is up-down: w_1 < w_2 > w_3 < ... .
func UpDown(w []int) bool {
	for i := 0; i+1 < len(w); i++ {
		if (i%2 == 0) != (w[i] < w[i+1]) {
			return false
		}
	}
	return true
}
