package weyl

import (
	"fmt"
	"strconv"
	"strings"
)

// Patterns calls visit for each pattern of Gelfand and Tsetlin with the given
// top row. The rows have the lengths n, n-1, ..., 1.
//
// region patterns
func Patterns(top []int, visit func(rows [][]int)) {
	var extend func(rows [][]int)
	extend = func(rows [][]int) {
		above := rows[len(rows)-1]
		if len(above) == 1 {
			visit(rows)
			return
		}
		row := make([]int, len(above)-1)
		var fill func(k int)
		fill = func(k int) {
			if k == len(row) {
				extend(append(rows, row))
				return
			}
			for row[k] = above[k+1]; row[k] <= above[k]; row[k]++ {
				fill(k + 1)
			}
		}
		fill(0)
	}
	extend([][]int{top})
}

// endregion

// PatternWeight returns the exponents of z_1, ..., z_n: the sum of the row of
// length k minus the sum of the row of length k-1.
func PatternWeight(rows [][]int) []int {
	n := len(rows)
	w := make([]int, n)
	below := 0
	for k := 1; k <= n; k++ {
		s := 0
		for _, x := range rows[n-k] {
			s += x
		}
		w[k-1] = s - below
		below = s
	}
	return w
}

// Power returns the multiplicities of the irreducible parts of the k-th tensor
// power of C^n under U(n). The keys are partitions, written like "2 1 0".
func Power(n, k int) map[string]int {
	level := map[string]int{key(make([]int, n)): 1}
	for ; k > 0; k-- {
		next := map[string]int{}
		for s, m := range level {
			lambda := partition(s)
			for j := range lambda {
				if j == 0 || lambda[j-1] > lambda[j] {
					lambda[j]++
					next[key(lambda)] += m
					lambda[j]--
				}
			}
		}
		level = next
	}
	return level
}

// Moment returns the mean of |tr g|^(2k) over U(n).
func Moment(n, k int) int {
	sum := 0
	for _, m := range Power(n, k) {
		sum += m * m
	}
	return sum
}

func key(lambda []int) string { return strings.Trim(fmt.Sprint(lambda), "[]") }

func partition(s string) []int {
	var lambda []int
	for _, f := range strings.Fields(s) {
		x, err := strconv.Atoi(f)
		if err != nil {
			panic(err)
		}
		lambda = append(lambda, x)
	}
	return lambda
}
