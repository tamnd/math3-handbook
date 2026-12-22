---
title: "Ghi chú"
source: content/A9-lie-algebras/01-lie-algebras/notes.md
source_hash: "83b7d73d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Sophus Lie nghiên cứu các nhóm biến đổi liên tục từ những năm 1870 trở đi. Ông tìm ra rằng các phép biến đổi vô cùng bé của chúng đóng với một móc. Ông trình bày lý thuyết trong ba tập cùng Friedrich Engel, và tập đầu tiên ra đời năm 1888 [@lie1888]. Wilhelm Killing lấy đại số của các phép biến đổi vô cùng bé làm đối tượng nghiên cứu, không cần đến các nhóm. Trong bốn bài báo từ năm 1888 đến năm 1890 ông nghiên cứu cấu trúc của các đại số này và tìm ra các đại số đơn trên $\mathbb{C}$ [@killing1888]. Cụm từ “đại số Lie” xuất hiện trong những năm 1930; trước đó các đối tượng này là các nhóm vô cùng bé. Hawkins kể lại lịch sử của lĩnh vực này từ Lie và Killing đến Cartan và Weyl [@hawkins2000], và Stillwell dựng nó từ các nhóm ma trận [@stillwell2008].

## Đi tiếp từ đây

Chương 2 tìm mọi môđun hữu hạn chiều của $\mathfrak{sl}_2$ trên $\mathbb{C}$. Chương 3 nghiên cứu các đại số giải được và lũy linh, chẳng hạn $\mathfrak{b}_n$, $\mathfrak{n}_n$ và đại số Heisenberg. Chương 4 đưa vào dạng Killing, chứng minh rằng mọi phép suy dẫn của một đại số nửa đơn là trong, và phân biệt các đại số thực $\mathfrak{so}_3$ và $\mathfrak{sl}_2(\mathbb{R})$. Chương 10 dựng đại số bao phổ dụng, mà các môđun trái của nó là các môđun Lie của Mục 1.7.

Trong Mathlib [@mathlib2026], một đại số Lie là một `LieRing` với một cấu trúc `LieAlgebra` trên một vành giao hoán, và đồng nhất thức Jacobi là `lie_jacobi`. Móc của một vành kết hợp là `Ring.lie_def`, cho @prop:lalg-associative. Tích có hướng là `crossProduct`, với `jacobi_cross`, `leibniz_cross`, `cross_anticomm` và instance `Cross.lieRing`. Các đại số cổ điển là `LieAlgebra.SpecialLinear.sl`, `LieAlgebra.Orthogonal.so` và `LieAlgebra.Symplectic.sp`. Các tên khác là `LieSubalgebra`, `LieIdeal`, `LieHom`, `LieAlgebra.center`, `LieDerivation` với `LieDerivation.ad`, `LieModule`, `LieModule.IsIrreducible`, `LieAlgebra.IsSimple` và `IsLieAbelian`. @thm:lalg-sl2-simple, @prop:lalg-dim-two và @prop:lalg-so4 chưa có trong Mathlib ở dạng này, và đại số Heisenberg cùng các hằng số cấu trúc cũng chưa có.

## Sách khác

[@humphreys1972, Chapter 1] trình bày chương này trong mười bốn trang. [@erdmannwildon2006, Chapter 3] phân loại các đại số Lie có số chiều nhiều nhất $3$ trên $\mathbb{C}$, chủ đề của @exr:lalg-dim-three. [@fultonharris1991] bắt đầu từ các nhóm, và [@hall2015, Chapter 3] định nghĩa đại số Lie của một nhóm Lie ma trận bằng hàm mũ, như trong Mục 1.8.
