---
title: "Lời giải"
source: content/D15-randomized-algorithms/02-balls-into-bins/solutions.md
source_hash: "8153bebf"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bins-opening

1. Có $\binom{23}{2} = 253$ cặp. Mỗi cặp trùng ngày sinh với xác suất $\frac{1}{365}$, nên theo tính tuyến tính của kỳ vọng, số cặp như vậy kỳ vọng là $253/365 = 0.693$.
2. Mỗi viên bi đi vào hộp $1$ với xác suất $\frac{1}{n}$, độc lập với các viên bi khác. Vậy $X_1$ có phân phối $\operatorname{Bin}(m, \frac{1}{n})$, và trung bình của nó là $m/n$.
3. Đúng một trong $X_1$ và $X_2$ bằng $1$. Vậy $\mathbb{P}(X_1 = 1, X_2 = 1) = 0$, nhưng $\mathbb{P}(X_1 = 1)\,\mathbb{P}(X_2 = 1) = \frac{1}{4}$.
:::

::: answer chk:bins-chernoff

1. Ở đây $\mu = 5$ và $(1 + \delta)\mu = 10$, nên $\delta = 1$. Phần 1 cho $e^{-5/3} = 0.189$.
2. Bước viết $\mathbb{E}[e^{tX}]$ thành tích của các $\mathbb{E}[e^{tX_i}]$. Đây là @thm:mgf-sum-independent, và nó cần tính độc lập.
3. Không. Phần 3 cần trung bình thật $\mu$, hoặc một cận dưới của nó. Nếu $\mu = 0$ thì $X = 0$ chắc chắn, và $\mathbb{P}(X \le (1 - \delta)\mu_H) = 1$ với mọi $\mu_H > 0$.
:::

::: answer chk:bins-median

1. Ta cần $e^{-(2k+1)/8} \le 10^{-9}$, nghĩa là $2k + 1 \ge 72\ln 10 = 165.8$. Vậy $167$ bản sao là đủ.
2. Các giá trị đã sắp xếp là $1, 2, 5$, nên trung vị là $2$.
3. Chứng minh chặn số bản sao xấu bằng bất đẳng thức Hoeffding (@thm:hoeffding). Điều này cần các biến chỉ thị của các biến cố xấu độc lập.
:::

::: answer chk:bins-max-load

1. Với $M = 3$, cận là $1/3! = \frac{1}{6}$.
2. Cận hợp (@thm:union-bound) đúng cho mọi biến cố, phụ thuộc nhau hay không. Nó chỉ cần xác suất của mỗi biến cố.
3. Ở đây $3\ln n/\ln\ln n = 15.78$. Vậy với xác suất ít nhất là $1 - 10^{-6}$, mọi tải nhiều nhất là $15$.
:::

::: answer chk:bins-poisson

1. Ở đây $\lambda = \frac{1}{2}$. Xác suất có điều kiện là $\lambda e^{-\lambda} \cdot e^{-\lambda}/(2\lambda e^{-2\lambda}) = \frac{1}{2}$. Một viên bi đi vào hộp $1$ với xác suất $\frac{1}{2}$, nên $\mathbb{P}(X^{(1)} = (1, 0)) = \frac{1}{2}$, cũng bằng số đó.
2. Có. Một viên bi không bao giờ làm một hộp thành rỗng, nên nếu không hộp nào rỗng sau $r$ viên bi thì không hộp nào rỗng sau $r + 1$ viên bi. Do đó $g(r+1) \le g(r)$.
3. Bước viết $\mathbb{P}(Y^{(n)} \in A)$ thành tích của $n$ thừa số bằng nhau. Nó cần các tải độc lập, và điều này chỉ đúng trong mô hình Poisson.
:::

::: answer chk:bins-empty

1. Tỷ lệ các hộp rỗng vào khoảng $e^{-m/n} = e^{-2} = 0.135$.
2. Viên bi rời một hộp và đi vào một hộp khác. Chỉ hai hộp này thay đổi. Hộp thứ nhất có thể trở thành rỗng và hộp thứ hai có thể hết rỗng, nên $Z$ thay đổi $-1$, $0$ hoặc $1$.
3. Ta cần $e^{-c} \le 0.01$, nên $c = \ln 100$, và $t \ge 100\ln 100 + 100\ln 100 = 921.03$. Vậy $922$ viên bi là đủ. Dạng chặt hơn $100 \cdot 0.99^t \le 0.01$ cho $917$ viên bi.
:::

::: answer chk:bins-two-choices

1. Cho mỗi hộp có tải ít nhất là $i$ ứng với viên bi thứ $i$ của nó. Viên bi này có độ cao $i$, và các hộp khác nhau cho các viên bi khác nhau. Vậy $\nu_i(t) \le \eta_i(t)$. Bất đẳng thức là ngặt khi có hộp có tải ít nhất là $i + 1$, vì hộp đó chứa một viên bi có độ cao $i + 1$, không ứng với hộp nào.
2. $\beta_7 = e\beta_6^2/n = e\,n^2/(4e^2 n) = n/(4e)$, và $\beta_8 = e\beta_7^2/n = n/(16e)$.
3. Đó là $(\nu_i(t-1)/n)^3$, vì cả ba lựa chọn độc lập phải nằm trong số $\nu_i(t-1)$ hộp có tải ít nhất là $i$.
:::

## Bài tập

::: solution exr:bins-empty-twenty
Theo @eq:bins-empty-mean, $\mathbb{E}Z = 20 \cdot 0.95^{20} = 7.1697$. Số $n/e$ là $7.3576$. Theo @exr:bins-one-minus-x, $(1 - \frac{1}{n})^n \le e^{-1}$, nên $\mathbb{E}Z = n(1 - \frac{1}{n})^n \le n/e$. Bất đẳng thức này là ngặt, vì $1 - x < e^{-x}$ với $x \ne 0$. Lần chạy của @ex:bins-twenty với một lựa chọn để lại $6$ hộp rỗng.
:::

::: solution exr:bins-pairs
Với một cặp $\{s, t\}$ viên bi, gọi $I_{st}$ là biến chỉ thị của biến cố $s$ và $t$ nằm trong cùng một hộp. Viên bi $t$ rơi vào hộp của viên bi $s$ với xác suất $\frac{1}{n}$, vì các viên bi độc lập. Số cặp ở cùng một hộp là tổng của $\binom{m}{2}$ biến chỉ thị, nên theo @thm:linearity-expectation, trung bình của nó là $\binom{m}{2}/n$. Với $m = n = 20$, giá trị này là $190/20 = 9.5$, và lần chạy có $7$ cặp như vậy. Với $23$ người, trung bình là $253/365 = 0.693$. Gọi $W$ là số cặp trùng ngày sinh. Khi đó $\mathbb{P}(W \ge 1) \le \mathbb{E}W$, theo @thm:markov-inequality. Trung bình lớn hơn, vì một căn phòng có người trùng ngày sinh có thể có hai cặp như vậy hoặc nhiều hơn thế.
:::

::: solution exr:bins-thousand-coins
Ở đây $\mu = 500$, và $X \ge 600$ nghĩa là $X \ge (1 + \delta)\mu$ với $\delta = \frac{1}{5}$. Khi đó $\varphi(\frac{1}{5}) = 1.2\ln 1.2 - 0.2 = 0.0187859$. Cận của @thm:bins-chernoff là $e^{-500 \cdot 0.0187859} = e^{-9.3929} = 8.33107 \cdot 10^{-5}$. Phần 1 của @cor:bins-chernoff-forms cho $e^{-500/75} = 0.00127263$. Bất đẳng thức Hoeffding với $s = 100$ cho $e^{-2 \cdot 100^2/1000} = e^{-20} = 2.06115 \cdot 10^{-9}$.

Cận Hoeffding là tốt nhất. Nó chỉ lớn hơn giá trị chính xác $1.36423 \cdot 10^{-10}$ một thừa số $15$. Với các đồng xu cân đối, trung bình bằng một nửa $N$, và phương sai $N/4 = 250$ là lớn nhất có thể. Cận dạng nhân cư xử như thể phương sai là $\mu = 500$, tức là phương sai của một phân phối Poisson có trung bình này. Vậy số mũ $9.39$ của nó vào khoảng một nửa số mũ $20$ của Hoeffding.
:::

::: solution exr:bins-one-minus-x
Đặt $f(x) = e^{-x} - 1 + x$. Khi đó $f'(x) = 1 - e^{-x}$ âm với $x < 0$ và dương với $x > 0$. Vậy $f$ đạt giá trị nhỏ nhất tại $0$, và $f(0) = 0$. Do đó $1 - x \le e^{-x}$ với mọi số thực $x$.

Đặt $x = \frac{1}{n}$. Các vế của $0 \le 1 - \frac{1}{n} \le e^{-1/n}$ không âm, và $y \mapsto y^m$ không giảm trên $[0, \infty)$. Vậy $(1 - \frac{1}{n})^m \le e^{-m/n}$, và $m = n$ cho $(1 - \frac{1}{n})^n \le e^{-1}$.

Với $n \ge 2$, áp dụng bất đẳng thức $1 + y \le e^y$ (trường hợp $x = -y$) với $y = \frac{1}{n-1}$. Khi đó
$$ \begin{aligned} \Bigl(1 - \frac{1}{n}\Bigr)^{n-1} &= \Bigl(\frac{n-1}{n}\Bigr)^{n-1} = \Bigl(1 + \frac{1}{n-1}\Bigr)^{-(n-1)} \\ &\ge \bigl(e^{1/(n-1)}\bigr)^{-(n-1)} = e^{-1} . \end{aligned} $$
:::

::: solution exr:bins-median-good
Sắp xếp các số thành $z_{(1)} \le \dots \le z_{(2k+1)}$, nên trung vị là $z_{(k+1)}$. Giả sử $z_{(k+1)} > \theta + \varepsilon$. Khi đó $k + 1$ số $z_{(k+1)}, \dots, z_{(2k+1)}$ nằm ngoài đoạn này, và nhiều nhất $k$ số nằm trong nó. Điều này sai. Tương tự, không thể có $z_{(k+1)} < \theta - \varepsilon$. Vậy trung vị nằm trong $[\theta - \varepsilon, \theta + \varepsilon]$.

Năm số $0, 1, 5, 6, 7$ có đúng hai số nằm trong $[-1, 1]$, và trung vị $5$ của chúng nằm ngoài.
:::

::: solution exr:bins-chernoff-half
Phần 1. Đặt $g(\delta) = \delta^2/2 - \varphi(\delta)$. Khi đó $g(0) = 0$, $g'(\delta) = \delta - \ln(1 + \delta)$ và $g'(0) = 0$. Ngoài ra $g''(\delta) = 1 - 1/(1 + \delta) > 0$ với $\delta > 0$. Vậy $g' > 0$ trên $(0, \infty)$, và $g(\delta) > 0$ với $\delta > 0$. Do đó $e^{-\mu\varphi(\delta)} > e^{-\delta^2\mu/2}$.

Phần 2. Đặt $\psi(\delta) = \varphi(\delta) - \delta^2/(2 + \delta)$. Viết $\delta^2/(2 + \delta) = \delta - 2 + 4/(2 + \delta)$. Khi đó
$$ \psi'(\delta) = \ln(1 + \delta) - 1 + \frac{4}{(2 + \delta)^2} , \qquad \psi''(\delta) = \frac{1}{1 + \delta} - \frac{8}{(2 + \delta)^3} . $$
Ta có $\psi(0) = 0$ và $\psi'(0) = 0$. Vì $(2 + \delta)^3 = 8 + 12\delta + 6\delta^2 + \delta^3 \ge 8(1 + \delta)$, ta được $\psi'' \ge 0$ với $\delta \ge 0$. Vậy $\psi' \ge 0$ và $\psi \ge 0$ trên $[0, \infty)$. Theo @thm:bins-chernoff, $\mathbb{P}(X \ge (1 + \delta)\mu) \le e^{-\mu\varphi(\delta)} \le e^{-\delta^2\mu/(2+\delta)}$.

Với $0 < \delta \le 1$ ta có $2 + \delta \le 3$, nên cận này ít nhất cũng mạnh như phần 1 của @cor:bins-chernoff-forms. Nó cũng đúng với $\delta > 1$, và ở đó số mũ của nó vào khoảng $\delta\mu$.
:::

::: solution exr:bins-two-to-minus-r
Viết $1 + \delta = c$, nên $(1 + \delta)\mu = R$.

Phần 1. Vì $e^\delta \le e^{1+\delta}$, cận của @thm:bins-chernoff nhiều nhất là $(e^c/c^c)^\mu = (e/c)^{R}$. Với $c \ge 2e$, số này nhiều nhất là $2^{-R}$.

Phần 2. Cận của @thm:bins-chernoff là $\exp(\mu((c - 1) - c\ln c))$, và $2^{-R} = \exp(-\mu c\ln 2)$. Vậy cận này nhiều nhất là $2^{-R}$ khi và chỉ khi $(c - 1) - c\ln c \le -c\ln 2$, nghĩa là $h(c) = c\ln(c/2) - c + 1 \ge 0$. Bây giờ $h'(c) = \ln(c/2)$, nên $h$ giảm trên $(1, 2]$ và tăng trên $[2, \infty)$. Ngoài ra $h(1) = -\ln 2 < 0$, $h(2) = -1$ và $h(c) \to \infty$. Vậy $h$ có đúng một nghiệm $c^*$ trong $(1, \infty)$, và $h(c) \ge 0$ khi và chỉ khi $c \ge c^*$. Phương pháp Newton cho $c^* = 4.31107$, nên $c$ nhỏ nhất là $4.311$. Số này nhỏ hơn $2e = 5.437$ và nhỏ hơn số $6$ của @cor:bins-chernoff-forms.
:::

::: solution exr:bins-bounded-chernoff
Cho $x \in [0, 1]$. Khi đó $tx = x \cdot t + (1 - x) \cdot 0$ là một tổ hợp lồi của $t$ và $0$. Hàm $y \mapsto e^y$ lồi, nên $e^{tx} \le x e^t + (1 - x) = 1 + x(e^t - 1)$. Đặt $x = X_i$ và lấy kỳ vọng:
$$ \mathbb{E}\bigl[e^{tX_i}\bigr] \le 1 + \mathbb{E}[X_i](e^t - 1) \le \exp\bigl(\mathbb{E}[X_i](e^t - 1)\bigr) . $$
Về các $X_i$, chứng minh của @thm:bins-chernoff chỉ dùng cận này, với $t > 0$, và tính độc lập của chúng. Vậy định lý đúng cho $X$, và phần 1 và phần 2 của @cor:bins-chernoff-forms suy ra từ nó như trước. Chứng minh của phần 3 dùng cùng cận này với $-t$ thay cho $t$. Cận ở trên đúng với mọi số thực $t$, nên phần 3 cũng đúng.
:::

::: solution exr:bins-heavy
Mỗi tải $X_j$ có phân phối $\operatorname{Bin}(m, \frac{1}{n})$, tức là một tổng của $m$ đồng xu độc lập với trung bình $\mu = m/n$. Ở đây $\ln n \le \mu \le 2\ln n$, nên $R = 12\ln n \ge 6\mu$. Phần 2 của @cor:bins-chernoff-forms cho $\mathbb{P}(X_j \ge 12\ln n) \le 2^{-12\ln n} = n^{-12\ln 2}$. Cận hợp trên $n$ hộp cho
$$ \mathbb{P}\Bigl(\max_j X_j \ge 12\ln n\Bigr) \le n^{1 - 12\ln 2} = n^{-7.318} \le n^{-3} . $$
Vì $\ln n \le m/n$, khi đó tải lớn nhất nhỏ hơn $12\,m/n$.
:::

::: solution exr:bins-coupon-lower
Gọi một viên bi là mới nếu nó rơi vào một hộp rỗng. Viên bi thứ $s$ được bỏ khi có đúng $i - 1$ hộp không rỗng với một $i$ nào đó, và $i$ này là một hàm của các viên bi trước nó. Khi biết mọi viên bi trước đó, viên bi $s$ là mới với xác suất $(n - i + 1)/n$, vì nó độc lập với chúng. Bây giờ cố định các số nguyên dương $s_1, \dots, s_n$. Biến cố $T_1 = s_1, \dots, T_n = s_n$ cho biết, với mỗi viên trong $s_1 + \dots + s_n$ viên bi đầu tiên, nó có phải là viên mới hay không. Nhân các xác suất có điều kiện theo từng viên bi:
$$ \mathbb{P}(T_1 = s_1, \dots, T_n = s_n) = \prod_{i=1}^{n} \Bigl(\frac{i-1}{n}\Bigr)^{s_i - 1} \frac{n - i + 1}{n} . $$
Đây là tích của các phân phối hình học với các tham số $p_i = (n - i + 1)/n$. Vậy các $T_i$ độc lập và $T_i$ có phân phối hình học với tham số $p_i$.

Theo @prop:dl-geometric-mean-variance, $\operatorname{Var}T_i = (1 - p_i)/p_i^2 = n(i-1)/(n-i+1)^2 < n^2/(n-i+1)^2$. Theo @thm:variance-of-sum,
$$ \operatorname{Var}T = \sum_{i=1}^{n} \operatorname{Var}T_i < n^2 \sum_{k=1}^{n} \frac{1}{k^2} < \frac{\pi^2 n^2}{6} . $$
Ngoài ra $\mathbb{E}T = nH_n \ge n\ln n$. Vậy $T \le n\ln n - cn$ kéo theo $|T - \mathbb{E}T| \ge cn$, và @thm:chebyshev-inequality cho
$$ \mathbb{P}(T \le n\ln n - cn) \le \frac{\operatorname{Var}T}{c^2n^2} \le \frac{\pi^2}{6c^2} . $$
:::

::: solution exr:bins-compute
Hàm `Throw` của gói Go trong examples/D15/bins bỏ các viên bi, và phép thử `TestCompute` thực hiện các lần chạy. Nó dùng bộ sinh `rand.NewPCG(d, n)` của math/rand/v2 cho mỗi cặp $(n, d)$. Khi hòa, viên bi đi vào hộp được chọn đầu tiên. Bảng dưới đây cho tỷ lệ các lần chạy ứng với mỗi tải lớn nhất.

| $n$ | quy tắc | số lần chạy | tải lớn nhất: tỷ lệ các lần chạy |
| --- | --- | --- | --- |
| $10^3$ | một lựa chọn | $10^4$ | $4$: $2.24\%$, $5$: $53.13\%$, $6$: $36.45\%$, $7$: $7.00\%$, $8$: $1.11\%$, $9$: $0.06\%$, $10$: $0.01\%$ |
| $10^3$ | hai lựa chọn | $10^4$ | $2$: $0.01\%$, $3$: $99.37\%$, $4$: $0.62\%$ |
| $10^6$ | một lựa chọn | $100$ | $8$: $32\%$, $9$: $57\%$, $10$: $10\%$, $13$: $1\%$ |
| $10^6$ | hai lựa chọn | $100$ | $4$: $100\%$ |

Với một lựa chọn và $n = 10^3$, không lần chạy nào đạt tới ngưỡng $10.72$ của @prop:bins-max-load-upper, và không lần chạy nào có tải lớn nhất dưới $4$. Điều này khớp với chứng minh của @cor:bins-max-load-lower, vốn chặn xác suất để tải lớn nhất dưới $4$ bằng $4.41 \cdot 10^{-7}$ với $n = 1000$. Tỷ lệ các lần chạy có tải lớn nhất ít nhất là $7$ là $8.18\%$. Cận hợp của @ex:bins-max-load-thousand cho nhiều nhất $8.2\%$, và ở đây nó gần như chính xác, vì hiếm khi có hai hộp có tải $7$. Với $n = 10^6$, mọi lần chạy nằm giữa $\lceil 5.261 \rceil = 6$ và $15.78$.

Một lần chạy với $n = 10^6$ và một lựa chọn có tải lớn nhất là $13$. Đây là một biến cố hiếm. Một hộp cố định có tải ít nhất là $13$ với xác suất $6.4 \cdot 10^{-11}$, nên xác suất để có tải $13$ trong một lần chạy vào khoảng $6.4 \cdot 10^{-5}$, và trong $100$ lần chạy vào khoảng $0.6\%$. Trong lần chạy đó, các tải khác nhỏ: một hộp có tải $10$, một hộp có tải $9$, và mọi hộp khác có tải nhiều nhất là $8$. Các lần chạy hiếm cho thấy vì sao một cận phải đúng với một xác suất được nêu rõ: một vài mẫu không thể cho thấy cái đuôi.

Với hai lựa chọn, tải lớn nhất là $3$ hoặc $4$ trong tất cả các lần chạy, trừ một, trong $10^4$ lần chạy với $n = 10^3$, và lần chạy đó có tải lớn nhất $2$. Với $n = 10^6$, nó là $4$ trong mọi lần chạy. Chứng minh của @thm:bins-two-choices cho cận $11$ với $n = 10^6$ trong @ex:bins-million. Các lần chạy thấp hơn nó nhiều.
:::

::: solution exr:bins-poisson-increasing
Phần 1. Ở đây $a_k = e^{-m}m^k/k!$. Vậy
$$ \frac{a_{m+j}}{a_{m-1-j}} = \frac{m^{2j+1}\,(m-1-j)!}{(m+j)!} . $$
Thương $(m+j)!/(m-1-j)!$ là tích của $2j + 1$ số nguyên từ $m - j$ đến $m + j$. Ghép $m - i$ với $m + i$ cho $i = 1, \dots, j$. Điều này cho $m\prod_{i=1}^{j}(m^2 - i^2)$, và khẳng định suy ra từ đó. Mọi thừa số $m^2 - i^2$ đều dương, vì $j \le m - 1$.

Phần 2. Mỗi thừa số $m^2/(m^2 - i^2)$ ít nhất là $1$, nên $a_{m+j} \ge a_{m-1-j}$ với $0 \le j \le m - 1$. Lấy tổng theo $j$:
$$ \mathbb{P}(S \ge m) \ge \sum_{j=0}^{m-1} a_{m+j} \ge \sum_{j=0}^{m-1} a_{m-1-j} = \mathbb{P}(S \le m - 1) = 1 - \mathbb{P}(S \ge m) . $$
Vậy $\mathbb{P}(S \ge m) \ge \frac{1}{2}$.

Phần 3. Giữ các số hạng $k \ge m$ trong @eq:bins-poisson-total, và dùng $g(k) \ge g(m)$ với $k \ge m$. Điều này cho $\mathbb{E}f(Y^{(m)}) \ge g(m)\,\mathbb{P}(S \ge m) \ge \frac{1}{2}\,g(m)$. Vì $g(m) = \mathbb{E}f(X^{(m)})$, ta được $\mathbb{E}f(X^{(m)}) \le 2\,\mathbb{E}f(Y^{(m)})$.
:::

::: solution exr:bins-two-n
Viết $\nu_i = \nu_i(2n)$ và $\eta_i = \eta_i(2n)$. Mỗi hộp có tải ít nhất là $i$ chứa ít nhất $i$ trong $2n$ viên bi, nên $\nu_i \le 2n/i$. Với $i \ge 22$, số này nhiều nhất là $n/11 \le n/(4e)$, vì $4e < 11$. Đặt
$$ \beta_{22} = \frac{n}{4e} , \qquad \beta_{i+1} = \frac{2e\,\beta_i^2}{n} , \qquad p_i = \Bigl(\frac{\beta_i}{n}\Bigr)^{2} \qquad (i \ge 22) . $$
Phân phối nhị thức của @eq:bins-step với $m = 2n$ và $b = \beta_i$ có trung bình $2np_i$, và $\beta_{i+1} = e \cdot 2np_i$. Với $r_i = 2e\beta_i/n$ ta được $r_{i+1} = r_i^2$ và $r_{22} = \frac{1}{2}$. Vậy $\beta_{22+k} = n\,2^{-2^k}/(2e)$ và $2np_{22+k} = n\,2^{-2^{k+1}}/(2e^2)$.

Gọi $E_i$ là biến cố $\nu_i \le \beta_i$, và gọi $i^*$ là số $i \ge 22$ nhỏ nhất với $2np_i < 2\ln n$. Khi đó $E_{22}$ luôn xảy ra. Bước 2 trong chứng minh của @thm:bins-two-choices dùng được không cần sửa, với trung bình $2np_i$ thay cho $np_i$, và cho $\mathbb{P}(\text{không } E_{i^*}) \le (i^* - 22)/n^2$. Với $k_0 = \lceil \log_2\log_2 n \rceil$ và $k = k_0 - 1$ ta được $2np_{21+k_0} \le 1/(2e^2) < 2\ln n$, nên $i^* \le 21 + k_0$.

Bước 3 dùng được không cần sửa và cho $\mathbb{P}(\nu_{i^*+1} > 6\ln n \text{ và } E_{i^*}) \le n^{-2}$. Trong Bước 4 có $2n$ viên bi. Nếu $6\ln n \ge n$ thì $2592\ln^4 n/n^2 \ge 2n^2 > 1$, và khẳng định đúng, vì mọi xác suất nhiều nhất là $1$. Trong trường hợp còn lại, xác suất để ít nhất hai viên bi có độ cao $i^* + 2$ hoặc hơn và $\nu_{i^*+1} \le 6\ln n$ nhiều nhất là
$$ \binom{2n}{2}\Bigl(\frac{6\ln n}{n}\Bigr)^{4} \le 2n^2 \cdot \frac{1296\ln^4 n}{n^4} = \frac{2592\ln^4 n}{n^2} . $$
Vậy $\mathbb{P}(\max_j X_j \ge i^* + 3) \le (i^* - 21 + 2592\ln^4 n)/n^2 \le (k_0 + 2592\ln^4 n)/n^2$. Như trong chứng minh của @thm:bins-two-choices, $k_0 \le 3\ln n \le 3\ln^4 n$, nên sai số nhiều nhất là $2600\ln^4 n/n^2$. Cuối cùng $i^* + 3 \le k_0 + 24$. Vậy tải lớn nhất nhiều nhất là $k_0 + 23$ với xác suất ít nhất là $1 - 2600\ln^4 n/n^2$.
:::

::: solution exr:bins-lower-constants
Phần 1. Đặt $f(y) = y\ln y - y + 1 + \frac{1}{2}\ln y$. Chứng minh của @thm:bins-poisson cho thấy $\ln k! \le f(k)$. Bây giờ $f'(y) = \ln y + 1/(2y) > 0$ với $y \ge 1$, nên $f$ tăng trên $[1, \infty)$. Vì $k \le x + 1$, ta được $\ln k! \le f(x + 1) = (x + 1)\ln(x + 1) - x + \frac{1}{2}\ln(x + 1)$.

Phần 2. Bất đẳng thức $k! \le n/(2e\ln n)$ có nghĩa là $\ln k! \le L - 1 - \ln 2 - \ell$. Ta chặn từng số hạng của phần 1. Trước hết $\ln(x + 1) \le \ln x + 1/x$, vì $\ln(1 + 1/x) \le 1/x$. Tiếp theo $\ln x = \ell - \ln\ell \le \ell$, và $x\ln x = L - x\ln\ell$. Vậy
$$ \begin{aligned} (x + 1)\ln(x + 1) &\le x\ln x + \ln x + 1 + \frac{1}{x} \le L - x\ln\ell + \ell + 1 + \frac{1}{x} , \\ \frac{1}{2}\ln(x + 1) &\le \frac{\ell}{2} + \frac{1}{2x} . \end{aligned} $$
Do đó $\ln k! \le L - x(1 + \ln\ell) + 1.5\ell + 1 + 1.5/x$. Hàm $\ell \mapsto e^\ell/\ell$ tăng với $\ell \ge 1$, và tại $\ell = 3$ nó là $6.695$. Vậy $1/x \le 0.15$, và $\ln k! \le L - x(1 + \ln\ell) + 1.5\ell + 1.225$. Số này nhiều nhất là $L - 1 - \ln 2 - \ell$ khi $x(1 + \ln\ell) \ge 2.5\ell + 2.225 + \ln 2$. Vì $2.225 + \ln 2 = 2.918 \le 3.2$, bất đẳng thức $x(1 + \ln\ell) \ge 2.5\ell + 3.2$ là đủ.

Phần 3. Đặt $G(\ell) = (e^\ell/\ell)(1 + \ln\ell) - 2.5\ell - 3.2$. Tại $\ell = 3$ ta được $G(3) = 6.695 \cdot 2.0986 - 10.7 = 3.35 > 0$. Đạo hàm của $(e^\ell/\ell)(1 + \ln\ell)$ là
$$ \frac{e^\ell}{\ell}\Bigl((1 + \ln\ell)\Bigl(1 - \frac{1}{\ell}\Bigr) + \frac{1}{\ell}\Bigr) \ge 6.695 \cdot \frac{2}{3} \cdot 2.0986 = 9.37 $$
với $\ell \ge 3$, và số này lớn hơn $2.5$. Vậy $G$ tăng trên $[3, \infty)$, và $G(\ell) > 0$ với mọi $\ell \ge 3$.

Phần 4. Viết $\rho(n) = n/(e\ln(2n))$, như trong @eq:bins-lower-condition. Với $n > e^e$, số $k$ là một hàm không giảm của $n$, vì $\ell \mapsto e^\ell/\ell$ tăng. Vậy mỗi giá trị của $k$ ứng với một khoảng các số nguyên $n$. Một chương trình tìm $n$ đầu tiên của mỗi khoảng bằng phép chia đôi: $n = 94$ với $k = 4$, $5504$ với $k = 5$, $332106$ với $k = 6$ và $24128092$ với $k = 7$. Tại $94$, điều kiện sai, vì $\rho(94) = 6.604 < 24$. Sau đó chương trình thử lần lượt từng $n$ của khoảng này. Điều kiện sai cho đến $n = 442$, nơi $\rho(442) = 23.967$, và đúng từ $n = 443$ trở đi. Tại ba điểm còn lại nó đúng, vì $217.57 \ge 120$, $9113.2 \ge 720$ và $501707.6 \ge 5040$. Với $n \le 93$, việc thử từng $n$ cho thấy điều kiện sai khi và chỉ khi $3 \le n \le 83$. Vậy @eq:bins-lower-condition sai khi và chỉ khi $3 \le n \le 83$ hoặc $94 \le n \le 442$, và chứng minh của @cor:bins-max-load-lower bao quát mọi $n \ge 443$.
:::

::: solution exr:bins-left
Chỉ một bước trong chứng minh của @thm:bins-two-choices dùng quy tắc chọn: cận của xác suất để viên bi $t$ có độ cao ít nhất là $i + 1$, khi biết quá khứ. Tất cả phần còn lại chỉ dùng các số đếm $\nu_i$ và $\eta_i$, @eq:bins-nu-eta và @lem:bins-domination. Vậy chỉ cần chứng minh @eq:bins-step cho quy tắc mới.

Gọi $L_t$ và $R_t$ là hai lựa chọn của viên bi $t$, và đặt $X_t = (L_t, R_t)$. Quy tắc phá hòa là cố định, nên hộp của viên bi $t$ là một hàm của $X_1, \dots, X_t$, và $X_t$ độc lập với $X_1, \dots, X_{t-1}$. Viên bi $t$ có độ cao ít nhất là $i + 1$ khi và chỉ khi cả $L_t$ và $R_t$ có tải ít nhất là $i$, dù quy tắc phá hòa là gì. Gọi $\nu^L$ và $\nu^R$ là số hộp có tải ít nhất là $i$ trong hai nửa sau $t - 1$ viên bi. Khi đó $\nu^L + \nu^R = \nu_i(t-1)$, và khi biết quá khứ, xác suất của biến cố này là
$$ \begin{aligned} \frac{\nu^L}{n/2} \cdot \frac{\nu^R}{n/2} &= \frac{4\nu^L\nu^R}{n^2} \\ &\le \frac{4}{n^2}\Bigl(\frac{\nu^L + \nu^R}{2}\Bigr)^{2} = \Bigl(\frac{\nu_i(t-1)}{n}\Bigr)^{2} . \end{aligned} $$
Vậy, như trước, $\mathbb{P}(Y_t = 1 \mid X_1, \dots, X_{t-1}) \le (b/n)^2$, và @eq:bins-step đúng. Phần còn lại của chứng minh cho @eq:bins-two-choices với quy tắc này.
:::

::: solution exr:bins-abku-lower
Bước 1. Viết $\gamma_i = n\,2^{-a_i}$. Quy tắc $\gamma_{i+1} = \gamma_i^2/(2^{i+3}n)$ trở thành $a_{i+1} = 2a_i + i + 3$, với $a_0 = 0$. Công thức $a_i = 4 \cdot 2^i - i - 4$ đúng với $i = 0$, và
$$ 2(4 \cdot 2^i - i - 4) + i + 3 = 4 \cdot 2^{i+1} - (i + 1) - 4 . $$
Vậy nó đúng với mọi $i$ theo quy nạp. Ngoài ra $a_i \ge 0$, nên $\gamma_{i+1}/\gamma_i = 2^{-(a_i + i + 3)} \le \frac{1}{8}$.

Bước 2. Cho hai hộp được chọn có các tải $u \le v$ trước khi viên bi $t$ đến. Nếu $u \ge i$ và không phải cả hai tải ít nhất là $i + 1$, thì $u = i$. Viên bi đi vào một hộp đã chọn có tải nhỏ nhất $u = i$, nên độ cao của nó là $i + 1$, dù quy tắc phá hòa là gì. Bây giờ cho $t$ là một viên bi của giai đoạn $i$, nên $t - 1 \ge t_i$. Các số đếm không bao giờ giảm, nên trên $F_i$ ta có $\nu_i(t-1) \ge \gamma_i$. Hai lựa chọn độc lập với quá khứ. Vậy, khi biết quá khứ, trên $F_i$ và khi $\nu_{i+1}(t-1) < \gamma_{i+1}$,
$$ \begin{aligned} \mathbb{P}\bigl(h(t) = i + 1 \bigm| \text{quá khứ}\bigr) &\ge \Bigl(\frac{\gamma_i}{n}\Bigr)^{2} - \Bigl(\frac{\gamma_{i+1}}{n}\Bigr)^{2} \\ &\ge \frac{63}{64}\Bigl(\frac{\gamma_i}{n}\Bigr)^{2} \ge q_i . \end{aligned} $$

Bước 3. Đặt $X_t = (I_{t,1}, I_{t,2}, C_t)$, như trước @eq:bins-step. Với mỗi viên bi $t$ của giai đoạn $i$, đặt $Z_t = 1$ khi $F_i$ không xảy ra, hoặc $h(t) = i + 1$, hoặc $\nu_{i+1}(t-1) \ge \gamma_{i+1}$, và $Z_t = 0$ trong trường hợp còn lại. Khi đó $Z_t$ là một hàm của $X_1, \dots, X_t$. Khi biết quá khứ, trường hợp thứ nhất và thứ ba đã được xác định, và trong các trường hợp đó $Z_t = 1$ chắc chắn. Trong trường hợp còn lại, bước 2 áp dụng được. Vậy $\mathbb{P}(Z_t = 1 \mid \text{quá khứ}) \ge q_i$ luôn đúng.

Giả sử $F_i$ xảy ra và $\sum_t Z_t \ge \gamma_{i+1}$, nhưng $\nu_{i+1}(t_{i+1}) < \gamma_{i+1}$. Khi đó $\nu_{i+1}(t-1) < \gamma_{i+1}$ với mọi viên bi $t$ của giai đoạn này, nên $Z_t = 1$ nghĩa là $h(t) = i + 1$. Một hộp nhận nhiều nhất một viên bi có độ cao đúng bằng $i + 1$, nên các viên bi này nằm trong các hộp khác nhau, và mỗi hộp đó có tải ít nhất là $i + 1$ tại thời điểm $t_{i+1}$. Vậy $\nu_{i+1}(t_{i+1}) \ge \sum_t Z_t \ge \gamma_{i+1}$, và điều này sai. Do đó $F_i$ cùng với $\sum_t Z_t \ge \gamma_{i+1}$ kéo theo $F_{i+1}$.

Đặt $N_i = n/2^{i+1}$. Áp dụng @lem:bins-domination cho các biến chỉ thị $1 - Z_t$ của $N_i$ viên bi trong giai đoạn này, với $p = 1 - q_i$. Lấy vectơ $(X_1, \dots, X_{t_i + 1})$ làm biến đầu tiên của bổ đề, rồi đến $X_{t_i + 2}, \dots, X_{t_{i+1}}$. Giả thiết cho viên bi đầu tiên đúng khi lấy trung bình theo quá khứ, vì nó đúng khi biết mỗi quá khứ. Với mỗi số nguyên $s$, bổ đề cho $\mathbb{P}(\sum_t Z_t \le s) \le \mathbb{P}(\operatorname{Bin}(N_i, q_i) \le s)$.

Bước 4. Trung bình là $N_i q_i = (n/2^{i+1}) \cdot \gamma_i^2/(2n^2) = \gamma_i^2/(2^{i+2}n) = 2\gamma_{i+1}$. Theo bước 3 và phần 3 của @cor:bins-chernoff-forms với $\delta = \frac{1}{2}$,
$$ \begin{aligned} \mathbb{P}(F_i \setminus F_{i+1}) &\le \mathbb{P}\Bigl(\sum_t Z_t < \gamma_{i+1}\Bigr) \le \mathbb{P}\bigl(\operatorname{Bin}(N_i, q_i) \le \gamma_{i+1}\bigr) \\ &\le e^{-\frac{1}{4} \cdot 2\gamma_{i+1}/2} = e^{-\gamma_{i+1}/4} . \end{aligned} $$

Bước 5. Các $\gamma_i$ giảm về $0$ và $\gamma_0 = n \ge 8\ln n$, nên $i_1$ tồn tại, và $\gamma_i \ge 8\ln n$ với mọi $i \le i_1$. Vì $\gamma_{i_1} > 8$, ta có $a_{i_1} < \log_2 n - 3$. Ngoài ra $a_i \ge 2^i$ và $a_i \ge i$ với $i \ge 1$. Vậy $i_1 + 1 \le \log_2 n$, các giai đoạn $0, \dots, i_1 - 1$ có độ dài nguyên, và $t_{i_1} \le n$. Ngoài ra $2^{i_1} \le \log_2 n$, nên $i_1 \le \log_2\log_2 n$.

Biến cố $F_0$ luôn xảy ra, vì $\nu_0(0) = n$. Với $i < i_1$, bước 4 cho $\mathbb{P}(F_i \setminus F_{i+1}) \le e^{-2\ln n} = n^{-2}$, nên $\mathbb{P}(\text{không } F_{i_1}) \le i_1/n^2 \le \log_2\log_2 n/n^2$. Trên $F_{i_1}$, có hộp có tải ít nhất là $i_1$ sau $t_{i_1}$ viên bi, nên tải lớn nhất ít nhất là $i_1$ khi kết thúc.

Còn phải chặn $i_1$ từ phía dưới. Đặt $A = \log_2(n/(8\ln n))$. Vì $a_i \le 4 \cdot 2^i$, mọi $i$ với $4 \cdot 2^i \le A$ có $\gamma_i \ge 8\ln n$. Vậy $i_1 \ge \lfloor \log_2 A \rfloor - 2 \ge \log_2 A - 3$. Với $n \ge 2^{13}$ ta có $\sqrt{n} \ge 8\ln n$: tại $n = 2^{13}$, hai vế là $90.5$ và $72.1$, và $\sqrt{n}/\ln n$ tăng với $n \ge e^2$. Vậy $n/(8\ln n) \ge \sqrt{n}$, $A \ge \frac{1}{2}\log_2 n$ và $\log_2 A \ge \log_2\log_2 n - 1$. Do đó $i_1 \ge \log_2\log_2 n - 4$, và tải lớn nhất ít nhất là $\log_2\log_2 n - 4$ với xác suất ít nhất là $1 - \log_2\log_2 n/n^2$.
:::

::: solution exr:bins-lean
Mathlib có bổ đề `Real.one_sub_div_pow_le_exp_neg`, nói rằng $(1 - t/n)^n \le e^{-t}$ với một số tự nhiên $n$ và một số thực $t \le n$. Với $t = 1$, nó cho điều cần chứng minh.

```lean
import Mathlib.Tactic

theorem one_sub_inv_pow_le (n : ℕ) (hn : 1 ≤ n) :
    (1 - 1 / (n : ℝ)) ^ n ≤ Real.exp (-1) := by
  have h : (1 : ℝ) ≤ n := by exact_mod_cast hn
  exact Real.one_sub_div_pow_le_exp_neg h
```

Một chứng minh từ $x + 1 \le e^x$ đi theo lời giải của @exr:bins-one-minus-x. Nó dùng `Real.add_one_le_exp` cho cận $1 - x \le e^{-x}$, `pow_le_pow_left₀` để nâng cả hai vế lên lũy thừa $n$, và `Real.exp_nat_mul` cho $(e^{-1/n})^n = e^{-1}$.

```lean
theorem one_sub_inv_pow_le' (n : ℕ) (hn : 1 ≤ n) :
    (1 - 1 / (n : ℝ)) ^ n ≤ Real.exp (-1) := by
  have h : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have key : ∀ x : ℝ, 1 - x ≤ Real.exp (-x) := fun x => by
    have := Real.add_one_le_exp (-x)
    linarith
  have h0 : 0 ≤ 1 - 1 / (n : ℝ) := by
    rw [sub_nonneg, div_le_one (by linarith)]
    exact h
  calc (1 - 1 / (n : ℝ)) ^ n ≤ Real.exp (-(1 / (n : ℝ))) ^ n :=
        pow_le_pow_left₀ h0 (key _) n
    _ = Real.exp (-1) := by
        rw [← Real.exp_nat_mul]
        congr 1
        field_simp
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
