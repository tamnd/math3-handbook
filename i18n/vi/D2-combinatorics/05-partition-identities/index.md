---
title: "Các đẳng thức phân hoạch: định lý số ngũ giác Euler và tích ba Jacobi"
source: content/D2-combinatorics/05-partition-identities/index.md
source_hash: "c51117de"
translator: agent
reviewed_by: ""
---

Số 8 có 22 phân hoạch. @fig:ptid-opening vẽ chúng thành các biểu đồ Ferrers, xếp theo số phần. Một phân hoạch có một phần, bốn phân hoạch có hai phần, và số phân hoạch có $1, 2, \dots, 8$ phần là $1, 4, 5, 5, 3, 2, 1, 1$. Đọc các biểu đồ theo cột thay vì theo hàng, thì cùng các số đó đếm các phân hoạch theo phần lớn nhất của chúng.

::: figure fig:ptid-opening {fig=d2-ptid-opening width=1.0}
22 phân hoạch của 8 dưới dạng biểu đồ Ferrers, mỗi phần là một hàng ô. Chúng được xếp theo số phần, từ 1 ở bên trái của hàng trên cùng đến 8 ở cuối, và màu đậm dần khi số phần tăng.
:::

D1 Chương 7 đếm các phân hoạch bằng tích vô hạn $\prod_j 1/(1 - q^j)$, và Chương 4 sắp xếp nó theo số phần. Chương này nghiên cứu các đẳng thức giữa các tích và các tổng như vậy. Đẳng thức đầu tiên là định lý số ngũ giác của Euler. Định lý nói rằng phần lớn các hệ số của $(1 - q)(1 - q^2)(1 - q^3) \cdots$ bằng 0, và các hệ số còn lại bằng $\pm 1$ tại các số ngũ giác $1, 2, 5, 7, 12, 15, \dots$. Chứng minh là một phép đối hợp của Franklin trên các phân hoạch thành các phần phân biệt, theo kiểu của Chương 1. Định lý cho một hệ thức truy hồi nhanh cho các số $p(n)$, và một hệ thức truy hồi lạ cho các tổng ước.

Định lý số ngũ giác là một trường hợp riêng của tích ba Jacobi, có thêm một biến thứ hai. Ta chứng minh nó bằng một song ánh của Wright, song ánh này cắt mỗi biểu đồ Ferrers bằng một hình chữ nhật. Các song ánh của Glaisher và Sylvester giải thích vì sao một số lớp phân hoạch có cùng số phần tử, và hình vuông Durfee chia một biểu đồ thành ba mảnh. Chương kết thúc với các đẳng thức Rogers-Ramanujan. Chúng dễ phát biểu như các đẳng thức khác, nhưng chứng minh của chúng cần các công cụ vượt ra ngoài chương này, nên ta phát biểu chúng và kiểm tra chúng bằng máy.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết hàm sinh của các lớp phân hoạch bằng các ký hiệu $q$-Pochhammer, và chứng minh các đẳng thức bằng cách cắt các biểu đồ Ferrers tại hình vuông Durfee;
- chạy các song ánh của Glaisher và Sylvester, và chứng minh rằng chúng là song ánh;
- chứng minh định lý số ngũ giác của Euler bằng phép đối hợp Franklin;
- tính $p(n)$ bằng hệ thức truy hồi của Euler trong khoảng $n^{3/2}$ bước, và tính các tổng ước bằng một hệ thức truy hồi cùng dạng;
- chứng minh tích ba Jacobi bằng song ánh của Wright, và suy ra từ nó định lý số ngũ giác và các đẳng thức của Gauss;
- phát biểu các đẳng thức Rogers-Ramanujan dưới dạng chuỗi và dưới dạng phân hoạch, và kiểm tra chúng bằng máy.

## Kiến thức cần có

Từ D1 bạn cần [[integer-partition|phân hoạch số nguyên]], [[formal-power-series|chuỗi lũy thừa hình thức]] và [[ordinary-generating-function|hàm sinh]] (Chương 7), và [[conjugate-partition|phân hoạch liên hợp]] (Chương 8). Từ Chương 1 bạn cần [[sign-reversing-involution|phép đối hợp đổi dấu]] và [[involution-principle|nguyên lý đối hợp]]. Từ Chương 4 bạn cần [[q-factorial|các q-giai thừa]] và hai tích của Euler trong [[q-binomial-theorem|định lý q-nhị thức]].
