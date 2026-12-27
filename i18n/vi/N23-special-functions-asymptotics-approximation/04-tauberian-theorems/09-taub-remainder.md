---
title: "Những gì định lý không cho"
source: content/N23-special-functions-asymptotics-approximation/04-tauberian-theorems/09-taub-remainder.md
source_hash: "44f3ca9f"
translator: agent
reviewed_by: ""
---

## Không có tốc độ

@thm:taub-prime-number nói rằng $\psi(x) - x$ nhỏ so với $x$, nhưng không nói nhỏ đến mức nào. Đây không phải là khiếm khuyết của cách trình bày. Trong chứng minh của định lý Wiener, ta thay một hàm $g$ bằng $k * u$ với sai số $\varepsilon$, và chứng minh không nói gì về độ lớn của $\lVert u \rVert_1$ khi $\varepsilon \to 0$. Độ lớn này phụ thuộc vào việc $\hat k$ đến gần 0 đến mức nào, và đối với nhân $K$ của @sec:taub-prime, ta chỉ biết rằng $\hat K$ không có không điểm. Vì vậy, một tốc độ cho các số nguyên tố cần nhiều thông tin về $\zeta$ hơn khẳng định rằng hàm này không có không điểm nào trên đường thẳng đó.

## Một khẳng định tương đương

Nhiều khẳng định suy ra từ $\psi(x) \sim x$. Khẳng định nổi tiếng nhất nói về hàm Möbius. Đặt $\mu(1) = 1$, đặt $\mu(n) = (-1)^r$ nếu $n$ là tích của $r$ số nguyên tố khác nhau, và đặt $\mu(n) = 0$ nếu bình phương của một số nguyên tố là ước của $n$. Tổng các giá trị của hàm này cho biết các số không có ước chính phương với một số chẵn thừa số nguyên tố có thường gặp ngang với các số có một số lẻ thừa số nguyên tố hay không.

::: proposition prop:taub-mobius (Tổng của hàm Möbius) {lean="none: Mathlib không có cận nào cho các tổng của hàm Möbius"}
Đặt $M(x) = \sum_{n \le x} \mu(n)$. Khi đó $M(x)/x \to 0$ khi $x \to \infty$.
:::

::: proof
Ta dùng $\psi(x) \sim x$. Hàm $\Lambda$ liên hệ với $\mu$ qua một đồng nhất thức có thừa số $\ln n$. Ta cộng đồng nhất thức này theo $n \le x$, và cuối cùng ta bỏ lôgarit.

*Bước 1.* Với mỗi $n \ge 1$,
$$ \sum_{d \mid n} \mu(d) \, \Lambda \Big( \frac nd \Big) = -\mu(n) \ln n . $$ {#eq:taub-mobius-identity}
Các số hạng khác 0 có $\frac nd = p^j$ với một số nguyên tố $p$ và $j \ge 1$. Vậy vế trái là $\sum_p \ln p \sum_{j=1}^{a} \mu(\frac{n}{p^j})$, trong đó $p$ chạy qua các ước nguyên tố của $n$ và $p^a$ là lũy thừa lớn nhất của $p$ là ước của $n$. Nếu $n$ không có ước chính phương thì mỗi $a$ bằng 1 và $\mu(\frac np) = -\mu(n)$. Tổng là $-\mu(n) \sum_p \ln p = -\mu(n) \ln n$. Nếu $n$ có ước chính phương lớn hơn 1 thì vế phải bằng 0. Viết $n = p^a m$, trong đó $p$ không là ước của $m$. Với $a \ge 2$, chỉ $j = a$ và $j = a - 1$ có thể cho các số hạng khác 0, và tổng của hai số hạng này là $\mu(m) + \mu(pm) = 0$. Với $a = 1$, số hạng duy nhất là $\mu(m)$, và $m$ có ước chính phương lớn hơn 1, nên số hạng này bằng 0.

*Bước 2.* Đặt $R(y) = \psi(y) - \lfloor y \rfloor$. Ta cộng @eq:taub-mobius-identity theo $n \le x$, với $n = de$, và được
$$ \sum_{n \le x} \mu(n) \ln n = -\sum_{d \le x} \mu(d) \psi \Big( \frac xd \Big) = -\sum_{d \le x} \mu(d) \Big\lfloor \frac xd \Big\rfloor - \sum_{d \le x} \mu(d) R \Big( \frac xd \Big) , \qquad x \ge 1 . $$
Tổng $\sum_{d \mid n} \mu(d)$ bằng 1 với $n = 1$ và bằng 0 với $n > 1$, vì với $n > 1$ ta cố định một số nguyên tố $p \mid n$ và ghép mỗi ước $d$ không có ước chính phương và không chia hết cho $p$ với $pd$. Ta cộng theo $n \le x$, và thấy rằng tổng chứa $\lfloor \frac xd \rfloor$ bằng 1.

Theo @lem:taub-chebyshev, $|R(y)| \le 3y$ với $y > 0$. Theo @thm:taub-prime-number, với mỗi $\varepsilon > 0$ có $Y \ge 1$ sao cho $|R(y)| \le \varepsilon y$ với $y \ge Y$. Với $x \ge Y$, ta tách tổng cuối tại $d = \frac xY$. Vì $\sum_{d \le x} \frac1d \le 1 + \ln x$ và $\sum_{x/Y < d \le x} \frac1d \le 1 + \ln Y$,
$$ \Big| \sum_{n \le x} \mu(n) \ln n \Big| \le 1 + \varepsilon x (1 + \ln x) + 3x (1 + \ln Y) . $$

*Bước 3.* Ta so sánh với $M(x) \ln x$. Vì $\ln \frac xt$ giảm theo $t$,
$$ \Big| M(x) \ln x - \sum_{n \le x} \mu(n) \ln n \Big| \le \sum_{n \le x} \ln \frac xn \le \int_0^x \ln \frac xt \, dt = x . $$
Vậy giới hạn trên của $\frac{|M(x)|}{x}$ khi $x \to \infty$ không vượt quá $\varepsilon$, và $\varepsilon$ là tùy ý.
:::

| $x$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
| --- | --- | --- | --- | --- | --- |
| $M(x)$ | $1$ | $2$ | $-23$ | $-48$ | $212$ |

::: remark rem:taub-mobius-converse (Chiều ngược lại)
Khẳng định $M(x) = o(x)$ cũng kéo theo $\psi(x) \sim x$, và chứng minh chỉ dùng các tổng sơ cấp [@montgomeryvaughan2007, Mục 8.1]. Vì vậy hai khẳng định này được gọi là tương đương. Cả hai cũng tương đương với $\sum \frac{\mu(n)}{n} = 0$. Trong @exr:taub-mobius-sum ta chứng minh đẳng thức này, không phải từ $M(x) = o(x)$, mà từ một định lý Tauber cho phương pháp Lambert.
:::

## Số hạng sai số và các miền không chứa không điểm

Phần này phát biểu các kết quả và không chứng minh kết quả nào. Các kết quả này mô tả hiểu biết vào ngày 27 tháng 12 năm 2026. Một cận của $\psi(x) - x$ đến từ một miền ở bên trái đường thẳng $\operatorname{Re} s = 1$ mà $\zeta$ không có không điểm nào trong đó. Ta viết $s = \sigma + i\tau$ với $|\tau| \ge 3$.

- *Miền cổ điển.* Có một hằng số $C > 0$ sao cho $\zeta$ không có không điểm nào với $\sigma \ge 1 - \frac{C}{\ln |\tau|}$. Kết quả này có từ công trình của de la Vallée Poussin [@vallee1899], và cho $\psi(x) - x = O \big( x \, e^{-C' \sqrt{\ln x}} \big)$ với một hằng số $C' > 0$. Năm 2024, Mossinghoff, Trudgian và Yang chứng minh rằng có thể lấy $C = \frac{1}{5.558691}$ [@mossinghofftrudgianyang2024].
- *Miền Vinogradov-Korobov.* Miền này được tìm ra năm 1958 [@vinogradov1958; @korobov1958], và là dạng tốt nhất có chứng minh đã qua phản biện khi $|\tau|$ lớn. Ford đưa ra một dạng với các hằng số cụ thể [@ford2002b]. Bài báo năm 2024 có $\sigma \ge 1 - \frac{1}{55.241 \, (\ln |\tau|)^{2/3} (\ln \ln |\tau|)^{1/3}}$ [@mossinghofftrudgianyang2024]. Sai số trong định lý số nguyên tố trở thành $O \big( x \exp( -C'' (\ln x)^{3/5} (\ln \ln x)^{-1/5} ) \big)$ với một hằng số $C'' > 0$.
- *Các không điểm đến một độ cao.* Mọi không điểm của $\zeta$ với $0 < \sigma < 1$ và $0 < \tau \le 3 \cdot 10^{12}$ đều có $\sigma = \frac12$, theo một phép tính chặt chẽ của Platt và Trudgian [@platttrudgian2021].

Các tuyên bố sau đây nằm trong các bản thảo. Đến ngày 27 tháng 12 năm 2026, chưa bản nào qua phản biện, và không có gì trong chương này phụ thuộc vào các bản thảo đó.

- Bellotti, Trudgian và Yang (23 tháng 3 năm 2026) tuyên bố miền cổ điển với $C = \frac{1}{4.896}$ khi $|\tau| \ge 3$ [@bellottitrudgianyang2026].
- Fiori và Jaskari (19 tháng 9 năm 2026, phiên bản thứ hai ngày 8 tháng 10 năm 2026) tuyên bố một cận tường minh thuộc loại Vinogradov-Korobov cho $|\psi(x) - x|$, với mọi $x \ge 21$ [@fiorijaskari2026].
- Một bản thảo của OpenAI, đề ngày 30 tháng 9 năm 2026, tuyên bố rằng $\zeta$ không có không điểm nào với $\sigma > \frac78$ [@openai2026m]. Một bản thảo sau đó của OpenAI, đề ngày 11 tháng 12 năm 2026, tuyên bố giả thuyết Riemann, tức là $\zeta$ không có không điểm nào với $\sigma > \frac12$ [@openai2026da].

Nếu một nửa mặt phẳng $\sigma > \beta$ với $\beta < 1$ không chứa không điểm nào thì $\psi(x) - x = O(x^{\beta + \varepsilon})$ với mỗi $\varepsilon > 0$, trong đó hằng số phụ thuộc vào $\varepsilon$ và $\beta$. Chưa có miền nào thuộc loại này có chứng minh đã qua phản biện.

::: check chk:taub-remainder
1. Kiểm tra @eq:taub-mobius-identity với $n = 6$, $n = 12$ và $n = 8$.
2. Gọi $Q(x)$ là số các số $n \le x$ không có ước chính phương. Từ @prop:taub-mobius và @ex:taub-squarefree, suy ra rằng số các số $n \le x$ không có ước chính phương và có một số chẵn thừa số nguyên tố là $(\frac{3}{\pi^2} + o(1)) x$.
3. Giả sử $|\psi(y) - y| \le \varepsilon y$ với mọi $y \ge Y$. Từ chứng minh suy ra cận nào của $|M(x)|/x$ khi $x \to \infty$?
:::
