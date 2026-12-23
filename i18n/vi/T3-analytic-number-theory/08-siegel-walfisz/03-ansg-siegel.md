---
title: "Định lý Siegel"
source: content/T3-analytic-number-theory/08-siegel-walfisz/03-ansg-siegel.md
source_hash: "45390690"
translator: agent
reviewed_by: ""
---

Một không điểm của $L(s, \chi)$ gần $1$ luôn đi cùng với một giá trị $L(1, \chi)$ nhỏ. Vì vậy ta tìm một cận dưới của giá trị này. Cận đó phải tốt hơn mọi lũy thừa của $q$, dù số mũ nhỏ đến đâu.

## Tích của bốn chuỗi

Trong Mục 6.6, hai đặc trưng thực đã cho sự đẩy giữa các không điểm. Ta lại lấy bốn hàm đó, nhưng lần này là chính các hàm chứ không phải đạo hàm lôgarit của chúng. Với $D = -3$ và $D = -4$, tích này bắt đầu bằng
$$ \zeta(s) \, L(s, \chi_{-3}) \, L(s, \chi_{-4}) \, L(s, \chi_{-3} \chi_{-4}) = 1 + \frac{1}{4^s} + \frac{1}{9^s} + \frac{4}{13^s} + \frac{1}{16^s} + \frac{2}{25^s} + \cdots $$
Mỗi số nguyên tố $p \equiv 1 \pmod{12}$ có hệ số $4$, và mọi số nguyên tố khác có hệ số $0$ (@fig:ansg-four-factors).

::: figure fig:ansg-four-factors {fig=t3-ansg-four-factors width=0.9}
Các hệ số $b(n)$ với $D = -3$, $D = -4$ và $n \le 200$. Mỗi $n$ với $b(n) > 0$ được đánh dấu bằng một vòng tròn. Không hệ số nào âm, và các số nguyên tố $13, 37, 61, 73, \dots$ có giá trị $4$.
:::

::: lemma lem:ansg-four-factors (Bốn thừa số)
Cho $\chi_1$ modulo $q_1$ và $\chi_2$ modulo $q_2$ là các đặc trưng thực, và cho $\chi_1 \chi_2$ là tích của chúng, một đặc trưng modulo $q_1 q_2$. Với $\sigma > 1$, đặt
$$ F(s) = \zeta(s) \, L(s, \chi_1) \, L(s, \chi_2) \, L(s, \chi_1 \chi_2) = \sum_{n = 1}^\infty \frac{b(n)}{n^s} . $$ {#eq:ansg-four-factors}

1. Mọi $b(n)$ đều là số thực, $b(n) \ge 0$, và $b(1) = 1$.
2. Nếu $\chi_1$, $\chi_2$ không phải là đặc trưng chính và được cảm sinh từ hai đặc trưng nguyên thủy khác nhau, thì $F$ chỉnh hình trong $\sigma > 0$, trừ một cực điểm đơn tại $s = 1$. Thặng dư tại đó là $\lambda = L(1, \chi_1) L(1, \chi_2) L(1, \chi_1 \chi_2) > 0$.
:::

::: proof
*Phần 1.* Ta cộng bốn chuỗi của @lem:anpr-log-l. Với $\sigma > 1$, phép cộng này cho một chuỗi của một lôgarit của $F(s)$:
$$ \sum_p \sum_{k = 1}^\infty \frac{1 + \chi_1(p^k) + \chi_2(p^k) + \chi_1 \chi_2 (p^k)}{k \, p^{ks}} = \sum_p \sum_{k = 1}^\infty \frac{(1 + \chi_1(p^k))(1 + \chi_2(p^k))}{k \, p^{ks}} . $$
Mỗi thừa số $1 + \chi_i(p^k)$ bằng $0$, $1$ hoặc $2$. Vậy đây là một chuỗi Dirichlet $G(s) = \sum_{n \ge 2} \frac{g(n)}{n^s}$ với $g(n) \ge 0$. Khi đó $F = e^G = \sum_m \frac{G^m}{m!}$. Mọi chuỗi đều hội tụ tuyệt đối, nên ta có thể nhân ra và gom các số hạng có cùng $n$. Điều này cho $b(n) \ge 0$. Số $1$ chỉ đến từ $m = 0$, nên $b(1) = 1$.

*Phần 2.* Theo @lem:anzr-two-characters, $\chi_1 \chi_2$ không phải là đặc trưng chính. Vậy ba thừa số cuối chỉnh hình trong $\sigma > 0$, còn $\zeta(s)$ có cực điểm đơn với thặng dư $1$. Ba giá trị tại $1$ đều dương theo @thm:anpr-lower-bound.
:::

Ở đây không chỗ nào cần $\chi_1 \chi_2$ là nguyên thủy. Chẳng hạn, $\chi_{-3} \chi_{-15}$ là một đặc trưng modulo $45$. Nó bằng $0$ tại các bội của $3$, và tại các số khác nó là $\chi_5$. @exr:ansg-local-factors tìm các số $b(p^k)$ từ tích Euler.

## Các giá trị ở bên trái của 1

Bổ đề tiếp theo cho một cận dưới của một tích như vậy. Ta khai triển quanh điểm $2$, nơi các hệ số cho thấy dấu của chúng.

::: lemma lem:ansg-disc (Một cận dưới ở bên trái của 1)
Cho $b_n \ge 0$ với $b_1 \ge 1$, cho $f(s) = \sum b_n n^{-s}$ hội tụ với $\sigma > 1$, và cho $\lambda \ge 0$. Giả sử $f(s) - \frac{\lambda}{s - 1}$ có một thác triển chỉnh hình tới một miền chứa hình tròn $|s - 2| \le \frac43$. Cho $B \ge 1$ là một cận trên của giá trị tuyệt đối của nó trên đường tròn $|s - 2| = \frac43$. Khi đó, với $\frac78 \le s < 1$,
$$ f(s) \ge \frac12 - \frac{\lambda}{1 - s} \, (16 B)^{6(1 - s)} . $$ {#eq:ansg-disc}
:::

::: proof
Với $|s - 2| < 1$, ta viết $f(s) = \sum_{m \ge 0} a_m (2 - s)^m$. Đạo hàm cấp $m$ của $n^{-s}$ là $(-\log n)^m n^{-s}$. Do đó
$$ a_m = \frac{(-1)^m}{m!} f^{(m)}(2) = \frac{1}{m!} \sum_{n = 1}^\infty \frac{b_n \log^m n}{n^2} \ge 0 , \qquad a_0 = f(2) \ge 1 . $$
Hơn nữa, $\frac{\lambda}{s - 1} = \frac{\lambda}{1 - (2 - s)} = \sum_m \lambda (2 - s)^m$. Vậy hàm $f(s) - \frac{\lambda}{s - 1}$ có các hệ số $a_m - \lambda$. Chuỗi của nó hội tụ trong hình tròn bán kính $\frac43$, và theo cận Cauchy, $|a_m - \lambda| \le B \big( \frac34 \big)^m$.

Cho $\frac78 \le s < 1$, tức là $1 < 2 - s \le \frac98$. Vì $\frac34 \cdot \frac98 = \frac{27}{32}$, các số hạng với $m \ge M$ đóng góp không quá $\frac{32}{5} B \big( \frac{27}{32} \big)^M$. Trong các số hạng với $m < M$, ta bỏ mọi $a_m$ trừ $a_0 \ge 1$:
$$ \sum_{m < M} (a_m - \lambda)(2 - s)^m \ge 1 - \lambda \sum_{m < M} (2 - s)^m = 1 - \lambda \, \frac{(2 - s)^M - 1}{1 - s} . $$
Bây giờ ta cộng thêm $\frac{\lambda}{s - 1} = -\frac{\lambda}{1 - s}$. Số $-1$ ở tử số bị triệt tiêu, và
$$ f(s) \ge 1 - \frac{\lambda (2 - s)^M}{1 - s} - \frac{32}{5} B \Big( \frac{27}{32} \Big)^M . $$
Cho $M$ là số nguyên nhỏ nhất để số hạng cuối không vượt quá $\frac12$. Vì $\frac{1}{\log(32/27)} < 5.9$, ta có $M \le 5.9 \log(12.8 B) + 1 < 6 \log(16 B)$. Cuối cùng, $2 - s = 1 + (1 - s) \le e^{1 - s}$, nên $(2 - s)^M \le (16 B)^{6(1 - s)}$.
:::

Ta cần $B$ cho hai hàm. Trên đường tròn $|s - 2| = \frac43$, ta có $|s - 1| \ge \frac13$ và $\frac{|s|}{\sigma} \le \frac{3}{\sqrt 5} < 1.342$, giá trị tại tiếp điểm của tiếp tuyến kẻ từ gốc tọa độ. Vậy @eq:anch-l-tail cho $|L(s, \chi)| \le 1.342 \, q$ với $\chi \neq \chi_0$, và $|L(1, \chi)| \le q$. Tương tự, $|\zeta(s)| \le \frac{1}{|s - 1|} + 1 + \frac{|s|}{\sigma} \le 5.342$. Do đó $\big| \frac{\lambda}{s - 1} \big| \le 3 N$, trong đó $N$ là tích của các môđun.

- Với $f(s) = \zeta(s) L(s, \chi)$ và $\chi \neq \chi_0$ thực modulo $q$, các hệ số là các số $r(n) \ge 0$ của @lem:anpr-positive, và $\lambda = L(1, \chi)$. Ở đây $N = q$, và $B = 16 q$ là đủ:
$$ \zeta(s) L(s, \chi) \ge \frac12 - \frac{L(1, \chi)}{1 - s} \, (256 \, q)^{6(1 - s)} . $$ {#eq:ansg-two-below}
- Với bốn thừa số trong phần 2 của @lem:ansg-four-factors, ta có $N = (q_1 q_2)^2$, vì đặc trưng tích có môđun $q_1 q_2$. Ở đây $5.342 \cdot 1.342^3 + 3 < 16$. Vậy $B = 16 N$ là đủ:
$$ F(s) \ge \frac12 - \frac{\lambda}{1 - s} \, \big( 256 \, (q_1 q_2)^2 \big)^{6(1 - s)} . $$ {#eq:ansg-four-below}

Tại một điểm $s \in [\frac78, 1)$ mà vế trái $\le 0$, thặng dư $\lambda$ không thể nhỏ.

## Định lý

::: theorem thm:ansg-siegel (Định lý Siegel)
Với mỗi $\varepsilon > 0$, có một số $C(\varepsilon) > 0$ sao cho với mọi $q > 1$ và mọi đặc trưng nguyên thủy thực $\chi$ modulo $q$
$$ L(1, \chi) \ge C(\varepsilon) \, q^{-\varepsilon} . $$ {#eq:ansg-siegel}
:::

::: proof
Đặt $\delta = \min\big( \frac{\varepsilon}{24}, \frac18 \big)$. Ta hỏi một câu hỏi: có hay không một đặc trưng nguyên thủy thực với môđun lớn hơn $1$ mà hàm L của nó có một không điểm trong khoảng $[1 - \delta, 1)$?

*Trường hợp 1: không có đặc trưng nào như vậy.* Cho $\chi$ là một đặc trưng nguyên thủy thực modulo $q > 1$. Hàm $L(s, \chi)$ là thực và liên tục trên $[1 - \delta, \infty)$, dương với $s > 1$, và nó không có không điểm nào với $1 - \delta \le s \le 1$. Vậy $L(1 - \delta, \chi) > 0$. Theo @eq:anzf-negative, $\zeta(1 - \delta) < 0$. Vậy vế trái của @eq:ansg-two-below tại $s = 1 - \delta$ là âm, và
$$ L(1, \chi) \ge \frac{\delta}{2} \, (256 \, q)^{-6 \delta} \ge \frac{\delta}{2} \cdot 256^{-6\delta} \, q^{-\varepsilon} . $$ {#eq:ansg-case-one}

*Trường hợp 2: có một đặc trưng như vậy.* Trước khi $\chi$ được cho, ta chọn một đặc trưng $\chi_1$ như vậy với môđun $q_1$ nhỏ nhất có thể. Ta cũng chọn một không điểm $\beta_1 \in [1 - \delta, 1)$ của $L(s, \chi_1)$. Ba đối tượng này chỉ phụ thuộc vào $\varepsilon$.

Cho $\chi \neq \chi_1$ là một đặc trưng nguyên thủy thực modulo $q > 1$. Ta dùng @eq:ansg-four-below cho $\chi_1$ và $\chi$ tại điểm $s = \beta_1$. Tại đó $F(\beta_1) = 0$, vì $L(\beta_1, \chi_1) = 0$ và các thừa số khác hữu hạn. Vì $1 - \beta_1 \le \delta$, ta được
$$ L(1, \chi_1) \, L(1, \chi) \, L(1, \chi_1 \chi) = \lambda \ge \frac{1 - \beta_1}{2} \, \big( 256 \, (q_1 q)^2 \big)^{-6\delta} . $$
Từ phía trên, ta dùng $|L(1, \psi)| \le \log Q + 2$ cho mỗi đặc trưng $\psi \neq \chi_0$ modulo $Q$ (@exr:ansg-upper-l-one). Do đó
$$ L(1, \chi) \ge \frac{1 - \beta_1}{2 \, (\log q_1 + 2)(\log(q_1 q) + 2)} \, (256 \, q_1^2)^{-6\delta} \, q^{-12\delta} . $$ {#eq:ansg-case-two}
Ở đây $q^{-12\delta} \ge q^{-\varepsilon/2}$. Lôgarit chỉ tốn rất ít: $\log(q_1 q) + 2 \le \big( \log q_1 + 2 + \frac2\varepsilon \big) q^{\varepsilon/2}$, vì $\log y \le y$ với $y = q^{\varepsilon/2}$. Vậy $L(1, \chi) \ge C q^{-\varepsilon}$ với một số $C > 0$ phụ thuộc vào $\varepsilon$, $q_1$ và $\beta_1$, nhưng không phụ thuộc vào $\chi$.

*Chính đặc trưng $\chi_1$.* Số $L(1, \chi_1)$ là dương. Nếu ta thay $C$ bằng số nhỏ hơn trong hai số $C$ và $L(1, \chi_1) \, q_1^\varepsilon$, thì @eq:ansg-siegel cũng đúng với $\chi = \chi_1$.
:::

Đây là [[siegel-theorem-l-functions|**định lý Siegel về hàm L**]].

::: example ex:ansg-quarter (Hai trường hợp với một phần tư)
Cho $\varepsilon = \frac14$, tức là $\delta = \frac{1}{96}$. Câu hỏi là có $L(s, \chi)$ nào có một không điểm với $1 - \frac{1}{96} \le s < 1$ hay không.

Trong trường hợp 1, bất đẳng thức @eq:ansg-case-one là $L(1, \chi) \ge \frac{1}{192} (256 q)^{-1/16} = \frac{1}{192 \sqrt 2} \, q^{-1/16}$. Với $q = 163$, cận này là $0.00268$, còn giá trị thật là $0.2461$. Vậy ở đây có thể lấy $C\big( \frac14 \big) = \frac{1}{272}$.

Trong trường hợp 2, có một môđun $q_1$ và một không điểm $\beta_1 \ge 1 - \frac{1}{96}$, và @eq:ansg-case-two cho
$$ L(1, \chi) \ge \frac{1 - \beta_1}{2 \sqrt 2 \, (\log q_1 + 2)(\log(q_1 q) + 2)} \cdot \frac{1}{(q_1 q)^{1/8}} . $$
Đây là một cận tốt với $q$ lớn. Nhưng ta không có giá trị số nào cho $q_1$ và $\beta_1$, vì người ta chưa biết không điểm nào như vậy.
:::

::: check chk:ansg-siegel
1. Trong trường hợp 2, vì sao ta không được lấy $\chi = \chi_1$ trong tích của bốn hàm?
2. Chứng minh chọn môđun nhỏ nhất $q_1$. Điều này có cần thiết không?
3. Bước nào không còn đúng nếu bỏ $\zeta(s)$ khỏi tích $F(s)$?
:::
