---
title: "Ghi chú"
source: content/D6-algebraic-combinatorics/02-ring-of-symmetric-functions/notes.md
source_hash: "b9fd565e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các đẳng thức của @thm:symf-newton mang tên Isaac Newton. A. Girard đã phát biểu các trường hợp đầu tiên vào năm 1629 [@girard1629]. Newton cho các quy tắc này trong các bài giảng về đại số của ông, được in năm 1707 với tên Arithmetica universalis [@newton1707]. Năm 1841, C. G. J. Jacobi nghiên cứu các hàm thay phiên, tức là các hàm đổi dấu khi ta đổi chỗ hai biến bất kỳ, và các thương của chúng cho tích các hiệu [@jacobi1841b]. Chương 4 tiếp tục với các thương này. D. E. Littlewood dùng phép plethysm trong công trình năm 1944 của ông về lý thuyết bất biến [@littlewood1944], với ký hiệu $\{\lambda\} \otimes \{\mu\}$.

## Đi tiếp từ đây

Chương 3 đặt một tích trong lên $\Lambda$, trong đó các $p_\lambda$ trực giao, với $\langle p_\lambda, p_\lambda \rangle = z_\lambda$. Chương 4 định nghĩa các hàm Schur, cơ sở trực chuẩn đối với tích này. Chương đó dùng phép đặc biệt hóa mũ để đếm các bảng Young. Các Chương 8 và 10 đọc phép plethysm như một phép dựng trên các biểu diễn.

## Sách khác

[@macdonald1995, Chapter I] là tài liệu tham khảo chuẩn, với nhiều bài tập. Sách này cũng xét phép plethysm. [@stanley1999, Chapter 7] bắt đầu từ cùng bốn cơ sở và có một mục về các phép đặc biệt hóa. [@sagan2001, Chapter 4] là một trình bày ngắn hơn cho người đọc đến từ nhóm đối xứng. Mathlib có các đa thức đối xứng theo hữu hạn biến dưới tên `MvPolynomial.symmetricSubalgebra`, cùng với `MvPolynomial.esymm`, `MvPolynomial.hsymm`, `MvPolynomial.psum` và `MvPolynomial.msymm` [@mathlib2026]. Mathlib có định lý cơ bản dưới tên `MvPolynomial.esymmAlgEquiv`. Mathlib không có vành $\Lambda$ theo vô hạn biến.
