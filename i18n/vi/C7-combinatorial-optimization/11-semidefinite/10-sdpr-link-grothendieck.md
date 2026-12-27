---
title: "Liên hệ: bất đẳng thức Grothendieck và các bài toán quy hoạch rộng hơn"
source: content/C7-combinatorial-optimization/11-semidefinite/10-sdpr-link-grothendieck.md
source_hash: "25b2aaed"
translator: agent
reviewed_by: ""
---

Ba tập khác dùng vectơ thay cho dấu. Các chương sau không phụ thuộc vào mục này.

## Vectơ và dấu trong P8, D14 và C32 {#sec:sdpr-link-signs link=P8,D14}

Trong Mục 11.6, ma trận phải nửa xác định dương. Bây giờ hãy lấy một ma trận thực bất kỳ có $m$ hàng và $n$ cột, và chọn các dấu $x_i$ cho các hàng và $y_j$ cho các cột. Bất đẳng thức Grothendieck nói rằng có một hằng số $K$, như nhau với mọi cỡ và mọi ma trận, sao cho
$$ \max_{\lVert u_i \rVert = \lVert v_j \rVert = 1} \sum_{i,j} a_{ij} \, u_i \cdot v_j \le K \max_{x_i, y_j = \pm 1} \sum_{i,j} a_{ij} \, x_i y_j . $$
Trong một chứng minh, các vectơ được biến đổi trước khi dùng mặt phẳng ngẫu nhiên, để arcsin trong @eq:sdpr-arcsine trở thành tuyến tính. Điều này cho một thuật toán cho chuẩn lát cắt (cut norm) của một ma trận [@alonnaor2006]. Bất đẳng thức này là một chủ đề của tập về xác suất nhiều chiều (P8).

Tập về độ phức tạp tính toán (D14) giải thích phía bên kia: vì sao một bài toán có thể khó giải trong phạm vi một thừa số nào đó, và giả thuyết trò chơi duy nhất nói chính xác điều gì.

Ta cũng có thể đòi hỏi rằng tích của bốn dấu, hoặc của sáu dấu, có các tính chất như tích của các dấu thật, và mỗi bước cho một bài toán quy hoạch nửa xác định lớn hơn với một cận tốt hơn. Đó là các tổng bình phương. Một bài toán quy hoạch khác với các vectơ cho số theta (theta number), một cận cho các tập độc lập và các cách tô màu, và cận này chính xác với các đồ thị hoàn hảo. Tập về các bài toán quy hoạch nửa xác định (C32) đi tiếp từ đây.
