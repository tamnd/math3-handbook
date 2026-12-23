---
title: "Bài tập"
source: content/T3-analytic-number-theory/08-siegel-walfisz/exercises.md
source_hash: "7b07f3a0"
translator: agent
reviewed_by: ""
---

::: exercise exr:ansg-range {level=1}
Hãy tìm $q$ lớn nhất mà @thm:ansg-siegel-walfisz với $A = 2$ cho phép khi $x = 10^{10}$. Môđun $1000$ vào phạm vi này với những $x$ nào?
:::

::: exercise exr:ansg-upper-l-one {level=1}
Hãy chứng tỏ rằng $|L(1, \chi)| \le \log q + 2$ với mọi đặc trưng $\chi \neq \chi_0$ modulo $q$.
:::

::: exercise exr:ansg-small-class-numbers {level=1}
Các giá trị của $L(1, \chi_D)$ với $D = -7$, $-15$ và $-23$ là $1.187410$, $1.622311$ và $1.965202$. Hãy tìm các số lớp.
:::

::: exercise exr:ansg-two-cases {level=1}
Cho $a = \sqrt 2^{\sqrt 2}$. Bằng cách xét hai trường hợp, hãy chứng tỏ rằng có các số vô tỉ $u$, $v > 0$ với $u^v$ hữu tỉ. Chứng minh của bạn cho cặp nào?
:::

::: exercise exr:ansg-local-factors {level=2}
Hãy chứng minh phần 1 của @lem:ansg-four-factors từ tích Euler: tìm $b(p^k)$ với mọi giá trị của $\chi_1(p)$ và $\chi_2(p)$.
:::

::: exercise exr:ansg-way-back {level=2}
Cho $C \le 1$ và $\varepsilon > 0$. Giả sử $\beta \le 1 - C q^{-\varepsilon}$ với mỗi không điểm thực $\beta$ của $L(s, \chi)$ và mỗi đặc trưng nguyên thủy thực $\chi$ modulo $q > 1$. Hãy suy ra @thm:ansg-siegel với $\varepsilon$ này, với một hằng số tường minh.
:::

::: exercise exr:ansg-pi-form {level=2}
Hãy chứng minh @eq:ansg-siegel-walfisz-pi từ công thức cho $\theta(x; q, a)$.
:::

::: exercise exr:ansg-mobius {level=2}
Hãy chứng minh @cor:ansg-mobius.
:::

::: exercise exr:ansg-cubefree {level=2}
Có bao nhiêu cách viết $n$ thành tổng của một số nguyên tố và một số không chia hết cho lập phương $d^3 > 1$ nào? Hãy tìm số hạng chính, và so sánh nó với số đếm được $73735$ khi $n = 10^6$.
:::

::: exercise exr:ansg-totient-mean {level=2}
Hãy chứng tỏ rằng giá trị trung bình của $\frac{\varphi(p - 1)}{p - 1}$ trên các số nguyên tố $p \le x$ tiến tới $\prod_p \big( 1 - \frac{1}{p(p - 1)} \big)$.
:::

::: exercise exr:ansg-shifted-squarefree {level=2}
Hãy tìm số hạng chính của số các số nguyên tố $p \le x$ sao cho $p + 2$ không có ước chính phương. Với $x = 10^6$, có $58692$ số như vậy.
:::

::: exercise exr:ansg-tatuzawa {level=3}
Hãy chứng minh @thm:ansg-tatuzawa. Hãy dùng $\delta = \frac{\varepsilon}{48}$ và @eq:ansg-value-from-zero.
:::

::: exercise exr:ansg-grh-class-number {level=3}
Giả sử không $L(s, \chi)$ nào với đặc trưng thực có một không điểm thực $\beta > \frac12$. Hãy chứng minh rằng với các biệt thức cơ bản $D < 0$, ta có $h(D) \ge \frac{c \sqrt{|D|}}{\log |D|}$, với một hằng số $c > 0$ mà bạn tính được.
:::

::: exercise exr:ansg-heilbronn {level=3}
Hãy chứng minh định lý Heilbronn: nếu một $L(s, \chi_1)$ nào đó có một không điểm $\rho$ với $\operatorname{Re} \rho > \frac12$, thì $h(D) \to \infty$ khi $D \to -\infty$. Với $D < -4$, hãy dùng điều sau. Số $r(n) = \sum_{d \mid n} \chi_D(d)$ bằng một nửa số các $(u, v)$ với $a u^2 + b u v + c v^2 = n$, tính trên mọi dạng rút gọn $(a, b, c)$. Hãy nghiên cứu $\sum_n \chi_1(n) r(n) n^{-\rho} e^{-n/|D|}$ theo hai cách.
:::

::: exercise exr:ansg-class-number-sum {level=3}
Hãy chứng tỏ rằng $\sum_{-X < D < 0} h(D) \sim \frac{c'}{3\pi} X^{3/2}$, trong đó tổng lấy theo các biệt thức cơ bản và $c' = \prod_p \big( 1 - \frac{1}{p^2(p + 1)} \big)$. Hãy dùng @thm:anch-polya-vinogradov cho các số hạng của $L(1, \chi_D)$ ứng với các $n$ không phải là số chính phương.
:::

::: exercise exr:ansg-goldfeld {level=4 source=goldfeld1974}
D. Goldfeld chứng minh định lý Siegel trong một trang. Cho $\chi_1$ có không điểm thực $\beta$, và cho $F$ là tích của bốn hàm. Hãy lấy tích phân của $F(s + \beta) \frac{x^s}{s(s + 1) \cdots (s + 4)}$ trên một đường thẳng đứng. Hãy suy ra @thm:ansg-siegel mà không dùng chuỗi Taylor.
:::

::: exercise exr:ansg-compute {level=2 compute=true}
Hãy tìm mười giá trị nhỏ nhất của $L(1, \chi_D) \log \log |D|$ với $-10^6 \le D < -4$. Bạn thấy gì?
:::

::: exercise exr:ansg-lean {level=2 lean=true}
Cho $f(i) > 0$ với mọi $i$ trong một tập $I$, và cho $A$ là một mệnh đề. Nếu $A$ đúng, thì có một $C > 0$ sao cho $f(i) \ge C$ với mọi $i$. Nếu $A$ sai, thì có một $C$ như vậy cho mọi $i$ trừ một $i_0$. Hãy chứng minh trong Lean rằng có một $C > 0$ sao cho $f(i) \ge C$ với mọi $i$. Chứng minh dùng ở chỗ nào việc $A$ hoặc đúng hoặc sai?
:::

## Thảo luận

- Bạn biết những định lý nào khác nói rằng “có một hằng số” hoặc “chỉ có hữu hạn”? Chứng minh của chúng có cho một con số không?
- Giả sử một máy tính kiểm tra mọi đặc trưng thực $\chi$ modulo $q \le 10^{10}$ và không tìm thấy không điểm nào của $L(s, \chi)$ trong $[0.99, 1)$. Những khẳng định nào của chương này trở nên tốt hơn?
- *Dự án:* sửa chương trình Go để nó đếm số cách viết $n$ thành tổng của một số nguyên tố và một tích của một số chính phương với một số nguyên tố. Hãy đoán một số hạng chính, và kiểm tra nó.
