---
title: Các biến cố hiếm giảm theo hàm mũ
source: content/P3-probability-theory/08-large-deviations/01-ldev-rare.md
source_hash: "8cbcf593"
translator: agent
reviewed_by: ""
---

Mục này tính chính xác đuôi $\mathbb{P}(S_n \ge xn)$ của số lần ra mặt ngửa, và thấy rằng nó giảm như $e^{-n I(x)}$ với một hàm $I$ tường minh. Định lý giới hạn trung tâm cho số mũ sai.

## Đồng xu ở xa kỳ vọng

Cho $S_n$ là số lần ra mặt ngửa trong $n$ lần tung một đồng xu cân đối, nên $\mathbb{P}(S_n = k) = \binom{n}{k} 2^{-n}$. Đuôi $\mathbb{P}(S_n \ge xn)$ là một tổng hữu hạn, nhưng với $n$ lớn, các số hạng của nó nhỏ hơn nhiều so với các số dấu phẩy động nhỏ nhất. Hàm Go `BinomialTail` cộng các lôgarit của các số hạng, tính tương đối so với số hạng lớn nhất, nên nó giữ được toàn bộ độ chính xác tương đối. Với $x = 0.6$, hàm này cho bảng sau. Hàng “chuẩn” là xấp xỉ $1 - \Phi(2(x - \frac12)\sqrt{n})$ của định lý giới hạn trung tâm, và hàng “Chernoff” là cận của @ex:lln-chernoff-coin.

| $n$ | $10$ | $50$ | $100$ | $200$ | $500$ | $1000$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\mathbb{P}(S_n \ge 0.6n)$ | $0.37695$ | $0.10132$ | $0.028444$ | $0.0028426$ | $4.4700 \times 10^{-6}$ | $1.3642 \times 10^{-10}$ |
| $-\frac1n \log \mathbb{P}(S_n \ge 0.6n)$ | $0.0976$ | $0.0458$ | $0.0356$ | $0.0293$ | $0.0246$ | $0.0227$ |
| chuẩn | $0.26354$ | $0.07865$ | $0.022750$ | $0.0023389$ | $3.8721 \times 10^{-6}$ | $1.2698 \times 10^{-10}$ |
| Chernoff | $0.8176$ | $0.3654$ | $0.13351$ | $0.017826$ | $4.2426 \times 10^{-5}$ | $1.7999 \times 10^{-9}$ |

Hàng thứ hai giảm chậm về một giới hạn. Trong @fig:ldev-opening, ở đầu chương, lôgarit của đuôi gần như là một đường thẳng theo $n$, và hệ số góc của đường thẳng là $-I(0.6)$, với
$$ I(x) = x \log (2x) + (1 - x) \log \big(2(1 - x)\big) , \qquad 0 \le x \le 1 . $$ {#eq:ldev-coin-rate}
Ở đây $I(0.6) = 0.6 \log 1.2 + 0.4 \log 0.8 = 0.020136$. Đây là số $D(0.6 \,\|\, 0.5)$ của @ex:lln-chernoff-coin.

## Giảm theo hàm mũ với một số mũ tường minh

Cận Chernoff cho $\mathbb{P}(S_n \ge xn) \le e^{-n I(x)}$ với $x \ge \frac12$ (@thm:chernoff-bound). Một cận dưới có cùng dạng chỉ cần một số hạng của tổng.

::: example ex:ldev-coin-bounds (Cả hai cận cho một đồng xu cân đối)
Cho $\frac12 \le x < 1$, cho $k = \lceil xn \rceil$ là số nguyên nhỏ nhất với $k \ge xn$, và đặt $y = k/n$. Ta khẳng định
$$ \frac{1}{n + 1} \, e^{-n I(y)} \le \mathbb{P}(S_n \ge xn) \le e^{-n I(x)} . $$ {#eq:ldev-coin-bounds}
Vế phải là cận Chernoff. Với vế trái, ta so sánh đồng xu cân đối với đồng xu cho mặt ngửa với xác suất $y$. Một phép tính ngắn cho
$$ 2^{-n} = y^k (1 - y)^{n - k} \, e^{-n I(y)} , $$
vì $\log$ của vế phải là $k \log y + (n - k) \log (1 - y) - k \log (2y) - (n - k) \log (2(1 - y)) = -n \log 2$. Vậy
$$ \mathbb{P}(S_n \ge xn) \ge \mathbb{P}(S_n = k) = \binom{n}{k} y^k (1 - y)^{n - k} \, e^{-n I(y)} . $$
Thừa số $\binom{n}{k} y^k (1 - y)^{n - k}$ là khối lượng tại $k$ của phân phối nhị thức với $n$ phép thử và xác suất thành công $y = k/n$. Các khối lượng của nó tăng cho tới $k$ và giảm sau $k$, vì tỉ số giữa các khối lượng tại $j + 1$ và $j$ là $\frac{(n - j) y}{(j + 1)(1 - y)}$, tỉ số này ít nhất là $1$ đúng khi $j + 1 \le k + y$. Vậy khối lượng tại $k$ là lớn nhất trong $n + 1$ khối lượng có tổng $1$, và nó ít nhất là $1/(n + 1)$.
:::

Vì $y \to x$ và $I$ liên tục trên $[0, 1]$, hai vế của @eq:ldev-coin-bounds cho
$$ \lim_{n \to \infty} \frac1n \log \mathbb{P}(S_n \ge xn) = -I(x) , \qquad \frac12 \le x \le 1 . $$ {#eq:ldev-coin-limit}
Với $x = 1$, đây là giá trị chính xác $\mathbb{P}(S_n = n) = 2^{-n}$, và $I(1) = \log 2$. Các thừa số là lũy thừa của $n$, như $1/(n + 1)$, gây ra sự tiến chậm trong bảng: $\frac1n \log (n + 1)$ vẫn còn bằng $0.0069$ tại $n = 1000$. Một phép đếm tinh hơn bằng công thức Stirling (@thm:stirling) cho thấy thừa số thực sự có cỡ $1/\sqrt{n}$, như @fig:lln-chernoff của P1 gợi ý.

## Định lý giới hạn trung tâm nói gì

Định lý giới hạn trung tâm mô tả $S_n$ ở thang $\sqrt{n}$: $\mathbb{P}(S_n \ge \frac n2 + \frac{a}{2}\sqrt{n}) \to 1 - \Phi(a)$ với mỗi $a$ cố định. Biến cố $\{S_n \ge xn\}$ với $x > \frac12$ nằm ở thang $n$: ở đây $a = 2(x - \frac12)\sqrt{n} \to \infty$, và định lý chỉ nói rằng xác suất tiến tới $0$. Đuôi chuẩn $1 - \Phi(a)$ hành xử như $e^{-a^2/2}$, tức là $e^{-2n(x - 1/2)^2}$. Vậy xấp xỉ chuẩn có số mũ $2(x - \frac12)^2$ thay cho $I(x)$. Chuỗi Taylor của @eq:ldev-coin-rate tại $\frac12$ là
$$ I(x) = 2 \Big(x - \frac12\Big)^2 + \frac43 \Big(x - \frac12\Big)^4 + \cdots , $$
nên hai số mũ khớp nhau đến cấp hai. Tại $x = 0.6$, chúng là $0.020136$ và $0.02$, và xấp xỉ chuẩn tốt cho tới $n = 1000$. Tại $x = 0.8$, chúng là $0.192745$ và $0.18$, và sai số tăng theo hàm mũ:

| $n$ | $50$ | $100$ | $200$ | $500$ | $1000$ |
| --- | --- | --- | --- | --- | --- |
| $\mathbb{P}(S_n \ge 0.8n)$ | $1.1931 \times 10^{-5}$ | $5.5795 \times 10^{-10}$ | $1.6920 \times 10^{-18}$ | $8.2981 \times 10^{-44}$ | $8.2250 \times 10^{-86}$ |
| chuẩn | $1.1045 \times 10^{-5}$ | $9.8659 \times 10^{-10}$ | $1.0760 \times 10^{-17}$ | $2.4232 \times 10^{-41}$ | $1.4078 \times 10^{-80}$ |
| tỉ số | $0.926$ | $1.77$ | $6.36$ | $292$ | $1.71 \times 10^5$ |

Từ $n = 500$ trở đi, xấp xỉ chuẩn còn lớn hơn cả cận Chernoff, vốn là một cận trên của giá trị thực. Định lý giới hạn trung tâm là một phát biểu về các độ lệch cỡ $\sqrt{n}$, và nó không nói được điều gì đáng tin cậy về các độ lệch cỡ $n$.

::: pitfall pit:ldev-clt-tails (Xấp xỉ chuẩn ở đuôi xa)
Một sai số tương đối nhỏ trong số mũ trở thành một thừa số lớn: $e^{n(0.192745 - 0.18)} = e^{12.7}$ với $n = 1000$. Hãy dùng xấp xỉ chuẩn cho $\mathbb{P}(S_n \ge \frac n2 + a\sqrt{n})$ với $a$ có cỡ vừa phải, và dùng hàm tốc độ $I$ cho $\mathbb{P}(S_n \ge xn)$ với $x$ cố định.
:::

Phần còn lại của chương trả lời ba câu hỏi. Với các phân phối khác, $I$ đến từ đâu? Cận Chernoff có luôn chặt về số mũ không? Và điều gì thay thế số hạng duy nhất $\mathbb{P}(S_n = k)$ trong cận dưới khi phân phối không phải là một đồng xu?

::: check chk:ldev-rare
1. Tính $I(0.7)$ từ @eq:ldev-coin-rate, và dùng @eq:ldev-coin-bounds để chặn $\mathbb{P}(S_{100} \ge 70)$ từ trên và từ dưới.
2. Theo tính đối xứng, $\lim \frac1n \log \mathbb{P}(S_n \le 0.4 n)$ bằng bao nhiêu?
3. Với $x = 0.6$, $n$ phải lớn đến đâu để cận Chernoff nhỏ hơn $10^{-6}$?
:::
