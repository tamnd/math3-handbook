---
title: "Các dãy Weyl"
source: content/N12-spectral-theory/08-essential-spectrum/03-essp-weyl-sequences.md
source_hash: "4a680d07"
translator: agent
reviewed_by: ""
---

Một vectơ riêng thỏa mãn $(A - \lambda) x = 0$. Một điểm của phổ chỉ cần các vectơ có $(A - \lambda) x$ nhỏ, còn một điểm của phổ cốt yếu cần vô hạn vectơ như thế theo những hướng khác nhau.

::: definition def:essp-weyl-sequence (Dãy Weyl)
Cho $A$ tự liên hợp và $\lambda \in \mathbb{R}$. Một **dãy Weyl** của $\lambda$ là một dãy trực chuẩn $(x_n)$ trong $D(A)$ với $\lVert (A - \lambda) x_n \rVert \to 0$. Một **dãy Weyl kỳ dị** của $\lambda$ là một dãy các vectơ đơn vị $x_n \in D(A)$ với $x_n \rightharpoonup 0$ và $\lVert (A - \lambda) x_n \rVert \to 0$.
:::

Một dãy trực chuẩn hội tụ yếu tới $0$, vì $\sum_n |\langle y, x_n \rangle|^2 \le \lVert y \rVert^2$ theo bất đẳng thức Bessel (@prop:hilb-bessel). Vậy mọi dãy Weyl đều là một dãy Weyl kỳ dị. Tên gọi "tiêu chuẩn Weyl" cho định lý tiếp theo là thông dụng; đó không phải là tiêu chuẩn về sự phân bố đều của N8.

::: theorem thm:essp-weyl-criterion (Tiêu chuẩn Weyl)
Cho $A$ tự liên hợp và $\lambda \in \mathbb{R}$.

1. $\lambda \in \sigma(A)$ khi và chỉ khi có các vectơ đơn vị $x_n \in D(A)$ với $\lVert (A - \lambda) x_n \rVert \to 0$.
2. Các điều sau tương đương: (a) $\lambda \in \sigma_{ess}(A)$; (b) có một dãy Weyl của $\lambda$; (c) có một dãy Weyl kỳ dị của $\lambda$.
:::

::: proof
Cho $I_n = (\lambda - \frac1n, \lambda + \frac1n)$. Một vectơ $x \in \operatorname{ran} E(I_n)$ có $\mu_x(\mathbb{R} \setminus I_n) = 0$. Vậy $x \in D(A)$, và theo @eq:spub-unbounded-norm
$$ \lVert (A - \lambda) x \rVert^2 = \int_{I_n} (t - \lambda)^2 \, d\mu_x(t) \le \frac{1}{n^2} \lVert x \rVert^2 . $$ {#eq:essp-small-interval}

*Phần 1.* Nếu $\lambda \in \rho(A)$ thì $\lVert x \rVert = \lVert R(\lambda) (\lambda - A) x \rVert \le \lVert R(\lambda) \rVert \lVert (A - \lambda) x \rVert$ với $x \in D(A)$, nên $\lVert (A - \lambda) x_n \rVert$ không thể dần tới $0$ với các vectơ đơn vị. Nếu $\lambda \in \sigma(A)$ thì $E(I_n) \ne 0$ theo @prop:spub-spectrum-support. Một vectơ đơn vị $x_n \in \operatorname{ran} E(I_n)$ có $\lVert (A - \lambda) x_n \rVert \le \frac1n$ theo @eq:essp-small-interval.

*(a) kéo theo (b).* Theo @prop:essp-characterization, mỗi $\operatorname{ran} E(I_n)$ là vô hạn chiều. Vậy ta có thể chọn một vectơ đơn vị $x_n \in \operatorname{ran} E(I_n)$ trực giao với $x_1, \ldots, x_{n-1}$. Khi đó $(x_n)$ trực chuẩn, và $\lVert (A - \lambda) x_n \rVert \le \frac1n$.

*(b) kéo theo (c)* theo bất đẳng thức Bessel, như ở trên.

*(c) kéo theo (a).* Cho $(x_n)$ là một dãy Weyl kỳ dị. Theo phần 1, $\lambda \in \sigma(A)$. Giả sử $\lambda \in \sigma_d(A)$. Theo @prop:essp-characterization, có một $\varepsilon > 0$ sao cho $P = E((\lambda - \varepsilon, \lambda + \varepsilon))$ có hạng hữu hạn. Cho $e_1, \ldots, e_m$ là một cơ sở trực chuẩn của $\operatorname{ran} P$. Khi đó $P x_n = \sum_k \langle e_k, x_n \rangle e_k \to 0$, vì $x_n \rightharpoonup 0$. Mặt khác, $|t - \lambda| \ge \varepsilon$ ở ngoài $(\lambda - \varepsilon, \lambda + \varepsilon)$, nên
$$ \lVert (A - \lambda) x_n \rVert^2 \ge \int_{|t - \lambda| \ge \varepsilon} (t - \lambda)^2 \, d\mu_{x_n}(t) \ge \varepsilon^2 \lVert (I - P) x_n \rVert^2 . $$
Vậy cũng có $(I - P) x_n \to 0$, và $1 = \lVert x_n \rVert \le \lVert P x_n \rVert + \lVert (I - P) x_n \rVert \to 0$, mâu thuẫn. Do đó $\lambda \in \sigma_{ess}(A)$.
:::

Phần 1 nói rằng phổ của một toán tử tự liên hợp gồm các trị riêng xấp xỉ, như trong @def:sptr-approximate với các toán tử bị chặn. Phần 2 là dạng hay dùng nhất của tiêu chuẩn: để đưa $\lambda$ vào $\sigma_{ess}$, hãy dựng các hàm thử gần như là nghiệm và đi ra vô cực hoặc dao động ngày càng nhanh.

::: example ex:essp-cutoff-waves (Các sóng được cắt ở những thang ngày càng lớn)
Cho $H_0 = -\frac{d^2}{dx^2}$ trên $H^2(\mathbb{R})$ và $\lambda = k^2$ với $k \ge 0$. Cố định một hàm thực $\varphi \in C_c^\infty(-1, 1)$ với $\lVert \varphi \rVert = 1$, và cho
$$ u_n(x) = L_n^{-1/2} \varphi \Big( \frac{x - c_n}{L_n} \Big) e^{ikx} , \qquad L_n = 2^n , \quad c_n = 4^n . $$
Khi đó $\lVert u_n \rVert = 1$, và $u_n$ bằng không ở ngoài $(4^n - 2^n, 4^n + 2^n)$. Các khoảng mở này rời nhau, vì $4^{n+1} - 2^{n+1} \ge 4^n + 2^n$, nên $(u_n)$ trực chuẩn. Với $g_n(x) = \varphi((x - c_n)/L_n)$,
$$ (H_0 - k^2) u_n = -L_n^{-1/2} (g_n'' + 2ik \, g_n') e^{ikx} , \qquad \lVert (H_0 - k^2) u_n \rVert \le \frac{2k \lVert \varphi' \rVert}{L_n} + \frac{\lVert \varphi'' \rVert}{L_n^2} \to 0 , $$
vì $\lVert L_n^{-1/2} g_n' \rVert = L_n^{-1} \lVert \varphi' \rVert$ và $\lVert L_n^{-1/2} g_n'' \rVert = L_n^{-2} \lVert \varphi'' \rVert$. Vậy $(u_n)$ là một dãy Weyl của $k^2$ (@fig:essp-weyl-sequence). Do đó $[0, \infty) \subset \sigma_{ess}(H_0)$. Vì $\langle u, H_0 u \rangle = \lVert u' \rVert^2 \ge 0$, ta cũng có $\sigma(H_0) \subset [0, \infty)$, và điều này chứng minh lại rằng $\sigma_{ess}(H_0) = [0, \infty)$, không cần phép biến đổi Fourier.
:::

::: figure fig:essp-weyl-sequence {fig=n12-essp-weyl-sequence width=0.95}
(a) Phần thực của $u_1$, $u_2$ và $u_3$ trong @ex:essp-cutoff-waves với $k = 2$ và hàm bướu $\varphi(x) = c \, e^{-1/(1 - x^2)}$: các bướu ngày càng rộng, càng thấp và càng ở xa. (b) Chuẩn $\lVert (H_0 - k^2) u_n \rVert$ theo $L_n = 2^n$ trên các thang lôgarit. Nó giảm như $4 \lVert \varphi' \rVert / L_n$, đường nét đứt.
:::

::: check chk:essp-weyl-sequences
1. Vì sao dãy $u_n$ với $c_n = 0$ với mọi $n$ không phải là một dãy Weyl? Nó có phải là một dãy Weyl kỳ dị không?
2. Cho $A$ bị chặn với một trị riêng $\lambda$ có bội vô hạn. Đưa ra một dãy Weyl của $\lambda$.
:::
