---
title: Tóm tắt
source: content/D4-probabilistic-method/02-alterations/summary.md
source_hash: "0c52d2b2"
translator: agent
reviewed_by: ""
---

- Phương pháp xóa chọn một đối tượng ngẫu nhiên mà trung bình có vài phần xấu, rồi thay đổi đối tượng đó để loại bỏ chúng. Trung bình của các phần xấu chặn chi phí của thay đổi.
- Xóa một đỉnh khỏi mỗi tập $k$ phần tử đơn sắc của một cách tô ngẫu nhiên cho $R(k, k) > n - \binom{n}{k} 2^{1 - \binom{k}{2}}$ với mọi $n$, và do đó $R(k, k) > (1 + o(1)) k \, 2^{k/2} / e$. Cận này tốt hơn phương pháp mômen bậc nhất một thừa số $\sqrt{2}$.
- Một tập ngẫu nhiên với $p = 1/d$, sau khi xóa một đầu mút của mỗi cạnh bên trong, cho $\alpha(G) \ge n/(2d)$. Cận của Caro và Wei tốt hơn, nhưng chứng minh bằng phép xóa mở rộng được cho siêu đồ thị.
- Số chu trình độ dài $\ell$ trung bình trong $G(n, p)$ là $n^{\underline{\ell}} \, p^\ell / (2 \ell)$. Xóa các chu trình ngắn cho định lý Erdős về chu vi vòng, và cho các đồ thị có chu vi vòng lớn hơn $g$ với khoảng $n^{1 + 1/(g - 1)}/6$ cạnh.
- Một tập ngẫu nhiên với $p = \ln(\delta + 1)/(\delta + 1)$ và một bước sửa cho $\gamma(G) \le n (1 + \ln(\delta + 1))/(\delta + 1)$. Phương pháp tham lam đạt cận này sai khác một đỉnh, và cận này chặt sai khác một thừa số $1 + o(1)$.
- Công thức Euler cho $\operatorname{cr}(G) \ge m - 3n + 6$. Áp dụng cho một đồ thị con cảm sinh ngẫu nhiên, nó cho bổ đề giao cắt $\operatorname{cr}(G) \ge m^3 / (64 n^2)$ với $m \ge 4n$. Bổ đề giao cắt cho cận $4 (\lvert P \rvert \lvert L \rvert)^{2/3} + 4 \lvert P \rvert + \lvert L \rvert$ cho số liên thuộc giữa điểm và đường thẳng, và cận này chặt sai khác một thừa số hằng.
- Các từ ngẫu nhiên, sau khi xóa các cặp gần nhau, cho một mã nhị phân độ dài $n$ với khoảng cách nhỏ nhất $d$ và ít nhất $2^{n - 1} / V(n, d - 1)$ từ.
- Phép xóa cho $R(3, k) \ge c (k / \ln k)^{3/2}$, trong khi giá trị thực có bậc $k^2 / \ln k$. Phương pháp này trả giá cho mỗi biến cố xấu, và bổ đề địa phương của Chương 5 làm tốt hơn khi các biến cố xấu gần như độc lập.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\gamma(G)$ | số thống trị của một đồ thị $G$, kích thước nhỏ nhất của một tập thống trị | @sec:altr-dominating |
| $\operatorname{cr}(G)$ | số giao cắt của một đồ thị $G$, số giao điểm nhỏ nhất trong một hình vẽ tốt của $G$ | @sec:altr-crossing |
| $H(n)$ | số giao điểm trong các hình vẽ của Hill cho $K_n$, khoảng $n^4/64$ | @sec:altr-crossing |
| $I(P, L)$ | số liên thuộc giữa một tập $P$ các điểm và một tập $L$ các đường thẳng hoặc đường cong | @sec:altr-crossing |
| $V(n, r)$ | số từ trong $\{0, 1\}^n$ có khoảng cách Hamming tới một từ cố định không vượt quá $r$ | @sec:altr-codes |
