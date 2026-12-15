package instances

// FailSearcher is a Searcher that also keeps a table of the goals that have
// no instance, so that it does not search for them again. It is the answer
// to the exercise cls-search-fails of Chapter 4.
type FailSearcher struct {
	Searcher
	failed map[string]bool
}

// region fails
// Search finds a derivation of goal. It remembers the goals that fail.
func (s *FailSearcher) Search(goal *Term) (*Node, bool) {
	if s.solved == nil {
		s.solved = map[string]bool{}
		s.failed = map[string]bool{}
	}
	return s.search(goal, 0)
}

func (s *FailSearcher) search(goal *Term, depth int) (*Node, bool) {
	key := goal.String()
	if s.solved[key] {
		return &Node{Goal: goal, Again: true}, true
	}
	if s.failed[key] {
		return nil, false
	}
	if depth > MaxDepth {
		return nil, false
	}
	for _, r := range s.Rules {
		sub := map[string]*Term{}
		if !match(r.Head, goal, sub) {
			continue
		}
		s.Tried++
		node := &Node{Goal: goal, Rule: r.Name}
		ok := true
		for _, need := range r.Needs {
			kid, found := s.search(subst(need, sub), depth+1)
			if !found {
				ok = false
				break
			}
			node.Kids = append(node.Kids, kid)
		}
		if ok {
			s.solved[key] = true
			return node, true
		}
	}
	s.failed[key] = true
	return nil, false
}

// endregion
