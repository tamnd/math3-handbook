---
title: Tóm tắt
source: content/A1-linear-algebra/10-orthogonality/summary.md
source_hash: "9139f6e9"
translator: agent
reviewed_by: ""
---

- Một tích trong có tính đối xứng, tuyến tính ở từng vị trí và dương. Tích vô hướng, các tích có trọng số và tích phân $\int f g$ là các tích trong. Mỗi tích trong cho độ dài, khoảng cách và góc, và bất đẳng thức Cauchy-Schwarz cùng bất đẳng thức tam giác đúng với nó.
- Tính trực giao phụ thuộc vào tích trong. Một tập trực giao gồm các vectơ khác không thì độc lập tuyến tính (@thm:orthogonal-independent).
- Trong một cơ sở trực chuẩn, tọa độ của $\mathbf{v}$ là các tích trong $\langle \mathbf{v}, \mathbf{q}_i \rangle$, và độ dài cùng tích trong được tính từ tọa độ bằng tích vô hướng. Một ma trận $Q$ có các cột trực chuẩn khi và chỉ khi $Q^{\mathsf T}Q = I$.
- Phần bù trực giao $W^{\perp}$ là một không gian con. Với một ma trận, $N(A) = C(A^{\mathsf T})^{\perp}$ và $N(A^{\mathsf T}) = C(A)^{\perp}$. Trong một không gian hữu hạn chiều, $V = W \oplus W^{\perp}$, $\dim W + \dim W^{\perp} = \dim V$ và $(W^{\perp})^{\perp} = W$.
- Hình chiếu trực giao $\mathbf{p}$ của $\mathbf{b}$ lên $W$ thuộc $W$, và $\mathbf{b} - \mathbf{p}$ thuộc $W^{\perp}$. Nó bằng $\sum \langle \mathbf{b}, \mathbf{q}_i \rangle \mathbf{q}_i$ với một cơ sở trực chuẩn của $W$, và bằng $A\hat{\mathbf{x}}$ với $A^{\mathsf T}A\hat{\mathbf{x}} = A^{\mathsf T}\mathbf{b}$ khi $W = C(A)$.
- Hình chiếu là điểm của $W$ gần $\mathbf{b}$ nhất (@thm:best-approximation). Ma trận chiếu $P = A(A^{\mathsf T}A)^{-1}A^{\mathsf T}$ thỏa mãn $P^2 = P = P^{\mathsf T}$.
- Quá trình Gram-Schmidt biến các vectơ độc lập tuyến tính thành các vectơ trực chuẩn có cùng các bao tuyến tính, mỗi lần một vectơ. Do đó mọi không gian tích trong hữu hạn chiều đều có một cơ sở trực chuẩn.
- Một ma trận có các cột độc lập tuyến tính viết được thành $A = QR$ theo đúng một cách, với các cột của $Q$ trực chuẩn và $R$ tam giác trên có đường chéo dương.
- Một ma trận trực giao giữ nguyên độ dài, tích trong và góc, có $Q^{-1} = Q^{\mathsf T}$ và $\det Q = \pm 1$. Trong mặt phẳng, nó là một phép quay hoặc một phép đối xứng.
- Một phép phản xạ Householder $I - 2\mathbf{v}\mathbf{v}^{\mathsf T}/\mathbf{v}^{\mathsf T}\mathbf{v}$ đưa $\mathbf{x}$ tới $\mp\lVert \mathbf{x} \rVert\mathbf{e}_1$. Một dãy các phép phản xạ như vậy cho $A = QR$ với $Q$ trực giao tới các chữ số cuối, trong khi Gram-Schmidt mất tính trực giao khi các cột của $A$ gần phụ thuộc tuyến tính.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\langle \mathbf{u}, \mathbf{v} \rangle$ | tích trong của $\mathbf{u}$ và $\mathbf{v}$ | @sec:inner-products |
| $W^{\perp}$ | phần bù trực giao của không gian con $W$ | @sec:complements |
| $P$ | ma trận chiếu lên một không gian con | @sec:projections |
| $Q$ | một ma trận có các cột trực chuẩn | @sec:gram-schmidt |
| $R$ | thừa số tam giác trên trong $A = QR$ | @sec:gram-schmidt |
| $H$ | một phép phản xạ Householder | @sec:householder |
