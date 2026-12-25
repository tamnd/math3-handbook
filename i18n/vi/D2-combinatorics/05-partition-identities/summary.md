---
title: Tóm tắt
source: content/D2-combinatorics/05-partition-identities/summary.md
source_hash: "df583d0a"
translator: agent
reviewed_by: ""
---

- Các tích của các thừa số $1/(1 - q^j)$ và $1 + q^j$ đếm các phân hoạch có các phần thuộc một tập và các phân hoạch có các phần phân biệt. Ký hiệu $q$-Pochhammer $(a; q)_n$ viết chúng ở dạng ngắn, và $(-q; q)_\infty = 1/(q; q^2)_\infty$ nói rằng các phân hoạch thành các phần lẻ và thành các phần phân biệt nhiều như nhau.
- Các phân hoạch có nhiều nhất $k$ phần có chuỗi $1/(q)_k$, theo phép liên hợp. Cắt một biểu đồ tại hình vuông Durfee của nó cho $\sum_d q^{d^2}/(q)_d^2 = 1/(q; q)_\infty$.
- Ánh xạ $G_k$ của Glaisher là một song ánh từ các phân hoạch không có phần nào chia hết cho $k$ đến các phân hoạch trong đó không phần nào xuất hiện từ $k$ lần trở lên. Ánh xạ của Sylvester từ các phần lẻ sang các phần phân biệt biến số các phần khác nhau thành số các dãy liền.
- Định lý số ngũ giác: $(q; q)_\infty = \sum_k (-1)^k q^{k(3k-1)/2}$, một tổng trên các số ngũ giác mở rộng.
- Phép đối hợp Franklin trên các phân hoạch thành các phần phân biệt chuyển phần nhỏ nhất lên đường dốc hoặc chuyển đường dốc thành một phần nhỏ nhất mới. Nó đổi tính chẵn lẻ của số phần, và các điểm bất động của nó có kích thước ngũ giác.
- Hệ thức truy hồi của Euler: $p(n) = p(n - 1) + p(n - 2) - p(n - 5) - p(n - 7) + \dots$, với khoảng $1.6 \sqrt{n}$ số hạng.
- Cùng tích đó cho một hệ thức truy hồi cho tổng ước $\sigma(n)$ với cùng các dấu, trong đó một số hạng $\sigma(0)$ được đọc là $n$.
- Tích ba Jacobi: $\prod (1 - q^{2n})(1 + x q^{2n-1})(1 + x^{-1} q^{2n-1}) = \sum_k x^k q^{k^2}$. Song ánh của Wright chứng minh nó bằng cách cắt một hình chữ nhật khỏi một biểu đồ.
- Định lý số ngũ giác và hai đẳng thức của Gauss là các trường hợp riêng của tích ba.
- Đẳng thức Rogers-Ramanujan thứ nhất: các phân hoạch có các phần hơn kém nhau ít nhất 2 nhiều như các phân hoạch thành các phần đồng dư với $\pm 1$ theo modulo 5. Đẳng thức thứ hai thêm điều kiện các phần ít nhất là 2, và dùng các phần $\pm 2$ theo modulo 5.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $(a;q)_n$ | ký hiệu $q$-Pochhammer $(a;q)_n$, tích của $n$ thừa số $1 - a q^i$ với $0 \le i < n$ | @sec:ptid-generating-functions |
