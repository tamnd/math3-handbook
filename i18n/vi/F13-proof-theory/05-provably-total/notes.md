---
title: "Ghi chú"
source: content/F13-proof-theory/05-provably-total/notes.md
source_hash: "2496dd7b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1904, G. H. Hardy định nghĩa các hàm dọc theo các số thứ tự đếm được, cho một câu hỏi về các tập hợp [@hardy1904]. Tại một số thứ tự kế tiếp, ông dời đối số đi một đơn vị, và tại một số thứ tự giới hạn, ông lấy đường chéo. Ông muốn có một tập số thực có lực lượng $\aleph_1$. Việc những hàm này đo các chứng minh được tìm ra muộn hơn nhiều, và tên của ông vẫn gắn với chúng.

Năm 1953, A. Grzegorczyk chia các hàm đệ quy nguyên thủy thành các lớp bằng một dãy hàm giống như $F_0, F_1, F_2, \dots$ [@grzegorczyk1953]. M. Löb và S. Wainer tiếp tục dãy của ông dọc theo các số thứ tự dưới $\varepsilon_0$, với một dãy cơ bản cố định cho mỗi số thứ tự giới hạn [@lobwainer1970a; @lobwainer1970b]. Trong cùng tập tạp chí ấy, Wainer chỉ ra rằng các lớp của những hàm này chính là các lớp có được từ phép đệ quy dọc theo các số thứ tự [@wainer1970]. H. Schwichtenberg chứng minh một kết quả thuộc loại này vào khoảng cùng thời gian [@schwichtenberg1971].

Mô tả đầu tiên về các hàm toàn phần chứng minh được của số học là của G. Kreisel năm 1952 [@kreisel1952]. Ông dùng các phép đệ quy dọc theo các số thứ tự dưới $\varepsilon_0$ và công trình của Ackermann về phương pháp thế. Cùng với sự phân loại các phép đệ quy này, điều đó cho ta @thm:ptot-classification. W. Buchholz và S. Wainer tìm ra một con đường trực tiếp từ một chứng minh đến cận, không dùng phép đệ quy dọc theo các số thứ tự [@buchholzwainer1987]. Họ đưa sự tăng trưởng vào các phép suy dẫn vô hạn: tại mỗi dãy suy diễn có một số thứ tự và một số, và các quy tắc nói rằng hai thứ này được phép thay đổi như thế nào. Ta giữ nguyên các tên của Chương 4, đi theo một đường đi, và đo đường đi này bằng một dãy có kiểm soát. Hai cách làm dùng cùng các hàm và cùng các bước khử cắt.

## Hệ thống phân cấp tăng chậm

Có một họ hàm khác với cùng các số thứ tự ấy, gọi là *hệ thống phân cấp tăng chậm*:
$$ G_0(n) = 0 , \qquad G_{\alpha + 1}(n) = G_\alpha(n) + 1 , \qquad G_\lambda(n) = G_{\lambda[n]}(n) . $$

(Các hàm $G_\alpha$ này không phải là các hàm $G_k$ của @exr:ptot-n-iterations.) Tại một số thứ tự kế tiếp, ta không lặp lại mà cộng 1. Giá trị $G_\alpha(n)$ là số có được khi ta viết $n + 1$ vào chỗ của mỗi $\omega$ trong dạng chuẩn của $\alpha$. Vậy $G_{\varepsilon_0}$, với dãy $e_n$, tăng như một tháp, và $F_4$ trội hơn nó. Với cùng các số thứ tự, hai hệ thống phân cấp cách xa nhau. J.-Y. Girard chỉ ra rằng cuối cùng hệ thống chậm đuổi kịp hệ thống nhanh, tại một số thứ tự lớn hơn $\varepsilon_0$ rất nhiều [@girard1981]. E. Cichon và S. Wainer so sánh hai hệ thống chi tiết hơn [@cichonwainer1983]. Số $v(a)$ của @exr:ptot-inverse là một giá trị thuộc loại này, và nó đếm một đường đi Hardy trong đó số luôn nhỏ.

## Các quy ước khác

Trong nhiều cuốn sách, $F_{\alpha + 1}(n)$ lặp lại $n$ lần và $\omega[n]$ là $n$. Theo @exr:ptot-n-iterations, điều này dời đối số đi một đơn vị và không làm thay đổi định lý nào. Trong Mathlib, hàm này là `ONote.fastGrowing`. Nó lặp lại $n$ lần, nhưng nó có $\omega[n] = n + 1$. Vậy các hàm của nó với chỉ số 1 và 2 là $2n$ và $2^n n$, còn các hàm của nó tại các số thứ tự giới hạn không phải là các hàm của chương này, kể cả sau khi dời đối số đi một đơn vị. Hàm `ONote.fastGrowingε₀` đóng vai trò của hàm $F_{\varepsilon_0}$ của ta; ba giá trị đầu tiên của nó là 1, 2 và 2048. Từ tháng 12 năm 2026, phần này của Mathlib mang nhãn *deprecated* (không nên dùng nữa). Hàm Ackermann là `ack` trong Mathlib, và `not_primrec₂_ack` nói rằng hàm này không đệ quy nguyên thủy.

## Đi tiếp từ đây

Chương 6 dùng sự phân loại này làm một phép thử. Ở đó, một mệnh đề về các số hoặc về các tập hữu hạn cho ta một hàm tăng nhanh hơn mọi $F_\alpha$ với $\alpha < \varepsilon_0$, và vì thế $\mathsf{PA}$ không chứng minh mệnh đề ấy. Chương 7 tìm ra các chương trình trong các chứng minh bằng một phương pháp khác. Chương 8 cho phép ít quy nạp hơn. Ở đó, cận cho các lượng từ trong tiên đề quy nạp cho ta một số thứ tự nhỏ hơn, và các hàm $F_k$ với các số tự nhiên $k$ xuất hiện trở lại. Chương 9 đi xuống xa hơn, đến những lý thuyết mà các hàm của chúng thậm chí không tăng nhanh như $2^x$.

## Sách khác

Chương 4 trong cuốn sách của Schwichtenberg và Wainer [@schwichtenbergwainer2012] trình bày sự phân loại bằng phương pháp của Buchholz và Wainer. Chương ấy bao gồm cả các mảnh của số học với quy nạp hạn chế. Bài tổng quan của Fairtlough và Wainer [@fairtloughwainer1998] so sánh nhiều hệ thống phân cấp và đi tiếp đến các lý thuyết mạnh hơn. L. Beklemishev [@beklemishev2005] viết một bài tổng quan về các nguyên lý phản xạ và việc dùng chúng cho các số thứ tự của các lý thuyết.
