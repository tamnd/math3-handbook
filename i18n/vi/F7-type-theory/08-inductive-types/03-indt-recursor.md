---
title: "Hàm đệ quy nguyên thủy"
source: content/F7-type-theory/08-inductive-types/03-indt-recursor.md
source_hash: "ba29a6e8"
translator: agent
reviewed_by: ""
---

Hàm đệ quy nguyên thủy có một trường hợp cho mỗi hàm tạo, với một đối số cho mỗi đối số của hàm tạo và một giả thiết quy nạp cho mỗi đối số đệ quy. Mục này làm cho công thức đó chính xác, chứng minh rằng các bước của nó giữ nguyên kiểu, và đọc phép quy nạp như hàm đệ quy nguyên thủy vào các mệnh đề.

::: definition def:indt-recursor (Hàm đệ quy nguyên thủy)
Lấy một khai báo như trong @def:indt-declaration. Một động cơ là một họ `motive : T p⃗ → Sort v`. Với một hàm tạo $c : (a_1 : A_1) \to \cdots \to (a_m : A_m) \to T\,\vec{p}$, tiền đề phụ của nó là kiểu
$$ M_c = (a_1 : A_1) \to \cdots \to (a_m : A_m) \to H_{l_1} \to \cdots \to H_{l_q} \to \mathrm{motive}\,(c\,\vec{a}), $$
trong đó $l_1 < \cdots < l_q$ là các đối số đệ quy, và $H_l = (\vec{y} : \vec{B}) \to \mathrm{motive}\,(a_l\,\vec{y})$ khi $A_l = (\vec{y} : \vec{B}) \to T\,\vec{p}$ với $r \ge 0$ biến buộc $\vec{y}$. Hàm đệ quy nguyên thủy của $T$, với các hàm tạo $c_1, \dots, c_n$, là một hằng có kiểu
$$ T.\mathrm{rec} : \{\vec{p}\} \to \{\mathrm{motive}\} \to M_{c_1} \to \cdots \to M_{c_n} \to (t : T\,\vec{p}) \to \mathrm{motive}\,t. $$
Bước của nó cho $c_j$, với $\vec{f}$ thay cho các trường hợp $f_1, \dots, f_n$, là
$$ T.\mathrm{rec}\,\vec{f}\,(c_j\,\vec{a}) \to f_j\,\vec{a}\,h_{l_1} \cdots h_{l_q}, \qquad h_l = \lambda \vec{y}.\,T.\mathrm{rec}\,\vec{f}\,(a_l\,\vec{y}). $$
:::

::: lean def:indt-recursor
:::

Các bước này là các quy tắc ι của $T$, và gộp lại chúng tạo thành **phép ι-rút gọn**, phép tính toán của hàm khử. Với $r = 0$ hạng thức $h_l$ là $T.\mathrm{rec}\,\vec{f}\,a_l$. Trong Hệ T, $R_A\,a\,g\,n$ là `Nat.rec (motive := fun _ => A) a g n`, và hai bước của nó trong @def:indt-system-t là các quy tắc ι của `Nat`. Với `Nat` và một động cơ bất kỳ, định nghĩa cho @def:typ-recursor của F4, và các quy tắc ι cho hai phương trình của @thm:typ-nat-rec. @fig:indt-recursor vẽ công thức này.

::: figure fig:indt-recursor {fig=f7-indt-recursor width=1.0}
Công thức cho kiểu của một hàm đệ quy nguyên thủy. Các tham số trở thành các đối số ẩn, rồi đến động cơ và một tiền đề phụ cho mỗi hàm tạo, và cuối cùng là tiền đề chính $t$. Một tiền đề phụ chép lại các đối số của hàm tạo của nó, thêm một giả thiết cho mỗi đối số đệ quy, và kết thúc ở động cơ tại hàm tạo.
:::

`Minor` của `examples/F7/indt` đi theo định nghĩa, và đặt tên các giả thiết như Lean:

```go file=examples/F7/indt/recursor.go region=indt-recursor
// Minor gives the case of the recursor for the constructor c: its arguments,
// a hypothesis for each recursive one, and the motive at c.
func (d *Decl) Minor(c Ctor) *Ty {
    args, res := d.Args(c)
    bs := append([]Binder{}, args...)
    for _, a := range args {
        if !d.Recursive(a) {
            continue
        }
        ys, r := named(a.Ty)
        var yv []*Ty
        for _, y := range ys {
            yv = append(yv, Name(y.Name))
        }
        ih := App("motive", append(d.indices(r), App(a.Name, yv...))...)
        bs = append(bs, Binder{Name: a.Name + "_ih", Ty: Close(ys, ih)})
    }
    goal := App("motive", append(d.indices(res), d.ctorApp(c, args))...)
    return Close(bs, goal)
}
```

Trên cây nhị phân, `indt -decl Tree` in ra khai báo, kết luận `strictly positive`, và sau đó

```text
Tree.rec : {α : Type} → {motive : Tree α → Sort u} → motive Tree.leaf → ((l : Tree α) → (a : α) → (r : Tree α) → motive l → motive r → motive (Tree.node l a r)) → (t : Tree α) → motive t
  Tree.rec leaf node Tree.leaf ⟶ leaf
  Tree.rec leaf node (Tree.node l a r) ⟶ node l a r (Tree.rec leaf node l) (Tree.rec leaf node r)
```

và Lean, với `set_option pp.fieldNotation false`, in ra cùng kiểu đó cho `#check @Tree.rec`, với `Sort u_1` thay cho `Sort u`. Một đối số đệ quy có kiểu hàm nhận một giả thiết cho mỗi giá trị: kiểu `Ord` của chương trình có các hàm tạo `zero`, `succ` và `lim (f : Nat → Ord)`, và trường hợp cho `lim` là `(f : Nat → Ord) → ((a : Nat) → motive (f a)) → motive (Ord.lim f)`.

::: theorem thm:indt-recursor-type (Kiểu của hàm đệ quy nguyên thủy)
Với mỗi khai báo như trong @def:indt-declaration, mỗi quy tắc ι giữ nguyên kiểu: nếu vế trái có kiểu, thì vế phải có cùng kiểu đó, $\mathrm{motive}\,(c_j\,\vec{a})$.
:::

::: proof
Giả sử vế trái $T.\mathrm{rec}\,\vec{f}\,(c_j\,\vec{a})$ có kiểu, với các tham số và động cơ đã cho. Khi đó mỗi $f_i$ có kiểu $M_{c_i}$, và $c_j\,\vec{a} : T\,\vec{p}$, nên mỗi $a_l$ có kiểu $A_l$ với các đối số trước đó được thế vào. Theo quy tắc áp dụng, vế trái có kiểu $\mathrm{motive}\,(c_j\,\vec{a})$.

Ở vế phải, $f_j : M_{c_j}$ áp dụng cho $a_1, \dots, a_m$ có kiểu $H_{l_1} \to \cdots \to H_{l_q} \to \mathrm{motive}\,(c_j\,\vec{a})$, với $\vec{a}$ đã cho được thế vào mỗi $H_l$; điều này được phép vì các giả thiết đứng sau mọi đối số trong $M_{c_j}$. Còn phải chứng minh $h_l : H_l$. Cho $A_l = (\vec{y} : \vec{B}) \to T\,\vec{p}$. Dưới các biến buộc $\vec{y} : \vec{B}$, hạng thức $a_l\,\vec{y}$ có kiểu $T\,\vec{p}$, nên $T.\mathrm{rec}\,\vec{f}\,(a_l\,\vec{y}) : \mathrm{motive}\,(a_l\,\vec{y})$, và phép trừu tượng theo $\vec{y}$ cho $h_l : H_l$. Vậy vế phải có kiểu $\mathrm{motive}\,(c_j\,\vec{a})$.
:::

::: lean thm:indt-recursor-type
:::

Giả thiết $H_l$ là kiểu của lời gọi đệ quy $h_l$, và bước này không cần gì hơn, nên động cơ có thể là một họ bất kỳ, và một hàm đệ quy nguyên thủy dùng được cho cả hàm lẫn chứng minh.

## Các bước trên giá trị

@fig:indt-iota cho thấy một bước ι trên danh sách `[1, 2]`. Các lời gọi hàm đệ quy nguyên thủy trong kết quả là trên các danh sách nhỏ hơn, nên các lời gọi dừng.

::: figure fig:indt-iota {fig=f7-indt-iota width=1.0}
Một bước ι trên một danh sách. Hàm đệ quy nguyên thủy tại `List.cons 1 [2]` trở thành trường hợp `f` áp dụng cho đầu, đuôi và hàm đệ quy nguyên thủy trên đuôi. Hàm tạo `cons` ở gốc, màu cam, bị tiêu thụ, còn đuôi, màu xanh lam, xuất hiện hai lần: một lần là đối số của `f` và một lần dưới hàm đệ quy nguyên thủy.
:::

::: proposition prop:indt-iota (Mỗi hàm tạo một bước ι) {lean="none: các bước iota trên cú pháp của hạng thức không được định nghĩa trong Lean, nơi hàm đệ quy là một hàm"}
Giả sử các đối số đệ quy của các hàm tạo của $T$ có dạng $T\,\vec{p}$, với $r = 0$. Cho $v$ là một hạng thức đóng dựng từ các hàm tạo, và cho $|v|$ là số lần xuất hiện của các hàm tạo của $T$ trong $v$. Cho $\vec{f}$ là các biến. Khi đó mọi dãy bước ι từ $T.\mathrm{rec}\,\vec{f}\,v$ đều hữu hạn, và mỗi dãy cực đại có $|v|$ bước và kết thúc ở một hạng thức không có hàm đệ quy nguyên thủy.
:::

::: proof
Gán cho một hạng thức trọng số $\sum |u|$ lấy trên các lần xuất hiện của $T.\mathrm{rec}\,\vec{f}\,u$ trong nó. Mỗi $u$ như vậy là một hạng thức con của $v$ có kiểu $T\,\vec{p}$, nên nó bắt đầu bằng một hàm tạo. Một bước ι tại $T.\mathrm{rec}\,\vec{f}\,(c\,\vec{a})$ bỏ đi trọng số $|c\,\vec{a}| = 1 + \sum_l |a_l|$ và thêm vào $\sum_l |a_l|$, trọng số của các lời gọi $h_l = T.\mathrm{rec}\,\vec{f}\,a_l$; các đối số khác của $c$ không có kiểu $T\,\vec{p}$ và không chứa hàm đệ quy nguyên thủy. Vậy mỗi bước làm giảm trọng số đúng 1. Một hạng thức có hàm đệ quy nguyên thủy có trọng số dương và có một ι-redex, vì $u$ của nó bắt đầu bằng một hàm tạo. Hạng thức đầu tiên có trọng số $|v|$, nên mọi dãy cực đại có $|v|$ bước và kết thúc tại trọng số 0, không có hàm đệ quy nguyên thủy.
:::

Trong Hệ T chữ số $\underline{n}$ có $n + 1$ hàm tạo, và `TestSystemT` kiểm tra rằng $R_{\mathbb{N}}\,0\,(\lambda k.\lambda r.S\,(S\,r))\,\underline{n}$ tốn $n + 1$ bước ι.

## Phép quy nạp

Khi động cơ rơi vào `Prop`, trường hợp cho một hàm tạo là trường hợp của một chứng minh bằng quy nạp, và hàm đệ quy nguyên thủy chứng minh một khẳng định cho mọi giá trị.

::: proposition prop:indt-induction (Phép quy nạp và tính duy nhất)
1. Với một động cơ `motive : T p⃗ → Prop`, kiểu của $T.\mathrm{rec}$ là nguyên lý quy nạp cấu trúc cho $T$: nếu tính chất đúng tại $c\,\vec{a}$ mỗi khi nó đúng tại mọi đối số đệ quy, thì nó đúng với mọi $t$.
2. Cho `motive : T p⃗ → Sort v`, với các trường hợp $\vec{f}$, và cho $g : (t : T\,\vec{p}) \to \mathrm{motive}\,t$ thỏa mãn các quy tắc ι như các phương trình: $g\,(c_j\,\vec{a}) = f_j\,\vec{a}\,(\lambda \vec{y}.\,g\,(a_l\,\vec{y}))_l$ với mỗi $j$ và mọi $\vec{a}$. Khi đó $g\,t = T.\mathrm{rec}\,\vec{f}\,t$ với mọi $t$, nếu có tính ngoại diên của hàm.
:::

::: proof
Phần 1 là @def:indt-recursor đọc với $\mathrm{motive}\,t$ là một mệnh đề: $M_c$ là trường hợp của $c$, và $H_l$ là giả thiết tại $a_l$.

Với phần 2, ta chứng minh $g\,t = T.\mathrm{rec}\,\vec{f}\,t$ bằng phần 1, với động cơ `fun t => g t = T.rec f⃗ t`. Tại $c_j\,\vec{a}$ các giả thiết cho $g\,(a_l\,\vec{y}) = T.\mathrm{rec}\,\vec{f}\,(a_l\,\vec{y})$ với mọi $\vec{y}$, nên $\lambda \vec{y}.\,g\,(a_l\,\vec{y}) = h_l$ theo tính ngoại diên của hàm, điều không cần đến khi $r = 0$. Khi đó
$$ g\,(c_j\,\vec{a}) = f_j\,\vec{a}\,(\lambda \vec{y}.\,g\,(a_l\,\vec{y}))_l = f_j\,\vec{a}\,(h_l)_l = T.\mathrm{rec}\,\vec{f}\,(c_j\,\vec{a}), $$
theo phương trình cho $g$ và theo quy tắc ι.
:::

::: lean prop:indt-induction
:::

Với `Nat`, phần 2 là tính duy nhất trong @thm:typ-nat-rec. Trong Lean, một chứng minh bằng quy nạp trên danh sách là `List.rec` với một động cơ trong `Prop`, và một bước ι là một đẳng thức định nghĩa mà `rfl` chứng minh được:

```lean
theorem append_nil' {α : Type} (l : List α) : l ++ [] = l :=
  List.rec (motive := fun l => l ++ [] = l) rfl (fun x _ ih => congrArg (x :: ·) ih) l

example {α β : Type} (a : β) (f : α → List α → β → β) (x : α) (xs : List α) :
    List.rec (motive := fun _ => β) a f (x :: xs) = f x xs (List.rec (motive := fun _ => β) a f xs) := rfl
```

Trường hợp cho `x :: xs` có kiểu `x :: (xs ++ []) = x :: xs` sau một bước của `List.append`, và `congrArg` cho nó từ `ih : xs ++ [] = xs`.

::: check chk:indt-recursor
1. `Ord.rec` có bao nhiêu tiền đề phụ, và mỗi tiền đề nhận những giả thiết nào?
2. Hãy viết quy tắc ι của `Nat.rec` tại `Nat.succ n`.
:::
