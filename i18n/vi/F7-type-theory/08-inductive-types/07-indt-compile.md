---
title: "Từ so khớp mẫu tới hàm đệ quy nguyên thủy"
source: content/F7-type-theory/08-inductive-types/07-indt-compile.md
source_hash: "8a8a7898"
translator: agent
reviewed_by: ""
---

Người dùng Lean định nghĩa một hàm bằng so khớp mẫu, với các lời gọi đệ quy trên các đối số nhỏ hơn. Lean biến định nghĩa đó thành một hạng thức dựng từ hàm đệ quy nguyên thủy, để nhân chỉ phải kiểm tra các hàm đệ quy nguyên thủy và các bước ι. Mục này theo dõi phép dịch cho đệ quy cấu trúc ([[structural-recursion|đệ quy cấu trúc]]) và cho đệ quy bị chặn dưới tốt.

## Đệ quy cấu trúc qua `brecOn`

Xét định nghĩa bằng so khớp

```lean
def double : Nat → Nat
  | 0 => 0
  | n + 1 => double n + 2
#print double   -- def double : ℕ → ℕ := fun x => Nat.brecOn x double._f
```

và in ra hàm `double._f` mà Lean tạo ra dọc đường (@fig:indt-compile). Lời gọi đệ quy `double n` đã trở thành `x.1`, thành phần đầu tiên của `x : Nat.below (n + 1)`. Kiểu `Nat.below` được định nghĩa bằng hàm đệ quy nguyên thủy là `Nat.rec PUnit (fun n n_ih => motive n ×' n_ih)`, nên `Nat.below n` chứa các giá trị của hàm tại `n - 1`, ..., `0`. `Nat.brecOn` tính giá trị tại `n` cùng với bộ đó, bằng một lượt của `Nat.rec`, và phép so khớp trở thành `Nat.casesOn`.

::: figure fig:indt-compile {fig=f7-indt-compile width=1.0}
Một định nghĩa bằng so khớp và hạng thức hàm đệ quy nguyên thủy mà Lean tạo ra từ nó. Lời gọi đệ quy `double n` trở thành thành phần đầu tiên `x.1` của bảng `x : Nat.below (n + 1)`, và `Nat.brecOn` điền bảng bằng `Nat.rec`.
:::

Bảng chứa các giá trị tại mọi số nhỏ hơn, nên một lời gọi có thể đi xuống nhiều hơn một hàm tạo. Với danh sách, `List.below l` là `List.rec PUnit (fun head tail tail_ih => motive tail ×' tail_ih) l`, các giá trị tại mọi phần đuôi của `l`.

::: proposition prop:indt-compile (Đệ quy cấu trúc bằng hàm đệ quy nguyên thủy)
Cho `motive : List α → Sort v` và `F : (l : List α) → List.below l → motive l`. Định nghĩa $\mathit{go} : (l : \mathrm{List}\,\alpha) \to \mathrm{motive}\,l \times \mathrm{List.below}\,l$ bằng `List.rec` với
$$ \mathit{go}\,[\,] = \langle F\,[\,]\,(), () \rangle, \qquad \mathit{go}\,(x :: t) = \langle F\,(x :: t)\,(\mathit{go}\,t),\ \mathit{go}\,t \rangle, $$
và cho $g\,l$ là thành phần đầu tiên của $\mathit{go}\,l$. Đặt $b_{[\,]} = ()$ và $b_{x :: t} = \langle g\,t, b_t \rangle$. Khi đó, bằng các bước ι và các phép chiếu, $\mathit{go}\,l$ rút gọn về $\langle g\,l, b_l \rangle$ với mỗi danh sách $l$ cho bởi các hàm tạo, và
$$ g\,l \equiv F\,l\,b_l. $$
:::

::: proof
Thành phần thứ hai của $\mathit{go}\,(x :: t)$ có kiểu $\mathrm{motive}\,t \times \mathrm{List.below}\,t$, chính là $\mathrm{List.below}\,(x :: t)$ sau một bước ι, nên định nghĩa có kiểu. Ta chứng minh $\mathit{go}\,l \equiv \langle g\,l, b_l \rangle$ bằng quy nạp theo độ dài của $l$. Với $[\,]$, quy tắc ι cho $\mathit{go}\,[\,] \equiv \langle F\,[\,]\,(), () \rangle$, có thành phần đầu tiên là $g\,[\,]$, và $b_{[\,]} = ()$. Với $x :: t$, quy tắc ι cho $\mathit{go}\,(x :: t) \equiv \langle F\,(x :: t)\,(\mathit{go}\,t), \mathit{go}\,t \rangle$, và theo giả thiết $\mathit{go}\,t \equiv \langle g\,t, b_t \rangle = b_{x :: t}$. Vậy thành phần đầu tiên là $g\,(x :: t) \equiv F\,(x :: t)\,b_{x :: t}$ và thành phần thứ hai là $b_{x :: t}$.
:::

::: lean prop:indt-compile
:::

Vậy một định nghĩa mà các lời gọi đệ quy rơi vào các phần đuôi của đối số trở thành $g$ với một $F$ thích hợp. Một lời gọi trên phần đuôi thứ $k$ đọc thành phần đầu tiên của $b$ sau $k - 1$ bước đi vào thành phần thứ hai. Lean dựng `List.brecOn` theo cách này. Với

```lean
def alt : List Int → Int
  | [] => 0
  | [a] => a
  | a :: b :: l => a - b + alt l
example : alt [5, 3, 2] = 4 := rfl
```

lời gọi `alt l` nằm trên phần đuôi thứ hai của `a :: b :: l`, và `#print alt._f` cho thấy nó là `x.2.1`. `rfl` thành công vì mỗi bước là một bước ι hoặc một phép chiếu.

## Đệ quy bị chặn dưới tốt

Hàm đếm số chữ số nhị phân của `n` gọi chính nó trên `n / 2`, vốn không phải một phần của `n` được dựng bởi một hàm tạo. Lean đòi một độ đo giảm dần, và dựng hàm từ tính bị chặn dưới tốt của `<` trên ℕ:

```lean
def bits (n : Nat) : Nat :=
  if n = 0 then 0 else bits (n / 2) + 1
termination_by n
decreasing_by omega
example : bits 6 = 3 := by simp [bits]
```

Ở đây `#print bits` cho thấy `@[irreducible] def bits : ℕ → ℕ := WellFounded.Nat.fix ...`, và cả `rfl` lẫn `decide` đều không chứng minh được `bits 6 = 3`; `simp` dùng phương trình mà Lean chứng minh cho định nghĩa. Lý do nằm ở vị từ đứng sau các quan hệ bị chặn dưới tốt, tính khả truy:

```text
inductive Acc {α : Sort u} (r : α → α → Prop) : α → Prop where
  | intro (x : α) (h : (y : α) → r y x → Acc r y) : Acc r x
```

Một phần tử là khả truy khi mọi phần tử bên dưới nó đều khả truy, và `WellFounded r` nói rằng mọi phần tử đều khả truy. Một chứng minh của `Acc r x` là một cây có gốc `x` và một cây con `Acc r y` cho mỗi `y` với `r y x` (@fig:indt-acc).

::: figure fig:indt-acc {fig=f7-indt-acc width=1.0}
Cây khả truy của 3 theo `<` trên ℕ. Mỗi nút $n$ có một nhánh tới mỗi $m < n$, và mỗi nhánh kết thúc tại lá 0. Hàm đệ quy nguyên thủy của `Acc` đệ quy dọc theo cây.
:::

::: proposition prop:indt-acc (Đệ quy theo tính khả truy)
Cho `r : α → α → Prop` và `C : α → Sort v`.

1. Nếu `Acc r x`, thì không có dãy $x = x_0, x_1, x_2, \dots$ nào với $r\,x_{i+1}\,x_i$ với mọi $i$.
2. Cho $\mathit{wf} : \mathrm{WellFounded}\,r$ và $F : (x : \alpha) \to ((y : \alpha) \to r\,y\,x \to C\,y) \to C\,x$. Khi đó hàm $\mathit{fix}$, cho bởi `Acc.rec` với trường hợp $\lambda x\,h\,\mathit{ih}.\,F\,x\,\mathit{ih}$ áp dụng vào chứng minh $\mathit{wf}\,x$, thỏa mãn
$$ \mathit{fix}\,x = F\,x\,(\lambda y\,\_.\,\mathit{fix}\,y) $$
với mọi $x$, như một đẳng thức mệnh đề.
:::

::: proof
1. Dùng `Acc.rec` vào `Prop` với động cơ “không có dãy giảm nào bắt đầu tại $x$”. Trong trường hợp `intro x h ih`, một dãy bắt đầu từ $x$ có $r\,x_1\,x$, và $\mathit{ih}\,x_1$ nói rằng không có dãy giảm nào bắt đầu tại $x_1$, nhưng $x_1, x_2, \dots$ là một dãy như vậy.
2. Viết $\phi\,x\,a = \mathrm{Acc.rec}\,(\lambda x\,h\,\mathit{ih}.\,F\,x\,\mathit{ih})\,a$ với $a : \mathrm{Acc}\,r\,x$, sao cho $\mathit{fix}\,x = \phi\,x\,(\mathit{wf}\,x)$. Quy tắc ι của `Acc` cho $\phi\,x\,(\mathrm{intro}\,x\,h) \equiv F\,x\,(\lambda y\,p.\,\phi\,y\,(h\,y\,p))$. Ta chứng minh $\phi\,x\,a = F\,x\,(\lambda y\,\_.\,\mathit{fix}\,y)$ với mọi $a : \mathrm{Acc}\,r\,x$, bằng phân tích trường hợp theo $a$ vào `Prop`, rồi lấy $a = \mathit{wf}\,x$. Với $a = \mathrm{intro}\,x\,h$, các chứng minh $h\,y\,p$ và $\mathit{wf}\,y$ của `Acc r y` bằng nhau theo định nghĩa, vì tính không phân biệt chứng minh là một quy tắc của đẳng thức định nghĩa trong Lean. Vậy $\lambda y\,p.\,\phi\,y\,(h\,y\,p) \equiv \lambda y\,\_.\,\mathit{fix}\,y$, và quy tắc ι cho khẳng định.
:::

::: lean prop:indt-acc
:::

Phương trình của phần 2 là một định lý, không phải một bước: quy tắc ι của `Acc` chỉ kích hoạt trên một chứng minh `intro x h`, còn $\mathit{wf}\,x$ có thể dùng những bổ đề và tiên đề không rút gọn về `intro`. Lean có `WellFounded.fix` và phương trình `WellFounded.fix_eq`, và `bits` ở trên dùng một biến thể cho ℕ. Viết tay:

```lean
noncomputable def bits' : Nat → Nat :=
  WellFounded.fix (wellFounded_lt (α := Nat)) fun n r =>
    if h : n = 0 then 0 else r (n / 2) (Nat.div_lt_self (Nat.pos_of_ne_zero h) (by decide)) + 1
theorem bits'_eq (n : Nat) : bits' n = if n = 0 then 0 else bits' (n / 2) + 1 := by
  rw [bits', WellFounded.fix_eq]
  split <;> rfl
```

Ở đây `rfl` thất bại trên `bits' 6 = 3`, nhưng bốn lần viết lại bằng `bits'_eq` rồi `decide` chứng minh được nó: đệ quy cấu trúc của `alt` tính toán được trong nhân, còn đệ quy bị chặn dưới tốt của `bits'` chỉ tính được qua phương trình của nó. Vì vậy Lean đánh dấu những định nghĩa như thế là không khai triển được và ưu tiên đệ quy cấu trúc. Chương 10 quay lại `Acc`, kiểu có thể khử vào bất kỳ `Sort` nào dù nó nằm trong `Prop`.
