---
title: Kiểu thương trong nhân kiểm tra
source: content/F7-type-theory/12-lean-kernel/04-lkern-quotients.md
source_hash: "57faaaa9"
translator: agent
reviewed_by: ""
---

Các kiểu thương của F4 (@def:sfq-quotient-type) không phải là một kiểu quy nạp trong Lean. Chúng là bốn hằng mà nhân kiểm tra thêm vào bằng một khai báo, `quotDecl`, cùng một quy tắc tính toán mà nhân kiểm tra biết theo tên. Tiên đề `Quot.sound` đi kèm với chúng, và cùng với tiên đề này là chứng minh tính ngoại diên của hàm của F4 (@prop:sfq-funext-from-quot).

## Bốn hằng

::: definition def:lkern-quot (Các hằng thương của Lean)
Với một kiểu $A : \mathrm{Sort}\,u$ và một quan hệ $r : A \to A \to \mathrm{Prop}$, khai báo `quotDecl` thêm bốn hằng:

$$ \begin{aligned} \mathrm{Quot}\,r &: \mathrm{Sort}\,u,\\ \mathrm{Quot.mk}\,r &: A \to \mathrm{Quot}\,r,\\ \mathrm{Quot.lift} &: (f : A \to B) \to (\forall a\,b,\ r\,a\,b \to f\,a = f\,b) \to \mathrm{Quot}\,r \to B,\\ \mathrm{Quot.ind} &: (\forall a,\ P\,(\mathrm{Quot.mk}\,r\,a)) \to \forall q : \mathrm{Quot}\,r,\ P\,q, \end{aligned} $$

với $A$, $r$, $B : \mathrm{Sort}\,v$ và $P : \mathrm{Quot}\,r \to \mathrm{Prop}$ là các đối số ẩn. Các quy tắc tính toán của chúng là các bước ι

$$
\mathrm{Quot.lift}\,f\,h\,(\mathrm{Quot.mk}\,r\,a) \to f\,a, \qquad \mathrm{Quot.ind}\,h\,(\mathrm{Quot.mk}\,r\,a) \to h\,a .
$$ {#eq:lkern-quot-iota}

Tiên đề `Quot.sound` có kiểu $r\,a\,b \to \mathrm{Quot.mk}\,r\,a = \mathrm{Quot.mk}\,r\,b$.
:::

::: lean def:lkern-quot
:::

Trước khi thêm bốn hằng, nhân kiểm tra xét xem môi trường có `Eq` với hàm tạo duy nhất của nó là `Eq.refl` hay không, vì kiểu của `Quot.lift` nhắc tới `Eq`. Quy tắc @eq:lkern-quot-iota nằm trong `whnf_core` (@def:lkern-whnf, bước 3, và @fig:lkern-quot). Nếu đối số thứ sáu của `Quot.lift`, hoặc đối số thứ năm của `Quot.ind`, có dạng chuẩn tắc đầu yếu `Quot.mk r a`, nhân kiểm tra áp dụng hàm vào `a`.

::: figure fig:lkern-quot {fig=f7-lkern-quot width=1.0}
Bốn hằng của kiểu thương trong Lean. `Quot` và `Quot.mk` dựng kiểu và các phần tử của nó; `Quot.lift` và `Quot.ind` biến một hàm hay một chứng minh trên $A$ thành một hàm hay một chứng minh trên `Quot r`. Bước ι của `Quot.lift` là mũi tên ở dưới cùng; tiên đề `Quot.sound`, được tô bóng, là tiên đề duy nhất trong hình.
:::

Quy tắc cho `Quot.ind` dựng một chứng minh, và dù sao các chứng minh cũng bằng nhau theo @prop:lkern-proof-irrelevance, nên chỉ quy tắc cho `Quot.lift` làm thay đổi những gì nhân kiểm tra chứng minh được. Tiên đề `Quot.sound` không có quy tắc nào, nên một phép ép kiểu dọc theo một chứng minh của nó bị kẹt lại. Lấy $r\,a\,b := \mathrm{True}$ trên `Nat` và `e01 : Quot.mk r 0 = Quot.mk r 1` bằng `Quot.sound trivial`. Hạng thức đóng `Eq.rec 5 e01`, với động cơ hằng `Nat`, không rút gọn về một literal, và Lean bác bỏ `rfl` cho đẳng thức của nó với 5.

## Vì sao tiên đề này đúng đắn

Định lý sau, mà ta chỉ phát biểu, là lý do tiên đề `Quot.sound` an toàn.

::: theorem thm:lkern-quot-sound (Tính đúng đắn của Quot.sound) {lean="none: Lean không định nghĩa mô hình tập hợp của Lean"}
Diễn giải mỗi kiểu như một tập hợp, như trong mô hình của Lean 3 trong luận án của Carneiro [@carneiro2019]. Cho $\mathrm{Quot}\,r$ là tập các lớp của quan hệ tương đương nhỏ nhất chứa $r$, cho $\mathrm{Quot.mk}\,r\,a$ là lớp của $a$, và cho $\mathrm{Quot.lift}\,f\,h$ gửi lớp của $a$ tới $f\,a$. Khi đó bốn hằng của @def:lkern-quot có đúng các kiểu của chúng, các quy tắc @eq:lkern-quot-iota đúng như những đẳng thức, và `Quot.sound` đúng. Vậy Lean với `Quot.sound` là phi mâu thuẫn nếu Lean không có nó là phi mâu thuẫn trong mô hình này.
:::

Mỗi phần là một sự kiện về tập hợp. `Quot.lift f h` được định nghĩa tốt vì $h$ nói rằng $f$ nhận các giá trị bằng nhau trên các phần tử có quan hệ với nhau, và do đó trên các lớp của quan hệ tương đương nhỏ nhất chứa $r$. `Quot.ind` đúng vì mỗi lớp là lớp của một $a$ nào đó. `Quot.sound` đúng vì các phần tử có quan hệ với nhau có cùng lớp. Carneiro đưa ra chứng minh đầy đủ trong toàn bộ mô hình [@carneiro2019, Chapter 6].

## Lần theo tính ngoại diên của hàm

Trong Lean, tính ngoại diên của hàm (@def:sfq-funext) là định lý `funext`, được chứng minh trong tệp `Init/Prelude.lean` bằng hạng thức này:

```lean
theorem funext {α : Sort u} {β : α → Sort v} {f g : (x : α) → β x}
    (h : ∀ x, Eq (f x) (g x)) : Eq f g :=
  let eqv (f g : (x : α) → β x) := ∀ x, Eq (f x) (g x)
  let extfunApp (f : Quot eqv) (x : α) : β x :=
    Quot.liftOn f
      (fun (f : ∀ (x : α), β x) => f x)
      (fun _ _ h => h x)
  congrArg extfunApp (Quot.sound h)
```

::: theorem thm:lkern-funext (Tính ngoại diên của hàm từ kiểu thương)
Với các hàm $f, g : \Pi x{:}A.\,B\,x$, một chứng minh của $\forall x,\ f\,x = g\,x$ cho một chứng minh của $f = g$ dùng tiên đề `Quot.sound` và không dùng tiên đề nào khác. Hạng thức ở trên là một chứng minh như vậy, và nhân kiểm tra của Lean chấp nhận nó.
:::

::: proof
Cho $E\,f\,g := \forall x,\ f\,x = g\,x$, một quan hệ trên kiểu $\Pi x{:}A.\,B\,x$, và cho $e := \lambda q\,x.\,\mathrm{Quot.lift}\,(\lambda k.\,k\,x)\,(\lambda k\,k'\,p.\,p\,x)\,q$, có kiểu $\mathrm{Quot}\,E \to \Pi x{:}A.\,B\,x$. Đối số thứ hai của `Quot.lift` có kiểu đúng: với $p : E\,k\,k'$, hạng thức $p\,x$ chứng minh $k\,x = k'\,x$. Vì $h : E\,f\,g$, tiên đề cho $\mathrm{Quot.sound}\,h : \mathrm{Quot.mk}\,E\,f = \mathrm{Quot.mk}\,E\,g$, và `congrArg e` áp dụng vào nó có kiểu

$$
e\,(\mathrm{Quot.mk}\,E\,f) = e\,(\mathrm{Quot.mk}\,E\,g).
$$ {#eq:lkern-funext-type}

Nhân kiểm tra phải chỉ ra rằng kiểu này bằng $f = g$ theo định nghĩa. Hai `let` bị loại bỏ bằng các bước ζ khi nhân kiểm tra suy luận kiểu của thân (@def:lkern-whnf), và `Quot.liftOn q f h` là một định nghĩa được mở ra bằng một bước δ thành `Quot.lift f h q`. Cả hai vế của @eq:lkern-funext-type và $f = g$ đều có đầu `Eq`, nên nhân kiểm tra so sánh các đối số (@def:lkern-defeq, bước 7). Ở vế trái, nhân kiểm tra so sánh $e\,(\mathrm{Quot.mk}\,E\,f)$ với biến tự do $f$:

1. một bước β cho $\lambda x.\,\mathrm{Quot.lift}\,(\lambda k.\,k\,x)\,(\ldots)\,(\mathrm{Quot.mk}\,E\,f)$, một λ-hạng thức, trong khi $f$ là một biến;
2. η cho hàm (bước 8) so sánh thân với $f\,x$, với một biến mới $x$;
3. bước ι @eq:lkern-quot-iota của `Quot.lift` cho $(\lambda k.\,k\,x)\,f$;
4. một bước β cho $f\,x$, chính là vế phải.

Cùng bốn bước đó chỉ ra $e\,(\mathrm{Quot.mk}\,E\,g) \equiv g$. Các hằng của hạng thức là `Quot`, `Quot.mk`, `Quot.lift`, `Quot.liftOn`, `congrArg`, `Eq` và `Quot.sound`, và chỉ hằng cuối cùng là một tiên đề, nên `#print axioms funext` cho `[Quot.sound]`.
:::

::: lean thm:lkern-funext
:::

Bước ι ở bước 3 làm công việc mà F4 đã làm bằng quy tắc của @thm:sfq-lift (@exr:lkern-funext-proof).

::: check chk:lkern-quotients
1. Vì sao nhân kiểm tra không cần quy tắc cho `Quot.ind` để quyết định đẳng thức của hai chứng minh?
2. Ở bước nào chứng minh của @thm:lkern-funext dùng tiên đề `Quot.sound`, và ở bước nào nó dùng quy tắc của `Quot.lift`?
:::
