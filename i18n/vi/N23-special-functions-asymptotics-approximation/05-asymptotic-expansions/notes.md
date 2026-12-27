---
title: "Ghi chú"
source: content/N23-special-functions-asymptotics-approximation/05-asymptotic-expansions/notes.md
source_hash: "2b1668af"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các chuỗi phân kỳ là công cụ tính toán từ rất lâu trước khi có một lý thuyết về chúng. Chuỗi Stirling là ví dụ tốt nhất (@sec:eums-divergence), và Euler đã gán một giá trị cho chuỗi $1 - x + 2! \, x^2 - 3! \, x^3 + \cdots$ (@sec:smby-borel).

Henri Poincaré đưa ra định nghĩa của @sec:asxp-definition năm 1886, trong một bài báo về phương trình vi phân tuyến tính [@poincare1886]. Ông chỉ ra rằng các chuỗi hình thức ở vô cùng, tuy phân kỳ, vẫn biểu diễn các nghiệm. Năm 1911, George Neville Watson viết rằng một lý thuyết nhất quán về các chuỗi phân kỳ bắt đầu từ bài báo này, và lý thuyết của Borel về tính khả tổng ra đời mười năm sau đó [@watson1912]. Bài báo năm 1911 của chính ông hỏi khi nào một hàm được xác định bởi chuỗi tiệm cận của nó. @exr:asxp-watson-unique là một trong các định lý của bài báo này. Bổ đề mang tên ông nằm trong một bài báo năm 1918 về các hàm trụ parabol [@watson1918].

Trong luận án năm 1895, Émile Borel chứng minh rằng các đạo hàm của một hàm trơn tại một điểm có thể là một dãy số bất kỳ [@borel1895]. Ông dùng một hệ vô hạn các phương trình tuyến tính. Năm 1916, Joseph Ritt tìm một hàm chỉnh hình trong một hình quạt. Câu hỏi này đến từ Edward Kasner. Các thừa số của Ritt là $1 - e^{-1/(b z^2)}$, với hình quạt lớn nhất quanh trục thực mà bình phương này cho phép [@ritt1916]. Các thừa số của @thm:asxp-borel-ritt có căn bậc ba, và nhờ vậy dùng được trong mặt phẳng có vết cắt.

George Gabriel Stokes gặp bước nhảy của các hằng số khi ông tính tích phân Airy, tích phân mô tả ánh sáng ở gần cầu vồng [@stokes1883]. Chuỗi ở phía bên này của 0 và chuỗi ở phía bên kia không khớp với nhau. Ngày 19 tháng 3 năm 1857, ông viết cho Mary Robinson, người về sau trở thành vợ ông, rằng ông đã thức đến ba giờ sáng, và rằng cuối cùng ông đã giải quyết được vấn đề. Trong bài báo của năm đó, ông nói rằng một công thức giải tích có thể gián đoạn đối với một hàm liên tục [@stokes1857]. Ông cũng thấy rằng sự thay đổi xảy ra ở nơi mọi số hạng của chuỗi có cùng dấu. Ông còn trở lại với chủ đề này cho đến năm 1902. Khi đó ông viết rằng số hạng nhỏ hơn “như thể đi vào một màn sương, khuất khỏi tầm nhìn một lúc, rồi đi ra với hệ số đã thay đổi”. Michael Berry kể lại câu chuyện này, và ông đã nhìn vào màn sương ấy [@berry1988]. Nếu bạn trừ đi tổng riêng tốt nhất thì hệ số của hàm mũ nhỏ không nhảy. Hệ số này thay đổi một cách trơn trong một hình quạt hẹp quanh đường Stokes, và dạng của sự thay đổi là hàm sai số [@berry1989].

## Đi tiếp từ đây

Chương 6 tìm khai triển của các tích phân có một điểm yên ngựa. Ở đó, bổ đề Watson là bước cuối cùng. Bằng phương pháp này, chương đó tính các hàm Airy ở cả hai phía của 0. Trong Chương 9, tích phân trên một vòng và phương trình $w'' = qw$ cho dáng điệu của các hàm Bessel. Chương 10 dùng @thm:asxp-loop cho biến đổi Laplace ngược.

Các hệ số của một khai triển còn dùng được cả sau số hạng tốt nhất. Phương pháp Borel trong @sec:smby-borel tạo ra $S(x)$ từ chuỗi phân kỳ của hàm này, với mọi chữ số. @exr:asxp-watson-unique cho biết khi nào một hàm như vậy là hàm tự nhiên duy nhất. Trong vật lý, nhiều chuỗi theo một hằng số liên kết nhỏ có các số hạng tăng như $n!$, và định lý của Watson đã được cải tiến cho các chuỗi đó [@sokal1980].

## Sách khác

Cuốn [@olver1974] là cuốn sách chuẩn về chủ đề này. Các chương 1, 3 và 4 của cuốn đó chứa các định nghĩa, bổ đề Watson và các tích phân trên một vòng. Chương 7 của cuốn đó nghiên cứu các phương trình vi phân của @sec:asxp-ode, cùng với các cận sai số. Cuốn [@debruijn1958] là một cuốn sách nhỏ dạy phương pháp lặp qua nhiều ví dụ, và đọc rất thú vị. Cuốn [@wong2001, Chương 1] có lý thuyết về các khai triển, và các chương sau nghiên cứu các tích phân. Các công thức của chương này cho các hàm đặc biệt có trong [@olver2026]. Về hàm $W$ của Lambert, xem [@corless1996].

Trong Mathlib [@mathlib2026], các ký hiệu O, o là `Asymptotics.IsBigO` và `Asymptotics.IsLittleO`, và quan hệ $f \sim g$ giữa hai hàm là `Asymptotics.IsEquivalent`. Mathlib không có định nghĩa thang tiệm cận hay khai triển tiệm cận, không có bổ đề Watson và không có định lý Borel-Ritt. Lời giải của @exr:asxp-lean chứng minh tính duy nhất của các hệ số đối với các lũy thừa của $\frac1x$.
