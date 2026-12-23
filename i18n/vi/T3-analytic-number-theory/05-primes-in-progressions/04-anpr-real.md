---
title: "Các đặc trưng thực"
source: content/T3-analytic-number-theory/05-primes-in-progressions/04-anpr-real.md
source_hash: "711571b1"
translator: agent
reviewed_by: ""
---

Một đặc trưng thực chỉ nhận các giá trị $1$, $-1$ và 0. Ý tưởng mới là xét $\zeta(s) L(s, \chi)$ chứ không xét $L(s, \chi)$. Các hệ số của hàm này là các số
$$ r(n) = \sum_{d \mid n} \chi(d) . $$ {#eq:anpr-r}
Với $\chi_{-4}$, các số đầu tiên là $1, 1, 0, 1, 2, 0, 0, 1, 1$. Không giá trị nào âm, và các số chính phương 1, 4 và 9 có $r(n) = 1$. Theo @prop:sqs-r2, số các cặp số nguyên $(a, b)$ với $a^2 + b^2 = n$ là $4 r(n)$, nên ở đây cả hai điều đều rõ ràng. Chúng đúng với mọi đặc trưng thực (@fig:anpr-positivity).

::: figure fig:anpr-positivity {fig=t3-anpr-positivity width=0.95}
Các số $r(n)$ của $\chi_{-4}$ với $n \le 60$. Các cột tô đặc có dấu chấm ứng với các số chính phương, và tại đó $r(n) \ge 1$.
:::

::: lemma lem:anpr-positive (Các hệ số không âm)
Cho $\chi$ là một đặc trưng thực modulo $q$, nguyên thủy hoặc không. Khi đó $r(n) \ge 0$ với mọi $n \ge 1$, và $r(m^2) \ge 1$ với mọi $m \ge 1$.
:::

::: proof
Do $\chi$ nhân tính nên $r$ nhân tính (@thm:arf-multiplicative-sum). Với một lũy thừa nguyên tố, $r(p^k) = 1 + \chi(p) + \cdots + \chi(p)^k$. Tổng này bằng $k + 1$ nếu $\chi(p) = 1$. Nó bằng 1 nếu $\chi(p) = 0$, tức là với các số nguyên tố $p \mid q$. Nếu $\chi(p) = -1$, nó bằng 1 với $k$ chẵn và bằng 0 với $k$ lẻ. Vậy $r(p^k) \ge 0$ trong mọi trường hợp, và $r(p^k) \ge 1$ với $k$ chẵn. Một số chính phương chỉ có các số mũ chẵn.
:::

## Cận dưới

Nếu $L(1, \chi)$ bằng 0 hoặc gần 0, thì các số $r(n)$ sẽ nhỏ khi tính trung bình, vì $r(n)$ có giá trị trung bình $L(1, \chi)$. Nhưng các số chính phương cho một phần đóng góp dương mà không số hạng nào khác có thể triệt tiêu. Để so sánh hai điều này, ta dùng các trọng số $e^{-n/x}$ để cắt tổng một cách trơn ở gần $n = x$.

| $\chi_{-163}$ | $x = 10$ | $x = 100$ | $x = 1000$ |
| --- | --- | --- | --- |
| $\sum r(n) e^{-n/x}$ | $2.398$ | $24.107$ | $245.568$ |
| $x L(1, \chi)$ | $2.461$ | $24.607$ | $246.069$ |

Hai hàng khác nhau khoảng $\frac12$ hoặc ít hơn. Các số chính phương buộc tổng phải có độ lớn ít nhất cỡ $\sqrt x$, như @fig:anpr-lower-bound cho thấy.

::: theorem thm:anpr-lower-bound (Một cận dưới tại điểm 1)
Cho $\chi \ne \chi_0$ là một đặc trưng thực modulo $q$, nguyên thủy hoặc không. Khi đó
$$ L(1, \chi) \ge \frac{c}{\sqrt q \, \log q} \qquad \text{với } c = \frac{1}{16 e^2} > \frac{1}{119} . $$ {#eq:anpr-lower-bound}
:::

::: proof
Với $x > 0$, đặt $S(x) = \sum_{n \ge 1} r(n) e^{-n/x}$. Vì $|r(n)| \le n$ nên chuỗi hội tụ.

*Bước 1: một cận dưới.* Theo @lem:anpr-positive, ta có thể bỏ mọi $n$ không phải là số chính phương, và mọi số chính phương lớn hơn $x$. Với $x \ge 1$
$$ S(x) \ge \sum_{m \le \sqrt x} e^{-m^2/x} \ge \frac{\lfloor \sqrt x \rfloor}{e} \ge \frac{\sqrt x}{2e} . $$ {#eq:anpr-squares-below}

*Bước 2: một công thức.* Viết $n = dm$. Chuỗi kép $\sum_d \sum_m \chi(d) e^{-dm/x}$ hội tụ tuyệt đối, nên ta có thể lấy tổng theo $m$ trước. Đây là một chuỗi hình học, và
$$ S(x) = \sum_{d = 1}^\infty \frac{\chi(d)}{e^{d/x} - 1} = \sum_{d = 1}^\infty \chi(d) \Big( \frac xd + h\Big( \frac dx \Big) \Big) , \qquad h(u) = \frac{1}{e^u - 1} - \frac1u . $$
Chuỗi $\sum \frac{\chi(d)}{d}$ hội tụ tới $L(1, \chi)$. Vậy
$$ S(x) = x L(1, \chi) + E(x) , \qquad E(x) = \sum_{d = 1}^\infty \chi(d) \, h\Big( \frac dx \Big) . $$ {#eq:anpr-smooth}

*Bước 3: hàm $h$ tăng.* Ta có $h'(u) = \frac{1}{u^2} - \frac{e^u}{(e^u - 1)^2} = \frac{1}{u^2} - \frac{1}{4 \sinh^2(u/2)} > 0$, vì $\sinh v > v$ với $v > 0$. Từ $e^u = 1 + u + \frac{u^2}{2} + \cdots$ ta được $h(u) \to -\frac12$ khi $u \to 0$, và $h(u) \to 0$ khi $u \to \infty$. Vậy $-\frac12 < h(u) < 0$.

*Bước 4: sai số.* Đặt $A(d) = \sum_{j \le d} \chi(j)$ và $M = 2 \sqrt q \log q$. Theo @thm:anch-polya-vinogradov, $|A(d)| \le M$. Viết $h_d = h(d/x)$. Phép lấy tổng từng phần cho
$$ \sum_{d \le D} \chi(d) h_d = A(D) h_D - \sum_{d < D} A(d) (h_{d + 1} - h_d) . $$
Mọi hiệu $h_{d + 1} - h_d$ đều dương, và $h_D < 0$. Vậy giá trị tuyệt đối không vượt quá $M |h_D| + M (h_D - h_1) = -M h_1 \le \frac M2$. Khi $D \to \infty$, ta được $|E(x)| \le \sqrt q \log q$ với mọi $x > 0$.

*Bước 5: cách chọn $x$.* Các bước 1, 2 và 4 cho $x L(1, \chi) \ge \frac{\sqrt x}{2e} - \sqrt q \log q$ với $x \ge 1$. Chọn $\sqrt x = 4e \sqrt q \log q$. Một đặc trưng thực $\chi \ne \chi_0$ chỉ tồn tại với $q \ge 3$, nên $x > 1$. Khi đó vế phải là $2 \sqrt q \log q - \sqrt q \log q = \sqrt q \log q$. Ta chia cho $x = 16 e^2 q \log^2 q$ và được @eq:anpr-lower-bound.
:::

Hằng số $c$ là một số mà ta biết. Người ta nói rằng hằng số này là hữu hiệu. Với $\chi_{-163}$, cận là $0.000130$, và giá trị đúng là $0.246069$. Trong số các biệt thức cơ bản với $|D| \le 3000$, giá trị nhỏ nhất của $L(1, \chi_D)$ là $0.246069\ldots$, tại $D = -163$. Với mỗi $\varepsilon > 0$, một cận $L(1, \chi) \ge c_\varepsilon q^{-\varepsilon}$ cũng đúng. Chương 8 chứng minh cận này, nhưng không ai tính được hằng số $c_\varepsilon$ của chứng minh đó khi $\varepsilon < \frac12$.

::: figure fig:anpr-lower-bound {fig=t3-anpr-lower-bound width=0.9}
Tổng $S(x)$ với $\chi_{-163}$ (các chấm) và đường thẳng $x L(1, \chi)$ (nét liền). Đường cong nét đứt là tổng của $e^{-m^2/x}$ theo các số chính phương, nhỏ hơn $S(x)$ và có độ lớn cỡ $\sqrt x$. Một giá trị $L(1, \chi)$ nhỏ hơn sẽ đẩy đường thẳng xuống dưới đường cong nét đứt trên một khoảng dài của $x$.
:::

::: theorem thm:anpr-nonvanishing (Không có không điểm tại điểm 1)
Cho $q \ge 1$, và cho $\chi \ne \chi_0$ là một đặc trưng modulo $q$. Khi đó $L(1, \chi) \ne 0$.
:::

::: proof
Nếu $\chi$ là đặc trưng phức, thì đây là @prop:anpr-complex. Nếu $\chi$ là đặc trưng thực, thì $L(1, \chi) > 0$ theo @thm:anpr-lower-bound.
:::

## Chứng minh thứ hai với bổ đề Landau

Nếu ta chỉ muốn có $L(1, \chi) \ne 0$ mà không cần cận nào, thì có một cách ngắn hơn. Với $\sigma > 1$, đặt $F(s) = \zeta(s) L(s, \chi) = \sum r(n) n^{-s}$, trong đó $r(n) \ge 0$. Tạm giả sử $L(1, \chi) = 0$. Không điểm này khử cực điểm của $\zeta(s)$ tại $s = 1$, nên $F$ chỉnh hình với $\sigma > 0$. Bây giờ ta áp dụng được bổ đề Landau (@thm:ands-landau, @rem:ands-landau-use) cho một chuỗi với các hệ số $r(n) \ge 0$. Bổ đề nói rằng chuỗi hội tụ với mọi $s > 0$. Lấy $s = \frac12$. Theo @lem:anpr-positive, $\sum \frac{r(n)}{\sqrt n} \ge \sum \frac{r(m^2)}{m} \ge \sum \frac1m = \infty$. Đây là một mâu thuẫn, nên $L(1, \chi) \ne 0$. Lý do lại là các số chính phương, nhưng bổ đề không cho một con số nào.

::: check chk:anpr-real
1. Tính $r(45)$ và $r(50)$ với $\chi_{-4}$ từ các thừa số nguyên tố, và kiểm tra chúng bằng các tổng của hai bình phương.
2. Với một đặc trưng nguyên thủy, @thm:anch-polya-vinogradov có hằng số 1 thay cho 2. Khi đó chứng minh cho $c$ nào?
3. Chứng minh của @thm:anpr-lower-bound dùng tính thực của $\chi$ ở đâu?
:::
