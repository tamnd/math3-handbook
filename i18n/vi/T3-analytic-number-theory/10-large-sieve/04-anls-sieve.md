---
title: "Sàng"
source: content/T3-analytic-number-theory/10-large-sieve/04-anls-sieve.md
source_hash: "7f4cb612"
translator: agent
reviewed_by: ""
---

Các tổng $S(\frac aq)$ không thể cùng lớn tất cả. Bây giờ ta chứng tỏ rằng chúng lớn nếu các số nguyên $n$ với $a_n \ne 0$ tránh một số lớp.

## Một số nguyên tố

Giả sử không có $n$ nào với $a_n \ne 0$ chia hết cho 3. Gọi $A_1$ và $A_2$ là các tổng của các $a_n$ trên lớp 1 và lớp 2 modulo 3. Khi đó $|S(\frac13)|^2 + |S(\frac23)|^2 = 3(|A_1|^2 + |A_2|^2) - |A_1 + A_2|^2$. Số này ít nhất là $\frac12 |A_1 + A_2|^2 = \frac12 |S(0)|^2$. Trong trường hợp tổng quát, ta có điều sau đây.

::: lemma lem:anls-classes
Cho $q$ là một số nguyên không có ước chính phương. Với mỗi số nguyên tố $p \mid q$, cho $\nu(p)$ là một số với $0 \le \nu(p) < p$ sao cho $a_n = 0$ với mọi $n$ trong ít nhất $\nu(p)$ lớp modulo $p$. Khi đó
$$ {\sum_{a \bmod q}}^{\!\!*} \, \Big| S\Big(\frac aq\Big) \Big|^2 \ge h(q) \, |S(0)|^2 , \qquad h(q) = \prod_{p \mid q} \frac{\nu(p)}{p - \nu(p)} . $$ {#eq:anls-classes}
:::

::: proof
Ta chứng minh cận này với $S(\beta + \frac aq)$ và $S(\beta)$ cho mọi số thực $\beta$. Đó là cùng một khẳng định cho các hệ số $a_n e(n\beta)$.

Cho $q = p$ là một số nguyên tố, và gọi $A_b$ là tổng của $a_n e(n\beta)$ trên $n \equiv b \pmod p$. Tổng của $e(\frac{a(b - c)}p)$ trên mọi $a$ modulo $p$ bằng $p$ khi $b = c$ và bằng 0 trong trường hợp còn lại. Vậy $\sum_{a \bmod p} |S(\beta + \frac ap)|^2 = p \sum_b |A_b|^2$. Có nhiều nhất $p - \nu(p)$ số $A_b$ khác 0, và bất đẳng thức Cauchy-Schwarz cho $|S(\beta)|^2 = |\sum_b A_b|^2 \le (p - \nu(p)) \sum_b |A_b|^2$. Vậy tổng trên mọi $a$ ít nhất là $\frac p{p - \nu(p)} |S(\beta)|^2$. Hãy trừ đi số hạng với $a = 0$.

Cho $q = q_1 q_2$ với $\gcd(q_1, q_2) = 1$, và giả sử khẳng định đúng cho $q_1$ và $q_2$. Theo định lý phần dư Trung Hoa, các tổng $\frac{a_1}{q_1} + \frac{a_2}{q_2}$ chạy modulo 1 qua các phân số $\frac aq$ với $\gcd(a, q) = 1$, mỗi phân số đúng một lần. Ta dùng khẳng định cho $q_2$ tại điểm $\beta + \frac{a_1}{q_1}$, rồi khẳng định cho $q_1$ tại $\beta$. Kết quả là $h(q_1) h(q_2) |S(\beta)|^2$. Vậy khẳng định đúng với mọi $q$ không có ước chính phương. Với $q = 1$, nó là một đẳng thức.
:::

## Định lý

::: theorem thm:anls-sieve (Sàng lớn với vai trò một cái sàng)
Cho $\mathcal Z$ là một tập gồm $Z$ số nguyên trong một khoảng $(M, M + N]$, và cho $Q \ge 1$ là một số nguyên. Với mỗi số nguyên tố $p \le Q$, cho $\nu(p)$ là một số nguyên với $0 \le \nu(p) < p$ sao cho $\mathcal Z$ bỏ trống ít nhất $\nu(p)$ lớp modulo $p$. Khi đó
$$ Z \le \frac{N + Q^2}L , \qquad L = \sum_{q \le Q} \mu(q)^2 \prod_{p \mid q} \frac{\nu(p)}{p - \nu(p)} . $$ {#eq:anls-sieve}
:::

::: proof
Đặt $a_n = 1$ khi $n \in \mathcal Z$ và $a_n = 0$ trong trường hợp còn lại. Khi đó $S(0) = Z = \sum |a_n|^2$. Hãy cộng @eq:anls-classes trên các $q \le Q$ không có ước chính phương, và dùng @cor:anls-farey:
$$ Z^2 L \le \sum_{q \le Q} {\sum_{a \bmod q}}^{\!\!*} \, \Big| S\Big(\frac aq\Big) \Big|^2 \le (N + Q^2) Z . $$
Với $Z > 0$, chia cho $ZL$. Số hạng $q = 1$ cho thấy $L \ge 1$.
:::

Chỉ có số các lớp bị bỏ trống là quan trọng. Một $Q$ lớn hơn làm cho cả $L$ và $Q^2$ lớn hơn. Giá trị $Q$ tốt nhất nhỏ hơn hẳn $\sqrt N$ khi có một lớp bị bỏ trống, và ở gần $\sqrt N$ khi một nửa số lớp bị bỏ trống. @fig:anls-sieve cho thấy một trường hợp nhỏ. Ta loại lớp 0 modulo 3, 5 và 7 khỏi 105 số nguyên, và còn lại 48 số. Với $Q = 7$ ta có $L = 1 + \frac12 + \frac14 + \frac16 = \frac{23}{12}$, và cận là $154 \cdot \frac{12}{23} = 80.3$.

::: figure fig:anls-sieve {fig=t3-anls-sieve width=0.9}
Các số nguyên từ 1 đến 105, xếp thành các hàng 15 số. Ô có một dấu là ô bị loại: một vạch cho bội của 3, một dấu chéo cho bội còn lại của 5, một vòng tròn cho bội còn lại của 7. Còn lại 48 ô được tô.
:::

::: example ex:anls-squares (Một nửa số lớp)
Giả sử $\mathcal Z$ bỏ trống ít nhất $\frac{p - 1}2$ lớp modulo mỗi số nguyên tố lẻ $p \le \sqrt N$. Các số chính phương có tính chất này. Ở đây $\frac{\nu(p)}{p - \nu(p)} = \frac{p - 1}{p + 1}$ gần 1 khi $p$ lớn, nên $L$ lớn vào cỡ $Q$. Cụ thể, gọi $f(q)$ là tích của $\frac{p - 1}{p + 1}$ trên $p \mid q$ nếu $q$ lẻ và không có ước chính phương, và $f(q) = 0$ trong trường hợp còn lại. Khi đó $f = 1 * g$ với một hàm nhân tính $g$. Với $p$ lẻ, hàm này có $g(p) = -\frac2{p + 1}$, $g(p^2) = -\frac{p - 1}{p + 1}$, và sau đó chỉ toàn giá trị 0. Ngoài ra $g(2) = -1$ và $g(2^k) = 0$ với $k \ge 2$. Vậy $\sum \frac{|g(n)|}n$ hội tụ, và @thm:ands-mean-value cho $L \sim cQ$, trong đó $c = \frac12 \prod_{p > 2} \big(1 - \frac1p\big) \big(1 + \frac{p - 1}{p(p + 1)}\big) = 0.307\dots$ Với $Q = \lfloor \sqrt N \rfloor$, định lý cho $Z = O(\sqrt N)$. Các số chính phương cho thấy cỡ $\sqrt N$ là đúng. Với các số chính phương không vượt quá $10^4$, giá trị $Q$ tốt nhất là 113, và cận là 627.6. Số thực sự là 100.
:::

## Số nguyên tố trong một khoảng

Cho $x \ge 0$ và $y > 0$. Trong $(x, x + y]$ có thể có bao nhiêu số nguyên tố? Khi $x$ lớn hơn $y$ nhiều, định lý số nguyên tố không trả lời câu hỏi này. Một số nguyên tố $p' > Q$ tránh lớp 0 modulo mỗi $p \le Q$, nên $\nu(p) = 1$, và
$$ L = \sum_{q \le Q} \frac{\mu(q)^2}{\varphi(q)} . $$
Ta viết $\pi(x; q, a)$ cho số các số nguyên tố $p \le x$ với $p \equiv a \pmod q$.

::: theorem thm:anls-brun-titchmarsh (Bất đẳng thức Brun-Titchmarsh)
Tồn tại một hằng số tuyệt đối $C$ sao cho với mọi số nguyên $q \ge 1$ và $a$ với $\gcd(a, q) = 1$, mọi số thực $x \ge 0$ và mọi $y \ge 3q$
$$ \pi(x + y; q, a) - \pi(x; q, a) \le \frac{2y}{\varphi(q) \log(y/q)} \Big(1 + C \, \frac{\log\log(y/q)}{\log(y/q)}\Big) . $$ {#eq:anls-brun-titchmarsh}
Với mọi $y > q$, vế trái là $O\big(\frac y{\varphi(q) \log(y/q)}\big)$ với một hằng số tuyệt đối.
:::

Đây là **bất đẳng thức Brun-Titchmarsh**. Thừa số trong ngoặc là $1 + o(1)$ khi $\frac yq \to \infty$, đều theo $x$, $a$, $q$.

::: proof
Đặt $w = \frac yq$. Các số nguyên $n \equiv a \pmod q$ trong $(x, x + y]$ là các số $n = a + qm$ với $m$ trong một khoảng có nhiều nhất $w + 1$ số nguyên. Cho $Q \ge 2$ là một số nguyên, và gọi $\mathcal Z$ là tập những $m$ trong số đó mà $a + qm$ là một số nguyên tố lớn hơn $Q$. Nếu $p \le Q$ là một số nguyên tố với $p \nmid q$, thì $\mathcal Z$ bỏ trống lớp của các $m$ có $a + qm \equiv 0 \pmod p$. Ta lấy $\nu(p) = 1$ với các $p$ này và $\nu(p) = 0$ với $p \mid q$. Có nhiều nhất $Q$ số nguyên tố không vượt quá $Q$, nên @thm:anls-sieve cho
$$ \pi(x + y; q, a) - \pi(x; q, a) \le \frac{w + 1 + Q^2}{L_q} + Q , \qquad L_q = \sum_{\substack{k \le Q \\ \gcd(k, q) = 1}} \frac{\mu(k)^2}{\varphi(k)} . $$ {#eq:anls-bt-raw}

*Tổng $L_1$.* Ta có $\frac1{p - 1} = \frac1p + \frac1{p^2} + \cdots$. Vậy với $k$ không có ước chính phương, số $\frac1{\varphi(k)}$ là tổng của $\frac1n$ trên mọi $n$ có cùng các thừa số nguyên tố với $k$. Mỗi $n \le Q$ thuộc về một $k \le Q$, và do đó $L_1 \ge \sum_{n \le Q} \frac1n \ge \log Q$.

*Tổng $L_q$.* Viết mỗi $k \le Q$ không có ước chính phương thành $k = dm$ với $d = \gcd(k, q)$. Khi đó $\gcd(m, q) = 1$ và $m \le Q$, nên
$$ L_1 \le \sum_{d \mid q} \frac{\mu(d)^2}{\varphi(d)} \, L_q = \prod_{p \mid q} \Big(1 + \frac1{p - 1}\Big) L_q = \frac q{\varphi(q)} L_q . $$
Do đó $L_q \ge \frac{\varphi(q)}q \log Q$.

*Cách chọn $Q$.* Với $w$ lớn hơn một hằng số tuyệt đối nào đó, đặt $Q = \lfloor \sqrt{w/\log w} \rfloor \ge 2$. Khi đó $Q^2 \le \frac w{\log w}$ và $\log Q = \frac12 \log w + O(\log\log w)$. Số hạng thứ nhất của @eq:anls-bt-raw không vượt quá
$$ \frac q{\varphi(q)} \cdot \frac{w + 1 + w/\log w}{\log Q} = \frac q{\varphi(q)} \cdot \frac{2w}{\log w} \Big(1 + O\Big(\frac{\log\log w}{\log w}\Big)\Big) , $$
và $Q \le \sqrt w$ đi vào số hạng sai số. Vì $qw = y$, đó là điều phải chứng minh. Với $w$ trong một miền bị chặn, vế trái không vượt quá $w + 1 \le 2w$. Khi đó với $3 \le w$, khẳng định đúng với một $C$ lớn, vì $\varphi(q) \le q$ và $\log\log w \ge \log\log 3 > 0$. Với $1 < w \le 3$ ta có $\frac y{\varphi(q) \log w} \ge \frac w{\log 3}$, và điều này cho khẳng định cuối cùng.
:::

Montgomery và Vaughan bỏ được số hạng sai số: vế trái nhỏ hơn $\frac{2y}{\varphi(q) \log(y/q)}$ với mọi $y > q$ [@montgomeryvaughan1973]. Ta trích dẫn điều này và không dùng đến nó. Định lý đúng ngay cả với $q = y^{0.9}$, khi các chương trước không nói gì về các số nguyên tố trong một lớp.

Bảng sau lấy $q = 1$. Cột thứ hai là giá trị nhỏ nhất của $\frac{y + Q^2}L$ theo $Q$, và nó chặn số các số nguyên tố trong $(x, x + y]$ với mọi $x \ge Q$. Cột cuối là số lớn nhất thực sự gặp với $10^6 \le x \le 1.1 \cdot 10^6$.

| $y$ | Cận của sàng | với $Q$ | $2y/\log y$ | Số số nguyên tố lớn nhất gặp ở gần $10^6$ |
| --- | --- | --- | --- | --- |
| $10^2$ | 41.8 | 6 | 43.4 | 15 |
| $10^3$ | 295.8 | 15 | 289.5 | 92 |
| $10^4$ | 2281.5 | 35 | 2171.5 | 753 |
| $10^5$ | 18474.5 | 87 | 17371.8 | 7252 |

Trong khoảng $(10^6, 10^6 + 1000]$ có 75 số nguyên tố. Cận lớn gấp bốn lần. Một thừa số 2 đến từ độ lớn của $x$, vì $\log 10^6 = 2 \log 1000$. Thừa số kia là phần mất đi của cái sàng. @fig:anls-brun-titchmarsh cho thấy mọi độ dài tới 2000.

::: figure fig:anls-brun-titchmarsh {fig=t3-anls-brun-titchmarsh width=0.85}
Số nguyên tố trong các khoảng có độ dài $y$. Nét liền: $2y/\log y$. Nét đứt: số lớn nhất các số nguyên tố trong $(x, x + y]$ với $10^6 \le x \le 1.1 \cdot 10^6$. Chấm chấm: số các số nguyên tố không vượt quá $y$, tức là trường hợp $x = 0$.
:::

## Số nguyên tố sinh đôi

::: corollary cor:anls-twin (Cận của Brun cho các số nguyên tố sinh đôi)
Số các số nguyên tố $p \le x$ sao cho $p + 2$ cũng là số nguyên tố là $O\big(\frac x{\log^2 x}\big)$ với $x \ge 2$, với một hằng số tuyệt đối.
:::

::: proof
Ta có thể giả sử $x \ge 16$. Đặt $Q = \lfloor \sqrt x \rfloor$. Nếu $n > Q$ và $n + 2$ đều là số nguyên tố, thì $n$ tránh các lớp 0 và $-2$ modulo mỗi số nguyên tố $p \le Q$. Vậy $\nu(2) = 1$ và $\nu(p) = 2$ với $p > 2$. Thừa số của $p > 2$ trong $L$ là
$$ \frac2{p - 2} \ge \frac{2p - 1}{(p - 1)^2} = \Big(1 - \frac1p\Big)^{-2} - 1 = \sum_{k \ge 1} \frac{\tau(p^k)}{p^k} , $$
vì $2(p - 1)^2 - (2p - 1)(p - 2) = p \ge 0$. Như trong chứng minh trước, ta cộng trên mọi $n$ có cùng các thừa số nguyên tố, và được $L \ge \sum \frac{\tau(n)}n$ trên các số lẻ $n \le Q$. Các số $n$ chẵn không làm thay đổi cỡ của tổng: với $n = 2^j m$ ta có
$$ \sum_{n \le Q} \frac{\tau(n)}n \le \sum_{j \ge 0} \frac{j + 1}{2^j} \sum_{\substack{m \le Q \\ m \text{ lẻ}}} \frac{\tau(m)}m \le 4L . $$
Vế trái là $\sum_{ab \le Q} \frac1{ab} \ge \big(\sum_{a \le \sqrt Q} \frac1a\big)^2 \ge \frac14 \log^2 Q$. Vậy $L \ge \frac1{16} \log^2 Q$. Vì $x \ge 16$, ta có $Q \ge \frac12 \sqrt x \ge x^{1/4}$ và $L \ge \frac1{256} \log^2 x$. Theo @thm:anls-sieve, số các số nguyên tố sinh đôi không vượt quá $\sqrt x + \frac{2x}L = O\big(\frac x{\log^2 x}\big)$.
:::

Theo phép lấy tổng từng phần, tổng của $\frac1p$ trên mọi $p$ với $p + 2$ nguyên tố hội tụ. Ta không biết liệu có vô hạn số nguyên tố sinh đôi hay không.

::: check chk:anls-sieve
1. Một tập số nguyên trong một khoảng có độ dài $N$ bỏ trống một lớp modulo 2, 3 và 5. @thm:anls-sieve cho điều gì với $Q = 6$?
2. Trong chứng minh của @thm:anls-brun-titchmarsh, vì sao $\nu(p) = 0$ với $p \mid q$?
:::
