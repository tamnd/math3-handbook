---
title: Ghi chú
source: content/D1-discrete-mathematics/14-ramsey/notes.md
source_hash: "6d342977"
translator: agent
reviewed_by: ""
---

## Lịch sử

F. P. Ramsey chứng minh định lý của ông năm 1930, như một bổ đề trong một bài báo về một bài toán logic: bài toán quyết định cho một lớp công thức [@ramsey1930]. Ông mất cùng năm đó, khi mới 26 tuổi. Định lý trở nên được biết rộng rãi qua một bài báo của P. Erdős và G. Szekeres năm 1935 [@erdos1935]. Họ tìm lại nó, trong bối cảnh các điểm trên mặt phẳng, và chứng minh cận $R(s, t) \le \binom{s + t - 2}{s - 1}$ của Mục 2. Bài toán bữa tiệc sáu người xuất hiện như một bài thi trong những năm 1950. A. W. Goodman đếm các tam giác đơn sắc năm 1959 [@goodman1959].

Năm 1947, Erdős chứng minh cận dưới $R(k, k) > 2^{k/2}$ bằng phép đếm [@erdos1947]. Bài báo ngắn này thường được xem là khởi đầu của phương pháp xác suất ở Chương 15. R. E. Greenwood và A. M. Gleason tính được $R(3, 4) = 9$, $R(3, 5) = 14$, $R(4, 4) = 18$ và $R(3, 3, 3) = 17$ năm 1955 [@greenwood1955]. Các giá trị sau đó cần đến máy tính: B. McKay và S. Radziszowski chứng minh $R(4, 5) = 25$ năm 1995. S. Radziszowski duy trì một bản tổng quan về mọi số Ramsey nhỏ và các cận đã biết [@radziszowski2026]. Các mục mới nhất của nó có cận $R(5, 5) \le 46$ của V. Angeltveit và B. McKay [@angeltveit2024].

I. Schur chứng minh định lý của ông năm 1916, cho các đồng dư [@schur1916], và B. L. van der Waerden chứng minh định lý của ông năm 1927 [@waerden1927]. Cả hai đều có trước bài báo của Ramsey. Các công trình sau này cho thấy ba kết quả đó thuộc về cùng một lý thuyết. Cuốn sách của R. L. Graham, B. L. Rothschild và J. H. Spencer là tài liệu tham khảo chuẩn của lý thuyết này [@graham1990].

## Đi tiếp từ đây

Khoảng cách giữa $\sqrt{2}^{\,k}$ và $4^k$ đối với $R(k, k)$ là một câu hỏi trung tâm của tổ hợp. M. Campos, S. Griffiths, R. Morris và J. Sahasrabudhe đã hạ cơ số của cận trên xuống dưới 4 [@campos2026], cải thiện theo hàm mũ đầu tiên kể từ năm 1935. Cận dưới vẫn đến từ các cách tô màu ngẫu nhiên, và chưa có cách xây dựng tường minh nào tiến gần tới nó.

Máy tính giải quyết các trường hợp nhỏ. M. Heule chứng minh $S(5) = 160$ bằng một bộ giải SAT [@heule2018], và chứng minh của $R(4, 5) = 25$ là một cuộc tìm kiếm lớn. Những chứng minh như vậy đặt ra câu hỏi làm sao tin được một phép tính, và các công cụ kiểm tra chứng minh hình thức giúp trả lời câu hỏi đó.

Lý thuyết Ramsey vươn xa hơn nhiều so với đồ thị. Năm 1975, E. Szemerédi chứng minh rằng mọi tập số nguyên có mật độ dương đều chứa các cấp số cộng dài tùy ý, một dạng mạnh hơn nhiều của định lý van der Waerden. Năm 2004, B. Green và T. Tao chứng minh rằng các số nguyên tố chứa các cấp số cộng dài tùy ý. Trong logic, năm 1977 J. Paris và L. Harrington tìm ra một biến thể của định lý Ramsey hữu hạn đúng nhưng không thể chứng minh trong số học Peano.

## Sách khác

Mục 8.3 trong giáo trình lý thuyết đồ thị của D. B. West trình bày số Ramsey với nhiều bài tập [@west2001]. M. Aigner và G. M. Ziegler trình bày chứng minh bằng phép đếm của Erdős và những lập luận ngắn khác thuộc loại này [@aigner2018]. Cuốn sách của Graham, Rothschild và Spencer trình bày sâu lý thuyết Ramsey, với các định lý của Schur và van der Waerden cùng nhiều dạng tổng quát hóa [@graham1990].
