package unionfind

// Lists keeps each set as a list of its elements, and each element stores the name of its set.
// Relabels counts the names that unions change.
type Lists struct {
	name     []int
	members  [][]int
	Relabels int
}

// NewLists returns n one-element sets; the set of x has the name x.
func NewLists(n int) *Lists {
	l := &Lists{name: make([]int, n), members: make([][]int, n)}
	for x := range l.name {
		l.name[x] = x
		l.members[x] = []int{x}
	}
	return l
}

// Find returns the name of the set of x in one step.
func (l *Lists) Find(x int) int { return l.name[x] }

// Union joins the sets of x and y, and relabels the elements of the smaller set.
func (l *Lists) Union(x, y int) bool {
	// region lists
	a, b := l.name[x], l.name[y]
	if a == b {
		return false
	}
	if len(l.members[a]) < len(l.members[b]) { // relabel the smaller list
		a, b = b, a
	}
	for _, z := range l.members[b] {
		l.name[z] = a
		l.Relabels++
	}
	l.members[a] = append(l.members[a], l.members[b]...)
	l.members[b] = nil
	// endregion lists
	return true
}
