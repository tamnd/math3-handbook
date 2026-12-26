---
title: "Các cuộc đua"
source: content/T3-analytic-number-theory/05-primes-in-progressions/07-anpr-races.md
source_hash: "0af9a1a5"
translator: agent
reviewed_by: ""
---

Cho các số nguyên tố chạy đua trong hai đội, lớp 1 và lớp 3 modulo 4. Trong giới hạn, tỉ số của hai số đếm là 1. Nhưng đội nào dẫn trước?

| $x$ | $\pi(x; 4, 1)$ | $\pi(x; 4, 3)$ | hiệu |
| --- | --- | --- | --- |
| $10^3$ | 80 | 87 | 7 |
| $10^4$ | 609 | 619 | 10 |
| $10^5$ | 4 783 | 4 808 | 25 |
| $10^6$ | 39 175 | 39 322 | 147 |

Việc so sánh các số $\pi(x; q, a)$ của nhiều lớp là một [[prime-number-race|**cuộc đua số nguyên tố**]]. @fig:anpr-race cho thấy cuộc đua này.

::: figure fig:anpr-race {fig=t3-anpr-race width=0.95}
Hiệu $\pi(x; 4, 3) - \pi(x; 4, 1)$ với $x \le 10^6$. Ở phía trên trục, lớp 3 dẫn trước. Hai dấu chỉ hai khoảng đầu tiên trong đó lớp 1 dẫn đầu, tại $26\,861$ và từ $616\,841$.
:::

::: example ex:anpr-race (239 số nguyên tố)
Ta cần một quy tắc chính xác cho từ "dẫn trước". Sau mỗi số nguyên tố lẻ $p \le 10^6$, ta so sánh $\pi(p; 4, 1)$ và $\pi(p; 4, 3)$. Hai số đếm bằng nhau là một lần hòa, và số nguyên tố 2 không thuộc đội nào. Có $78\,497$ số nguyên tố lẻ không vượt quá $10^6$. Lớp 3 dẫn trước tại $78\,147$ số trong đó, có $111$ lần hòa, và lớp 1 chỉ dẫn trước tại $239$ số nguyên tố.

Lớp 1 dẫn đầu lần đầu tiên tại $p = 26\,861$, với $1\,473$ số nguyên tố so với $1\,472$. Số nguyên tố tiếp theo $26\,863$ là số sinh đôi của nó, thuộc lớp 3, nên lần dẫn đầu này chỉ kéo dài một số nguyên tố. Lần tiếp theo là tại $616\,841$.
:::

Chebyshev nhận thấy ưu thế của lớp 3 vào năm 1853, và hiện tượng này mang tên độ lệch Chebyshev. Các môđun khác cũng cho thấy hiện tượng này. Modulo 3, lớp 2 dẫn trước tại mọi số nguyên tố từ 2 tới $10^6$. Modulo 8, cho tới $10^6$ lớp 1 không lần nào dẫn đầu, và tại $10^6$ nó đứng cuối cùng. Modulo 5, tới $10^6$ chỉ có các lớp 2 và 3 thay nhau dẫn đầu. Các lớp thua cuộc là những lớp chứa các số chính phương.

## Bình phương của các số nguyên tố

Theo @eq:anpr-log-l, các hàm $L(s, \chi)$ đếm các lũy thừa nguyên tố, và $p^k$ có trọng số $\frac1k$. Đặt
$$ \Pi(x; q, a) = \sum_{\substack{p^k \le x \\ p^k \equiv a \, (q)}} \frac1k , \qquad N_q(a) = \text{số các lớp } b \text{ modulo } q \text{ với } b^2 \equiv a . $$ {#eq:anpr-weighted}

::: proposition prop:anpr-squares (Bình phương của các số nguyên tố nằm ở đâu)
Cho $\gcd(a, q) = 1$. Khi $x \to \infty$
$$ \Pi(x; q, a) - \pi(x; q, a) = \frac{N_q(a)}{\varphi(q)} \cdot \frac{\sqrt x}{\log x} + o_q\Big( \frac{\sqrt x}{\log x} \Big) . $$ {#eq:anpr-squares}
:::

::: proof
Vế trái là tổng của $\frac1k$ theo các lũy thừa $p^k \le x$ với $k \ge 2$ và $p^k \equiv a$. Với $k = 2$, đó là các số nguyên tố $p \le \sqrt x$ với $p^2 \equiv a$, tức là các số nguyên tố trong $N_q(a)$ lớp $b$ có $b^2 \equiv a$. Mỗi $b$ như vậy nguyên tố cùng nhau với $q$. Theo @thm:anpr-prime-number, phần đóng góp của chúng là $\frac12 \sum_{b^2 \equiv a} \pi(\sqrt x; q, b) = \frac{N_q(a)}{2 \varphi(q)} \cdot \frac{\sqrt x}{\log \sqrt x} \, (1 + o_q(1))$, và $\log \sqrt x = \frac12 \log x$. Với một $k \ge 3$ cố định, có không quá $x^{1/k} \le x^{1/3}$ lũy thừa, và chỉ các $k \le \frac{\log x}{\log 2}$ xuất hiện. Vậy tổng của các số hạng này không vượt quá $\frac{x^{1/3} \log x}{\log 2}$, và đây là $o\big( \frac{\sqrt x}{\log x} \big)$.
:::

Modulo 4, ta có $N_4(1) = 2$ và $N_4(3) = 0$. Vậy bình phương của các số nguyên tố thêm $\frac{\sqrt x}{\log x}$ vào lớp 1, và không thêm gì vào lớp 3. Nói chung, tổng của $N_q(a)$ theo các lớp nguyên tố cùng nhau với $q$ là $\varphi(q)$, nên giá trị trung bình là 1. Một lớp chứa số chính phương có $N_q(a) \ge 2$ khi $q \ge 3$, còn với các lớp khác giá trị này là 0.

Vì sao đây là một lý do của độ lệch? Chương 7 sẽ viết $\psi(x; q, a)$ theo các không điểm của các hàm $L(s, \chi)$, và từ đó phép lấy tổng từng phần cho $\Pi(x; q, a)$. Ở đó, các lớp 1 và 3 có vai trò như nhau, trừ những số hạng đổi dấu. Vì thế ta dự đoán rằng $\Pi(x; 4, 1)$ và $\Pi(x; 4, 3)$ thay nhau dẫn đầu. Khi đó $\pi(x; 4, 1)$ bị dẫn trước khoảng $\frac{\sqrt x}{\log x}$. Bảng sau so sánh các số này.

| $x$ | $\pi(x; 4, 3) - \pi(x; 4, 1)$ | $\frac{\sqrt x}{\log x}$ | $\Pi(x; 4, 3) - \Pi(x; 4, 1)$ |
| --- | --- | --- | --- |
| $10^3$ | 7 | $4.6$ | $1.9$ |
| $10^4$ | 10 | $10.9$ | $-2.6$ |
| $10^5$ | 25 | $27.5$ | $-8.4$ |
| $10^6$ | 147 | $72.4$ | $61.3$ |

Cột cuối có cả hai dấu. Trong @fig:anpr-bias, hiệu đã chuẩn hóa của hai số đếm số nguyên tố dao động quanh độ cao 1, chứ không quanh 0.

::: figure fig:anpr-bias {fig=t3-anpr-bias width=0.95}
Hiệu $\pi(x; 4, 3) - \pi(x; 4, 1)$ chia cho $\frac{\sqrt x}{\log x}$, với trục $x$ theo thang lôgarit. Đường nét đứt ở độ cao 1 là phần của các bình phương trong @prop:anpr-squares.
:::

::: pitfall pit:anpr-bias
@prop:anpr-squares là một định lý về bình phương của các số nguyên tố. Nó không chứng minh rằng lớp 3 dẫn trước trong phần lớn thời gian. Các số hạng đến từ các không điểm cũng có thể có độ lớn cỡ $\frac{\sqrt x}{\log x}$, và không có gì trong chương này kiểm soát chúng.
:::

## Những điều đã biết

Ta phát biểu ba định lý nhưng không chứng minh. Hai định lý đầu nói về cuộc đua modulo 4.

*Cả hai lớp dẫn đầu vô hạn lần.* Năm 1914, Littlewood chứng minh rằng hiệu $\pi(x; 4, 3) - \pi(x; 4, 1)$ đổi dấu vô hạn lần [@littlewood1914; @granvillemartin2006].

*Độ lệch.* Định lý của Rubinstein và Sarnak [@rubinsteinsarnak1994] có hai giả thiết, và tính đến tháng 12 năm 2026 cả hai đều chưa có chứng minh nào đã được bình duyệt. Thứ nhất là giả thuyết Riemann tổng quát: mọi không điểm của các hàm $L(s, \chi)$ với $0 < \sigma < 1$ có $\sigma = \frac12$. Thứ hai, các số $\gamma \ge 0$ mà $L(\frac12 + i\gamma, \chi) = 0$ với một $\chi$ nguyên thủy nào đó là độc lập tuyến tính trên $\mathbb{Q}$. Một bản thảo của OpenAI, đề ngày 11 tháng 12 năm 2026, tuyên bố giả thiết thứ nhất, nhưng không tuyên bố giả thiết thứ hai [@openai2026da]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó. Với cả hai giả thiết này, tập $E$ gồm mọi $x$ có $\pi(x; 4, 3) > \pi(x; 4, 1)$ có mật độ lôgarit $\lim_{X \to \infty} \frac{1}{\log X} \int \frac{dx}{x} = 0.9959\ldots$, trong đó tích phân lấy theo các $x \le X$ thuộc $E$. Vậy lớp 1 dẫn trước trong một phần dương của thời gian, nhưng phần này nhỏ. Bài [@granvillemartin2006] là một bài tổng quan về các cuộc đua như vậy.

*Số nguyên tố đầu tiên.* Ta phải chờ bao lâu mới gặp người chạy đầu tiên của một lớp? Gọi $p(q, a)$ là số nguyên tố nhỏ nhất thuộc lớp $a$ modulo $q$, và gọi $P(q)$ là số lớn nhất trong các $p(q, a)$ với $\gcd(a, q) = 1$.

| $q$ | $\varphi(q)$ | $P(q)$ | $\frac{\log P(q)}{\log q}$ |
| --- | --- | --- | --- |
| $10$ | 4 | 19 | $1.28$ |
| $100$ | 40 | 487 | $1.34$ |
| $1000$ | 400 | 13 921 | $1.38$ |
| $10^4$ | 4 000 | 477 461 | $1.42$ |

Năm 1944, Linnik chứng minh rằng $P(q) \le C q^A$ với mọi $q$, trong đó $A$ và $C$ là hai hằng số tuyệt đối [@linnik1944]. Ta có thể lấy $A = 5.5$ [@heathbrown1992], và cả $A = 5.2$ [@xylouris2009]. Bảng này gợi ý rằng giá trị thật nhỏ hơn nhiều.

::: check chk:anpr-races
1. Những lớp nào modulo 12 chứa bình phương của các số nguyên tố lớn hơn 3? Bạn dự đoán lớp nào đứng cuối cùng trong cuộc đua modulo 12?
2. Trong cuộc đua modulo 4, lớp 1 có thể vươn lên dẫn đầu tại một số nguyên tố $p \equiv 3 \pmod 4$ không?
3. Tính $\Pi(30; 4, 1)$ và $\Pi(30; 4, 3)$.
:::
