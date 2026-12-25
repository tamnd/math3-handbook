---
title: Tính phản xạ và tính compact yếu
source: content/N7-functional-analysis/07-weak-topologies/06-wtop-reflexive.md
source_hash: "0a724193"
translator: agent
reviewed_by: ""
---

Định lý Banach-Alaoglu cho tính compact trong một không gian đối ngẫu. Với hình cầu đơn vị đóng của chính $X$, phép nhúng chính tắc $J \colon X \to X^{**}$ chuyển câu hỏi sang song đối ngẫu, vốn là đối ngẫu của $X^*$. Mục này chứng minh rằng $\overline{B}_X$ compact yếu đúng khi $X$ phản xạ (@def:refl-reflexive).

## Định lý Goldstine

Tôpô yếu-sao của $X^{**}$ là tôpô đầu của các ánh xạ $\xi \mapsto \xi(f)$, với $f \in X^*$. Trên $J(X)$ các ánh xạ này là $J x \mapsto f(x)$. Vậy $J$ là một phép đồng phôi từ $X$, với tôpô yếu, lên $J(X)$, với tôpô yếu-sao của $X^{**}$. Theo nghĩa này, tôpô yếu của $X$ là tôpô yếu-sao của $X^{**}$, thu hẹp về $X$. **Định lý Goldstine** nói rằng $X$ trù mật trong $X^{**}$ theo tôpô này, ngay cả khi xét các hình cầu.

::: theorem thm:wtop-goldstine (Định lý Goldstine)
Cho $X$ là một không gian định chuẩn. Tập $J(\overline{B}_X)$ trù mật trong $\overline{B}_{X^{**}}$ đối với tôpô yếu-sao của $X^{**}$.
:::

::: proof
Gọi $D$ là bao đóng yếu-sao của $J(\overline{B}_X)$ trong $X^{**}$. Nó lồi, vì $J(\overline{B}_X)$ lồi, và phép cộng và phép nhân với vô hướng liên tục yếu-sao. Vì $\overline{B}_{X^{**}}$ đóng yếu-sao, $D \subseteq \overline{B}_{X^{**}}$. Giả sử có một $\xi \in \overline{B}_{X^{**}}$ không thuộc $D$. Áp dụng @eq:wtop-separation cho không gian đối ngẫu $X^{**}$ của không gian định chuẩn $X^*$, tập $D$ và điểm $\xi$. Ta được một $f \in X^*$ với
$$ \xi(f) > \sup_{\eta \in D} \eta(f) \ge \sup_{x \in \overline{B}_X} f(x) = \lVert f \rVert . $$
Nhưng $\xi(f) \le \lVert \xi \rVert \lVert f \rVert \le \lVert f \rVert$. Vậy $D = \overline{B}_{X^{**}}$.
:::

::: lean thm:wtop-goldstine
:::

Bổ đề Helly của Chương 6 (@lem:refl-helly) là một dạng hữu hạn của định lý này. Nó xấp xỉ $\xi$ bằng một điểm của $X$ trên hữu hạn phiếm hàm mỗi lần, với một mất mát nhỏ về chuẩn, và các tập hữu hạn phiếm hàm này cho các lân cận cơ sở @eq:wtop-basic-star của $X^{**}$.

Các tổng $s_n$ của @eq:wtop-sums-c0 minh họa định lý. Song đối ngẫu của $c_0$ là $\ell^\infty$ (@prop:refl-c0-bidual), và phép ghép cặp của $b \in \ell^\infty$ với $a \in \ell^1 = c_0^*$ là $\sum_k a_k b_k$. Vậy @eq:wtop-sums-c0 nói rằng $J s_n \to \mathbf{1} = (1, 1, \ldots)$ yếu-sao trong $\ell^\infty$. Điểm $\mathbf{1}$ nằm trong $\overline{B}_{\ell^\infty}$ và không nằm trong $c_0$. @fig:wtop-goldstine cho thấy phép xấp xỉ này.

::: figure fig:wtop-goldstine {fig=n7-wtop-goldstine width=0.95}
Bên trái: các điểm $s_1$, $s_4$ và $s_{12}$ của hình cầu đơn vị của $c_0$, vẽ thành các cột cao $1$ trên $n$ vị trí đầu tiên, và dãy hằng $\mathbf{1}$ của $\ell^\infty$ vẽ bằng một đường nét đứt. Bên phải: các phép ghép cặp của $s_n$ với $a_k = 2^{-k}$, dần tới $\sum_k a_k = 1$, là phép ghép cặp của $\mathbf{1}$ với $a$.
:::

## Tính compact yếu của hình cầu

::: theorem thm:wtop-reflexive-ball (Tính phản xạ và hình cầu)
Cho $X$ là một không gian Banach.

1. $X$ phản xạ đúng khi $\overline{B}_X$ compact yếu.
2. Nếu $X$ phản xạ, thì mỗi dãy bị chặn trong $X$ có một dãy con hội tụ yếu.
:::

::: proof
Cho $X$ phản xạ, tức $J(X) = X^{**}$. Khi đó $J$ là một phép đồng phôi từ $X$, với tôpô yếu, lên $X^{**}$, với tôpô yếu-sao. Nó ánh xạ $\overline{B}_X$ lên $\overline{B}_{X^{**}}$, theo @prop:hahn-bidual-isometry. Tập $\overline{B}_{X^{**}}$ compact yếu-sao theo @thm:wtop-alaoglu áp dụng cho $X^*$. Vậy $\overline{B}_X$ compact yếu.

Ngược lại, cho $\overline{B}_X$ compact yếu. Khi đó $J(\overline{B}_X)$ compact yếu-sao, nên nó đóng yếu-sao, vì tôpô yếu-sao là Hausdorff. Theo @thm:wtop-goldstine, nó cũng trù mật yếu-sao trong $\overline{B}_{X^{**}}$. Vậy $J(\overline{B}_X) = \overline{B}_{X^{**}}$, và $J$ là toàn ánh, vì một bội của mỗi $\xi \in X^{**}$ nằm trong $\overline{B}_{X^{**}}$.

Với phần 2, cho $(x_n)$ bị chặn, và gọi $Y$ là bao đóng của bao tuyến tính của các $x_n$. Các tổ hợp với hệ số hữu tỉ của các $x_n$ trù mật trong $Y$, nên $Y$ khả li. Nó phản xạ theo @thm:refl-subspace. Vậy $Y^{**} = J_Y(Y)$ khả li, và $Y^*$ khả li theo @prop:hahn-dual-separable. Theo @prop:wtop-sequential, áp dụng cho không gian khả li $Y^*$, dãy bị chặn $(J_Y x_n)$ trong $Y^{**} = (Y^*)^*$ có một dãy con dần yếu-sao tới một $J_Y y$ nào đó với $y \in Y$. Vậy $g(x_{n_k}) \to g(y)$ với mỗi $g \in Y^*$. Mỗi $f \in X^*$ thu hẹp thành một $g \in Y^*$ nào đó, nên $x_{n_k} \rightharpoonup y$ trong $X$.
:::

::: lean thm:wtop-reflexive-ball
:::

Vậy trong $\ell^p$ và $L^p[0, 1]$ với $1 < p < \infty$, và trong mỗi không gian Hilbert, một dãy bị chặn có một dãy con hội tụ yếu. Trong $c_0$, $\ell^1$ và $C[0, 1]$, hình cầu không compact yếu, vì các không gian này không phản xạ (@thm:refl-not-reflexive). Trong $c_0$, dãy $(s_n)$ không có dãy con nào hội tụ yếu: một giới hạn yếu $s$ sẽ thỏa $s_k = \lim_n e_k(s_n) = 1$ với mỗi $k$.

Điều ngược lại của phần 2 cũng đúng. **Định lý Eberlein-Šmulian** nói rằng một tập con $A$ của một không gian Banach là compact yếu đúng khi mỗi dãy trong $A$ có một dãy con hội tụ yếu tới một điểm của $A$ [@brezis2011, Chapter 3]. Chứng minh của nó khó hơn, vì tôpô yếu trên một tập bị chặn không nhất thiết khả mêtric.

## Phương pháp trực tiếp

Một hàm liên tục trên một tập đóng và bị chặn của $\mathbb{R}^m$ có giá trị nhỏ nhất. Trong một không gian phản xạ, tính compact yếu và @cor:wtop-lower-semicontinuous cho điều tương tự với các hàm lồi. Đây là phương pháp trực tiếp của phép tính biến phân.

::: proposition prop:wtop-direct-method (Phương pháp trực tiếp)
Cho $X$ là một không gian Banach phản xạ, cho $A \subseteq X$ khác rỗng, đóng và lồi, và cho $\varphi \colon A \to \mathbb{R}$ lồi và liên tục. Nếu $A$ không bị chặn, giả sử $\varphi(x) \to \infty$ khi $\lVert x \rVert \to \infty$ trong $A$. Khi đó $\varphi$ có giá trị nhỏ nhất trên $A$.
:::

::: proof
Đặt $m = \inf_A \varphi$, cho phép $m = -\infty$, và lấy $x_n \in A$ với $\varphi(x_n) \to m$. Dãy $(x_n)$ bị chặn: nếu $A$ không bị chặn, một dãy con với $\lVert x_n \rVert \to \infty$ sẽ có $\varphi(x_n) \to \infty$. Theo @thm:wtop-reflexive-ball, một dãy con dần yếu tới một $x$ nào đó. Theo @cor:wtop-lower-semicontinuous, $x \in A$ và $\varphi(x) \le \liminf_k \varphi(x_{n_k}) = m$. Vậy $m$ hữu hạn, và $\varphi(x) = m$.
:::

::: lean prop:wtop-direct-method
:::

Điều kiện tăng trưởng này là điều kiện [[coercive-function|bức]] của N2. Với $a \in X$, hàm $\varphi(x) = \lVert x - a \rVert$ lồi và liên tục, và nó tăng ra vô cùng. Vậy trong một không gian phản xạ, mỗi tập lồi đóng khác rỗng $A$ có một điểm gần $a$ nhất. Trong $C[0, 1]$, một không gian không phản xạ, @prop:refl-no-nearest cho một không gian con đóng không có điểm nào gần nhất tới một hàm nào đó.

::: check chk:wtop-reflexive
1. Trong @thm:wtop-goldstine, cho $X$ hữu hạn chiều. Định lý nói gì?
2. Dãy $(e_n)$ của $\ell^1$ có dãy con nào hội tụ yếu không? $\overline{B}_{\ell^1}$ có compact yếu không?
3. Cho $\varphi(x) = \lVert x \rVert^2 - 2 x_1$ trên $\ell^2$. Tìm giá trị nhỏ nhất của nó và điểm đạt giá trị đó.
:::
