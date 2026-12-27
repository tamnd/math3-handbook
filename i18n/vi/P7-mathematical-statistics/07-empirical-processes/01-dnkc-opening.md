---
title: "Khoảng cách lớn nhất giữa hai mẫu"
source: content/P7-mathematical-statistics/07-empirical-processes/01-dnkc-opening.md
source_hash: "e5943150"
translator: agent
reviewed_by: ""
---

Giả sử cả hai mẫu trong @fig:dnkc-two-samples đến từ cùng một phân phối liên tục. Khi đó cả $100$ giá trị đều khác nhau với xác suất $1$, và khoảng cách lớn nhất chỉ phụ thuộc vào thứ tự của chúng. Mỗi cách trong $\binom{100}{50}$ cách dành $50$ trong số các vị trí đã xếp thứ tự cho mẫu thứ nhất có cùng một xác suất. Vậy phân phối của khoảng cách lớn nhất như nhau với mọi phân phối liên tục, và việc tìm phân phối này là một bài toán đếm. Mục 7.5 thực hiện phép đếm: xác suất để khoảng cách ít nhất là $14/50$ bằng $0.0392$. Điều này hiếm khi xảy ra, nhưng không chứng minh được rằng hai phân phối khác nhau.

Một phân phối giới hạn cho $0.0397$, gần như cùng một số. Đối với khoảng cách $k/n$ của hai mẫu cỡ $n$, phân phối giới hạn chỉ dùng $x = \frac kn \sqrt{n/2}$, ở đây $x = 1.4$. Phân phối này cũng dùng được cho hai mẫu có cỡ khác nhau và cho việc so sánh một mẫu với một phân phối cho trước.

Phân phối giới hạn này từ đâu mà có? Tại một điểm $t$, ta áp dụng được định lý giới hạn trung tâm cho $\sqrt n \, (F_n(t) - F(t))$, và tại hữu hạn điểm, ta áp dụng được định lý cho các vectơ. Nhưng khoảng cách lớn nhất cần đến vô hạn điểm. Còn lại hai câu hỏi:

1. Khi nào các trung bình $P_n f$ hội tụ đến $P f$ đều trên một lớp vô hạn các hàm $f$? Một ví dụ là lớp gồm các hàm $\mathbf{1}_{(-\infty, t]}$.
2. Khi nào toàn bộ hàm $f \mapsto \sqrt n \, (P_n f - P f)$ hội tụ theo phân phối, để giá trị lớn nhất của hàm này cũng hội tụ?

Các Mục 7.2 đến 7.4 trả lời hai câu hỏi này cho những lớp có số phủ nhỏ.

::: check chk:dnkc-opening
1. Hai mẫu cỡ $2$ từ cùng một phân phối liên tục có sáu thứ tự đồng khả năng. Với bao nhiêu thứ tự trong số đó, khoảng cách lớn nhất bằng $1$?
2. Vì sao lập luận về thứ tự không còn đúng đối với một phân phối có bước nhảy?
3. Giá trị $x$ nào ứng với $n = 200$ và khoảng cách $28/200$?
:::
