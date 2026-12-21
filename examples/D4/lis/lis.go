// Package lis finds the length of a longest increasing subsequence by patience sorting, and samples it for random
// permutations, for D4, Chapter 7.
//
// A random permutation of n is the order of n independent uniform values in [0, 1): with probability 1 they are
// distinct, and each of the n! orders is equally likely.
package lis

import (
	"math"
	"math/rand/v2"
	"slices"
	"sort"
)

// region patience
// Length gives the length of a longest strictly increasing subsequence of a. It deals the values onto piles from
// left to right: a value goes onto the leftmost pile whose top is at least the value, or starts a new pile on the
// right. The tops increase from left to right, and the number of piles is the answer.
func Length(a []float64) int {
	var tops []float64
	for _, x := range a {
		i := sort.SearchFloat64s(tops, x) // the first pile whose top is >= x
		if i == len(tops) {
			tops = append(tops, x)
		} else {
			tops[i] = x
		}
	}
	return len(tops)
}

// endregion

// Uniform gives n independent uniform values in [0, 1).
func Uniform(n int, rng *rand.Rand) []float64 {
	a := make([]float64, max(n, 0))
	for i := range a {
		a[i] = rng.Float64()
	}
	return a
}

// Stats samples L_n for the given number of random permutations of n and gives the mean, a median and the standard
// deviation. The median is the value at index samples/2 of the sorted sample. The generator of sample k is
// rand.NewPCG(seed, k). With samples < 1 it gives zeros.
func Stats(n, samples int, seed uint64) (mean, median, sd float64) {
	if samples < 1 {
		return 0, 0, 0
	}
	ls := make([]int, samples)
	for k := range ls {
		rng := rand.New(rand.NewPCG(seed, uint64(k)))
		ls[k] = Length(Uniform(n, rng))
	}
	sum, sq := 0.0, 0.0
	for _, l := range ls {
		sum += float64(l)
	}
	mean = sum / float64(samples)
	for _, l := range ls {
		sq += (float64(l) - mean) * (float64(l) - mean)
	}
	if samples > 1 {
		sd = math.Sqrt(sq / float64(samples-1))
	}
	slices.Sort(ls)
	return mean, float64(ls[samples/2]), sd
}
