---
title: "Tính dương ngặt"
source: content/F7-type-theory/08-inductive-types/04-indt-positivity.md
source_hash: "b9f0c299"
translator: agent
reviewed_by: ""
---

Công thức của @def:indt-recursor cho một hàm đệ quy nguyên thủy với mọi khai báo, nhưng với một số khai báo hàm đệ quy nguyên thủy phá vỡ tính chuẩn hóa, và trong `Prop` nó chứng minh được `False`. Lỗi nằm ở một hàm tạo nhận một hàm đi ra từ chính kiểu đang được khai báo.

::: definition def:indt-positive (Tính dương ngặt)
Cho $T$ là kiểu đang được khai báo. Một kiểu $A$ là **dương ngặt** theo $T$ nếu $T$ không xuất hiện trong $A$, hoặc nếu $A = (y_1 : B_1) \to \cdots \to (y_k : B_k) \to T\,\vec{p}\,\vec{\imath}$ với $k \ge 0$ và các tham số $\vec{p}$, trong đó $T$ không xuất hiện trong $B_j$ nào và trong chỉ số nào của $\vec{\imath}$. Một khai báo là dương ngặt nếu mỗi kiểu đối số của mỗi hàm tạo đều dương ngặt theo $T$, và mỗi hàm tạo trả về $T\,\vec{p}$ áp dụng cho các chỉ số mà $T$ không xuất hiện trong đó.
:::

::: lean def:indt-positive
:::

Hãy đọc một mũi tên như một lần đổi dấu: vị trí bên trái nó là âm, và vị trí bên phải nó là dương, nên $T$ trong $(T \to \mathrm{Bool}) \to \mathrm{Bool}$ lại dương. Tính dương ngặt đòi hỏi nhiều hơn: $T$ chỉ được xuất hiện như kết quả cuối cùng của một đối số, không bao giờ ở bên trái một mũi tên, và không ở bên trong đối số của một kiểu khác, như trong `List T`. Lean chấp nhận các kiểu lồng nhau như vậy nhờ một phép dịch mà Chương 9 mô tả.

## Một kiểu có hàm tạo âm

Lấy `inductive D | lam : (f : D → D) → D`, với `D` ở bên trái một mũi tên trong `D → D`. Công thức vẫn cho trường hợp `(f : D → D) → ((a : D) → motive (f a)) → motive (D.lam f)` và quy tắc ι $D.\mathrm{rec}\,F\,(\mathrm{lam}\,f) \to F\,f\,(\lambda a.\,D.\mathrm{rec}\,F\,(f\,a))$. Một hàm `D → D` cho một phần tử của `D`, và hàm đệ quy nguyên thủy trả lại hàm đó, nên `D` có thể chứa phép tính λ không định kiểu của Chương 1, và hạng thức Ω quay trở lại.

::: theorem thm:indt-negative (Các hàm tạo âm)
1. Thêm vào phép tính có kiểu đơn giản kiểu $D$, hàm tạo $\mathrm{lam} : (D \to D) \to D$ và hàm đệ quy nguyên thủy $D.\mathrm{rec}$ của @def:indt-recursor, với động cơ $\lambda \_.\,D \to D$. Khi đó có một hạng thức đóng kiểu $D$ không có dạng chuẩn tắc.
2. Thêm vào logic của Lean một mệnh đề `Bad` với một hàm tạo `mk : (Bad → False) → Bad` và phép phân tích trường hợp `Bad.rec' : ((Bad → False) → C) → Bad → C` với mỗi mệnh đề `C`. Khi đó `False` có một chứng minh.
:::

::: proof
1. Cho $F = \lambda f.\,\lambda h.\,f$, có kiểu $(D \to D) \to (D \to D \to D) \to D \to D$, chính là trường hợp của $\mathrm{lam}$ với động cơ $\lambda \_.\,D \to D$. Cho
$$ \omega = \lambda x.\,D.\mathrm{rec}\,F\,x\,x : D \to D, \qquad \delta = \mathrm{lam}\,\omega : D, \qquad \Omega = \omega\,\delta : D. $$
Với $H = \lambda y.\,D.\mathrm{rec}\,F\,(\omega\,y)$, hạng thức rút gọn như sau
$$ \omega\,\delta \to_\beta D.\mathrm{rec}\,F\,\delta\,\delta \to_\iota F\,\omega\,H\,\delta \to_\beta (\lambda h.\,\omega)\,H\,\delta \to_\beta \omega\,\delta. $$
Redex bên trong $H$ là $\omega\,y$, cho ra $H' = \lambda y.\,D.\mathrm{rec}\,F\,(D.\mathrm{rec}\,F\,y\,y)$, và $H'$ không có redex nào, vì $y$ là một biến. Các hạng thức $\omega$, $F$ và $\delta$ không có redex. Vậy tập gồm bốn hạng thức của chu trình, với $H$ hoặc $H'$ ở các vị trí của $H$, đóng dưới một bước rút gọn, ở bất kỳ vị trí nào. Mỗi hạng thức trong tập có một redex ở đầu, nên không hạng thức nào ở dạng chuẩn tắc. Mọi kết quả rút gọn của $\Omega$ đều nằm trong tập, nên $\Omega$ không có dạng chuẩn tắc.
2. Cho `notBad : Bad → False` là `fun b => Bad.rec' (fun f => f b) b`, với `C := False`: trường hợp nhận `f : Bad → False` và áp dụng nó cho `b`. Khi đó `notBad (Bad.mk notBad) : False`.
:::

::: lean thm:indt-negative
:::

Cả hai phần chỉ dùng phép phân tích trường hợp, vì $F$ bỏ đi giả thiết quy nạp, nên lỗi nằm ở hàm tạo, không ở sức mạnh của hàm đệ quy nguyên thủy. @fig:indt-negative vẽ chu trình: $\delta$ chứa hàm $\omega$, và $\omega$ áp dụng cho $\delta$ lại mở $\delta$ ra.

::: figure fig:indt-negative {fig=f7-indt-negative width=1.0}
Hạng thức dựng từ hàm tạo âm $\mathrm{lam} : (D \to D) \to D$. Một bước ι và ba bước β đưa $D.\mathrm{rec}\,F\,\delta\,\delta$ trở về chính nó, nên hạng thức không bao giờ đạt tới một dạng chuẩn tắc.
:::

Lean từ chối cả hai khai báo, với lỗi `(kernel) arg #1 of 'D.lam' has a non positive occurrence of the datatypes being declared` và lỗi tương tự cho `Bad.mk`. Phần 2 chỉ đi qua được khi dùng các tiên đề thay cho khai báo:

```lean
axiom Bad : Prop
axiom Bad.mk : (Bad → False) → Bad
axiom Bad.rec' {C : Prop} : ((Bad → False) → C) → Bad → C
theorem notBad : Bad → False := fun b => Bad.rec' (fun f => f b) b
theorem oops : False := notBad (Bad.mk notBad)
#print axioms oops
```

Dòng cuối liệt kê `[Bad, Bad.mk, Bad.rec']`, ba tiên đề mà một khai báo lẽ ra đã lặng lẽ thêm vào.

## Dương nhưng không dương ngặt

Kiểu `P` với `mk : ((P → Bool) → Bool) → P` có `P` ở một vị trí dương, và Lean từ chối nó với cùng thông báo đó. Trong Hệ F, các kiểu quy nạp dương nhưng không dương ngặt vẫn giữ các hạng thức chuẩn hóa mạnh [@mendler1991]. Với một `Prop` phi vị từ, một kiểu như vậy phá vỡ tính phi mâu thuẫn: Coquand và Paulin chỉ ra rằng một hàm tạo có kiểu $((A \to \mathrm{Prop}) \to \mathrm{Prop}) \to A$ cho một chứng minh của `False` trong phép tính các cấu trúc [@coquand1990]. Lý do là ánh xạ $X \mapsto \mathrm{mk}\,(\lambda p.\,p = X)$ từ $A \to \mathrm{Prop}$ vào $A$ là đơn ánh, và lập luận của Cantor áp dụng được. Lean, Coq và Agda đều đòi hỏi tính dương ngặt.

## Phép kiểm tra

Phép kiểm tra đi theo @def:indt-positive. Nó tách mỗi kiểu đối số thành các biến buộc và kết quả của nó, từ chối $T$ trong một biến buộc, và đòi hỏi kết quả là $T$ áp dụng cho các tham số; hàm phụ `self` kiểm tra phần cuối này:

```go file=examples/F7/indt/positive.go region=indt-positivity
// Positive checks that d is strictly positive. The error names the first
// bad occurrence.
func Positive(d *Decl) error {
    for _, c := range d.Ctors {
        args, res := d.Args(c)
        if err := d.self(res); err != nil {
            return fmt.Errorf("%s.%s returns %s: %v", d.Name, c.Name, res, err)
        }
        for i, a := range args {
            if err := d.strict(a.Ty); err != nil {
                return fmt.Errorf("%s.%s, argument %d of type %s: %v", d.Name, c.Name, i+1, a.Ty, err)
            }
        }
    }
    return nil
}

// strict accepts a type in which T does not occur, and a type
// (y1 : B1) → ... → (yk : Bk) → T ... in which T occurs in no Bj.
func (d *Decl) strict(a *Ty) error {
    if !Occurs(d.Name, a) {
        return nil
    }
    bs, res := Spine(a)
    for _, b := range bs {
        if Occurs(d.Name, b.Ty) {
            return fmt.Errorf("%s occurs to the left of an arrow, in %s", d.Name, b.Ty)
        }
    }
    return d.self(res)
}
```

Trên bốn khai báo mà nó từ chối, phép kiểm tra in ra

```text
D.lam, argument 1 of type D → D: D occurs to the left of an arrow, in D
Bad.mk, argument 1 of type Bad → False: Bad occurs to the left of an arrow, in Bad
P.mk, argument 1 of type (P → Bool) → Bool: P occurs to the left of an arrow, in P → Bool
Rose.node, argument 1 of type List Rose: Rose occurs inside an argument of List, in List Rose
```

và nó chấp nhận mười hai khai báo còn lại của chương trình. Lean chấp nhận `Rose`, vì nhân của nó nhìn vào bên trong `List`, và từ chối ba khai báo kia.
