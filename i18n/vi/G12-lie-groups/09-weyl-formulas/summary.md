---
title: "Tóm tắt"
source: content/G12-lie-groups/09-weyl-formulas/summary.md
source_hash: "406a62ee"
translator: agent
reviewed_by: ""
---

- Tích phân của một hàm lớp trên $G$ là $\frac{1}{|W|}\int_T fJ \, dt$ (@thm:wint-integration). Với $U(n)$, mật độ của các trị riêng tỉ lệ với $\prod_{j<k} |e^{i\theta_j} - e^{i\theta_k}|^2$ (@cor:wint-eigenvalues).
- Với $G$ nửa đơn, ta có $\mathbb{Z}\Phi \subseteq X^*(T) \subseteq P$ (@prop:wint-lattices).
- Một đặc trưng bất khả quy là $A_{\lambda + \rho}/A_\rho$ (@thm:wint-character-formula).
- Các biểu diễn bất khả quy ứng với các trọng trội trong $X^*(T)$ (@thm:wint-highest-weight).
- Số chiều là một tích trên các nghiệm dương (@cor:wint-dimension).
- Dưới $U(n - 1)$, biểu diễn $V(\lambda)$ tách thành các $V(\mu)$ có $\mu$ xen giữa các thành phần của $\lambda$ (@thm:wint-branching). Số chiều của nó là số các mẫu.
- Các hệ số ma trận của $V(\lambda)$ là các hàm riêng của $-\Omega$ ứng với $c_\lambda$ (@prop:wint-laplacian). $V(\lambda)$ là không gian $\Gamma(\lambda)$ các hàm trên $G$ (@thm:wint-borel-weil).
- Các đặc trưng và các tích tensor được tính bằng các số nguyên (@alg:wint-character, @alg:wint-tensor).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $M_k(n)$ | trung bình của $\lvert\operatorname{tr} g\rvert^{2k}$ trên $U(n)$ | @sec:wint-opening |
| $\rho$ | một nửa tổng của các nghiệm dương | @sec:wint-opening |
| $J$ | hàm trọng số trên $T$ | @sec:wint-integration |
| $P$ | các trọng có giá trị nguyên trên các đối nghiệm | @sec:wint-weights |
| $V_\mu$ | không gian của trọng $\mu$ trong $V$ | @sec:wint-weights |
| $\mu \le \lambda$ | $\lambda - \mu$ là một tổng các nghiệm dương | @sec:wint-weights |
| $A_\nu$ | tổng đan dấu của các $e^{w\nu}$ | @sec:wint-character |
| $V(\lambda)$, $\chi_\lambda$ | biểu diễn bất khả quy có trọng cao nhất $\lambda$, và đặc trưng của nó | @sec:wint-highest-weight |
| $f^\lambda$ | bội của $V(\lambda)$ trong một lũy thừa tensor của $\mathbb{C}^n$ | @sec:wint-unitary |
| $\Omega$, $c_\lambda$ | toán tử Casimir, và trị riêng của nó sau khi đổi dấu | @sec:wint-laplacian |
| $\Gamma(\lambda)$ | các hàm trên $G$ trong định lý Borel và Weil | @sec:wint-laplacian |
