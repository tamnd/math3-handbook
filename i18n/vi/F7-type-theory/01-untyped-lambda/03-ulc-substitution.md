---
title: Phép thế
source: content/F7-type-theory/01-untyped-lambda/03-ulc-substitution.md
source_hash: "d71a4b92"
translator: agent
reviewed_by: ""
---

Quy tắc β đặt đối số của một hàm vào chỗ biến ràng buộc của nó. Mục này định nghĩa phép toán đó, phép thế, cho mọi hạng thức. Khó khăn là khó khăn mà F2 đã gặp với các công thức: một biến tự do của đối số có thể rơi vào dưới một $\lambda$ và bị nó ràng buộc. Ở đây cách khắc phục là đổi tên $\lambda$ trước.

## Bắt biến

Lấy hàm $\lambda x.\lambda y.x y$, hàm áp dụng đối số thứ nhất của nó cho đối số thứ hai, và áp dụng nó cho biến $y$. Kết quả phải là hàm áp dụng $y$ cho đối số của nó. Một phép chép đơn giản $y$ vào chỗ $x$ trong thân $\lambda y.x y$ cho $\lambda y.y y$, hàm áp dụng đối số của nó cho chính đối số đó. $y$ vốn tự do trong đối số giờ bị $\lambda y$ ràng buộc: nó đã bị bắt. $y$ ràng buộc của thân là một tên cục bộ, và ta có thể đổi tên nó trước: $\lambda y.x y = \lambda y'.x y'$, và phép chép vào hạng thức này cho $\lambda y'.y y'$, câu trả lời đúng. @fig:ulc-capture cho thấy ba cây. F2 đã gặp cùng vấn đề với một công thức $\exists y\,(x < y)$ (@fig:fol-capture), và các quy tắc của nó chỉ dùng $\varphi[t/x]$ khi $t$ [[substitutable-term|thế được]] cho $x$ trong $\varphi$ (@def:fol-substitutable). Một phép tính về các hàm không thể từ chối một bước β, nên nó đổi tên thay vào đó.

::: figure fig:ulc-capture {fig=f7-ulc-capture width=0.9}
Bắt biến trong bước $(\lambda x.\lambda y.x y)\,y \to {?}$. Trái: thân $\lambda y.x y$, trong đó $y$ sẽ được đặt vào chỗ $x$. Giữa: một phép chép đơn giản cho $\lambda y.y y$, và $y$ mới bị $\lambda y$ ràng buộc. Phải: đổi tên $\lambda y$ thành $\lambda y'$ trước cho $\lambda y'.y y'$, trong đó $y$ vẫn tự do.
:::

## Định nghĩa

::: definition def:ulc-substitution (Phép thế tránh bắt biến)
Cho $x$ là một biến và $N$ là một hạng thức. Với mỗi hạng thức $M$, hạng thức $M[x := N]$ được định nghĩa bằng đệ quy theo kích thước của $M$:

1. $x[x := N] = N$, và $y[x := N] = y$ với mỗi biến $y \neq x$;
2. $(P Q)[x := N] = P[x := N]\; Q[x := N]$;
3. $(\lambda y.P)[x := N] = \lambda y.P$ nếu $y = x$ hoặc $x \notin \operatorname{FV}(P)$;
4. $(\lambda y.P)[x := N] = \lambda y.(P[x := N])$ nếu $y \neq x$, $x \in \operatorname{FV}(P)$ và $y \notin \operatorname{FV}(N)$;
5. $(\lambda y.P)[x := N] = \lambda z.(P[y := z][x := N])$ nếu $y \neq x$, $x \in \operatorname{FV}(P)$ và $y \in \operatorname{FV}(N)$, trong đó $z$ là biến đầu tiên trong $y', y'', y''', \dots$ khác $x$ và không thuộc $\operatorname{FV}(P) \cup \operatorname{FV}(N)$.

Phép toán này là **phép thế tránh bắt biến**.
:::

Định nghĩa này theo Curry và Feys [@curry1958]. Điều kiện 3 dừng lại ở một $\lambda$ ràng buộc $x$, nên chỉ các lần xuất hiện tự do của $x$ được thay, như trong điều kiện 3 của @def:fol-term-substitution. Điều kiện 5 là phép đổi tên. Trong điều kiện 5, hạng thức $P[y := z]$ có cùng kích thước với $P$, vì một biến thay một biến, nên phép đệ quy đi trên các hạng thức có kích thước nhỏ hơn và nó kết thúc. Tên mới $z$ không tự do trong $N$, nên không biến tự do nào của $N$ bị bắt, và nó không tự do trong $P$, nên cũng không biến tự do nào của $P$ bị bắt. Một cách chọn $z$ khác cho một kết quả tương đương α, và, với quy ước của @sec:ulc-terms, các biến ràng buộc của $M$ có thể được chọn ngoài $\operatorname{FV}(N) \cup \{ x \}$, để chỉ cần các điều kiện 1 tới 4.

Hàm `SubstNamed` của gói là định nghĩa này, từng điều kiện một, và nó ghi lại mỗi lần đổi tên của điều kiện 5.

```go file=examples/F7/ulc/subst.go region=named
// SubstNamed is the substitution M[x := N] on named terms, after Curry. When
// M is λy.P and the λy would capture a free y of N, it first renames y to z,
// the first name of y with one, two, three, ... primes that is not x and is
// free in neither P nor N. The renamings are written to the log, when the log
// is not nil.
func SubstNamed(m *Named, x string, n *Named, log *[]string) *Named {
    switch m.Kind {
    case Var:
        if m.Name == x {
            return n
        }
        return m
    case App:
        return NApp(SubstNamed(m.Fun, x, n, log), SubstNamed(m.Arg, x, n, log))
    }
    y := m.Name
    if y == x || !contains(FreeNames(m), x) {
        return m // x is not free in m, so nothing changes
    }
    if !contains(FreeNames(n), y) {
        return NLam(y, SubstNamed(m.Body, x, n, log))
    }
    z := y + "'"
    for contains(FreeNames(m.Body), z) || contains(FreeNames(n), z) || z == x {
        z += "'"
    }
    if log != nil {
        *log = append(*log, fmt.Sprintf("rename λ%s to λ%s", y, z))
    }
    body := SubstNamed(m.Body, y, NVar(z), log)
    return NLam(z, SubstNamed(body, x, n, log))
}

```

`ExampleSubstNamed` in ra năm phép thế, mỗi phép thế với danh sách các lần đổi tên của nó, danh sách này rỗng khi điều kiện 5 không được dùng. Trên bước của @fig:ulc-capture nó đổi tên một lần, và trên một hạng thức có hai toán tử ràng buộc cùng bắt biến nó đổi tên hai lần:

```text
(λy.xy)[x := y] = λy'.yy' [rename λy to λy']
(λy.λy'.xyy')[x := yy'] = λy''.λy'''.yy'y''y''' [rename λy to λy'' rename λy' to λy''']
(λy.yx)[x := z] = λy.yz []
(λx.yx)[x := z] = λx.yx []
(λz.xz)[x := y] = λz.yz []
```

Ở dòng thứ hai, tên mới đầu tiên $y'$ tự do trong $N = y y'$, nên điều kiện 5 lấy $y''$ cho $\lambda y$. Với $\lambda y'$ bên trong, các ứng viên là $y''$, $y'''$, và cứ thế; $y''$ giờ tự do trong thân, nên điều kiện 5 lấy $y'''$. Ba dòng cuối không cần đổi tên. Ở dòng thứ ba và dòng thứ năm, biến ràng buộc không tự do trong $N$, và ở dòng thứ tư $x$ bị ràng buộc, nên điều kiện 3 giữ nguyên hạng thức.

## Bổ đề thế

Hai phép thế làm lần lượt có thể đổi chỗ cho nhau, nếu phép thế thứ hai được đẩy vào trong phép thế thứ nhất. Bổ đề này chỉ nói về cú pháp, khác với bổ đề thế của F2, bổ đề nói về giá trị của các công thức. Các chứng minh tính hợp lưu dưới đây dựa trên nó.

::: theorem thm:ulc-substitution-lemma (Bổ đề thế)
Cho $x \neq y$ là các biến với $x \notin \operatorname{FV}(L)$. Khi đó với mọi hạng thức $M$ và $N$,
$$ M[x := N][y := L] = M[y := L][x := N[y := L]]. $$ {#eq:ulc-substitution-lemma}
:::

::: proof
Hai sự kiện đến trước, mỗi sự kiện bằng quy nạp theo kích thước của $M$. Nếu $x \notin \operatorname{FV}(M)$, thì $M[x := N] = M$. Và nếu $M =_\alpha M'$, thì $M[x := N] =_\alpha M'[x := N]$, nên phép thế được định nghĩa tốt trên các hạng thức sai khác α (@exr:ulc-substitution-alpha).

Theo sự kiện thứ hai, cả hai vế chỉ thay đổi sai khác α khi $M$ được thay bằng một hạng thức tương đương α, nên theo quy ước của @sec:ulc-terms ta có thể lấy các biến ràng buộc của $M$ khác $x$ và $y$ và không tự do trong $N$ hay $L$. Với một biến ràng buộc $z$ như vậy, với $u$ bằng $x$ hoặc $y$, và với mỗi hạng thức $Q$ mà $z$ không tự do trong đó,
$$ (\lambda z.P)[u := Q] = \lambda z.(P[u := Q]), $$ {#eq:ulc-under-lambda}
theo điều kiện 4 của @def:ulc-substitution nếu $u \in \operatorname{FV}(P)$, và theo điều kiện 3 và sự kiện thứ nhất nếu $u \notin \operatorname{FV}(P)$. Vậy không cần điều kiện 5 tại một $\lambda$ của $M$.

Bây giờ quy nạp theo kích thước của $M$.

Nếu $M = x$, cả hai vế là $N[y := L]$. Nếu $M = y$, vế trái là $y[y := L] = L$, vì $y \neq x$, và vế phải là $L[x := N[y := L]] = L$, theo sự kiện thứ nhất, vì $x \notin \operatorname{FV}(L)$. Nếu $M$ là một biến khác $z$, cả hai vế là $z$. Nếu $M = P Q$, cả hai vế tách ra theo điều kiện 2, và giả thiết quy nạp cho $P$ và cho $Q$ cho kết quả. Nếu $M = \lambda z.P$, thì $z$ không tự do trong $N$, $L$ hay $N[y := L]$, nên @eq:ulc-under-lambda đưa cả hai phép thế ở mỗi vế vào trong $\lambda$:
$$ (\lambda z.P)[x := N][y := L] = \lambda z.P[x := N][y := L] = \lambda z.P[y := L][x := N[y := L]], $$
theo giả thiết quy nạp cho $P$ và điều kiện 3 của @def:ulc-alpha, và vế phải là $(\lambda z.P)[y := L][x := N[y := L]]$.
:::

Không thể bỏ điều kiện $x \notin \operatorname{FV}(L)$ (@exr:ulc-substitution-lemma-fails). Phép thử `TestSubstitutionLemma` của gói kiểm tra @eq:ulc-substitution-lemma trên mọi hạng thức $M$ có kích thước tới $5$ với các biến tự do trong số $x$, $y$ và $z$, với ba cách chọn $N$ và hai cách chọn $L$.

::: check chk:ulc-substitution
1. Hãy tính $(\lambda z.x z)[x := z w]$.
2. Hãy tính $(x(\lambda x.x))[x := y]$.
3. Điều kiện nào của @def:ulc-substitution áp dụng cho $(\lambda y.y)[x := y]$, và kết quả là gì?
:::
