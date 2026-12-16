---
title: "Độ phức tạp trong Lean"
source: content/D12-algorithms/11-np-reductions/07-npc-lean.md
source_hash: "035e0efb"
translator: agent
reviewed_by: ""
---

## Bài toán và bộ kiểm chứng trong Lean {#sec:npc-lean-link link=F4}

Mục này nối chương với F4, và phần còn lại của sách không phụ thuộc vào nó. Một bài toán quyết định trên các xâu nhị phân là một vị từ trên các danh sách giá trị boolean. Đoạn mã định nghĩa `Problem` theo cách này và đưa ra các xâu đối xứng của @ex:npc-palindromes làm ví dụ. Một instance `DecidablePred` cho phép `decide` tính câu trả lời, nên Lean có thể tính giá trị của nó.

```lean
def Problem := List Bool → Prop

def Palindrome : Problem := fun w => w = w.reverse

instance : DecidablePred Palindrome := fun w => inferInstanceAs (Decidable (w = w.reverse))

#eval decide (Palindrome [true, false, false, true])
-- true
#eval ((List.range 16).filter fun n =>
    decide (Palindrome ((Nat.toDigits 2 n).map (· == '1')))).length
-- 7
```

Lần tính thứ hai viết $0, \dots, 15$ ở dạng nhị phân và đếm các xâu đối xứng trong số chúng: 0, 1, 11, 101, 111, 1001 và 1111.

Đoạn mã tiếp theo dựng một đồ thị trên năm đỉnh bằng `SimpleGraph.fromRel`, hàm này làm một quan hệ trở nên đối xứng và bỏ các khuyên. Hai đỉnh kề nhau khi tổng của chúng lẻ, và 0 và 2 cũng kề nhau. Hàm `verifyClique` là @alg:npc-verify-clique cho đồ thị này: nó kiểm tra độ dài, rằng các phần tử phân biệt, và rằng mọi cặp đều kề nhau.

```lean
def G : SimpleGraph (Fin 5) :=
  SimpleGraph.fromRel fun i j => (i.val + j.val) % 2 = 1 ∨ (i.val = 0 ∧ j.val = 2)

instance : DecidableRel G.Adj := fun i j =>
  decidable_of_iff _ (SimpleGraph.fromRel_adj _ i j).symm

def verifyClique (k : ℕ) (c : List (Fin 5)) : Bool :=
  c.length == k && c.Nodup && c.all fun u => c.all fun v => u == v || decide (G.Adj u v)

#eval verifyClique 3 [0, 1, 2]
-- true
#eval verifyClique 3 [0, 1, 3]
-- false

theorem verifyClique_sound (k : ℕ) (c : List (Fin 5)) (h : verifyClique k c = true) :
    G.IsNClique k c.toFinset := by
  simp only [verifyClique, Bool.and_eq_true, beq_iff_eq, decide_eq_true_eq, List.all_eq_true,
    Bool.or_eq_true] at h
  obtain ⟨⟨hk, hd⟩, ha⟩ := h
  refine ⟨fun u hu v hv huv => ?_, by rw [List.toFinset_card_of_nodup hd, hk]⟩
  rcases ha u (by simpa using hu) v (by simpa using hv) with h | h
  · exact absurd h huv
  · exact h

example : ¬ ∃ s : Finset (Fin 5), G.IsNClique 4 s := by decide
```

Định lý `verifyClique_sound` chứng minh rằng bộ kiểm chứng không bao giờ chấp nhận một chứng chỉ sai: nếu nó trả về `true`, các phần tử tạo thành một clique gồm $k$ đỉnh theo nghĩa của `SimpleGraph.IsNClique` trong Mathlib. Dòng cuối yêu cầu `decide` kiểm tra cả 32 tập con của các đỉnh, và nó chứng minh rằng đồ thị không có clique nào gồm 4 đỉnh. Đây là phép tìm kiếm qua mọi chứng chỉ của @thm:npc-np-in-exp, do kernel thực hiện.

## Thời gian đa thức và phép quy dẫn trong Mathlib

Mathlib có máy Turing ở một vài dạng. `Turing.TM0.Machine` là một máy một băng gần với @def:npc-turing-machine, và `Turing.TM2ComputableInPolyTime` nói rằng một máy với nhiều ngăn xếp tính một hàm trong một cận đa thức theo độ dài của đầu vào đã mã hóa. Các mã hóa của một kiểu bằng các xâu trên một bảng chữ cái hữu hạn là `Computability.Encoding`, trước đây là `Computability.FinEncoding`. Các lớp P và NP và các phép quy dẫn thời gian đa thức chưa có trong Mathlib. Đoạn mã định nghĩa các phép quy dẫn của @def:npc-reduction dựa trên `TM2ComputableInPolyTime` và chứng minh rằng mọi bài toán quy dẫn được về chính nó.

```lean
def PolyReducible (A B : Problem) : Prop :=
  ∃ f : List Bool → List Bool,
    Nonempty (Turing.TM2ComputableInPolyTime (fun w : List Bool => w) (fun w => w) f) ∧
    ∀ w, A w ↔ B (f w)

theorem PolyReducible.refl (A : Problem) : PolyReducible A A :=
  ⟨id, ⟨Turing.idComputableInPolyTime _⟩, fun _ => Iff.rfl⟩

example {p q r : ℕ → Prop} (h₁ : ManyOneReducible p q) (h₂ : ManyOneReducible q r) :
    ManyOneReducible p r :=
  h₁.trans h₂
```

Chứng minh của `PolyReducible.refl` dùng `Turing.idComputableInPolyTime`, máy của Mathlib cho hàm đồng nhất. Chứng minh của @thm:npc-reduction-transitive cần phép hợp thành của hai máy, việc này tốn công hơn. Mathlib có nó cho các phép quy dẫn nhiều-một của lý thuyết tính toán được, vốn cho phép mọi hàm tính được: `ManyOneReducible.trans` hợp thành chúng, như ví dụ cuối cho thấy.

Các sự kiện về đồ thị của @sec:npc-reductions có trong Mathlib. `SimpleGraph.isClique_compl` là @prop:npc-independent-clique cho các tập đỉnh, và `SimpleGraph.Walk.IsHamiltonianCycle` là chu trình Hamilton của @def:hamiltonian-cycle, dưới dạng một hành trình khép kín.

```lean
example {V : Type} (H : SimpleGraph V) (s : Set V) : Hᶜ.IsClique s ↔ H.IsIndepSet s :=
  SimpleGraph.isClique_compl H

example {V : Type} [DecidableEq V] (H : SimpleGraph V) (a : V) (p : H.Walk a a) :
    p.IsHamiltonianCycle → p.IsCycle :=
  fun h => h.isCycle
```

Với các thành phần này, một chứng minh trong Lean rằng một bài toán thuộc NP sẽ đưa ra một bộ kiểm chứng, một máy cho nó, và một cận cho số bước của nó. Các máy làm những chứng minh như vậy dài, và Mathlib chưa có chúng.
