---
title: "Tóm tắt"
source: content/C17-convex-analysis/06-variational-analysis/summary.md
source_hash: "5749db0e"
translator: agent
reviewed_by: ""
---

- Với $f(x) = \lvert x_1 \rvert - \lvert x_2 \rvert$, bao lồi của các giới hạn của gradient tại $0$ là $[-1, 1]^2$, và tập này chứa $0$. Các giới hạn của dưới gradient Fréchet lập thành $[-1, 1] \times \{ -1, 1 \}$, một tập không chứa điểm này (@sec:vrnl-opening).
- Cho $f$ Lipschitz với hằng số $L$ trên một tập mở $U$ của một không gian Banach, và cho $x \in U$. Khi đó $f^\circ(x; \cdot)$ là hàm dưới tuyến tính và $L$-Lipschitz, và $f^\circ$ nửa liên tục trên trên $U \times X$. Tập $\partial_C f(x)$ khác rỗng, lồi và compact yếu-sao trong hình cầu bán kính $L$, và $f^\circ(x; \cdot)$ là hàm tựa của nó. Đồ thị của nó đóng đối với các giới hạn theo chuẩn và yếu-sao, và $0 \in \partial_C f(x)$ tại các điểm cực tiểu và cực đại địa phương. Nó là dưới vi phân lồi khi $f$ lồi trên một tập lồi $U$, và là $\{ f'(x) \}$ khi $f$ khả vi ngặt tại $x$ (@prop:vrnl-clarke-properties).
- Với $f$, $g$ Lipschitz ở gần $x$, $\partial_C (f + g)(x) \subseteq \partial_C f(x) + \partial_C g(x)$ (@prop:vrnl-clarke-sum). Với $f$ Lipschitz trên một tập mở chứa $[x, y]$, có $u \in (x, y)$ và $\xi \in \partial_C f(u)$ thỏa mãn $f(y) - f(x) = \langle y - x, \xi \rangle$ (@thm:vrnl-lebourg). Với $f$ Lipschitz địa phương trên $\mathbb{R}^n$ và một tập có độ đo không $N$, $\partial_C f(x)$ là bao lồi của các giới hạn của $\nabla f(x_k)$ với $x_k \to x$ ở ngoài $N$; ta phát biểu điều này mà không chứng minh (@thm:vrnl-gradient-formula).
- Trong $\mathbb{R}^n$, $\partial_L f(x)$ được lấy từ nón pháp tuyến giới hạn của $\operatorname{epi} f$ (@def:vrnl-limiting-subdifferential). Với $f$ nửa liên tục dưới và $x \in \operatorname{dom} f$, nó là tập các giới hạn của $v_k \in \hat\partial f(x_k)$ với $x_k \to x$ và $f(x_k) \to f(x)$. Khi đó $0 \in \hat\partial f(x)$ tại các điểm cực tiểu địa phương, cả hai tập đều là dưới vi phân lồi khi $f$ lồi, và $\lVert v \rVert \le L$ khi $f$ là $L$-Lipschitz ở gần $x$ (@prop:vrnl-limiting-subgradients).
- Cho $A, B \subseteq \mathbb{R}^n$ đóng, và cho $x \in A \cap B$ là điểm cực trị địa phương (@def:vrnl-locally-extremal). Khi đó có một vectơ đơn vị $v$ với $v \in N_A(x)$ và $-v \in N_B(x)$ (@thm:vrnl-extremal).
- Với $f$ nửa liên tục dưới có $x \in \operatorname{dom} f$ và $g$ Lipschitz ở gần $x$, $\partial_L (f + g)(x) \subseteq \partial_L f(x) + \partial_L g(x)$ (@thm:vrnl-sum-rule). Với $f$ Lipschitz ở gần $x$ trong $\mathbb{R}^n$, $\partial_L f(x)$ khác rỗng và compact, $f^\circ(x; \cdot)$ là hàm tựa của nó, và $\partial_C f(x) = \operatorname{conv} \partial_L f(x)$ (@thm:vrnl-clarke-hull).
- Cho $X$, $Y$ là các không gian Banach và $F \colon X \to Y$ khả vi ngặt tại $\bar x$ với đạo hàm $A$ là toàn ánh lên $Y$. Cho $c$ là một hằng số của định lý ánh xạ mở đối với $A$. Khi đó $F$ chính quy mêtric tại $\bar x$ ứng với $F(\bar x)$ với mọi $\kappa > c$ (@thm:vrnl-lyusternik-graves). Nếu $F(\bar x) = 0$ và $M = F^{-1}(0)$, thì $T_M(\bar x) = \ker A$ (@cor:vrnl-tangent-space). Nếu ngoài ra $f$ khả vi Fréchet tại một điểm cực tiểu địa phương $\bar x$ của $f$ trên $M$, thì có đúng một $y^* \in Y^*$ với $f'(\bar x) = y^* \circ A$ (@thm:vrnl-lagrange).
- Cho $F \colon \mathbb{R}^n \rightrightarrows \mathbb{R}^m$ có đồ thị đóng và $\bar y \in F(\bar x)$. Khi đó $F$ chính quy mêtric tại $\bar x$ ứng với $\bar y$ khi và chỉ khi $0 \in D^* F(\bar x \mid \bar y)(w)$ chỉ xảy ra với $w = 0$. Một hằng số chính quy $\kappa$ cho $\lVert w \rVert \le \kappa \lVert v \rVert$ với $v \in D^* F(\bar x \mid \bar y)(w)$ (@thm:vrnl-mordukhovich). Với các ánh xạ $g$, $h$ thuộc lớp $C^1$ có $g(\bar x) \le 0$ và $h(\bar x) = 0$, ánh xạ $x \mapsto \{ (y, z) : g(x) \le y , \ h(x) = z \}$ chính quy mêtric tại $\bar x$ ứng với $(0, 0)$ khi và chỉ khi điều kiện Mangasarian-Fromovitz đúng tại $\bar x$ (@cor:vrnl-mfcq).
- Cho $f_k \xrightarrow{e} f$ trên $\mathbb{R}^n$ với $f$ chính thường, và cho $f_k(x) \ge \phi(\lVert x \rVert)$ với một hàm $\phi$ không giảm có $\phi(t) \to \infty$. Khi đó $\inf f_k \to \inf f$, giá trị này hữu hạn và đạt được. Các điểm giới hạn của các điểm $\varepsilon_k$-cực tiểu với $\varepsilon_k \downarrow 0$ là các điểm cực tiểu của $f$, và các điểm $\varepsilon_k$-cực tiểu hội tụ khi điểm cực tiểu là duy nhất (@thm:vrnl-minima).
- Với $f_k, f \in \Gamma_0(\mathbb{R}^n)$, $f_k \xrightarrow{e} f$ khi và chỉ khi $M_{\lambda f_k} \to M_{\lambda f}$ từng điểm với mọi $\lambda > 0$ (@thm:vrnl-envelopes), và khi và chỉ khi $f_k^* \xrightarrow{e} f^*$ (@cor:vrnl-wijsman).
- Cho $f$ chính thường và nửa liên tục dưới trên $\mathbb{R}^n$, cho $a, b > 0$, và cho $(x_k)$ bị chặn với $x_0 \in \operatorname{dom} f$ và $f(x_{k+1}) + a \lVert x_{k+1} - x_k \rVert^2 \le f(x_k)$. Giả sử có $w_{k+1} \in \partial_L f(x_{k+1})$ với $\lVert w_{k+1} \rVert \le b \lVert x_{k+1} - x_k \rVert$. Giả sử $f(x_{k_j}) \to f(\tilde x)$ mỗi khi $x_{k_j} \to \tilde x$, và $f$ có tính chất KL tại mỗi điểm giới hạn. Khi đó $\sum_k \lVert x_{k+1} - x_k \rVert < \infty$, và $(x_k)$ hội tụ tới một điểm tới hạn (@thm:vrnl-finite-length).
- Các hàm nửa đại số chính thường nửa liên tục dưới có tính chất KL tại mỗi điểm của $\operatorname{dom} \partial_L f$ với $\varphi(s) = c s^{1 - \theta}$, $\theta \in [0, 1) \cap \mathbb{Q}$; ta phát biểu điều này mà không chứng minh (@thm:vrnl-semialgebraic-kl). Cho $S$ là tập các vectơ có nhiều nhất $s$ thành phần khác không, $h(x) = \frac12 \lVert A x - b \rVert^2$, và $L$ là giá trị riêng lớn nhất của $A^{\mathsf T} A$. Nếu mọi bộ $s$ cột của $A$ độc lập tuyến tính, thì các bước gradient chiếu cho $h$ trên $S$ với $x_0 \in S$ và $0 < \gamma < 1/L$ hội tụ.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f^\circ(x; v)$ | đạo hàm theo hướng suy rộng của $f$ tại $x$ theo hướng $v$ | @sec:vrnl-clarke |
| $\partial_C f(x)$ | dưới vi phân Clarke của $f$ tại $x$ | @sec:vrnl-clarke |
| $\hat N_C(x)$ | nón pháp tuyến Fréchet của $C$ tại $x$ | @sec:vrnl-normals |
| $N_C(x)$ | nón pháp tuyến giới hạn của $C$ tại $x$ | @sec:vrnl-normals |
| $\hat\partial f(x)$ | tập các dưới gradient Fréchet của $f$ tại $x$ | @sec:vrnl-normals |
| $\partial_L f(x)$ | dưới vi phân giới hạn của $f$ tại $x$ | @sec:vrnl-normals |
| $F \colon X \rightrightarrows Y$ | ánh xạ đa trị từ $X$ vào $Y$ | @sec:vrnl-regularity |
| $\operatorname{reg} F(\bar x \mid \bar y)$ | môđun chính quy mêtric | @sec:vrnl-regularity |
| $D^* F(\bar x \mid \bar y)$ | đối đạo hàm của $F$ tại $\bar x$ ứng với $\bar y$ | @sec:vrnl-coderivative |
| $f_k \xrightarrow{e} f$ | hội tụ epi | @sec:vrnl-epi |
