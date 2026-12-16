---
title: "Các dự án lớn và bản thiết kế"
source: content/F4-formal-mathematics/10-large-projects/index.md
source_hash: "ffc6d085"
translator: agent
reviewed_by: ""
---

Chương 9 đã hình thức hóa một chương của một cuốn sách. Một người có thể làm việc đó trong vài tuần. Một định lý mà chứng minh của nó chiếm cả một bài báo dài, hoặc vài bài báo, cần nhiều hơn thế: nhiều người, nhiều tháng hoặc nhiều năm, và một kế hoạch cho phép họ làm việc cùng lúc mà không cản trở nhau. Chương này nói về những dự án như vậy. @fig:blue-opening cho thấy kế hoạch của một dự án như thế vào một ngày làm việc của nó: mỗi chấm là một định nghĩa hoặc một bổ đề, và màu của chấm cho biết công việc trên nó đã đi được bao xa.

::: figure fig:blue-opening {fig=f4-blue-opening width=1.0}
Đồ thị phụ thuộc của dự án PFR ở Mục 10.4 vào tối ngày 21 tháng 11 năm 2023, chín ngày sau khi bắt đầu. Đồ thị là đồ thị cuối cùng, với 94 nút; vào ngày đó bản thiết kế có 84 nút trong số này. Một đường nối mỗi nút với mỗi nút dùng nó, từ trái sang phải. Chấm xanh mòng két đã được chứng minh trong Lean, chấm xanh mòng két rỗng đã được phát biểu trong Lean, chấm xanh lam sẵn sàng để bắt đầu, và chấm xám chờ các nút khác. Dữ liệu lấy từ lịch sử của dự án.
:::

Mục 10.1 kể lịch sử của các chứng minh hình thức lớn, từ Automath tới giả thuyết Kepler. Mục 10.2 định nghĩa một bản thiết kế và đồ thị phụ thuộc của nó, và chứng minh rằng công việc trên một bản thiết kế luôn có thể tiếp tục cho tới khi xong hết. Các mục 10.3, 10.4 và 10.5 xem xét ba dự án trong Lean: Liquid Tensor Experiment, chứng minh giả thuyết PFR, và dự án về Định lý lớn Fermat. Mục 10.6 cho thấy bạn có thể tham gia một dự án như vậy thế nào.

## Mục tiêu

Học xong chương này, bạn có thể:

- kể tên các chứng minh hình thức lớn từ năm 1967 tới nay, cùng các hệ thống của chúng và bài học mà mỗi chứng minh để lại;
- đọc một bản thiết kế: các nút, đồ thị phụ thuộc và màu của các nút;
- viết một bản thiết kế cho một chương toán học, và sắp xếp các nút sao cho mỗi nút đứng sau các nút mà nó dùng;
- tìm các nút đã sẵn sàng lúc này, và lập kế hoạch công việc của nhiều người trên một bản thiết kế;
- nói Liquid Tensor Experiment, dự án PFR và dự án FLT đã được tổ chức thế nào, và chúng đã thay đổi những gì;
- nhận một nút của một dự án, chứng minh nó trên một nhánh, và đưa nó qua vòng duyệt.

## Kiến thức cần có

Bạn cần Chương 1 tới Chương 9 của cuốn sách này, cụ thể là `sorry` và `#print axioms` (@def:ide-sorry) và kế hoạch của một lần hình thức hóa ở Mục 9.1. Về toán, bạn cần đồ thị có hướng (@def:kcon-directed-graph) và thứ tự tô pô (@def:dig-topological-order) từ D3, hoặc bản tóm tắt ngắn về chúng ở Mục 10.2. Các mục 10.3 tới 10.5 nói về toán học nghiên cứu. Bạn không cần hiểu phần toán đó: chương này giải thích những gì nó cần, và điều chính là công việc đã được tổ chức ra sao.
