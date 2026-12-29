---
title: "Tóm tắt"
source: content/C17-convex-analysis/02-convex-functions-conjugates/summary.md
source_hash: "d9ed8444"
translator: agent
reviewed_by: ""
---

- Trên $\ell^2$, hàm $\sum n x_n^2$ không liên tục tại bất kỳ điểm nào mà ở đó nó hữu hạn, nhưng hàm liên hợp của nó là một dạng toàn phương bị chặn (@sec:lcvf-opening).
- Trên một không gian lồi địa phương $X$, mỗi $f \in \Gamma_0(X)$ là supremum của các cận dưới afin liên tục của nó (@thm:lcvf-affine).
- Trên một không gian Banach, mỗi $f \in \Gamma_0(X)$ liên tục trên $\operatorname{core} \operatorname{dom} f$ (@thm:lcvf-core).
- Với một cặp đối ngẫu $(X, Y)$, $f = f^{**}$ khi và chỉ khi $f \in \Gamma_0(X)$ hoặc $f$ là một trong hai hằng $\pm \infty$ (@thm:lcvf-fenchel-moreau).
- Phép lấy liên hợp biến tích chập infimum của các hàm chính thường thành phép cộng (@thm:lcvf-inf-conv-conjugate).
- Với $f \in \Gamma_0(X)$, hàm lùi xa là hàm tựa của $\operatorname{dom} f^*$ (@thm:lcvf-recession).
- Trên một không gian định chuẩn, $f \in \Gamma_0(X)$ có các tập mức dưới bị chặn khi và chỉ khi $0 \in \operatorname{core} \operatorname{dom} f^*$ (@thm:lcvf-coercive). Trên một không gian Banach phản xạ, một $f$ như vậy có một điểm cực tiểu (@cor:lcvf-minimizer).
- Trên một không gian Hilbert thực $H$, $f \in \Gamma_0(H)$ là $\mu$-lồi mạnh khi và chỉ khi $f^*$ nhận giá trị thực và khả vi Fréchet với gradient $\frac{1}{\mu}$-Lipschitz (@thm:lcvf-strong-smooth).
- Trên một không gian độ đo hữu hạn, cho hàm dưới dấu tích phân $\varphi$ là một hàm của $\Gamma_0(\mathbb{R}^m)$, hoặc hữu hạn và lồi theo $\xi$ và khả tích theo $\omega$. Khi đó với cặp $(L^p, L^q)$, $1 \le p < \infty$, hàm liên hợp của $I_\varphi$ là $I_{\varphi^*}$ (@thm:lcvf-integral-conjugate).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Gamma_0(X)$ | các hàm lồi chính thường nửa liên tục dưới trên $X$ | @sec:lcvf-lsc |
| $\operatorname{cl} f$ | bao đóng của $f$ | @sec:lcvf-lsc |
| $f^*$, $f^{**}$ | hàm liên hợp và song liên hợp của $f$ | @sec:lcvf-conjugate |
| $\overline{\operatorname{co}} f$ | bao lồi đóng của $f$ | @sec:lcvf-conjugate |
| $f \mathbin{\square} g$ | tích chập infimum của $f$ và $g$ | @sec:lcvf-infimal-convolution |
| $\operatorname{epi}_s f$ | trên đồ thị ngặt của $f$ | @sec:lcvf-infimal-convolution |
| $f_\infty$ | hàm lùi xa của $f$ | @sec:lcvf-recession |
| $I_\varphi$ | phiếm hàm tích phân của một hàm dưới dấu tích phân $\varphi$ | @sec:lcvf-integral |
