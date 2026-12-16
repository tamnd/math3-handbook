---
title: "Thuật toán Strassen"
source: content/D12-algorithms/03-divide-conquer/09-dac-strassen.md
source_hash: "0d046fc2"
translator: agent
reviewed_by: ""
---

## Liên kết: thuật toán Strassen {#sec:dac-link-strassen link=A1}

Mục này nối chương với A1, và phần còn lại của cuốn sách không phụ thuộc vào nó. [[matrix-product|Tích]] $C = AB$ của hai ma trận $n \times n$ (@def:matrix-product) có các phần tử $c_{ij} = \sum_k a_{ik} b_{kj}$, và phương pháp thông thường (@alg:matrix-product) thực hiện $n^3$ phép nhân. Cho $n$ chẵn, và cắt mỗi ma trận thành bốn khối có kích thước $n/2$:
$$
\begin{pmatrix} C_{11} & C_{12} \\ C_{21} & C_{22} \end{pmatrix} = \begin{pmatrix} A_{11} & A_{12} \\ A_{21} & A_{22} \end{pmatrix} \begin{pmatrix} B_{11} & B_{12} \\ B_{21} & B_{22} \end{pmatrix} .
$$
Các khối nhân với nhau như các số, với $C_{11} = A_{11} B_{11} + A_{12} B_{21}$, v.v., nhưng theo đúng thứ tự của các thừa số. Đây là tám tích của các khối, và $T(n) = 8T(n/2) + \Theta(n^2)$ lại cho $\Theta(n^3)$. Năm 1969, V. Strassen đã tìm ra bảy tích [@strassen1969]:
$$
\begin{aligned} M_1 &= (A_{11} + A_{22})(B_{11} + B_{22}) , & M_2 &= (A_{21} + A_{22}) B_{11} , \\ M_3 &= A_{11} (B_{12} - B_{22}) , & M_4 &= A_{22} (B_{21} - B_{11}) , \\ M_5 &= (A_{11} + A_{12}) B_{22} , & M_6 &= (A_{21} - A_{11})(B_{11} + B_{12}) , \\ M_7 &= (A_{12} - A_{22})(B_{21} + B_{22}) . \end{aligned}
$$
Khi đó
$$
C_{11} = M_1 + M_4 - M_5 + M_7 , \quad C_{12} = M_3 + M_5 , \quad C_{21} = M_2 + M_4 , \quad C_{22} = M_1 - M_2 + M_3 + M_6 .
$$
Để kiểm tra $C_{11}$, hãy khai triển bốn tích. Các số hạng $A_{11} B_{22}$, $A_{22} B_{11}$, $A_{22} B_{22}$, $A_{12} B_{22}$ và $A_{22} B_{21}$ triệt tiêu, và còn lại $A_{11} B_{11} + A_{12} B_{21}$. Ba khối còn lại được kiểm tra theo cùng cách, và không bước nào đổi chỗ hai thừa số của một tích. Vậy các công thức đúng với các khối, và bảy tích có thể được tính bằng các lời gọi. Phương pháp thực hiện 18 phép cộng và phép trừ các khối, nên
$$
T(n) = 7T(n/2) + \Theta(n^2) ,
$$
và $T(n) = \Theta(n^{\log_2 7})$ theo @thm:master-theorem, với $\log_2 7 \approx 2.807$. Với $n$ không phải là lũy thừa của 2, hãy thêm các số không vào các ma trận. Cũng như với phương pháp Karatsuba, phương pháp thông thường nhanh hơn dưới một kích thước nào đó, và các chương trình chuyển sang nó ở đó [@cormen2022, Chapter 4].
