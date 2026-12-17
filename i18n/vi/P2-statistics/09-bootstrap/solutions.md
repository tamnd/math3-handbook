---
title: Lời giải
source: content/P2-statistics/09-bootstrap/solutions.md
source_hash: 6f4d3220
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:boot-plug-in
1. Ba trong mười giá trị, 2.4, 1.8 và 4.6, lớn hơn 1.5, nên ước lượng thế vào là $0.3$.
2. $\bar x = 3$, nên $\hat\sigma^2 = \frac{4 + 1 + 9}{3} = \frac{14}{3}$ và $s^2 = \frac{14}{2} = 7$.
3. Ước lượng thế vào của $E X^2$ là $\frac1n \sum_i x_i^2$, có kỳ vọng bằng $E X^2$, nên nó không chệch. Ước lượng thế vào của $(E X)^2$ là $\bar x^2$, và $E \bar X_n^2 = \mu^2 + \frac{\sigma^2}{n}$, nên nó bị chệch lên trên.
:::

::: answer chk:boot-idea
1. $\binom{7}{4} = 35$ mẫu lấy lại phân biệt. Mẫu lấy lại trùng với dữ liệu có xác suất $\frac{4!}{4^4} = 0.09375$.
2. Theo @eq:boot-multinomial, $\frac{10!}{2!\,2!} \cdot 10^{-10} = 907200 \cdot 10^{-10} \approx 9.07 \cdot 10^{-5}$.
3. Độ lệch chuẩn không vượt quá $\frac{1}{2\sqrt B}$, nên $B \ge 10000$.
:::

::: answer chk:boot-standard-error
1. Trung bình của các bản lặp là 4, và tổng bình phương các độ lệch là 10, nên $\widehat{\operatorname{se}}_{\mathrm{boot}} = \sqrt{10/4} = 1.581$. Ước lượng độ chệch là $4 - 3.5 = 0.5$.
2. Hệ số tương quan phụ thuộc vào cách hai tọa độ cùng biến thiên. Lấy mẫu lại riêng từng cột cho các bản lặp gần 0.
3. Theo @eq:boot-se-mc, $\frac{0.2}{\sqrt{2B}} \le 0.005$ cho $\sqrt{2B} \ge 40$, nên $B \ge 800$.
:::

::: answer chk:boot-intervals
1. Các bản lặp thứ $\lceil 0.05 \cdot 1000 \rceil = 50$ và thứ $\lceil 0.95 \cdot 1000 \rceil = 950$.
2. Phép bình phương tăng trên $[0, \infty)$, nên theo @prop:boot-percentile-invariance, khoảng là $[4, 25]$.
3. $[2 \cdot 10 - 15, \; 2 \cdot 10 - 8] = [5, 12]$.
:::

::: answer chk:boot-consistency
1. $1 - 0.95^{20} = 0.6415$.
2. Khi biết dữ liệu, một mẫu lấy lại được rút từ $F_n$, có trung bình là $\bar X_n$ chứ không phải $\mu$.
3. Không. Phần đầu chỉ cần dữ liệu phân biệt. Phân phối đều chỉ tham gia qua phân phối thật của $n(\theta - X_{(n)})$.
:::

::: answer chk:boot-parametric
1. Tính $\bar x$, rút $B$ mẫu cỡ $n$ từ phân phối Poisson với trung bình $\bar x$, và tính $(\bar x^*)^2$ cho mỗi mẫu.
2. Mẫu lấy lại là i.i.d. $\mathcal{N}(\bar x, \hat\sigma^2)$, nên $\bar X^* \sim \mathcal{N}(\bar x, \frac{\hat\sigma^2}{n})$.
3. Một biến có phân phối mũ với trung bình $\mu$ bằng $\mu$ nhân với một biến có trung bình 1. Cả $S$ và $\bar X$ đều được nhân với $\mu$, nên tỉ số không phụ thuộc vào $\mu$.
:::

::: answer chk:boot-jackknife
1. Các trung bình bỏ một là 4, 3.5 và 1.5, với trung bình 3. Khi đó $v_J = \frac23 (1 + 0.25 + 2.25) = \frac73$, bằng $\frac{s^2}{3} = \frac73$, như @prop:boot-jackknife-mean khẳng định.
2. Các phương sai thế vào bỏ một là 4, 6.25 và 0.25, với trung bình 3.5. Vậy $\hat b_J = 2\big(3.5 - \frac{14}{3}\big) = -\frac73$, và $\hat\theta_J = \frac{14}{3} + \frac73 = 7 = s^2$.
3. Hai: bỏ một giá trị không vượt quá $X_{(m)}$ cho $X_{(m+1)}$, và bỏ một giá trị lớn hơn cho $X_{(m)}$.
:::

::: answer chk:boot-tests
1. $\hat p$ nhận các giá trị $\frac{k}{100}$ với $k = 1, \dots, 100$. Theo @prop:boot-test-level, mức là $\frac{\lfloor 0.05 \cdot 100 \rfloor}{100} = 0.05$.
2. Thay mỗi $x_i$ bằng $x_i - \bar x + 2$, để phân phối lấy mẫu lại có trung bình 2, rồi lấy mẫu lại các giá trị đã dời.
3. Không dời, các bản lặp $T^*$ có tâm gần giá trị quan sát $t$, nên khoảng một nửa trong số chúng vượt quá nó.
:::

## Bài tập

::: solution exr:boot-small-laws
1. $X_{(3)}^* \le 2$ khi cả ba lần rút đều là 1 hoặc 2, với xác suất $\frac{8}{27}$. Vậy giá trị lớn nhất bằng 1, 2 và 6 với các xác suất $\frac{1}{27}$, $\frac{7}{27}$ và $\frac{19}{27}$. Theo tính đối xứng, giá trị nhỏ nhất bằng 6, 2 và 1 với các xác suất $\frac{1}{27}$, $\frac{7}{27}$ và $\frac{19}{27}$.
2. Các mẫu lấy lại $(3, 3)$, $(3, 7)$, $(7, 3)$ và $(7, 7)$ có các phương sai thế vào 0, 4, 4 và 0. Vậy $\hat\sigma^{2*}$ bằng 0 hoặc 4, mỗi giá trị với xác suất $\frac12$. Khi đó $E^* \hat\sigma^{2*} = 2$ và $\hat\sigma^2 = 4$, nên ước lượng bootstrap của độ chệch là $-2 = -\frac{\hat\sigma^2}{n}$, như @exr:boot-bias-correction chỉ ra trong trường hợp tổng quát.
:::

::: solution exr:boot-plug-in-data
1. Trung bình là 8. Các độ lệch là $-5, -3, -3, -2, 0, 1, 4, 8$, với tổng bình phương là 128, nên $\hat\sigma^2 = 16$ và $s^2 = \frac{128}{7} \approx 18.29$. Trung vị thế vào là $x_{(4)} = 6$, còn trung vị thông thường là 7.
2. Hai trong tám giá trị lớn hơn 10, nên ước lượng là $0.25$.
3. Tổng lập phương các độ lệch là 390, nên mômen trung tâm bậc ba là $\frac{390}{8} = 48.75$, và độ xiên là $\frac{48.75}{4^3} \approx 0.76$.
:::

::: solution exr:boot-percentile-given
1. Với $B = 20$, phân vị bậc $0.05$ là bản lặp thứ $\lceil 1 \rceil = 1$ và phân vị bậc $0.95$ là bản lặp thứ 19. Khoảng phân vị là $[0.97, 2.22]$, và khoảng cơ bản là $[3.16 - 2.22, \; 3.16 - 0.97] = [0.94, 2.19]$.
2. $1.58 \pm 1.645 \cdot 0.455 = [0.83, 2.33]$.
3. Các bản lặp thứ 2 và 18 cho $[0.98, 2.05]$. Với một khoảng 95%, hai đầu mút sẽ là các bản lặp thứ 1 và 20, giá trị nhỏ nhất và lớn nhất, mỗi giá trị được xác định bởi một lần rút duy nhất, nên sai số Monte Carlo lớn.
:::

::: solution exr:boot-count-resamples
1. Mỗi lần rút trong $n$ lần rút có $n$ lựa chọn, nên có $n^n$ mẫu lấy lại có thứ tự. Với $n = 5$, số này là 3125, so với $\binom{9}{5} = 126$ mẫu lấy lại phân biệt.
2. Một mẫu lấy lại với các số đếm $m_i$ có xác suất $\frac{n!}{m_1! \cdots m_n!} \, n^{-n}$. Tích $m_1! \cdots m_n!$ ít nhất bằng 1, với dấu bằng chỉ khi mọi $m_i$ bằng 0 hoặc 1. Vì tổng các số đếm bằng $n$, điều này có nghĩa là mọi $m_i = 1$.
:::

::: solution exr:boot-median-three
1. Trung vị của ba lần rút bằng 1 khi có ít nhất hai lần rút ra 1. Điều này có xác suất $3 \cdot \frac19 \cdot \frac23 + \frac{1}{27} = \frac{7}{27}$. Theo tính đối xứng, trung vị bằng 6 với xác suất $\frac{7}{27}$, và các trường hợp còn lại nó bằng 2.
2. $E^* \hat\theta^* = \frac{7 + 26 + 42}{27} = \frac{25}{9}$ và $E^* \hat\theta^{*2} = \frac{7 + 52 + 252}{27} = \frac{311}{27}$. Vậy $\operatorname{Var}^* \hat\theta^* = \frac{311}{27} - \frac{625}{81} = \frac{308}{81}$, $\operatorname{se}_{\mathrm{boot}} = \frac{\sqrt{308}}{9} \approx 1.95$, và ước lượng độ chệch là $\frac{25}{9} - 2 = \frac79$.
:::

::: solution exr:boot-jackknife-linear
1. Viết $g_i = g(x_i)$ và $\bar g = \hat\theta$. Khi đó $\hat\theta_{(i)} = \frac{n\bar g - g_i}{n - 1}$, và chứng minh của @prop:boot-jackknife-mean với $g_i$ thay cho $x_i$ cho $\hat\theta_{(\cdot)} = \bar g$, nên $\hat b_J = 0$.
2. Cùng chứng minh đó cho $v_J = \frac1n \cdot \frac{1}{n-1}\sum_i (g_i - \bar g)^2 = \frac{S_g^2}{n}$.
3. Với $g(x) = \mathbf{1}\{x > 10\}$, $\bar g = 0.25$ và $S_g^2 = \frac{2 \cdot 0.75^2 + 6 \cdot 0.25^2}{7} = \frac{1.5}{7}$. Vậy $v_J = \frac{1.5}{56}$ và sai số chuẩn jackknife là $0.164$.
:::

::: solution exr:boot-jackknife-variance
1. Khi bỏ $x_i$, trung bình dịch chuyển một lượng $\bar x_{(i)} - \bar x = \frac{\bar x - x_i}{n - 1}$. Tổng bình phương quanh $\bar x$ của các giá trị còn lại là $n\hat\sigma_n^2 - (x_i - \bar x)^2$. Chuyển sang trung bình riêng của chúng trừ đi $(n - 1)(\bar x_{(i)} - \bar x)^2 = \frac{(x_i - \bar x)^2}{n - 1}$, điều này cho công thức. Chia cho $n - 1$ để được $\hat\theta_{(i)}$.
2. Trung bình của $(x_i - \bar x)^2$ là $\hat\sigma_n^2$, nên $\hat\theta_{(\cdot)} = \hat\sigma_n^2 \big( \frac{n}{n-1} - \frac{n}{(n-1)^2} \big) = \frac{n(n-2)}{(n-1)^2}\hat\sigma_n^2$. Khi đó $\hat\theta_J = n\hat\sigma_n^2 - \frac{n(n-2)}{n-1}\hat\sigma_n^2 = \frac{n}{n-1}\hat\sigma_n^2 = S_n^2$.
3. Với 1, 2, 6, $\hat\theta_{(\cdot)} = \frac{3}{4} \cdot \frac{14}{3} = 3.5$ và $\hat\theta_J = 7$, như trong @chk:boot-jackknife.
:::

::: solution exr:boot-percentile-monotone
1. Ánh xạ $u \mapsto e^u$ tăng, nên khoảng là $[e^{0.96}, e^{2.42}] = [2.61, 11.25]$.
2. Với $\theta$, khoảng cơ bản là $[0 - 3, \; 0 + 1] = [-3, 1]$. Với $e^\theta$, ước lượng là 1 và các phân vị là $e^{-1} = 0.37$ và $e^3 = 20.09$, nên khoảng cơ bản là $[2 - 20.09, \; 2 - 0.37] = [-18.09, 1.63]$. Ảnh của $[-3, 1]$ là $[0.05, 2.72]$, và khoảng thứ hai còn chứa cả các giá trị âm, mà $e^\theta$ không thể nhận.
:::

::: solution exr:boot-bias-correction
1. Dưới $P^*$, mẫu lấy lại là i.i.d. với phương sai $\hat\sigma_n^2$. Theo @prop:boot-plug-in-variance áp dụng cho $F_n$, $E^* \hat\sigma^{2*} = \frac{n-1}{n}\hat\sigma_n^2$, nên ước lượng độ chệch là $-\frac{\hat\sigma_n^2}{n}$.
2. $2\hat\sigma_n^2 - \frac{n-1}{n}\hat\sigma_n^2 = \big(1 + \frac1n\big)\hat\sigma_n^2$. Vì $S_n^2 = \frac{n}{n-1}\hat\sigma_n^2$ và $\frac{n+1}{n} < \frac{n}{n-1}$, hai giá trị khác nhau.
3. $E\big(1 + \frac1n\big)\hat\sigma_n^2 = \frac{n+1}{n} \cdot \frac{n-1}{n}\sigma^2 = \big(1 - \frac{1}{n^2}\big)\sigma^2$, nên độ chệch là $-\frac{\sigma^2}{n^2}$. Phép hiệu chỉnh bootstrap giảm độ chệch từ bậc $\frac1n$ xuống bậc $\frac{1}{n^2}$, trong khi jackknife khử hẳn nó.
:::

::: solution exr:boot-compute
Với mỗi mẫu, gọi `Percentile(rng, x, bootstrap.Mean, 999, 0.05)` và `BootstrapT(rng, x, bootstrap.Mean, bootstrap.MeanSE, 999, 0.05)`. Khoảng cơ bản là $[2\hat\theta - \mathrm{hi}, \; 2\hat\theta - \mathrm{lo}]$. Đếm các khoảng chứa giá trị thật. Độ lệch chuẩn Monte Carlo của một xác suất phủ gần 0.9 là $\sqrt{0.9 \cdot 0.1 / 1000} \approx 0.01$. Một lần chạy cùng mô phỏng này với một bộ sinh khác cho các giá trị sau; kết quả của bạn nên khớp trong phạm vi khoảng 0.03.

1. Khoảng phân vị 0.86, khoảng cơ bản 0.83 và khoảng bootstrap-t 0.95, gần các điểm tại $n = 10$ trong @fig:boot-coverage.
2. Khoảng phân vị 0.94 và khoảng cơ bản 0.76. Phân phối bootstrap của trung vị gồ ghề và lệch, và lấy đối xứng nó qua $\hat\theta$ đặt khoảng cơ bản về sai phía.
:::

::: hint exr:boot-max-general
Với phần 1, chứng minh của @thm:boot-max-fails chỉ dùng việc giá trị lớn nhất xuất hiện một lần trong dữ liệu. Với phần 2, giá trị lớn thứ hai của một mẫu lấy lại bằng $X_{(n)}$ khi $X_{(n)}$ được rút ít nhất hai lần. Phần bù là “không lần nào” hoặc “đúng một lần”, với các xác suất $(1 - \frac1n)^n$ và $(1 - \frac1n)^{n-1}$. Giới hạn là $1 - 2e^{-1} \approx 0.264$.
:::

::: hint exr:boot-jackknife-square
Với phần 1, $E \bar X_n^2 = \operatorname{Var} \bar X_n + \mu^2$, nên $a = \sigma^2$ và $b = 0$. Với phần 2, đặt $d_i = \bar x - x_i$, khai triển bình phương, và dùng $\sum_i d_i = 0$ và $\sum_i d_i^2 = (n - 1)S_n^2$. Với phần 3, $\hat b_J = (n - 1) \cdot \frac{S_n^2}{n(n-1)}$, và $E S_n^2 = \sigma^2$.
:::

::: hint exr:boot-basic-coverage
Với phần 1, giải các bất đẳng thức theo $\mu$. Với phần 2, $H_n(x) \to \Phi(\frac x\sigma)$ đều theo định lý giới hạn trung tâm, nên $\hat H_n(x) \to \Phi(\frac x\sigma)$ đều, hầu chắc chắn. Một giới hạn liên tục và tăng ngặt làm cho các phân vị hội tụ, và $\Phi^{-1}(p) = z_{1-p}$. Với phần 3, $\sqrt n (\bar X_n - \mu)$ hội tụ tới $\mathcal{N}(0, \sigma^2)$, và giới hạn của hai đầu mút là các hằng số. Khoảng phân vị cũng dùng được, vì giới hạn chuẩn là đối xứng.
:::

::: hint exr:boot-mc-se
Với phần 1, viết $m$ cho trung bình của phân phối và $V_B = \frac{1}{B-1}\sum_b (\hat\theta_b^* - m)^2 - \frac{B}{B-1}(\bar\theta^* - m)^2$. Số hạng thứ nhất tuân theo định lý giới hạn trung tâm với phương sai $\operatorname{Var}(\hat\theta^* - m)^2 = \mu_4 - \sigma^4$, và số hạng thứ hai có bậc $\frac1B$. Với phần 2, $h'(\sigma^2) = \frac{1}{2\sigma}$, và $\mu_4 = 3\sigma^4$ với một phân phối chuẩn. Với phần 3, $\frac{0.229\sqrt{19.9}}{2\sqrt{200}} \approx 0.036$, nên hai độ lệch chuẩn cho nửa độ rộng 0.072 của dải ở @fig:boot-b. So sánh với $\frac{0.229}{\sqrt{400}} \approx 0.011$ với một phân phối chuẩn.
:::

::: hint exr:boot-efron-median
Với phần 1, $X_{(m)}^* > x_{(l)}$ khi và chỉ khi có nhiều nhất $m - 1$ lần rút không vượt quá $x_{(l)}$, và mỗi lần rút không vượt quá $x_{(l)}$ với xác suất $\frac ln$. Với phần 2, trừ các giá trị ứng với $l - 1$ và $l$. Với phần 3, $P(\operatorname{Bin}(13, \frac{6}{13}) \le 6) - P(\operatorname{Bin}(13, \frac{7}{13}) \le 6) \approx 0.611 - 0.389 = 0.223$.
:::

::: hint exr:boot-bickel-freedman
Với phần 1, khi biết dữ liệu, $E^* S_n^{*2} = \hat\sigma_n^2$, và $\operatorname{Var}^* S_n^{*2}$ không vượt quá một hằng số nhân với $\frac{\hat\mu_{4,n}}{n}$, trong đó $\hat\mu_{4,n} = \frac1n\sum_i (X_i - \bar X_n)^4 \to \mu_4$ hầu chắc chắn theo luật mạnh. Với phần 2, $\hat\sigma_n \to \sigma > 0$ hầu chắc chắn, nên $\frac{S_n^*}{\sigma} \to 1$ theo xác suất $P^*$, và giới hạn $\Phi$ liên tục, điều này làm cho sự hội tụ là đều. Với phần 3, làm theo @exr:boot-basic-coverage với các phân vị của các bản lặp đã chuẩn hóa Student.
:::

::: hint exr:boot-quenouille
Với phần 1, $E\, \hat\theta_{(\cdot\cdot)} = \theta + \frac{a}{n-2} + \frac{b}{(n-2)^2} + \frac{c}{(n-2)^3}$. Các trọng số phải thỏa mãn $\sum w_j = 1$, $\sum \frac{w_j}{n-j} = 0$ và $\sum \frac{w_j}{(n-j)^2} = 0$. Với phần 2, kiểm tra ba phương trình, và tìm độ chệch còn lại $\frac{c}{n(n-1)(n-2)}$. Các trọng số tăng như $n^2$, điều này có thể làm phương sai tăng lên nhiều lần.
:::
