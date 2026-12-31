---
title: "Đôi lời gửi thầy cô và cha mẹ"
source: content/S17-functions-and-graphs/00-front/03-s17-for-teachers.md
source_hash: "14e6e37b"
translator: agent
reviewed_by: ""
---

Cuốn sách này dành cho học sinh năm thứ mười và mười một ở trường, khoảng 15 đến 17 tuổi. Nó tiếp nối S15, nên học sinh đã biết khai triển, phân tích thành nhân tử và giải phương trình bậc hai, và các em vẽ được một parabol từ dạng đỉnh của nó. Các em đã gặp hàm số dưới dạng quy tắc, bảng và đồ thị của đường thẳng trong S14. Các em chưa xem một hàm số như một đối tượng riêng, có thể dịch chuyển, kết hợp và đảo ngược.

## Cuốn sách dạy gì

Cuốn sách xây dựng hàm số như một đối tượng. Chương 1 đưa ra định nghĩa: một tập xác định, một quy tắc, và một giá trị duy nhất cho mỗi đầu vào. Các Chương 2 đến 4 thay đổi đồ thị bằng cách thay đổi công thức, và chứng minh mỗi thay đổi bằng tọa độ của các điểm. Các Chương 5 và 6 kết hợp các hàm số và chạy chúng theo chiều ngược lại. Các Chương 7 đến 9 trở lại với đa thức: phép chia có dư, định lý Bézout, định lý về nghiệm và nhân tử, và định lý về nghiệm hữu tỉ. Các Chương 10 đến 12 nối hai nửa với nhau: đại số của đa thức cho ta hình dạng đồ thị của chúng, và các đồ thị giúp giải bất phương trình.

Ở cuối sách, học sinh vẽ phác được đồ thị của một hàm đa thức hay một hàm phân thức từ công thức của nó, cùng các nghiệm, các dấu, dáng điệu ở hai đầu và các tiệm cận của nó. Học sinh cũng tìm được hàm số ngược khi nó tồn tại, và nói được vì sao nó không tồn tại trong các trường hợp còn lại.

## Chứng minh ở bậc học này

Mỗi mệnh đề trong sách có một chứng minh đầy đủ. Một mệnh đề về một đồ thị được chứng minh như một mệnh đề về các điểm của đồ thị: một điểm $(a, b)$ nằm trên đồ thị của $f$ khi và chỉ khi $b = f(a)$. Học sinh nào nắm được câu này thì có thể tự kiểm tra mọi quy tắc của Chương 2 và 3. Hãy yêu cầu các em làm điều đó, chứ không học thuộc lòng các quy tắc dịch chuyển.

Cuốn sách không bao giờ dùng giải tích. Dáng điệu ở hai đầu và các tiệm cận được tìm từ độ lớn của các hạng tử khi $x$ lớn, bằng các bất đẳng thức mà học sinh có thể kiểm tra bằng số. Từ “giới hạn” chỉ xuất hiện trong phần ghi chú, như một lời chỉ dẫn tới các cuốn sách sau.

## Bốn khó khăn thường gặp

### Viết $f(x + h)$ thành $f(x) + f(h)$

Học sinh đã dùng tính chất phân phối nhiều năm nên chờ đợi mọi dấu ngoặc đều “mở” ra được. Với $f(x) = x^2$, lỗi này cho $(x + h)^2 = x^2 + h^2$, chính là lỗi của S15 dưới một dạng mới. Chương 1 yêu cầu học sinh tính $f(x + h)$ bằng cách đặt cả biểu thức $x + h$ vào quy tắc, và thử mọi khẳng định bằng hai con số. Một ví dụ bằng số là đủ để cho thấy một quy tắc là sai.

### Đọc $f^{-1}$ thành $\frac{1}{f}$

Ký hiệu $f^{-1}$ trông giống một lũy thừa, và trong S15 số mũ $-1$ có nghĩa là một chia cho số đó. Chương 6 cho thấy cả hai hàm số với $f(x) = 2x$: hàm số ngược $f^{-1}(x) = \frac{x}{2}$ và số nghịch đảo $\frac{1}{2x}$, hai hàm này khác nhau tại $x = 4$: các giá trị là 2 và $\frac{1}{8}$. Hàm số ngược làm ngược lại việc của cỗ máy; số nghịch đảo là một cỗ máy mới. Hãy yêu cầu học sinh kiểm tra một hàm số ngược bằng cách lấy hợp: $f\left(f^{-1}(x)\right)$ phải trả lại $x$.

### Một phép tịnh tiến có vẻ đi sai hướng

Đồ thị của $y = f(x - 2)$ là đồ thị của $y = f(x)$ dịch sang phải 2 đơn vị, không phải sang trái. Chương 2 giải thích điều này bằng một chiếc đèn được bật muộn hơn: hàm số mới đạt mỗi giá trị muộn hơn hàm số cũ 2 đơn vị. Chương này cũng chứng minh quy tắc bằng các điểm của đồ thị. Khi một học sinh còn băn khoăn, hãy hỏi đồ thị mới nhận ở đâu giá trị mà đồ thị cũ nhận tại 0.

### Giản ước một nhân tử chung và làm mất một lỗ hổng

Các hàm số $\frac{x^2 - 1}{x - 1}$ và $x + 1$ bằng nhau với mọi $x \ne 1$, nhưng hàm thứ nhất không có giá trị tại 1. Đồ thị của nó là một đường thẳng bị khuyết một điểm. Chương 11 đánh dấu những lỗ hổng như vậy bằng một vòng tròn nhỏ và yêu cầu tìm tập xác định trước mọi phép giản ước. Sự cẩn thận đó cũng xuất hiện trong Chương 12, ở đó việc nhân một bất phương trình với một biểu thức chưa biết dấu là nguồn gốc thường gặp của các đáp số sai.

## Dùng cuốn sách trong lớp học

Mỗi chương có năm mục, mỗi mục vừa với hai hay ba tiết học. Các câu hỏi “Tự kiểm tra” ở cuối mỗi mục là một phần mở đầu ngắn cho tiết học sau. Các bài tập một sao và hai sao là bài luyện tập cho mọi người. Các bài ba sao hợp với một nhóm cùng làm việc. Các câu hỏi “Cùng trao đổi” ở cuối mỗi chương dành cho thảo luận theo cặp hay cả lớp, và mỗi chương kết thúc bằng một dự án nhỏ mà học sinh có thể trình bày cho người khác.

Một chương trình vẽ đồ thị có ích sau khi vẽ phác, để kiểm tra, nhưng không phải trước đó. Cuốn sách yêu cầu các hình vẽ phác có đánh dấu các điểm chính, chứ không yêu cầu hình vẽ chính xác.
