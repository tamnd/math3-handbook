package dept

import (
	"fmt"
	"strings"
)

func run(k *Checker, t, a string) {
	err := k.Run(t, a)
	fmt.Println(strings.Join(k.Log, "\n"))
	if err != nil {
		fmt.Println(err)
	}
}

// A dependent function: the result type Vec (succ n) names the argument n.
func ExampleChecker_pi() {
	run(Vectors(), "λn v. cons n zero v", "Π(n : Nat). Vec n → Vec (succ n)")
	// Output:
	// check λn. λv. cons n zero v ⇐ Π(n : Nat). Vec n → Vec (succ n)
	//   check λv. cons n zero v ⇐ Vec n → Vec (succ n)
	//     check cons n zero v ⇐ Vec (succ n)
	//       infer cons n zero v ⇒ Vec (succ n)
	//         infer cons n zero ⇒ Vec n → Vec (succ n)
	//           infer cons n ⇒ Nat → Vec n → Vec (succ n)
	//             infer cons ⇒ Π(n' : Nat). Nat → Vec n' → Vec (succ n')
	//             check n ⇐ Nat
	//               infer n ⇒ Nat
	//               conv Nat ≡ Nat
	//           check zero ⇐ Nat
	//             infer zero ⇒ Nat
	//             conv Nat ≡ Nat
	//         check v ⇐ Vec n
	//           infer v ⇒ Vec n
	//           conv Vec n ≡ Vec n
	//       conv Vec (succ n) ≡ Vec (succ n)
}

// The polymorphic identity of System F, as a term of a Π-type over Type.
func ExampleChecker_identity() {
	run(Vectors(), "λA x. x", "Π(A : Type). A → A")
	// Output:
	// check λA. λx. x ⇐ Π(A : Type). A → A
	//   check λx. x ⇐ A → A
	//     check x ⇐ A
	//       infer x ⇒ A
	//       conv A ≡ A
}

// A dependent pair: the type of the second part is Vec of the first part.
func ExampleChecker_sigma() {
	run(Vectors(), "(one, cons zero zero nil)", "Σ(n : Nat). Vec n")
	// Output:
	// check (one, cons zero zero nil) ⇐ Σ(n : Nat). Vec n
	//   check one ⇐ Nat
	//     infer one ⇒ Nat
	//     conv Nat ≡ Nat
	//   check cons zero zero nil ⇐ Vec (succ zero)
	//     infer cons zero zero nil ⇒ Vec (succ zero)
	//       infer cons zero zero ⇒ Vec zero → Vec (succ zero)
	//         infer cons zero ⇒ Nat → Vec zero → Vec (succ zero)
	//           infer cons ⇒ Π(n : Nat). Nat → Vec n → Vec (succ n)
	//           check zero ⇐ Nat
	//             infer zero ⇒ Nat
	//             conv Nat ≡ Nat
	//         check zero ⇐ Nat
	//           infer zero ⇒ Nat
	//           conv Nat ≡ Nat
	//       check nil ⇐ Vec zero
	//         infer nil ⇒ Vec zero
	//         conv Vec zero ≡ Vec zero
	//     conv Vec (succ zero) ≡ Vec (succ zero)
}

// The projections of a variable p of a Σ-type.
func ExampleChecker_projections() {
	k := Vectors()
	if err := k.Declare("p", "Σ(n : Nat). Vec n"); err != nil {
		fmt.Println(err)
	}
	for _, t := range []string{"fst p", "snd p"} {
		k.Log = nil
		if _, err := k.Infer(P(t)); err != nil {
			fmt.Println(err)
		}
		fmt.Println(strings.Join(k.Log, "\n"))
	}
	// Output:
	// infer fst p ⇒ Nat
	//   infer p ⇒ Σ(n : Nat). Vec n
	// infer snd p ⇒ Vec (fst p)
	//   infer p ⇒ Σ(n : Nat). Vec n
}

// The conversion rule: the given type holds a β-redex.
func ExampleChecker_conversion() {
	run(Vectors(), "cons zero zero nil", "Vec ((λm. succ m : Nat → Nat) zero)")
	// Output:
	// nf Vec ((λm. succ m : Nat → Nat) zero) = Vec (succ zero)
	// check cons zero zero nil ⇐ Vec (succ zero)
	//   infer cons zero zero nil ⇒ Vec (succ zero)
	//     infer cons zero zero ⇒ Vec zero → Vec (succ zero)
	//       infer cons zero ⇒ Nat → Vec zero → Vec (succ zero)
	//         infer cons ⇒ Π(n : Nat). Nat → Vec n → Vec (succ n)
	//         check zero ⇐ Nat
	//           infer zero ⇒ Nat
	//           conv Nat ≡ Nat
	//       check zero ⇐ Nat
	//         infer zero ⇒ Nat
	//         conv Nat ≡ Nat
	//     check nil ⇐ Vec zero
	//       infer nil ⇒ Vec zero
	//       conv Vec zero ≡ Vec zero
	//   conv Vec (succ zero) ≡ Vec (succ zero)
}

// A pair that does not fit: the second part has the wrong length.
func ExampleChecker_fails() {
	run(Vectors(), "(zero, nil)", "Σ(n : Nat). Vec (succ n)")
	// Output:
	// check (zero, nil) ⇐ Σ(n : Nat). Vec (succ n)
	//   check zero ⇐ Nat
	//     infer zero ⇒ Nat
	//     conv Nat ≡ Nat
	//   check nil ⇐ Vec (succ zero)
	//     infer nil ⇒ Vec zero
	//     conv Vec zero ≢ Vec (succ zero)
	// dept: Vec zero and Vec (succ zero) are not convertible
}

// Normalization by evaluation on four terms.
func ExampleNormalize() {
	for _, s := range []string{
		"(λf x. f (f x)) (λy. succ y)",
		"λp. (snd p, fst p)",
		"(λx y. x) y",
		"fst ((λz. z), w) a",
	} {
		fmt.Printf("%s  ⇝  %s\n", s, Show(Normalize(P(s))))
	}
	// Output:
	// (λf x. f (f x)) (λy. succ y)  ⇝  λx. succ (succ x)
	// λp. (snd p, fst p)  ⇝  λp. (snd p, fst p)
	// (λx y. x) y  ⇝  λy'. y
	// fst ((λz. z), w) a  ⇝  a
}

// The four test terms on the eight corners of the λ-cube.
func ExampleTable() {
	fmt.Println("rule  (*,*) (□,*) (*,□) (□,□)")
	fmt.Println(strings.Join(Table(), "\n"))
	// Output:
	// rule  (*,*) (□,*) (*,□) (□,□)
	// λ→    yes   no    no    no
	// λ2    yes   yes   no    no
	// λω_   yes   no    no    yes
	// λω    yes   yes   no    yes
	// λP    yes   no    yes   no
	// λP2   yes   yes   yes   no
	// λPω_  yes   no    yes   yes
	// λC    yes   yes   yes   yes
}

// The types the cube tests get in λC.
func ExamplePTS_Infer() {
	c := Corner(true, true, true)
	for _, t := range CubeTests {
		a, err := c.Infer([][2]string{{"A", "*"}}, t)
		if err != nil {
			fmt.Println(err)
		}
		fmt.Printf("%s : %s\n", t, a)
	}
	_, err := Corner(false, false, false).Infer([][2]string{{"A", "*"}}, CubeTests[1])
	fmt.Println("λ→:", err)
	// Output:
	// λ(x : A). x : A → A
	// λ(B : *). λ(x : B). x : Π(B : *). B → B
	// λ(x : A). A : A → *
	// λ(B : *). B → B : * → *
	// λ→: no rule (□, *)
}

// Prop is impredicative and Type0 is not.
func ExampleLeanSorts() {
	l := LeanSorts()
	for _, t := range []string{"Π(P : Prop). P → P", "Π(A : Type0). A → A", "Π(A : Type0). Prop"} {
		a, err := l.Infer(nil, t)
		if err != nil {
			fmt.Println(err)
		}
		fmt.Printf("%s : %s\n", t, a)
	}
	// Output:
	// Π(P : Prop). P → P : Prop
	// Π(A : Type0). A → A : Type1
	// Π(A : Type0). Prop : Type1
}

// Leibniz equality and its reflexivity, with their types in λC and the
// corners that type them.
func ExampleCorner() {
	for _, t := range []string{
		"λ(A : *). λ(x : A). λ(y : A). Π(P : A → *). P x → P y",
		"λ(A : *). λ(x : A). λ(P : A → *). λ(h : P x). h",
	} {
		a, err := Corner(true, true, true).Infer(nil, t)
		if err != nil {
			fmt.Println(err)
		}
		var in []string
		for _, s := range Cube() {
			if _, err := s.Infer(nil, t); err == nil {
				in = append(in, s.Name)
			}
		}
		fmt.Printf("%s\n  : %s\n  in %s\n", t, a, strings.Join(in, ", "))
	}
	// Output:
	// λ(A : *). λ(x : A). λ(y : A). Π(P : A → *). P x → P y
	//   : Π(A : *). A → A → *
	//   in λC
	// λ(A : *). λ(x : A). λ(P : A → *). λ(h : P x). h
	//   : Π(A : *). Π(x : A). Π(P : A → *). P x → P x
	//   in λP2, λC
}
