---
title: Tóm tắt
source: content/A2-advanced-linear-algebra/13-matrix-analysis/summary.md
source_hash: "6deb7c7d"
translator: agent
reviewed_by: ""
---

- Một chuẩn trên $F^n$ cho chuẩn toán tử $\lVert A \rVert = \max_{\lVert x \rVert = 1} \lVert Ax \rVert$ (@def:man-operator-norm), là một chuẩn nhân tính dưới (@prop:man-operator-norm-rules). Chuẩn 1 và chuẩn max là tổng cột và tổng hàng lớn nhất, và chuẩn 2 là $\sigma_1$ (@prop:man-norm-formulas).
- Bán kính phổ $\rho(A)$ là độ lớn lớn nhất của một trị riêng (@def:man-spectral-radius). Nó không vượt quá mọi chuẩn toán tử (@prop:man-rho-norm), và có một chuẩn đến gần nó trong phạm vi $\varepsilon$ (@lem:man-norm-near-rho).
- Công thức Gelfand $\rho(A) = \lim \lVert A^k \rVert^{1/k}$ (@thm:man-gelfand) cho thấy $A^k \to 0$ khi và chỉ khi $\rho(A) < 1$. Khi đó $I - A$ khả nghịch với nghịch đảo là chuỗi Neumann (@prop:man-neumann).
- Nếu $\kappa(A) \lVert E \rVert / \lVert A \rVert < 1$, một thay đổi của dữ liệu với các lượng tương đối $\lVert E \rVert / \lVert A \rVert$ và $\lVert e \rVert / \lVert b \rVert$ làm nghiệm thay đổi không quá khoảng $\kappa(A)$ lần tổng của chúng (@thm:man-perturbation).
- Một $y$ tính được giải đúng một hệ mà $A$ thay đổi một lượng có cỡ $\lVert r \rVert_2 / \lVert y \rVert_2$ (@prop:man-backward-error), và sai số tương đối không quá $\kappa(A) \lVert r \rVert / \lVert b \rVert$ (@eq:man-residual-bound).
- Các trị riêng nằm trong hợp của các đĩa Gershgorin, và một nhóm $k$ đĩa tách rời khỏi các đĩa khác chứa $k$ trị riêng (@thm:man-gershgorin). Một ma trận trội đường chéo ngặt là khả nghịch (@cor:man-diagonally-dominant).
- Với $A = V \Lambda V^{-1}$, các trị riêng của $A + E$ nằm trong phạm vi $\kappa(V) \lVert E \rVert$ quanh các trị riêng của $A$ (@prop:man-bauer-fike). Một ma trận chuẩn tắc có $\kappa_2(V) = 1$.
- Với một ma trận Hermite, $\lambda_k$ là một max-min của thương Rayleigh (@thm:man-courant-fischer). Vậy mỗi trị riêng di chuyển không quá $\lVert E \rVert_2$ (@cor:man-weyl), và các trị riêng của một ma trận con chính xen kẽ với các trị riêng của $A$ (@cor:man-interlacing).
- Một ma trận không âm bất khả quy có một trị riêng đơn $r = \rho(A) > 0$, nghiệm Perron, với một vectơ riêng dương, và với một ma trận nguyên thủy, mọi trị riêng khác có độ lớn nhỏ hơn (@thm:man-perron-frobenius). Các chặn Collatz và Wielandt đặt $r$ giữa tổng hàng nhỏ nhất và tổng hàng lớn nhất (@cor:man-collatz-wielandt).
- Một xích Markov nguyên thủy tiến tới trạng thái dừng của nó như $\gamma^k$, trong đó $\gamma$ là độ lớn lớn thứ hai của một trị riêng (@thm:man-markov-rate).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lVert x \rVert_{p}$ | một chuẩn của một vectơ của $F^n$ hoặc chuẩn toán tử của một ma trận, gọi theo chỉ số dưới của nó, $1$, $2$ hoặc $\infty$ | @sec:man-norms |
| $\rho(A)$ | bán kính phổ của một ma trận vuông, độ lớn lớn nhất của các trị riêng của nó | @sec:man-spectral-radius |
