---
title: "Các ước của p - 1"
source: content/T3-analytic-number-theory/11-bombieri-vinogradov/07-anbv-titchmarsh.md
source_hash: "43654f14"
translator: agent
reviewed_by: ""
---

Trung bình $p - 1$ có bao nhiêu ước? Đây là câu hỏi của Titchmarsh vào năm 1930, và để trả lời, ông cần giả thuyết Riemann tổng quát [@titchmarsh1930].

## Một trường hợp nhỏ và một bảng

Với $x = 20$, các số $p - 1$ là $1, 2, 4, 6, 10, 12, 16, 18$. Chúng có $1 + 2 + 3 + 4 + 4 + 6 + 5 + 6 = 31$ ước. Trung bình của $\tau(n)$ với $n \le 20$ là 3.3, còn với các số $p - 1$ là 3.9.

| $x$ | $\sum_{p \le x} \tau(p - 1)$ | Chia cho $x$ |
| --- | --- | --- |
| $10^4$ | 19069 | 1.9069 |
| $10^5$ | 191593 | 1.9159 |
| $10^6$ | 1926814 | 1.9268 |

Số các số nguyên tố vào khoảng $\frac{x}{\log x}$, nên trung bình của $\tau(p - 1)$ vào khoảng $1.9 \log x$. Nếu lấy mọi số nguyên, trung bình vào khoảng $\log x$. Một số $p - 1$ luôn chẵn khi $p > 2$, và nó chia hết cho 3 với một nửa các số nguyên tố. Tổng quát, $d$ là ước của $p - 1$ với xác suất $\frac{1}{\varphi(d)}$ chứ không phải $\frac1d$. Các tổng $\sum_{d \le y} \frac{1}{\varphi(d)}$ và $\sum_{d \le y} \frac1d$ có thương tiến tới giới hạn $C = 1.9436$.

::: theorem thm:anbv-titchmarsh (Bài toán ước số của Titchmarsh)
Với $x \ge 10$
$$ \sum_{p \le x} \tau(p - 1) = \frac{\zeta(2) \zeta(3)}{\zeta(6)} \, x + O\Big( \frac{x \log\log x}{\log x} \Big) . $$ {#eq:anbv-titchmarsh}
:::

Việc tìm tổng này là [[titchmarsh-divisor-problem|**bài toán ước số Titchmarsh**]].

## Đường hypebol

Tổng này đếm các cặp $(d, m)$ số nguyên dương sao cho $dm + 1$ là một số nguyên tố $p \le x$. Chúng nằm dưới đường hypebol $dm = x - 1$ trong @fig:anbv-hyperbola. Hình vẽ đối xứng, nên ta đếm hai lần các cặp có $d < m$. Với các cặp này $d < \sqrt x$, và đó gần đúng là miền của định lý Bombieri-Vinogradov.

::: figure fig:anbv-hyperbola {fig=t3-anbv-hyperbola width=0.75}
Các cặp $(d, m)$ với $dm = p - 1$ cho các số nguyên tố $p \le 200$, cả hai tọa độ tới 60. Đường thẳng $d = m$ là nét đứt. Dải tô màu là một phần với $d$ gần $\sqrt x$, nơi định lý Bombieri-Vinogradov không vươn tới.
:::

::: proof
Đặt $L = \log x$. Với $x$ bị chặn thì không có gì phải chứng minh, nên có thể lấy $x$ lớn tùy theo nhu cầu.

*Bước 1: tính đối xứng.* Với một số nguyên tố $p \le x$, các ước của $p - 1$ gồm ba loại. Đó là các $d$ với $d^2 < p - 1$, các số $\frac{p - 1}{d}$ ứng với các $d$ này, và $\sqrt{p - 1}$ nếu $p - 1$ là số chính phương. Điều kiện $d^2 < p - 1$ nghĩa là $p > d^2 + 1$. Vậy
$$ \sum_{p \le x} \tau(p - 1) = 2 \sum_{d < \sqrt x} \big( \pi(x; d, 1) - \pi(\min(x, d^2 + 1); d, 1) \big) + O(\sqrt x) . $$ {#eq:anbv-symmetry}

*Bước 2: phần góc.* Ta chặn tổng của $\pi(d^2 + 1; d, 1)$. Với $d \le x^{1/4}$, có nhiều nhất $d$ số nguyên $1 + jd \le d^2 + 1$ với $j \ge 1$, và các $d$ này cho nhiều nhất $\sqrt x$. Với $x^{1/4} < d < \sqrt x$, ta dùng @thm:anls-brun-titchmarsh cho khoảng $(0, d^2 + 1]$. Vì $\log \frac{d^2 + 1}{d} \ge \frac L4$, số các số nguyên tố là $O\big( \frac{d^2}{\varphi(d) L} \big)$. Vì $\frac{d^2}{\varphi(d)} \le \sqrt x \, \frac{d}{\varphi(d)}$, tổng theo $d$ là $O\big( \frac xL \big)$ theo phần thứ nhất của @lem:anbv-phi-sum. Vậy phần góc không quan trọng, và ta cần $2 \sum_{d < \sqrt x} \pi(x; d, 1)$.

*Bước 3: các môđun trong tầm với.* Đặt $D_0 = \sqrt x \, L^{-6}$. Theo @cor:anbv-pi-form với $A = 1$ và lớp $a = 1$, ta có
$$ \sum_{d \le D_0} \pi(x; d, 1) = \operatorname{li}(x) \sum_{d \le D_0} \frac{1}{\varphi(d)} + O\Big( \frac xL \Big) = \operatorname{li}(x) \big( C \log D_0 + O(1) \big) + O\Big( \frac xL \Big) . $$
Ở đây $\log D_0 = \frac L2 - 6 \log L$. Một lần tích phân từng phần cho $\operatorname{li}(x) = \frac xL + O\big( \frac{x}{L^2} \big)$, khi ta tách tích phân của $\frac{1}{\log^2 t}$ tại $\sqrt x$. Vậy tổng là $\frac C2 x + O\big( \frac{x \log L}{L} \big)$.

*Bước 4: khoảng trống.* Với $D_0 < d < \sqrt x$, ta có $\log \frac xd \ge \frac L2$, và @thm:anls-brun-titchmarsh cho $\pi(x; d, 1) = O\big( \frac{x}{\varphi(d) L} \big)$. Theo phần thứ hai của @lem:anbv-phi-sum
$$ \sum_{D_0 < d < \sqrt x} \frac{1}{\varphi(d)} = C \log \frac{\sqrt x}{D_0} + O(1) = O(\log L) . $$ {#eq:anbv-gap}
Vậy khoảng trống đóng góp $O\big( \frac{x \log L}{L} \big)$. Ta cộng các phần lại và nhân với 2.
:::

Trong khoảng trống, một cận trên có độ lớn đúng là đủ, vì khoảng trống này ngắn trên thang của $\log d$.

Theo @fig:anbv-titchmarsh, tổng chia cho $x$ tiến tới giới hạn một cách chậm chạp, đúng như số hạng sai số cho ta chờ đợi: $\frac{\log\log x}{\log x}$ vẫn là 0.19 với $x = 10^6$. Chứng minh chỉ cần lớp $a = 1$. Với một lớp cố định, ta có thể vượt qua $\sqrt x$, và khi đó sai số nhỏ hơn nhiều (@sec:anbv-level).

::: figure fig:anbv-titchmarsh {fig=t3-anbv-titchmarsh width=0.85}
Nét liền: $\frac1x \sum_{p \le x} \tau(p - 1)$ với $x$ từ $10^2$ đến $10^6$, trên một trục lôgarit. Nét đứt: giới hạn $1.9436$.
:::

::: check chk:anbv-titchmarsh
1. Hãy viết các cặp $(d, m)$ ứng với $p = 13$. Trong số đó, @eq:anbv-symmetry đếm những cặp nào trước khi nhân với thừa số 2?
2. Vì sao $\frac xd$ không phải là một cận đủ tốt cho $\pi(x; d, 1)$ trong khoảng trống?
3. Chứng minh cho điều gì với $\sum_{p \le x} \tau(p + 1)$?
:::
