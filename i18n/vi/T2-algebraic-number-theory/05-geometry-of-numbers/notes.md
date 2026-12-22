---
title: "Ghi chú"
source: content/T2-algebraic-number-theory/05-geometry-of-numbers/notes.md
source_hash: "0d47de44"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lagrange và Gauss nghiên cứu giá trị nhỏ nhất của một dạng toàn phương tại các số nguyên. Năm 1831, Gauss viết bài điểm một cuốn sách của Seeber về các dạng ba biến. Ông chứng minh bằng một đẳng thức đại số rằng tích ba hệ số trên đường chéo của một dạng rút gọn nhiều nhất là hai lần định thức. Điều này cho chặn tốt nhất với các dàn trong không gian, kết quả tương tự của @exr:geon-dense. Ông cũng cho các dạng một ý nghĩa hình học, như các điểm cách đều nhau trong không gian [@gauss1831a].

Hermite tìm được các chặn cho các dạng có số biến bất kỳ. Trong một lá thư năm 1857, ông dùng chúng để chứng tỏ rằng các phương trình có bậc và biệt thức cho trước chỉ dẫn tới hữu hạn số vô tỉ [@hermite1857]. Các phương trình của ông có hệ số trong $\mathbb{Z}[i]$. Định lý của @sec:geon-hermite mang tên ông.

Minkowski thay các dạng bằng các thể tích. Năm 1891, ông đặt các vật bằng nhau quanh các điểm của một dàn, như trong @sec:geon-opening, và chứng minh rằng biệt thức của mọi trường $K \neq \mathbb{Q}$ có một ước nguyên tố. Ông ghi nhận rằng Kronecker đã phát biểu điều này, và rằng chưa có chứng minh nào được công bố [@minkowski1891]. Cuốn sách *Geometrie der Zahlen* của ông chứa định lý về các vật lồi, định lý về các dạng tuyến tính và ứng dụng cho biệt thức [@minkowski1896]. Trong lời nói đầu, ông nói rằng chứng minh cho hình ellipsoid chỉ dùng việc mặt của nó không lõm ở đâu cả và có một tâm.

Blichfeldt tìm ra bổ đề mà ngày nay là bước đầu tiên thông thường [@blichfeldt1914]. Ông phát biểu nó cho số các điểm của dàn mà một miền phủ được sau một phép tịnh tiến thích hợp.

## Đi tiếp từ đây

Chương 6 kết hợp @thm:geon-small-element với nhóm lớp. Khi đó mỗi lớp chứa một iđêan có chuẩn nhiều nhất là $M_K$, nên nhóm lớp là hữu hạn. Chương 7 dùng các hộp có thể tích cố định và dài theo một hướng, như trong @sec:geon-hermite, để tìm các phần tử khả nghịch. Chương 10 gặp lại đối thể tích $2^{-r_2}\sqrt{\lvert d_K \rvert}$ trong thặng dư của hàm zeta của $K$, vì nó đếm các điểm của dàn trong một vật lớn, như trong @exr:geon-circle.

Trong Mathlib [@mathlib2026], một dàn là một nhóm con rời rạc sinh ra cả không gian, với lớp `IsZLattice`. @lem:geon-blichfeldt là `MeasureTheory.exists_pair_mem_lattice_not_disjoint_vadd`, và @thm:geon-minkowski là `MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure`. Cả hai dùng độ đo Lebesgue. Với các trường số, có `NumberField.mixedEmbedding.covolume_integerLattice` và `NumberField.mixedEmbedding.covolume_idealLattice` cho hai phần của @thm:geon-covolume, và `NumberField.exists_ne_zero_mem_ideal_of_norm_le_mul_sqrt_discr` cho @thm:geon-small-element. Các tên `NumberField.abs_discr_gt_two` và `NumberField.finite_of_discr_bdd` ứng với hai định lý về biệt thức. Định lý thứ nhất nói rằng $\lvert d_K \rvert > 2$ với $K \neq \mathbb{Q}$, điều cũng suy ra từ @eq:geon-lower.

## Sách khác

[@stewarttall2015] là một giáo trình bậc đại học đi từ các số đại số tới nhóm lớp, và áp dụng nó vào định lý lớn Fermat. [@marcus2018, Chapter 5] đi từ dàn của một vành số tới nhóm lớp và các phần tử khả nghịch. [@neukirch1999, Chapter I] dùng cách chuẩn hóa khác của thể tích (@pit:geon-normalization).
