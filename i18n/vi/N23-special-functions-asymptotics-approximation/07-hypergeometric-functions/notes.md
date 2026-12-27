---
title: "Ghi chú"
source: content/N23-special-functions-asymptotics-approximation/07-hypergeometric-functions/notes.md
source_hash: "d31db611"
translator: agent
reviewed_by: ""
---

## Lịch sử

Leonhard Euler đã tìm ra hai phép biến đổi của chuỗi, và Pfaff, Jacobi và Gudermann đã đưa ra các chứng minh khác. Kummer kể điều này ở phần đầu bài báo năm 1836 của ông [@kummer1836].

Carl Friedrich Gauss đã biến chuỗi này thành một hàm của bốn đại lượng, trong công trình mà ông trình bày vào tháng 1 năm 1812 [@gauss1813b]. Trong mục thứ năm của công trình này, ông liệt kê 23 hàm đã biết là các trường hợp của $F$. Sau đó ông đưa ra 15 hệ thức kề. Đối với sự hội tụ tại 1, ông hứa đưa ra các chứng minh “với tất cả sự chặt chẽ”, dành cho những độc giả yêu thích phương pháp của các nhà hình học cổ đại. Giá trị $F(a, b; c; 1)$ của ông đến từ bước chuyển từ $c$ sang $c + 1$, như trong @thm:hygf-gauss. Giới hạn của tích xuất hiện ở đó là một hàm mới đối với ông, và ông lấy tích này làm định nghĩa của hàm gamma.

Công trình này chỉ là phần thứ nhất, và Gauss không bao giờ công bố phần thứ hai. Phần thứ hai được tìm thấy trong các giấy tờ của ông và được in năm 1866 [@gauss1866b]. Bản viết tay ghi tháng 11 năm 1811. Bản này bắt đầu từ phương trình vi phân. Bản này có sự nối giữa $z$ và $1 - z$, và Gauss nói vì sao ông muốn có sự nối này: chuỗi hội tụ chậm trong khoảng từ 0.5 đến 1. Trường hợp có lôgarit cũng có ở đó. Phương trình 101 là @thm:hygf-quadratic của ta.

Ernst Eduard Kummer không biết phần thứ hai này, nhưng ông biết rằng còn thiếu phần đó. Ông viết rằng Gauss chưa so sánh các chuỗi có đối số khác nhau, và đây sẽ là chủ đề chính của ông [@kummer1836]. Ông đã tìm ra 24 nghiệm của phương trình. Mỗi nghiệm trong sáu nghiệm của @sec:hygf-ode và @sec:hygf-connection có bốn dạng, theo các phép biến đổi Pfaff và Euler.

Ernest William Barnes đã xây dựng lại lý thuyết này vào năm 1908, từ các tích phân của các hàm gamma [@barnes1908]. Hjalmar Mellin đã nghiên cứu những tích phân như vậy trước ông, và các tích phân này mang tên của cả hai người.

Tháng 6 năm 1978, trong một bài giảng ở Marseille, Roger Apéry đã công bố chứng minh của mình rằng $\zeta(3)$ là số vô tỉ. Bài báo của ông ra năm 1979 [@apery1979]. Các số trong @exr:hygf-apery là các mẫu số trong các phép xấp xỉ của ông, và mỗi số là một ${}_4F_3$ tại 1. Đối với $\zeta(5)$, tính đến ngày 27 tháng 12 năm 2026, chưa có chứng minh nào đã qua phản biện được biết đến. Ba bản thảo năm 2026 tuyên bố có một chứng minh: của Fauzan vào tháng 9 năm 2026 [@fauzan2026], của Davidson vào ngày 4 tháng 12 năm 2026 [@davidson2026], và của OpenAI vào ngày 9 tháng 12 năm 2026 [@openai2026q]. Bản thảo cuối cùng tuyên bố nhiều hơn, cụ thể là các số $\pi, \zeta(3), \zeta(5), \zeta(7), \dots$ độc lập đại số. Chương này không dùng bản thảo nào trong số đó.

## Đi tiếp từ đây

Chương 8 nghiên cứu các đa thức trực giao. Các đa thức Jacobi, Legendre, Laguerre và Hermite là các trường hợp hữu hạn của $F$ và $M$. Trong Chương 9, hàm $U$ cho một con đường thứ hai đến khai triển của các hàm Bessel tại vô cùng. Chương 11 trình bày biến đổi Mellin. Ở đó, các cực điểm của một biến đổi cho các khai triển tại 0 và tại vô cùng, giống như các cực điểm của $\Phi$ trong @sec:hygf-barnes.

Thương của hai nghiệm của @eq:hygf-ode ánh xạ nửa mặt phẳng trên lên một tam giác có các cạnh là cung tròn (@exr:hygf-triangle). Với các góc đặc biệt, hàm ngược là đơn trị, và điều này dẫn tới các hàm môđula. Các đồng nhất thức của @prop:hygf-theta là một ví dụ đầu tiên.

Máy tính có thể tìm và chứng minh những đồng nhất thức như @thm:hygf-saalschutz. Chứng nhận trong lời giải của @exr:hygf-apery thuộc loại mà các chương trình như vậy đưa ra.

## Sách khác

Cuốn [@andrewsaskeyroy1999] là cuốn sách tốt nhất để đọc tiếp. Chương 2 và 3 của cuốn này trình bày chuỗi siêu bội, các tích phân và các tổng của chuỗi. Chương 4 trình bày các hàm Bessel và các hàm hợp lưu. Cuốn [@olver1974, Chương 5] xây dựng lý thuyết từ phương trình vi phân, và Chương 7 của cuốn đó có phương trình hợp lưu với các cận sai số. Các công thức có trong [@olver2026]: Chương 13 cho $M$ và $U$, Chương 15 cho $F$, và Chương 16 cho ${}_pF_q$. Về trung bình cộng-nhân, xem [@cox1984].

Trong Mathlib [@mathlib2026], hàm $F$ là `ordinaryHypergeometric`. Định lý `ordinaryHypergeometric_eq_tsum` cho chuỗi, và `ordinaryHypergeometricSeries_radius_eq_one` cho bán kính hội tụ. Chuỗi ${}_pF_q$, chia cho các thừa số gamma của các tham số dưới, là `Complex.regularizedHGFun`. Tích phân Beta là `Complex.betaIntegral`, và trung bình cộng-nhân là `NNReal.agm`. Đối với $F$, Mathlib không có giá trị tại 1, không có phép biến đổi, không có phương trình vi phân và không có công thức nối. Lời giải của @exr:hygf-lean chứng minh công thức cho $F'$ trong trường hợp đa thức.
