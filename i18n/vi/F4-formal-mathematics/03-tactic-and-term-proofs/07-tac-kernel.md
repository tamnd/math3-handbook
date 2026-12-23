---
title: Nhân kiểm tra kiểm tra những gì
source: content/F4-formal-mathematics/03-tactic-and-term-proofs/07-tac-kernel.md
source_hash: "f2f54501"
translator: agent
reviewed_by: ""
---

Lean là một chương trình lớn, và các tactic của nó còn lớn hơn. `simp`, `linarith` và `omega` là những chương trình dài do nhiều người viết, và một chương trình cỡ đó có lỗi. Vậy vì sao lại tin một chứng minh mà một tactic tìm ra? Câu trả lời là chính Lean cũng không tin tactic. Mục này cho thấy niềm tin được đặt vào đâu: vào nhân kiểm tra, thứ kiểm tra từng hạng thức chứng minh, và vào ba tiên đề.

## Từ mã nguồn đến hạng thức

Văn bản của một chứng minh đi qua nhiều giai đoạn trước khi trở thành một định lý. @fig:tac-pipeline cho thấy các giai đoạn đó.

::: figure fig:tac-pipeline {fig=f4-tac-pipeline width=1.0}
Con đường từ văn bản mã nguồn đến một định lý. Bộ phân tích cú pháp biến văn bản thành cú pháp, và bộ tinh chế biến cú pháp thành một hạng thức: nó điền các đối số ẩn, tìm các thể hiện và chạy các tactic. Nhân kiểm tra kiểm tra kiểu của hạng thức, và chỉ khi đó định lý mới đi vào môi trường. Chỉ nhân kiểm tra là được tin cậy.
:::

::: definition def:tac-elaboration (Sự tinh chế) {lean="none: a stage of the Lean system, not a declaration"}
**Sự tinh chế** là giai đoạn của Lean biến cú pháp của một khai báo thành một hạng thức của lý thuyết kiểu. Nó điền các đối số ẩn bằng phép hợp nhất, tìm các thể hiện của các lớp kiểu, chèn các phép ép kiểu, mở các ký hiệu, và chạy các tactic. Với một định lý, đầu ra của nó là một hạng thức chứng minh không có biến meta nào.
:::

Bộ tinh chế làm phần lớn công việc, và phần lớn Lean là bộ tinh chế. Mọi tactic của chương này chạy bên trong nó. Khi một tactic có lỗi, đầu ra của nó là một hạng thức sai, hoặc một hạng thức có kiểu không phải là mệnh đề. Bộ tinh chế không cần nhận ra điều này, vì đầu ra của nó đi tới nhân kiểm tra.

::: definition def:tac-proof-kernel (Nhân kiểm tra) {lean="none: a part of the Lean system, not a declaration"}
**Nhân kiểm tra** của Lean là chương trình kiểm tra mỗi khai báo trước khi nó đi vào môi trường. Với một định lý, nó tính kiểu của hạng thức chứng minh theo các quy tắc của lý thuyết kiểu ở Chương 2, và kiểm tra rằng kiểu này là mệnh đề, sai khác đẳng thức định nghĩa. Nó biết các quy tắc cho các dạng hạng thức, các kiểu quy nạp cùng hàm đệ quy nguyên thủy của chúng, các thương, và các khai báo trong môi trường. Nó không biết tactic, ký hiệu hay lớp kiểu.
:::

Nhân kiểm tra là một phần nhỏ của Lean, viết bằng C++, và nó ít khi thay đổi. Các quy tắc của nó là các quy tắc của @alg:typ-type-check, thêm vào kiểu phụ thuộc, vũ trụ, kiểu quy nạp và phép mở định nghĩa. Một công cụ tên là `lean4checker` cho các khai báo của một dự án chạy lại qua nhân kiểm tra, từ các tệp đã biên dịch, và những người khác đã viết các bộ kiểm tra độc lập cho cùng các hạng thức đó. Một hạng thức sai do một tactic dựng nên sẽ không qua được kiểm tra, và Lean báo lỗi tại khai báo.

::: remark rem:tac-de-bruijn (Tiêu chuẩn de Bruijn)
Một trợ lý chứng minh thỏa **tiêu chuẩn de Bruijn** khi mỗi chứng minh nó chấp nhận đều có thể được kiểm tra bởi một chương trình nhỏ, độc lập với phần còn lại của hệ thống. Barendregt và Wiedijk đặt tên tiêu chuẩn này theo de Bruijn, người có hệ Automath từ cuối những năm 1960 đã làm việc theo cách này [@barendregt2005; @debruijn1970]. Lean thỏa tiêu chuẩn đó, với nhân kiểm tra là chương trình nhỏ. Khi đó người dùng phải tin nhân kiểm tra và các tiên đề, chứ không phải bộ tinh chế, các tactic hay phần tự động hóa. Có thể thêm tactic mới vào Lean mà không gây rủi ro cho các chứng minh.
:::

## Một bộ máy nhỏ không cần được tin

Một bộ máy tactic cho ngôn ngữ nhỏ của Chương 2 cho thấy tiêu chuẩn này hoạt động. Chương trình `examples/F4/goals` giữ một danh sách các mục tiêu, mỗi mục tiêu có các giả thiết, đích và một lỗ được đánh số. Các tactic của nó lấp các lỗ bằng các mẩu hạng thức, như trong Mục 3.1, và bộ kiểm tra kiểu của @alg:typ-type-check là nhân kiểm tra của nó.

::: algorithm alg:tac-goal-engine (Một bộ máy tactic)
1. bắt đầu với một mục tiêu: ngữ cảnh rỗng, mệnh đề $B$ làm đích, và lỗ $0$; hạng thức là lỗ $0$
2. với mỗi tactic, tác động lên mục tiêu đầu tiên $\Gamma \vdash A$ có lỗ $n$:
3. | `intro x`: nếu $A$ là $A_1 \to A_2$, lấp $n$ bằng `fun (x : A₁) => ?m`, với một lỗ mới $m$, và thay mục tiêu bằng $\Gamma, x : A_1 \vdash A_2$ có lỗ $m$
4. | `apply f`: nếu $f : A_1 \to \dots \to A_k \to A$ trong $\Gamma$, lấp $n$ bằng $f\,?m_1 \dots ?m_k$, và thay mục tiêu bằng $k$ mục tiêu $\Gamma \vdash A_i$
5. | `exact t`: nếu $t$ có kiểu $A$ trong $\Gamma$, lấp $n$ bằng $t$, và bỏ mục tiêu đi
6. khi không còn mục tiêu nào, đặt các mẩu vào lỗ của chúng, bắt đầu từ lỗ $0$, và trả về hạng thức
7. kiểm tra hạng thức bằng bộ kiểm tra kiểu, và so sánh kiểu của nó với $B$
:::

Hai tactic thay đổi hình dạng của mục tiêu chỉ dài vài dòng mỗi cái. `Intro` đưa vế trái của một mũi tên vào ngữ cảnh. `Apply` bóc dần các mũi tên khỏi kiểu của `f` cho đến khi phần còn lại là đích, và tạo một mục tiêu cho mỗi đối số.

```go file=examples/F4/goals/goals.go region=intro-apply
// Intro turns a goal A -> B into the goal B with x : A in the context.
// The hole gets fun (x : A) => ?new.
func (s *State) Intro(x string) error {
    g, err := s.first()
    if err != nil {
        return err
    }
    if g.Target.Kind != "->" {
        return fmt.Errorf("intro: the target %s is not an implication", g.Target)
    }
    hyps := append(append([]Hyp{}, g.Hyps...), Hyp{x, g.Target.Left})
    ng, h := s.newGoal(hyps, g.Target.Right)
    s.fill[g.Hole] = stlc.Fun(x, g.Target.Left, h)
    s.Goals = append([]Goal{ng}, s.Goals[1:]...)
    return nil
}

// Apply uses a hypothesis f : A1 -> ... -> An -> B on a goal B. The hole
// gets f ?1 ... ?n, and the goals A1, ..., An take the place of the goal.
func (s *State) Apply(f string) error {
    g, err := s.first()
    if err != nil {
        return err
    }
    t, ok := g.lookup(f)
    if !ok {
        return fmt.Errorf("apply: unknown hypothesis %s", f)
    }
    term := stlc.Var(f)
    var goals []Goal
    for !stlc.Equal(t, g.Target) {
        if t.Kind != "->" {
            return fmt.Errorf("apply: %s does not end in %s", f, g.Target)
        }
        ng, h := s.newGoal(g.Hyps, t.Left)
        goals = append(goals, ng)
        term = stlc.App(term, h)
        t = t.Right
    }
    s.fill[g.Hole] = term
    s.Goals = append(goals, s.Goals[1:]...)
    return nil
}
```

Đây là chứng minh của @fig:tac-opening, chạy trong bộ máy. Nó in trạng thái sau ba lần đưa vào, rồi in hạng thức, rồi in kết quả kiểm tra.

```go file=examples/F4/goals/goals_test.go region=run
target := stlc.Arrow(stlc.Arrow(p, q), stlc.Arrow(stlc.Arrow(q, r), stlc.Arrow(p, r)))
s := Start(target)
s.Intro("hpq")
s.Intro("hqr")
s.Intro("hp")
fmt.Println(s)
s.Apply("hqr")
s.Apply("hpq")
s.Exact(stlc.Var("hp"))
term, _ := s.Term()
fmt.Println(Show(term))
a, err := stlc.Check(stlc.Context{}, term)
fmt.Println(a, err, stlc.Equal(a, target))
```

```text
hpq : (p -> q)
hqr : (q -> r)
hp : p
⊢ r
fun hpq => fun hqr => fun hp => hqr (hpq hp)
((p -> q) -> ((q -> r) -> (p -> r))) <nil> true
```

Trạng thái trông giống khung infoview, và hạng thức là hạng thức của Lean. Bộ máy còn có một tactic `Trust`, tactic này đóng một mục tiêu bằng một giả thiết và không kiểm tra gì. Đó là một lỗi cố ý. Dùng trên mục tiêu `r` với giả thiết `hq : q`, nó cho một hạng thức đúng kiểu, nhưng kiểu của nó không phải là mệnh đề:

```go file=examples/F4/goals/goals_test.go region=trust
target := stlc.Arrow(p, stlc.Arrow(q, r))
s := Start(target)
s.Intro("hp")
s.Intro("hq")
s.Trust("hq") // closes the goal r with hq : q, a bug
term, _ := s.Term()
a, err := stlc.Check(stlc.Context{}, term)
accepted := err == nil && stlc.Equal(a, target)
```

Hạng thức là `fun hp => fun hq => hq`, có kiểu $p \to q \to q$. Phép kiểm tra tìm ra kiểu này, so sánh nó với $p \to q \to r$, và bác bỏ chứng minh. Cả hai phần của phép kiểm tra đều quan trọng. Một nhân kiểm tra chỉ hỏi hạng thức có đúng kiểu hay không sẽ chấp nhận hạng thức này, vì lỗi đã tạo ra một chứng minh của một mệnh đề sai.

## Ba tiên đề

Nhân kiểm tra kiểm tra một hạng thức theo các quy tắc và môi trường. Môi trường chứa các định nghĩa, mà nhân kiểm tra kiểm tra, và các tiên đề, mà nó chấp nhận không cần kiểm tra. Mathlib dùng ba tiên đề, và Lean khai báo chúng trong thư viện lõi của mình:

```lean
#check @propext
#check @Quot.sound
#check @Classical.choice
```

```text
@propext : ∀ {a b : Prop}, (a ↔ b) → a = b
@Quot.sound : ∀ {α : Sort u_1} {r : α → α → Prop} {a b : α}, r a b → Quot.mk r a = Quot.mk r b
@Classical.choice : {α : Sort u_1} → Nonempty α → α
```

::: definition def:tac-standard-axioms (Các tiên đề chuẩn) {lean="none: three declarations of Lean core, checked by #check above"}
**Các tiên đề chuẩn** của Lean là ba tiên đề mà Mathlib dùng. `propext` nói rằng hai mệnh đề tương đương thì bằng nhau. `Quot.sound` nói rằng hai hạng thức có quan hệ $r$ thì có các lớp bằng nhau trong thương theo $r$. `Classical.choice` nhận một chứng minh rằng một kiểu không rỗng và cho một hạng thức của kiểu đó.
:::

Hai tiên đề đầu đúng trong cách đọc kiểu như tập hợp, và chúng làm cho đẳng thức hoạt động như trong lý thuyết tập hợp. Tính ngoại diên của hàm, mà @sec:tac-rewrite đã dùng, là một định lý chứng minh từ `Quot.sound`. Tiên đề thứ ba là tiên đề chọn ở dạng mạnh: nó chọn một phần tử của mỗi kiểu không rỗng, không cần thông tin nào khác. Nó là nguồn gốc của mọi logic cổ điển trong Lean.

::: proposition prop:tac-em-from-choice (Diaconescu) {lean="none: Lean core proves it as Classical.em; the proof is in F7"}
Từ `Classical.choice`, `propext` và tính ngoại diên của hàm, suy ra luật bài trung: với mỗi mệnh đề $p$, $p \vee \neg p$.
:::

Chứng minh dùng phép chọn để chọn một phần tử từ mỗi tập trong hai tập mệnh đề phụ thuộc vào $p$, rồi so sánh hai lựa chọn. F7 trình bày đầy đủ chứng minh này, và @exr:tac-diaconescu đi theo nó trong Lean. Lean chứng minh `Classical.em` theo cách này, nên luật bài trung không phải là một tiên đề của Lean: nó là một định lý của ba tiên đề.

## Đọc #print axioms

Lệnh `#print axioms t` liệt kê các tiên đề mà định lý `t` dùng, qua mọi bổ đề trong chứng minh của nó. F1, @sec:what-lean-checks đã dùng nó để tìm `sorry`. Đây là lệnh đó trên một số định lý của chương này và của Mathlib:

```lean
theorem F4.and_swap2 (p q : Prop) (h : p ∧ q) : q ∧ p := ⟨h.2, h.1⟩
#print axioms F4.and_swap2
theorem F4.funext_use : (fun x : ℕ => 0 + x) = (fun x => x) := by
  funext x
  simp
#print axioms F4.funext_use
#print axioms Nat.add_comm
#print axioms Nat.Prime.two_le
#print axioms Classical.em
#print axioms irrational_sqrt_two
```

```text
'F4.and_swap2' does not depend on any axioms
'F4.funext_use' depends on axioms: [propext, Quot.sound]
'Nat.add_comm' does not depend on any axioms
'Nat.Prime.two_le' depends on axioms: [propext]
'Classical.em' depends on axioms: [propext, Classical.choice, Quot.sound]
'irrational_sqrt_two' depends on axioms: [propext, Classical.choice, Quot.sound]
```

@fig:tac-axioms đặt các kết quả này vào một bảng. Chứng minh `F4.funext_use` dùng `Quot.sound` qua `funext`, và dùng `propext` qua một bổ đề mà `simp` dùng. Một chứng minh không dùng tiên đề nào là kiến thiết theo nghĩa chặt chẽ: nó là một phép tính. Phần lớn Mathlib dùng cả ba, vì Mathlib dùng luật bài trung thoải mái, như F1 đã làm. Danh sách cho biết những chứng minh nào là kiến thiết, và nó cho thấy `sorry` cùng mọi tiên đề khác mà một chứng minh đưa vào. Nó không cho biết mệnh đề có đúng là điều bạn muốn nói hay không.

::: figure fig:tac-axioms {fig=f4-tac-axioms width=1.0}
Các tiên đề được tám định lý dùng, theo báo cáo của `#print axioms`. Một chấm đặc nghĩa là định lý dùng tiên đề đó. Hai chứng minh không dùng tiên đề nào, và bốn chứng minh dùng cả ba. Hàng cuối, một chứng minh bằng `native_decide`, còn dùng một tiên đề đại diện cho mã đã biên dịch.
:::

## decide và native_decide

Một số mệnh đề có thể được quyết định bằng một phép tính: một mệnh đề về các số nhỏ, hoặc về một tập hữu hạn. Tactic `decide` tìm thể hiện `Decidable` của mệnh đề, và nhân kiểm tra tính nó ra `true`. Nhân kiểm tra làm việc này chậm, vì nó tính với các hạng thức, và nó chỉ chạy được với đầu vào nhỏ. Tactic `native_decide` biên dịch cùng phép tính đó ra mã máy rồi chạy.

```lean
theorem F4.prime_97 : Nat.Prime 97 := by decide
theorem F4.prime_big : Nat.Prime 1000003 := by native_decide
theorem F4.prime_norm : Nat.Prime 1000003 := by norm_num
#print axioms F4.prime_97
#print axioms F4.prime_big
#print axioms F4.prime_norm
```

```text
'F4.prime_97' depends on axioms: [propext, Classical.choice, Quot.sound]
'F4.prime_big' depends on axioms: [propext, Classical.choice, Quot.sound, F4.prime_big._native.native_decide.ax_1_1]
'F4.prime_norm' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Chứng minh bằng `native_decide` có một tiên đề mới. Nhân kiểm tra không chạy được mã máy, nên Lean thêm một tiên đề nói rằng phép tính đã biên dịch trả về `true`, và chứng minh dùng tiên đề đó. Tiên đề này đưa trình biên dịch, cùng mã mà nó gọi, vào phần được tin cậy của @fig:tac-pipeline. Chứng minh bằng `norm_num` không có tiên đề như vậy: nó dựng một chứng chỉ mà nhân kiểm tra kiểm tra, nên nó chỉ cần ba tiên đề chuẩn. Mathlib không chấp nhận `native_decide` trong các chứng minh của mình.

::: check chk:tac-kernel
1. Một tactic mới có lỗi, và nó tạo ra một hạng thức chứng minh sai. Điều gì xảy ra khi bạn dùng nó?
2. Vì sao bộ máy so sánh kiểu của hạng thức với mệnh đề, chứ không chỉ kiểm tra rằng hạng thức có một kiểu?
3. Một định lý dùng `Classical.choice`. Có suy ra được rằng chứng minh của nó không kiến thiết không?
:::
