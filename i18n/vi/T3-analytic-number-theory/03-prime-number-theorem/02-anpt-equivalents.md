---
title: "Một định lý dưới nhiều dạng"
source: content/T3-analytic-number-theory/03-prime-number-theorem/02-anpt-equivalents.md
source_hash: "5220aaf5"
translator: agent
reviewed_by: ""
---

Hàm $\pi(x)$ đếm mỗi số nguyên tố với trọng số 1. Hàm $\psi(x) = \sum_{n \le x} \Lambda(n)$ đếm các lũy thừa của $p$ với trọng số $\log p$. Số hạng chính của nó là $x$, và chuỗi Dirichlet của nó là $-\frac{\zeta'(s)}{\zeta(s)}$. Vậy ta chứng minh định lý cho $\psi$ rồi chuyển sang $\pi$.

## Bốn phát biểu

Tại $x = 10^6$ ta có $\psi(x) = 999\,586.60$ và $\theta(x) = 998\,484.18$. Hiệu vào khoảng $1102$, không xa $\sqrt x = 1000$. Nói chung, một số nguyên tố $p \le x$ có $\big\lfloor \frac{\log x}{\log p} \big\rfloor$ lũy thừa không vượt quá $x$, nên tổng trọng số của nó trong $\psi(x)$ không vượt quá $\log x$. Với $\pi(x) \le \frac{4x}{\log x}$ khi $x \ge 2$ (@thm:cheb-bounds, và @ex:ands-theta-pi cho $x$ thực), ta được
$$ 0 \le \psi(x) \le \pi(x) \log x \le 4x . $$ {#eq:anpt-psi-bound}
Chỉ các số nguyên tố $p \le \sqrt x$ có lũy thừa bậc hai không vượt quá $x$. Vậy với $x \ge 4$
$$ 0 \le \psi(x) - \theta(x) \le \pi(\sqrt x) \log x \le \frac{4 \sqrt x}{\log \sqrt x} \log x = 8 \sqrt x , $$ {#eq:anpt-psi-theta}
và hiệu này bằng 0 với $x < 4$.

::: proposition prop:anpt-equivalents (Các dạng của định lý số nguyên tố)
Gọi $p_n$ là số nguyên tố thứ $n$. Các phát biểu sau tương đương với nhau, khi $x \to \infty$ và $n \to \infty$.

(a) $\pi(x) \sim \frac{x}{\log x}$.

(b) $\theta(x) \sim x$.

(c) $\psi(x) \sim x$.

(d) $p_n \sim n \log n$.
:::

::: proof
Theo @ex:ands-theta-pi, $\frac{\theta(x)}{x} = \frac{\pi(x) \log x}{x} + O\big( \frac{1}{\log x} \big)$. Vậy (a) và (b) tương đương. Theo @eq:anpt-psi-theta, $\frac{\psi(x)}{x} = \frac{\theta(x)}{x} + O\big( \frac{1}{\sqrt x} \big)$. Vậy (b) và (c) tương đương.

Giả sử (a), và lấy $x = p_n$. Khi đó $\pi(p_n) = n$, nên $n = \frac{p_n}{\log p_n} (1 + o(1))$. Lấy lôgarit của phương trình này, ta được $\log n = \log p_n - \log \log p_n + o(1)$. Vậy $\log n \sim \log p_n$. Nhân hai hệ thức, ta được $n \log n \sim p_n$.

Giả sử (d). Với $x \ge 2$, đặt $n = \pi(x)$, khi đó $p_n \le x < p_{n + 1}$. Cả hai đầu đều $\sim n \log n$, vì $(n + 1) \log(n + 1) \sim n \log n$. Vậy $x \sim n \log n$. Như trên, từ đó ta được $\log x \sim \log n$, và $n \sim \frac{x}{\log n} \sim \frac{x}{\log x}$.
:::

::: example ex:anpt-nth-prime (Số nguyên tố thứ 10 000)
Số hạng chính với $n = 10^4$ là $10^4 \log 10^4 = 92\,103$. Số nguyên tố thứ 10 000 là $104\,729$, lớn gấp $1.1371$ lần. Với $n = 10, 100, 1000$, các thương là $1.2595$, $1.1748$ và $1.1464$. Chúng giảm chậm, vì chứng minh đã thay $\log p_n$ bằng $\log n$, và hiệu của hai số này vào khoảng $\log \log n$.
:::

## Số hạng sai số cũng chuyển được

Giả sử bạn biết $\psi(x) - x$ nhỏ đến đâu. Khi đó bạn biết gì về $\pi(x)$? Lúc này đại lượng nên so sánh với $\pi(x)$ là $\operatorname{li}(x)$, không phải $\frac{x}{\log x}$.

::: proposition prop:anpt-transfer (Từ ψ sang π với sai số)
Cho $E \colon [2, \infty) \to [0, \infty)$ khả tích Riemann trên mỗi khoảng bị chặn, và giả sử $\psi(x) = x + O(E(x))$ với $x \ge 2$. Khi đó với $x \ge 2$
$$ \pi(x) = \operatorname{li}(x) + O\Big( \frac{E(x) + \sqrt x}{\log x} + \int_2^x \frac{E(t)}{t \log^2 t}\, dt \Big) . $$ {#eq:anpt-transfer}
Hằng số chỉ phụ thuộc vào hằng số trong giả thiết.
:::

::: proof
Đặt $R(x) = \theta(x) - x$. Phép lấy tổng từng phần với các số hạng $\log p$ và hàm $\frac{1}{\log t}$ cho ta $\pi(x) = \frac{\theta(x)}{\log x} + \int_2^x \frac{\theta(t)}{t \log^2 t}\, dt$. Tích phân từng phần cho ta $\operatorname{li}(x) = \frac{x}{\log x} - \frac{2}{\log 2} + \int_2^x \frac{t}{t \log^2 t}\, dt$. Hiệu của chúng có công thức chính xác
$$ \pi(x) - \operatorname{li}(x) = \frac{R(x)}{\log x} + \frac{2}{\log 2} + \int_2^x \frac{R(t)}{t \log^2 t}\, dt . $$ {#eq:anpt-transfer-exact}
Theo @eq:anpt-psi-theta, $R(t) = O(E(t) + \sqrt t)$. Phần $\sqrt t$ cho ta tích phân $\int_2^x \frac{dt}{\sqrt t \log^2 t}$. Ta cắt tích phân này tại $\sqrt x$. Phần thứ nhất không vượt quá $\frac{2 x^{1/4}}{\log^2 2}$, và phần thứ hai không vượt quá $\frac{2 \sqrt x}{\log^2 \sqrt x} = \frac{8 \sqrt x}{\log^2 x}$. Cả hai đều là $O\big( \frac{\sqrt x}{\log x} \big)$, và hằng số $\frac{2}{\log 2}$ cũng vậy.
:::

Tại $x = 10^6$, ba số hạng ở vế phải của @eq:anpt-transfer-exact là $-109.7$, $2.9$ và $-21.7$, và tổng là $-128.5$. Ở đây $R(x) = -1515.8$, và phần lớn số này là $\theta(x) - \psi(x)$. Vậy bình phương của các số nguyên tố là lý do chính khiến $\operatorname{li}(x)$ lớn hơn $\pi(x)$ trong bảng.

Nếu $E(x) = \sqrt x \log^2 x$ thì tích phân không vượt quá $2 \sqrt x$, và $\pi(x) = \operatorname{li}(x) + O(\sqrt x \log x)$. Chương 7 chứng tỏ rằng giả thuyết Riemann cho ta điều này. Với $E(x) = \frac{x}{\log^2 x}$, xem @exr:anpt-transfer-log.

## Khai triển của li

Hiệu giữa $\operatorname{li}(x)$ và $\frac{x}{\log x}$ lớn đến đâu? Tích phân từng phần đã cho ta số hạng tiếp theo, và ta có thể lặp lại phép này.

::: proposition prop:anpt-li-expansion (Khai triển của tích phân lôgarit)
Cho $K \ge 1$ là một số nguyên. Với $x \ge 2$
$$ \operatorname{li}(x) = \sum_{k = 1}^K \frac{(k - 1)!\, x}{\log^k x} + O_K\Big( \frac{x}{\log^{K + 1} x} \Big) . $$ {#eq:anpt-li-expansion}
Nói riêng, $\operatorname{li}(x) \sim \frac{x}{\log x}$, và định lý số nguyên tố cũng tương đương với $\pi(x) \sim \operatorname{li}(x)$.
:::

::: proof
Với $k \ge 1$, tích phân từng phần cho ta
$$ \int_2^x \frac{dt}{\log^k t} = \frac{x}{\log^k x} - \frac{2}{\log^k 2} + k \int_2^x \frac{dt}{\log^{k + 1} t} . $$
Ta bắt đầu với $k = 1$ và dùng công thức $K$ lần. Kết quả là tổng trong mệnh đề, một hằng số phụ thuộc vào $K$, và tích phân $K! \int_2^x \frac{dt}{\log^{K + 1} t}$. Ta cắt tích phân này tại $\sqrt x$. Phần tới $\sqrt x$ không vượt quá $\frac{\sqrt x}{\log^{K + 1} 2}$, và phần từ đó trở đi không vượt quá $\frac{x}{\log^{K + 1} \sqrt x} = \frac{2^{K + 1} x}{\log^{K + 1} x}$. Tất cả đều là $O_K\big( \frac{x}{\log^{K + 1} x} \big)$.
:::

@fig:anpt-li cho thấy ba số hạng tốt hơn một số hạng rất nhiều. Vậy 25 số hạng có tốt hơn 12 số hạng không? Với $x = 10^6$, các tổng riêng như sau.

| $K$ | 1 | 2 | 3 | 6 | 12 | 25 |
| --- | --- | --- | --- | --- | --- | --- |
| tổng | 72 382.4 | 77 621.6 | 78 380.1 | 78 609.7 | 78 626.5 | 78 678.3 |

Giá trị đúng là $78\,626.5$. Thương của số hạng thứ $k + 1$ và số hạng thứ $k$ là $\frac{k}{\log x}$. Vậy các số hạng nhỏ dần khi $k < \log x = 13.8$, rồi sau đó tăng không bị chặn. Với mỗi $x$ cố định, chuỗi vô hạn phân kỳ. Mệnh đề nói về $K$ cố định và $x \to \infty$, và trong trường hợp đó khai triển là đủ dùng.

::: figure fig:anpt-li {fig=t3-anpt-li width=0.9}
Tổng của $K$ số hạng đầu tiên trong khai triển, chia cho $\operatorname{li}(x)$, với $K = 1$ (nét liền), $K = 2$ (nét đứt) và $K = 3$ (chấm chấm). Trục ngang theo thang lôgarit.
:::

::: check chk:anpt-equivalents
1. Tổng $\psi(100)$ đếm những lũy thừa nguyên tố nào mà $\theta(100)$ không đếm? Có bao nhiêu lũy thừa như vậy?
2. Dùng $\pi(x) \ge \frac{cx}{\log x}$ với một hằng số $c > 0$, và không dùng định lý số nguyên tố, hãy chứng tỏ $\log p_n \sim \log n$.
3. Tìm một hằng số $a$ sao cho $\frac{x}{\log x - a} = \frac{x}{\log x} + \frac{x}{\log^2 x} + O\big( \frac{x}{\log^3 x} \big)$ với $x$ lớn.
:::
