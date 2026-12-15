---
title: Ghi chú
source: content/N1-calculus/13-numerical/notes.md
source_hash: "84fc7ccc"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trong bản thảo De analysi năm 1669, Newton giải $x^3 - 2x - 5 = 0$: từ điểm xuất phát 2, ông viết $x = 2 + q$, giữ các số hạng bậc nhất theo $q$, và lặp lại phép thế với đa thức mới [@ypma1995]. Joseph Raphson công bố một dạng đơn giản hơn năm 1690, làm việc với đa thức ban đầu ở mỗi bước [@ypma1995]. Không ai trong hai người dùng đạo hàm. Thomas Simpson đưa ra phương pháp cho các phương trình tổng quát, bằng fluxion, năm 1740, nên dạng @eq:num-newton là của ông [@oconnor2005s; @ypma1995]. Ngược lại, quy tắc của @def:simpson-rule cũ hơn Simpson: ông học nó từ Newton, như chính ông đã nói [@oconnor2005s].

Stefan Banach chứng minh định lý ánh xạ co trong bài báo luận án năm 1922 của ông, cho các không gian định chuẩn đầy đủ mà chính bài báo đó định nghĩa [@banach1922]. @thm:contraction-fixed-point là trường hợp riêng của nó cho một khoảng.

Lewis Fry Richardson tính các ứng suất trong một đập xây năm 1911 với hai cỡ lưới và loại bỏ số hạng sai số chính [@richardson1911]; năm 1927, ông và J. Arthur Gaunt mô tả phương pháp ở dạng tổng quát là "the deferred approach to the limit" (cách tiếp cận giới hạn trì hoãn) [@richardson1927]. Werner Romberg sắp xếp phép ngoại suy lặp lại thành một bảng năm 1955. Huygens dùng ý tưởng này năm 1654 để cải thiện các chặn của ông cho $\pi$ [@oconnor2013r].

Các số dấu phẩy động của @def:num-float là các số của chuẩn IEEE 754 năm 1985, mà hầu hết mọi máy tính tuân theo. Trước đó, mỗi hãng máy tính có số học riêng [@goldberg1991; @higham2002].

## Đi tiếp từ đây

Chương 14 và 15 nghiên cứu giới hạn của hàm và chuỗi lũy thừa; khi đó đa thức Taylor là một phương pháp tính toán, với các phần dư là những chặn sai số thuộc loại mà chương này chứng minh. Chương 16 định nghĩa $\exp$, $\ln$, $\sin$ và $\cos$, và các phương pháp của chương này tính giá trị của chúng. Chương 17 xây dựng nghiệm xấp xỉ của phương trình vi phân từng bước một, với một cỡ bước và một bậc hội tụ.

Với một hàm tuần hoàn trơn trên một chu kỳ đầy đủ, các số hạng của công thức Euler-Maclaurin triệt tiêu, và công thức hình thang hội tụ nhanh hơn mọi lũy thừa của $h$ [@trefethen2014]. Cầu phương Gauss đạt cùng tốc độ đó với các hàm trơn trên một khoảng [@trefethen2019]. Tập C1 về giải tích số tiếp tục với các công thức này và sai số làm tròn của toàn bộ thuật toán.

## Sách khác

Süli và Mayers [@suli2003] là một giáo trình nhập môn giải tích số với chứng minh đầy đủ. Higham [@higham2002] là tài liệu tham khảo về sai số làm tròn. Ortega và Rheinboldt [@ortega2000] trình bày phương pháp Newton nhiều biến, với định lý Kantorovich của @exr:num-kantorovich.
