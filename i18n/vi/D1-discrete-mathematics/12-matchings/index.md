---
title: Cặp ghép
source: content/D1-discrete-mathematics/12-matchings/index.md
source_hash: "310bf996"
translator: agent
reviewed_by: ""
---

Một công ty có năm công nhân và năm công việc, và mỗi công nhân chỉ làm được một số công việc. Có thể giao cho mỗi công nhân một công việc, không có công việc nào được giao hai lần, hay không? Mỗi năm, một chương trình phân bổ bác sĩ cho bệnh viện cũng đặt ra một câu hỏi tương tự: hàng nghìn bác sĩ trẻ xếp hạng các bệnh viện, các bệnh viện xếp hạng các bác sĩ, và mỗi bác sĩ phải về một bệnh viện. Đây là những câu hỏi về cặp ghép: các tập cạnh của một đồ thị không có đầu mút chung. @fig:matching cho thấy một đồ thị gồm các công nhân và các công việc, cùng với một tập cặp lớn nhất.

::: figure fig:matching {fig=d1-matching width=0.45}
Một đồ thị hai phía với hai phía $X = \{x_1, \dots, x_5\}$ và $Y = \{y_1, \dots, y_5\}$. Bốn cạnh tô màu tạo thành một cặp ghép lớn nhất. Các đỉnh rỗng $x_5$ và $y_5$ không được phủ, và không cặp ghép nào phủ được cả mười đỉnh.
:::

Trước hết chương này hỏi khi nào một đồ thị hai phía có một cặp ghép phủ một phía. Định lý Hall cho câu trả lời: không tập đỉnh nào được có ít đỉnh kề hơn số phần tử của nó. Sau đó định lý Kőnig nói rằng cặp ghép lớn nhất có cỡ bằng cỡ của tập đỉnh nhỏ nhất chạm tới mọi cạnh. Các đường đi luân phiên giữa cạnh trong và cạnh ngoài một cặp ghép cho một thuật toán nhanh và một chứng minh rằng một cặp ghép là lớn nhất. Khi cả hai phía đều có thứ tự ưu tiên, thuật toán của Gale và Shapley tìm ra các cặp mà không hai người nào muốn phá vỡ. Mục cuối cùng phát biểu định lý Tutte, cho biết khi nào một đồ thị bất kỳ có một cặp ghép phủ mọi đỉnh.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm một cặp ghép lớn nhất và một phủ đỉnh nhỏ nhất của một đồ thị nhỏ, và dùng cái này để chứng minh cái kia là tối ưu;
- phát biểu và chứng minh định lý Hall, và dùng nó cho các đồ thị hai phía chính quy và các hình vuông Latin;
- chứng minh định lý Kőnig;
- tìm các đường tăng, chứng minh định lý Berge, và chạy thuật toán đường tăng;
- chạy thuật toán của Gale và Shapley, và chứng minh rằng nó cho một cặp ghép ổn định;
- dùng điều kiện Tutte để chứng minh rằng một đồ thị không có cặp ghép hoàn hảo.

## Kiến thức cần có

Bạn cần Chương 9: đồ thị, đồ thị hai phía (@def:bipartite-graph) và đồ thị chính quy (@def:graph-regular). Từ Chương 10 bạn cần đường đi, chu trình và thành phần liên thông, cùng sự kiện rằng một đồ thị là đồ thị hai phía đúng khi nó không có chu trình lẻ (@thm:bipartite-odd-cycle). Các chứng minh dùng [[strong-induction|quy nạp mạnh]] từ F1 và phép đếm bằng hai cách.
