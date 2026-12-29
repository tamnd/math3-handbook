---
title: "Bài tập"
source: content/C17-convex-analysis/05-monotone-operators/exercises.md
source_hash: "e0e7bb04"
translator: agent
reviewed_by: ""
---

::: exercise exr:mxmn-five-maps {level=1}
Với mỗi toán tử trên $\mathbb{R}$ dưới đây, xác định xem nó có đơn điệu không, và nó có đơn điệu cực đại không. Toán tử (a) là $x \mapsto x + \sin x$, và (b) là ánh xạ dấu với giá trị $0$ tại $0$. Toán tử (c) là $x \mapsto -1/x$ trên $(0, \infty)$, với giá trị rỗng khi $x \le 0$. Các toán tử (d) và (e) là $x \mapsto x^2$ và $N_{[0, 1]}$.
:::

::: exercise exr:mxmn-matrix-resolvent {level=1}
Cho $G$ là ma trận với các hàng $(1, 1)$ và $(-1, 1)$. Chứng minh rằng $\langle G x, x \rangle = \lVert x \rVert^2$. Tính $J_G$ và xấp xỉ Yosida $G_1$, và kiểm tra @eq:mxmn-firm cho $J_G$ và phần (2) của @prop:mxmn-yosida cho $G_1$.
:::

::: exercise exr:mxmn-ball-normal-cone {level=1}
Cho $B$ là hình cầu đơn vị đóng của $H$ và $A = N_B$. Tìm $J_{\lambda A}$ và $A_\lambda$ với mọi $\lambda > 0$. Kiểm tra các phần (2) và (3) của @thm:mxmn-yosida-limit.
:::

::: exercise exr:mxmn-two-projections {level=1}
Cho $D = \{ x \in \mathbb{R}^2 : x_2 = 0 \}$ và $E = \{ x \in \mathbb{R}^2 : x_1 = x_2 \}$. Tìm $T = P_D P_E$, và kiểm tra @eq:mxmn-averaged với $\alpha = \frac23$ tại $x = (0, 1)$ và $y = 0$. $T$ có cũng là $\frac12$-trung bình hóa không?
:::

::: exercise exr:mxmn-euler-flow {level=1}
Cho $f(x) = \frac12 x^2$ trên $\mathbb{R}$, và cho $h = t/n$. Tính $n$ bước Euler ẩn $x_k = J_{h \partial f} x_{k - 1}$ từ $x_0 = x$. Chứng minh rằng $x_n \to S_t x$ khi $n \to \infty$.
:::

::: exercise exr:mxmn-inverse {level=2}
Chứng minh rằng $A$ đơn điệu cực đại khi và chỉ khi $A^{-1}$ đơn điệu cực đại. Suy ra rằng với $A$ cực đại và mỗi $u \in H$, tập các nghiệm $x$ của $u \in A x$ là đóng và lồi.
:::

::: exercise exr:mxmn-moreau-identity {level=2}
Cho $A$ đơn điệu cực đại. Chứng minh rằng $J_A + J_{A^{-1}} = I$. Suy ra rằng $\operatorname{prox}_f + \operatorname{prox}_{f^*} = I$ với $f \in \Gamma_0(H)$.
:::

::: exercise exr:mxmn-fitzpatrick-linear {level=2}
Cho $M \colon \mathbb{R}^n \to \mathbb{R}^n$ tuyến tính và đơn điệu, và cho $S = \frac12 (M + M^\top)$. (a) Nếu $S$ khả nghịch, chứng minh rằng $F_M(x, u) = \frac14 \langle S^{-1} (M^\top x + u), M^\top x + u \rangle$. (b) Với phép quay $M x = (-x_2, x_1)$, chứng minh rằng $F_M$ là hàm chỉ của $\operatorname{gra} M$.
:::

::: exercise exr:mxmn-bounded-domain {level=2}
(a) Cho $A$ đơn điệu cực đại, và cho $\operatorname{dom} A$ bị chặn. Chứng minh rằng $\operatorname{ran} A = H$. Bắt đầu với các điểm $x_n$ thỏa mãn $u - x_n/n \in A x_n$. Tìm một toán tử đơn điệu cực đại trên $\mathbb{R}$ không là toàn ánh. (b) Cho $C$ khác rỗng, bị chặn, đóng và lồi, và cho $F \colon H \to H$ đơn điệu và Lipschitz. Chứng minh rằng bất đẳng thức biến phân @eq:mxmn-vi có nghiệm.
:::

::: exercise exr:mxmn-linear-bounded {level=2}
Cho $M \colon H \to H$ tuyến tính và đơn điệu. Chứng minh rằng $M$ bị chặn.
:::

::: exercise exr:mxmn-strongly-monotone {level=2}
Cho $\mu > 0$, và cho $A$ đơn điệu cực đại với $A - \mu I$ đơn điệu. Chứng minh rằng $J_{\lambda A}$ là $(1 + \lambda \mu)^{-1}$-Lipschitz, rằng $A$ có đúng một không điểm $z$, và rằng thuật toán điểm gần kề thỏa mãn $\lVert x_k - z \rVert \le \prod_{j \le k} (1 + \lambda_j \mu)^{-1} \lVert x_0 - z \rVert$.
:::

::: exercise exr:mxmn-subspaces {level=2}
Cho $D$ và $E$ là các không gian con tuyến tính đóng của $H$, cho $x_0 \in H$ và $x_{k + 1} = P_D P_E x_k$. Chứng minh rằng $x_k \rightharpoonup P_{D \cap E} x_0$. Dùng đẳng thức $P_{D \cap E} P_D = P_{D \cap E} P_E = P_{D \cap E}$.
:::

::: exercise exr:mxmn-obstacle {level=2}
Cho $V = H^1_0(0, 1)$ với $\langle u, v \rangle_V = \int_0^1 u' v'$, cho $\psi(x) = \frac14 - 2 (x - \frac12)^2$, và cho $K = \{ v \in V : v \ge \psi \}$. (a) Chứng minh rằng có đúng một $u \in K$ với $\int_0^1 u' (v - u)' \ge 0$ với mọi $v \in K$. (b) Cho $x_0 = \sqrt{2}/4$ và $m = 2 - \sqrt{2}$. Chứng minh rằng nghiệm là $u(x) = m x$ trên $[0, x_0]$, $u = \psi$ trên $[x_0, 1 - x_0]$ và $u(x) = m (1 - x)$ trên $[1 - x_0, 1]$.
:::

::: exercise exr:mxmn-dr-compute {level=2 compute=true}
(a) Chạy @eq:mxmn-dr cho hai đường thẳng $L_0$ và $L_{\pi/3}$ của @ex:mxmn-two-lines từ $z_0 = (2, 0)$, trong ba bước. (b) Chạy nó cho $B = N_{L_0}$ và $A = N_L$ với đường thẳng song song $L = \{ x : x_2 = 1 \}$. Chứng minh rằng $z_k = z_0 + k (0, 1)$, và mô tả dãy bóng.
:::

::: exercise exr:mxmn-admm {level=2}
Cho $f, g \in \Gamma_0(H)$. Dạng co giãn của [[admm|ADMM]] với tham số $1$ cho bài toán $\min f(x) + g(z)$ với $x = z$ có các bước $x_{k + 1} = \operatorname{prox}_f(z_k - w_k)$, $z_{k + 1} = \operatorname{prox}_g(x_{k + 1} + w_k)$ và $w_{k + 1} = w_k + x_{k + 1} - z_{k + 1}$. (a) Chứng minh rằng $u_k = x_{k + 1} + w_k$ là dãy @eq:mxmn-dr cho $B = \partial g$ và $A = \partial f$, với $x_k$ trong công thức đó bằng $z_{k + 1}$ ở đây. (b) Đặt $A^\vee = (-I) A^{-1} (-I)$. Chứng minh rằng $R_{A^{-1}} = -R_A$, rằng $R_{A^\vee} R_{B^{-1}} = R_A R_B$, và rằng mỗi điểm của $\operatorname{zer}(A^\vee + B^{-1})$ là một nghiệm của bài toán đối ngẫu $\min_y f^*(-y) + g^*(y)$.
:::

::: exercise exr:mxmn-odd {level=3}
Cho $T \colon H \to H$ là $\alpha$-trung bình hóa và lẻ, tức là $T(-x) = -T x$. Chứng minh rằng các điểm lặp $x_k = T^k x_0$ hội tụ theo chuẩn tới một điểm bất động. Bắt đầu với $\lVert x_{n + m} + x_n \rVert \ge \lVert x_{n + m + p} + x_{n + p} \rVert$.
:::

::: exercise exr:mxmn-interior {level=3}
(a) Cho $(x_k)$ đơn điệu Fejér đối với $S$, và cho hình cầu đóng tâm $z$ bán kính $r > 0$ nằm trong $S$. Chứng minh rằng $2 r \lVert x_k - x_{k + 1} \rVert \le \lVert x_k - z \rVert^2 - \lVert x_{k + 1} - z \rVert^2$, nên $(x_k)$ hội tụ theo chuẩn. (b) Cho $D$ và $E$ là các tập lồi đóng với $\operatorname{int}(D \cap E) \ne \emptyset$. Chứng minh rằng dãy Douglas-Rachford cho $A = N_D$ và $B = N_E$ và bóng của nó hội tụ theo chuẩn.
:::

::: exercise exr:mxmn-flow-rate {level=3}
(a) Cho $A$ đơn điệu cực đại với $A - \mu I$ đơn điệu với một $\mu > 0$ nào đó, và cho $z$ là không điểm của nó. Chứng minh rằng $\lVert S_t x - z \rVert \le e^{-\mu t} \lVert x - z \rVert$ với $x \in \operatorname{dom} A$. (b) Với phép quay $A x = (-x_2, x_1)$, chứng minh rằng $S_t x$ có chuẩn không đổi, và rằng với $x \ne 0$ nó không hội tụ khi $t \to \infty$.
:::

::: exercise exr:mxmn-kirszbraun {level=3}
Cho $D \subseteq H$ khác rỗng và $T \colon D \to H$ không giãn. Chứng minh rằng $T$ mở rộng được thành một ánh xạ không giãn từ $H$ vào $H$. Dùng bổ đề Zorn để mở rộng một toán tử đơn điệu thành một toán tử cực đại, và dùng @thm:mxmn-resolvent.
:::

::: exercise exr:mxmn-lean {level=2 lean=true}
Trong Lean với Mathlib, cho $E$ là một không gian tích trong thực và $p, q, u, v \in E$ với $0 \le \langle p - q, u - v \rangle$. Chứng minh rằng $\lVert p - q \rVert \le \lVert (p + u) - (q + v) \rVert$. Điều này nói rằng giải thức của một toán tử đơn điệu là không giãn.
:::

## Cùng trao đổi

- Bước ẩn hội tụ với mọi toán tử cực đại, còn bước hiện có thể xoắn ra xa. Trong một bài toán thực tế, bước ẩn tốn bao nhiêu công tính, và khi nào thì đáng trả cái giá đó?
- Hội tụ yếu là kết quả tổng quát tốt nhất, theo @thm:mxmn-guler và @thm:mxmn-baillon. Những giả thiết nào trong chương này cho hội tụ theo chuẩn, và bạn sẽ kiểm tra chúng như thế nào trong một ứng dụng?
- Trong @ex:mxmn-two-lines, bước $\gamma$ không có tác dụng gì, vì $\gamma N_L = N_L$. Với những cặp toán tử nào thì bước này làm thay đổi tốc độ của phương pháp Douglas-Rachford?
