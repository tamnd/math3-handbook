---
title: Hiệp phương sai và hệ số tương quan
source: content/P1-probability/07-joint-distributions/05-jd-covariance.md
source_hash: "fe541b5f"
translator: agent
reviewed_by: ""
---

Gieo hai con xúc xắc. Gọi $X$ là số trên con xúc xắc đỏ và $S$ là tổng hai số. Khi $X$ lớn, $S$ cũng có xu hướng lớn, nhưng nó không cố định: $X = 6$ cho phép mọi tổng từ 7 đến 12. Hai biến này phụ thuộc nhau, và chúng biến thiên cùng chiều. Trong mục này ta đo điều đó bằng một con số. Trước hết ta cần kỳ vọng của một tích.

## Kỳ vọng của một tích

Chương 4 đã hứa quy tắc $\mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y]$ cho các biến độc lập. Bây giờ ta chứng minh nó bằng phần 1 của @thm:exp-general-agrees.

::: theorem thm:expectation-product-independent (Kỳ vọng của tích các biến độc lập)
Cho $X$ và $Y$ độc lập và khả tích. Khi đó $XY$ khả tích, và
$$ \mathbb{E}[XY] = \mathbb{E}[X] \, \mathbb{E}[Y] . $$
Điều tương tự đúng cho $X, Y \ge 0$ mà không cần điều kiện khả tích, với giá trị trong $[0, \infty]$.
:::

::: proof
Bước 1: hữu hạn giá trị. Cho $X$ nhận các giá trị $s \in S$ và $Y$ nhận các giá trị $t \in T$, với $S$ và $T$ hữu hạn. Biến $XY$ nhận giá trị $st$ trên biến cố $\{X = s, Y = t\}$, nên theo @thm:jd-lotus và tính độc lập
$$ \mathbb{E}[XY] = \sum_{s \in S} \sum_{t \in T} st \, \mathbb{P}(X = s) \, \mathbb{P}(Y = t) = \Big( \sum_{s} s \, \mathbb{P}(X = s) \Big) \Big( \sum_{t} t \, \mathbb{P}(Y = t) \Big) . $$

Bước 2: $X, Y \ge 0$. Cho $\psi_n$ là các hàm làm tròn của @def:expectation-general. Các biến $\psi_n(X)$ và $\psi_n(Y)$ độc lập theo @prop:jd-functions-independent, và chúng chỉ có hữu hạn giá trị. Các tích $\psi_n(X) \psi_n(Y) \ge 0$ tăng theo $n$ và tiến tới $XY$. Theo phần 1 của @thm:exp-general-agrees và Bước 1,
$$ \mathbb{E}[XY] = \lim_n \mathbb{E}[\psi_n(X) \psi_n(Y)] = \lim_n \mathbb{E}[\psi_n(X)] \, \mathbb{E}[\psi_n(Y)] = \mathbb{E}[X] \, \mathbb{E}[Y] . $$

Bước 3: trường hợp tổng quát. Theo Bước 2, $\mathbb{E}[|XY|] = \mathbb{E}[|X|] \, \mathbb{E}[|Y|] < \infty$, nên $XY$ khả tích. Viết $X = X^+ - X^-$ và $Y = Y^+ - Y^-$. Khi đó $XY = X^+ Y^+ - X^+ Y^- - X^- Y^+ + X^- Y^-$, mỗi $X^\pm$ độc lập với mỗi $Y^\pm$ theo @prop:jd-functions-independent, và Bước 2 áp dụng được cho bốn tích. Tính tuyến tính cho $\mathbb{E}[XY] = (\mathbb{E}[X^+] - \mathbb{E}[X^-])(\mathbb{E}[Y^+] - \mathbb{E}[Y^-])$.
:::

::: lean thm:expectation-product-independent
:::

Kết hợp với @prop:jd-functions-independent, ta cũng có $\mathbb{E}[g(X) h(Y)] = \mathbb{E}[g(X)] \, \mathbb{E}[h(Y)]$ với $X$ và $Y$ độc lập và $g(X)$, $h(Y)$ khả tích. Không có tính độc lập thì quy tắc này sai: với $X$ bằng $\pm 1$, mỗi giá trị với xác suất $\frac12$, ta có $\mathbb{E}[X \cdot X] = 1$ nhưng $\mathbb{E}[X]^2 = 0$.

## Hiệp phương sai

Hiệu $\mathbb{E}[XY] - \mathbb{E}[X] \, \mathbb{E}[Y]$ đo mức độ $X$ và $Y$ cách xa quy tắc này. Nó bằng 0 với các biến độc lập.

::: definition def:covariance (Hiệp phương sai)
Cho $X$ và $Y$ có mômen bậc hai hữu hạn, $\mathbb{E}[X^2] < \infty$ và $\mathbb{E}[Y^2] < \infty$. **Hiệp phương sai** của $X$ và $Y$ là
$$ \operatorname{Cov}(X, Y) = \mathbb{E}\big[(X - \mathbb{E}[X])(Y - \mathbb{E}[Y])\big] . $$
Nếu $\operatorname{Cov}(X, Y) = 0$ thì các biến là **không tương quan**.
:::

Tích này khả tích, vì $|ab| \le \frac12 (a^2 + b^2)$ với mọi số thực $a$ và $b$. Hiệp phương sai dương khi $X$ và $Y$ có xu hướng cùng lớn hơn trung bình của chúng, và âm khi một biến có xu hướng lớn hơn trung bình lúc biến kia nhỏ hơn trung bình.

::: proposition prop:jd-covariance-rules (Các quy tắc cho hiệp phương sai)
Cho $X$, $Y$, $Z$ có mômen bậc hai hữu hạn, và cho $a, b, c \in \mathbb{R}$. Khi đó:

1. $\operatorname{Cov}(X, Y) = \mathbb{E}[XY] - \mathbb{E}[X] \, \mathbb{E}[Y]$;
2. $\operatorname{Cov}(X, Y) = \operatorname{Cov}(Y, X)$ và $\operatorname{Cov}(X, X) = \operatorname{Var}(X)$;
3. $\operatorname{Cov}(aX + bY + c, Z) = a \operatorname{Cov}(X, Z) + b \operatorname{Cov}(Y, Z)$;
4. nếu $X$ và $Y$ độc lập thì $\operatorname{Cov}(X, Y) = 0$.
:::

::: proof
Đặt $\mu = \mathbb{E}[X]$ và $\nu = \mathbb{E}[Y]$. Khai triển $(X - \mu)(Y - \nu) = XY - \nu X - \mu Y + \mu\nu$ và lấy kỳ vọng nhờ tính tuyến tính: $\mathbb{E}[XY] - \nu\mu - \mu\nu + \mu\nu$. Đây là phần 1. Phần 2 suy ra từ định nghĩa và @def:variance. Với phần 3, $aX + bY + c$ trừ đi trung bình của nó là $a(X - \mu) + b(Y - \nu)$, và tính tuyến tính cho khẳng định. Phần 4 suy ra từ phần 1 và @thm:expectation-product-independent.
:::

::: example ex:jd-die-and-sum (Một con xúc xắc và tổng)
Cho $X$ và $Y$ là hai con xúc xắc cân đối độc lập và $S = X + Y$. Theo phần 3, phần 4 và phần 2, $\operatorname{Cov}(X, S) = \operatorname{Cov}(X, X) + \operatorname{Cov}(X, Y) = \operatorname{Var}(X) = \frac{35}{12}$. Hiệp phương sai dương, đúng như ta chờ đợi. Với mật độ $x + y$ trên hình vuông đơn vị (@ex:jd-x-plus-y), $\mathbb{E}[XY] = \frac13$ và $\mathbb{E}[X] = \mathbb{E}[Y] = \int_0^1 x(x + \frac12) \, dx = \frac{7}{12}$, nên $\operatorname{Cov}(X, Y) = \frac13 - \frac{49}{144} = -\frac{1}{144}$, một giá trị âm nhỏ.
:::

## Phương sai của một tổng

::: theorem thm:variance-of-sum (Phương sai của một tổng)
Cho $X_1, \ldots, X_n$ có mômen bậc hai hữu hạn. Khi đó
$$ \operatorname{Var}(X_1 + \cdots + X_n) = \sum_{i=1}^n \operatorname{Var}(X_i) + 2 \sum_{1 \le i < j \le n} \operatorname{Cov}(X_i, X_j) . $$
Nếu các $X_i$ đôi một không tương quan, và nói riêng nếu chúng độc lập, thì $\operatorname{Var}(X_1 + \cdots + X_n) = \operatorname{Var}(X_1) + \cdots + \operatorname{Var}(X_n)$.
:::

::: proof
Theo phần 2 và phần 3 của @prop:jd-covariance-rules, áp dụng ở mỗi vị trí trong hai vị trí,
$$ \operatorname{Var}\Big( \sum_i X_i \Big) = \operatorname{Cov}\Big( \sum_i X_i, \sum_j X_j \Big) = \sum_{i} \sum_{j} \operatorname{Cov}(X_i, X_j) . $$
Các số hạng với $i = j$ là các phương sai. Các số hạng với $i \ne j$ đi theo cặp, $\operatorname{Cov}(X_i, X_j) = \operatorname{Cov}(X_j, X_i)$. Các biến độc lập thì không tương quan theo phần 4 của @prop:jd-covariance-rules.
:::

Với hai biến: $\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y) + 2 \operatorname{Cov}(X, Y)$. Phương sai của một tổng chỉ phụ thuộc vào phân phối đồng thời thông qua hiệp phương sai.

::: example ex:jd-negative-binomial-variance (Phương sai của phân phối nhị thức âm)
Cho $N_r$ là lần thử của lần thành công thứ $r$ trong các phép thử độc lập với xác suất thành công $p$, sao cho $N_r \sim \operatorname{NegBin}(r, p)$. Theo @ex:jd-geometric-gaps, $N_r = G_1 + \cdots + G_r$ với các $G_i \sim \operatorname{Geom}(p)$ độc lập, và mỗi biến có phương sai $(1 - p)/p^2$ (@prop:dl-geometric-mean-variance). Theo @thm:variance-of-sum,
$$ \operatorname{Var}(N_r) = r \, \frac{1 - p}{p^2} . $$
Tương tự, một biến nhị thức là tổng của $n$ biến chỉ thị độc lập, mỗi biến có phương sai $p(1 - p)$, điều này lại cho $\operatorname{Var}(X) = np(1 - p)$ (@thm:binomial-mean-variance).
:::

::: example ex:jd-sample-mean (Ví dụ mẫu: trung bình của nhiều phép đo)
Cho $X_1, \ldots, X_n$ độc lập, có cùng trung bình $\mu$ và cùng phương sai $\sigma^2$, chẳng hạn $n$ phép đo của cùng một độ dài. Trung bình của chúng $\bar X = (X_1 + \cdots + X_n)/n$ có $\mathbb{E}[\bar X] = \mu$ và
$$ \operatorname{Var}(\bar X) = \frac{1}{n^2} \operatorname{Var}(X_1 + \cdots + X_n) = \frac{1}{n^2} \cdot n \sigma^2 = \frac{\sigma^2}{n} . $$
Vậy độ lệch chuẩn của trung bình là $\sigma / \sqrt n$: số phép đo nhiều gấp bốn lần thì sai số giảm một nửa. Bất đẳng thức Chebyshev (@thm:chebyshev-inequality) cho $\mathbb{P}(|\bar X - \mu| \ge \varepsilon) \le \sigma^2 / (n \varepsilon^2)$, tiến tới 0 khi $n \to \infty$. Đây là luật yếu số lớn, chủ đề của Chương 10.
:::

## Hệ số tương quan

Hiệp phương sai có đơn vị: với các độ dài tính bằng mét, nó tính bằng mét vuông. Để có một số thuần túy, ta chia cho các độ lệch chuẩn.

::: definition def:correlation (Hệ số tương quan)
Cho $X$ và $Y$ có mômen bậc hai hữu hạn và phương sai dương. **Hệ số tương quan** của $X$ và $Y$, gọi tắt là tương quan của chúng, là
$$ \rho(X, Y) = \frac{\operatorname{Cov}(X, Y)}{\sqrt{\operatorname{Var}(X) \operatorname{Var}(Y)}} . $$
:::

Với $a, c > 0$, $\rho(aX + b, cY + d) = \rho(X, Y)$: hệ số tương quan không thay đổi theo đơn vị. Các giá trị của nó nằm trong $[-1, 1]$, nhờ một bất đẳng thức cho kỳ vọng, là dạng xác suất của bất đẳng thức Cauchy-Schwarz cho vectơ (@prop:rn-cauchy-schwarz-sums).

::: theorem thm:cauchy-schwarz-expectation (Bất đẳng thức Cauchy-Schwarz)
Cho $X$ và $Y$ có mômen bậc hai hữu hạn. Khi đó
$$ \mathbb{E}[XY]^2 \le \mathbb{E}[X^2] \, \mathbb{E}[Y^2] . $$
Dấu bằng xảy ra khi và chỉ khi $\mathbb{P}(aX = bY) = 1$ với các số $a$ và $b$ nào đó, không đồng thời bằng 0.
:::

::: proof
Nếu $\mathbb{E}[X^2] = 0$ thì $X = 0$ với xác suất 1 theo bất đẳng thức Markov, áp dụng cho $X^2$ và mỗi mức $1/k$. Khi đó $XY = 0$ với xác suất 1, cả hai vế bằng 0, và $a = 1$, $b = 0$ thỏa mãn. Bây giờ cho $\mathbb{E}[X^2] > 0$. Với mọi số thực $t$,
$$ 0 \le \mathbb{E}\big[(tX - Y)^2\big] = t^2 \, \mathbb{E}[X^2] - 2t \, \mathbb{E}[XY] + \mathbb{E}[Y^2] . $$
Một đa thức bậc hai theo $t$ có hệ số cao nhất dương và không bao giờ âm thì có nhiều nhất một nghiệm thực, nên biệt thức của nó không dương: $4 \mathbb{E}[XY]^2 - 4 \mathbb{E}[X^2] \mathbb{E}[Y^2] \le 0$. Dấu bằng có nghĩa là có một nghiệm kép $t_0$, tại đó $\mathbb{E}[(t_0 X - Y)^2] = 0$, nên $t_0 X = Y$ với xác suất 1. Ngược lại, nếu $aX = bY$ với xác suất 1 thì $X = 0$ (khi $b = 0$) hoặc $Y = tX$ với $t = a/b$, và trong cả hai trường hợp hai vế bằng nhau.
:::

::: proposition prop:correlation-bounds (Các cận của hệ số tương quan)
Cho $X$ và $Y$ có mômen bậc hai hữu hạn và phương sai dương. Khi đó $-1 \le \rho(X, Y) \le 1$. Hơn nữa $\rho(X, Y) = 1$ khi và chỉ khi $Y = aX + b$ với xác suất 1 với $a > 0$ và $b$ nào đó, và $\rho(X, Y) = -1$ khi và chỉ khi điều này đúng với $a < 0$ nào đó.
:::

::: proof
Áp dụng @thm:cauchy-schwarz-expectation cho $X' = X - \mathbb{E}[X]$ và $Y' = Y - \mathbb{E}[Y]$. Ta được $\operatorname{Cov}(X, Y)^2 \le \operatorname{Var}(X) \operatorname{Var}(Y)$, nên $\rho^2 \le 1$. Nếu $|\rho| = 1$ thì dấu bằng xảy ra, nên $Y' = t X'$ với xác suất 1 với $t$ nào đó (ở đây $b \ne 0$ trong định lý, vì $\operatorname{Var}(Y) > 0$). Khi đó $Y = tX + (\mathbb{E}[Y] - t\,\mathbb{E}[X])$, và $\operatorname{Cov}(X, Y) = t \operatorname{Var}(X)$ có cùng dấu với $t$. Ngược lại, nếu $Y = aX + b$ thì $\operatorname{Cov}(X, Y) = a \operatorname{Var}(X)$ và $\operatorname{Var}(Y) = a^2 \operatorname{Var}(X)$, nên $\rho = a / |a|$.
:::

Với con xúc xắc và tổng, $\operatorname{Var}(S) = 2 \cdot \frac{35}{12}$ và $\rho(X, S) = \frac{35/12}{\sqrt{35/12 \cdot 35/6}} = \frac{1}{\sqrt2} \approx 0.71$. @fig:jd-correlation-gallery cho thấy các đám điểm với một số hệ số tương quan khác nhau. Hệ số tương quan đo mức độ gần của đám điểm với một đường thẳng. Nó không đo hệ số góc của đường thẳng.

::: figure fig:jd-correlation-gallery {fig=p1-correlation-gallery width=1}
200 cặp mô phỏng từ các phân phối chuẩn hai chiều (@sec:jd-bivariate-normal) với các hệ số tương quan $-0.9$, $-0.5$, $0$, $0.5$ và $0.9$. $|\rho|$ càng gần 1 thì đám điểm càng gần một đường thẳng. Dấu cho biết hướng của đường thẳng.
:::

## Không tương quan không có nghĩa là độc lập

Các biến độc lập thì không tương quan. Điều ngược lại sai. Cho $X$ nhận các giá trị $-1$, $0$, $1$, mỗi giá trị với xác suất $\frac13$, và cho $Y = X^2$. Khi đó $\mathbb{E}[X] = 0$ và $XY = X^3 = X$, nên $\operatorname{Cov}(X, Y) = \mathbb{E}[X] - \mathbb{E}[X] \, \mathbb{E}[Y] = 0$. Nhưng $Y$ là một hàm của $X$: $\mathbb{P}(X = 0, Y = 0) = \frac13$, trong khi $\mathbb{P}(X = 0) \, \mathbb{P}(Y = 0) = \frac19$. @fig:jd-zero-correlation-dependent cho thấy ví dụ này và một ví dụ liên tục.

::: figure fig:jd-zero-correlation-dependent {fig=p1-zero-correlation-dependent width=1}
Không tương quan nhưng phụ thuộc. (a) $X$ có phân phối đều trên $\{-1, 0, 1\}$ và $Y = X^2$: ba điểm của hàm khối xác suất đồng thời, mỗi điểm với xác suất $\frac13$. (b) $X$ có phân phối đều trên $[-1, 1]$ và $Y = X^2$, 200 cặp mô phỏng. Đường thẳng tốt nhất qua các điểm là đường nằm ngang $y = \mathbb{E}[Y] = \frac13$ (nét đứt): không có xu hướng tuyến tính nào, dù $Y$ là một hàm của $X$.
:::

::: pitfall pit:jd-correlation-linear (Hệ số tương quan đo sự phụ thuộc tuyến tính)
Một hệ số tương quan gần 0 không có nghĩa là $X$ và $Y$ không liên quan đến nhau. Nó có nghĩa là không đường thẳng nào mô tả được chúng, như parabol trong hình. Một hệ số tương quan gần 1 không có nghĩa là $X$ gây ra $Y$: cả hai có thể cùng đi theo một biến thứ ba, như doanh số kem và số ca cháy nắng cùng đi theo thời tiết.
:::

::: check chk:jd-covariance
1. Cho $X$ và $Y$ độc lập với $\operatorname{Var}(X) = 4$ và $\operatorname{Var}(Y) = 9$. Hãy tìm $\operatorname{Var}(2X - Y)$ và $\operatorname{Cov}(X + Y, X - Y)$.
2. Hãy tìm $\rho(X, -3X + 5)$ với một biến $X$ có phương sai dương.
3. Tung một đồng xu cân đối 10 lần; $H$ là số mặt ngửa và $T$ là số mặt sấp. Hãy tìm $\operatorname{Cov}(H, T)$ và $\rho(H, T)$.
:::
