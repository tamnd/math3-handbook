---
title: Lời giải
source: content/F4-formal-mathematics/04-structures-and-classes/solutions.md
source_hash: "eb9b5016"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cls-structures
1. `F4.Point.mk 2 3`, `⟨2, 3⟩` và `{ x := 2, y := 3 }`, mỗi cách với kiểu `F4.Point` đã biết từ ngữ cảnh.
2. Hạng thức `⟨1, 2⟩` là `F4.Point.mk 1 2`, và phép chiếu `y` của một hàm tạo tính ra trường đó: `F4.Point.y (F4.Point.mk 1 2)` rút gọn thành `2`. Hai vế bằng nhau nhờ tính toán, nên `rfl` là một chứng minh.
3. Không. Hàm tạo cần một đối số thứ ba có kiểu `0 < 0`, và mệnh đề này sai, nên không tactic nào chứng minh được nó và không hạng thức nào có kiểu đó.
:::

::: answer chk:cls-subtypes
1. `F4.seven : {n : ℕ // n.Prime}`, mà Lean in ra là `{ n // Nat.Prime n }`, và `F4.seven.val : ℕ`.
2. Không. Kiểu con là một kiểu, một hạng thức của `Type`. Tập `{n : ℕ | n.Prime}` là một hạng thức của `Set ℕ`, tức là một vị từ trên `ℕ`. Một phần tử của tập là một số tự nhiên, và quan hệ thuộc là một mệnh đề về số đó. Một phần tử của kiểu con là một cặp gồm một số tự nhiên và một chứng minh.
3. Kết quả có kiểu `{k : ℕ // Even k}`, còn `m.val + n.val` có kiểu `ℕ`. Lean không có phép ép kiểu từ `ℕ` sang kiểu con, vì một phép ép kiểu không thể tạo ra chứng minh rằng số đó chẵn. Hàm phải tự đưa ra chứng minh.
:::

::: answer chk:cls-classes
1. Người gọi đưa `a`. Lean lấy `α` từ kiểu của `a`, bằng phép hợp nhất, và tìm đối số `[Double α]` bằng tìm kiếm thể hiện.
2. Lỗi `failed to synthesize instance of type class Double Float`. Lean đặt `α` là `Float` từ `1.5 : Float`, rồi tìm `Double Float` trong bảng. Chỉ `ℕ` và `String` có thể hiện, nên phép tìm kiếm thất bại.
3. `ℕ`. Không gì cố định kiểu của `x`, nên các chữ số `3` và `1` nhận thể hiện mặc định, là `ℕ`, và phép nhân làm cho `x` là một số tự nhiên. Lean in ra `fun x => x * 3 + 1 : ℕ → ℕ`.
:::

::: answer chk:cls-search
1. `Pi.module` cho mục tiêu, rồi cho ba thứ nó cần: `Ring.toSemiring`, `CommRing.toRing`, `Field.toCommRing` và `Real.instField` cho `Semiring ℝ`; `AddCommGroup.toAddCommMonoid` và `Ring.toAddCommGroup` cho `AddCommMonoid ℝ`, với `Ring ℝ` lấy từ bảng; và `Semiring.toModule` cho `Module ℝ ℝ`, với `Semiring ℝ` lấy từ bảng.
2. Quy tắc đầu tiên cho `AddCommMonoid ℕ` đòi `AddCommGroup ℕ`, quy tắc này đòi `Ring ℕ`, và phép tìm kiếm đó thất bại ở `Field ℕ`. Quy tắc kế tiếp đòi `Semiring ℕ`, và quy tắc đầu tiên của nó lại đòi `Ring ℕ`. Bảng chỉ giữ các mục tiêu đã giải được, nên thất bại của `Ring ℕ` không được ghi nhớ.
3. Một bổ đề phát biểu với một thể hiện không áp dụng được cho một mục tiêu phát biểu với thể hiện kia. Để áp dụng bổ đề, Lean phải hợp nhất hai thể hiện, và phép hợp nhất dùng đẳng thức định nghĩa, không dùng chứng minh. Lỗi cho thấy hai hạng thức in ra giống hệt nhau mà không hợp nhất được.
:::

::: answer chk:cls-hierarchy
1. Một thể hiện của `DivInvMonoid G`, chứa phép nhân, phần tử đơn vị, phép nghịch đảo, phép chia, các lũy thừa và các tiên đề của chúng, và chứng minh `inv_mul_cancel` rằng $a^{-1} a = 1$ với mỗi $a$.
2. `Module R M` chỉ cần một nửa vành `R`, nên một lớp bao gồm các môđun trên vành, các nhóm cộng xem như môđun trên `ℤ`, và các không gian vectơ, nơi `R` là một trường. Mỗi bổ đề về môđun được chứng minh một lần và đúng trong mỗi trường hợp. Một không gian vectơ là `Module K V` cùng `Field K`.
3. Bằng tìm kiếm thể hiện qua các phép chiếu tới các cấu trúc cha. Từ `AddCommGroup V` nó đi tới `AddCommMonoid V`, rồi tới `AddCommSemigroup V`, rồi tới `AddCommMagma V`. Mỗi bước là một thể hiện như `AddCommGroup.toAddCommMonoid`.
:::

::: answer chk:cls-coercions
1. Hai phép ép kiểu: `Nat.cast` từ `ℕ` sang `ℤ`, rồi `Int.cast` từ `ℤ` sang `ℚ`. Lean in ra `↑↑n`.
2. Mathlib có một thể hiện của `CoeFun` cho các ánh xạ tuyến tính, thông qua lớp `FunLike`. Ở chỗ cần một hàm, Lean chèn `DFunLike.coe f`, chính là trường `toFun` của cấu trúc.
3. Đúng khi $a \le b$. Nếu $a \le b$, cả hai vế đều là $b - a$. Nếu $a > b$, vế trái là phép ép kiểu của $0$, tức là $0$, còn vế phải là $b - a < 0$.
:::

::: answer chk:cls-decidable
1. Một Boolean `decide`, và một chứng minh `reflects_decide` rằng Boolean đó là `true` khi `p` đúng và `false` khi `p` sai.
2. Lượng từ có cận có một thể hiện kiểm tra lần lượt hai mươi số $n < 20$. Một lượng từ trên toàn bộ `ℕ` sẽ cần vô hạn phép kiểm tra, và Lean không có thể hiện cho nó.
3. Phép kiểm tra `x = 0` cần một thể hiện của `Decidable (x = 0)`, và thể hiện duy nhất là `Real.decidableEq`, đến từ tiên đề chọn và không có mã. Lean không biên dịch được `F4.f`, nên nó báo lỗi. Với `noncomputable`, Lean không tạo mã: định nghĩa vẫn là một hàm trong logic, và bạn có thể chứng minh các sự kiện về nó, nhưng không thể `#eval` nó.
:::

## Bài tập

::: solution exr:cls-point-frac
```lean
namespace F4
structure Interval where
  lo : ℝ
  hi : ℝ
  lo_le : lo ≤ hi
def I01 : Interval := ⟨0, 1, by norm_num⟩
def Interval.length (I : Interval) : ℝ := I.hi - I.lo
theorem Interval.length_nonneg (I : Interval) : 0 ≤ I.length := by
  unfold Interval.length
  linarith [I.lo_le]
structure PFrac where
  num : ℕ
  den : ℕ
  num_pos : 0 < num
  den_pos : 0 < den
def a₁ : PFrac := PFrac.mk 3 4 (by norm_num) (by norm_num)
def a₂ : PFrac := ⟨3, 4, by norm_num, by norm_num⟩
def a₃ : PFrac := { num := 3, den := 4, num_pos := by norm_num, den_pos := by norm_num }
end F4
```

Chứng minh của `length_nonneg` lấy trường `I.lo_le` ra khỏi khoảng và đưa nó cho `linarith`. Mỗi khoảng mang theo chứng minh này, nên bổ đề không cần giả thiết nào.
:::

::: solution exr:cls-add-zero
```lean
namespace F4
structure IVec where
  x : ℤ
  y : ℤ
deriving Repr
instance : Add IVec := ⟨fun v w => ⟨v.x + w.x, v.y + w.y⟩⟩
instance : Zero IVec := ⟨⟨0, 0⟩⟩
#eval (⟨1, 2⟩ + ⟨3, 4⟩ : IVec)
theorem IVec.add_zero' (v : IVec) : v + 0 = v := by
  show (⟨v.x + 0, v.y + 0⟩ : IVec) = v
  simp
theorem IVec.add_comm' (v w : IVec) : v + w = w + v := by
  show (⟨v.x + w.x, v.y + w.y⟩ : IVec) = ⟨w.x + v.x, w.y + v.y⟩
  rw [Int.add_comm v.x, Int.add_comm v.y]
end F4
```

```text
{ x := 4, y := 6 }
```

Mỗi `show` mở các thể hiện ra thành hàm tạo vô danh, vốn là chính chúng theo định nghĩa. Sau đó các chứng minh là về số nguyên. Trong chứng minh thứ nhất, `simp` bỏ `+ 0`, và quy tắc eta đóng `⟨v.x, v.y⟩ = v`.
:::

::: solution exr:cls-synth-five
```lean
#synth Mul ℤ
#synth LinearOrder ℝ
#synth CommRing ℤ
#synth Fintype Bool
#synth DecidableEq String
```

```text
Int.instMul
Real.linearOrder
Int.instCommRing
Bool.fintype
instDecidableEqString
```

`Int.instMul` cho phép nhân các số nguyên, mà mỗi dấu `*` giữa các số nguyên dùng tới. `Real.linearOrder` cho thứ tự của các số thực cùng các tiên đề của nó, và bổ đề rằng hai số bất kỳ so sánh được; `linarith` cần nó. `Int.instCommRing` cho các tiên đề vành của `ℤ`, mà `ring` cần. `Bool.fintype` cho danh sách hữu hạn các giá trị của `Bool`, mà `decide` dùng cho một phát biểu `∀ b : Bool, ...`. `instDecidableEqString` cho một phép kiểm tra đẳng thức các xâu, mà `if s = "a" then ... else ...` cần.
:::

::: solution exr:cls-read-print
(a) Dữ liệu là `One.one`, `Mul.mul` và `NPow.npow`. Năm trường còn lại là chứng minh: kiểu của chúng là các mệnh đề. (b) `NPow.npow` có giá trị mặc định `npowRecAuto`, lũy thừa bằng phép nhân lặp, và hai chứng minh `npow_zero` và `npow_succ` có giá trị mặc định `by intros; rfl`. (c) Các chứng minh `mul_assoc`, `one_mul` và `mul_one`. Thể hiện của `NPow M` được tìm bằng phép tìm kiếm, và `Monoid` nhận một thể hiện từ giá trị mặc định của nó; hai chứng minh cuối được tactic của chúng điền vào. (d) Một kiểu có thể có một phép lũy thừa nhanh hơn phép nhân lặp, như lũy thừa của các số tự nhiên trong thư viện lõi. Với một trường, thể hiện cho kiểu đó đặt hàm riêng của nó vào trường, và hai tiên đề bảo đảm rằng hàm đó khớp với định nghĩa. Đây là mẫu hình của @exr:cls-forgetful.
:::

::: solution exr:cls-subtype
```lean
def F4.double (n : ℕ) : {k : ℕ // Even k} := ⟨2 * n, even_two_mul n⟩
#eval (F4.double 21).val
```

```text
42
```

Định nghĩa `F4.bad` cần một chứng minh của `Even 3`, và `decide` tính thể hiện của `Decidable (Even 3)` ra `false`. Vậy nó báo rằng mệnh đề sai:

```text
error: Tactic `decide` proved that the proposition
  Even 3
is false
```
:::

::: solution exr:cls-complex
```lean
@[ext] structure F4.Complex' where
  re : ℝ
  im : ℝ
namespace F4.Complex'
instance : Zero Complex' := ⟨⟨0, 0⟩⟩
instance : One Complex' := ⟨⟨1, 0⟩⟩
instance : Add Complex' := ⟨fun z w => ⟨z.re + w.re, z.im + w.im⟩⟩
instance : Neg Complex' := ⟨fun z => ⟨-z.re, -z.im⟩⟩
instance : Mul Complex' := ⟨fun z w => ⟨z.re * w.re - z.im * w.im, z.re * w.im + z.im * w.re⟩⟩
def i : Complex' := ⟨0, 1⟩
example : i * i = -1 := by
  ext
  · show (0 : ℝ) * 0 - 1 * 1 = -1
    norm_num
  · show (0 : ℝ) * 1 + 1 * 0 = -0
    norm_num
end F4.Complex'
```

`ext` tách phương trình thành hai phần, nhờ bổ đề mà thuộc tính đã tạo ra. Mỗi `show` phát biểu một phần sau khi các thể hiện được mở ra, và `norm_num` tính nó.
:::

::: solution exr:cls-zmod5
```lean
structure F4.Z5 where
  val : Fin 5
deriving DecidableEq, Fintype
namespace F4.Z5
instance : Mul Z5 := ⟨fun a b => ⟨a.val + b.val⟩⟩
instance : One Z5 := ⟨⟨0⟩⟩
instance : Inv Z5 := ⟨fun a => ⟨-a.val⟩⟩
instance : Group Z5 := Group.ofLeftAxioms (by decide) (by decide) (by decide)
end F4.Z5
#eval ((⟨3⟩ : F4.Z5) * ⟨4⟩).val
```

```text
2
```

Mỗi tiên đề là một phát biểu `∀ a b c : Z5, ...` về một kiểu hữu hạn có phép kiểm tra đẳng thức. Thể hiện `Fintype Z5` cho danh sách năm giá trị, và `DecidableEq Z5` cho phép kiểm tra, nên phát biểu là quyết định được, và `decide` kiểm tra $125$ trường hợp của tính kết hợp và $5$ trường hợp của mỗi tiên đề còn lại. Tích của `⟨3⟩` và `⟨4⟩` là $3 + 4 = 7 = 2$ trong `Fin 5`.
:::

::: solution exr:cls-push-cast
```lean
example (n : ℕ) : (n : ℝ) * 2 = ((2 * n : ℕ) : ℝ) := by push_cast; ring
example (n : ℕ) : (((n + 1) ^ 2 : ℕ) : ℝ) = (n : ℝ) ^ 2 + 2 * n + 1 := by push_cast; ring
```

`push_cast` biến các phép ép kiểu của tích, tổng và lũy thừa thành tích, tổng và lũy thừa của các phép ép kiểu, và `ring` đóng phần còn lại. Với `((n - 1 : ℕ) : ℝ) = n - 1` không có bổ đề như vậy, vì phát biểu sai khi $n = 0$: vế trái là $0$ còn vế phải là $-1$. Với một giả thiết `h : 1 ≤ n`, `push_cast [h]` dùng được.
:::

::: solution exr:cls-decidable-pred
`List.filter` nhận một hàm vào `Bool`. Lean biến một vị từ thành một hàm như vậy bằng `decide`, nhưng chỉ khi nó tìm được một thể hiện của `Decidable`. Khi không có, nó báo rằng các kiểu không khớp:

```text
def F4.IsSmall (n : ℕ) : Prop := n < 10
#eval (List.range 15).filter F4.IsSmall
```

```text
error: Application type mismatch: The argument
  F4.IsSmall
has type
  ℕ → Prop
but is expected to have type
  ℕ → Bool
in the application
  List.filter F4.IsSmall
```

Tìm kiếm thể hiện không mở định nghĩa của `F4.IsSmall`, nên nó không thấy `n < 10`. Thể hiện nói cho nó biết:

```lean
def F4.IsSmall (n : ℕ) : Prop := n < 10
instance : DecidablePred F4.IsSmall := fun n => inferInstanceAs (Decidable (n < 10))
#eval F4.IsSmall 7
example : F4.IsSmall 7 := by decide
#eval (List.range 15).filter F4.IsSmall
```

```text
true
[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
```

`inferInstanceAs` tìm một thể hiện của `Decidable (n < 10)` và gán cho nó kiểu `Decidable (F4.IsSmall n)`, vốn là cùng một kiểu sau khi mở định nghĩa.
:::

::: solution exr:cls-coefun
```lean
structure F4.Affine where
  a : ℝ
  b : ℝ
instance : CoeFun F4.Affine (fun _ => ℝ → ℝ) := ⟨fun f x => f.a * x + f.b⟩
example : (⟨2, 1⟩ : F4.Affine) 3 = 7 := by
  show (2 : ℝ) * 3 + 1 = 7
  norm_num
set_option pp.coercions false in
#check fun (f : F4.Affine) => f 3
```

```text
fun f => (fun x => f.a * x + f.b) (OfNat.ofNat 3) : F4.Affine → ℝ
```

Đối số thứ hai của `CoeFun` cho kiểu của hàm ứng với mỗi giá trị; ở đây nó là `ℝ → ℝ` với mọi giá trị. Lean chèn hàm của thể hiện vào trước `3`, và mở nó ra trong kết quả, vì thể hiện là một hàm thông thường chứ không phải một phép chiếu như `DFunLike.coe`.
:::

::: solution exr:cls-search-fails
Một bảng thứ hai giữ các mục tiêu đã thất bại. Phép tìm kiếm xem bảng này trước khi thử các quy tắc, và thêm một mục tiêu vào đó khi không quy tắc nào dùng được:

```go file=examples/F4/instances/fails.go region=fails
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
```

```go file=examples/F4/instances/fails_test.go region=fails-run
s := &FailSearcher{Searcher: Searcher{Rules: table}}
node, _ := s.Search(C("AddCommMonoid", nat))
node.Print(os.Stdout)
fmt.Println("rules tried:", s.Tried)
```

```text
AddCommMonoid ℕ  by Semiring.toAddCommMonoid
  Semiring ℕ  by CommSemiring.toSemiring
    CommSemiring ℕ  by Nat.instCommSemiring
rules tried: 8
```

Bây giờ phép tìm kiếm thử $8$ quy tắc thay cho $10$: lần ghé thăm thứ hai tới `Ring ℕ` không tốn gì, và vì vậy các quy tắc `CommRing.toRing` và `Field.toCommRing` không được thử lại. Phép thử `TestFailSame` kiểm tra rằng các câu trả lời không đổi trên sáu mục tiêu.

Có, nó có thể. Khi có một chu trình, phép tìm kiếm có thể đi vòng quanh chu trình cho tới cận độ sâu, và gặp một mục tiêu $G$ ở đó lần đầu tiên. Nếu một mục tiêu mà $G$ cần nằm dưới cận, nhánh đó bị cắt, và $G$ bị đánh dấu là thất bại, dù $G$ có một dẫn xuất. Khi đó mỗi lần tìm $G$ về sau, ở bất kỳ độ sâu nào, đều thất bại. Phép tìm kiếm thường không mắc lỗi này, vì nó tìm lại $G$. Lean 4 không cần cận độ sâu cho các chu trình. Nó giữ một bảng các mục tiêu đã bắt đầu. Khi một nhánh quay lại một mục tiêu đã bắt đầu, nó chờ các câu trả lời của mục tiêu đó thay vì đi vòng quanh chu trình một lần nữa [@selsam2020].
:::

::: solution exr:cls-monoid-class
```lean
class F4.MonoidC (α : Type) where
  op : α → α → α
  e : α
  op_assoc : ∀ a b c, op (op a b) c = op a (op b c)
  e_op : ∀ a, op e a = a
  op_e : ∀ a, op a e = a
instance (β : Type) : F4.MonoidC (List β) where
  op := List.append
  e := []
  op_assoc := List.append_assoc
  e_op := List.nil_append
  op_e := List.append_nil
theorem F4.MonoidC.e_unique {α : Type} [F4.MonoidC α] (f : α) (h : ∀ a, F4.MonoidC.op f a = a) :
    f = F4.MonoidC.e := by
  calc f = F4.MonoidC.op f F4.MonoidC.e := (F4.MonoidC.op_e f).symm
    _ = F4.MonoidC.e := h _
#check F4.MonoidC.e_unique (α := List ℕ)
```

```text
F4.MonoidC.e_unique : ∀ (f : List ℕ), (∀ (a : List ℕ), F4.MonoidC.op f a = a) → f = F4.MonoidC.e
```

Chứng minh giống như trên giấy: $f = f e = e$. Nó chỉ dùng các trường của lớp, nên đúng với mỗi thể hiện, và với các danh sách Lean tự tìm ra thể hiện.
:::

::: solution exr:cls-module-q2
```lean
@[instance_reducible]
def F4.myModule : Module ℚ (Fin 2 → ℚ) where
  smul c v := fun i => c * v i
  one_smul v := by funext i; exact one_mul (v i)
  mul_smul c d v := by funext i; exact mul_assoc c d (v i)
  smul_zero c := by funext i; exact mul_zero c
  smul_add c v w := by funext i; exact mul_add c (v i) (w i)
  add_smul c d v := by funext i; exact add_mul c d (v i)
  zero_smul v := by funext i; exact zero_mul (v i)
example : F4.myModule = Pi.Function.module (Fin 2) ℚ ℚ := rfl
```

Mỗi tiên đề là một phương trình giữa các hàm, nên `funext` đưa nó về một phương trình giữa các số hữu tỉ tại mỗi `i`, đó là một tiên đề của trường `ℚ`. Hai giá trị bằng nhau theo `rfl`. Phép nhân vô hướng của Mathlib là cùng hàm `fun i => c * v i`, và các chứng minh bằng nhau vì hai chứng minh bất kỳ của một mệnh đề bằng nhau theo định nghĩa. Vậy thể hiện của Mathlib, mà tìm kiếm thể hiện dựng bằng `Pi.Function.module`, chính là môđun của A1 với các phép toán theo từng thành phần.
:::

::: solution exr:cls-diamond
```lean
example : (AddCommGroup.toIntModule ℤ) = Semiring.toModule := by rfl
#check (inferInstance : Subsingleton (Module ℤ ℤ))
```

```text
inferInstance : Subsingleton (Module ℤ ℤ)
```

`rfl` đúng vì cả hai phép nhân vô hướng đều rút gọn thành phép nhân của `ℤ`. Không cần tính toán: một môđun trên `ℤ` được xác định bởi phép cộng của nó, vì $1 \cdot x = x$, và $n \cdot x$ với $n > 0$ là $x + \dots + x$ theo luật phân phối, và $(-n) \cdot x = -(n \cdot x)$. Vậy hai cấu trúc `ℤ`-môđun bất kỳ trên cùng một nhóm cộng là bằng nhau, và Mathlib có điều này dưới dạng thể hiện `Subsingleton (Module ℤ M)`. Điều này cho một chứng minh đẳng thức, không phải một đẳng thức định nghĩa, mà Lean cần cái sau để hợp nhất; đó là lý do các thể hiện được dựng sao cho `rfl` dùng được.
:::

::: solution exr:cls-bundled
```lean
example (f g : ℝ → ℝ) (hf : IsLinearMap ℝ f) (hg : IsLinearMap ℝ g) :
    IsLinearMap ℝ (fun x => f x + g x) := by
  constructor
  · intro x y
    rw [hf.map_add, hg.map_add]
    ring
  · intro c x
    rw [hf.map_smul, hg.map_smul, smul_add]
example (f g : ℝ →ₗ[ℝ] ℝ) : ℝ →ₗ[ℝ] ℝ := f + g
example (f g : ℝ →ₗ[ℝ] ℝ) (x : ℝ) : (f + g) x = f x + g x := rfl
```

Dạng không đóng gói cần một chứng minh cả hai quy tắc cho tổng. Ở dạng đóng gói, `f + g` đã là một ánh xạ tuyến tính: Mathlib có một thể hiện của `Add (ℝ →ₗ[ℝ] ℝ)`, và chứng minh hai quy tắc nằm bên trong thể hiện đó, được viết một lần cho mọi môđun. Giá trị của tổng tại `x` đúng theo `rfl`, vì thể hiện định nghĩa hàm của `f + g` là `fun x => f x + g x`.
:::

::: solution exr:cls-forgetful
Mỗi vị nhóm cộng giao hoán `M` là một môđun trên `ℕ`, với $n \cdot x = x + \dots + x$. Với `M = ℤ` có một môđun thứ hai trên `ℕ`: vành `ℤ` là một môđun trên chính nó, và `ℕ` tác động qua phép ép kiểu, $n \cdot x = \uparrow n \cdot x$. Cả hai thể hiện đều có trong Mathlib, và mỗi bổ đề về môđun trên `ℕ` có thể gặp bất kỳ thể hiện nào trong hai. Vậy chúng phải bằng nhau theo định nghĩa.

Nếu bội được định nghĩa từ phép cộng, bằng đệ quy theo $n$, thể hiện thứ nhất sẽ tính $x + \dots + x$, còn thể hiện thứ hai sẽ tính một tích. Hai giá trị bằng nhau nhờ một chứng minh quy nạp, chứ không theo định nghĩa. Trường `nsmul` sửa điều này. Thể hiện của `AddMonoid ℤ` đặt phép nhân các số nguyên vào trường đó, và môđun trên `ℕ` dùng trường đó. Khi đó cả hai con đường cho cùng một hàm:

```lean
#check @NSMul.nsmul
example (n : ℕ) (x : ℤ) : n • x = n * x := nsmul_eq_mul n x
example : (AddCommMonoid.toNatModule : Module ℕ ℤ) = Semiring.toModule.compHom ℤ (Nat.castRingHom ℤ) := by
  exact Subsingleton.elim _ _
```

```text
@NSMul.nsmul : {M : Type u_1} → [self : NSMul M] → ℕ → M → M
```

Ví dụ cuối cho thấy hai thể hiện bằng nhau nhờ `Subsingleton.elim`, vì một môđun trên `ℕ` chỉ có một giá trị. Các tiên đề `nsmul_zero` và `nsmul_succ` của lớp làm cho mỗi giá trị của trường khớp với phép cộng lặp. Đây là thừa kế quên [@affeldt2020]: phép chiếu từ một vành tới một vị nhóm cộng quên cấu trúc và giữ lại dữ liệu, và không dựng gì mới. Mathlib dùng cùng mẫu hình này cho `zsmul`, cho `npow`, và cho các phép ép kiểu `natCast` và `intCast` [@mathlib2020].
:::

::: solution exr:cls-outparam
```lean
class F4.Container (C : Type) (E : outParam Type) where
  elems : C → List E
instance : F4.Container String Char := ⟨String.toList⟩
#eval F4.Container.elems "abc"
```

```text
['a', 'b', 'c']
```

Không có `outParam`, cùng lệnh `#eval` đó thất bại:

```text
class F4.Container2 (C : Type) (E : Type) where
  elems : C → List E
instance : F4.Container2 String Char := ⟨String.toList⟩
#eval F4.Container2.elems "abc"
```

```text
error: typeclass instance problem is stuck
  F4.Container2 String ?m.3

Note: Lean will not try to resolve this typeclass instance problem because the second type argument to `F4.Container2` is a metavariable. This argument must be fully determined before Lean will try to resolve the typeclass.

Hint: Adding type annotations and supplying implicit arguments to functions can give Lean more information for typeclass resolution. For example, if you have a variable `x` that you intend to be a `Nat`, but Lean reports it as having an unresolved type like `?m`, replacing `x` with `(x : Nat)` can get typeclass resolution un-stuck.
```

Lean chờ cho tới khi mỗi đối số của một lớp đã được biết rồi mới tìm kiếm, trừ khi đối số đó là một đầu ra. Với `outParam`, phép tìm kiếm bắt đầu khi `E` chưa biết, và thể hiện cố định nó thành `Char`. Không có nó, kiểu của kết quả phải đến từ chỗ khác, như trong `(F4.Container2.elems "abc" : List Char)`, cách này dùng được. Trong `HAdd α β γ`, kiểu `γ` của tổng là một đầu ra vì cùng lý do đó. Trong `a + b`, kiểu của `a` và `b` đã biết, và thể hiện nói kiểu của tổng là gì.
:::
