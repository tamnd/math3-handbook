---
title: Tóm tắt
source: content/A2-advanced-linear-algebra/09-spectral/summary.md
source_hash: "1d9678eb"
translator: agent
reviewed_by: ""
---

- Schur: mọi ma trận vuông phức đều có dạng $A = QTQ^*$ với $Q$ unita và $T$ tam giác trên, và $\lVert A \rVert_F^2 = \sum |\lambda_j|^2 + \sum_{j < k} |t_{jk}|^2$.
- Một toán tử là chuẩn tắc khi $T^*T = TT^*$. Điều này xảy ra đúng khi $\lVert Tv \rVert = \lVert T^*v \rVert$ với mọi $v$, và đúng khi hai phần $A$ và $B$ của $T = A + iB$ giao hoán.
- Định lý phổ phức: một toán tử có một cơ sở trực chuẩn gồm các vectơ riêng đúng khi nó chuẩn tắc. Khi đó $T = \lambda_1P_1 + \dots + \lambda_mP_m$ với các phép chiếu trực giao $P_j$.
- Miền giá trị số của một toán tử chuẩn tắc là đa giác lồi có các đỉnh là các trị riêng.
- Một toán tử chuẩn tắc thực có một cơ sở trực chuẩn trong đó ma trận của nó có các số thực và các khối $\begin{pmatrix} a & -b \\ b & a \end{pmatrix}$ trên đường chéo.
- Một họ các toán tử chuẩn tắc giao hoán có chung một cơ sở trực chuẩn gồm các vectơ riêng. Một ma trận chuẩn tắc có thể được chéo hóa qua ma trận Hermite $A + cB$ và phương pháp Jacobi.
- Một toán tử là dương khi nó tự liên hợp và $\langle v, Tv \rangle \ge 0$. Điều này xảy ra đúng khi các trị riêng của nó không nhỏ hơn 0, và đúng khi $T = R^*R$. Một toán tử dương có đúng một căn bậc hai dương $\sqrt T$.
- Phân tích cực: $T = U\sqrt{T^*T}$ với $U$ unita. Nhân tử dương là duy nhất, và $U$ là duy nhất khi $T$ khả nghịch.
- Phân tích giá trị kỳ dị của một toán tử: $Tv = \sum_k \sigma_k\langle e_k, v \rangle f_k$ với các cơ sở trực chuẩn $e_k$ và $f_k$ và các giá trị kỳ dị $\sigma_k$.
- Phương pháp Newton $X \leftarrow \frac12(X + X^{-*})$ hội tụ tới nhân tử cực unita, và gần cuối số chữ số đúng tăng gần gấp đôi sau mỗi bước.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\sqrt{T}$ | căn bậc hai dương của một toán tử dương | @sec:spec-positive |
| $\lVert A \rVert_F$ | chuẩn Frobenius của một ma trận | @sec:spec-schur |
