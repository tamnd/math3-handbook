---
title: Suy luận kiểu
source: content/F7-type-theory/02-simple-types/04-stlc-inference.md
source_hash: "6a05e682"
translator: agent
reviewed_by: ""
---

Mục này hỏi, với một λ-hạng thức thuần theo phong cách Curry, nó có những kiểu nào. Nó biến câu hỏi thành một tập các phương trình giữa các kiểu, giải chúng bằng phép hợp nhất của Robinson, và chứng minh rằng một hạng thức định kiểu được có một kiểu mà mọi kiểu của nó đều là trường hợp riêng. Thuật toán in ra mỗi phương trình và mỗi bước của lời giải.

## Phép thế và trường hợp riêng

Một phép thế kiểu là một ánh xạ $s$ từ hữu hạn biến kiểu tới các kiểu. Nó tác động lên một kiểu $A$ bằng cách đặt $s(\alpha)$ vào chỗ mỗi biến $\alpha$ của $A$ thuộc miền của nó, và nó để nguyên các kiểu cơ sở và các biến khác; $s(A)$ là kết quả. Một kiểu $A$ là một trường hợp riêng của một kiểu $B$ nếu $A = s(B)$ với một phép thế $s$ nào đó. Vậy $o \to (o \to o) \to o$ là một trường hợp riêng của $\alpha \to \beta \to \alpha$, với $s(\alpha) = o$ và $s(\beta) = o \to o$, và $\alpha \to \alpha$ là một trường hợp riêng của $\alpha \to \beta$, nhưng không theo chiều ngược lại. Nếu mỗi kiểu trong hai kiểu là một trường hợp riêng của kiểu kia, chúng chỉ khác nhau ở tên các biến.

Phép thế giữ các phép suy dẫn: nếu $\Gamma \vdash M : A$, thì $s(\Gamma) \vdash M : s(A)$, trong đó $s(\Gamma)$ áp dụng $s$ cho mỗi kiểu trong $\Gamma$. Áp dụng $s$ cho mọi kiểu trong phép suy dẫn cho phép suy dẫn mới, vì mỗi quy tắc vẫn là một quy tắc. Vậy các kiểu của một hạng thức đóng là đóng với phép lấy trường hợp riêng, và câu trả lời tốt nhất cho câu hỏi “$M$ có những kiểu nào?” là một kiểu nhận mọi kiểu khác làm trường hợp riêng.

::: definition def:stlc-unifier (Phép thế hợp nhất và kiểu chính)
1. Một phương trình kiểu là một cặp kiểu, viết là $A = B$. Một **phép thế hợp nhất** của một tập hữu hạn $E$ các phương trình kiểu là một phép thế $s$ với $s(A) = s(B)$ cho mỗi phương trình $A = B$ trong $E$.
2. Một phép thế hợp nhất $\sigma$ của $E$ là tổng quát nhất nếu mọi phép thế hợp nhất $s$ của $E$ phân tích qua nó: $s(A) = s(\sigma(A))$ cho mọi kiểu $A$.
3. Một **kiểu chính** của một hạng thức thuần đóng $M$ là một kiểu $A$ với $\vdash M : A$ sao cho mọi kiểu $B$ với $\vdash M : B$ là một trường hợp riêng của $A$.
:::

::: lean def:stlc-unifier
:::

Hàm đồng nhất $\lambda x.x$ có kiểu chính $\alpha \to \alpha$: mỗi kiểu của nó là $B \to B$ với một $B$ nào đó, tức là trường hợp riêng $\alpha := B$. Hai kiểu chính của một hạng thức là trường hợp riêng của nhau, nên chúng chỉ khác nhau ở tên các biến, và ta nói về kiểu chính.

Ở phần 2 điều kiện nói rằng $s = s \circ \sigma$, nên $s$ trước hết làm điều $\sigma$ làm rồi làm thêm. Vậy $s(A)$ là một trường hợp riêng của $\sigma(A)$ cho mọi $A$: phép thế hợp nhất tổng quát nhất đưa ra ít lựa chọn nhất.

## Phương trình kiểu

Để định kiểu một hạng thức đóng $M$, hãy cho mỗi biến ràng buộc của $M$ một biến kiểu mới, một biến cho mỗi $\lambda$, và cho mỗi phép áp dụng trong $M$ một biến kiểu mới cho giá trị của nó. Khi đó các quy tắc của @def:stlc-typing nói kiểu của mỗi hạng thức con phải là gì. Kiểu $\tau(P)$ của một hạng thức con $P$ là biến của $x$ nếu $P$ là biến $x$. Kiểu này là $t_x \to \tau(Q)$ nếu $P = \lambda x.Q$ và $t_x$ là biến của $x$, và là biến mới $t_P$ nếu $P$ là một phép áp dụng $Q R$. Mỗi phép áp dụng $Q R$ cho phương trình
$$ \tau(Q) = \tau(R) \to t_{Q R}, $$
phương trình nói rằng $Q$ là một hàm đưa kiểu của $R$ tới kiểu của $Q R$. Tập $E(M)$ các phương trình này có một phương trình cho mỗi phép áp dụng trong $M$.

Hàm `Equations` của gói tính $\tau(M)$ và $E(M)$ trong một lần duyệt qua hạng thức.

Với $S = \lambda x.\lambda y.\lambda z.x z(y z)$ các biến của $x$, $y$ và $z$ là $t_1$, $t_2$ và $t_3$, và các phép áp dụng $x z$, $y z$ và $x z(y z)$ nhận $t_4$, $t_5$ và $t_6$. Ba phương trình là
$$ t_1 = t_3 \to t_4, \qquad t_2 = t_3 \to t_5, \qquad t_4 = t_5 \to t_6, $$
và $\tau(S) = t_1 \to t_2 \to t_3 \to t_6$.

::: proposition prop:stlc-equations (Các kiểu là các nghiệm của các phương trình) {lean="none: các phương trình kiểu được định nghĩa trên các hạng thức có tên với các biến buộc khác nhau, và chứng minh cả hai phần đều dài"}
Cho $M$ là một hạng thức thuần đóng có các biến ràng buộc đều khác nhau, và $\tau(M)$ và $E(M)$ như trên.

1. Nếu $s$ là một phép thế hợp nhất của $E(M)$, thì $\vdash M : s(\tau(M))$.
2. Nếu $\vdash M : B$, thì có một phép thế hợp nhất $s$ của $E(M)$ với $s(\tau(M)) = B$.
:::

::: proof
Với một hạng thức con $P$ của $M$, gọi $\Gamma_P$ là ngữ cảnh cho mỗi biến bị một $\lambda$ phía trên $P$ ràng buộc biến kiểu của nó. Phần 1 suy ra từ phát biểu $s(\Gamma_P) \vdash P : s(\tau(P))$ cho mỗi hạng thức con $P$, được chứng minh bằng quy nạp trên $P$. Với một biến nó là quy tắc var. Với $P = \lambda x.Q$ nó suy ra từ phát biểu cho $Q$, có ngữ cảnh là $\Gamma_P, x : t_x$, bằng ${\to}\mathrm{I}$. Với $P = Q R$ các phát biểu cho $Q$ và $R$ cho các kiểu $s(\tau(Q))$ và $s(\tau(R))$, và vì $s$ là một phép thế hợp nhất, $s(\tau(Q)) = s(\tau(R)) \to s(t_P)$; nên ${\to}\mathrm{E}$ áp dụng được. Với $P = M$ ngữ cảnh là rỗng.

Với phần 2, lấy một phép suy dẫn của $\vdash M : B$. Mỗi hạng thức con $P$ của $M$ là hạng thức của đúng một phán đoán của phép suy dẫn, vì các quy tắc đi theo cây của hạng thức. Mỗi $\lambda x$ của $M$ được tháo rời bởi một quy tắc ${\to}\mathrm{I}$, quy tắc cho $x$ một kiểu. Gọi $s(t_x)$ là kiểu này của $x$, và $s(t_P)$ là kiểu của phán đoán của phép áp dụng $P$. Bằng quy nạp trên $P$, phán đoán của $P$ có kiểu $s(\tau(P))$; tại gốc điều này cho $s(\tau(M)) = B$. Với một phép áp dụng $Q R$, quy tắc ${\to}\mathrm{E}$ cho $Q$ kiểu $s(\tau(R)) \to s(t_{Q R})$, cũng là $s(\tau(Q))$, nên $s$ thỏa mãn phương trình của $Q R$.
:::

Vậy các kiểu của $M$ là các giá trị $s(\tau(M))$ của các phép thế hợp nhất của $E(M)$, và tìm chúng là giải các phương trình giữa các cây.

## Phép hợp nhất

::: algorithm alg:stlc-infer (Suy luận kiểu bằng phép hợp nhất)
Đầu vào: một hạng thức thuần đóng $M$. Đầu ra: kiểu chính của $M$, hoặc câu trả lời rằng $M$ không có kiểu.

1. Đổi tên các biến ràng buộc của $M$ để chúng đều khác nhau. Tính $\tau(M)$ và danh sách $E = E(M)$, và cho $\sigma$ là phép thế rỗng.
2. Nếu $E$ rỗng, dừng: đầu ra là $\sigma(\tau(M))$, với các biến của nó được đổi tên thành $\alpha, \beta, \gamma, \dots$ theo thứ tự xuất hiện đầu tiên.
3. Lấy phương trình đầu tiên $A = B$ ra khỏi $E$.
4. Nếu $A$ và $B$ là cùng một kiểu, bỏ phương trình.
5. Nếu không, nếu một vế là một biến $\alpha$ và vế kia là một kiểu $C$: nếu $\alpha$ xuất hiện trong $C$, thất bại. Nếu không, đặt $C$ vào chỗ $\alpha$ trong mọi phương trình của $E$ và trong mọi kiểu $\sigma(\beta)$, và thêm $\alpha \mapsto C$ vào $\sigma$.
6. Nếu không, nếu $A = A_1 \to A_2$ và $B = B_1 \to B_2$, đặt hai phương trình $A_1 = B_1$ và $A_2 = B_2$ vào đầu $E$.
7. Nếu không, thất bại: phương trình đặt một kiểu cơ sở bằng một kiểu cơ sở khác hoặc bằng một mũi tên.
8. Quay lại bước 2.
:::

::: lean alg:stlc-infer
:::

Bước 5 là bước giải cho một biến, và phép thử trong đó là phép kiểm tra xuất hiện. Phương trình $t_1 = t_1 \to t_2$ của hạng thức $\lambda x.x x$ thất bại ở đó: không cây nào bằng một cây có nó là một phần thực sự. Các bước 4 tới 7 là hàm `Unify`, hàm viết một dòng nhật ký ở mỗi bước: “drop” cho bước 4, “put” cho bước 5, “split” cho bước 6 và “fail”.

```go file=examples/F7/stlc/infer.go region=stlc-unify
// Unify solves the equations by Robinson's method and logs each step. It
// takes the first equation: if both sides are equal it drops it; if one side
// is a variable that does not occur in the other side, it puts the other
// side for the variable everywhere; if both sides are arrows it replaces the
// equation by the equations of the two halves; otherwise there is no
// solution.
func Unify(eqs []Equation, log *[]string) (Subst, error) {
    s := Subst{}
    todo := append([]Equation(nil), eqs...)
    for len(todo) > 0 {
        e := todo[0]
        todo = todo[1:]
        l, r := e.L, e.R
        switch {
        case TEqual(l, r):
            *log = append(*log, "drop "+e.String())
        case l.Kind == TVar || r.Kind == TVar:
            if l.Kind != TVar {
                l, r = r, l
            }
            if occurs(l.Name, r) {
                *log = append(*log, fmt.Sprintf("fail %s: %s occurs in %s", e, l, r))
                return nil, fmt.Errorf("no solution: %s occurs in %s", l, r)
            }
            *log = append(*log, fmt.Sprintf("put %s for %s", r, l))
            one := Subst{l.Name: r}
            for x, b := range s {
                s[x] = one.Apply(b)
            }
            s[l.Name] = r
            for k := range todo {
                todo[k] = Equation{one.Apply(todo[k].L), one.Apply(todo[k].R)}
            }
        case l.Kind == r.Kind && l.Kind != Base:
            *log = append(*log, "split "+e.String())
            todo = append([]Equation{{l.L, r.L}, {l.R, r.R}}, todo...)
        default:
            *log = append(*log, "fail "+e.String())
            return nil, fmt.Errorf("no solution: %s", e)
        }
    }
    return s, nil
}

```

::: proposition prop:stlc-unification (Phép hợp nhất của Robinson) {lean="none: chứng minh tính dừng và tính tổng quát nhất của phép hợp nhất cần một lập luận dài bằng độ đo trên các phương trình"}
Các bước 3 tới 8 của @alg:stlc-infer dừng trên mọi danh sách hữu hạn $E$ các phương trình kiểu. Nếu chúng thất bại, $E$ không có phép thế hợp nhất nào. Nếu chúng dừng với $E$ rỗng, phép thế $\sigma$ là một phép thế hợp nhất tổng quát nhất của danh sách mà chúng bắt đầu.
:::

::: proof
Về tính dừng, gọi $v$ là số biến kiểu khác nhau trong $E$ ở đầu một vòng, tính cả phương trình được chọn. Gọi $n$ là số ký hiệu trong $E$ lúc đó, với mỗi nguyên tử và mỗi mũi tên là một ký hiệu. Bước 4 không làm tăng $v$ và làm giảm $n$. Bước 5 làm giảm $v$. Sau bước này, $\alpha$ không còn xuất hiện trong $E$, vì $C$ đã được đặt vào mỗi lần xuất hiện của nó và $C$ không chứa $\alpha$, và các biến của $C$ đã có trong $E$ từ trước. Bước 6 không thay đổi $v$ và làm giảm $n$ đi $2$, hai mũi tên của $A$ và $B$. Vậy cặp $(v, n)$ giảm theo thứ tự từ điển ở mỗi bước không dừng, và một dãy giảm ngặt các cặp số tự nhiên theo thứ tự này là hữu hạn.

Về phần còn lại, gọi $E_0$ là danh sách ban đầu, và viết $\bar{\sigma}$ cho tập các phương trình $\alpha = \sigma(\alpha)$ với $\alpha$ thuộc miền của $\sigma$. Bất biến là: một phép thế $s$ là một phép thế hợp nhất của $E_0$ đúng khi nó là một phép thế hợp nhất của $E \cup \bar{\sigma}$, và không biến nào thuộc miền của $\sigma$ xuất hiện trong $E$ hay trong bất kỳ kiểu $\sigma(\beta)$ nào. Nó đúng lúc bắt đầu, khi $E = E_0$ và $\sigma$ rỗng. Bước 4 bỏ một phương trình mà mọi phép thế đều thỏa mãn. Bước 6 thay $A_1 \to A_2 = B_1 \to B_2$ bằng $A_1 = B_1$ và $A_2 = B_2$, và hai kiểu mũi tên bằng nhau đúng khi hai nửa của chúng bằng nhau. Ở bước 5, một phép thế $s$ với $s(\alpha) = s(C)$ cho $s(D) = s(D')$ với mỗi kiểu $D$ và kiểu $D'$ nhận được từ $D$ bằng cách đặt $C$ vào chỗ $\alpha$. Vậy $s$ thỏa mãn các phương trình cũ đúng khi nó thỏa mãn $\alpha = C$ và các phương trình mới. Sau bước 5, $\alpha$ không xuất hiện trong $E$ hay trong các kiểu của $\sigma$, và $C$ không chứa biến nào thuộc miền của $\sigma$ cũ, vì $C$ đã nằm trong $E$. Vậy nửa sau của bất biến lại đúng.

Nếu bước 5 thất bại, thì $\alpha$ xuất hiện trong $C$ và $C \ne \alpha$, nên với mọi $s$ cây $s(C)$ có $s(\alpha)$ là một phần thực sự, và $s(\alpha) \ne s(C)$. Nếu bước 7 thất bại, phương trình là $o = o'$ với hai kiểu cơ sở khác nhau hoặc $o = B_1 \to B_2$ hoặc $B_1 \to B_2 = o$, và không phép thế nào thay đổi một kiểu cơ sở. Trong cả hai trường hợp một phương trình nào đó của $E$ không có phép thế hợp nhất, và theo bất biến $E_0$ cũng không có.

Nếu các bước dừng với $E$ rỗng, bất biến nói rằng các phép thế hợp nhất của $E_0$ là các phép thế hợp nhất của $\bar{\sigma}$. Phép thế $\sigma$ là một phép như vậy: $\sigma(\sigma(\alpha)) = \sigma(\alpha)$, vì $\sigma(\alpha)$ không chứa biến nào thuộc miền của $\sigma$. Mọi phép thế hợp nhất $s$ thỏa mãn $s(\alpha) = s(\sigma(\alpha))$ với $\alpha$ thuộc miền của $\sigma$, và với mọi biến khác $\sigma(\alpha) = \alpha$. Vậy $s(\sigma(A)) = s(A)$ cho mọi kiểu $A$, và $\sigma$ là tổng quát nhất.
:::

::: theorem thm:stlc-principal (Kiểu chính) {lean="none: chứng minh cần tính đúng đắn của phép hợp nhất và của các phương trình kiểu, mà Lean chưa có"}
Một hạng thức thuần đóng $M$ là định kiểu được đúng khi @alg:stlc-infer thành công trên nó, và khi đó đầu ra là một kiểu chính của $M$.
:::

::: proof
Nếu thuật toán thất bại, thì $E(M)$ không có phép thế hợp nhất nào theo @prop:stlc-unification, và $M$ không có kiểu theo phần 2 của @prop:stlc-equations. Nếu nó thành công, nó kết thúc với một phép thế hợp nhất tổng quát nhất $\sigma$ của $E(M)$. Theo phần 1 của @prop:stlc-equations, $\vdash M : \sigma(\tau(M))$, và phép đổi tên các biến ở bước 2 giữ nguyên điều này, vì một phép đổi tên là một phép thế. Nếu $\vdash M : B$, thì phần 2 cho một phép thế hợp nhất $s$ với $s(\tau(M)) = B$. Vì $\sigma$ là tổng quát nhất, $B = s(\tau(M)) = s(\sigma(\tau(M)))$, một trường hợp riêng của $\sigma(\tau(M))$.
:::

## Các lần chạy

Báo cáo của gói in ra các phương trình, nhật ký của phép hợp nhất và kiểu. @fig:stlc-unification trình bày lần chạy trên $S$.

::: figure fig:stlc-unification {fig=f7-stlc-unification width=1.0}
Suy luận kiểu cho $S = \lambda x.\lambda y.\lambda z.x z(y z)$. Trái: cây của $S$ với biến kiểu của mỗi biến ràng buộc và của mỗi phép áp dụng. Giữa: ba phương trình, mỗi phương trình cho một phép áp dụng. Phải: ba bước của phép hợp nhất, mỗi bước đặt một kiểu vào chỗ một biến, và kiểu chính thu được sau khi các biến được đổi tên.
:::

`ExampleReport` chạy phép suy luận trên bảy hạng thức; đầu ra của nó bắt đầu

```text
λx.x
  type α → α
λx.λy.x
  type α → β → α
λx.λy.λz.xz(yz)
  equation t1 = t3 → t4
  equation t2 = t3 → t5
  equation t4 = t5 → t6
  put t3 → t4 for t1
  put t3 → t5 for t2
  put t5 → t6 for t4
  type (α → β → γ) → (α → β) → α → γ
```

$I$ và $K$ không có phép áp dụng nào, nên chúng không có phương trình nào, và kiểu của chúng chính là $\tau$. Với $S$ ba bước lần lượt giải cho $t_1$, $t_2$ và $t_4$, và $\sigma(\tau(S))$ là $(t_3 \to t_5 \to t_6) \to (t_3 \to t_5) \to t_3 \to t_6$, mà phép đổi tên in ra với $\alpha$, $\beta$, $\gamma$. Đây là hình dạng của tiên đề H2 của hệ Hilbert của F2, $(\varphi \to (\psi \to \chi)) \to ((\varphi \to \psi) \to (\varphi \to \chi))$, và kiểu $\alpha \to \beta \to \alpha$ của $K$ có hình dạng của tiên đề H1 của nó, $\varphi \to (\psi \to \varphi)$, như Curry đã thấy năm 1934 [@curry1934]. Trên $\lambda f.\lambda x.f(f x)$ hai phương trình là $t_1 = t_2 \to t_3$ và $t_1 = t_3 \to t_4$. Sau khi giải cho $t_1$, phương trình thứ hai trở thành $t_2 \to t_3 = t_3 \to t_4$, và bước tách buộc $t_2 = t_3 = t_4$: một hàm được áp dụng cho chính giá trị của nó phải có cùng kiểu cho đối số và giá trị. Trên $\lambda x.x x$ phương trình duy nhất $t_1 = t_1 \to t_2$ thất bại ở phép kiểm tra xuất hiện. Lần chạy trên $S K K$ có $5$ phương trình và $15$ bước và kết thúc với $\alpha \to \alpha$, kiểu của hàm đồng nhất, hàm mà $S K K$ tính (@exr:stlc-skk).

Kiểu chính của bản xóa kiểu của một hạng thức phong cách Church cho biết các kiểu phong cách Church nào là có thể: nếu $\vdash M : A$ theo phong cách Church, thì $A$ là một trường hợp riêng của kiểu chính của $|M|$. Phép kiểm tra `TestChurchCurry` kiểm tra điều này trên bốn hạng thức, với một hàm `Instance` khớp một kiểu với một kiểu khác.

## Let và Lean

Hạng thức $(\lambda i.i\,i)(\lambda x.x)$ không có kiểu, vì $i\,i$ không có, dù kết quả rút gọn $\lambda x.x$ của nó có một kiểu. Một chương trình thường muốn đặt tên cho một hàm và dùng nó tại hai kiểu, như $i$ được dùng ở đây. Ngôn ngữ ML của Milner thêm một dạng $\operatorname{let} x = N \operatorname{in} M$, được định kiểu như thể mỗi $x$ trong $M$ là một bản sao của $N$. Kiểu chính của $N$ được tính trước, các biến kiểu của nó được tổng quát hóa, và mỗi lần xuất hiện của $x$ trong $M$ nhận trường hợp riêng của riêng nó [@milner1978]. Khi đó $\operatorname{let} i = \lambda x.x \operatorname{in} i\,i$ có kiểu $\alpha \to \alpha$. Milner chứng minh rằng một chương trình ML có kiểu không đi sai khi chạy, và đưa ra thuật toán W, thuật toán mở rộng @alg:stlc-infer cho $\operatorname{let}$. Damas và Milner chứng minh năm 1982 rằng W vẫn tìm ra các kiểu chính [@damasmilner1982]. Đây là phép suy luận kiểu của ML, OCaml và Haskell. @exr:stlc-milner đi qua nó.

Lean không suy ra các kiểu chính. Nó theo phong cách Church. Khi một biến ràng buộc không có kiểu, bộ tinh chế giải tìm kiểu còn thiếu từ phần còn lại của hạng thức, bằng phép hợp nhất như ở bước 5. Bộ tinh chế là phần của Lean mà F4 mô tả dưới tên [[elaboration|sự tinh chế]]. Nó không tổng quát hóa các biến còn lại. Vì thế `#check fun f x => f (f x)` là một lỗi, với thông báo rằng một hàm được mong đợi tại `f`: không gì cố định kiểu của `f`, và Lean không biến nó thành một biến kiểu. Một hàm đa hình phải nhận kiểu của nó làm một đối số, như Chương 5 giải thích.

```lean
example : (Nat → Nat) → Nat → Nat := fun f x => f (f x)
def twice {α : Type} (f : α → α) (x : α) : α := f (f x)
#check @twice
```

Dòng đầu được kiểm tra thành công: bộ tinh chế lấy các kiểu của `f` và `x` từ kiểu được mong đợi. Dòng thứ hai cho biến kiểu như một đối số ẩn, và `#check @twice` in ra `@twice : {α : Type} → (α → α) → α → α`, kiểu chính của $\lambda f.\lambda x.f(f x)$ với $\alpha$ là một tham số.

::: check chk:stlc-inference
1. Hãy viết các phương trình của $\lambda x.\lambda y.y x$, giải chúng, và cho kiểu chính của nó.
2. $o \to o \to o$ có là một trường hợp riêng của $\alpha \to \beta \to \alpha$ không? $(o \to o) \to o \to o$ thì sao? $\alpha \to \alpha$ có là một trường hợp riêng của $\alpha \to \beta \to \alpha$ không?
3. Bước nào của @alg:stlc-infer thất bại trên $\lambda x.\lambda y.x y(y x)$?
:::
