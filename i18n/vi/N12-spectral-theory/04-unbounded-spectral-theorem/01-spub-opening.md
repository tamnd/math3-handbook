---
title: "Toán tử Laplace trên đường thẳng"
source: content/N12-spectral-theory/04-unbounded-spectral-theorem/01-spub-opening.md
source_hash: "2e7dcc2e"
translator: agent
reviewed_by: ""
---

Cho $A = -\frac{d^2}{dx^2}$ trên $H^2(\mathbb{R})$. Theo @prop:fpde-laplacian-multiplier, biến đổi của $-u''$ là $4\pi^2 \xi^2 \hat u$, và phép chứng minh của @prop:sadj-laplacian cho thấy
$$ A = \mathcal{F}^{-1} M_{4\pi^2 \xi^2} \mathcal{F} , $$ {#eq:spub-laplacian-line}
với $M_{4\pi^2 \xi^2}$ trên miền xác định tối đại của nó trong $L^2(\mathbb{R})$. Vậy $A$ tự liên hợp với phổ $[0, \infty)$, miền giá trị cốt yếu của $4\pi^2 \xi^2$ (@thm:ubd-multiplication-spectrum). Nó không có trị riêng, vì mỗi tập mức của $4\pi^2 \xi^2$ có nhiều nhất hai điểm. Nó không bị chặn: với $u_a(x) = e^{-\pi a^2 x^2}$, $\lVert A u_a \rVert / \lVert u_a \rVert$ tăng như $a^2$.

@eq:spub-laplacian-line gợi ý định lý phổ phải nói gì. Với một tập Borel $\Omega \subseteq \mathbb{R}$, nhân tử $\chi_\Omega(4\pi^2 \xi^2)$ là một phép chiếu trực giao, và
$$ E(\Omega) = \mathcal{F}^{-1} M_{\chi_\Omega(4\pi^2 \xi^2)} \mathcal{F} $$ {#eq:spub-laplacian-projections}
là một độ đo giá trị phép chiếu trên $\mathbb{R}$ theo nghĩa của @def:spbd-pvm (@fig:spub-opening). Theo định lý Plancherel (@thm:plch-plancherel), các độ đo phổ của nó là $\mu_u(\Omega) = \lVert E(\Omega) u \rVert^2 = \int_{\{ 4\pi^2 \xi^2 \in \Omega \}} |\hat u(\xi)|^2 \, d\xi$, các độ đo hữu hạn trên $[0, \infty)$ với $\int \lambda^2 \, d\mu_u = \int (4\pi^2 \xi^2)^2 |\hat u(\xi)|^2 \, d\xi$. Tích phân này hữu hạn đúng khi $\xi^2 \hat u \in L^2$, tức là khi $u \in H^2(\mathbb{R}) = D(A)$. Vậy ta đọc được $D(A)$ từ các độ đo phổ, và $E$ có giá không bị chặn.

Với một hàm Borel bị chặn $f$ trên $[0, \infty)$, ta đặt $f(A) = \mathcal{F}^{-1} M_{f(4\pi^2 \xi^2)} \mathcal{F}$. Với $f(\lambda) = e^{-t\lambda}$, đây là nhân tử nhiệt $e^{-4\pi^2 t \xi^2}$ (@thm:fpde-heat), nên $e^{-tA} u$ là tích chập của $u$ với nhân nhiệt của @def:fpde-heat-kernel. Với $f(\lambda) = e^{-it\lambda}$, đó là nhân tử $e^{-4\pi^2 i t \xi^2}$ giải phương trình Schrödinger (@thm:fpde-schrodinger).

Còn lại hai câu hỏi. Có phải mọi toán tử tự liên hợp đều có một độ đo giá trị phép chiếu như trong @eq:spub-laplacian-projections, khi không có sẵn một phép biến đổi Fourier? Và $f(A)$ cùng miền xác định của nó được định nghĩa thế nào với một $f$ không bị chặn, như $f(\lambda) = \lambda$? @sec:spub-integrals trả lời câu hỏi thứ hai và @sec:spub-theorem trả lời câu hỏi thứ nhất.

::: check chk:spub-opening
1. Tìm $\lVert A u_a \rVert^2 / \lVert u_a \rVert^2$ với $u_a(x) = e^{-\pi a^2 x^2}$, dùng $\hat u_a(\xi) = a^{-1} e^{-\pi \xi^2 / a^2}$.
2. Mô tả ảnh của $E([0, 4\pi^2])$ bằng biến đổi của các phần tử của nó. $e^{-\pi x^2}$ có nằm trong ảnh này không?
:::
