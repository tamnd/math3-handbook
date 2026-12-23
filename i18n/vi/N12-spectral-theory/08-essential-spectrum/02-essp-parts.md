---
title: "Phổ rời rạc và phổ cốt yếu"
source: content/N12-spectral-theory/08-essential-spectrum/02-essp-parts.md
source_hash: "89fa7ad0"
translator: agent
reviewed_by: ""
---

Trong mục này $A$ tự liên hợp trong $\mathcal{H}$ với độ đo giá trị phép chiếu $E$, và $\lambda$ là số thực.

::: definition def:essp-discrete (Phổ rời rạc)
**Phổ rời rạc** $\sigma_d(A)$ là tập các điểm cô lập của $\sigma(A)$ mà đồng thời là trị riêng có bội hữu hạn.
:::

::: definition def:essp-essential (Phổ cốt yếu)
**Phổ cốt yếu** của $A$ là $\sigma_{ess}(A) = \sigma(A) \setminus \sigma_d(A)$.
:::

Vậy $\lambda \in \sigma_{ess}(A)$ nếu $\lambda$ là giới hạn của những điểm khác của phổ, hoặc là một trị riêng cô lập có bội vô hạn. Các phép chiếu phổ cho biết trường hợp nào xảy ra.

::: proposition prop:essp-characterization (Phổ cốt yếu và các phép chiếu phổ)
1. $\lambda \in \sigma_d(A)$ khi và chỉ khi $\lambda \in \sigma(A)$ và $E((\lambda - \varepsilon, \lambda + \varepsilon))$ có hạng hữu hạn với một $\varepsilon > 0$ nào đó.
2. $\lambda \in \sigma_{ess}(A)$ khi và chỉ khi $E((\lambda - \varepsilon, \lambda + \varepsilon))$ có hạng vô hạn với mọi $\varepsilon > 0$.
3. $\sigma_{ess}(A)$ đóng, và mọi điểm giới hạn của $\sigma_d(A)$ nằm trong $\sigma_{ess}(A)$.
:::

Chứng minh là @exr:essp-characterization. Nó dùng phần 1 của @prop:spub-spectrum-support, nói rằng $\lambda \notin \sigma(A)$ khi và chỉ khi $E((\lambda - \varepsilon, \lambda + \varepsilon)) = 0$ với một $\varepsilon > 0$ nào đó, và phần 2, nói rằng $E(\{\lambda\})$ là phép chiếu lên $\ker(A - \lambda)$. Phần 2 của mệnh đề cho thấy $\sigma_{ess}(A) = \emptyset$ khi $\dim \mathcal{H} < \infty$, và các toán tử tương đương unita có cùng phổ cốt yếu.

::: example ex:essp-parts (Ba phổ)
*Các toán tử đường chéo.* Cho $A e_n = \lambda_n e_n$ với một cơ sở trực chuẩn $(e_n)$ của $\ell^2$ và một dãy thực bị chặn $(\lambda_n)$. Khi đó $E(\Omega)$ là phép chiếu lên bao tuyến tính đóng của các $e_n$ với $\lambda_n \in \Omega$ (@ex:spub-diagonal). Với $\lambda_n = 1/n$, mọi khoảng quanh $0$ chứa vô hạn $\lambda_n$, còn khoảng $(\frac1n - \varepsilon, \frac1n + \varepsilon)$ với $\varepsilon < \frac1n - \frac{1}{n + 1}$ chỉ chứa $\lambda_n$. Vậy $\sigma_d(A) = \{ 1/n : n \ge 1 \}$ và $\sigma_{ess}(A) = \{0\}$, mặc dù $0$ không phải là một trị riêng.

*Toán tử Laplace.* $\sigma(H_0) = [0, \infty)$ không có điểm cô lập, nên $\sigma_{ess}(H_0) = [0, \infty)$ và $\sigma_d(H_0) = \emptyset$.

*Dao động tử.* $-\frac{d^2}{dx^2} + x^2$ có các trị riêng đơn $2n + 1$ và phổ không có điểm nào khác (@ex:sadj-oscillator). Chúng cô lập, nên $\sigma_d$ là toàn bộ phổ và $\sigma_{ess} = \emptyset$.
:::

@fig:essp-parts cho thấy một phổ có đủ mọi trường hợp. Một trị riêng nằm bên trong một khoảng của phổ thì thuộc $\sigma_{ess}$, ngay cả khi nó là đơn.

::: figure fig:essp-parts {fig=n12-essp-parts width=0.95}
Phổ của $A = A_1 \oplus A_2 \oplus A_3$ trên trục thực. $A_1$ là toán tử đường chéo với các trị riêng $-3$, $-2$ và $-\frac1n$ với $n \ge 2$; $A_2 = M_x$ trên $L^2(1, 2)$; $A_3$ là bội $3 I$ của toán tử đồng nhất trên $\ell^2$. Các chấm đánh dấu $\sigma_d(A)$, tức là các điểm $-3$, $-2$ và $-\frac1n$. Các nét đậm chỉ $\sigma_{ess}(A) = \{0\} \cup [1, 2] \cup \{3\}$: một điểm giới hạn, một đoạn và một trị riêng có bội vô hạn.
:::

::: check chk:essp-parts
1. Tìm $\sigma_d$ và $\sigma_{ess}$ của $A_1$ khi trị riêng $-2$ có bội $5$.
2. Cho $A$ có giải thức compact và $\dim \mathcal{H} = \infty$. Dùng @thm:spub-compact-resolvent để chứng minh rằng $\sigma_{ess}(A) = \emptyset$.
:::
