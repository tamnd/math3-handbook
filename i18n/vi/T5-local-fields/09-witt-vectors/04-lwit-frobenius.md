---
title: "Frobenius và Verschiebung"
source: content/T5-local-fields/09-witt-vectors/04-lwit-frobenius.md
source_hash: "4340a598"
translator: agent
reviewed_by: ""
---

Các thành phần ma của $x$ lập thành một dãy. Điều gì xảy ra nếu ta dịch dãy này đi một vị trí? Phép dịch sang phải và phép dịch sang trái đều đến từ các phép toán trên $W(A)$.

::: definition def:lwit-verschiebung (Verschiebung)
**Toán tử Verschiebung** là ánh xạ
$$ V: W(A) \to W(A) , \qquad V(x_0, x_1, x_2, \ldots) = (0, x_0, x_1, \ldots) . $$ {#eq:lwit-verschiebung}
:::

::: lean def:lwit-verschiebung
:::

Từ này là tiếng Đức và có nghĩa là "phép dịch". Ta có
$$ w_0(Vx) = 0 , \qquad w_n(Vx) = \sum_{i = 1}^{n} p^ix_{i - 1}^{p^{n - i}} = p\,w_{n - 1}(x) \quad (n \geq 1) . $$ {#eq:lwit-ghost-v}
Để dịch sang trái, ta cần các đa thức $f_n$ với $w_n(f_0, \dots, f_n) = w_{n + 1}(X_0, \dots, X_{n + 1})$.

::: lemma lem:lwit-frobenius (Các đa thức của Frobenius) {lean="none: Mathlib có các đa thức Frobenius, nhưng không có tính duy nhất và các số hạng đầu của chúng"}
Có đúng một dãy đa thức $f_n \in \mathbb{Z}[X_0, \dots, X_{n + 1}]$, $n \geq 0$, sao cho
$$ w_n(f_0, \dots, f_n) = w_{n + 1}(X_0, \dots, X_{n + 1}) \qquad \text{với mọi } n \geq 0 . $$ {#eq:lwit-frobenius-polynomials}
Ta có $f_0 = X_0^p + pX_1$, và $f_n \equiv X_n^p \pmod p$ với mọi $n$.
:::

::: proof
Đặt $R = \mathbb{Z}[X_0, X_1, \ldots]$ với đồng cấu $\varphi$ xác định bởi $\varphi(X_i) = X_i^p$. Với $u_n = w_{n + 1}(X_0, \dots, X_{n + 1})$, công thức truy hồi @eq:lwit-recursion cho $u_n \equiv \varphi(u_{n - 1})$ modulo $p^{n + 1}$, nên đồng dư này cũng đúng modulo $p^n$. Do đó @lem:lwit-dwork cho các $f_n$. Như trong @thm:lwit-integral, chỉ có $X_0, \dots, X_{n + 1}$ xuất hiện trong $f_n$.

Theo @eq:lwit-recursion, $w_n(f_0, \dots, f_n) = w_{n + 1}(X_0, \dots, X_{n + 1}) \equiv w_n(X_0^p, \dots, X_n^p)$ modulo $p^{n + 1}$. Giả sử $f_i \equiv X_i^p$ modulo $p$ với $i < n$. Khi đó, theo @lem:lwit-congruence, $p^if_i^{p^{n - i}} \equiv p^i(X_i^p)^{p^{n - i}}$ modulo $p^{n + 1}$ với $i < n$. Các hạng tử còn lại cho $p^nf_n \equiv p^nX_n^p$ modulo $p^{n + 1}$, và do đó $f_n \equiv X_n^p$ modulo $p$.
:::

Ánh xạ $F: W(A) \to W(A)$ với $F(x) = (f_0(x), f_1(x), \ldots)$ được gọi là *Frobenius* của $W(A)$. Như vậy $w_n(Fx) = w_{n + 1}(x)$. Với $a \in A$, ta viết
$$ [a] = (a, 0, 0, \ldots) \in W(A) , \qquad w_n([a]) = a^{p^n} . $$ {#eq:lwit-teichmuller}
Sau này ta sẽ thấy rằng trong $W(\mathbb{F}_p) = \mathbb{Z}_p$, đây là đại diện Teichmüller.

::: proposition prop:lwit-frobenius (Các quy tắc cho F, V và [a]) {lean="none: thư viện này mới chỉ phát biểu hai quy tắc trong phần 2"}
Cho $A$ là một vành, $x, y \in W(A)$ và $a, b \in A$.

1. Ánh xạ $F$ là một đồng cấu vành, và $V$ là một đồng cấu giữa các nhóm cộng. Với mỗi đồng cấu vành $h$, cả hai đều giao hoán với $W(h)$.
2. Ta có $F(Vx) = px$, $V(F(x)y) = x\,V(y)$ và $V(x)V(y) = p\,V(xy)$.
3. Ta có $[ab] = [a][b]$, $F([a]) = [a^p]$ và $[a]\,(x_0, x_1, x_2, \ldots) = (ax_0, \, a^px_1, \, a^{p^2}x_2, \ldots)$.
4. Với mỗi $n \geq 1$, ta có $x = (x_0, \dots, x_{n - 1}, 0, 0, \ldots) + V^n(x_n, x_{n + 1}, \ldots)$, và
$$ x = [x_0] + V[x_1] + \dots + V^{n - 1}[x_{n - 1}] + V^n(x_n, x_{n + 1}, \ldots) . $$ {#eq:lwit-expansion}
5. Giả sử $pA = 0$. Khi đó $F(x) = (x_0^p, x_1^p, x_2^p, \ldots)$, và $FV = VF = p$. Do đó
$$ px = (0, x_0^p, x_1^p, x_2^p, \ldots) . $$ {#eq:lwit-times-p}
:::

::: proof
Các ánh xạ $F$ và $V$ được cho bởi các đa thức có hệ số nguyên theo các thành phần, nên chúng giao hoán với $W(h)$. Như trong chứng minh của @thm:lwit-ring, chỉ cần chứng minh các phần từ 1 đến 4 khi $A$ là một vành đa thức trên $\mathbb{Z}$, trong đó các thành phần của $x$ và $y$ và các phần tử $a, b$ là các biến. Ở đó, $w$ là đơn ánh, và ta so sánh các thành phần ma của hai vế.

Với $F$, ta có $w_n(Fx) = w_{n + 1}(x)$, và $w_{n + 1}$ là một đồng cấu. Với $V$, ta dùng @eq:lwit-ghost-v: vế phải cộng tính theo $x$. Điều này chứng minh phần 1.

Trong phần 2, $w_n(FVx) = w_{n + 1}(Vx) = p\,w_n(x)$. Các thành phần ma của $V(F(x)y)$ và của $x\,V(y)$ bằng $0$ khi $n = 0$, và khi $n \geq 1$, cả hai đều bằng $p\,w_n(x)w_{n - 1}(y)$. Thay $x$ bằng $Vx$, ta được $V(x)V(y) = V(F(Vx)y) = V(pxy) = p\,V(xy)$.

Trong phần 3, $w_n([a][b]) = a^{p^n}b^{p^n}$ và $w_n(F[a]) = a^{p^{n + 1}}$. Công thức cuối cùng đúng vì
$$ a^{p^n}\sum_{i = 0}^{n} p^ix_i^{p^{n - i}} = \sum_{i = 0}^{n} p^i\big(a^{p^i}x_i\big)^{p^{n - i}} . $$

Trong phần 4, gọi $x'$ là vectơ thứ nhất và $V^nx''$ là vectơ thứ hai. Với $m < n$, ta có $w_m(x') = w_m(x)$ và $w_m(V^nx'') = 0$. Với $m \geq n$, ta có $w_m(x') = \sum_{i < n} p^ix_i^{p^{m - i}}$ và $w_m(V^nx'') = p^nw_{m - n}(x'') = \sum_{i = n}^{m} p^ix_i^{p^{m - i}}$. Tổng của chúng là $w_m(x)$. Áp dụng điều này nhiều lần với $n = 1$, ta được @eq:lwit-expansion.

Trong phần 5, công thức cho $F$ suy ra từ $f_n \equiv X_n^p$ modulo $p$. Các vectơ $F(Vx)$ và $V(Fx)$ đều có các thành phần $0, x_0^p, x_1^p, \ldots$, và theo phần 2, chúng bằng $px$.
:::

@fig:lwit-frobenius cho thấy tác động của hai ánh xạ này trên các thành phần trong đặc số $p$.

::: figure fig:lwit-frobenius {fig=t5-lwit-frobenius width=0.95}
Các ánh xạ khi $A$ là một vành có $pA = 0$. Bên trái: $V$ chuyển mỗi thành phần sang phải một vị trí và đặt $0$ vào vị trí đầu tiên. Ở giữa: $F$ nâng mỗi thành phần lên lũy thừa bậc $p$ và giữ nguyên vị trí của nó. Bên phải: thực hiện cả hai, theo thứ tự nào cũng được, chính là phép nhân với $p$.
:::

::: example ex:lwit-two-minus-one (Các vectơ 2 và -1 trên $\mathbb{F}_2$)
Trong $W(\mathbb{F}_2)$, ánh xạ $F$ là ánh xạ đồng nhất, vì $a^2 = a$ trong $\mathbb{F}_2$. Do đó @eq:lwit-times-p nói rằng $2x = V(x)$. Với $x = 1$, đẳng thức này là
$$ 2 = (0, 1, 0, 0, \ldots) . $$
Đặt $y = -1 = (y_0, y_1, \ldots)$. Khi đó $y = 1 + 2y = [1] + V(y)$, và theo phần 4 của @prop:lwit-frobenius, vế phải là $(1, y_0, y_1, \ldots)$. So sánh các thành phần, ta được $y_0 = 1$ và $y_{i + 1} = y_i$. Do đó
$$ -1 = (1, 1, 1, \ldots) . $$
Điều này phù hợp với $-1 = 1 + 2 + 4 + \cdots$ trong $\mathbb{Z}_2$. Chú ý rằng ở đây $-1 \neq [-1]$, vì $[-1] = [1] = 1$.
:::

::: pitfall pit:lwit-minus (Dấu khi p = 2)
Khi $p$ lẻ, ta có $-x = (-x_0, -x_1, \ldots)$ và $-[a] = [-a]$ trong $W(A)$. Khi $p = 2$, nói chung cả hai quy tắc này đều sai. Trong $W(\mathbb{Z})$, các thành phần ma của $[-1]$ là $-1, 1, 1, 1, \ldots$, còn các thành phần ma của $-1$ là $-1, -1, -1, \ldots$
:::

::: pitfall pit:lwit-vf (Khi nào VF = p?)
Đẳng thức $FV = p$ đúng với mọi vành $A$. Nhưng đẳng thức $VF = p$ chỉ đúng khi $pA = 0$. Thật vậy, $VF(1) = V(1) = (0, 1, 0, \ldots)$ có thành phần thứ nhất là $0$, còn $p = p \cdot 1$ có thành phần thứ nhất là $w_0(p) = p$.
:::

## Các iđêan $V^nW(A)$

Theo @eq:lwit-expansion, các vectơ trong $V^nW(A)$ là các vectơ có $x_0 = \dots = x_{n - 1} = 0$. Đây là hạt nhân của $W(A) \to W_n(A)$. Do đó
$$ W(A) \supseteq VW(A) \supseteq V^2W(A) \supseteq \cdots , \qquad W(A)/V^nW(A) \cong W_n(A) $$ {#eq:lwit-ideals}
là một dãy giảm các iđêan có giao bằng $0$. Thương $V^nW(A)/V^{n + 1}W(A)$ đẳng cấu với nhóm cộng của $A$, qua $V^nx \mapsto x_0$. @fig:lwit-ring cho thấy dãy này.

::: figure fig:lwit-ring {fig=t5-lwit-ring width=0.95}
Các iđêan $V^nW(A)$ được vẽ thành các hộp lồng nhau với $n = 0, 1, 2, 3$. Mỗi bước có thương là $A$, xem như một nhóm cộng. Các dấu ngoặc cho thấy các vành $W_1(A) = A$, $W_2(A)$ và $W_3(A)$ là các vành thương của $W(A)$.
:::

Phép nhân với $x \in W(A)$ trên thương $V^nW(A)/V^{n + 1}W(A)$ nói chung không phải là phép nhân với $x_0$. Từ $x\,V^n(y) = V^n(F^n(x)y)$, ta thấy rằng đó là phép nhân với $w_n(x)$, và $w_n(x)$ là $x_0^{p^n}$ nếu $pA = 0$.

Theo @eq:lwit-expansion, mỗi vectơ là $x = \sum_{i \geq 0} V^i[x_i]$. Tổng này là tổng vô hạn. Nó có nghĩa là với mỗi $n$, hiệu của $x$ và tổng riêng đến $i = n - 1$ là một phần tử của $V^nW(A)$.

::: check chk:lwit-frobenius
1. Hãy tính $V(1)$, $V(1)^2$ và $pV(1)$ trong $W(\mathbb{F}_p)$.
2. Lấy $p = 3$. Hãy tìm các thành phần của $3$ và của $9$ trong $W(\mathbb{F}_3)$, và hai thành phần đầu tiên của $3$ trong $W(\mathbb{Z})$.
3. Hãy chứng tỏ rằng $V$ là đơn ánh với mỗi $A$. Nếu $pA = 0$ thì khi nào $F$ là đơn ánh?
:::
