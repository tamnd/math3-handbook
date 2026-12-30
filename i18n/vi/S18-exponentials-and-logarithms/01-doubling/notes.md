---
title: "Ghi chú"
source: content/S18-exponentials-and-logarithms/01-doubling/notes.md
source_hash: "3d230935"
translator: agent
reviewed_by: ""
---

## Lịch sử

Câu chuyện về bàn cờ đã có từ lâu, và nó có nhiều dị bản. Vào khoảng năm 1000, học giả al-Biruni đã tính số gạo trên bàn cờ trong cuốn sách của ông về lịch của nhiều dân tộc. Ông không nhân đôi 63 lần. Ông bình phương: số hạt trên ô 2 là 2, bình phương của nó là số hạt trên ô 3, bình phương tiếp theo là số hạt trên ô 5, và cứ thế đến $2^{32} = 4\,294\,967\,296$ trên ô 33. Một phép bình phương nữa cho $2^{64}$, và tổng số hạt nhỏ hơn số đó đúng 1: $18\,446\,744\,073\,709\,551\,615$ hạt [@biruni1879]. Tổng của ông dùng sự kiện trong @fig:dbl-sum, rằng mỗi ô chứa nhiều hơn tất cả các ô trước nó gộp lại đúng một hạt. @exr:dbl-squaring đi theo các bước của ông (@fig:dbl-biruni).

::: figure fig:dbl-biruni {fig=s18-dbl-biruni width=0.55}
Chuỗi bình phương của al-Biruni. Các ô được đánh dấu 2, 3, 5, 9, 17 và 33 chứa 2, 4, 16, 256, $65\,536$ và $2^{32}$ hạt. Số hạt trên mỗi ô được đánh dấu là bình phương của số hạt trên ô được đánh dấu liền trước.
:::

Năm 1202, Fibonacci đưa phép nhân đôi trên bàn cờ vào cuốn Liber Abaci, một cuốn sách đã góp phần phổ biến chữ số Hindu Ả Rập ở châu Âu. Cùng chương đó có bài toán con thỏ của ông [@sigler2002, Chapter 12]. Năm 1883, Édouard Lucas giới thiệu trò chơi tháp Hà Nội. Truyền thuyết của nó kể về 64 chiếc đĩa vàng, cần $2^{64} - 1$ nước đi, lại chính là con số của bàn cờ [@lucas1893]. @exr:dbl-hanoi chứng minh điều này.

Bất đẳng thức của @prop:dbl-bernoulli mang tên Jacob Bernoulli ở Basel, người đã dùng nó trong công trình của ông về chuỗi vô hạn. Cuốn sách của ông về may rủi, Ars conjectandi, được xuất bản năm 1713, sau khi ông mất [@bernoulli1713]. Bernoulli cũng nghiên cứu tiền gửi được tính lãi ngày càng thường xuyên hơn. Chương 6 theo đuổi câu hỏi đó đến số $e$.

## Kiến thức này dẫn tới đâu

Mọi số mũ trong chương này đều là số nguyên. Câu hỏi ở cuối @sec:dbl-back-in-time, hệ số cho một bước dài một phút, cần đến căn, và Chương 2 định nghĩa căn cùng các số mũ hữu tỉ. Chương 3 đi tiếp tới mọi số mũ thực, và Chương 4 vẽ $y = a \cdot b^x$ như một hàm số. Chương 5 áp dụng sự tăng theo một hệ số cho tiền bạc, và Chương 10 đo sự tăng và sự suy giảm bằng thời gian chúng cần để nhân đôi hay giảm một nửa. Câu hỏi “sau bao nhiêu bước?” của các câu hỏi tự kiểm tra cần đến lôgarit, chủ đề của Chương 7.

Các dãy $a, ab, ab^2, \dots$ của chương này là các cấp số nhân, và tổng nhân đôi là một chuỗi hình học. S20 Dãy số và chuỗi nghiên cứu cả hai, và biến cái thang trong chứng minh của @prop:dbl-bernoulli thành chứng minh quy nạp. Cuộc đua của @sec:dbl-linear trở lại trong N1 Giải tích, nơi chứng minh rằng $b^x$ tăng nhanh hơn mọi lũy thừa của $x$. Simmons [@simmons1981] và Axler [@axler2012] trình bày cùng nội dung này cho một khóa tiền giải tích, và Wu [@wu2020c] giải thích nó cho giáo viên.
