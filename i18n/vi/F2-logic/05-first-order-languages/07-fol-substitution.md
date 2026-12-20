---
title: Phép thế
source: content/F2-logic/05-first-order-languages/07-fol-substitution.md
source_hash: "e7074ed4"
translator: agent
reviewed_by: ""
---

Từ “mỗi $x$ có tính chất $\varphi$” ta có thể suy ra rằng đối tượng được gọi tên bởi một hạng thức $t$ có tính chất đó. Để phát biểu quy tắc này, ta phải đặt $t$ vào chỗ của $x$ trong $\varphi$. Chương 1 đã thế các công thức cho các biến mệnh đề, và không có gì sai (@def:plf-substitution). Ở đây có thể có điều sai: một biến của $t$ có thể rơi vào phạm vi của một lượng từ và đổi nghĩa. Mục này định nghĩa phép thế, tìm điều kiện giữ được nghĩa, và chứng minh bổ đề thế mà các quy tắc của Chương 6 dựa vào.

## Phép thế một hạng thức

::: definition def:fol-term-substitution (Phép thế một hạng thức)
Cho $t$ là một hạng thức và $x$ là một biến. Với một hạng thức $u$, hạng thức $u[t/x]$ là $u$ với mỗi lần xuất hiện của $x$ được thay bởi $t$. Với một công thức $\varphi$, công thức $\varphi[t/x]$ được định nghĩa bằng đệ quy theo $\varphi$:

1. với một công thức nguyên tử, thay $x$ bởi $t$ trong mỗi hạng thức của nó, để $R(u_1, \dots, u_n)[t/x] = R(u_1[t/x], \dots, u_n[t/x])$ và $(u_1 = u_2)[t/x] = (u_1[t/x] = u_2[t/x])$, và $\bot[t/x] = \bot$;
2. $(\neg \psi)[t/x] = \neg \psi[t/x]$ và $(\psi \circ \chi)[t/x] = (\psi[t/x] \circ \chi[t/x])$;
3. $(\forall y \, \psi)[t/x] = \forall y \, \psi$ khi $y = x$, và $(\forall y \, \psi)[t/x] = \forall y \, \psi[t/x]$ khi $y \neq x$; tương tự cho $\exists$.

Phép toán này là **phép thế hạng thức** $t$ cho $x$.
:::

Vậy $\varphi[t/x]$ thay đúng các xuất hiện tự do của $x$: mệnh đề 3 dừng lại tại một lượng từ trên $x$. Nếu $x \notin \operatorname{FV}(\varphi)$, thì $\varphi[t/x] = \varphi$, bằng quy nạp theo $\varphi$. Khi ta viết $\varphi(x)$ cho một công thức, ta viết $\varphi(t)$ cho $\varphi[t/x]$, như trong F1, nơi một vị từ $P(x)$ cho mệnh đề $P(a)$.

Chẳng hạn, cho $\varphi$ là $\exists y \, (x < y)$, công thức nói trong một thứ tự rằng $x$ không phải là phần tử lớn nhất. Khi đó $\varphi[S(z)/x]$ là $\exists y \, (S(z) < y)$, và nó nói rằng $S(z)$ không phải là phần tử lớn nhất, như ta mong đợi. Nhưng $\varphi[y/x]$ là $\exists y \, (y < y)$, và nó nói một điều khác: rằng có một phần tử nằm dưới chính nó. Chữ $y$ mới đã bị lượng từ $\exists y$ *bắt*. @fig:fol-capture cho thấy hai trường hợp.

::: figure fig:fol-capture {fig=f2-fol-capture width=0.95}
Sự bắt biến. Bên trái: trong $\exists y \, (x < y)$ chữ $x$ tự do được thay bởi hạng thức $y$, và chữ $y$ mới rơi vào dưới lượng từ $\exists y$, lượng từ ràng buộc nó; kết quả $\exists y \, (y < y)$ sai trong mỗi thứ tự chặt. Bên phải: trước hết đổi tên chữ $y$ ràng buộc thành một biến mới $z$, rồi mới thay; kết quả $\exists z \, (y < z)$ nói rằng $y$ không phải là phần tử lớn nhất, đúng như ý muốn.
:::

## Hạng thức thế được

::: definition def:fol-substitutable (Hạng thức thế được)
Một hạng thức $t$ là **thế được** cho $x$ trong $\varphi$ khi điều sau đúng, theo đệ quy trên $\varphi$:

1. $\varphi$ là nguyên tử; hoặc
2. $\varphi$ là $\neg \psi$ hoặc $(\psi \circ \chi)$, và $t$ thế được cho $x$ trong $\psi$ và trong $\chi$; hoặc
3. $\varphi$ là $\forall y \, \psi$ hoặc $\exists y \, \psi$, và hoặc $x \notin \operatorname{FV}(\varphi)$, hoặc $y \notin \operatorname{var}(t)$ và $t$ thế được cho $x$ trong $\psi$.
:::

Nói bằng lời, $t$ thế được cho $x$ trong $\varphi$ khi không có xuất hiện tự do nào của $x$ trong $\varphi$ nằm trong phạm vi của một lượng từ $\forall y$ hoặc $\exists y$ với $y$ là một biến của $t$. Hai trường hợp luôn an toàn. Một hạng thức đóng thế được cho mỗi biến trong mỗi công thức, và một biến không xuất hiện trong $\varphi$ cũng vậy. Hạng thức $y$ không thế được cho $x$ trong $\exists y \, (x < y)$, theo mệnh đề 3.

Trước hết ta cần một bổ đề về hạng thức. Giá trị của $u[t/x]$ là giá trị của $u$ khi $x$ được cho giá trị của $t$.

::: lemma lem:fol-term-substitution (Phép thế trong hạng thức)
Với mỗi cấu trúc $\mathfrak{A}$, phép gán $s$, và các hạng thức $u$ và $t$:
$$
(u[t/x])^{\mathfrak{A}}[s] = u^{\mathfrak{A}}[s(x \mid t^{\mathfrak{A}}[s])] .
$$
:::

::: proof
Đặt $b = t^{\mathfrak{A}}[s]$, và dùng quy nạp theo $u$. Nếu $u = x$, cả hai vế là $b$. Nếu $u$ là một biến khác $y$, cả hai vế là $s(y)$. Nếu $u$ là một ký hiệu hằng $c$, cả hai vế là $c^{\mathfrak{A}}$. Nếu $u = f(u_1, \dots, u_n)$, thì $u[t/x] = f(u_1[t/x], \dots, u_n[t/x])$, và khẳng định suy ra từ giả thiết quy nạp cho mỗi $u_i$ và mệnh đề 3 của @prop:fol-term-value.
:::

::: lean lem:fol-term-substitution
:::

::: theorem thm:fol-substitution (Bổ đề thế)
Cho $t$ thế được cho $x$ trong $\varphi$. Với mỗi cấu trúc $\mathfrak{A}$ và mỗi phép gán $s$,
$$
\mathfrak{A} \models \varphi[t/x][s] \quad \text{khi và chỉ khi} \quad \mathfrak{A} \models \varphi[s(x \mid t^{\mathfrak{A}}[s])] .
$$
:::

::: proof
Quy nạp theo $\varphi$, cho mọi phép gán $s$ cùng một lúc. Viết $b_s = t^{\mathfrak{A}}[s]$.

Nếu $\varphi$ là nguyên tử, chẳng hạn $R(u_1, \dots, u_n)$, thì $\varphi[t/x] = R(u_1[t/x], \dots, u_n[t/x])$. Theo @lem:fol-term-substitution giá trị của $u_i[t/x]$ dưới $s$ là giá trị của $u_i$ dưới $s(x \mid b_s)$, với mỗi $i$. Vậy cả hai vế nói rằng cùng một bộ thuộc $R^{\mathfrak{A}}$. Các công thức $u_1 = u_2$ và $\bot$ tương tự. Với $\neg \psi$ và $(\psi \circ \chi)$, hạng thức $t$ thế được cho $x$ trong $\psi$ và $\chi$, và khẳng định suy ra từ giả thiết quy nạp.

Cho $\varphi = \forall y \, \psi$. Có hai trường hợp.

Trường hợp 1: $x \notin \operatorname{FV}(\varphi)$. Khi đó $\varphi[t/x] = \varphi$. Các phép gán $s$ và $s(x \mid b_s)$ trùng nhau trên $\operatorname{FV}(\varphi)$, nên hai vế cùng đúng hoặc cùng sai theo @thm:fol-coincidence.

Trường hợp 2: $x \in \operatorname{FV}(\varphi)$. Khi đó $y \neq x$, và vì $t$ thế được, $y \notin \operatorname{var}(t)$ và $t$ thế được cho $x$ trong $\psi$. Giờ $\varphi[t/x] = \forall y \, \psi[t/x]$, và với mỗi $a \in A$:

- vì $y \notin \operatorname{var}(t)$, các phép gán $s(y \mid a)$ và $s$ trùng nhau trên $\operatorname{var}(t)$, nên $b_{s(y \mid a)} = b_s$ theo bổ đề trùng khớp cho hạng thức;
- vì $x \neq y$, $s(y \mid a)(x \mid b_s) = s(x \mid b_s)(y \mid a)$.

Vậy $\mathfrak{A} \models \varphi[t/x][s]$ đúng khi, với mỗi $a$, $\mathfrak{A} \models \psi[t/x][s(y \mid a)]$. Theo giả thiết quy nạp điều này có nghĩa là $\mathfrak{A} \models \psi[s(y \mid a)(x \mid b_{s(y \mid a)})]$, và theo hai sự kiện trên nó có nghĩa là $\mathfrak{A} \models \psi[s(x \mid b_s)(y \mid a)]$, với mỗi $a$. Đó là $\mathfrak{A} \models \forall y \, \psi[s(x \mid b_s)]$. Trường hợp $\exists y \, \psi$ giống vậy với “với một $a$ nào đó”.
:::

::: lean thm:fol-substitution
:::

Chứng minh dùng giả thiết ở một chỗ: $b_{s(y \mid a)} = b_s$ cần $y \notin \operatorname{var}(t)$. Trong ví dụ về sự bắt biến, $t = y$, và giá trị của $t$ thay đổi theo $a$, và đó đúng là chỗ thất bại.

::: corollary cor:fol-instance (Các thể hiện)
Nếu $t$ thế được cho $x$ trong $\varphi$, thì $\forall x \, \varphi \to \varphi[t/x]$ và $\varphi[t/x] \to \exists x \, \varphi$ là hằng đúng logic.
:::

::: proof
Cho $\mathfrak{A} \models \forall x \, \varphi[s]$. Khi đó $\mathfrak{A} \models \varphi[s(x \mid a)]$ với mỗi $a$, nói riêng với $a = t^{\mathfrak{A}}[s]$. Theo @thm:fol-substitution điều này là $\mathfrak{A} \models \varphi[t/x][s]$. Với công thức thứ hai, nếu $\mathfrak{A} \models \varphi[t/x][s]$, thì $\mathfrak{A} \models \varphi[s(x \mid t^{\mathfrak{A}}[s])]$, nên $t^{\mathfrak{A}}[s]$ là một nhân chứng cho $\exists x \, \varphi$.
:::

Vậy $\forall x \, R(x) \to R(c)$ là hằng đúng logic. Không có giả thiết, hệ quả này sai: $\forall x \, \exists y \, (x < y) \to \exists y \, (y < y)$, trường hợp $t = y$ với $\varphi = \exists y \, (x < y)$, có tiền đề đúng và kết luận sai trong $(\mathbb{N}, <)$.

## Đổi tên biến ràng buộc

Nghĩa của một công thức không phụ thuộc vào tên các biến ràng buộc của nó. Để thế $t$ cho $x$ khi $t$ không thế được, trước hết ta đổi tên.

::: proposition prop:fol-renaming (Đổi tên một biến ràng buộc)
Cho $y$ là một biến không xuất hiện trong $\varphi$. Khi đó $\forall x \, \varphi$ tương đương logic với $\forall y \, \varphi[y/x]$, và $\exists x \, \varphi$ tương đương logic với $\exists y \, \varphi[y/x]$.
:::

::: proof
Biến $y$ không xuất hiện trong $\varphi$, nên không lượng từ nào của $\varphi$ ràng buộc $y$, và $y$ thế được cho $x$ trong $\varphi$. Với mỗi $a$, bổ đề thế cho $\mathfrak{A} \models \varphi[y/x][s(y \mid a)]$ khi và chỉ khi $\mathfrak{A} \models \varphi[s(y \mid a)(x \mid a)]$. Các phép gán $s(y \mid a)(x \mid a)$ và $s(x \mid a)$ trùng nhau trên $\operatorname{FV}(\varphi)$, vì $y \notin \operatorname{FV}(\varphi)$. Vậy, theo @thm:fol-coincidence, $\mathfrak{A} \models \varphi[y/x][s(y \mid a)]$ đúng khi $\mathfrak{A} \models \varphi[s(x \mid a)]$. Lấy “với mỗi $a$” hoặc “với một $a$ nào đó” ở cả hai vế.
:::

Việc đổi tên cũng dùng được bên trong một công thức, vì tương đương logic được giữ khi một phần của một công thức được thay bởi một phần tương đương.

::: lemma lem:fol-replacement (Phép thay)
Cho $\psi$ và $\psi'$ tương đương logic, và cho $\varphi'$ là kết quả của việc thay một lần xuất hiện của công thức con $\psi$ trong $\varphi$ bởi $\psi'$. Khi đó $\varphi$ và $\varphi'$ tương đương logic.
:::

::: proof
Quy nạp theo $\varphi$, như trong @prop:plf-replacement. Nếu lần xuất hiện đó là chính $\varphi$, khẳng định là giả thiết. Nếu không, lần xuất hiện nằm trong một phần của $\varphi$, và giả thiết quy nạp nói rằng phần đó và phần thay thế của nó được thỏa mãn bởi cùng các cấu trúc và phép gán. Khi đó $\varphi$ và $\varphi'$ cũng vậy, theo mệnh đề của @def:fol-satisfaction cho phép nối hoặc lượng từ ở ngoài. Với một lượng từ, giả thiết được dùng dưới mỗi phép gán $s(x \mid a)$, và đây là lý do tương đương logic được định nghĩa với mọi phép gán chứ không chỉ cho các câu.
:::

Với @prop:fol-renaming và @lem:fol-replacement, mỗi công thức tương đương logic với một công thức trong đó không biến nào vừa tự do vừa ràng buộc, và mỗi lượng từ ràng buộc một biến khác nhau. Và với một hạng thức $t$ cho trước, ta có thể đổi tên mỗi biến ràng buộc của $\varphi$ xuất hiện trong $t$ thành một biến mới. Trong kết quả, $t$ thế được cho mỗi biến.

## Phép thế bằng chương trình

Chương trình thế và đổi tên trong một lượt. Tại một lượng từ $\forall y$ hoặc $\exists y$ mà phạm vi có một $x$ tự do, nó kiểm tra xem $y$ có là một biến của $t$ không; nếu có, nó đổi tên $y$ thành một biến mới $z$ trước khi đi tiếp.

::: algorithm alg:fol-substitute (Phép thế có đổi tên)
Đầu vào: một công thức $\varphi$, một biến $x$, một hạng thức $t$. Đầu ra: công thức $\varphi[t/x]$, được tính sau khi đổi tên mỗi biến ràng buộc có thể bắt một biến của $t$.

1. nếu $\varphi$ là nguyên tử, thay $x$ bởi $t$ trong các hạng thức của nó
2. nếu $\varphi$ là $\neg \psi$ hoặc $(\psi \circ \chi)$, thế trong $\psi$ và $\chi$
3. nếu $\varphi$ là $Q y \, \psi$ với một lượng từ $Q$, và $y = x$ hoặc $x \notin \operatorname{FV}(\psi)$, trả về $\varphi$
4. nếu $y \in \operatorname{var}(t)$, chọn một biến $z$ không thuộc $\operatorname{var}(t)$, không nằm trong $\psi$, và khác $x$; đặt $\psi \gets \psi[z/y]$ và $y \gets z$
5. trả về $Q y \, \psi'$, trong đó $\psi'$ là kết quả của thuật toán trên $\psi$, $x$ và $t$
:::

```go file=examples/F2/fol/subst.go region=subst
switch {
case f.Kind == Atom || f.Kind == Eq || f.Kind == Bot:
    return SubstNaive(f, x, t)
case f.Kind == Not:
    return Neg(Subst(f.A, x, t))
case f.Kind.IsBinary():
    return Binary(f.Kind, Subst(f.A, x, t), Subst(f.B, x, t))
}
y, body := f.Var, f.A // f is ∀y body or ∃y body
if y == x || !body.IsFree(x) {
    return f // no free occurrence of x: nothing to replace
}
if slices.Contains(t.Vars(), y) { // y would capture a variable of t
    z := Fresh(append(append(t.Vars(), body.Vars()...), x))
    body = Subst(body, y, V(z)) // rename the bound variable y to z
    y = z
}
return &Formula{Kind: f.Kind, Var: y, A: Subst(body, x, t)}
```

Ở bước 4, $z$ không xuất hiện trong $\psi$, nên $\psi[z/y]$ là một phép đổi tên như trong @prop:fol-renaming. Và $z$ không phải là một biến của $t$, nên lượng từ mới không thể bắt $t$. Trên $\exists y \, (x < y)$ với $t = y$, hàm `Subst` trả về $\exists z \, (y < z)$, còn hàm ngây thơ `SubstNaive`, hàm không bao giờ đổi tên, trả về $\exists y \, (y < y)$.

::: check chk:fol-substitution
1. Hãy tính $(\forall x \, R(x, y) \wedge \exists y \, R(y, x))[f(x)/y]$ theo định nghĩa. $f(x)$ có thế được cho $y$ trong công thức này không?
2. $f(z)$ có thế được cho $x$ trong $\forall y \, (R(x, y) \to \exists z \, R(z, x))$ không?
3. Hãy tìm một công thức $\varphi$ và một hạng thức $t$ sao cho $\exists x \, \varphi \to \varphi[t/x]$ không hằng đúng logic, dù $t$ thế được cho $x$ trong $\varphi$.
:::
