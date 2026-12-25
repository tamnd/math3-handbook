---
title: "Lôgarit và hàm mũ"
source: content/T5-local-fields/04-complete-dvrs/06-lcdv-logarithm.md
source_hash: "8d26846a"
translator: agent
reviewed_by: ""
---

Trong mục này, $K$ có đặc số $0$ và $k$ có đặc số $p > 0$. Ta viết $v$ thay cho $v_K$ và $e$ thay cho $e_K$. Các chuỗi của lôgarit và của hàm mũ có mẫu số, và trước hết ta đo độ lớn của chúng.

::: lemma lem:lcdv-denominators (Định giá của $n$ và của $n!$) {lean="none: thư viện này chỉ có định giá của các giai thừa, không có các cận cho các số hạng"}
Với mỗi số nguyên $n \geq 1$,
$$ v(n) \leq \frac{e(n - 1)}{p - 1} , \qquad v(n!) = \frac{e(n - s_p(n))}{p - 1} \leq \frac{e(n - 1)}{p - 1} , \qquad v(n) \leq e\log_p n . $$ {#eq:lcdv-denominators}
Ở đây $s_p(n) \geq 1$ là tổng các chữ số của $n$ trong cơ số $p$, và $\log_p$ là lôgarit thực cơ số $p$.
:::

::: proof
Công thức cho $n!$ là công thức Legendre (@thm:cheb-legendre-formula) nhân với $e = v(p)$. Vì $n$ là ước của $n!$, ta suy ra khẳng định đầu tiên. Nếu $p^a$ là ước của $n$ thì $p^a \leq n$ và $a \leq \log_p n$.
:::

Với $x \in \mathfrak{m}_K$, ta có $v(x^n/n) \geq n - e\log_p n \to \infty$. Vậy chuỗi
$$ \log u = \sum_{n \geq 1} \frac{(-1)^{n + 1}}n (u - 1)^n , \qquad u \in U_K^{(1)} , $$ {#eq:lcdv-log}
hội tụ. Hàm $U_K^{(1)} \to K$ này là **lôgarit p-adic**. Đối với chuỗi $x^n/n!$, công thức thứ hai cho $v(x^n/n!) \geq v(x) + (n - 1)\bigl( v(x) - \frac e{p - 1} \bigr)$. Vậy chuỗi
$$ \exp x = \sum_{n \geq 0} \frac{x^n}{n!} , \qquad v(x) > \frac e{p - 1} , $$ {#eq:lcdv-exp}
hội tụ, và nó xác định **hàm mũ p-adic**. Đối với $\mathbb{Q}_p$, hàm này xác định trên $p\mathbb{Z}_p$ nếu $p$ lẻ, và trên $4\mathbb{Z}_2$ nếu $p = 2$.

@fig:lcdv-logarithm cho thấy định giá của các số hạng của lôgarit. Phép chia cho $n$ làm mất chữ số tại các bội của $p$, nhưng đường thẳng $n\,v(x)$ tăng nhanh hơn mọi phần bị mất.

::: figure fig:lcdv-logarithm {fig=t5-lcdv-logarithm width=0.95}
Định giá $n\,v(x) - v(n)$ của các số hạng $x^n/n$ theo $n$. Bên trái: $\mathbb{Q}_5$ với $v(x) = 1$. Số hạng đầu tiên có định giá nhỏ nhất, và không có số hạng nào khác đạt tới giá trị đó. Bên phải: $\mathbb{Q}_2$ với $v(x) = 1$. Hai số hạng $n = 1$ và $n = 2$ đều có định giá $1$, và chúng có thể triệt tiêu nhau.
:::

::: theorem thm:lcdv-log-exp (Lôgarit và hàm mũ) {lean="none: Mathlib không có lôgarit p-adic, cũng không có hàm mũ p-adic"}
1. $\log: U_K^{(1)} \to K$ là một đồng cấu liên tục: $\log(uw) = \log u + \log w$.
2. Với mỗi số nguyên $n > \frac e{p - 1}$, lôgarit là một đẳng cấu của các nhóm tôpô $U_K^{(n)} \to \mathfrak{m}_K^n$, và ánh xạ ngược của nó là $\exp$. Với $u \in U_K^{(n)}$, ta có $v(\log u) = v(u - 1)$.
3. Hạt nhân của $\log$ trên $U_K^{(1)}$ là nhóm các căn của đơn vị trong $K$ có cấp là một lũy thừa của $p$.
:::

::: proof
**Kế hoạch.** Các quy tắc cho $\log$ và $\exp$ là những đồng nhất thức giữa các chuỗi lũy thừa hình thức trên $\mathbb{Q}$. Ta chứng tỏ rằng có thể thay các phần tử của $K$ vào chúng, vì mọi số hạng tiến tới $0$ và có thể được cộng theo thứ tự bất kỳ.

**Phần 1, quy tắc cho tích.** Trong vành $\mathbb{Q}[[X, Y]]$, ta có
$$ \log(1 + X) + \log(1 + Y) = \log(1 + Z) , \qquad Z = X + Y + XY . $$ {#eq:lcdv-formal-log}
Khi $X = 0$, cả hai vế là $\log(1 + Y)$, và các đạo hàm theo $X$ là $\frac1{1 + X}$ và $\frac{1 + Y}{(1 + X)(1 + Y)}$. Vậy hai vế bằng nhau. Bây giờ lấy $x, y \in \mathfrak{m}_K$ và đặt $z = x + y + xy$. Ta có
$$ \frac{z^n}n = \sum_{i, j} \frac{c_{ij}^{(n)}}n\,x^iy^j , \qquad c_{ij}^{(n)} \in \mathbb{Z} , \qquad c_{ij}^{(n)} = 0 \text{ trừ khi } n \leq i + j \leq 2n . $$
Một số hạng có định giá ít nhất là $i + j - e\log_p n \geq n - e\log_p n$. Với mỗi cận cho trước, chỉ có hữu hạn bộ ba $(n, i, j)$ cho một số hạng có định giá nhỏ hơn cận đó. Theo @lem:lcmp-double-series, ta có thể lấy tổng theo $n$ trước. Hệ số của $x^iy^j$ trở thành hệ số trong @eq:lcdv-formal-log. Vậy $\log((1 + x)(1 + y)) = \log(1 + x) + \log(1 + y)$.

**Độ lớn của lôgarit.** Cho $x \in K$ với $m = v(x) > \frac e{p - 1}$. Với $j \geq 2$, bổ đề cho ta
$$ v\Bigl( \frac{x^j}j \Bigr) \geq jm - \frac{e(j - 1)}{p - 1} = m + (j - 1)\Bigl( m - \frac e{p - 1} \Bigr) > m . $$ {#eq:lcdv-log-size}
Vậy số hạng đầu tiên của lôgarit là lớn nhất, và $v(\log(1 + x)) = m$. Đây là khẳng định thứ hai của phần 2. Nó cho thấy $\log$ là đơn ánh trên $U_K^{(n)}$ và ánh xạ nhóm này vào $\mathfrak{m}_K^n$. Nó cũng cho thấy $\log$ liên tục tại $1$, và một đồng cấu liên tục tại $1$ thì liên tục.

**Phần 2, ánh xạ ngược.** Đặt $\delta = m - \frac e{p - 1} > 0$ với $m = v(x) \geq n$. Các số hạng của $y = \exp x - 1$ thỏa mãn
$$ v\Bigl( \frac{x^j}{j!} \Bigr) \geq m + (j - 1)\delta \qquad (j \geq 1) , $$ {#eq:lcdv-exp-size}
nên $\exp x \in U_K^{(n)}$. Trong $\mathbb{Q}[[X]]$, ta có $\log(\exp X) = X$, vì cả hai vế có hạng tử tự do $0$ và đạo hàm $1$. Để thay $x$ vào đồng nhất thức này, ta khai triển
$$ \frac{y^r}r = \sum_{j_1, \dots, j_r \geq 1} \frac1r \prod_{i = 1}^r \frac{x^{j_i}}{j_i!} . $$
Đặt $J = j_1 + \dots + j_r$. Theo @eq:lcdv-exp-size và bất đẳng thức đầu tiên của bổ đề, một số hạng như vậy có định giá ít nhất là
$$ rm + (J - r)\delta - \frac{e(r - 1)}{p - 1} = m + (J - 1)\delta . $$
Chỉ có hữu hạn bộ chỉ số với một $J$ cho trước. Vậy các số hạng tiến tới $0$ và có thể được cộng theo thứ tự bất kỳ, và $\log(\exp x) = x$. Do đó $\log$ ánh xạ $U_K^{(n)}$ lên $\mathfrak{m}_K^n$, và ánh xạ ngược là $\exp$. Ánh xạ ngược liên tục, vì $v(\exp x - 1) = v(x)$.

**Phần 3.** Nếu $\zeta \in U_K^{(1)}$ có cấp hữu hạn $m$ thì $m\log\zeta = \log 1 = 0$, nên $\log\zeta = 0$. Ngược lại, giả sử $\log u = 0$ với $u \in U_K^{(1)}$. Theo @lem:lcdv-p-power, lũy thừa bậc $p$ nâng mức lên, nên $u^{p^s} \in U_K^{(n)}$ với một $s$ nào đó và một $n$ như trong phần 2. Lôgarit của $u^{p^s}$ là $p^s\log u = 0$, và $\log$ là đơn ánh trên $U_K^{(n)}$. Vậy $u^{p^s} = 1$. Một căn của đơn vị có cấp là lũy thừa của $p$ thì thuộc $U_K^{(1)}$, vì $k^\times$ không có phần tử nào có cấp $p$.
:::

Vì $\exp$ là ánh xạ ngược của một đồng cấu, ta có $\exp(x + y) = \exp x\exp y$ trên miền xác định của nó.

::: example ex:lcdv-log-six (Lôgarit của 6 trong $\mathbb{Q}_5$)
Với $x = 5$, các số hạng là $5$, $-\frac{25}2$, $\frac{125}3$, $-\frac{625}4$, $\frac{5^5}5 = 5^4$, v.v. Định giá của chúng là $1, 2, 3, 4, 4, 6, 7, \ldots$ Vậy năm số hạng là đủ modulo $5^6$. Tổng là
$$ \log 6 = 0 + 1 \cdot 5 + 2 \cdot 5^2 + 4 \cdot 5^3 + 2 \cdot 5^4 + 0 \cdot 5^5 + \cdots $$
Nói riêng, $\log 6 \equiv 55 \pmod{125}$. Quy tắc $v(\log u) = v(u - 1)$ đúng ở đây, vì cả hai vế bằng $1$. Lôgarit của $6^5$ là $5\log 6$, và điều này giải thích bảng của @sec:lcdv-opening: $v(6^{5^n} - 1) = v(5^n\log 6) = n + 1$.
:::

::: example ex:lcdv-log-minus-one (Một chuỗi có tổng 0)
Trong $\mathbb{Q}_2$, phần tử khả nghịch $-1 = 1 - 2$ là một căn của đơn vị, nên $\log(-1) = 0$. Chuỗi tương ứng là
$$ 0 = -\log(-1) = 2 + \frac{2^2}2 + \frac{2^3}3 + \frac{2^4}4 + \cdots $$ {#eq:lcdv-two-series}
Vậy các số hữu tỉ $\sum_{n \leq N} 2^n/n$ chia hết cho những lũy thừa cao của $2$. Với $N = 10$, $20$ và $39$, số mũ của $2$ là $10$, $21$ và $37$. Không có tổng hữu hạn nào bằng $0$, vì mọi số hạng đều là số thực dương. Đây là một khẳng định về các phân số thông thường, và không dễ thấy nó nếu không dùng $\mathbb{Q}_2$.
:::

::: pitfall pit:lcdv-domains (Hai miền xác định khác nhau)
Lôgarit xác định khi $v(u - 1) > 0$, còn hàm mũ chỉ xác định khi $v(x) > \frac e{p - 1}$. Trong $\mathbb{Q}_2$, số $\log 3$ xác định và có định giá $2$. Vậy $\exp(\log 3)$ xác định, nhưng nó bằng $-3$ chứ không phải $3$: ta có $\log(-3) = \log(-1) + \log 3 = \log 3$ và $-3 \in 1 + 4\mathbb{Z}_2$. Công thức $\exp(\log u) = u$ chỉ đúng trên $U_K^{(n)}$ với $n > \frac e{p - 1}$. Chuỗi của $\exp 1$ không hội tụ trong $\mathbb{Q}_p$ (@exr:padl-exponential).
:::

::: check chk:lcdv-logarithm
1. $\exp x$ xác định với những $x \in \mathbb{Q}_3$ nào, và $\log u$ xác định với những $u$ nào?
2. Cần bao nhiêu số hạng của chuỗi để có $\log 8$ trong $\mathbb{Q}_7$ modulo $7^4$?
3. Tính $\log 11$ trong $\mathbb{Q}_5$ modulo $125$. Số $a$ nào modulo $25$ thỏa mãn $6^a \equiv 11 \pmod{125}$?
:::
