---
title: Ghi chú
source: content/A3-groups/12-small-groups/notes.md
source_hash: "9a64a212"
translator: agent
reviewed_by: ""
---

## Lịch sử

[Arthur Cayley]{.idx} bắt đầu việc phân loại các nhóm nhỏ trong chính bài báo năm 1854 mà ở đó ông định nghĩa nhóm [@cayley1854]. Ông tìm ra hai nhóm cấp 4 và chứng minh rằng có đúng hai nhóm cấp 6, bằng cách viết ra bảng nhân của chúng.

Năm 1893, [Otto Hölder]{.idx} xác định mọi nhóm có cấp dạng $p^3$, $p q^2$, $p q r$ và $p^4$ với các số nguyên tố $p$, $q$ và $r$ [@holder1893]. Các danh sách của ông chứa năm nhóm cấp $p^3$ của @prop:cls-p-cubed và mười bốn nhóm cấp 16. Phương pháp là phương pháp của chương này: các nhóm con Sylow, và các tích nửa trực tiếp dựng từ các nhóm cyclic.

[Hans Ulrich Besche]{.idx}, [Bettina Eick]{.idx} và [E. A. O'Brien]{.idx} đã dựng các nhóm của mọi cấp tới 2000 bằng máy tính [@besche2002]. Các danh sách của họ là thư viện các nhóm nhỏ của các hệ GAP và Magma, và các số đếm là dãy A000001 của On-Line Encyclopedia of Integer Sequences.

## Đi tiếp từ đây

Trong tập sách về vành, các nhóm $U(n)$ của chương này là các nhóm phần tử khả nghịch của các vành $\mathbb{Z}/n$. Tập sách về hình học cổ điển tìm các nhóm con hữu hạn của nhóm quay $\mathrm{SO}(3)$ nhờ các khối đa diện đều Platon. Ngoài các nhóm cyclic và các nhóm nhị diện, đó là các nhóm quay của tứ diện, hình lập phương và khối hai mươi mặt, và nhóm thứ nhất là $A_4$ của @fig:cls-tetrahedron-a4. Thư viện Lean Mathlib định nghĩa các nhóm nhị diện là `DihedralGroup` và các nhóm dicyclic $\mathrm{Dic}_n$, với $Q_8$ là trường hợp $n = 2$, là `QuaternionGroup`.

## Sách khác

[@dummitfoote2004, Section 5.3] cho một bảng các nhóm cấp nhỏ, cùng với các phép trình bày. [@rotman1995, Chapter 4] có một mục về các nhóm cấp nhỏ, và phân loại các nhóm cấp 8 và cấp 12 bằng các định lý Sylow.
