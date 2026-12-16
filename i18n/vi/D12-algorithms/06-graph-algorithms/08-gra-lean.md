---
title: "Tính tới được trong Lean"
source: content/D12-algorithms/06-graph-algorithms/08-gra-lean.md
source_hash: "a3833a29"
translator: agent
reviewed_by: ""
---

## Đồ thị có hướng trong Mathlib {#sec:gra-lean-link link=F4}

Mục này nối chương với F4, và phần còn lại của sách không phụ thuộc vào nó. Mathlib có một cấu trúc `Digraph V` cho một đồ thị có hướng trên một kiểu `V` các đỉnh. Trường duy nhất của nó, `Adj : V → V → Prop`, cho biết những cặp nào là cung. Tính tới được là bao đóng phản xạ bắc cầu của quan hệ này, `Relation.ReflTransGen G.Adj`, và các hành trình có độ dài ít nhất 1 cho `Relation.TransGen G.Adj`. Đoạn mã định nghĩa một đồ thị trên bốn đỉnh với các cung $01, 12, 20, 23$.

```lean
def G : Digraph (Fin 4) where
  Adj u v := (u, v) ∈ [((0 : Fin 4), (1 : Fin 4)), (1, 2), (2, 0), (2, 3)]

instance : DecidableRel G.Adj := fun u v => by unfold G; infer_instance

example : Relation.ReflTransGen G.Adj 0 3 := by
  apply Relation.ReflTransGen.head (b := 1) (by decide)
  apply Relation.ReflTransGen.head (b := 2) (by decide)
  exact Relation.ReflTransGen.single (by decide)

example : Relation.TransGen G.Adj 0 0 :=
  .tail (.tail (.single (show G.Adj 0 1 by decide)) (show G.Adj 1 2 by decide))
    (show G.Adj 2 0 by decide)

example : ¬ G.Adj 3 0 := by decide

#check @Quiver.Path
-- @Quiver.Path : {V : Type u_2} → [Quiver V] → V → V → Type (max u_2 u_1)
```

`example` thứ nhất dựng hành trình $0, 1, 2, 3$ từng cung một: `head` đặt một cung vào trước một hành trình, và `single` là một hành trình gồm một cung. Mỗi cung được kiểm tra bằng `decide`, vì quan hệ thuộc một danh sách hữu hạn là quyết định được. `example` thứ hai là chu trình $0, 1, 2, 0$, dựng từ phía sau bằng `tail`. Mathlib cũng có `Quiver.Path`, một kiểu mà các phần tử là chính các hành trình, không chỉ là sự kiện có một hành trình tồn tại. Một chương trình trả về một đường đi, như các liên kết cha của @alg:gra-bellman-ford, khớp với kiểu này hơn.

## Tới được lẫn nhau

Chứng minh rằng $\leftrightarrow$ là một quan hệ tương đương trong @sec:gra-strong có ba dòng, và chứng minh trong Lean cũng vậy.

```lean
def Mutual {V : Type*} (G : Digraph V) (u v : V) : Prop :=
  Relation.ReflTransGen G.Adj u v ∧ Relation.ReflTransGen G.Adj v u

theorem mutual_equivalence {V : Type*} (G : Digraph V) : Equivalence (Mutual G) where
  refl _ := ⟨.refl, .refl⟩
  symm h := ⟨h.2, h.1⟩
  trans h k := ⟨h.1.trans k.1, k.2.trans h.2⟩
```

Trường `refl` dùng hành trình độ dài 0 theo cả hai chiều. Trường `symm` đổi chỗ hai hành trình. Trường `trans` nối các hành trình bằng `ReflTransGen.trans`, từ $u$ tới $v$ tới $w$ và từ $w$ tới $v$ tới $u$. Các lớp của `Mutual G` là các thành phần liên thông mạnh của @def:gra-strong-component. Định nghĩa `Mutual` và định lý là mới.

## Đồ thị vô hướng

Với một đồ thị vô hướng, Mathlib phát biểu các sự kiện của D1 cho `SimpleGraph`.

```lean
example {V : Type*} (H : SimpleGraph V) : Equivalence H.Reachable :=
  H.reachable_is_equivalence

example {V : Type*} (H : SimpleGraph V) (hc : H.Connected) (u v w : V) :
    H.dist u w ≤ H.dist u v + H.dist v w :=
  hc.dist_triangle

#check @SimpleGraph.dist
-- @SimpleGraph.dist : {V : Type u_1} → SimpleGraph V → V → V → ℕ
```

`SimpleGraph.Reachable` là tính tới được, một quan hệ tương đương mà các lớp của nó là các thành phần liên thông. `SimpleGraph.dist` đếm các cạnh của một hành trình ngắn nhất, tức khoảng cách mà tìm kiếm theo chiều rộng tìm ra (@thm:bfs-distance), và nó thỏa mãn bất đẳng thức tam giác trong một đồ thị liên thông. Mathlib không có khoảng cách có trọng số $\delta$ trên một `Digraph`, nên @thm:gra-bellman-ford và @thm:gra-floyd-warshall không được phát biểu trong Lean.

## Thuật toán Kahn và các mở rộng tuyến tính

Một chương trình trong Lean cũng có thể tính toán. Hàm `kahn` lặp lại bước của @alg:gra-kahn: nó chọn đỉnh còn lại đầu tiên mà không đỉnh còn lại nào có cung đi vào nó. Đối số `fuel` chặn số bước, để Lean chấp nhận phép đệ quy.

```lean
def kahn (n : ℕ) (arcs : List (ℕ × ℕ)) : List ℕ :=
  go n (List.range n) []
where
  go : ℕ → List ℕ → List ℕ → List ℕ
    | 0, _, out => out
    | fuel + 1, rest, out =>
      match rest.find? (fun v => arcs.all fun (u, w) => w != v || !rest.contains u) with
      | none => out
      | some v => go fuel (rest.erase v) (out ++ [v])

#eval kahn 6 [(0, 1), (0, 3), (1, 2), (3, 2), (3, 4), (2, 5), (4, 5)]
-- [0, 1, 3, 2, 4, 5]
#eval kahn 3 [(0, 1), (1, 2), (2, 1)]
-- [0]

example {α : Type*} (r : α → α → Prop) [IsPartialOrder α r] :
    ∃ s : α → α → Prop, IsLinearOrder α s ∧ r ≤ s :=
  extend_partialOrder r
```

Trên đồ thị của @fig:gra-kahn, với $a, \dots, f$ là $0, \dots, 5$, hàm cho thứ tự $a, b, d, c, e, f$ của hình. Trên đồ thị thứ hai, chu trình $1, 2, 1$ chặn đầu ra sau 0, như @prop:gra-kahn nói. Hàm này là mới và tính đúng của nó không được chứng minh ở đây. Đây là một phép tính trên hai đầu vào.

Tính tới được trong một đồ thị không chu trình là một [[partial-order|thứ tự bộ phận]], và một thứ tự tô pô là một thứ tự toàn phần mở rộng nó. Định lý `extend_partialOrder` của Mathlib nói rằng mọi thứ tự bộ phận $r$ mở rộng được thành một thứ tự tuyến tính $s$, với $r \le s$ như các quan hệ. Với một đồ thị không chu trình hữu hạn, đây là nửa tồn tại của @thm:gra-topological-sort. Chứng minh của Mathlib dùng bổ đề Zorn, và nó đúng cả với các tập vô hạn, nhưng nó không tính ra một thứ tự. Mathlib cũng có `LinearExtension α`, một kiểu mang một thứ tự tuyến tính như vậy. Các cận $O(n + m)$ của chương này không được phát biểu trong Lean.
