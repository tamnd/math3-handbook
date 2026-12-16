---
title: Tóm tắt
source: content/S21-counting-and-probability/08-given-information/summary.md
source_hash: "ad8f1361"
translator: agent
reviewed_by: ""
---

1. Khi ta biết rằng một biến cố $B$ đã xảy ra, $B$ trở thành không gian mẫu mới. Với các kết quả đồng khả năng, xác suất của $A$ khi biết $B$ là $\frac{|A \cap B|}{|B|}$.
2. Tổng quát, xác suất có điều kiện của $A$ khi biết $B$ là $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$, với $P(B) > 0$. Với một bảng tần số, hãy chia số trong ô cho tổng của điều kiện.
3. Với một điều kiện $B$ cố định, các xác suất có điều kiện tuân theo mọi quy tắc của xác suất, chẳng hạn $P(A^{c} \mid B) = 1 - P(A \mid B)$.
4. $P(A \mid B)$ không phải là $P(A \cap B)$. Hãy hỏi toàn thể là gì: nhóm $B$, hay tất cả mọi người.
5. Công thức nhân là $P(A \cap B) = P(A) \cdot P(B \mid A)$. Trên một sơ đồ cây, các nhánh của giai đoạn thứ hai mang các xác suất có điều kiện, và một đường đi có xác suất bằng tích các nhánh của nó.
6. Với ba biến cố, $P(A \cap B \cap C) = P(A) \cdot P(B \mid A) \cdot P(C \mid A \cap B)$. Khi rút không hoàn lại, các thừa số thay đổi từ lần rút này sang lần rút khác.
7. Với một phân hoạch $B_1, \dots, B_k$ của $\Omega$, công thức xác suất toàn phần cho $P(A) = \sum_i P(B_i) \cdot P(A \mid B_i)$: cộng các đường đi của cây kết thúc ở $A$. Đó là một trung bình có trọng số, chứ không phải một trung bình đơn giản.
8. Nói chung $P(A \mid B)$ và $P(B \mid A)$ là hai số khác nhau. Chúng liên hệ với nhau bởi $P(A \mid B) \cdot P(B) = P(B \mid A) \cdot P(A)$, và Chương 10 xây dựng công thức Bayes trên đẳng thức này.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $P(A \mid B)$ | xác suất có điều kiện của $A$ khi biết $B$ | @sec:cnd-definition |
