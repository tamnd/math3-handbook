---
title: "Công thức tích phân Weyl và công thức đặc trưng Weyl"
source: content/G12-lie-groups/09-weyl-formulas/index.md
source_hash: "31609804"
translator: agent
reviewed_by: ""
---

Hãy lấy ngẫu nhiên một ma trận unita có hai hàng, và đánh dấu vết của nó như một điểm trong mặt phẳng. Làm điều này $500$ lần, rồi làm lại với các ma trận có ba hàng. @fig:wint-opening cho thấy hai đám mây điểm. Vết là tổng của $n$ trị riêng có giá trị tuyệt đối $1$, nên đám mây thứ nhất nằm trong hình tròn bán kính $2$ và đám mây thứ hai nằm trong hình tròn bán kính $3$.

::: figure fig:wint-opening {fig=g12-wint-opening width=1.0}
Các vết của $500$ ma trận ngẫu nhiên của $U(2)$, bên trái, và của $U(3)$, bên phải. Các đường tròn lớn có bán kính $2$ và $3$, và đường tròn nhỏ có bán kính $1$. Trung bình của $|\operatorname{tr} g|^2$ là $1$ với cả hai nhóm.
:::

Trung bình thì vết lớn đến mức nào? Trung bình của $|\operatorname{tr} g|^2$ là $1$ với cả hai nhóm. Trung bình của $|\operatorname{tr} g|^{10}$ là $42$ với $U(2)$ và $103$ với $U(3)$. Tại sao các trung bình này là số nguyên, và chúng đếm cái gì?

Chúng đếm các thành phần của các biểu diễn. Để tìm các thành phần đó, ta cần mọi biểu diễn bất khả quy của $U(n)$ và các đặc trưng của chúng. Chương này cho chúng với mỗi nhóm compact liên thông $G$. Công cụ là một tích phân. Theo Chương 8, các liên hợp của một xuyến tối đại $T$ lấp đầy $G$. Vậy tích phân của một hàm lớp trên $G$ là một tích phân trên $T$ với một hàm trọng số (Mục 9.2). Với $U(n)$, hàm này cho biết các trị riêng của một ma trận ngẫu nhiên tránh xa nhau như thế nào.

Mục 9.4 chứng minh công thức Weyl: mỗi đặc trưng bất khả quy là thương của hai tổng đan dấu trên nhóm Weyl. Mục 9.5 liệt kê các biểu diễn bất khả quy theo trọng cao nhất của chúng, và Mục 9.6 tìm số chiều của chúng. Với $U(n)$, các đặc trưng là các đa thức Schur, và ta có thể đọc một biểu diễn theo từng hàng từ một tam giác các số nguyên. Mục 9.8 tìm các trị riêng của toán tử Laplace của $G$ và dựng các biểu diễn như các không gian hàm trên $G$. Trong Mục 9.9, máy tính tách các tích tensor.

A9 có các công thức cho đặc trưng và số chiều, với một chứng minh từ đại số. Ở đây chúng đến từ nhóm. Mục 9.6 so sánh hai chứng minh.

## Mục tiêu

Sau chương này, bạn có thể:

- viết tích phân của một hàm lớp thành một tích phân trên một xuyến tối đại;
- tìm mật độ của các trị riêng của một ma trận ngẫu nhiên trong một nhóm cổ điển;
- liệt kê các biểu diễn bất khả quy của một nhóm compact liên thông theo trọng cao nhất của chúng;
- tính các đặc trưng, các số chiều và các trọng cùng với bội;
- thu hẹp một biểu diễn của $U(n)$ lên $U(n-1)$ và đếm bằng các mẫu;
- tìm các trị riêng của toán tử Casimir;
- tách một tích tensor thành các biểu diễn bất khả quy bằng tay và bằng máy tính.

## Kiến thức cần có

Các Chương 5 đến 8: độ đo Haar, các biểu diễn của $SU(2)$, định lý Peter-Weyl và các xuyến tối đại. Từ A9, các Chương 7, 8 và 12: hệ nghiệm, nhóm Weyl và đồng nhất thức mẫu thức.
