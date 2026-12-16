---
title: Tóm tắt
source: content/S22-statistics/06-correlation/summary.md
source_hash: "9e4b92c9"
translator: agent
reviewed_by: ""
---

1. Một biểu đồ phân tán của các cặp $(x_i, y_i)$ cho thấy hướng, dạng và độ mạnh của một mối liên hệ. Trong một liên hệ thuận, các giá trị lớn của $x$ đi cùng các giá trị lớn của $y$. Trong một liên hệ nghịch, các giá trị lớn của $x$ đi cùng các giá trị nhỏ của $y$.
2. Hệ số tương quan là trung bình của các tích điểm z, $r = \frac{1}{n} \sum z_{x,i} z_{y,i}$. Một công thức thứ hai là $r = \frac{\frac{1}{n} \sum x_i y_i - \bar{x}\bar{y}}{\sigma_x \sigma_y}$. Số $r$ không có đơn vị.
3. Luôn có $-1 \le r \le 1$. Giá trị $r = 1$ xảy ra khi và chỉ khi các điểm nằm trên một đường thẳng đi lên, và $r = -1$ khi và chỉ khi chúng nằm trên một đường thẳng đi xuống.
4. Đổi đơn vị không làm thay đổi $r$, trừ việc một thừa số âm làm đổi dấu của nó. Đổi chỗ $x$ và $y$ không làm thay đổi $r$. Giá trị của $r$ không phải là hệ số góc của đám mây điểm.
5. Số $r$ chỉ đo mức gần với một đường thẳng. Các điểm trên một đường cong có thể có $r = 0$, và các biểu đồ có hình dạng khác nhau có thể có cùng $r$. Hãy nhìn biểu đồ trước.
6. Một điểm có ảnh hưởng làm $r$ thay đổi nhiều. Hãy báo cáo $r$ khi có nó và khi không có nó, và không bao giờ bỏ một điểm mà không có lý do.
7. Một tương quan sinh thái, tức tương quan của các trung bình nhóm, thường mạnh hơn tương quan của từng người, và có thể có dấu ngược lại.
8. Một tương quan không chứng minh được quan hệ nhân quả. Nó có thể đến từ một nguyên nhân theo chiều này hoặc chiều kia, từ một biến gây nhiễu, hoặc từ sự ngẫu nhiên. Một thí nghiệm có đối chứng ngẫu nhiên hóa có thể chỉ ra một nguyên nhân.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $r$ | hệ số tương quan của một dãy các cặp | @sec:crr-coefficient |
| $\sigma_x$ | độ lệch chuẩn của các giá trị $x$ của các cặp | @sec:crr-association |
