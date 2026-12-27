---
title: "Ghi chú"
source: content/N23-special-functions-asymptotics-approximation/06-steepest-descent/notes.md
source_hash: "4c6b4570"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1774, Pierre-Simon Laplace đặt câu hỏi: một biến cố đã quan sát được cho biết điều gì về nguyên nhân chưa biết của nó [@laplace1774]? Sau nhiều quan sát, câu trả lời là một tích phân có một đỉnh nhọn, và ông thay tích phân này bằng tích phân của hàm Gauss. Phương pháp này mang tên ông.

Phương pháp pha dừng là của George Gabriel Stokes và William Thomson, về sau là huân tước Kelvin. Stokes dùng phương pháp này trong một bài báo năm 1850 về tích phân Airy [@stokes1883]. Trong một chú thích cuối trang, ông chia tích phân thành ba phần quanh điểm mà pha dừng, và lấy số hạng chính từ phần giữa. Bài báo bốn trang của Thomson được đọc vào tháng 2 năm 1887 [@thomson1887]. Ông hỏi một xung đơn lẻ tạo ra những sóng nào trong nước. Ông xuất phát từ nguyên lý giao thoa, nguyên lý mà Stokes và huân tước Rayleigh đã dùng cho các nhóm sóng. Ông viết rằng các phần của tích phân ở hai phía của một khoảng nhỏ “biến mất do giao thoa triệt tiêu”. Trong khoảng nhỏ này, ông giữ các số hạng của công thức Taylor đến cấp hai, và lấy các cận từ $-\infty$ đến $\infty$. Đây vẫn là chứng minh đầu tiên mà người ta thấy trong một bài giảng. Điểm dừng của pha di chuyển với vận tốc nhóm của các sóng.

Peter Debye công bố phương pháp đường dốc nhất năm 1909, trong một bài báo về các hàm Bessel với đối số lớn và cấp lớn [@debye1909]. @thm:sdpt-debye và @exr:sdpt-debye-oscillating là các kết quả của ông. Ông chỉ ra rằng Bernhard Riemann đã có ý tưởng này trước ông, trong một ghi chép năm 1863 về các hàm siêu bội mà Riemann không công bố. Riemann cũng dùng ý tưởng này cho hàm zeta. Carl Ludwig Siegel nghiên cứu các giấy tờ của Riemann, và thuật lại điều này năm 1932 [@siegel1932].

Năm 1957, Clive Chester, Bernard Friedman và Fritz Ursell xét trường hợp hai điểm yên ngựa nhập vào nhau [@chesterfriedmanursell1957]. Họ đổi biến sao cho số mũ trở thành một đa thức bậc ba, và khi đó tích phân Airy xuất hiện.

## Đi tiếp từ đây

Chương 9 cần dáng điệu của các hàm Bessel với đối số lớn, và các tích phân ở đó có các điểm yên ngựa của chương này. Chương 10 của N13 xét pha dừng với nhiều biến. Trong D2, cũng phương pháp này cho cỡ của các hệ số của một chuỗi lũy thừa, như mục cuối của chương này cho thấy.

Trong vật lý, tham số thường là $\frac1\hbar$. Một tổng trên mọi đường đi $\int e^{iS/\hbar}$ không phải là một tích phân của chương này, vì không gian các đường đi có vô hạn chiều. Số hạng chính của phép tính hình thức đến từ các đường đi có $S' = 0$, và đây là các đường đi của cơ học cổ điển.

Nếu một tham số phức đổi acgumen thì đường dốc nhất xuất phát từ một điểm yên ngựa có thể gặp điểm yên ngựa còn lại. Từ đó trở đi, một số hạng thứ hai được tính. Đây lại là hiện tượng Stokes của @sec:asxp-stokes. Đối với $\mathrm{Ai}$, hiện tượng này giải thích vì sao có một hàm mũ ở bên phải và hai hàm mũ ở bên trái.

## Sách khác

Cuốn [@olver1974] trình bày phương pháp Laplace và bổ đề Watson trong Chương 3, và các điểm yên ngựa cùng các đường dốc nhất trong Chương 4, kèm theo các cận sai số. Các khai triển đều với các hàm Airy nằm trong Chương 9 của cuốn đó. Cuốn [@debruijn1958] có phương pháp Laplace và phương pháp điểm yên ngựa trong các chương 4 đến 6, với những ví dụ lúc đầu không thành công và sau đó được sửa lại. Cuốn [@wong2001] chỉ bàn về tích phân: Chương 2 có các phương pháp cổ điển, và Chương 7 có các phương pháp cho khai triển đều. Các công thức cho các hàm Airy và cho các hàm Bessel cấp lớn có trong [@olver2026]. Chương 8 của [@watson1922] bàn về các hàm Bessel cấp lớn.

Trong Mathlib [@mathlib2026], `integral_gaussian` là tích phân Gauss, và `Stirling.tendsto_stirlingSeq_sqrt_pi` là công thức Stirling. Bổ đề Riemann-Lebesgue là `Real.zero_at_infty_fourier`. Mathlib không có định lý tổng quát nào cho phương pháp Laplace, phương pháp pha dừng hay phương pháp đường dốc nhất, và không có các hàm Airy. Lời giải của @exr:sdpt-lean chứng minh hệ thức truy hồi của các tích phân @eq:sdpt-peak.
