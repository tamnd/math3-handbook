// Package inductive computes the stages of inductive definitions that are given by finitely many rules (Section 12.2 of
// F13). A rule says that its conclusion comes in when all its premises are in.
package inductive

import (
	"errors"
	"fmt"
)

// Rule has a list of premises and a conclusion. All are numbers from 0 to a bound that Stages gets.
type Rule struct {
	Premises   []int
	Conclusion int
}

// MaxElement is the largest bound that this package allows.
const MaxElement = 1_000_000

// Errors for wrong input.
var (
	ErrBound = errors.New("the bound is too small or too large")
	ErrRange = errors.New("a number of a rule is negative or larger than the bound")
)

// region stages

// Stages returns the stage of each element of the least set that is closed under the rules (def:impd-inductive-definition).
// A number that is not in the set is no key of the map. The time is the number of rounds times the number of rules.
func Stages(rules []Rule, bound int) (map[int]int, error) {
	if err := check(rules, bound); err != nil {
		return nil, err
	}
	stage := map[int]int{}
	for round := 0; ; round++ {
		var fresh []int // the conclusions that come in in this round
		for _, r := range rules {
			if _, in := stage[r.Conclusion]; !in && allIn(r.Premises, stage) {
				fresh = append(fresh, r.Conclusion)
			}
		}
		if len(fresh) == 0 {
			return stage, nil // a fixed point
		}
		for _, x := range fresh {
			stage[x] = round
		}
	}
}

// endregion

func allIn(list []int, stage map[int]int) bool {
	for _, x := range list {
		if _, in := stage[x]; !in {
			return false
		}
	}
	return true
}

func check(rules []Rule, bound int) error {
	if bound < 0 || bound > MaxElement {
		return fmt.Errorf("%d: %w", bound, ErrBound)
	}
	for i, r := range rules {
		for _, x := range append([]int{r.Conclusion}, r.Premises...) {
			if x < 0 || x > bound {
				return fmt.Errorf("rule %d, number %d: %w", i, x, ErrRange)
			}
		}
	}
	return nil
}

// Rumor returns the rules of Section 12.1 for the numbers up to the bound, which is at least 1: 1 is in, and n brings in
// 2n and 3n+1. A chain of calls never goes down, so the rules above the bound do not matter for the numbers up to it.
func Rumor(bound int) ([]Rule, error) {
	if bound < 1 || bound > MaxElement {
		return nil, fmt.Errorf("%d: %w", bound, ErrBound)
	}
	rules := []Rule{{nil, 1}}
	for n := 1; n <= bound; n++ {
		for _, m := range []int{2 * n, 3*n + 1} {
			if m <= bound {
				rules = append(rules, Rule{[]int{n}, m})
			}
		}
	}
	return rules, nil
}

// Accessible returns the rules for the accessible part of a relation on the numbers from 0 to len(below)-1. The list
// below[x] has the predecessors of x. So x comes in when all of them are in.
func Accessible(below [][]int) []Rule {
	var rules []Rule
	for x, list := range below {
		rules = append(rules, Rule{list, x})
	}
	return rules
}
