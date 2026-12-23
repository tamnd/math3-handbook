---
title: "Định lý Lie"
source: content/A9-lie-algebras/03-nilpotent-solvable/05-nsol-lie.md
source_hash: "aee1a823"
translator: agent
reviewed_by: ""
---

Mỗi $x \in \mathfrak{b}_n$ có $x e_1 = x_{11} e_1$, nên $e_1$ là một vectơ riêng chung. Định lý Lie nói rằng trên $\mathbb{C}$ mọi đại số Lie giải được các ma trận đều có một vectơ như thế. Một vectơ riêng chung của một đại số Lie $L \subseteq \mathfrak{gl}(V)$ là một vectơ $v \ne 0$ với $xv \in kv$ cho mọi $x \in L$. Khi đó $xv = \lambda(x) v$ với một hàm $\lambda \colon L \to k$, và $\lambda$ tuyến tính, vì $(sx + ty)v = (s\lambda(x) + t\lambda(y))v$.

Bước chính của chứng minh là bổ đề sau, và đặc số $0$ được dùng ở dòng cuối cùng của nó.

::: lemma lem:nsol-invariance (Bổ đề bất biến) {lean="none: Mathlib uses the invariance lemma only inside its proof of Lie's theorem, in a private form"}
Cho $k$ là một trường đặc số $0$, cho $L$ là một đại số con của $\mathfrak{gl}(V)$, cho $I$ là một iđêan của $L$, và cho $\lambda \colon I \to k$ tuyến tính. Khi đó không gian

$$
W = \{w \in V : aw = \lambda(a) w \text{ với mọi } a \in I\}
$$

bất biến dưới mọi $x \in L$.
:::

::: proof
Cho $x \in L$ và $w \in W$, và cho $a \in I$. Vì $[a, x] \in I$,

$$
a(xw) = x(aw) + [a, x]w = \lambda(a)\, xw + \lambda([a, x])\, w.
$$

Vậy $xw \in W$ ngay khi $\lambda([a, x]) = 0$ với mọi $a \in I$. Nếu $W = 0$ thì không có gì phải chứng minh, nên ta cố định $w \ne 0$ trong $W$. Gọi $U_j$ là không gian sinh bởi $w, xw, \dots, x^{j-1}w$, với $U_0 = 0$. Gọi $m$ là $j$ nhỏ nhất với $x^j w \in U_j$. Khi đó $U = U_m$ có cơ sở $w, xw, \dots, x^{m-1}w$, và $xU \subseteq U$.

Ta chỉ ra rằng với mọi $a \in I$ và $1 \le j \le m$,

$$
a x^{j-1} w \in \lambda(a) x^{j-1} w + U_{j-1}.
$$

Với $j = 1$ điều này nói rằng $aw = \lambda(a) w$. Giả sử nó đúng với $j$ và với mọi $a \in I$. Khi đó $a x^j w = x(a x^{j-1}w) + [a, x] x^{j-1} w$. Số hạng thứ nhất nằm trong $x(\lambda(a) x^{j-1}w + U_{j-1}) \subseteq \lambda(a) x^j w + U_j$. Số hạng thứ hai nằm trong $U_j$, theo khẳng định cho phần tử $[a, x]$ của $I$. Điều này chứng minh khẳng định cho $j + 1$.

Vậy mỗi $a \in I$ chuyển $U$ vào $U$, và ma trận của nó trong cơ sở $w, \dots, x^{m-1}w$ là tam giác trên với mọi phần tử đường chéo bằng $\lambda(a)$. Vậy $\operatorname{tr}(a|_U) = m\lambda(a)$. Giờ ta áp dụng điều này cho $[a, x] \in I$. Cả $a$ và $x$ đều chuyển $U$ vào $U$, nên $[a, x]|_U = a|_U x|_U - x|_U a|_U$ có vết $0$. Vậy $m\lambda([a, x]) = 0$. Vì $k$ có đặc số $0$ và $m \ge 1$, $m \ne 0$ trong $k$, và $\lambda([a, x]) = 0$.
:::

Định lý cần các trị riêng tồn tại, nên ta làm việc trên $\mathbb{C}$. Kết quả tiếp theo là **định lý Lie**.

::: theorem thm:nsol-lie (Định lý Lie)
Cho $V \ne 0$ là một không gian vectơ hữu hạn chiều trên $\mathbb{C}$, và cho $L$ là một đại số con giải được của $\mathfrak{gl}(V)$. Khi đó $L$ có một vectơ riêng chung: có $v \ne 0$ trong $V$ và một ánh xạ tuyến tính $\lambda \colon L \to \mathbb{C}$ với $xv = \lambda(x) v$ cho mọi $x \in L$.
:::

::: proof
Quy nạp theo $\dim L$. Nếu $L = 0$, mọi $v \ne 0$ đều được với $\lambda = 0$. Cho $\dim L \ge 1$ và giả sử định lý đúng với các số chiều nhỏ hơn. Vì $L$ giải được, $[L, L] \ne L$; nếu không thì $L^{(i)} = L \ne 0$ với mọi $i$. Chọn một không gian con $K$ có đối chiều $1$ trong $L$ chứa $[L, L]$. Khi đó $K$ là một iđêan, vì $[L, K] \subseteq [L, L] \subseteq K$. Nó giải được theo @prop:nsol-solvable-closed. Bằng quy nạp $K$ có một vectơ riêng chung $w$, với $aw = \lambda(a) w$ cho $a \in K$. Theo @lem:nsol-invariance, không gian $W$ gồm các vectơ mà trên đó mỗi $a \in K$ tác động như $\lambda(a)$ là bất biến dưới $L$, và $w \in W$. Chọn $z \in L$ ngoài $K$, để $L = K + \mathbb{C}z$. Vì $W \ne 0$ và $\mathbb{C}$ đóng đại số, $z|_W$ có một vectơ riêng $v \in W$, với $zv = cv$. Khi đó $(a + sz)v = (\lambda(a) + sc)v$ với $a \in K$ và $s \in \mathbb{C}$.
:::

::: lean thm:nsol-lie
:::

Chứng minh đã dùng hai điều về $\mathbb{C}$: đặc số của nó là $0$, trong bổ đề, và nó đóng đại số, cho vectơ riêng của $z$. Vậy chứng minh đúng trên mọi trường đóng đại số có đặc số $0$. @fig:nsol-lie-eigenvector vẽ bước cuối cùng.

::: figure fig:nsol-lie-eigenvector {fig=a9-nsol-lie-eigenvector width=0.85}
Bước cuối cùng của chứng minh @thm:nsol-lie. Bên trong $V$, không gian $W$ mà trên đó mỗi $a$ trong iđêan $K$ tác động như số $\lambda(a)$. Bổ đề bất biến nói rằng $z$ chuyển $W$ vào chính nó. Khi đó một vectơ riêng $v$ của $z$ bên trong $W$ là một vectơ riêng chung của $L = K + \mathbb{C}z$.
:::

::: example ex:nsol-lie-r2 (Chứng minh chạy trên đại số với $[x, y] = y$)
Cho $L$ có cơ sở $x, y$ với $[x, y] = y$, và cho nó tác động lên chính nó bởi $\operatorname{ad}$. Trong cơ sở $x, y$,

$$
\operatorname{ad} x = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}, \qquad \operatorname{ad} y = \begin{pmatrix} 0 & 0 \\ -1 & 0 \end{pmatrix}.
$$

Ở đây $[L, L] = \mathbb{C} y$ có đối chiều $1$, nên $K = \mathbb{C} y$. Vectơ riêng chung $w = y$ của $K$ có $\lambda(y) = 0$. Không gian $W$ là hạt nhân của $\operatorname{ad} y$, đường thẳng $\mathbb{C} y$. Nó bất biến dưới $\operatorname{ad} x$, như bổ đề nói, vì $[x, y] = y$. Vậy $z = x$ có vectơ riêng $v = y$ trong $W$ với trị riêng $1$. Vectơ riêng chung là $y$, với $\lambda(x) = 1$ và $\lambda(y) = 0$.
:::

Chứng minh này là một thuật toán khi các trị riêng hữu tỉ.

::: algorithm alg:nsol-common-eigenvector (Một vectơ riêng chung theo các bước của chứng minh Lie)
Đầu vào: một cơ sở của một đại số Lie giải được $L \subseteq \mathfrak{gl}_n(\mathbb{Q})$ và một cơ sở của một không gian con $W$ của $\mathbb{Q}^n$ mà $L$ chuyển vào chính nó, lúc đầu $W = \mathbb{Q}^n$. Đầu ra: một vectơ riêng chung của $L$ trong $W$, hoặc báo rằng $[L, L] = L$ hoặc rằng một trị riêng không hữu tỉ.

1. nếu $L = 0$, trả về vectơ cơ sở đầu tiên của $W$.
2. tính một cơ sở của $[L, L]$. Nếu nó có $\dim L$ phần tử, báo rằng $L$ không giải được.
3. mở rộng nó thành một cơ sở của $L$. Đặt $K$ là không gian sinh bởi mọi vectơ trừ vectơ cuối $z$; nó chứa $[L, L]$.
4. gọi thuật toán trên $K$ và $W$, và nhận $w$ với $aw = \lambda(a)w$ cho $a \in K$.
5. giải hệ tuyến tính $aw' = \lambda(a)w'$, với $a$ trong cơ sở của $K$ và $w'$ trong $W$. Hệ này cho một cơ sở của không gian trọng $W'$. Kiểm tra rằng $z$ chuyển $W'$ vào $W'$.
6. lấy $u \ne 0$ trong $W'$. Tìm hệ thức đầu tiên $m(z)u = 0$ giữa $u, zu, z^2u, \dots$. Tìm một nghiệm hữu tỉ $c$ của $m$ bằng phép thử nghiệm hữu tỉ. Trả về $q(z)u$, trong đó $q = m/(t - c)$.
:::

Ở bước 6, $q(z)u \ne 0$, vì $q$ có bậc nhỏ hơn $m$, và $(z - c)q(z)u = m(z)u = 0$. Phép kiểm tra ở bước 5 không bao giờ thất bại trên $\mathbb{Q}$, theo @lem:nsol-invariance.

```go file=examples/A9/series/series.go region=common-eigenvector
if len(l) == 0 {
    return w[0], nil // L = 0
}
d := BracketSpace(l, l)
if len(d) == len(l) {
    return nil, ErrNotSolvable
}
all := Basis(append(append([]Mat{}, d...), l...))
// K is an ideal of codimension 1.
k, z := all[:len(all)-1], all[len(all)-1]
u, err := lieStep(k, w) // a common eigenvector of K
if err != nil {
    return nil, err
}
ws := weightSpace(k, u, w)
for _, x := range ws { // the invariance lemma
    if !inSpan(ws, z.Apply(x)) {
        return nil, ErrNotInvariant
    }
}
return eigenvectorIn(z, ws)
```

::: corollary cor:nsol-triangular (Đại số giải được là tam giác) {lean="none: the flag form of Lie's theorem; Mathlib gives a common eigenvector, not a full flag"}
Cho $V$ có số chiều $n \ge 1$ trên $\mathbb{C}$.

1. Nếu $L \subseteq \mathfrak{gl}(V)$ giải được, thì có một cờ $0 = V_0 \subset V_1 \subset \dots \subset V_n = V$ với $x V_i \subseteq V_i$ cho mọi $x \in L$ và mọi $i$. Trong một cơ sở thích ứng với cờ, mọi phần tử của $L$ là tam giác trên.
2. Nếu $L$ là một đại số Lie giải được có số chiều $n$ trên $\mathbb{C}$, thì có các iđêan $0 = L_0 \subset L_1 \subset \dots \subset L_n = L$ với $\dim L_i = i$.
:::

::: proof
1. Quy nạp theo $n$. Định lý Lie cho một vectơ riêng chung $v_1$, và $V_1 = \mathbb{C}v_1$ bất biến dưới $L$. Các ánh xạ cảm sinh trên $V/V_1$ tạo thành một đại số con giải được của $\mathfrak{gl}(V/V_1)$, là ảnh của $L$, theo @prop:nsol-solvable-closed. Bằng quy nạp nó có một cờ bất biến, và các nghịch ảnh trong $V$ cho cờ của $V$.
2. Ảnh $\operatorname{ad} L \subseteq \mathfrak{gl}(L)$ giải được. Phần 1 với $V = L$ cho một cờ các không gian con $L_i$ với $[x, L_i] \subseteq L_i$ cho mọi $x \in L$. Đây là các iđêan.
:::

Hai toán tử giao hoán $S$ và $T$ sinh ra một đại số Lie abel, do đó giải được. Với nó @thm:nsol-lie và @cor:nsol-triangular cho A2, @prop:inv-common-eigenvector và @prop:inv-simultaneous-triangular trên $\mathbb{C}$. Ở đây bổ đề là sự kiện $T$ chuyển mỗi không gian riêng của $S$ vào chính nó.

::: corollary cor:nsol-derived-nilpotent (Đại số dẫn xuất lũy linh) {lean="none: needs the flag form of Lie's theorem, which Mathlib does not state"}
Cho $L$ là một đại số Lie giải được hữu hạn chiều trên $\mathbb{C}$. Khi đó $[L, L]$ lũy linh.
:::

::: proof
Theo @cor:nsol-triangular, phần 1, áp dụng cho đại số giải được $\operatorname{ad} L \subseteq \mathfrak{gl}(L)$, có một cơ sở của $L$ mà trong đó mọi $\operatorname{ad} x$ là tam giác trên. Móc của hai ma trận tam giác trên là tam giác trên ngặt, như trong @sec:nsol-opening, và $\operatorname{ad}[x, y] = [\operatorname{ad} x, \operatorname{ad} y]$. Vậy $\operatorname{ad}_L u$ là tam giác trên ngặt, do đó lũy linh, với mọi $u \in [L, L]$. Khi đó hạn chế của $\operatorname{ad}_L u$ lên $[L, L]$ cũng lũy linh. Theo @thm:nsol-engel, $[L, L]$ lũy linh.
:::

Chẳng hạn $[\mathfrak{b}_n, \mathfrak{b}_n] = \mathfrak{n}_n$ lũy linh. Chiều ngược lại đúng trên mọi trường. Nếu $[L, L]$ lũy linh, nó giải được theo @prop:nsol-nilpotent-solvable. Ngoài ra $L/[L, L]$ là abel, nên $L$ giải được theo @prop:nsol-solvable-closed.

::: corollary cor:nsol-irreducible-one (Môđun bất khả quy của đại số giải được) {lean="none: needs Lie's theorem over an algebraically closed field in the form of irreducible modules; Mathlib does not state it"}
Cho $L$ là một đại số Lie giải được trên $\mathbb{C}$, và cho $V$ là một $L$-môđun bất khả quy hữu hạn chiều. Khi đó $\dim V = 1$.
:::

::: proof
Ảnh của $L$ trong $\mathfrak{gl}(V)$ giải được theo @prop:nsol-solvable-closed. Theo @thm:nsol-lie nó có một vectơ riêng chung $v$. Đường thẳng $\mathbb{C}v$ là một môđun con khác không, nên nó là $V$.
:::

::: check chk:nsol-lie
1. Tìm mọi vectơ riêng chung của $\mathfrak{b}_2$ tác động lên $\mathbb{C}^2$.
2. Trong chứng minh của @lem:nsol-invariance, vì sao vết của $[a, x]|_U$ bằng $0$?
3. Đại số $[L, L]$ có lũy linh với $L = \mathfrak{gl}_2(\mathbb{C})$ không? Vì sao @cor:nsol-derived-nilpotent không áp dụng được?
:::
