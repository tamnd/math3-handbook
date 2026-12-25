---
title: "Dạng nửa song tuyến"
source: content/N12-spectral-theory/06-quadratic-forms/02-qfrm-forms.md
source_hash: "21732528"
translator: agent
reviewed_by: ""
---

::: definition def:qfrm-form (Dạng nửa song tuyến)
Cho $Q$ là một không gian con trù mật của $\mathcal{H}$. Một **dạng nửa song tuyến** với **miền xác định của dạng** $Q(q) = Q$ là một ánh xạ $q : Q \times Q \to \mathbb{C}$ tuyến tính liên hợp theo biến thứ nhất và tuyến tính theo biến thứ hai. Dạng này là đối xứng nếu $q(u, v) = \overline{q(v, u)}$, và bị chặn dưới bởi $m \in \mathbb{R}$ nếu $q(u) \ge m \lVert u \rVert^2$ với mọi $u \in Q$, trong đó $q(u) = q(u, u)$.
:::

Trong chương này, một dạng là một dạng nửa song tuyến đối xứng và bị chặn dưới. Mọi dạng nửa song tuyến được xác định bởi các giá trị $q(u)$ của nó, theo đẳng thức phân cực $q(u, v) = \frac14 \sum_{k=0}^{3} i^k q(i^k u + v)$.

::: definition def:qfrm-semibounded (Toán tử bị chặn một phía)
Một toán tử đối xứng $S$ là **bị chặn một phía**, bị chặn dưới bởi $m$, nếu $\langle u, S u \rangle \ge m \lVert u \rVert^2$ với mọi $u \in D(S)$. Khi đó ta viết $S \ge m$. Dạng của $S$ là $q_S(u, v) = \langle u, S v \rangle$ với $Q(q_S) = D(S)$.
:::

Với một toán tử tự liên hợp $A$, cận dưới đọc được từ phổ: $A \ge m$ khi và chỉ khi $\sigma(A) \subset [m, \infty)$, và
$$ \inf \sigma(A) = \inf \{ \langle x, A x \rangle : x \in D(A), \ \lVert x \rVert = 1 \} . $$ {#eq:qfrm-bottom}
Thật vậy, $\langle x, A x \rangle = \int \lambda \, d\mu_x(\lambda)$ (@prop:spub-integral) với $\mu_x$ tập trung trên $\sigma(A)$ (@prop:spub-spectrum-support). Hơn nữa, với $\lambda_0 \in \sigma(A)$, một vectơ đơn vị $x$ trong ảnh của $E((\lambda_0 - \varepsilon, \lambda_0 + \varepsilon)) \ne 0$ có $\langle x, A x \rangle \le \lambda_0 + \varepsilon$.

## Dạng đóng

Cho $q$ bị chặn dưới bởi $m$. Tích trong $\langle u, v \rangle_q = q(u, v) + (1 - m) \langle u, v \rangle$ trên $Q(q)$ có chuẩn là chuẩn của dạng
$$ \lVert u \rVert_q = \big( q(u) + (1 - m) \lVert u \rVert^2 \big)^{1/2} \ge \lVert u \rVert . $$
Một cận dưới khác $m' < m$ cho một chuẩn tương đương, vì $q(u) + (1 - m') \lVert u \rVert^2 \le (1 + m - m') \lVert u \rVert_q^2$.

::: definition def:qfrm-closed (Dạng đóng)
Một dạng $q$ bị chặn dưới là một **dạng nửa song tuyến đóng**, hay gọi tắt là đóng, nếu $Q(q)$ đầy đủ theo chuẩn của dạng.
:::

::: definition def:qfrm-form-core (Dạng đóng hóa được, lõi của dạng)
Một dạng $q$ là đóng hóa được nếu nó có một mở rộng đóng, tức là một dạng đóng $p$ với $Q(q) \subset Q(p)$ và $p = q$ trên $Q(q)$. Mở rộng đóng nhỏ nhất là bao đóng $\bar q$. Một không gian con $D \subset Q(p)$ của một dạng đóng $p$ là một **lõi của dạng** $p$ nếu nó trù mật trong $Q(p)$ theo chuẩn của dạng.
:::

Một dạng $q$ bị chặn dưới bởi $m$ là đóng hóa được khi và chỉ khi
$$ u_n \in Q(q) , \quad \lVert u_n \rVert \to 0 , \quad q(u_n - u_k) \to 0 \text{ khi } n, k \to \infty \quad \text{kéo theo} \quad q(u_n) \to 0 . $$ {#eq:qfrm-closable}
Thật vậy, phép bao hàm của $Q(q)$ vào $\mathcal{H}$ thác triển thành một ánh xạ $\iota$ có chuẩn không quá $1$ trên bổ sung đầy đủ $\hat Q$ của $Q(q)$ theo chuẩn của dạng. Điều kiện @eq:qfrm-closable nói rằng $\iota$ là đơn ánh. Khi đó $\bar q(\iota x) = \lVert x \rVert_{\hat Q}^2 - (1 - m) \lVert \iota x \rVert^2$ trên $\iota(\hat Q)$ là một mở rộng đóng với lõi của dạng là $Q(q)$. Nó chứa trong mọi mở rộng đóng $p$, vì các dãy Cauchy theo chuẩn của dạng trong $Q(q)$ hội tụ trong $Q(p)$. Ngược lại, trong một mở rộng đóng, một dãy như trong @eq:qfrm-closable hội tụ trong $Q(p)$ tới giới hạn $0$ của nó trong $\mathcal{H}$.

Mệnh đề sau nói rằng một dạng đóng không thể nhảy lên tại một giới hạn (@fig:qfrm-closed).

::: proposition prop:qfrm-lower-semicontinuous (Đóng nghĩa là nửa liên tục dưới)
Một dạng $q$ bị chặn dưới là đóng khi và chỉ khi nó có tính chất sau: nếu $u_n \in Q(q)$, $u_n \to u$ trong $\mathcal{H}$ và $L = \liminf q(u_n) < \infty$, thì $u \in Q(q)$ và $q(u) \le L$.
:::

::: proof
Cả hai tính chất không đổi nếu cộng thêm $c \lVert u \rVert^2$ vào $q$, nên ta có thể giả sử $q(u) \ge \lVert u \rVert^2$ và $\lVert u \rVert_q^2 = q(u)$.

Giả sử có tính chất đó, và cho $(u_n)$ là một dãy Cauchy theo chuẩn của dạng. Dãy này là Cauchy trong $\mathcal{H}$, với một giới hạn $u$. Cho $\varepsilon > 0$, chọn $N$ sao cho $q(u_k - u_n) \le \varepsilon^2$ với mọi $k, n \ge N$. Với một $n \ge N$ cố định, $u_k - u_n \to u - u_n$ khi $k \to \infty$, nên tính chất trên cho $u - u_n \in Q(q)$ và $q(u - u_n) \le \varepsilon^2$. Vậy $u \in Q(q)$ và $u_n \to u$ theo chuẩn của dạng.

Ngược lại, cho $q$ đóng, $u_n \to u$ trong $\mathcal{H}$ và $L < \infty$. Chuyển sang một dãy con với $q(u_n) \to L$. Gọi $C_N$ là tập các tổ hợp lồi của các $u_n$ với $n \ge N$, và $d_N = \inf \{ \lVert v \rVert_q : v \in C_N \}$. Khi đó $d_N$ tăng tới một $d$ nào đó với $d^2 \le L$, vì $d_N^2 \le \inf_{n \ge N} q(u_n)$. Chọn $v_N \in C_N$ với $\lVert v_N \rVert_q^2 \le d_N^2 + 1/N$. Với $M \ge N$, trung điểm $\frac12 (v_N + v_M)$ nằm trong $C_N$, nên chuẩn của dạng của nó ít nhất là $d_N$, và đẳng thức hình bình hành cho
$$ \lVert v_N - v_M \rVert_q^2 = 2 \lVert v_N \rVert_q^2 + 2 \lVert v_M \rVert_q^2 - 4 \big\lVert \tfrac12 (v_N + v_M) \big\rVert_q^2 \le 2 (d_M^2 - d_N^2) + \tfrac{2}{N} + \tfrac{2}{M} . $$
Vậy $(v_N)$ là Cauchy theo chuẩn của dạng và hội tụ trong $Q(q)$ tới một $w$ nào đó với $\lVert w \rVert_q = d$. Trong $\mathcal{H}$, $v_N$ là một tổ hợp lồi của các điểm $u_n$ với $n \ge N$, nên $\lVert v_N - u \rVert \le \sup_{n \ge N} \lVert u_n - u \rVert \to 0$. Do đó $w = u$, $u \in Q(q)$ và $q(u) = d^2 \le L$.
:::

::: figure fig:qfrm-closed {fig=n12-qfrm-closed width=0.95}
Các giá trị $q(u_n)$ khi $u_n \to u$ trong $L^2$, và $q(u)$. (a) Dạng đóng $\int_0^1 |u'|^2$ trên $H_0^1(0, 1)$ và $u_n = \sin \pi x + \frac1n \sin n\pi x$: $q(u_n) = \pi^2$ với $n \ge 2$, và $q(u) = \pi^2/2$. (b) Dạng điểm $|u(0)|^2$ của @ex:qfrm-point-form và $u_n = (1 - e^{-n^2 x^2}) e^{-x^2}$: $q(u_n) = 0$, và giới hạn có giá trị lớn hơn, bằng $1$.
:::

::: example ex:qfrm-point-form (Một dạng đóng hóa được trong không gian này mà không đóng hóa được trong không gian khác)
Các phần tử của $H^1(\mathbb{R})$ là liên tục. Theo @thm:tdis-sobolev-embedding với $s = 1$, $\sup |u|^2 \le C^2 \lVert u \rVert_{H^1}^2$ với $C^2 = \int (1 + |\xi|^2)^{-1} \, d\xi = \pi$, đối với chuẩn $\lVert u \rVert_{H^1}^2 = \int (1 + |\xi|^2) |\hat u(\xi)|^2 \, d\xi$ của N8. Bình phương của chuẩn của dạng, $\lVert u' \rVert^2 + \lVert u \rVert^2$, là $\int (1 + 4\pi^2 |\xi|^2) |\hat u|^2$. Với nó, cùng lập luận cho hằng số $\int (1 + 4\pi^2 |\xi|^2)^{-1} \, d\xi = \frac12$, và hằng số này là tốt nhất, với đẳng thức xảy ra tại $e^{-|x|}$. Đặt $p(u) = |u(0)|^2$.

Trong $L^2(\mathbb{R})$ với $Q(p) = H^1(\mathbb{R})$, $p$ không đóng hóa được: $u_n = e^{-n^2 x^2}$ có $\lVert u_n \rVert^2 = \sqrt{\pi/2} / n \to 0$ và $p(u_n - u_k) = 0$, nhưng $p(u_n) = 1$, nên @eq:qfrm-closable không đúng. Trong không gian Hilbert $H^1(\mathbb{R})$, $p(u) \le \pi \lVert u \rVert_{H^1}^2$, nên $p$ đóng.
:::

::: check chk:qfrm-forms
1. Chứng minh rằng một dạng bị chặn $q$ trên toàn bộ $\mathcal{H}$, với $|q(u, v)| \le C \lVert u \rVert \lVert v \rVert$, là đóng.
2. Trong @fig:qfrm-closed (a), tìm $\lVert u_n - u \rVert$ và kiểm tra rằng $u_n \to u$ trong $L^2$ nhưng không theo chuẩn của dạng.
:::
