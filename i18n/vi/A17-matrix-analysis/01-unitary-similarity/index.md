---
title: Tính đồng dạng unita và ma trận chuẩn tắc
source: content/A17-matrix-analysis/01-unitary-similarity/index.md
source_hash: "ec38df80"
translator: agent
reviewed_by: ""
---

Hai ma trận của @fig:usim-opening có cùng các trị riêng, 1 và 2, và cả hai đều chéo hóa được. Vậy có một phép đổi cơ sở biến ma trận này thành ma trận kia. Nhưng chúng uốn đường tròn đơn vị thành hai hình elip khác nhau, và không có phép quay hay phép phản xạ nào của mặt phẳng làm cho hai hình elip ấy bằng nhau. Một phép đổi cơ sở giữ nguyên độ dài và góc thấy được nhiều hơn các trị riêng.

::: figure fig:usim-opening {fig=a17-usim-opening width=0.95}
Đường tròn đơn vị (màu xám) và các ảnh của nó (tô màu) qua $D = \operatorname{diag}(1, 2)$ và $A = \begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$. Các đường nét đứt là các đường thẳng riêng. Các bán trục của hai hình elip là các giá trị kỳ dị: $2$ và $1$ ở bên trái, khoảng $2.29$ và $0.87$ ở bên phải. Tổng các bình phương của chúng là $5$ và $6$.
:::

Chương này nghiên cứu các ma trận sai khác một phép đổi cơ sở unita. Chương bắt đầu bằng một bất đẳng thức của Schur, bất đẳng thức đo một ma trận cách tính chuẩn tắc bao xa. Sau đó chương tập hợp các phép kiểm tra tính chuẩn tắc, và hỏi những số nào quyết định tính đồng dạng unita. Nửa sau của chương nghiên cứu miền giá trị số, tức là tập các số $\langle x, Ax \rangle$ với $x$ là vectơ đơn vị. Chương kết thúc bằng một ma trận co xem như một khối góc của một ma trận unita, và bằng bất đẳng thức von Neumann.

## Mục tiêu

Học xong chương này, bạn có thể:

- quyết định hai ma trận có đồng dạng unita hay không, bằng bất đẳng thức Schur và vết của các từ theo $A$ và $A^*$;
- kiểm tra một ma trận có chuẩn tắc hay không theo tám cách tương đương;
- vẽ miền giá trị số của một ma trận từ các đường thẳng tựa của nó, và tìm chính xác miền ấy cho một ma trận $2 \times 2$;
- chứng minh định lý Toeplitz-Hausdorff, và dùng nó để viết mỗi ma trận có vết $0$ thành một hoán tử;
- chặn bán kính số bởi chuẩn, và chứng minh bất đẳng thức lũy thừa;
- dựng một ma trận unita có khối góc là một ma trận co cho trước, và chứng minh bất đẳng thức von Neumann.

## Kiến thức cần có

Từ A1 bạn cần [[singular-value|các giá trị kỳ dị]], [[spectral-norm|chuẩn toán tử]] và [[frobenius-norm|chuẩn Frobenius]]. Từ A2 bạn cần [[schur-form|dạng Schur]] (@thm:spec-schur), các ma trận [[normal-operator|chuẩn tắc]] và định lý phổ phức (@thm:spec-complex), và [[operator-square-root|căn bậc hai dương]] (@thm:spec-square-root). Các ma trận unita (@def:cip-unitary), quá trình Gram-Schmidt (@alg:cip-gram-schmidt) và một vectơ riêng chung của các ma trận giao hoán (@prop:inv-common-eigenvector) cũng đến từ A2. Bạn còn cần phân tích giá trị kỳ dị của một ma trận phức (@cor:spec-svd), công thức $\lVert A \rVert = \sigma_1$ (@prop:man-norm-formulas), trị riêng lớn nhất của một ma trận Hermite xem như một giá trị lớn nhất (@thm:man-courant-fischer), và [[spectral-radius|bán kính phổ]] (@def:man-spectral-radius).
