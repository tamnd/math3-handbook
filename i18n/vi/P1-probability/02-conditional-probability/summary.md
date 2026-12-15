---
title: Tóm tắt
source: content/P1-probability/02-conditional-probability/summary.md
source_hash: "1738ca29"
translator: agent
reviewed_by: ""
---

- Với một biến cố $B$ có $\mathbb{P}(B) > 0$, xác suất có điều kiện của $A$ khi biết $B$ là $\mathbb{P}(A \mid B) = \mathbb{P}(A \cap B)/\mathbb{P}(B)$ (@def:conditional-probability). Như một hàm của $A$, nó là một độ đo xác suất mới, tập trung trên $B$ (@thm:conditional-is-probability).
- Quy tắc nhân viết xác suất của một giao thành một tích các xác suất có điều kiện (@prop:cp-multiplication-rule). Đó là quy tắc của sơ đồ cây.
- Với một phân hoạch hữu hạn hoặc đếm được $B_1, B_2, \dots$, công thức xác suất toàn phần cho $\mathbb{P}(A) = \sum_i \mathbb{P}(A \mid B_i) \, \mathbb{P}(B_i)$ (@thm:total-probability), và công thức Bayes chuyển $\mathbb{P}(A \mid B_j)$ thành $\mathbb{P}(B_j \mid A)$ (@thm:bayes).
- $\mathbb{P}(A \mid B)$ và $\mathbb{P}(B \mid A)$ trả lời hai câu hỏi khác nhau. Một xét nghiệm ít sai sót vẫn có thể cho phần lớn là dương tính giả khi bệnh hiếm gặp. Các số đếm cho 1000 người làm điều này hiện rõ.
- Các biến cố $A$ và $B$ độc lập khi $\mathbb{P}(A \cap B) = \mathbb{P}(A) \, \mathbb{P}(B)$ (@def:independent-events-general). Một họ biến cố độc lập toàn phần khi quy tắc tích đúng cho mọi họ con hữu hạn (@def:mutually-independent). Tính độc lập từng đôi yếu hơn (@prop:pairwise-not-mutual).
- Phần bù của các biến cố độc lập toàn phần cũng độc lập toàn phần (@prop:cp-independent-complements).
- Vô hạn lần tung độc lập một đồng xu có một mô hình (@thm:cp-coin-tossing). Trong mô hình đó, với xác suất 1, mặt ngửa đầu tiên xuất hiện sau hữu hạn lần tung.
- Giới hạn trên của dãy biến cố, $\limsup A_n = \bigcap_m \bigcup_{n \ge m} A_n$, là biến cố có vô hạn biến cố $A_n$ xảy ra (@def:limsup-events).
- Bổ đề thứ nhất của Borel và Cantelli: nếu $\sum \mathbb{P}(A_n) < \infty$ thì $\mathbb{P}(\limsup A_n) = 0$ (@thm:borel-cantelli-first). Bổ đề thứ hai: nếu các $A_n$ độc lập toàn phần và $\sum \mathbb{P}(A_n) = \infty$ thì $\mathbb{P}(\limsup A_n) = 1$ (@thm:borel-cantelli-second).
- Các câu đố về ba cánh cửa, về hai đứa trẻ và về công tố viên chỉ có câu trả lời sau khi ta viết ra mô hình. Cách ta biết được một thông tin là một phần của mô hình.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{P}(A \mid B)$ | xác suất có điều kiện của $A$ khi biết $B$ | @sec:cp-conditioning |
| $\limsup_{n \to \infty} A_n$ | giới hạn trên của dãy biến cố $A_n$, biến cố có vô hạn biến cố trong dãy xảy ra | @sec:cp-borel-cantelli |
