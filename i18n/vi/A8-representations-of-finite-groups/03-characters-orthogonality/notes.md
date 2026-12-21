---
title: "Ghi chú"
source: content/A8-representations-of-finite-groups/03-characters-orthogonality/notes.md
source_hash: "bf27d07d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các đặc trưng ra đời từ định thức nhóm của Dedekind, chủ đề của các lá thư ông gửi Frobenius năm 1896 [@hawkins1971] và của @exr:chor-group-determinant. Cũng trong năm đó, Frobenius định nghĩa các đặc trưng của một nhóm hữu hạn qua các hằng số $a_{CDE}$ của các tích của các tổng lớp, như trong @prop:chor-class-sums, và ông chứng minh các hệ thức trực giao [@frobenius1896b]. Mãi về sau ông mới xem các đặc trưng là vết của các ma trận. Năm 1893, Molien đã phát hiện rằng một đại số nửa đơn trên $\mathbb{C}$ là một tích của các đại số ma trận [@molien1893]. Áp dụng cho $\mathbb{C}[G]$, điều này cho phép đếm của @thm:chor-basis. Năm 1905, Schur đưa ra chứng minh của @thm:chor-orthogonality bằng phép lấy trung bình và bổ đề của ông [@schur1905]. Lần xuất bản thứ hai năm 1911 của cuốn sách của Burnside [@burnside1911] đã biến các đặc trưng thành một công cụ cho các nhóm hữu hạn.

## Đi tiếp từ đây

Chương 4 dựng bảng đặc trưng của các nhóm nhỏ từ các kết quả của chương này, và hoàn thành bảng của $A_5$ nhờ @prop:chor-virtual-irreducible. Chương 5 cảm sinh các đặc trưng từ các nhóm con và chứng minh luật thuận nghịch Frobenius, với tích trong của @def:chor-inner-product. Chương 7 chứng minh rằng các giá trị $\omega_\chi(z_C)$ của @def:chor-central-character là các số nguyên đại số, và suy ra rằng $\chi(1)$ chia hết $|G|$. Chương 11 cho thấy lý thuyết không còn đúng đến mức nào khi đặc số chia hết $|G|$.

Trong Mathlib [@mathlib2026], đặc trưng của một biểu diễn là `Representation.character`, và với phạm trù các biểu diễn hữu hạn chiều, nó là `FDRep.character`. @prop:chor-basic là `Representation.char_one`, `Representation.char_conj` và `Representation.char_mul_comm`. @prop:chor-constructions là `Representation.char_tensor`, `Representation.char_dual` và `Representation.char_linHom`. @thm:chor-orthogonality là `Representation.char_orthonormal` và `FDRep.char_orthonormal`. @prop:chor-hom-dim là `Representation.card_inv_mul_sum_char_mul_char_eq_finrank`, với `FDRep.finrank_hom_simple_simple` cho trường hợp bất khả quy, và công thức cho $\dim V^G$ là `FDRep.average_char_eq_finrank_invariants`. @thm:chor-irreducibility là `FDRep.simple_iff_char_is_norm_one`. @thm:chor-basis, @thm:chor-central-idempotents và @thm:chor-fourier-inversion chưa có trong Mathlib ở dạng này.

## Sách khác

[@serre1977, Chapter 2] chứng minh các hệ thức trực giao, định lý cơ sở và sự phân tích của biểu diễn chính quy một cách ngắn gọn và rõ ràng, và Mục 2.6 có các phép chiếu lên các thành phần đẳng hình. [@fultonharris1991, Lecture 2] phát triển các đặc trưng với nhiều ví dụ, trong đó có $S_4$ cùng bình phương đối xứng và bình phương ngoài. [@jamesliebeck2001, Chapters 13 to 16] trình bày chậm rãi các đặc trưng, các tích trong và đặc trưng chính quy, với nhiều phép tính được làm chi tiết. [@isaacs1976, Chapter 2] xây dựng lý thuyết trên $\mathbb{C}$ từ đại số nhóm, với các tổng lớp và các phần tử lũy đẳng tâm.
