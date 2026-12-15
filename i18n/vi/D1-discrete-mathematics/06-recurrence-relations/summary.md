---
title: Tóm tắt
source: content/D1-discrete-mathematics/06-recurrence-relations/summary.md
source_hash: "f1bb8c98"
translator: agent
reviewed_by: ""
---

- Nhiều đại lượng đếm tuân theo một hệ thức truy hồi: cắt một đối tượng cỡ $n$ thành một đối tượng nhỏ hơn và một phần nhỏ. Tháp Hà Nội cần $T_n = 2T_{n-1} + 1 = 2^n - 1$ bước (@prop:hanoi-moves), $n$ đường thẳng ở vị trí tổng quát tạo ra $L_n = L_{n-1} + n = 1 + n(n+1)/2$ miền (@prop:lines-regions), và số cách lát một dải $1 \times n$ bằng ô vuông và quân domino là $F_{n+1}$ (@prop:rec-square-domino).
- Một hệ thức truy hồi tuyến tính cấp $k$ với hệ số hằng cho $a_n$ bằng $c_1 a_{n-1} + \dots + c_k a_{n-k} + f(n)$ (@def:linear-recurrence). $k$ số hạng đầu xác định nghiệm, và khi $f = 0$, tổng và bội của các nghiệm là nghiệm (@prop:rec-solutions).
- Đa thức đặc trưng là $x^k - c_1 x^{k-1} - \dots - c_k$ (@def:recurrence-characteristic-polynomial), và $r^n$ là một nghiệm khi và chỉ khi $r$ là một nghiệm của đa thức đó (@prop:rec-geometric-solution). Với $k$ nghiệm phân biệt, các nghiệm là $b_1 r_1^n + \dots + b_k r_k^n$ (@thm:distinct-roots-solution); các nghiệm của đa thức có thể là số phức.
- Một nghiệm $r$ bội $m$ đóng góp $q(n) r^n$ với một đa thức $q$ bậc nhỏ hơn $m$ (@thm:repeated-roots-solution). Chứng minh tách từng nghiệm một với $(\Delta_r a)_n = a_{n+1} - r a_n$ (@lem:rec-peel, @lem:rec-step).
- Khi có thêm một số hạng $f(n)$, mọi nghiệm là một nghiệm riêng cộng với một nghiệm thuần nhất (@thm:inhomogeneous-solution). Với $f(n) = Q(n) s^n$, hãy thử $n^m q(n) s^n$, trong đó $m$ là bội của $s$ như một nghiệm (@prop:rec-particular). Khớp các giá trị ban đầu sau cùng.
- Tỉ số vàng $\phi = (1 + \sqrt{5})/2$ và $\psi = (1 - \sqrt{5})/2$ là các nghiệm của $x^2 - x - 1$ (@def:golden-ratio). Công thức Binet là $F_n = (\phi^n - \psi^n)/\sqrt{5}$ (@thm:binet), nên $F_n$ là số nguyên gần $\phi^n/\sqrt{5}$ nhất và $F_{n+1}/F_n - \phi = \psi^n / F_n$.
- Phương pháp nhân đôi nhanh tính $F_n$ trong khoảng $\log_2 n$ vòng từ $F_{2k} = F_k(2F_{k+1} - F_k)$ và $F_{2k+1} = F_k^2 + F_{k+1}^2$ (@prop:rec-doubling, @alg:fast-doubling). Công thức Binet trong `float64` sai lần đầu tại $n = 76$.
- Một số quy tắc không tuyến tính trở thành tuyến tính sau khi đổi dãy, chẳng hạn $b_n = \log a_n$ hoặc $b_n = 1/a_n$, hoặc đổi chỉ số, chẳng hạn $n = 2^j$ cho chia để trị. Một phỏng đoán từ các số hạng đầu cần được chứng minh (@pit:rec-guess).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\phi$ | tỉ số vàng $(1 + \sqrt{5})/2$ | @sec:binet |
| $\psi$ | nghiệm còn lại $(1 - \sqrt{5})/2$ của $x^2 - x - 1$ | @sec:binet |
