---
title: "Các đa thức Witt"
source: content/T5-local-fields/09-witt-vectors/02-lwit-polynomials.md
source_hash: "c13d05e2"
translator: agent
reviewed_by: ""
---

::: definition def:lwit-witt-polynomial (Đa thức Witt)
Với $n \geq 0$, **đa thức Witt** thứ $n$ đối với số nguyên tố $p$ là
$$ w_n(X_0, \dots, X_n) = \sum_{i = 0}^{n} p^iX_i^{p^{n - i}} . $$ {#eq:lwit-witt-polynomial}
:::

::: lean def:lwit-witt-polynomial
:::

Các đa thức đầu tiên là $w_0 = X_0$, $w_1 = X_0^p + pX_1$ và $w_2 = X_0^{p^2} + pX_1^p + p^2X_2$. Với $n \geq 1$, ta có
$$ w_n(X_0, \dots, X_n) = w_{n - 1}(X_0^p, \dots, X_{n - 1}^p) + p^nX_n . $$ {#eq:lwit-recursion}

Đồng dư của Chương 4 đúng trong mọi vành. Ta phát biểu nó với một iđêan $J$ chứa $p$. Trường hợp $J = pR$ và $m = 1$ nói rằng nếu $x \equiv y$ modulo $p$ thì $x^{p^n} \equiv y^{p^n}$ modulo $p^{n + 1}$.

::: lemma lem:lwit-congruence (Lũy thừa bậc $p$ cải thiện một đồng dư)
Cho $R$ là một vành và $J$ là một iđêan của $R$ với $p \in J$. Cho $m \geq 1$ và $x, y \in R$ với $x \equiv y \pmod{J^m}$. Khi đó $x^{p^n} \equiv y^{p^n} \pmod{J^{m + n}}$ với mọi $n \geq 0$.
:::

::: proof
Chỉ cần xét $n = 1$. Ta viết $x = y + z$ với $z \in J^m$. Khi đó
$$ x^p - y^p = \sum_{i = 1}^{p - 1} \binom pi y^{p - i}z^i + z^p . $$
Trong tổng này, các hệ số nhị thức chia hết cho $p \in J$, và $z^i \in J^m$. Do đó các hạng tử này nằm trong $J^{m + 1}$. Hạng tử cuối cùng nằm trong $J^{pm}$, và $pm \geq m + 1$.
:::

::: lean lem:lwit-congruence
:::

Những dãy $u_0, u_1, \ldots$ nào là dãy các giá trị của các đa thức $w_0, w_1, \ldots$ tại cùng một dãy $x_0, x_1, \ldots$? Nếu ta được phép chia cho $p$ thì mọi dãy đều như vậy. Bổ đề sau trả lời câu hỏi này trong một vành mà ở đó ta không được phép chia. Bổ đề này là của Dwork.

::: lemma lem:lwit-dwork (Những dãy nào là dãy các giá trị) {lean="none: Mathlib không có bổ đề Dwork cho các thành phần ma"}
Cho $R$ là một vành trong đó $p$ không phải là ước của không. Cho $\varphi: R \to R$ là một đồng cấu vành sao cho $\varphi(x) \equiv x^p \pmod{pR}$ với mọi $x \in R$. Một dãy $u_0, u_1, \ldots$ trong $R$ có dạng $u_n = w_n(x_0, \dots, x_n)$ với $x_i \in R$ khi và chỉ khi
$$ u_n \equiv \varphi(u_{n - 1}) \pmod{p^nR} \qquad \text{với mọi } n \geq 1 . $$ {#eq:lwit-dwork}
Khi đó dãy $x_0, x_1, \ldots$ là duy nhất.
:::

::: proof
Trước hết, ta chứng tỏ rằng với mọi $x_0, \dots, x_{n - 1} \in R$, ta có
$$ w_{n - 1}(x_0^p, \dots, x_{n - 1}^p) \equiv \varphi(w_{n - 1}(x_0, \dots, x_{n - 1})) \pmod{p^nR} . $$ {#eq:lwit-dwork-step}
Vì $\varphi$ là một đồng cấu, vế phải là $\sum p^i\varphi(x_i)^{p^{n - 1 - i}}$. Vế trái là $\sum p^i(x_i^p)^{p^{n - 1 - i}}$. Theo @lem:lwit-congruence với $J = pR$, hai lũy thừa này đồng dư modulo $p^{n - i}$, và nhân tử $p^i$ cho ta khẳng định cần chứng minh.

Giả sử $u_n = w_n(x_0, \dots, x_n)$ với mọi $n$. Theo @eq:lwit-recursion, $u_n \equiv w_{n - 1}(x_0^p, \dots, x_{n - 1}^p)$ modulo $p^n$, và theo @eq:lwit-dwork-step, vế phải đồng dư với $\varphi(u_{n - 1})$ modulo $p^n$.

Ngược lại, giả sử @eq:lwit-dwork đúng. Ta phải lấy $x_0 = u_0$. Giả sử ta đã tìm được $x_0, \dots, x_{n - 1}$. Theo @eq:lwit-recursion, ta cần một phần tử $x_n$ với
$$ p^nx_n = u_n - w_{n - 1}(x_0^p, \dots, x_{n - 1}^p) . $$
Theo @eq:lwit-dwork-step, vế phải đồng dư với $u_n - \varphi(u_{n - 1})$ modulo $p^n$, nên nó chia hết cho $p^n$. Vì $p$ không phải là ước của không, có đúng một $x_n$ như vậy.
:::

## Hệ số nguyên

::: theorem thm:lwit-integral (Sự tồn tại của các đa thức $\Phi_n$)
Cho $\Phi \in \mathbb{Z}[X, Y]$. Có đúng một dãy đa thức $\Phi_n \in \mathbb{Z}[X_0, \dots, X_n, Y_0, \dots, Y_n]$, $n = 0, 1, 2, \ldots$, sao cho
$$ w_n(\Phi_0, \dots, \Phi_n) = \Phi\big(w_n(X_0, \dots, X_n), \, w_n(Y_0, \dots, Y_n)\big) \qquad \text{với mọi } n \geq 0 . $$ {#eq:lwit-integral}
Khẳng định tương tự đúng với $\Phi$ có một ẩn hoặc có nhiều hơn hai ẩn.
:::

::: lean thm:lwit-integral
:::

Nếu cho phép các hệ số hữu tỉ thì định lý này là tầm thường: ta giải @eq:lwit-integral để tìm lần lượt từng $\Phi_n$, và chia cho $p^n$. Nội dung của định lý là các phép chia này không có dư.

::: proof
Đặt $R = \mathbb{Z}[X_0, X_1, \ldots, Y_0, Y_1, \ldots]$, là vành đa thức với vô hạn đếm được biến. Số nguyên tố $p$ không phải là ước của không trong $R$. Gọi $\varphi: R \to R$ là đồng cấu với $\varphi(X_i) = X_i^p$ và $\varphi(Y_i) = Y_i^p$ với mọi $i$.

Ta kiểm tra giả thiết về $\varphi$. Trong $R/pR = \mathbb{F}_p[X_0, \ldots, Y_0, \ldots]$, ánh xạ $g \mapsto g^p$ là một đồng cấu, và nó giữ cố định $\mathbb{F}_p$. Nó có các giá trị $X_i^p$, $Y_i^p$ tại các biến, nên nó là ánh xạ thu được từ $\varphi$ khi rút gọn. Do đó $\varphi(g) \equiv g^p \pmod{pR}$ với mọi $g \in R$.

Bây giờ, gọi $u_n$ là vế phải của @eq:lwit-integral. Theo @eq:lwit-recursion, ta có
$$ w_n(X_0, \dots, X_n) \equiv w_{n - 1}(X_0^p, \dots, X_{n - 1}^p) = \varphi(w_{n - 1}(X_0, \dots, X_{n - 1})) \pmod{p^n} , $$
và điều tương tự đúng với các $Y_i$. Ta thay các đồng dư này vào $\Phi$. Đa thức $\Phi$ có hệ số nguyên và giao hoán với $\varphi$. Do đó $u_n \equiv \varphi(u_{n - 1})$ modulo $p^n$ với $n \geq 1$. Theo @lem:lwit-dwork, có đúng một dãy $\Phi_0, \Phi_1, \ldots$ trong $R$ với $w_n(\Phi_0, \dots, \Phi_n) = u_n$.

Cách dựng cho $p^n\Phi_n$ từ $u_n$ và $\Phi_0, \dots, \Phi_{n - 1}$. Bằng quy nạp, không biến nào có chỉ số lớn hơn $n$ xuất hiện trong $\Phi_n$. Khi số ẩn khác hai, chứng minh vẫn như vậy.
:::

Ba phép toán của một vành cho các đa thức mà ta cần:

- $S_n \in \mathbb{Z}[X_0, \dots, X_n, Y_0, \dots, Y_n]$ cho tổng, $\Phi = X + Y$;
- $P_n \in \mathbb{Z}[X_0, \dots, X_n, Y_0, \dots, Y_n]$ cho tích, $\Phi = XY$;
- $I_n \in \mathbb{Z}[X_0, \dots, X_n]$ cho phần tử đối, $\Phi = -X$.

Khi $n = 0$, ta có $S_0 = X_0 + Y_0$, $P_0 = X_0Y_0$ và $I_0 = -X_0$, vì $w_0 = X_0$.

::: example ex:lwit-s-one (Đa thức $S_1$)
Khi $n = 1$, phương trình là $S_0^p + pS_1 = X_0^p + pX_1 + Y_0^p + pY_1$. Do đó
$$ S_1 = X_1 + Y_1 + \frac{X_0^p + Y_0^p - (X_0 + Y_0)^p}p = X_1 + Y_1 - \sum_{i = 1}^{p - 1} \frac1p\binom pi X_0^iY_0^{p - i} . $$ {#eq:lwit-s-one}
Tổng cuối cùng là vế phải của @eq:lwit-carry-power. Khi $p = 2$ và khi $p = 3$, đa thức này lần lượt là
$$ S_1 = X_1 + Y_1 - X_0Y_0 , \qquad S_1 = X_1 + Y_1 - X_0^2Y_0 - X_0Y_0^2 . $$
Trong trường hợp tổng quát, ta có $S_n = X_n + Y_n + Q_n$, trong đó $Q_n$ có hệ số nguyên và chỉ chứa các $X_i, Y_i$ với $i < n$. Thật vậy, trong vế phải của @eq:lwit-integral, các biến $X_n$ và $Y_n$ chỉ xuất hiện trong $p^nX_n + p^nY_n$.
:::

::: example ex:lwit-negative (Phần tử đối, và số nguyên tố 2)
Giả sử $p$ lẻ. Khi đó $w_n(-X_0, \dots, -X_n) = -w_n(X_0, \dots, X_n)$, vì mọi số mũ $p^{n - i}$ đều lẻ. Do đó $I_n = -X_n$ với mọi $n$.

Giả sử $p = 2$. Khi đó $I_0 = -X_0$, và từ $I_0^2 + 2I_1 = -X_0^2 - 2X_1$, ta được
$$ I_1 = -X_1 - X_0^2 . $$ {#eq:lwit-negative-two}
Bình phương trong $w_1$ làm mất dấu của $X_0$, và thành phần tiếp theo phải sửa lại điều này.
:::

::: check chk:lwit-polynomials
1. Hãy viết $w_3$ khi $p = 2$.
2. Lấy $R = \mathbb{Z}$ và $\varphi = \operatorname{id}$. Vì sao $\varphi$ thỏa mãn giả thiết của @lem:lwit-dwork? Hãy tìm $x_0, x_1, x_2 \in \mathbb{Z}$ với $w_n(x_0, \dots, x_n) = 3$ khi $n = 0, 1, 2$ và $p = 2$.
3. Trong hai dãy $1, 3, 3^2, 3^3, \ldots$ và $3, 3^2, 3^4, 3^8, \ldots$ trong $\mathbb{Z}$, dãy nào thỏa mãn @eq:lwit-dwork với $p = 2$ và $\varphi = \operatorname{id}$?
:::
