---
title: Tóm tắt
source: content/D2-combinatorics/06-transfer-matrix/summary.md
source_hash: "e0b3a1bb"
translator: agent
reviewed_by: ""
---

- Một hàm sinh $P(x)/Q(x)$ mà mẫu số chỉ có các căn của đơn vị làm nghiệm có các hệ số là một tựa đa thức, một đa thức theo $n$ phụ thuộc vào số dư của $n$. Số cách trả $n$ bằng đồng xu và các phân hoạch thành nhiều nhất ba phần là các ví dụ.
- Với một ma trận vuông $A$, $\sum_n A^n x^n = (I - xA)^{-1}$, và mỗi phần tử là một thương của các định thức với mẫu số chung $Q(x) = \det(I - xA) = x^m p_A(1/x)$.
- Các hành trình đóng có đánh dấu điểm xuất phát có hàm sinh $-xQ'(x)/Q(x)$, chuỗi các vết của các lũy thừa của $A$. Các đẳng thức Newton cho các hệ số của $Q$ từ các vết, và hệ thức truy hồi của Faddeev và Le Verrier tính được chúng.
- Phương pháp ma trận chuyển đếm các đối tượng được dựng từng bước một như các hành trình trong một đồ thị có trọng số của các trạng thái. Các từ không có hai số một kề nhau, các phép tô màu của một đường đi và một chu trình, và các từ có các dãy liền độ dài lẻ là các ví dụ.
- Các phép lát domino của một bảng $m \times n$ là các hành trình đóng tại trạng thái rỗng trong một đồ thị gồm $2^m$ trạng thái nhát cắt. Với $m = 3$ hàm sinh là $(1 - x^2)/(1 - 4x^2 + x^4)$.
- Kasteleyn, Temperley và Fisher đã cho một tích các côsin để tính số phép lát của mỗi bảng, với 12.988.816 cho bàn cờ vua.
- Một ngôn ngữ chính quy, tập các từ được một ôtômat hữu hạn chấp nhận, có hàm sinh hữu tỉ với mẫu số $\det(I - xA)$.
- Ôtômat của một mẫu có các liên kết thất bại của Knuth, Morris và Pratt. Các từ tránh một mẫu $w$ độ dài $k$ có hàm sinh $c_w(x)/(x^k + (1 - qx) c_w(x))$, trong đó $c_w$ là đa thức tương quan.
- Thời gian chờ trung bình cho một mẫu là $q^k c_w(1/q)$, và quy tắc Conway cho tỉ lệ thắng trong trò chơi Penney, trong đó mỗi mẫu độ dài 3 đều có một nước đáp tốt hơn.
- Khi một lũy thừa nào đó của một ma trận không âm là dương, trị riêng lớn nhất $\rho$ của nó là đơn và trội, và các số đếm hành trình tăng như $\rho^n$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $c_{w}(x)$ | đa thức tương quan $c_w(x)$ của một từ $w$, tổng các $x^i$ trên các độ dịch $i$ mà tại đó $w$ khớp với chính nó | @sec:tfm-automata |
