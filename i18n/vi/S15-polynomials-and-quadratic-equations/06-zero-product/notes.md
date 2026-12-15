---
title: "Ghi chú"
source: content/S15-polynomials-and-quadratic-equations/06-zero-product/notes.md
source_hash: "73bb76fa"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các bài toán về hình chữ nhật dẫn tới phương trình bậc hai đã có gần 4000 năm: thời kì Babylon cổ kéo dài từ khoảng năm 1900 đến năm 1600 trước Công nguyên [@oconnor2000py]. Một tấm bảng đất sét thời Babylon cổ hỏi các cạnh của một hình chữ nhật có diện tích 60, có chiều dài hơn chiều rộng 7 [@oconnor2000z]. Theo cách viết của ta, đây là $x(x + 7) = 60$. Người chép sách lấy một nửa của 7, bình phương nó, cộng thêm 60, lấy căn bậc hai, rồi lại trừ đi một nửa của 7, và tìm được chiều rộng 5 [@oconnor2000z]. Đây là một quy trình dùng được cho mọi bài toán loại này, và Chương 7 giải thích vì sao nó đúng. Người chép sách chỉ đưa ra đáp số dương, vì một cạnh là số dương. Trong @exr:zp-babylonian, bạn làm theo các bước của người chép sách.

Muhammad ibn Musa al-Khwarizmi viết cuốn sách của ông về al-jabr và al-muqabala ở Baghdad vào đầu những năm 800. Ông viết mọi thứ bằng lời. Ông gọi ẩn là “gốc” (root), và ông xếp các phương trình vào sáu dạng chuẩn, ví dụ “bình phương bằng gốc” và “gốc bằng số” [@oconnor1999a].

Phương pháp của chương này cần hai ý tưởng xuất hiện muộn hơn nhiều: chuyển mọi hạng tử về một vế, để vế kia bằng 0, và xem đa thức như một tích. Thomas Harriot, ở Anh vào khoảng năm 1600, đã dùng cả hai. Ông viết các phương trình có 0 ở một vế, và ông thấy rằng phương trình bậc ba có các nghiệm $a$, $b$ và $c$ là $(x - a)(x - b)(x - c) = 0$ [@oconnor2000b]. Cuốn sách đại số của ông, Artis Analyticae Praxis, ra đời năm 1631, mười năm sau khi ông mất, và những người biên tập nó không hiểu hết công trình của ông [@oconnor2000b].

::: note {for=history}
Bạn có biết? Harriot thường được coi là người đầu tiên dùng các kí hiệu $<$ và $>$. MacTutor nói rằng người biên tập cuốn sách của ông mới là người đưa chúng vào [@oconnor2000b].
:::

## Kiến thức này dẫn tới đâu

Tính chất tích bằng không là một tính chất của các số thực, và nó không đúng trong mọi hệ thống số. Trên một chiếc đồng hồ 12 giờ, ta cộng và nhân các giờ và chỉ giữ lại số dư khi chia cho 12. Trên đồng hồ này $3 \cdot 4 = 12$, cũng chính là 0, nhưng cả 3 và 4 đều không bằng 0. Vậy trên đồng hồ, phương pháp của chương này không dùng được, và một phương trình bậc 2 có thể có nhiều hơn hai nghiệm (@exr:zp-clock). Các tập sau gọi một hệ thống số có tính chất tích bằng không là một miền nguyên.

Phân tích thành nhân tử là một phương pháp nhanh, nhưng nhiều phương trình bậc hai không phân tích được thành nhân tử với các số nguyên. Chương 7 dùng phương pháp hoàn thành bình phương, và Chương 8 biến nó thành một công thức giải được mọi phương trình bậc hai. Chương 9 vẽ parabol $y = ax^2 + bx + c$, mà các giao điểm của nó với trục $x$ là các nghiệm. Chương 11 bắt đầu từ @prop:zp-given-roots và tìm tổng và tích của các nghiệm. S17 chứng minh rằng một đa thức bậc $n$ có nhiều nhất $n$ nghiệm, với cùng kiểu chứng minh như @prop:zp-at-most-two.

Trong thư viện Lean của cuốn sách này, tính chất tích bằng không cho các số thực là quy tắc `mul_eq_zero` của Mathlib, nói rằng $ab = 0$ khi và chỉ khi $a = 0$ hoặc $b = 0$.

## Sách tham khảo

Gelfand và Shen [@gelfand1993] giải phương trình bậc hai bằng cách phân tích thành nhân tử và có nhiều bài toán ngắn đòi hỏi xem xét cẩn thận từng bước. Rusczyk [@rusczyk2007] đưa ra nhiều bài toán có lời văn hơn nữa, thuộc loại ở Mục 4, ở mức của các kì thi toán. Jacobs [@jacobs1979] viết chậm và rõ ràng, với nhiều hình vẽ và bài luyện tập. Kodaira [@kodaira1992b] cho thấy các trường học Nhật Bản dạy cùng phương pháp này ở lớp 9 như thế nào.
