---
title: Ghi chú
source: content/P6-stochastic-calculus/04-levy-bdg/notes.md
source_hash: "a3c5e089"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lévy phát biểu đặc trưng của chuyển động Brown bằng các tính chất martingale của nó trong cuốn sách năm 1948 của ông, và cũng ở đó ông nhận xét rằng chuyển động Brown phẳng giữ nguyên các quỹ đạo của nó qua các ánh xạ bảo giác [@levy1948]. Năm 1965, định lý đổi thời gian được Dambis [@dambis1965] tìm ra, và cũng được Dubins và Schwarz [@dubinsschwarz1965] tìm ra một cách độc lập. Năm 1971, Knight mở rộng nó cho nhiều martingale có các biến phân bậc hai chéo bằng không: sau các phép đổi thời gian của chúng, chúng trở thành các chuyển động Brown độc lập [@knight1971]; đây là @exr:bdg-knight. Với các martingale thời gian rời rạc, năm 1970 Davis chứng minh rằng cực đại và hàm bình phương có các trung bình so sánh được với nhau, tức trường hợp $p = 1$ mà các phương pháp trước đó không đạt tới [@davis1970b]. Năm 1972, Burkholder, Davis và Gundy chứng minh các bất đẳng thức với mọi $p > 0$ cho các martingale liên tục, cùng với các dạng của chúng cho các hàm lồi tăng trưởng vừa phải [@burkholderdavisgundy1972]. Bài tổng quan năm 1973 của Burkholder phát triển phương pháp λ tốt của @lem:bdg-good-lambda thành một công cụ tổng quát [@burkholder1973].

## Đi tiếp từ đây

Chương 5 dùng @thm:bdg-bdg với $p > 2$ để chặn các mômen của hiệu hai nghiệm của một phương trình vi phân ngẫu nhiên, và từ đó chứng minh rằng nghiệm phụ thuộc liên tục vào điểm xuất phát. Chương 7 dùng @thm:bdg-levy để chứng tỏ rằng một chuyển động Brown có độ trôi trở thành một chuyển động Brown dưới một độ đo mới. Chương 9 dùng các bất đẳng thức này để chặn các mômen của hiệu các thời gian địa phương, và từ đó chứng minh rằng thời gian địa phương có một bản sửa đổi liên tục theo biến không gian. Phương pháp λ tốt của Mục 4.5 cũng là một công cụ cơ bản của N13 Giải tích điều hòa, ở đó nó so sánh hàm cực đại với các tích phân kỳ dị.

## Sách khác

[@karatzasshreve1991, Sections 3.3 and 3.4] chứng minh đặc trưng Lévy và các bất đẳng thức (Section 3.3), và phép đổi thời gian cùng định lý Knight (Section 3.4). [@revuzyor1999, Chapter IV] chứng minh các bất đẳng thức, và [@revuzyor1999, Chapter V] trình bày phép đổi thời gian, định lý Knight và tính bất biến bảo giác, với nhiều bài tập về phân phối của điểm thoát khỏi các miền phẳng. [@legall2016, Chapter 5] chứng minh đặc trưng này, phép đổi thời gian và các bất đẳng thức ở dạng ngắn gọn.

Mathlib có hàm đặc trưng của một độ đo dưới tên `MeasureTheory.charFun`, và `MeasureTheory.Measure.ext_of_charFun` nói rằng nó xác định độ đo đó, và đây chính là sự kiện đứng sau @thm:bdg-levy. Nó cũng có `integral_gaussian`, dùng trong @exr:bdg-gaussian-lean, và `ProbabilityTheory.HasIndepIncrements.isPreBrownianReal_of_hasLaw`, định lý nhận ra một quá trình có các số gia chuẩn độc lập. Nó không có tích phân ngẫu nhiên và không có phép đổi thời gian tại commit dùng cho cuốn sách này [@mathlib2026]. Ngoài Mathlib, Degenne, Ledvinka, Marion và Pfaffelhuber dựng chuyển động Brown trong Lean [@degenneledvinkamarionpfaffelhuber2025], và Coelho dựng tích phân Itô trên nền công trình của họ [@coelho2026]. Vào ngày 2026-12-24, cả hai đều là bản thảo chưa qua phản biện.
