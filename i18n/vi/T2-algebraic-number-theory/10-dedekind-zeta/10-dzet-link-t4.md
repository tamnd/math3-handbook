---
title: "Liên kết: các đường cong eliptic"
source: content/T2-algebraic-number-theory/10-dedekind-zeta/10-dzet-link-t4.md
source_hash: "c1558d1d"
translator: agent
reviewed_by: ""
---

Mục này dành cho độc giả của T4, tập về các đường cong eliptic. Các chương sau không phụ thuộc vào nó. Công thức số lớp có một người họ hàng nổi tiếng ở đó, mà chưa ai chứng minh được trong trường hợp tổng quát.

## Cùng hình dạng cho một đường cong {#sec:dzet-link-curves link=T4}

Một đường cong eliptic $E$ trên $\mathbb{Q}$ được cho bởi một phương trình $y^2 = x^3 + ax + b$, và các điểm hữu tỉ của nó tạo thành một nhóm abel hữu hạn sinh. Số các điểm của nó modulo các số nguyên tố $p$ đi vào một tích Euler $L(E, s)$, như sự phân rã của $p$ đi vào $\zeta_K(s)$. Ở đây điểm đáng quan tâm là $s = 1$.

Birch và Swinnerton-Dyer đã so sánh các phép đếm modulo $p$ với hạng của nhóm, cho nhiều đường cong trên một máy tính. Họ đưa ra giả thuyết rằng $L(E, s)$ có tại $s = 1$ một không điểm có cấp bằng hạng [@birch1965]. Giả thuyết đầy đủ cũng cho hệ số dẫn đầu [@silverman2009]. Các số hạng của nó đứng cạnh các số hạng của @eq:dzet-at-zero:

| trường số $K$ | đường cong eliptic $E$ |
| --- | --- |
| $\zeta_K(s)$ tại $s = 0$ | $L(E, s)$ tại $s = 1$ |
| nhóm các phần tử khả nghịch $\mathcal{O}_K^\times$ | nhóm các điểm hữu tỉ $E(\mathbb{Q})$ |
| cấp của không điểm: hạng $r_1 + r_2 - 1$ | cấp của không điểm: hạng của $E(\mathbb{Q})$ |
| số điều chỉnh $R_K$ | một số điều chỉnh, từ độ cao của các điểm |
| số lớp $h_K$ | cấp của một nhóm được phỏng đoán là hữu hạn |
| phép chia cho $w_K$, số các phần tử khả nghịch có cấp hữu hạn | phép chia cho bình phương của số các điểm có cấp hữu hạn |

Ở phía đường cong có thêm hai nhân tử nữa, độ dài của một chu kỳ và một số nguyên cho mỗi số nguyên tố trong một tập hữu hạn.

Với trường số, mỗi dòng là một định lý. Với đường cong, tính đến tháng 12 năm 2026, ngay cả tính hữu hạn ở dòng thứ năm cũng chưa có chứng minh nào đã được bình duyệt trong trường hợp tổng quát. Một bản thảo của OpenAI, đề ngày 19 tháng 12 năm 2026, tuyên bố điều đó cho mọi đường cong eliptic trên một trường số [@openai2026dd]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó.
