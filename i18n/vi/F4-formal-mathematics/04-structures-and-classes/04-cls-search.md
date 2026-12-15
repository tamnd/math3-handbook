---
title: Tìm kiếm thể hiện
source: content/F4-formal-mathematics/04-structures-and-classes/04-cls-search.md
source_hash: "1967d7bb"
translator: agent
reviewed_by: ""
---

Khi thiếu một đối số trong dấu ngoặc vuông, Lean đi tìm nó. Mục này nói Lean tìm như thế nào, và điều gì có thể sai. Lệnh `#synth` chạy phép tìm kiếm và in ra giá trị mà nó tìm được.

```lean
#synth Add ℕ
#synth Add ℝ
#synth Field ℚ
#synth Module ℝ (Fin 3 → ℝ)
#synth Ring (Matrix (Fin 2) (Fin 2) ℝ)
```

```text
instAddNat
Real.instAdd
Rat.instField
Pi.Function.module (Fin 3) ℝ ℝ
Matrix.instRing
```

Ba kết quả đầu là các thể hiện có trong bảng, mỗi thể hiện được khai báo cho một kiểu. Kết quả thứ tư thì không: không có thể hiện nào được khai báo cho `Fin 3 → ℝ`. Lean dựng nó từ một thể hiện có đối số, `Pi.Function.module`, thể hiện này tạo một môđun các hàm từ một môđun các giá trị. Hạng thức `inferInstance` chạy cùng phép tìm kiếm đó bên trong một hạng thức, như trong `(inferInstance : Add ℕ)`.

## Phép tìm kiếm

Một thể hiện có thể có các đối số thể hiện của riêng nó. `Pi.Function.module` cho `Module R (I → M)` với mỗi `R`, `I` và `M`, khi nó nhận được `Semiring R`, `AddCommMonoid M` và `Module R M`. Vậy một thể hiện là một quy tắc: kiểu của nó nói nó cho gì và nó cần gì, và **tìm kiếm thể hiện** nối các quy tắc như vậy thành chuỗi.

::: definition def:cls-instance-search (Tìm kiếm thể hiện) {lean="none: a procedure of the elaborator, not a declaration"}
Để tìm một thể hiện cho một mục tiêu lớp $G$, Lean thử các thể hiện có kết quả có thể làm cho bằng $G$, từ thể hiện khai báo sau cùng tới thể hiện đầu tiên, xét độ ưu tiên trước. Với một thể hiện có đối số thể hiện, nó lần lượt tìm từng đối số. Nếu một đối số không có thể hiện, Lean quay lui và thử thể hiện kế tiếp cho $G$. Lean giữ một bảng các mục tiêu đã giải và các mục tiêu đã bắt đầu, để mỗi mục tiêu chỉ được giải một lần.
:::

Tùy chọn `trace.Meta.synthInstance` cho thấy phép tìm kiếm. Với `Add ℕ` nó ngắn:

```lean
set_option trace.Meta.synthInstance true in
#synth Add ℕ
```

```text
instAddNat
[Meta.synthInstance] ✅️ Add ℕ
  [Meta.synthInstance] ✅️ new goal Add ℕ
    [Meta.synthInstance.instances] #[@AddZero.toAdd, @Lean.Grind.AddCommMonoid.toAdd, @Lean.Grind.Semiring.toAdd, @AddSemigroup.toAdd, @AddCommMagma.toAdd, @Distrib.toAdd, instAddNat]
  [Meta.synthInstance.apply] ✅️ apply instAddNat to Add ℕ
    [Meta.synthInstance.tryResolve] ✅️ Add ℕ ≟ Add ℕ
    [Meta.synthInstance.answer] ✅️ Add ℕ
  [Meta.synthInstance] result instAddNat
```

Có bảy thể hiện có thể cho `Add ℕ`. Sáu trong số đó là phép chiếu từ các lớp lớn hơn, như `AddSemigroup.toAdd`, và mỗi phép chiếu sẽ khởi động một phép tìm kiếm thể hiện cho lớp lớn hơn. Lean thử danh sách từ cuối, nên `instAddNat` được thử đầu tiên, và nó không cần gì. Với một mục tiêu khó hơn, vết tìm kiếm dài tới hàng trăm dòng.

Bảng các mục tiêu là thay đổi mà Lean 4 đưa vào phép tìm kiếm này [@selsam2020]. Không có nó, một mục tiêu mà nhiều con đường cùng đi tới sẽ được giải lại trên mỗi con đường, và một chu trình thể hiện, như hai lớp mỗi lớp cho lớp kia, làm phép tìm kiếm lặp mãi.

Chương trình `examples/F4/instances` thực hiện phép tìm kiếm này trên một bảng quy tắc nhỏ. Một hạng thức là một đầu với các đối số, và một đầu bắt đầu bằng `?` là một biến của một quy tắc.

::: algorithm alg:cls-instance-search (Tìm kiếm thể hiện)
1. nếu mục tiêu $G$ có trong bảng các mục tiêu đã giải, trả về nó
2. với mỗi quy tắc $r$ theo thứ tự:
3. | khớp đầu của $r$ với $G$; nếu không khớp, chuyển sang quy tắc kế tiếp
4. | với mỗi mục tiêu mà $r$ cần, sau khi thay các biến của phép khớp vào, tìm nó bằng chính thủ tục này
5. | nếu mọi phép tìm đều thành công, đưa $G$ vào bảng, và trả về $r$ cùng các dẫn xuất cho các mục tiêu của nó
6. báo rằng $G$ không có thể hiện
:::

Các quy tắc của phép thử là một bảng đồ chơi, với tên theo kiểu của Mathlib:

```go file=examples/F4/instances/instances_test.go region=table
var table = []Rule{
    {"Real.instField", C("Field", real), nil},
    {"Rat.instField", C("Field", rat), nil},
    {"Int.instCommRing", C("CommRing", ints), nil},
    {"Field.toCommRing", C("CommRing", r), []*Term{C("Field", r)}},
    {"CommRing.toRing", C("Ring", r), []*Term{C("CommRing", r)}},
    {"Nat.instCommSemiring", C("CommSemiring", nat), nil},
    {"Ring.toSemiring", C("Semiring", r), []*Term{C("Ring", r)}},
    {"CommSemiring.toSemiring", C("Semiring", r), []*Term{C("CommSemiring", r)}},
    {"Ring.toAddCommGroup", C("AddCommGroup", r), []*Term{C("Ring", r)}},
    {"AddCommGroup.toAddCommMonoid", C("AddCommMonoid", m), []*Term{C("AddCommGroup", m)}},
    {"Semiring.toAddCommMonoid", C("AddCommMonoid", r), []*Term{C("Semiring", r)}},
    {"Semiring.toModule", C("Module", r, r), []*Term{C("Semiring", r)}},
    {"Pi.module", C("Module", r, Arrow(V("I"), m)),
        []*Term{C("Semiring", r), C("AddCommMonoid", m), C("Module", r, m)}},
}
```

Bản thân phép tìm kiếm là một vòng lặp qua các quy tắc, với một lời gọi đệ quy cho mỗi mục tiêu mà một quy tắc cần:

```go file=examples/F4/instances/instances.go region=search
// Search finds a derivation of goal, or returns false when none exists.
func (s *Searcher) Search(goal *Term) (*Node, bool) {
    if s.solved == nil {
        s.solved = map[string]bool{}
    }
    return s.search(goal, 0)
}

func (s *Searcher) search(goal *Term, depth int) (*Node, bool) {
    if s.solved[goal.String()] {
        return &Node{Goal: goal, Again: true}, true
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
            s.solved[goal.String()] = true
            return node, true
        }
    }
    return nil, false
}
```

Với mục tiêu là môđun các hàm, nó in ra cây của @fig:cls-instance-chain:

```go file=examples/F4/instances/instances_test.go region=run
s := &Searcher{Rules: table}
node, ok := s.Search(C("Module", real, Arrow(fin3, real)))
if ok {
    node.Print(os.Stdout)
}
```

```text
Module ℝ (Fin 3 → ℝ)  by Pi.module
  Semiring ℝ  by Ring.toSemiring
    Ring ℝ  by CommRing.toRing
      CommRing ℝ  by Field.toCommRing
        Field ℝ  by Real.instField
  AddCommMonoid ℝ  by AddCommGroup.toAddCommMonoid
    AddCommGroup ℝ  by Ring.toAddCommGroup
      Ring ℝ  (found before)
  Module ℝ ℝ  by Semiring.toModule
    Semiring ℝ  (found before)
```

::: figure fig:cls-instance-chain {fig=f4-cls-instance-chain width=1.0}
Dẫn xuất của `Module ℝ (Fin 3 → ℝ)` trong bảng đồ chơi. Mỗi ô là một mục tiêu, cùng quy tắc đã giải nó. Hai mục tiêu trong ô nhạt đã được giải trước đó, và bảng các mục tiêu đã giải cho chúng ngay lập tức. Phép tìm kiếm của chính Lean tìm ra `Pi.Function.module (Fin 3) ℝ ℝ` theo cùng cách, với nhiều lớp hơn ở giữa.
:::

Với `AddCommMonoid ℕ`, quy tắc đầu tiên đòi một nhóm, mà các số tự nhiên không phải là một nhóm. Phép tìm kiếm đi theo con đường đó xuống tới `Field ℕ`, thất bại, rồi quay lui:

```go file=examples/F4/instances/instances_test.go region=backtrack
s := &Searcher{Rules: table}
node, _ := s.Search(C("AddCommMonoid", nat))
node.Print(os.Stdout)
fmt.Println("rules tried:", s.Tried)
```

```text
AddCommMonoid ℕ  by Semiring.toAddCommMonoid
  Semiring ℕ  by CommSemiring.toSemiring
    CommSemiring ℕ  by Nat.instCommSemiring
rules tried: 10
```

Mười quy tắc cho một dẫn xuất ba bước. Trên đường đi, phép tìm kiếm đã thử `Ring ℕ` hai lần, một lần bên dưới nhóm và một lần bên dưới nửa vành. Một bảng các mục tiêu thất bại sẽ tiết kiệm lần thử thứ hai; @exr:cls-search-fails thêm một bảng như vậy.

## Hình thoi

Trong @fig:cls-instance-chain, mục tiêu `AddCommMonoid ℝ` có hai dẫn xuất: qua nhóm, con đường mà phép tìm kiếm đã đi, và qua nửa vành. Hai con đường tạo thành một hình thoi. Mathlib đầy những hình thoi, và @fig:cls-diamond cho thấy một hình thoi trên các số nguyên.

::: figure fig:cls-diamond {fig=f4-cls-diamond width=0.85}
Một hình thoi. Từ cấu trúc vành của `ℤ`, hai con đường gồm các phép chiếu dẫn tới `AddCommMonoid ℤ`: qua nhóm cộng, và qua nửa vành. Hai giá trị bằng nhau theo `rfl`, nên mỗi bổ đề có thể dùng giá trị nào cũng được.
:::

Hai con đường phải cho cùng một giá trị, và hơn thế: cùng một giá trị sai khác một đẳng thức định nghĩa. Giả sử một bổ đề về các vị nhóm giao hoán được phát biểu với thể hiện đến từ nhóm, còn mục tiêu có thể hiện đến từ nửa vành. Để áp dụng bổ đề, Lean phải hợp nhất hai thể hiện. Nếu chúng chỉ bằng nhau nhờ chứng minh, phép hợp nhất thất bại, và lỗi báo rằng các kiểu không khớp, với hai hạng thức in ra giống hệt nhau. Trong Mathlib hai con đường khớp nhau theo `rfl`:

```lean
example : @AddCommGroup.toAddCommMonoid ℤ _ = @NonUnitalNonAssocSemiring.toAddCommMonoid ℤ _ := rfl
example : (AddCommGroup.toIntModule ℤ) = Semiring.toModule := by rfl
```

Dòng thứ hai là một hình thoi của các môđun. Mỗi nhóm cộng là một môđun trên `ℤ`, với $n \cdot x = x + \dots + x$, và mỗi vành là một môđun trên chính nó. Với vành `ℤ` cả hai đều áp dụng được, và hai phép nhân vô hướng khớp nhau theo `rfl`. Đây không phải tình cờ. Lớp `AddMonoid` có một trường `nsmul` cho bội $n \cdot x$, để thể hiện cho `ℤ` có thể đặt phép nhân của `ℤ` vào đó. Khi đó môđun từ nhóm và môđun từ vành dùng cùng một hàm. Thiết kế này được gọi là thừa kế quên [@affeldt2020], và @exr:cls-forgetful hỏi vì sao cần nó.

::: check chk:cls-search
1. Trong bảng đồ chơi, `#synth Module ℝ (Fin 3 → ℝ)` dùng những thể hiện nào? Hãy liệt kê các quy tắc theo thứ tự phép tìm kiếm đã dùng.
2. Vì sao phép tìm kiếm cho `AddCommMonoid ℕ` thử `Ring ℕ` hai lần?
3. Hai thể hiện của `Add T` bằng nhau nhờ một chứng minh, nhưng không theo `rfl`. Điều gì sai?
:::
