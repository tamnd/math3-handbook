---
title: "Định lý Siegel và định lý Siegel-Walfisz"
source: content/T3-analytic-number-theory/08-siegel-walfisz/index.md
source_hash: "9301191b"
translator: agent
reviewed_by: ""
---

Chương 5 chia các số nguyên tố một cách công bằng: mỗi lớp $a$ modulo $q$ với $\gcd(a, q) = 1$ được phần $\frac{1}{\varphi(q)}$ của chúng. Nhưng định lý đó cố định $q$ trước, rồi mới cho $x$ tăng. Nhiều bài toán không thể chờ như vậy. Chúng cần các số nguyên tố trong các lớp modulo $q = 1000$ hoặc $q = \log^5 x$ ngay khi $x$ lớn đến mức ấy.

::: figure fig:ansg-opening {fig=t3-ansg-opening width=0.95}
Hàm $\psi(x; 163, a)$ trừ đi phần chia $\frac{x}{162}$ của nó, với cả $162$ lớp $a$ và $10^3 \le x \le 10^6$ (các đường mảnh). Đường đậm là lớp $a = 1$, và các đường nét đứt là $\pm \sqrt x$. Ở đây không lớp nào ra khỏi miền giữa các đường nét đứt.
:::

So với $x$, số $q$ có thể lớn đến mức nào nếu ta muốn các phần bằng nhau với một sai số nhỏ? Kết quả tính toán trong @fig:ansg-opening tốt hơn rất nhiều so với những gì người ta chứng minh được. Chứng minh có một trở ngại, đó là không điểm ngoại lệ của Chương 6. Năm 1935, Siegel tìm ra cách đẩy không điểm này ra xa $1$, nhưng với một hằng số mà chứng minh của ông không cho phép ta tính.

## Mục tiêu

Sau chương này bạn có thể:

- viết $\psi(x; q, a)$ với số hạng chính, số hạng của một không điểm ngoại lệ và một sai số, với $q$ tới $e^{\sqrt{\log x}}$;
- chứng minh cận dưới của Siegel $L(1, \chi) \ge C(\varepsilon) q^{-\varepsilon}$ bằng tích của bốn hàm L;
- nói vì sao hằng số $C(\varepsilon)$ không hữu hiệu, và điều này có ý nghĩa gì đối với một định lý dùng nó;
- chứng minh định lý Siegel và Walfisz với $q \le (\log x)^A$ và sử dụng nó;
- chuyển một cận của $L(1, \chi)$ thành một cận của số lớp;
- đếm số cách viết một số thành tổng của một số nguyên tố và một số không có ước chính phương.

## Kiến thức cần có

Chương này dùng cận của $L(s, \chi)$ với $\sigma > 0$ từ Chương 4 và các số $r(n) = \sum_{d \mid n} \chi(d)$ từ Mục 5.4. Từ Chương 6, ta dùng miền không chứa không điểm cùng với [[exceptional-zero|không điểm ngoại lệ]] của nó, và từ Chương 7, công thức tường minh cho $\psi(x, \chi)$. Từ N5, bạn cần cận Cauchy cho các hệ số Taylor.

Như trước, $\log$ là lôgarit tự nhiên, $p$ là một số nguyên tố, $s = \sigma + it$, và $\chi_0$ là đặc trưng chính. Hàm $\psi(x; q, a)$ là tổng của $\Lambda(n)$ theo các $n \le x$ với $n \equiv a \pmod q$. Các hàm $\theta(x; q, a)$ và $\pi(x; q, a)$ là tổng của $\log p$ và số các số nguyên tố $p \le x$ trong lớp này. Một số hằng số của chương này không thể tính được từ các chứng minh, và mỗi lần như vậy ta đều nói rõ.
