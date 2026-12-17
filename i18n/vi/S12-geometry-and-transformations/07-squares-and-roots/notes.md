---
title: Ghi chú
source: content/S12-geometry-and-transformations/07-squares-and-roots/notes.md
source_hash: "a0b87c44"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các nhà chép sổ ở Babylon đã làm việc với bình phương và căn bậc hai gần 4000 năm trước. Họ có các bảng bình phương, và để tìm một căn bậc hai, họ tra bảng bình phương theo chiều ngược lại [@oconnor2000z]. Một tấm đất sét ở Đại học Yale, YBC 7289, vẽ một hình vuông với hai đường chéo của nó. Gần tâm có số $1;24,51,10$ trong hệ cơ số 60 [@oconnor2000py]. Trong hệ cơ số 10 của chúng ta, số này xấp xỉ $1.414213$, còn căn của 2 xấp xỉ $1.414214$. Hai số trùng nhau ở 5 chữ số thập phân đầu.

Cuốn sách Trung Hoa *Cửu chương toán thuật* (Chín chương về nghệ thuật toán học) được viết trong khoảng từ năm 200 trước Công nguyên đến năm 50 sau Công nguyên. Chương thứ tư của nó, “Thiếu quảng” (Chiều rộng ngắn), có các bài toán tìm cạnh của một thửa ruộng hình vuông từ diện tích của nó, và cạnh của một hình lập phương từ thể tích của nó. Các bài 12 đến 18 khai căn bậc hai, và các bài cuối khai căn bậc ba [@oconnor2003nc]. Phương pháp tìm từng chữ số một, khá giống cách kẹp trong @sec:sqr-between.

::: note {for=history}
Bạn có biết? Một câu chuyện Hy Lạp cổ kể rằng người dân đảo Delos hỏi một nhà tiên tri cách chặn một trận dịch. Câu trả lời là làm cho bàn thờ hình lập phương của thần Apollo lớn gấp đôi. Những người thợ gấp đôi mỗi cạnh, và như vậy họ làm bàn thờ lớn gấp 8 lần, chứ không phải gấp đôi [@heath1921v1, Chapter VII]. Để gấp đôi một hình lập phương, bạn cần cạnh $\sqrt[3]{2}$, như trong @ex:sqr-double-cube.
:::

Các nhà hình học Hy Lạp muốn dựng cạnh $\sqrt[3]{2}$ bằng thước và compa, và họ không làm được. Menaechmus, sống vào thế kỷ 4 trước Công nguyên, tìm ra một cách bằng các đường cong mới: parabol và hypebol. Ông phát hiện ra các đường cong này khi làm bài toán gấp đôi hình lập phương [@oconnor1999m].

Ký hiệu $\sqrt{\phantom{a}}$ xuất hiện trên sách in trong cuốn đại số *Die Coss* của Christoff Rudolff năm 1525. Nhiều tác giả cho rằng nó bắt nguồn từ một chữ r nhỏ, chữ đầu của từ Latin *radix*, nghĩa là “căn”. Gạch ngang phía trên số dưới dấu căn được thêm vào sau, và René Descartes nối nó với dấu căn năm 1637 [@cajori1928, Volume 1].

## Đi tiếp đến đâu

Chương 8 chứng minh rằng $\sqrt{2}$ không phải là một phân số. Đây là số đầu tiên trong bộ sách không phải là phân số. Chương 9 dùng căn bậc hai để tìm các cạnh của một tam giác vuông bằng định lý Pythagore, và Chương 10 dùng chúng cho khoảng cách giữa hai điểm. Các chương 11 và 12 dùng bình phương và lập phương trong các công thức tính diện tích và thể tích của các hình khối. Trong S15, căn bậc hai trở lại dưới dạng căn thức, với các quy tắc rút gọn chúng, và với công thức giải mọi phương trình bậc hai.

Trong thư viện Lean Mathlib, căn bậc hai của một số thực là `Real.sqrt`. Nó cho 0 với một số âm, để nó có giá trị với mọi số. Sự kiện $\sqrt{x^2} = |x|$ của @prop:sqr-root-abs có tên `Real.sqrt_sq_eq_abs`, và quy tắc cho một tích của @thm:sqr-product có tên `Real.sqrt_mul` [@mathlib2026].

## Các sách khác

Rusczyk [@rusczyk2011] có một chương về bình phương và căn bậc hai với nhiều bài toán, và các bài toán ước lượng căn của ông là một bước tiếp theo tốt sau @sec:sqr-between. Kodaira [@kodaira1992b] dạy căn bậc hai ở lớp 9 của Nhật Bản, với các quy tắc cho tích và thương. Jacobs [@jacobs1979] có một chương về căn bậc hai cho khóa đại số đầu tiên.
