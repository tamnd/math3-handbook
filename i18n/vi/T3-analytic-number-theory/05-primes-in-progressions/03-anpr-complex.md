---
title: "Các đặc trưng phức"
source: content/T3-analytic-number-theory/05-primes-in-progressions/03-anpr-complex.md
source_hash: "429d108c"
translator: agent
reviewed_by: ""
---

Ta nhân cả bốn hàm $L(s, \chi)$ modulo 5 với nhau. Với $s > 1$ thực, các thừa số của $\chi$ và $\bar\chi$ liên hợp với nhau, nên tích $P(s)$ là số thực.

| $s$ | $L(s, \chi_0)$ | $\lvert L(s, \chi) \rvert^2$ | $L(s, \chi_5)$ | $P(s)$ |
| --- | --- | --- | --- | --- |
| $1.1$ | $8.782$ | $0.813$ | $0.465$ | $3.32$ |
| $1.01$ | $80.784$ | $0.792$ | $0.434$ | $27.77$ |
| $1.001$ | $800.784$ | $0.790$ | $0.431$ | $272.44$ |

Tích này tăng như một hằng số nhân với $\frac{1}{s - 1}$. Nếu có một $L(1, \chi)$ bằng 0, thì tích sẽ bị chặn hoặc tiến tới 0. Mệnh đề tiếp theo chứng tỏ rằng nó không thể tiến tới 0.

::: proposition prop:anpr-complex (Nhiều nhất một không điểm tại điểm 1)
Cho $q \ge 1$, và gọi $P(s) = \prod_\chi L(s, \chi)$ là tích theo mọi đặc trưng modulo $q$.

1. Với $s > 1$ thực, số $P(s)$ là số thực, và $P(s) \ge 1$.
2. Có nhiều nhất một đặc trưng $\chi \ne \chi_0$ modulo $q$ với $L(1, \chi) = 0$. Khi đó không điểm này là đơn, và $\chi$ là đặc trưng thực.

Vậy $L(1, \chi) \ne 0$ với mọi đặc trưng phức $\chi$.
:::

::: proof
Với phần 1, ta cộng chuỗi @eq:anpr-log-l theo mọi đặc trưng. Theo @eq:anch-orthogonality-chi với $a = 1$, tổng $\sum_\chi \chi(p^k)$ bằng $\varphi(q)$ nếu $p^k \equiv 1 \pmod q$, và bằng 0 nếu không. Vậy
$$ \sum_\chi \log L(s, \chi) = \varphi(q) \sum_{p^k \equiv 1 \, (q)} \frac{1}{k \, p^{ks}} \ge 0 . $$ {#eq:anpr-product}
Theo @lem:anpr-log-l, hàm mũ của vế trái là $P(s)$.

Với phần 2, ta xét các thừa số ở gần $s = 1$. Theo @prop:anch-continuation, $L(s, \chi_0)$ có một cực điểm đơn tại đó, nên $(s - 1) L(s, \chi_0)$ bị chặn với $1 < s \le 2$. Các thừa số khác chỉnh hình tại 1. Gọi $m$ là tổng các cấp của các không điểm của chúng tại $s = 1$. Khi đó $P(s) \le C (s - 1)^{m - 1}$ với $1 < s \le 2$, trong đó hằng số $C$ phụ thuộc vào $q$. Nếu $m \ge 2$, thì $P(s) \to 0$ khi $s \to 1$, và điều này mâu thuẫn với phần 1. Vậy $m \le 1$: có nhiều nhất một không điểm, và không điểm đó là đơn.

Bây giờ giả sử $\chi$ là đặc trưng phức, tức là $\chi \ne \bar\chi$. Số $L(1, \bar\chi) = \sum \frac{\overline{\chi(n)}}{n}$ là liên hợp của $L(1, \chi)$. Nếu một trong hai số bằng 0, thì số kia cũng bằng 0. Đó là hai không điểm của hai thừa số khác nhau, và điều này không thể xảy ra.
:::

Chứng minh này đếm các cấp: một cực điểm có thể bù cho một không điểm, nhưng không bù được cho hai. Với một đặc trưng thực, đặc trưng liên hợp chính là nó, nên lập luận này không cho ta điều gì.

## Một không điểm sẽ ảnh hưởng tới các số nguyên tố ra sao

Tạm giả sử một đặc trưng thực $\chi_1$ modulo $q$ có $L(1, \chi_1) = 0$. Không điểm này là đơn, nên $\log L(s, \chi_1) = -\log \frac{1}{s - 1} + O_q(1)$. Các đặc trưng khác cho những số hạng bị chặn. Với $\gcd(a, q) = 1$ ta sẽ được
$$ \sum_{p \equiv a \, (q)} \frac{1}{p^s} = \frac{1 - \chi_1(a)}{\varphi(q)} \log \frac{1}{s - 1} + O_q(1) . $$ {#eq:anpr-ghost}
Một nửa số lớp có $\chi_1(a) = 1$, và các số nguyên tố của những lớp này sẽ hiếm đến mức tổng $\sum \frac1p$ theo chúng hội tụ. Các lớp còn lại sẽ có gấp đôi tỉ lệ thông thường của mình. Ta phải chứng tỏ rằng một đặc trưng thực không thể có $\chi_1(p) = -1$ với hầu hết mọi số nguyên tố.

::: check chk:anpr-complex
1. Tính giới hạn của $(s - 1) P(s)$ khi $s \to 1$ với $q = 5$, từ $L(1, \chi) = 0.8648 + 0.2042 i$ và $L(1, \chi_5) = 0.4304$. So sánh giới hạn này với hàng cuối của bảng.
2. Tìm ba môđun $q > 2$ mà mọi đặc trưng đều là thực. Khi đó @prop:anpr-complex còn nói gì về các môđun này?
3. Giả sử $L(1, \chi) \ne 0$ với mọi $\chi \ne \chi_0$. Từ @eq:anpr-product, chứng tỏ rằng có vô hạn lũy thừa nguyên tố $\equiv 1 \pmod q$. Vì sao điều này là hiển nhiên?
:::
