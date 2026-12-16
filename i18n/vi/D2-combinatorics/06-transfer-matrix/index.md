---
title: Hàm sinh hữu tỉ và phương pháp ma trận chuyển
source: content/D2-combinatorics/06-transfer-matrix/index.md
source_hash: "39fe30d4"
translator: agent
reviewed_by: ""
---

Một dải gồm 3 hàng và 4 cột ô vuông đơn vị có thể được phủ bởi các quân domino theo 11 cách. @fig:tfm-opening vẽ chúng. Với một dải 3 hàng và $n$ cột, các số đếm là $1, 3, 11, 41, 153, 571, \dots$ với $n = 0, 2, 4, \dots$, và mỗi số bằng bốn lần số đứng trước nó, trừ đi số đứng trước số đó. Quy tắc này từ đâu ra, và làm sao tìm ra nó cho 8 hàng, khi chưa thấy quy tắc nào?

::: figure fig:tfm-opening {fig=d2-tfm-opening width=1.0}
11 phép lát domino của một dải 3 hàng và 4 cột. Các quân domino dựng đứng được tô một màu và các quân nằm ngang được tô một màu khác. Mỗi phép lát, khi bị cắt giữa hai cột, có một số quân nằm ngang vắt qua nhát cắt, và hình mẫu của nhát cắt là trạng thái của ma trận chuyển ở @sec:tfm-tilings.
:::

Câu trả lời là cắt dải thành các cột và theo dõi những gì vắt qua mỗi nhát cắt. Chỉ có ít hình mẫu các quân domino vắt qua. Một phép lát là một hành trình qua các hình mẫu, mỗi cột một bước, và đếm các phép lát là đếm các hành trình trong một đồ thị nhỏ. A1 đã đếm các hành trình bằng các lũy thừa của ma trận kề, và chương này thêm hàm sinh của các hành trình. Nó là một phân thức có mẫu số $\det(I - xA)$, nên các số đếm thỏa mãn một hệ thức truy hồi tuyến tính, và trị riêng lớn nhất của $A$ cho tốc độ tăng của chúng.

Cùng phương pháp đó đếm các từ không có hai số một kề nhau, các phép tô màu của một chu trình, các phép lát của một bảng có độ rộng bất kỳ, và các từ tránh một mẫu cho trước. Với các mẫu, đồ thị các trạng thái là một ôtômat hữu hạn, và các phần chồng lên nhau của mẫu với chính nó cho hàm sinh của nó ở dạng đóng. Chương kết thúc bằng một trò chơi tung đồng xu trong đó mỗi mẫu đều có một mẫu tốt hơn, và bằng tốc độ tăng của tất cả các số đếm này.

## Mục tiêu

Học xong chương này, bạn có thể:

- nhận ra một hàm sinh hữu tỉ, và chứng tỏ rằng các hệ số của nó là một tựa đa thức khi các nghiệm của mẫu số là các căn của đơn vị, như trong việc đếm các cách trả tiền bằng đồng xu;
- viết hàm sinh của các hành trình trong một đồ thị có trọng số thành một thương của các định thức, và đếm các hành trình đóng bằng vết;
- lập một ma trận chuyển cho một bài toán đếm, chọn các trạng thái, và lấy hàm sinh từ nó;
- đếm các phép lát domino của một bảng độ rộng $m$ bằng một ma trận chuyển cỡ $2^m$;
- dựng ôtômat của một mẫu và tìm hàm sinh của các từ tránh mẫu đó từ đa thức tương quan của nó;
- đọc tốc độ tăng của một số đếm từ trị riêng lớn nhất của ma trận chuyển của nó.

## Kiến thức cần có

Từ A1 bạn cần [[adjacency-matrix|ma trận kề]] và việc đếm [[walk|hành trình]] bằng các lũy thừa của nó (Chương 3), [[determinant|định thức]] và quy tắc Cramer (Chương 7), và [[eigenvalue|trị riêng]], [[trace|vết]] và [[characteristic-polynomial|đa thức đặc trưng]] (Chương 8). Từ D1 bạn cần [[linear-recurrence|các hệ thức truy hồi tuyến tính]] (Chương 6) và [[ordinary-generating-function|hàm sinh]] cùng với phân thức đơn giản (Chương 7).
