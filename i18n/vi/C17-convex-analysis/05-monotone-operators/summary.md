---
title: "Tóm tắt"
source: content/C17-convex-analysis/05-monotone-operators/summary.md
source_hash: "7d516b72"
translator: agent
reviewed_by: ""
---

- Một toán tử $A \colon H \rightrightarrows H$ là đơn điệu khi $\langle x - y, u - v \rangle \ge 0$ trên đồ thị của nó, và là đơn điệu cực đại khi không có đồ thị đơn điệu nào chứa thực sự $\operatorname{gra} A$ (@def:mxmn-monotone, @def:mxmn-maximal). Một toán tử cực đại có các giá trị đóng và lồi, và đồ thị của nó đóng đối với các giới hạn mạnh-yếu (@prop:mxmn-closed-graph).
- Hàm Fitzpatrick $F_A$ lồi và nửa liên tục dưới. Với $A$ cực đại, nó thỏa mãn $F_A(x, u) \ge \langle x, u \rangle$, và đẳng thức xảy ra đúng trên đồ thị (@prop:mxmn-fitzpatrick). Một toán tử đơn điệu $A$ là cực đại khi và chỉ khi $\operatorname{ran}(I + A) = H$ (@thm:mxmn-minty).
- $A$ đơn điệu khi và chỉ khi $J_{\lambda A} = (I + \lambda A)^{-1}$ đơn trị và không giãn chặt, và cực đại khi và chỉ khi $J_{\lambda A}$ có thêm tính chất là xác định trên $H$. Mỗi ánh xạ không giãn chặt trên $H$ là $J_A$ với đúng một $A$ cực đại (@thm:mxmn-resolvent).
- Xấp xỉ Yosida $A_\lambda = (I - J_{\lambda A})/\lambda$ đơn điệu và $(1/\lambda)$-Lipschitz, $A_\lambda x \in A(J_{\lambda A} x)$, và $\lVert A_\lambda x \rVert \le \lVert A^0 x \rVert$ trên $\operatorname{dom} A$ (@prop:mxmn-yosida). Khi $\lambda \downarrow 0$, $A_\lambda x \to A^0 x$ trên $\operatorname{dom} A$, $\lVert A_\lambda x \rVert \to \infty$ ngoài tập đó, và $J_{\lambda A} x$ dần tới hình chiếu lên bao đóng của $\operatorname{dom} A$, và bao đóng này lồi (@thm:mxmn-yosida-limit).
- Với $f \in \Gamma_0(H)$, $\partial f$ đơn điệu cực đại, $J_{\lambda \partial f} = \operatorname{prox}_{\lambda f}$ và $\nabla M_{\lambda f} = (\partial f)_\lambda$ (@thm:mxmn-subdifferential). Nếu thêm $g \in \Gamma_0(H)$ và $\partial f = \partial g$, thì $f = g + c$ với một hằng số $c$ (@cor:mxmn-integration). Trên một không gian Banach, các dưới vi phân chính là các toán tử đơn điệu tuần hoàn cực đại (@thm:mxmn-rockafellar, chỉ phát biểu). Một ma trận đơn điệu là một dưới vi phân khi và chỉ khi nó đối xứng (@prop:mxmn-linear).
- Một toán tử đơn điệu bị chặn địa phương tại mỗi điểm trong của miền hữu hiệu của nó (@thm:mxmn-locally-bounded). Trên một không gian Banach thực $X$, một ánh xạ đơn điệu hemi-liên tục $A \colon X \to X^*$ là cực đại (@prop:mxmn-hemicontinuous). Nếu $A$ và $B$ đơn điệu cực đại trên $H$ với $\operatorname{dom} A \cap \operatorname{int} \operatorname{dom} B \ne \emptyset$, thì $A + B$ cực đại (@thm:mxmn-sum). Hai hình tròn tiếp xúc nhau cho thấy không thể bỏ giả thiết này (@ex:mxmn-disks).
- Trên một không gian Banach phản xạ $V$, một toán tử đơn điệu, hemi-liên tục và cưỡng bức $A \colon V \to V^*$ là toàn ánh lên $V^*$ (@thm:mxmn-browder-minty). Điều này giải được $-u'' + u^3 = h$ và phương trình $p$-Laplace (@ex:mxmn-cubic, @ex:mxmn-p-laplacian).
- Một dãy có $\lVert x_k - z \rVert$ hội tụ với mỗi $z \in S$ và có các điểm tụ yếu nằm trong $S$ thì hội tụ yếu tới một điểm của $S$ (@lem:mxmn-opial). Các điểm lặp của một ánh xạ trung bình hóa có điểm bất động hội tụ yếu tới một điểm bất động, và $\lVert x_k - T x_k \rVert = O(k^{-1/2})$ (@thm:mxmn-krasnoselskii-mann).
- Cho $A$ đơn điệu cực đại và có không điểm. Thuật toán điểm gần kề hội tụ yếu tới một không điểm của $A$ khi $\sum_k \lambda_k^2 = \infty$. Với $A = \partial f$ và $f \in \Gamma_0(H)$, điều kiện $\sum_k \lambda_k = \infty$ là đủ. Khi đó $f(x_k) - f(z) \le \lVert x_0 - z \rVert^2 / (2 \sigma_k)$ với mỗi điểm cực tiểu $z$, với $\sigma_k = \lambda_1 + \dots + \lambda_k$ (@thm:mxmn-proximal-point).
- Cho $A$ đơn điệu cực đại với $\operatorname{zer}(A + B) \ne \emptyset$. Nếu $B$ là $\beta$-đồng bức, thì phương pháp tiến-lùi với các bước trong $[\varepsilon, 2 \beta - \varepsilon]$ hội tụ yếu tới một không điểm của $A + B$ (@thm:mxmn-forward-backward). Nếu $B$ đơn điệu cực đại, thì dãy Douglas-Rachford và dãy bóng của nó hội tụ yếu, và giới hạn của dãy bóng là một không điểm của $A + B$ (@thm:mxmn-douglas-rachford).
- Cho $A$ đơn điệu cực đại, $x \in \operatorname{dom} A$ và $M = \lVert A^0 x \rVert$. Có đúng một đường cong Lipschitz $u$ trong $\operatorname{dom} A$ thỏa mãn $u(0) = x$ và $-u'(t) \in A u(t)$ với hầu hết $t$. Ánh xạ $S_t \colon x \mapsto u(t)$ không giãn, và các nghiệm Yosida thỏa mãn $\lVert u_\lambda(t) - u(t) \rVert^2 \le \lambda M^2 t/2$ (@thm:mxmn-flow).
- Cho $f \in \Gamma_0(H)$ có điểm cực tiểu, cho $A = \partial f$, và cho $x$ nằm trong bao đóng của $\operatorname{dom} f$ với khoảng cách $d$ đến tập các điểm cực tiểu. Khi đó $f(S_t x) - \min f \le d^2/(2t)$ với $t > 0$, và $S_t x$ hội tụ yếu tới một điểm cực tiểu (@prop:mxmn-gradient-flow). Hội tụ theo chuẩn có thể không xảy ra, cả với thuật toán điểm gần kề lẫn với dòng gradient (@thm:mxmn-guler, @thm:mxmn-baillon, chỉ phát biểu).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{gra} A$ | đồ thị của toán tử $A$ | @sec:mxmn-monotone |
| $\operatorname{zer} A$ | tập các không điểm của $A$ | @sec:mxmn-monotone |
| $F_A$ | hàm Fitzpatrick của $A$ | @sec:mxmn-monotone |
| $J_{\lambda A}$ | giải thức $(I + \lambda A)^{-1}$ | @sec:mxmn-resolvents |
| $R_{\lambda A}$ | giải thức phản xạ $2 J_{\lambda A} - I$ | @sec:mxmn-resolvents |
| $A_\lambda$ | xấp xỉ Yosida của $A$ | @sec:mxmn-resolvents |
| $A^0 x$ | phần tử có chuẩn nhỏ nhất trong $A x$ | @sec:mxmn-resolvents |
| $M_{\lambda f}$ | bao Moreau của $f$ với tham số $\lambda$ | @sec:mxmn-subdifferential |
| $\operatorname{Fix} T$ | tập các điểm bất động của $T$ | @sec:mxmn-fejer |
| $S_t$ | nửa nhóm của một toán tử đơn điệu cực đại | @sec:mxmn-flow |
