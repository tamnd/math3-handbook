---
title: Bài tập
source: content/N1-calculus/03-completeness/exercises.md
source_hash: "4eeecb4a"
translator: agent
reviewed_by: ""
---

::: exercise exr:cpl-recursions {level=1}
Chứng minh mỗi dãy sau đơn điệu và bị chặn, rồi tìm giới hạn của nó. Làm theo ba bước của @ex:cpl-sqrt-recursion.

1. $a_1 = 1$ và $a_{n+1} = (a_n + 6)/3$.
2. $a_1 = 0$ và $a_{n+1} = \sqrt{6 + a_n}$.
3. $a_1 = \tfrac12$ và $a_{n+1} = a_n^2$.
:::

::: exercise exr:cpl-divergence {level=1}
Chứng minh mỗi dãy sau phân kỳ. Tìm hai dãy con có giới hạn khác nhau, hoặc một dãy con không bị chặn.

1. $a_n = (-1)^n \, n / (n + 1)$.
2. $a_n = \cos(2 n \pi / 3)$.
3. $a_n = \sin(n \pi / 4) + 1/n$.
4. $a_n = n \sin^2(n \pi / 2)$.
:::

::: exercise exr:cpl-limsup-compute {level=1}
Với mỗi dãy sau, tìm $\sup_n a_n$, $\inf_n a_n$, $\limsup a_n$ và $\liminf a_n$. Cho biết cận trên đúng và cận dưới đúng có phải là số hạng của dãy hay không.

1. $a_n = (-1)^n (2 - 1/n)$.
2. $a_n = (-1)^{n(n+1)/2}$.
3. $a_n = r_n (1 + 1/n)$, trong đó $r_n \in \{0, 1, 2\}$ là số dư khi chia $n$ cho 3.
:::

::: exercise exr:cpl-cauchy-check {level=1}
Dùng @def:cauchy-sequence, hoặc @prop:cpl-geometric-steps, để xác định dãy nào là dãy Cauchy.

1. $a_n = (n + 1)/n$.
2. $a_n = (-1)^n$.
3. $a_n = \sum_{k=1}^{n} 1/k!$. Dùng $(n+1)! \ge 2^n$.
4. $a_n = \sum_{k=1}^{n} 1/\sqrt{k}$.
:::

::: exercise exr:cpl-e-variants {level=2}
Tìm mỗi giới hạn sau từ @def:euler-number và các quy tắc tính giới hạn.

1. $(1 + 1/n)^{2n}$.
2. $(1 + 1/n)^{n + 5}$.
3. $(1 - 1/n)^n$. Viết $1 - 1/n = (n - 1)/n$ và so sánh với $f_{n-1}$.
4. $(1 + 1/(2n))^n$. Bình phương nó, và dùng @exr:seq-root-limit.
:::

::: exercise exr:cpl-e-bounds {level=2}
1. Dùng $e_n < e < f_n$ để chứng minh $2.5 < e < 3$. Bạn cần $n$ nào cho mỗi cận?
2. Với $n$ nào thì @eq:cpl-e-bounds cho $e$ với sai số không quá $10^{-3}$?
3. Chứng minh $e$ không bằng $f_n$ hay $e_n$ với bất kỳ $n$ nào.
:::

::: exercise exr:cpl-heron-compute {level=2 compute=true}
Dùng phép lặp Heron trên các phân số chính xác, tính tay hoặc bằng hàm `Heron` ở @sec:cpl-monotone.

1. Tính $x_1, \dots, x_4$ với $c = 10$ và $x_1 = 3$, cùng các độ lệch $x_n^2 - 10$.
2. Làm tương tự với $c = 5$ và $x_1 = 2$.
3. Bắt đầu với $x_1 = 1$ cho $c = 10$. Vì sao $x_2$ tệ hơn $x_1$ nhiều, và cần bao nhiêu bước để trở lại dưới $3.2$?
4. Dùng @eq:cpl-heron-error để chứng minh $x_{n+1} - \sqrt{c} \le (x_n - \sqrt{c})^2 / (2 \sqrt{c})$ với $n \ge 2$. Với $c = 10$, $x_4$ có bao nhiêu chữ số thập phân đúng?
:::

::: exercise exr:cpl-pell-recursion {level=2}
Cho $a_1 = 0$ và $a_{n+1} = 1/(2 + a_n)$.

1. Tính $a_1$ đến $a_6$ dưới dạng phân số. Dãy có đơn điệu không?
2. Chứng minh $0 \le a_n \le \tfrac12$ và $\lvert a_{n+1} - a_n \rvert \le \tfrac14 \lvert a_n - a_{n-1} \rvert$ với $n \ge 2$.
3. Dùng @prop:cpl-geometric-steps để chứng minh $(a_n)$ hội tụ, và tìm giới hạn của nó.
:::

::: exercise exr:cpl-nested-roots {level=2}
Cho $c > 0$, $a_1 = \sqrt{c}$ và $a_{n+1} = \sqrt{c + a_n}$. Chứng minh $(a_n)$ hội tụ về $\tfrac12 (1 + \sqrt{1 + 4c})$. Với $c = 2$, đây là @ex:cpl-sqrt-recursion với một điểm xuất phát khác. Giới hạn bằng bao nhiêu khi $c = 6$ và khi $c = 12$?
:::

::: exercise exr:cpl-subsequence-tests {level=2}
1. Cho $(a_n)$ đơn điệu, và có một dãy con hội tụ về $L$. Chứng minh $a_n \to L$.
2. Cho $(a_n)$ bị chặn, và giả sử mọi dãy con hội tụ đều dần tới cùng một $L$. Chứng minh $a_n \to L$. Gợi ý: nếu không, hãy tìm một $\varepsilon > 0$ và một dãy con luôn cách $L$ ít nhất $\varepsilon$, rồi áp dụng @thm:bolzano-weierstrass cho dãy con đó.
3. Chỉ ra bằng một ví dụ rằng phần 2 không còn đúng với các dãy không bị chặn.
:::

::: exercise exr:cpl-limsup-sum {level=3}
Cho $(a_n)$ và $(b_n)$ bị chặn.

1. Chứng minh $\limsup (a_n + b_n) \le \limsup a_n + \limsup b_n$.
2. Cho một ví dụ mà bất đẳng thức là ngặt.
3. Chứng minh đẳng thức xảy ra nếu $(b_n)$ hội tụ.
4. Chứng minh $\liminf a_n = -\limsup (-a_n)$.
:::

::: exercise exr:cpl-subsequential-limits {level=3}
Cho $(a_n)$ bị chặn và gọi $E$ là tập mọi giới hạn của các dãy con hội tụ của $(a_n)$.

1. Tìm $E$ cho $a_n = (-1)^n (1 + 1/n)$, cho $a_n = 1/n$ và cho dãy ở @exr:cpl-limsup-compute, phần 3.
2. Chứng minh $\limsup a_n$ là phần tử lớn nhất của $E$.
3. Chứng minh $E$ đóng: nếu $x_k \in E$ với mọi $k$ và $x_k \to x$ thì $x \in E$.
4. Tìm một dãy có $E = [0, 1]$.
:::

::: exercise exr:cpl-mct-implies-complete {level=3}
Cho $F$ là một trường sắp thứ tự có tính chất Archimedes, trong đó mọi dãy tăng và bị chặn trên đều hội tụ. Chứng minh $F$ đầy đủ: mọi tập khác rỗng $A \subseteq F$ bị chặn trên đều có cận trên đúng.
:::

::: exercise exr:cpl-cauchy-implies-complete {level=3}
Cho $F$ là một trường sắp thứ tự có tính chất Archimedes, trong đó mọi dãy Cauchy đều hội tụ. Chứng minh $F$ đầy đủ. Dùng các khoảng của @exr:cpl-mct-implies-complete.
:::

::: exercise exr:cpl-root-test-limsup {level=3}
Cho $a_n \ge 0$ và $q = \limsup \sqrt[n]{a_n}$, với $q$ hữu hạn.

1. Chứng minh $\sum a_n$ hội tụ nếu $q < 1$ và phân kỳ nếu $q > 1$. Dùng @prop:limsup-characterization.
2. Cho $a_n = 2^{-n}$ với $n$ chẵn và $a_n = 3^{-n}$ với $n$ lẻ. Chứng minh $\sqrt[n]{a_n}$ không có giới hạn, tìm $q$, và xác định $\sum a_n$ có hội tụ hay không.
:::

::: exercise exr:cpl-sin-n-dense {level=4 source=hardy2008}
Chứng minh mọi số $y \in [-1, 1]$ đều là giới hạn của một dãy con của $(\sin n)$. Nói riêng, $\limsup \sin n = 1$ và $\liminf \sin n = -1$. Bạn được dùng kết quả $\pi$ là số vô tỉ, được chứng minh ở Chương 16. Bước chính là một trường hợp của định lý Kronecker năm 1884 [@hardy2008, Chapter 23]: các số $n - 2\pi m$, với các số nguyên $n \ge 1$ và $m$, đến gần tùy ý mọi số thực. Hãy bắt đầu bằng nguyên lý chuồng bồ câu: trong các phần lẻ của $k / (2\pi)$ với $k = 1, \dots, N + 1$, có hai số cách nhau không quá $1/N$.
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao định lý hội tụ đơn điệu không còn đúng trong $\mathbb{Q}$. Dùng các số Heron $\tfrac32, \tfrac{17}{12}, \tfrac{577}{408}$ làm ví dụ.
- Lãi kép cho ta $(1 + 1/n)^n$. Hãy trao đổi xem ngân hàng trả bao nhiêu nếu cộng lãi mỗi giây, và vì sao số tiền không tăng vô hạn.
- Chứng minh @thm:bolzano-weierstrass bằng cách chia đôi không cho cách tính giới hạn. Hãy trao đổi xem một chứng minh như vậy có tốt bằng một chứng minh tính ra được giới hạn hay không. Máy tính có làm theo chứng minh này được không?
- So sánh ba dạng của tính đầy đủ trong chương này: định lý hội tụ đơn điệu, định lý Bolzano-Weierstrass và tiêu chuẩn Cauchy. Bạn sẽ chọn dạng nào làm tiên đề, và vì sao?
- Một dự án nhỏ: chạy phép lặp Heron với số dấu phẩy động để tính $\sqrt{2}$ và theo dõi độ lệch $x_n^2 - 2$. Sau bao nhiêu bước thì nó thôi giảm, và vì sao?
