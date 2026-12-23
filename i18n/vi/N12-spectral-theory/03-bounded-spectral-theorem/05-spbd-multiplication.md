---
title: "Dạng nhân"
source: content/N12-spectral-theory/03-bounded-spectral-theorem/05-spbd-multiplication.md
source_hash: "f28bb417"
translator: agent
reviewed_by: ""
---

Từ đây trở đi $\mathcal{H}$ là khả ly. Mục đích là biến độ đo giá trị phép chiếu thành phép tương đương unita của @eq:spbd-laplacian-symbol. Bước đầu tiên là một vectơ nhìn thấy toàn bộ $A$.

::: definition def:spbd-cyclic (Vectơ cyclic)
Cho $A \in B(\mathcal{H})$ tự liên hợp, và cho $x \in \mathcal{H}$. Bao tuyến tính đóng $\mathcal{H}_x$ của $x, A x, A^2 x, \dots$ là không gian con cyclic của $x$. Vectơ $x$ là một **vectơ cyclic** của $A$ nếu $\mathcal{H}_x = \mathcal{H}$.
:::

$\mathcal{H}_x$ rút gọn $A$, tức là nó và phần bù trực giao của nó đều bất biến. Bản thân nó bất biến, và nếu $y \perp \mathcal{H}_x$, thì $\langle A^k x, A y \rangle = \langle A^{k+1} x, y \rangle = 0$, nên $\mathcal{H}_x^\perp$ cũng bất biến. Vậy phép chiếu $P$ lên $\mathcal{H}_x$ giao hoán với $A$, và theo phần 4 của @thm:spbd-borel-calculus, $f(A) x = f(A) P x = P f(A) x \in \mathcal{H}_x$ với mọi $f \in B_b(K)$.

::: lemma lem:spbd-cyclic-decomposition (Phân tích cyclic)
Cho $A \in B(\mathcal{H})$ tự liên hợp. Có các vectơ khác không $x_1, x_2, \dots$, hữu hạn hoặc đếm được, với
$$ \mathcal{H} = \bigoplus_n \mathcal{H}_{x_n} , $$
một tổng trực giao.
:::

::: proof
Cho $z_1, z_2, \dots$ trù mật trong $\mathcal{H}$. Giả sử $x_1, \dots, x_n$ đã được chọn với $\mathcal{H}_{x_1}, \dots, \mathcal{H}_{x_n}$ trực giao với nhau, và cho $P_n$ là phép chiếu lên tổng của chúng, vốn đóng. Mỗi $\mathcal{H}_{x_j}$ rút gọn $A$, nên $P_n$ giao hoán với $A$. Nếu mọi $z_k$ nằm trong $\operatorname{ran} P_n$, thì dừng. Nếu không, cho $k$ là chỉ số nhỏ nhất với $z_k \notin \operatorname{ran} P_n$, và đặt $x_{n+1} = (I - P_n) z_k$. Ảnh của $I - P_n$ đóng và bất biến đối với $A$, nên $\mathcal{H}_{x_{n+1}}$ nằm trong nó và trực giao với các không gian con trước. Bây giờ $z_k = P_n z_k + x_{n+1}$ nằm trong $\operatorname{ran} P_{n+1}$, và $z_1, \dots, z_{k-1}$ cũng vậy. Vậy mọi $z_k$ nằm trong tổng đóng của tất cả các $\mathcal{H}_{x_n}$, do đó tổng này là $\mathcal{H}$.
:::

Trên một không gian con cyclic, $A$ là một phép nhân. Cho $x$ là một vectơ cyclic và $\mu = \mu_x$. Với $f \in B_b(K)$, đặt $V f = f(A) x$. Theo phần 2 của @thm:spbd-borel-calculus, $\lVert V f \rVert^2 = \int |f|^2 \, d\mu$, nên $V$ bảo toàn chuẩn của $L^2(\mu)$, và nó mở rộng thành một phép đẳng cự từ $L^2(\mu)$ vào $\mathcal{H}$, vì các hàm bị chặn trù mật trong $L^2(\mu)$. Ảnh của nó đóng và chứa mọi $p(A) x$, nên ảnh là $\mathcal{H}_x = \mathcal{H}$, và $V$ là unita. Vì $A f(A) x = (\lambda f)(A) x$, $V^{-1} A V$ là phép nhân với $\lambda$ trên $L^2(\mu)$.

::: theorem thm:spbd-multiplication-form (Dạng nhân của định lý phổ)
Cho $\mathcal{H}$ khả ly và $A \in B(\mathcal{H})$ tự liên hợp.

1. Có các độ đo Borel hữu hạn $\mu_1, \mu_2, \dots$ trên $\sigma(A)$ và một toán tử unita $V \colon \bigoplus_n L^2(\mu_n) \to \mathcal{H}$ sao cho $V^{-1} A V$ là phép nhân với $\lambda$ trên mỗi hạng tử.
2. Có một không gian độ đo hữu hạn $(X, \mu)$, một hàm thực đo được bị chặn $g$ trên $X$ và một toán tử unita $W \colon L^2(X, \mu) \to \mathcal{H}$ với $W^{-1} A W = M_g$.
:::

::: proof
Lấy $x_n$ từ @lem:spbd-cyclic-decomposition và thay mỗi vectơ bằng $2^{-n} x_n / \lVert x_n \rVert$, vốn có cùng không gian con cyclic. Áp dụng cách dựng ở trên cho $A$ trên $\mathcal{H}_{x_n}$ với $\mu_n = \mu_{x_n}$, và cộng các toán tử unita $V_n$ theo $n$. Đây là phần 1. Với phần 2, cho $X$ là hợp rời của các bản sao $\sigma(A) \times \{n\}$, với $\mu(\Omega \times \{n\}) = \mu_n(\Omega)$ và $g(\lambda, n) = \lambda$. Khi đó $\mu(X) = \sum_n 4^{-n} \le \frac13$, $L^2(X, \mu)$ là $\bigoplus_n L^2(\mu_n)$, và $M_g$ là phép nhân với $\lambda$ trên mỗi hạng tử.
:::

Theo @thm:ubd-multiplication-spectrum, $\sigma(A)$ là miền giá trị cốt yếu của $g$. Trong phần 1, các độ đo không duy nhất: một vectơ cyclic có thể được thay bằng $f(A) x$ với $f$ bị chặn và $1/f$ bị chặn, và điều này đổi $\mu_x$ thành $|f|^2 \mu_x$.

::: example ex:spbd-laplacian-form
Với $A = -\Delta$ trên $\ell^2(\mathbb{Z})$, @eq:spbd-laplacian-symbol là phần 2 với $X = \mathbb{T}$ và $g = 2 - 2 \cos \theta$. Với phần 1, lưu ý rằng $A$ giao hoán với phép phản xạ $u(n) \mapsto u(-n)$, nên các dãy chẵn và các dãy lẻ rút gọn $A$. Vectơ $A^k \delta_0$ là chẵn, có giá trong $[-k, k]$, với các phần tử $(-1)^k$ tại $\pm k$. Vậy bao tuyến tính của $\delta_0, \dots, A^m \delta_0$ gồm các dãy chẵn có giá trong $[-m, m]$, và $\mathcal{H}_{\delta_0}$ là phần chẵn của $\ell^2(\mathbb{Z})$. Tương tự, $y = \delta_1 - \delta_{-1}$ là cyclic cho phần lẻ. Vì $U y = 2i \sin \theta$, phép đổi biến của @eq:spbd-arcsine cho $d\mu_y = \pi^{-1} \sqrt{\lambda (4 - \lambda)} \, d\lambda$ trên $[0, 4]$. Vậy $A$ là phép nhân với $\lambda$ trên $L^2(\mu_{\delta_0}) \oplus L^2(\mu_y)$ (@fig:spbd-multiplication). Mỗi $\lambda \in (0, 4)$ là giá trị của $g$ tại hai điểm $\pm \theta$, và nó xuất hiện trong cả hai hạng tử.
:::

::: figure fig:spbd-multiplication {fig=n12-spbd-multiplication width=0.95}
Dạng nhân của $-\Delta$ trên $\ell^2(\mathbb{Z})$. (a) Hàm $g(\theta) = 2 - 2 \cos \theta$ trên $\mathbb{T}$; mỗi mức $\lambda \in (0, 4)$ đạt được tại $\pm \theta$. (b) Các mật độ của $\mu_{\delta_0}$, luật arcsin, và của $\mu_y$ với $y = \delta_1 - \delta_{-1}$, trên các dãy chẵn và các dãy lẻ.
:::

::: example ex:spbd-no-cyclic
$A = \operatorname{diag}(1, 1, 2)$ trên $\mathbb{C}^3$ không có vectơ cyclic. Vì $(A - 1)(A - 2) = 0$, $A^2 x$ là một tổ hợp của $x$ và $A x$, nên $\dim \mathcal{H}_x \le 2$ với mọi $x$. Hai không gian con cyclic là đủ: $x_1 = e_1 + e_3$ cho $\mathcal{H}_{x_1} = \operatorname{span} \{e_1, e_3\}$, và $\mathcal{H}_{e_2} = \mathbb{C} e_2$ (@fig:spbd-cyclic).
:::

::: figure fig:spbd-cyclic {fig=n12-spbd-cyclic width=0.8}
$\operatorname{diag}(1, 1, 2)$ trên $\mathbb{C}^3$. Trị riêng $1$ có không gian riêng là mặt phẳng của $e_1, e_2$. Không gian con cyclic của $e_1 + e_3$ là mặt phẳng của $e_1, e_3$, và đường thẳng của $e_2$ là không gian con cyclic thứ hai.
:::

::: pitfall
Phân tích cyclic phụ thuộc vào các lựa chọn, và số hạng tử không phải là một bất biến. Với $-\Delta$, số này có thể là hai, hoặc vô hạn, với một hạng tử cho mỗi $E(\Delta_j) \delta_0$ và mỗi $E(\Delta_j) y$, trong đó các khoảng rời nhau $\Delta_j$ phủ $[0, 4]$. Cái bất biến là số lần phổ được phủ, tức là bội của nó, bằng $2$ trên $(0, 4)$ với $-\Delta$ (@exr:spbd-multiplicity).
:::

::: check chk:spbd-multiplication
1. Chứng minh rằng $x = (1, 1, 1)$ là một vectơ cyclic của $\operatorname{diag}(1, 2, 3)$, và tìm $\mu_x$.
2. Tìm không gian con cyclic của một vectơ riêng, và của $e_1 + e_2$ với $\operatorname{diag}(1, 1, 2)$.
:::
