---
title: Đệ quy và quy nạp
source: content/F4-formal-mathematics/02-terms-and-types/07-typ-recursion.md
source_hash: "a3e41b5d"
translator: agent
reviewed_by: ""
---

Một hàm trên `ℕ` định nghĩa bằng một trường hợp cho `0` và một trường hợp cho `n + 1` là một phép đệ quy: trường hợp `n + 1` dùng giá trị tại `n`. F1 đã chứng minh rằng một định nghĩa như vậy cho đúng một hàm (@thm:recursion-theorem). Trong Lean, định lý này được dựng sẵn vào mỗi kiểu quy nạp, dưới dạng hàm đệ quy nguyên thủy của kiểu đó. Mục này trình bày hàm đệ quy nguyên thủy, và tìm thấy phép quy nạp trong nó.

## Đệ quy cấu trúc

Hàm giai thừa có một trường hợp cho mỗi hàm tạo của `ℕ`.

```lean
def F4.fact : ℕ → ℕ
  | 0 => 1
  | n + 1 => (n + 1) * F4.fact n

#eval F4.fact 4
```

```text
24
```

Lời gọi `F4.fact n` trong trường hợp thứ hai là trên `n`, đối số của hàm tạo `succ` trong mẫu `n + 1`. Một phép đệ quy trong đó mỗi lời gọi là trên một đối số của hàm tạo của mẫu là một phép **đệ quy cấu trúc**. Nó luôn dừng, vì mỗi lời gọi đi xuống một hàm tạo trên cây của đối số, và cây đó hữu hạn. @fig:typ-recursor-flow theo dõi phép tính `F4.fact 4`.

::: figure fig:typ-recursor-flow {fig=f4-typ-recursor-flow width=1.0}
Phép tính `F4.fact 4`. Khi đi xuống, mỗi bước dùng trường hợp `n + 1` và hỏi giá trị tại `n`, cho tới khi trường hợp `0` cho `1`. Khi đi lên, mỗi bước nhân: `1`, `1`, `2`, `6`, `24`.
:::

Các hàm `BTree.sum` và `BTree.mirror` của @sec:typ-inductive cũng là đệ quy cấu trúc: mỗi hàm gọi chính nó trên các cây con `l` và `r`, là các đối số của hàm tạo `node`.

## Hàm đệ quy nguyên thủy

Với mỗi kiểu quy nạp, Lean tạo ra một hàm, gọi là hàm đệ quy nguyên thủy (recursor), mà từ đó mọi phép đệ quy cấu trúc trên kiểu đó được dựng lên. Với `ℕ`, đó là `Nat.rec`.

```lean
#check @Nat.rec
```

```text
@Nat.rec : {motive : ℕ → Sort u_1} → motive Nat.zero → ((n : ℕ) → motive n → motive n.succ) → (t : ℕ) → motive t
```

::: definition def:typ-recursor (Hàm đệ quy nguyên thủy) {lean="none: Lean makes a recursor for each inductive type, and no one declaration defines the notion"}
**Hàm đệ quy nguyên thủy** của một kiểu quy nạp $T$ nhận một họ kiểu `motive : T → Sort u`, và một hàm cho mỗi hàm tạo. Hàm cho một hàm tạo cho một giá trị của motive tại một hạng thức dựng bằng hàm tạo đó, từ các giá trị tại các đối số của nó trong $T$. Nó trả về một hàm phụ thuộc `(t : T) → motive t`. Trên một hạng thức dựng bằng một hàm tạo, nó tính toán bằng hàm đã cho cho hàm tạo đó.
:::

Với `ℕ`, hàm đệ quy nguyên thủy nhận một giá trị `z` tại `0` và một bước `s`, và trả về hàm `f` với `f 0 = z` và `f (n + 1) = s n (f n)`. Hai phương trình này đúng nhờ tính toán. Khi motive không phụ thuộc vào `n`, nó là một kiểu `α`, và đây là định lý đệ quy của F1, với một bước có thể nhìn thấy cả `n`.

::: theorem thm:typ-nat-rec (Hàm đệ quy nguyên thủy của ℕ)
Cho `α` là một kiểu, `z : α` và `s : ℕ → α → α`. Hàm `f = Nat.rec z s` thỏa `f 0 = z` và `f (n + 1) = s n (f n)` với mọi `n`. Mọi hàm `g : ℕ → α` với `g 0 = z` và `g (n + 1) = s n (g n)` với mọi `n` đều bằng `f`.
:::

::: proof
Hai phương trình đúng nhờ tính toán, nên `rfl` chứng minh chúng. Với tính duy nhất, hãy chứng minh `g n = f n` với mọi `n` bằng quy nạp theo `n`. Tại `0` cả hai vế đều là `z`. Nếu `g k = f k`, thì `g (k + 1) = s k (g k) = s k (f k) = f (k + 1)`. Sau đó `funext` biến đẳng thức tại mỗi `n` thành đẳng thức của các hàm.

```lean
theorem F4.nat_rec_unique {α : Type} (z : α) (s : ℕ → α → α)
    (g : ℕ → α) (h0 : g 0 = z) (hs : ∀ n, g (n + 1) = s n (g n)) :
    g = fun n => Nat.rec (motive := fun _ => α) z s n := by
  funext n
  induction n with
  | zero => exact h0
  | succ k ih => exact (hs k).trans (congrArg (s k) ih)
```
:::

::: lean thm:typ-nat-rec
:::

Hàm giai thừa là `Nat.rec 1 (fun n r => (n + 1) * r)`. Lean dựng định nghĩa của `F4.fact` từ hai trường hợp, bằng hàm đệ quy nguyên thủy, qua vài bước trung gian. Một định nghĩa bằng hàm đệ quy nguyên thủy thì ngắn để phát biểu nhưng khó đọc; các phương trình thì dễ đọc. Vì vậy bạn viết các trường hợp, còn Lean viết hàm đệ quy nguyên thủy.

## Quy nạp là đệ quy vào Prop

Hãy lấy một motive có giá trị là các mệnh đề: `motive = P` với `P : ℕ → Prop`. Khi đó `Nat.rec` nhận một chứng minh của `P 0` và, với mỗi `n`, một hàm từ một chứng minh của `P n` tới một chứng minh của `P (n + 1)`. Nó trả về một chứng minh của `P n` với mỗi `n`. Đó là nguyên lý quy nạp của F1, Chương 7.

```lean
theorem F4.induction (P : ℕ → Prop) (h0 : P 0)
    (hs : ∀ n, P n → P (n + 1)) : ∀ n, P n :=
  fun n => Nat.rec (motive := P) h0 hs n
```

Vậy một chứng minh quy nạp là một phép đệ quy mà các giá trị là chứng minh. Tactic `induction` của F1 dựng hạng thức này: trường hợp `zero` của nó cho đối số thứ nhất, và trường hợp `succ` cho bước, với `ih` là giá trị tại `k`. Mỗi kiểu quy nạp có nguyên lý quy nạp riêng theo cùng cách đó. Hàm đệ quy nguyên thủy của `BTree` là một phép quy nạp trên cây. Nó có một trường hợp cho `leaf`, và một trường hợp cho `node` với hai giả thiết, mỗi giả thiết cho một cây con.

## Đệ quy theo một độ đo

Không phải phép đệ quy nào cũng đi xuống một hàm tạo. Thuật toán Euclid gọi chính nó trên `n % m`, nhỏ hơn `m` nhưng không phải là một phần của nó. Khi đó Lean đòi một độ đo, một số tự nhiên giảm sau mỗi lời gọi, và một chứng minh rằng nó giảm.

```lean
def F4.gcd : ℕ → ℕ → ℕ
  | 0, n => n
  | m + 1, n => F4.gcd (n % (m + 1)) (m + 1)
termination_by m _ => m
decreasing_by exact Nat.mod_lt _ (Nat.succ_pos m)

#eval F4.gcd 84 36
```

```text
12
```

Dòng `termination_by` nêu tên độ đo, là đối số thứ nhất. Dòng `decreasing_by` chứng minh rằng đối số thứ nhất của lời gọi, `n % (m + 1)`, nhỏ hơn `m + 1`. Khi đó Lean dựng hàm bằng một phép đệ quy theo độ đo, mà rốt cuộc là một phép đệ quy cấu trúc. Nếu không có một độ đo mà Lean tìm được hay bạn đưa vào, Lean từ chối định nghĩa: một hàm của Lean phải dừng trên mọi đối số, nếu không nó có thể chứng minh `False`. @exr:typ-ackermann cần một độ đo gồm hai số, sắp thứ tự theo số thứ nhất rồi theo số thứ hai.

::: check chk:typ-recursion
1. Một phép đệ quy cấu trúc trên `BTree` có thể gọi chính nó trên những đối số nào của `BTree.node l a r`?
2. Viết motive và hai đối số của `Nat.rec` cho hàm $n \mapsto 2^n$.
3. Vì sao mỗi hàm của Lean phải dừng trên mọi đối số?
:::
