---
title: "Bài tập"
source: content/T3-analytic-number-theory/06-zero-free-regions/exercises.md
source_hash: "1ff8bfd6"
translator: agent
reviewed_by: ""
---

::: exercise exr:anzr-borel-shift {level=1}
Hãy chứng minh phần 2 của @lem:anzr-borel-caratheodory từ phần 1. Điều kiện $A + |f(a)| \ge 0$ được dùng ở đâu trong chứng minh?
:::

::: exercise exr:anzr-borel-equality {level=1}
Cho $f$ chỉnh hình với $|z| < R$, với $f(0) = 0$ và $\operatorname{Re} f \le A$, $A > 0$.

1. Hãy chứng tỏ rằng $F = \frac{f}{2A - f}$ thỏa mãn $|F| \le 1$. Hãy dùng @thm:conf-schwarz-lemma để tìm lại cận của $|f|$ trong @eq:anzr-borel-caratheodory.
2. Hãy chứng tỏ rằng $f(z) = \frac{2Az}{R + z}$ cho dấu bằng trong cả hai cận tại $z = -r$.
:::

::: exercise exr:anzr-polynomials {level=1}
1. Hãy chứng tỏ rằng $5 + 8 \cos\theta + 4 \cos 2\theta + \cos 3\theta = (1 + x)(1 + 2x)^2$ với $x = \cos\theta$. Vậy tổng này không bao giờ âm.
2. Hãy dùng tổng này thay cho @eq:anzr-angle. Hằng số $975$ của @ex:anzr-constant được cải thiện bao nhiêu lần?
:::

::: exercise exr:anzr-low-heights {level=1}
1. Vì sao các độ cao $|t| \le 14$ không đặt điều kiện nào lên $c$ trong @thm:anzr-zeta, chừng nào $c < \log 2$?
2. Hai bước nào của chứng minh không còn đúng với một không điểm có $\gamma$ nhỏ?
3. Không dùng bất kỳ không điểm nào đã tính được, hãy chứng tỏ rằng có một $c > 0$ dùng được cho mọi $|t| \le 14$. Ta mất điều gì?
:::

::: exercise exr:anzr-product {level=2}
Hãy chứng minh @thm:anzr-zeta từ @cor:anzf-log-derivative mà không dùng hai bổ đề của chương này. Hãy chứng tỏ rằng mọi $c < \frac{(2 - \sqrt3)^2}{5/2} = \frac{1}{34.82\ldots}$ dùng được cho mọi không điểm với $|\gamma|$ lớn.
:::

::: exercise exr:anzr-log-zeta {level=2}
Trong miền của @prop:anzr-bounds với $|t| \ge 2$, gọi $\log \zeta(s)$ là nhánh thu được từ các giá trị thực với $\sigma > 1$ khi ta đi theo phương thẳng đứng trước rồi sang trái. Hãy chứng tỏ rằng $\log \zeta(s) = O(\log\log(|t| + 2))$.
:::

::: exercise exr:anzr-complex {level=2}
1. Cho $\chi \neq \chi_0$ là một đặc trưng modulo $q$, nguyên thủy hoặc không, và cho $1 < \sigma \le 1.2$. Từ @eq:anch-log-derivative-real, hãy chứng tỏ rằng $-\operatorname{Re} \frac{L'}{L}(\sigma, \chi) \le \frac12 \log q - \sum_\rho \operatorname{Re} \frac{1}{\sigma - \rho}$, với tổng theo các không điểm trong $0 < \sigma < 1$.
2. Cho $\chi^2 \neq \chi_0$. Hãy chứng tỏ rằng mỗi không điểm thực của $L(s, \chi)$ thỏa mãn $\beta < 1 - \frac{1}{35 \log q}$.
:::

::: exercise exr:anzr-entire {level=2}
Cho $f$ là một hàm nguyên cấp $1$ không có không điểm. Hãy dùng @lem:anzr-borel-caratheodory để chứng tỏ rằng $f(z) = e^{a + bz}$ với các hằng số $a$ và $b$.
:::

::: exercise exr:anzr-powers {level=2}
Cho $A \ge 1$ và $c' = \frac{c}{A + 1}$ với hằng số $c$ của @def:anzr-exceptional. Cho $\chi_1$ và $\chi_2$ là hai đặc trưng thực nguyên thủy khác nhau modulo $q_1 < q_2$, sao cho các hàm L của chúng có các không điểm thực $\beta_i > 1 - \frac{c'}{\log q_i}$. Hãy chứng tỏ rằng $q_2 > q_1^A$.
:::

::: exercise exr:anzr-coefficients {level=2}
Cho $T(\theta) = a_0 + a_1 \cos\theta + \dots + a_n \cos n\theta \ge 0$ với mọi $\theta$, và $a_0 > 0$.

1. Hãy chứng tỏ rằng phương pháp của @thm:anzr-zeta không cho kết quả nào nếu $a_1 \le a_0$.
2. Hãy chứng tỏ rằng $a_1 < 2a_0$.
3. Hãy chứng tỏ rằng $\frac{a_1}{a_0}$ có thể gần $2$ tùy ý.
:::

::: exercise exr:anzr-partial-sums {level=2}
Cho $D \neq 1$ là một biệt thức cơ bản, và đặt $S(n) = \sum_{m \le n} \chi_D(m)$.

1. Giả sử $L(s, \chi_D)$ có một không điểm thực $\beta \ge \frac12$. Hãy chứng tỏ rằng có một $S(n)$ âm.
2. Cho $D > 0$. Hãy chứng tỏ rằng có một $S(n)$ âm. Vậy bước 1 của @alg:anzr-real-zeros chỉ có thể có ích với $D < 0$.
3. Hãy chứng tỏ rằng $L(\sigma, \chi_5) > 0$ với $\sigma > 0$. Vậy mệnh đề đảo của phần 1 là sai.
:::

::: exercise exr:anzr-small-l-one {level=3}
Cho $\chi \neq \chi_0$ là một đặc trưng thực modulo $q$. Cho $A \ge 1$ và $y \ge A^2 \sqrt q \log q$, và giả sử $\chi(p) = -1$ với mọi số nguyên tố $p \le y$. Hãy chứng tỏ rằng $L(1, \chi) \le \frac5A$. (Hãy tính $\sum_{n \le y} r(n)$ với $r = 1 * \chi$ theo hai cách, và dùng @thm:anch-polya-vinogradov.)
:::

::: exercise exr:anzr-littlewood {level=3}
Giả sử $|\zeta(\sigma + it)| \le C \log^5 t$ với $t \ge 3$ và $\sigma \ge 1 - \frac{(\log\log t)^2}{\log t}$. Hãy chứng tỏ rằng có một hằng số $c > 0$ sao cho $\zeta(s)$ không có không điểm với $\sigma \ge 1 - \frac{c \log\log t}{\log t}$, $t \ge 3$. Hãy kiểm tra từng giả thiết của @thm:anzr-general-region.
:::

::: exercise exr:anzr-l-one-lower {level=3}
Cho $\chi \neq \chi_0$ là một đặc trưng thực modulo $q$. Chữ $c'$ chỉ một hằng số tuyệt đối dương, không phải lúc nào cũng là cùng một số.

1. Giả sử $L(s, \chi)$ không có không điểm ngoại lệ. Hãy chứng tỏ rằng $L(1, \chi) \ge \frac{c'}{\log q}$.
2. Giả sử $\beta_1$ là một không điểm ngoại lệ của $L(s, \chi)$, và $q \ge 8$. Hãy chứng tỏ rằng $c' (1 - \beta_1) \le L(1, \chi) \le 3 (1 - \beta_1) \log^2 q$.
3. Hãy chứng tỏ rằng $L(1, \chi) \ge \frac{c'}{\log Q}$ với mọi đặc trưng thực nguyên thủy có $1 < q \le Q$, trừ nhiều nhất một đặc trưng.
:::

::: exercise exr:anzr-vallee-poussin {level=4 source=vallee1899}
Hãy đọc cách de la Vallée Poussin tìm ra miền của ông vào năm 1899, trong công trình của ông hoặc trong Chương 13 của cuốn sách của Davenport. Hãy so sánh lập luận của ông với @exr:anzr-product. Ông cần những sự kiện nào về $\zeta(s)$ mà chứng minh trong chương này không dùng? Trong hai cách, cách nào dễ chuyển sang một hàm mà ta chỉ biết một cận?
:::

::: exercise exr:anzr-page-paper {level=4 source=page1935}
Cho $x$ lớn và $Q = e^{\sqrt{\log x}}$. Giả sử một đặc trưng modulo $q_1 \le Q$ là ngoại lệ trong @thm:anzr-page.

1. Hãy chứng tỏ rằng $q_1 \ge \frac{c' \log x}{(\log\log x)^6}$ với một hằng số hữu hiệu $c' > 0$.
2. Hãy đọc bài báo của Page, hoặc các Chương 14 và 20 của cuốn sách của Davenport. Định lý của ông nói gì về các số nguyên tố trong các cấp số cộng với mọi môđun $q \le Q$? Ta phải làm gì với các bội của $q_1$?
:::

::: exercise exr:anzr-compute {level=2 compute=true}
Bằng @alg:anzr-real-zeros, hãy chứng tỏ rằng không có $L(s, \chi_D)$ nào với $|D| \le 10^4$ có không điểm thực trong $[\frac12, 1]$. Những $D$ nào cần nhiều bước nhất? Điều gì xảy ra với giá trị nhỏ nhất của $L$ khi giới hạn của $|D|$ tăng?
:::

::: exercise exr:anzr-lean {level=2 lean=true}
Mathlib có bất đẳng thức Borel-Carathéodory là `Complex.borelCaratheodory_zero`, cho một hàm trên đĩa mở với $f(0) = 0$ và với cận tại điểm $z$. Trong Lean, hãy suy ra từ đó cận thứ nhất của @eq:anzr-borel-caratheodory với mọi $|z| \le r$.
:::

## Thảo luận

- Hãy giải thích cho một người bạn vì sao một miền không chứa không điểm vẫn đủ để có một số hạng sai số, dù miền đó mỏng dần.
- Hãy giảng vì sao cực điểm của $\zeta(s)$ và một không điểm đẩy nhau.
- Dự án: dùng máy tính để tìm các tổng cosin khác không bao giờ âm. Trong @thm:anzr-zeta, bạn được một hằng số tốt đến mức nào?
