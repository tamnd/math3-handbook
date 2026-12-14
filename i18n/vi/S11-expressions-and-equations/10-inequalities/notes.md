---
title: Ghi chú
source: content/S11-expressions-and-equations/10-inequalities/notes.md
source_hash: "8d3ce82b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các dấu $<$ và $>$ lần đầu được in trong cuốn sách *Artis Analyticae Praxis ad Aequationes Algebraicas Resolvendas* năm 1631. Cuốn sách chứa phần đại số của nhà toán học người Anh Thomas Harriot, người sống từ năm 1560 đến năm 1621. Sách được in mười năm sau khi ông mất [@oconnor2000b]. Vì lý do đó, các dấu này thường được gọi là các dấu của Harriot.

::: note {for=history}
Bạn có biết? Có thể Harriot không tự đặt ra các dấu $<$ và $>$. Trong các bản viết tay của mình, ông dùng những dấu khác. Các dấu trong cuốn sách năm 1631 có lẽ là công của người biên tập sách [@oconnor2000b]. Vậy những người đầu tiên được biết đã dùng các dấu của chúng ta là những người chuẩn bị cuốn sách để in.
:::

Các dấu này không được dùng rộng rãi ngay. Trong nhiều năm, các tác giả dùng những ký hiệu khác cho “lớn hơn” và “nhỏ hơn”, và có người viết hẳn bằng chữ. Cajori lần theo những ký hiệu này, cùng các dấu ra đời sau cho “nhỏ hơn hoặc bằng” và “lớn hơn hoặc bằng”, trong cuốn lịch sử các ký hiệu toán học của ông [@cajori1928, Volume 1]. Ngày nay các dấu $\le$ và $\ge$ là các dấu thông dụng. Một số sách in chúng với hai gạch dưới góc.

## Kiến thức này dẫn tới đâu

Bất phương trình có mặt ở khắp nơi trong toán học về sau. Trong Chương 12 bạn gặp những phương trình vô nghiệm hoặc nhận mọi số làm nghiệm, và bất phương trình cũng có thể như vậy. Các tập sau giải bất phương trình có $x^2$, như ví dụ không phải bậc nhất trong @sec:solving-inequalities, và bất phương trình có hai chữ, mà tập nghiệm là những miền của mặt phẳng. Bất phương trình còn cho biết một số gần một số khác đến mức nào, và đó là điểm khởi đầu của việc học về giới hạn. Trong thư viện Lean Mathlib, các bước biến đổi của @prop:ine-moves là các bổ đề về trường có thứ tự. Một công cụ ở đó tên là `linarith` kiểm tra các chuỗi bước bậc nhất giống như những bước bạn đã làm trong chương này [@mathlib2026].

## Sách tham khảo

Rusczyk [@rusczyk2007] có một chương về bất phương trình bậc nhất, với nhiều bài toán từ dễ đến khó. Wu [@wu2020] viết cho giáo viên. Ông định nghĩa thứ tự của các số trên trục số và chứng minh cẩn thận các quy tắc biến đổi bất phương trình.
