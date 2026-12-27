---
title: "Liên kết: Nhóm Lie"
source: content/A9-lie-algebras/01-lie-algebras/09-lalg-link-g4.md
source_hash: "31e231ea"
translator: agent
reviewed_by: ""
---

Mục 1.8 đã tìm ra các đại số cổ điển dưới dạng các vectơ tiếp xúc của các nhóm ma trận, bằng các đường cong và hàm mũ ma trận. G4 làm điều tương tự cho mọi nhóm Lie, bằng các công cụ của đa tạp trơn. Bạn đọc đến từ G4 có thể đọc cuốn sách này như phần đại số đằng sau các nhóm Lie của G4.

## Đại số Lie của một nhóm Lie {#sec:lalg-link-g4-groups link=G4}

G4 định nghĩa một [[lie-group|nhóm Lie]] là một đa tạp trơn với một luật nhóm mà phép nhân và phép nghịch đảo là các ánh xạ trơn (@def:lgp-lie-group). Một [[left-invariant-vector-field|trường vectơ bất biến trái]] là một trường vectơ mà mọi phép tịnh tiến trái đưa về chính nó (@def:lgp-left-invariant). [[lie-bracket-vector-fields|Móc Lie]] của hai trường như vậy lại bất biến trái. Vậy không gian tiếp xúc $T_eG$ tại phần tử đơn vị có một móc, và @thm:lgp-lie-algebra chứng minh rằng móc ấy thỏa mãn các tiên đề. Với móc này $T_eG$ là [[lie-algebra-of-group|đại số Lie của một nhóm Lie]] $G$.

G4 phát biểu các tiên đề cho không gian vectơ thực, với tính phản đối xứng ở chỗ của $[x, x] = 0$ (@def:lgp-lie-algebra). Trên $\mathbb{R}$ hai quy tắc tương đương, theo Mục 1.2. Vậy một đại số Lie theo nghĩa của G4 là một đại số Lie thực theo nghĩa của @def:lalg-lie-algebra.

Với các [[matrix-lie-group|nhóm Lie ma trận]] của G4, @prop:lgp-commutator chỉ ra rằng móc của các trường bất biến trái là hoán tử $AB - BA$ tại phần tử đơn vị. Vậy các đại số của Mục 1.8 là các đại số Lie của các nhóm tương ứng theo nghĩa của G4. @prop:lgp-so3-cross là @prop:lalg-so3-cross, và @prop:lgp-det-exp là @prop:lalg-det-exp. Nhóm afin gồm các ánh xạ $x \mapsto ax + b$ với $a > 0$ có đại số Lie với $[v_1, v_2] = v_2$ của @prop:lalg-dim-two.

## Đồng cấu và nhóm con {#sec:lalg-link-g4-subgroups link=G4}

Một đồng cấu trơn giữa các nhóm Lie có một đạo hàm tại phần tử đơn vị, và @thm:lgp-homomorphism chỉ ra rằng đạo hàm này là một đồng cấu đại số Lie. Theo chiều ngược lại, @prop:lgp-subalgebra dựng từ mỗi đại số Lie con của đại số Lie của $G$ một nhóm con liên thông của $G$ có đại số Lie ấy. G4 cho một phác thảo của chứng minh, và Chương 4 của G12 Nhóm Lie cho chứng minh đầy đủ. Vậy các đại số con của Mục 1.4 ứng với các nhóm con liên thông.

Sự tương ứng này không hoàn hảo, vì các nhóm khác nhau có thể có cùng đại số Lie. G4 dựng một đồng cấu từ $SU(2)$, các quaternion đơn vị, lên $SO(3)$ với hạt nhân $\{\pm 1\}$ (@thm:lgp-su2-so3). Đạo hàm của nó là một đẳng cấu đại số Lie, và @exr:lalg-su2 tìm ra nó bằng ma trận. Hai nhóm khác nhau ở tâm và ở nhóm cơ bản, nhưng không khác nhau ở đại số Lie.

## Định lý thứ ba của Lie {#sec:lalg-link-g4-third link=G4}

Định lý thứ ba của Lie nói rằng mọi đại số Lie đến từ một nhóm. Ta phát biểu nó không có chứng minh.

Mọi đại số Lie thực $L$ hữu hạn chiều là đại số Lie của một nhóm Lie liên thông $G$ có nhóm cơ bản tầm thường. Một $G$ như vậy là duy nhất sai khác một đẳng cấu [@hall2015, Section 5.10].

Một chứng minh dùng định lý Ado để nhúng $L$ vào một $\mathfrak{gl}_n(\mathbb{R})$ nào đó. Khi đó @prop:lgp-subalgebra cho một nhóm con liên thông của $GL_n(\mathbb{R})$ có đại số Lie $L$, và ta lấy phủ phổ dụng của nó. Các nhóm $SU(2)$ và $SO(3)$ có chung đại số Lie $\mathfrak{so}_3$, và $SU(2)$, tức mặt cầu $S^3$, là nhóm có nhóm cơ bản tầm thường.
