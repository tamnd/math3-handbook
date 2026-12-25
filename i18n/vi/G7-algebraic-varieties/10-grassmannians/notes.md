---
title: "Ghi chú"
source: content/G7-algebraic-varieties/10-grassmannians/notes.md
source_hash: "f5111d17"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trong cuốn sách năm 1844, Hermann Grassmann tính với các tích của các vectơ trong những không gian có số chiều bất kỳ [@grassmann1844]. Julius Plücker mô tả một đường thẳng trong không gian bằng sáu tọa độ với một phương trình bậc hai, và ông xây dựng một môn hình học có các phần tử là các đường thẳng [@plucker1865]. Năm 1870 Felix Klein, học trò của ông, nghiên cứu các họ đường thẳng được cho bởi các phương trình bậc một và bậc hai theo các tọa độ này [@klein1870]. Cuốn sách năm 1879 của Hermann Schubert tính với các điều kiện hình học bằng tổng và tích [@schubert1879].

Định lý của Steven Kleiman trong phần 1 của @thm:grsm-schubert có từ năm 1974 [@kleiman1974]. Nó cần đặc số $0$. Ravi Vakil đã chứng minh một kết quả thay thế cho các đa tạp Schubert trong đặc số dương [@vakil2006].

## Đi tiếp từ đây

Chương 11 bắt đầu từ @thm:grsm-lines-surfaces: chương ấy lấy một đường thẳng của một mặt bậc ba trơn và tìm các đường còn lại. Trên các số thực đa tạp Grassmann là một đa tạp trơn, và G4 xây dựng nó với cùng các bản đồ (@def:smf-grassmannian). A11 dùng các đa tạp Grassmann và các đa tạp cờ để nghiên cứu các nhóm đại số. A30 có một chương về tính dương toàn phần và các đa tạp Grassmann, và G38 bắt đầu với phép tính Schubert trên mọi đa tạp Grassmann.

Trong Mathlib [@mathlib2026] tích ngoài $w_1 \wedge \dots \wedge w_r$ là `exteriorPower.ιMulti`. Cấu trúc `Module.Grassmannian` dùng một quy ước khác. Với một trường $K$, các phần tử của nó ứng với một số $m$ và một không gian vectơ $V$ là các không gian con $W \subseteq V$ mà *thương* $V/W$ có số chiều $m$. Vậy tập $\mathrm{Gr}(r, n)$ của ta là đa tạp Grassmann của cấu trúc ấy với $V = K^n$ và $m = n - r$. Tệp này chưa có các bản đồ và chưa có phép nhúng Plücker. Ta không tìm thấy dạng nào của @thm:grsm-four-lines trong Mathlib.

## Sách khác

Harris trình bày các đa tạp Grassmann trong Bài giảng 6 và số chiều của các đa tạp những không gian con tuyến tính trong Bài giảng 12 [@harris1992]. Shafarevich có đa tạp Grassmann trong Chương I, Mục 4, và các đường thẳng trên các mặt trong Mục 6 [@shafarevich2013]. Bài báo của Kleiman và Laksov là một dẫn nhập ngắn vào phép tính Schubert trong mọi đa tạp Grassmann [@kleimanlaksov1972]. Eisenbud và Harris bắt đầu với các đường thẳng của $\mathbb{P}^3$ trong Chương 3, và họ chứng minh các quy tắc của phép tính bằng lý thuyết giao [@eisenbudharris2016].
