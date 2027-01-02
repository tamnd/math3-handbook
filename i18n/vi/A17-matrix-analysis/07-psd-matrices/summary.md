---
title: Tóm tắt
source: content/A17-matrix-analysis/07-psd-matrices/summary.md
source_hash: "b833395a"
translator: agent
reviewed_by: ""
---

- Các ma trận nửa xác định dương tạo thành một nón lồi đóng trong $H_n$, và $A \preceq B$ nghĩa là $B - A$ nằm trong nón đó. Thứ tự này là thứ tự bộ phận. Nếu $A \preceq B$, thì $X^*AX \preceq X^*BX$ với mọi $X$. Phép bình phương có thể phá vỡ thứ tự, như cặp ma trận của phần mở đầu cho thấy.
- Cho $M$ là ma trận khối Hermite với các khối $A$, $B$, $B^*$ và $C$. Nếu $A \succ 0$, thì $M \succeq 0$ khi và chỉ khi phần bù Schur $C - B^*A^{-1}B$ là nửa xác định dương. Trong trường hợp tổng quát, $M \succeq 0$ khi và chỉ khi $A, C \succeq 0$ và $B = A^{1/2}KC^{1/2}$ với $\lVert K \rVert \le 1$.
- Phép nghịch đảo đảo ngược thứ tự trên các ma trận xác định dương. Các lũy thừa $t^r$ với $0 \le r \le 1$ giữ nguyên thứ tự (Loewner và Heinz), và không có lũy thừa $r > 1$ nào giữ nguyên thứ tự với mọi ma trận $2 \times 2$.
- Tích Schur $A \circ B$ của hai ma trận nửa xác định dương là nửa xác định dương. Cho một chuỗi lũy thừa có các hệ số lớn hơn hoặc bằng $0$ và bán kính hội tụ $\rho$. Khi áp dụng cho từng phần tử, chuỗi này biến một ma trận $A \succeq 0$ với $\max_i a_{ii} < \rho$ thành một ma trận nửa xác định dương. Ngoài ra $\lVert A \circ B \rVert \le (\max_i a_{ii})\lVert B \rVert$ với $A \succeq 0$ và mọi $B$.
- Với một ma trận khối nửa xác định dương, $\det M \le \det A \det C$ (Fischer), và $\det M$ không quá tích của các phần tử đường chéo (Hadamard). Ngoài ra $\det(A \circ B) \ge \det A \cdot b_{11} \cdots b_{nn}$ (Oppenheim), và $\det(A + B)^{1/n} \ge (\det A)^{1/n} + (\det B)^{1/n}$ (Minkowski).
- Các ma trận Gram, ma trận của các giá trị nhỏ nhất và các ma trận Cauchy $[1/(x_i + x_j)]$ với các $x_i > 0$ đôi một khác nhau là nửa xác định dương hoặc xác định dương. Ma trận Hilbert là một ma trận Cauchy.
- Schoenberg: $[e^{-td_{ij}}] \succeq 0$ với mọi $t > 0$ khi và chỉ khi $D$ là xác định âm có điều kiện. Một ma trận thực đối xứng với đường chéo bằng $0$ chứa các bình phương khoảng cách của các điểm trong một không gian Euclid khi và chỉ khi nó là xác định âm có điều kiện.
- Trung bình nhân $A \mathbin{\#} B$ là ma trận Hermite $X$ lớn nhất theo thứ tự Loewner với $\begin{pmatrix} A & X \\ X & B \end{pmatrix} \succeq 0$. Nó đối xứng, đơn điệu, lõm và bất biến qua phép tương đẳng, và $2(A : B) \preceq A \mathbin{\#} B \preceq \tfrac12(A + B)$.
- Một ánh xạ dương bảo toàn đơn vị thỏa mãn bất đẳng thức Kadison $\Psi(A)^2 \preceq \Psi(A^2)$ với $A$ Hermite, và $\Psi(A)^{-1} \preceq \Psi(A^{-1})$ với $A \succ 0$. Một ánh xạ tuyến tính $\Psi : M_n \to M_m$ là dương hoàn toàn khi và chỉ khi ma trận Choi $[\Psi(E_{ij})]$ của nó là nửa xác định dương, và khi và chỉ khi $\Psi(X) = \sum_l V_l^*XV_l$. Phép chuyển vị là dương nhưng không $2$-dương.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A \succeq 0$, $A \succ 0$ | $A$ là nửa xác định dương, hoặc xác định dương | @sec:psdm-opening |
| $A[S]$ | ma trận con chính của $A$ với các hàng và các cột trong $S$ | @sec:psdm-opening |
| $A^r$ | lũy thừa $\sum_i \lambda_i^ru_iu_i^*$ với $A \succeq 0$ và $r \ge 0$, trong đó $A^0 = I$, và với $A \succ 0$ và mọi số thực $r$ | @sec:psdm-opening |
| $E(M)$ | ảnh $\{M^{1/2}u : \lvert u \rvert \le 1\}$ của hình cầu đơn vị, với $M \succeq 0$ | @sec:psdm-order |
| $A \circ B$ | tích Schur $[a_{ij}b_{ij}]$ | @sec:psdm-schur-product |
| $A^{\circ k}$ | tích Schur của $k$ thừa số $A$, với $A^{\circ 0} = J$ | @sec:psdm-schur-product |
| $J$ | ma trận có mọi phần tử bằng $1$ | @sec:psdm-schur-product |
| $D_v$ | ma trận đường chéo với đường chéo $v$ | @sec:psdm-schur-product |
| $A \mathbin{\#} B$ | trung bình nhân $A^{1/2}(A^{-1/2}BA^{-1/2})^{1/2}A^{1/2}$ của hai ma trận xác định dương | @sec:psdm-means |
| $A : B$ | tổng song song $(A^{-1} + B^{-1})^{-1}$ | @sec:psdm-means |
| $E_{ij}$ | ma trận có phần tử $1$ ở vị trí $(i, j)$ và các số 0 ở mọi chỗ khác | @sec:psdm-maps |
| $C_\Psi$ | ma trận Choi $[\Psi(E_{ij})]$ của một ánh xạ tuyến tính $\Psi$ | @sec:psdm-maps |
