---
title: Ghi chú
source: content/N10-dynamical-systems/01-orbits/notes.md
source_hash: "150beba1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Poincaré nghiên cứu các đường cong tích phân của một trường vectơ trên một mặt xuyến trong phần thứ ba của công trình về các đường cong xác định bởi phương trình vi phân [@poincare1885]. Ông cắt mặt xuyến dọc theo một đường cong đóng mà các đường cong tích phân cắt ngang, và ông theo mỗi điểm của đường cong tới lần cắt tiếp theo của nó, *conséquent* của nó. Ánh xạ quay về này là ánh xạ của @thm:orb-poincare-map. Ông chỉ ra rằng nó giữ thứ tự vòng của các điểm, và ông đo độ quay trung bình của nó, số mà Chương 6 gọi là số quay. Khi số này hữu tỉ, có các đường cong tích phân đóng; khi nó vô tỉ, không có đường nào. Một dòng trở thành một ánh xạ của đường tròn, và câu hỏi về các nghiệm tuần hoàn trở thành một câu hỏi về các điểm tuần hoàn.

George Birkhoff biến quan điểm này thành một ngành. Cuốn sách *Dynamical Systems* năm 1927 của ông [@birkhoff1927] nghiên cứu các chuyển động của một hệ một cách tổng quát, với các chuyển động hồi quy, các tập cực tiểu và các điểm lang thang và không lang thang. Nó làm việc với phép biến đổi của một mặt cắt vào chính nó, dạng rời rạc của dòng, và tên sách trở thành tên của ngành.

Ánh xạ logistic được chú ý rộng rãi nhờ bài tổng quan năm 1976 của Robert May [@may1976]. Ông chỉ ra rằng phương trình $x_{t+1} = a x_t (1 - x_t)$, một mô hình của một quần thể côn trùng với các thế hệ tách biệt, có các điểm bất động, các chu trình chu kỳ $2^n$ và các quỹ đạo không có quy luật nào khi $a$ tăng. Ông đề nghị dạy nó sớm, vì một quy tắc đơn giản có thể cho hành vi phức tạp. Biểu đồ mạng nhện là công cụ đồ thị chuẩn của các khóa học đầu tiên [@strogatz2018, Chapter 10]. Việc phát hiện một chu trình bằng hai con trỏ, một con trỏ nhanh gấp đôi con trỏ kia, là của Floyd [@knuth1997, Section 3.1].

Sách giáo khoa của Robert Devaney [@devaney2003] xuất bản lần đầu năm 1986. Nó biến động lực học của các ánh xạ của đường thẳng và đường tròn thành một môn học cho sinh viên đại học, với ánh xạ nhân đôi, họ bậc hai, động lực học ký hiệu và phương pháp Newton làm ví dụ. Định nghĩa hỗn loạn của nó, bằng tính bắc cầu, các điểm tuần hoàn trù mật và sự phụ thuộc nhạy cảm, là chủ đề của Chương 10.

## Đi tiếp từ đây

Chương 2 tuyến tính hóa một ánh xạ tại một điểm bất động. Một điểm bất động không có trị riêng nào có môđun $1$ là hyperbolic, và gần nó ánh xạ liên hợp với phần tuyến tính của nó. Chương 3 cho các đa tạp ổn định và đa tạp không ổn định của một điểm như vậy, và Chương 4 hỏi những ánh xạ nào giữ lớp liên hợp của chúng dưới nhiễu. Nhân tử $4 + 2\mu - \mu^2$ của @ex:orb-logistic-two-cycle đi qua $-1$ tại $\mu = 1 + \sqrt6$, và Chương 7 theo dõi các chu trình chu kỳ $2^n$ sinh ra ở đó. Các phép nâng và bậc của @sec:orb-circle dẫn tới số quay của Chương 6. Các chữ số nhị phân của ánh xạ nhân đôi dẫn tới động lực học ký hiệu của Chương 8, và quỹ đạo trù mật cùng các điểm tuần hoàn trù mật của nó dẫn tới sự hỗn loạn trong Chương 10.

## Sách khác

[@strogatz2018, Chapter 10] trình bày các ánh xạ của đường thẳng ở mức của chương này, với điểm bất động, biểu đồ mạng nhện và ánh xạ logistic, và Chương 8 của sách đó có ánh xạ Poincaré. [@devaney2003, Chapter 1] trình bày quỹ đạo, phân tích bằng đồ thị, tính hyperbolic, họ bậc hai và ánh xạ của đường tròn chi tiết hơn, với nhiều bài tập. [@hirsch2013, Chapter 15] trình bày các hệ động lực rời rạc sau dòng, với rẽ nhánh, ánh xạ logistic và hỗn loạn.

Mathlib có các điểm tuần hoàn của một ánh xạ: `Function.IsPeriodicPt f n x` nói rằng $f^n(x) = x$, `Function.minimalPeriod` là chu kỳ nguyên tố, với giá trị $0$ cho một điểm không tuần hoàn [@mathlib2026]. Tập các điểm tuần hoàn là `Function.periodicPts`. `Function.Semiconj f ga gb` nói rằng $f \circ g_a = g_b \circ f$, và `Function.Semiconj.iterate_right` chuyển nó sang các lần lặp, như trong chứng minh của @thm:orb-conjugacy-keeps. `isFixedPt_of_tendsto_iterate` nói rằng giới hạn của một quỹ đạo của một ánh xạ liên tục là điểm bất động. `CircleDeg1Lift` là kiểu các phép nâng của các ánh xạ đường tròn bậc $1$, với số tịnh tiến của Chương 6. @exr:orb-lean dùng `Function.minimalPeriod_eq_prime`.
