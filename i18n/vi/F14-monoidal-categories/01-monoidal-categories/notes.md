---
title: Ghi chú
source: content/F14-monoidal-categories/01-monoidal-categories/notes.md
source_hash: "04a39fd4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Mac Lane định nghĩa các phạm trù với một tích có tính kết hợp năm 1963, với ngũ giác và một danh sách đẳng thức dài hơn cho vật đơn vị [@maclane1963natural]. Một năm sau, Kelly chỉ ra rằng một phần của danh sách suy ra từ phần còn lại [@kelly1964]. Eilenberg và Kelly đưa ra định nghĩa của các hàm tử và phép biến đổi monoidal trong bài báo của họ về các phạm trù đóng [@eilenbergkelly1966].

Lập luận với hai tích xuất hiện trong một bài báo của Eckmann và Hilton về các vật có một phép nhân trong các phạm trù tổng quát [@eckmannhilton1962]. Họ nghĩ tới các ví dụ từ tôpô (@exr:mnct-topological-group). Kelly nghiên cứu các hàm tử liên hợp giữa các phạm trù có một cấu trúc năm 1974 [@kelly1974]. @thm:mnct-adjoint là trường hợp của các phạm trù monoidal.

Phương trình @eq:mnct-cocycle có trước các phạm trù monoidal. Eilenberg và Mac Lane viết nó trong công trình về đối đồng điều của nhóm [@eilenbergmaclane1947]. Các không gian phân bậc với một đối chu trình là một ví dụ chuẩn trong sách của Etingof, Gelaki, Nikshych và Ostrik [@etingof2015, Chapter 2].

## Đi tiếp từ đây

Chương 2 chứng minh rằng mỗi biểu đồ hình thức gồm các ánh xạ $\alpha$, $\lambda$ và $\rho$ đều giao hoán, và mỗi phạm trù monoidal tương đương với một phạm trù monoidal ngặt. Chương 3 vẽ các cấu xạ thành hình. Trong Chương 5, ta hỏi những phạm trù không gian phân bậc với một đối chu trình nào có một phép bện. Chương 10 dựng lại một nhóm từ phạm trù $\operatorname{Rep}_K(G)$ cùng với hàm tử quên của nó tới $\mathsf{Vect}_K$.

A10 có một chương về đối đồng điều của nhóm, và tính các nhóm này cho các nhóm cyclic ở mọi bậc. Ở bậc $3$, kết quả khớp với @exr:mnct-cyclic-classes.

## Mathlib

Trong Mathlib [@mathlib2026], một phạm trù monoidal là một thể hiện của `MonoidalCategory`. Vật đơn vị là `𝟙_ C`, phép kết hợp là `α_ X Y Z`, và các phép đơn vị là `λ_ X` và `ρ_ X`. Bổ đề `unitors_equal` là @eq:mnct-kelly-unit.

Các cấu trúc trên một hàm tử `F` là các lớp `F.LaxMonoidal`, `F.OplaxMonoidal` và `F.Monoidal`, và `NatTrans.IsMonoidal` nói rằng một phép biến đổi là monoidal. Với một phép liên hợp, `Adjunction.rightAdjointLaxMonoidal` cho cấu trúc lỏng trên liên hợp phải, như trong phần 1 của @thm:mnct-adjoint. Phép chuyển của @prop:mnct-transport cho một tương đương là `Monoidal.transport`. Lập luận của @thm:mnct-eckmann-hilton nằm trong không gian tên `EckmannHilton`.

## Sách khác

[@maclane1998, Chapter VII] giới thiệu các phạm trù monoidal và chứng minh định lý nhất quán. Ở đó $\alpha$ đi theo chiều ngược lại, từ $a \otimes (b \otimes c)$ tới $(a \otimes b) \otimes c$. [@etingof2015, Chapter 2] trình bày các phạm trù monoidal, các hàm tử và các phép biến đổi, với các không gian phân bậc và các đối chu trình là một trong các ví dụ chính. Trong sách đó, định nghĩa của vật đơn vị khác với ở đây: vật đơn vị là một vật $1$ với một đẳng cấu $1 \otimes 1 \to 1$ sao cho các hàm tử $1 \otimes -$ và $- \otimes 1$ là các tương đương.
