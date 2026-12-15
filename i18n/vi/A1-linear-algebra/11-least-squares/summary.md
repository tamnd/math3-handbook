---
title: Tóm tắt
source: content/A1-linear-algebra/11-least-squares/summary.md
source_hash: "a8361b02"
translator: agent
reviewed_by: ""
---

- Một hệ $A\mathbf{x} = \mathbf{b}$ có nhiều phương trình hơn ẩn thường không có nghiệm. Một nghiệm bình phương tối thiểu $\hat{\mathbf{x}}$ làm cho độ dài của phần dư $\mathbf{r} = \mathbf{b} - A\mathbf{x}$, và do đó tổng bình phương các sai số, nhỏ nhất có thể.
- $A\hat{\mathbf{x}}$ là hình chiếu trực giao $\mathbf{p}$ của $\mathbf{b}$ lên $C(A)$, và phần dư $\mathbf{b} - \mathbf{p}$ trực giao với $C(A)$. Nghiệm bình phương tối thiểu luôn tồn tại.
- Các nghiệm bình phương tối thiểu chính là các nghiệm của hệ phương trình chuẩn $A^{\mathsf T}A\hat{\mathbf{x}} = A^{\mathsf T}\mathbf{b}$ (@thm:normal-equations).
- $N(A^{\mathsf T}A) = N(A)$ và $\operatorname{rank}(A^{\mathsf T}A) = \operatorname{rank} A$. Nghiệm bình phương tối thiểu là duy nhất khi và chỉ khi các cột của $A$ độc lập tuyến tính, và khi đó $\hat{\mathbf{x}} = (A^{\mathsf T}A)^{-1}A^{\mathsf T}\mathbf{b}$. Trong trường hợp tổng quát, các nghiệm tạo thành $\hat{\mathbf{x}} + N(A)$.
- $\sqrt{\det(A^{\mathsf T}A)}$ là thể tích của hình hộp nhiều chiều căng bởi các cột độc lập tuyến tính của $A$.
- Đường hồi quy đi qua điểm trung bình, với hệ số góc $\sum (t_i - \bar t)(y_i - \bar y) / \sum (t_i - \bar t)^2$. Đa thức, đường tròn và đường cônic được khớp theo cùng cách khi các ẩn xuất hiện một cách tuyến tính.
- Với $A = QR$, nghiệm bình phương tối thiểu là nghiệm của $R\hat{\mathbf{x}} = Q^{\mathsf T}\mathbf{b}$. QR chỉ mất khoảng một nửa số chữ số so với hệ phương trình chuẩn.
- Trên $N$ mẫu cách đều, các hàm $1, \cos jt, \sin jt$ đã lấy mẫu với $j < N/2$ trực giao với nhau. Đa thức lượng giác tốt nhất có các hệ số Fourier rời rạc, mỗi hệ số là một tích vô hướng.
- Một thay đổi $\delta\mathbf{b}$ làm $\hat{\mathbf{x}}$ thay đổi một lượng tương đối không quá $\kappa(A)\lVert \delta\mathbf{b} \rVert / \lVert \mathbf{p} \rVert$, trong đó $\kappa(A)$ là tỉ số giữa mức kéo giãn lớn nhất và mức kéo giãn nhỏ nhất của $A$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\hat{\mathbf{x}}$ | một nghiệm bình phương tối thiểu của $A\mathbf{x} = \mathbf{b}$ | @sec:inconsistent-systems |
| $\mathbf{r}$ | phần dư $\mathbf{b} - A\mathbf{x}$ | @sec:inconsistent-systems |
