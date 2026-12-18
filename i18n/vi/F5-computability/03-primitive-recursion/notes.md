---
title: Ghi chú
source: content/F5-computability/03-primitive-recursion/notes.md
source_hash: "c10aca6b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1888, Dedekind chứng minh rằng một hàm trên các số tự nhiên có thể được định nghĩa bằng cách cho giá trị của nó tại $0$ và một quy tắc cho giá trị tiếp theo, và ông đã định nghĩa phép cộng, phép nhân và lũy thừa theo cách này [@dedekind1888]. Năm 1923, Skolem xây dựng số học của các số tự nhiên từ những định nghĩa như vậy và các chứng minh bằng quy nạp, không dùng lượng từ trên mọi số [@skolem1923]. Bài báo của ông là khởi đầu của cái mà ngày nay được gọi là số học đệ quy nguyên thủy.

Năm 1931, Gödel dùng lớp này để đánh số các công thức và các chứng minh của một hệ hình thức, và chứng tỏ rằng “$x$ là số của một chứng minh của công thức có số $y$” thuộc lớp này [@godel1931]. Ông gọi các hàm này là đệ quy; tên gọi đệ quy nguyên thủy xuất hiện muộn hơn, để phân biệt chúng với các lớp rộng hơn, trong đó có các hàm μ-đệ quy của Chương 4.

Ackermann, khi làm việc với chương trình Hilbert về nền tảng của số học, đã đưa ra năm 1928 một hàm ba đối số, mà các mức đầu tiên là phép cộng, phép nhân và lũy thừa, và chứng minh rằng nó tăng quá nhanh so với lớp này [@ackermann1928]. Năm 1935, Péter biến nó thành một hàm hai đối số, được định nghĩa bằng một phép đệ quy lồng, và ra khỏi lớp vừa bằng sự tăng trưởng của nó vừa bằng một lập luận đường chéo [@peter1935]. Năm 1948, Robinson đưa ra dạng đơn giản của @def:prec-ackermann [@robinson1948], dạng mà hầu hết các sách dùng.

Năm 1967, Meyer và Ritchie định nghĩa các chương trình LOOP [@meyer1967]. Họ chứng minh @thm:prec-loop, và phân loại các hàm đệ quy nguyên thủy theo độ sâu của các vòng lặp thành một hệ thứ bậc, trong đó độ sâu chặn cả sự tăng trưởng của các giá trị lẫn thời gian của một lần chạy.

## Đi tiếp từ đây

Chương 4 thêm một phép tìm kiếm không bị chặn vào các quy tắc của chương này và nhận được các hàm μ-đệ quy, là các hàm bộ phận, và chứng minh rằng chúng là các hàm mà các chương trình thanh ghi tính. Định lý dạng chuẩn của nó dùng việc các bước của một lần chạy là một vị từ đệ quy nguyên thủy, điều này dựa trên @prop:prec-coding. Chương 6 xây dựng một chương trình vạn năng, lối ra khỏi lập luận đường chéo của @sec:prec-diagonal. Chương 9 chứng minh định lý Gödel, với các vị từ đệ quy nguyên thủy của @sec:prec-predicates để nói “$x$ mã hóa một chứng minh của $y$”. Phân tích union-find trong D12 dùng hàm ngược của một hàm Ackermann, và @sec:prec-ackermann so sánh hàm đó với $A$.

## Sách khác

[@cutland1980, Chapter 2] chứng minh rằng các hàm đệ quy nguyên thủy tính được bởi các máy thanh ghi không giới hạn, như @thm:prec-computable đã làm. Mathlib định nghĩa `Nat.Primrec` cho các hàm `ℕ → ℕ`, với nhiều đối số được mã hóa bằng một phép ghép cặp, và `Primrec` cho các hàm giữa các kiểu có một phép mã hóa [@mathlib2026]. `Nat.Primrec'.prim_iff` chứng tỏ rằng một phiên bản với các vectơ đối số, gần với @def:prec-primitive-recursive, cho cùng các hàm. `PrimrecPred` là vị từ đệ quy nguyên thủy của @def:prec-bounded-minimization. Tệp `Mathlib/Computability/Ackermann.lean` định nghĩa `ack` bằng các đẳng thức @eq:prec-ackermann, chứng minh `exists_lt_ack_of_nat_primrec`, dạng của @thm:prec-ackermann-dominates cho một đối số, và kết luận `not_primrec₂_ack` và `computable₂_ack`: $A$ tính được và không là đệ quy nguyên thủy.
