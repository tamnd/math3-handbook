---
title: Ghi chú
source: content/N4-ordinary-differential-equations/07-boundary-value/notes.md
source_hash: "55c52720"
translator: agent
reviewed_by: ""
---

## Lịch sử

George Green, một người xay bột ở Nottingham ít được đi học, đã tự bỏ tiền in tiểu luận của mình về điện và từ năm 1828, cho khoảng năm mươi người đặt mua [@green1828]. Tiểu luận đưa vào từ thế (potential), và chứng minh đồng nhất thức giữa một tích phân khối của $u \Delta v - v \Delta u$ và một tích phân mặt, đây là dạng ba chiều của đồng nhất thức Lagrange @eq:bvp-lagrange. Trong Mục 5 của tiểu luận, ông lấy một mặt dẫn điện kín nối với đất và một điện tích đơn vị tại một điểm $p$ bên trong. Thế toàn phần $U$ của điện tích và của điện mà nó cảm ứng trên mặt triệt tiêu trên mặt và có dáng điệu như $1/r$ gần $p$. Với đồng nhất thức của mình, Green viết thế bên trong mặt, khi biết các giá trị trên mặt, dưới dạng một tích phân của các giá trị này với mật độ mà điện tích đơn vị cảm ứng. Hàm $U$ này là hàm Green của phương trình Laplace, và @exr:bvp-green-paper xét chi tiết trường hợp một chiều. Tiểu luận ít được đọc cho tới khi William Thomson tìm thấy nó năm 1845, và nó được in chung với các bài báo khác của Green năm 1871.

Năm 1836, tập đầu tiên của tạp chí mới của Liouville in hai công trình biến các bài toán biên cho phương trình tuyến tính cấp hai thành một đề tài riêng. Charles Sturm nghiên cứu các không điểm, các lần đổi dấu và các cực đại của nghiệm trực tiếp từ phương trình, không cần giải nó, cho các bài toán về nhiệt và về dao động nhỏ [@sturm1836]. Joseph Liouville khai triển một hàm tùy ý theo các nghiệm của một phương trình như thế thỏa mãn một điều kiện tại mỗi đầu của một thanh, như chuỗi sin của @sec:bvp-eigen làm với phương trình đơn giản nhất [@liouville1836]. Chương 8 kể lại câu chuyện này và chứng minh các định lý của họ.

Định lý luân phiên @thm:bvp-alternative mang tên Ivar Fredholm, người chứng minh nó năm 1903 cho các phương trình tích phân với nhân liên tục. Mối liên hệ giữa bài toán biên và phương trình tích phân với nhân $G$ là một động lực chính của lý thuyết đó, và Hilbert xây dựng trên nó lý thuyết khai triển theo hàm riêng của mình.

Với các bài toán phi tuyến, Émile Picard dùng phép xấp xỉ liên tiếp với hàm Green vào cuối thế kỷ mười chín, như trong @thm:bvp-nonlinear. G. Bratu nghiên cứu các phương trình tích phân phi tuyến với nhân đối xứng năm 1914 [@bratu1914]. Trong các Mục 27 đến 31, ông giải $y'' + \lambda e^y = 0$ với các giá trị đầu mút bằng không nhờ một tích phân đầu. Ông tìm được hai nghiệm khi $\lambda$ nhỏ hơn một giá trị tới hạn, một nghiệm tại giá trị đó và không có nghiệm nào khi lớn hơn, với con số $1.8745$ của @exr:bvp-bratu-paper. Bài toán xuất hiện trở lại trong lý thuyết cháy, và là một phép thử chuẩn cho các phương pháp số.

Sai phân hữu hạn cho bài toán biên có từ những ngày đầu của giải tích số, và chặn sai số của @thm:bvp-finite-difference qua một nguyên lý cực đại rời rạc trở thành khuôn mẫu cho nhiều chứng minh về sau. Phương pháp bắn, phương pháp bắn nhiều lần và các phương pháp xử lý toàn bộ lưới cùng lúc, với tính ổn định của chúng, là chủ đề của [@ascherbook1995].

## Đi tiếp từ đây

Chương 8 nghiên cứu bài toán giá trị riêng $-(P y')' + Q y = \lambda w y$ với các điều kiện tách. Hàm Green của @prop:bvp-green-symmetric biến nó thành bài toán giá trị riêng của một toán tử tích phân đối xứng compact. Điều này cho vô số trị riêng, một hệ trực giao các hàm riêng và khai triển của mỗi hàm theo chúng. Các định lý so sánh của Sturm đếm các không điểm của hàm riêng, như @fig:bvp-eigenfunctions gợi ý.

N7 chứng minh định lý phổ cho các toán tử tự liên hợp compact, mà Chương 8 dùng ở một dạng cụ thể. N8 nghiên cứu chuỗi Fourier của @sec:bvp-eigen như một đề tài riêng, với sự hội tụ mà ở đây chỉ được giả thiết. N9 tách biến các phương trình nhiệt, sóng và Laplace trong một và nhiều chiều, điều dẫn tới các bài toán biên của chương này. Nó xây dựng hàm Green trong mặt phẳng và trong không gian, như Green đã làm. C1 trình bày cách giải các hệ ba đường chéo và hệ dạng băng cùng chi phí của chúng, và các phương pháp cho các bài toán cứng và không ổn định mà @pit:bvp-shooting-unstable đòi hỏi.

## Sách khác

[@teschl2012, Chapter 5] trình bày bài toán biên trong khuôn khổ các toán tử đối xứng compact. Sau phần giới thiệu, sách phát triển các toán tử đối xứng compact trong Mục 5.2. Phương trình Sturm-Liouville và các bài toán chính quy theo sau trong Mục 5.3 và 5.4, với lý thuyết dao động trong Mục 5.5 và các bài toán tuần hoàn trong Mục 5.6. [@ascherbook1995] là cuốn sách chuẩn về giải số. Chương 3 của sách trình bày lý thuyết bài toán biên với hàm Green và độ điều kiện, Chương 4 trình bày phương pháp bắn và phương pháp bắn nhiều lần, và Chương 8 trình bày các hệ phi tuyến mà các phương pháp sinh ra.

Mathlib chưa có bài toán biên và hàm Green. Các tích phân của @exr:bvp-lean dùng `intervalIntegral` với `integral_id`, `intervalIntegral.integral_div`, `intervalIntegral.integral_sub` và `intervalIntegral.integral_const` [@mathlib2026].
