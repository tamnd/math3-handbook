---
title: Lời giải
source: content/P3-probability-theory/09-conditional-expectations/solutions.md
source_hash: "3c52f2b2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cexp-partition
1. Trên các kết quả lẻ, $\frac13(1 + 9 + 25) = \frac{35}{3}$, và trên các kết quả chẵn, $\frac13(4 + 16 + 36) = \frac{56}{3}$.
2. Giá trị trung bình của $\omega$ trên $[j 2^{-k}, (j + 1) 2^{-k})$ là trung điểm $(j + \frac12) 2^{-k}$.
3. $Z$ nhận các giá trị $0, 1, 2$, và $\mathbb{E}[X \mid Z]$ bằng $0$, $\frac12$ và $1$ trên các giá trị đó. Vậy $\mathbb{E}[X \mid Z] = Z/2$.
:::

::: answer chk:cexp-projection
1. Các vectơ $\mathbf{1}_A/\sqrt{\mathbb{P}(A)}$ và $\mathbf{1}_{A^c}/\sqrt{\mathbb{P}(A^c)}$ trực chuẩn và sinh ra $L^2(\mathcal{G})$. Phép chiếu là $\frac{\mathbb{E}[X \mathbf{1}_A]}{\mathbb{P}(A)} \mathbf{1}_A + \frac{\mathbb{E}[X \mathbf{1}_{A^c}]}{\mathbb{P}(A^c)} \mathbf{1}_{A^c}$, như trong @prop:cexp-partition.
2. Lấy $Z = 0$: $\mathbb{E}[X^2] = \mathbb{E}[(X - Y)^2] + \mathbb{E}[Y^2] \ge \mathbb{E}[Y^2]$.
3. $N = \{Y_1 < 0\} \cup \bigcup_n \{Y_n > Y_{n+1}\}$, và mỗi tập thuộc $\mathcal{G}$ vì các $Y_n$ là $\mathcal{G}$-đo được.
:::

::: answer chk:cexp-properties
1. $\mathbb{E}[X + Z \mid Z] = \mathbb{E}[X] + Z$ theo tính tuyến tính, @prop:cexp-independent và phần 4 của @thm:cexp-properties. Tích $XZ$ khả tích theo @prop:indep-mean-product, và phần 4 cho $\mathbb{E}[XZ \mid Z] = Z \, \mathbb{E}[X]$.
2. Bất đẳng thức Jensen cho $\mathbb{E}[X \mid \mathcal{G}]^2 \le \mathbb{E}[X^2 \mid \mathcal{G}]$.
3. $\mathbb{E}[X]$ và $X$ (@exr:cexp-extremes).
:::

::: answer chk:cexp-probability
1. $0$ trên $\{1, 2\}$ và $\frac34$ trên $\{3, 4, 5, 6\}$.
2. Phần 3 của @thm:cexp-properties với $X = \mathbf{1}_A$.
3. $\mathbb{P}(A)$, theo @prop:cexp-independent.
:::

::: answer chk:cexp-conditional-independence
1. $\mathbb{P}(A \cap B \mid \mathcal{F}) = \mathbf{1}_{A \cap B} = \mathbf{1}_A \mathbf{1}_B$.
2. $\mathbb{P}(S_3 = 3) = \frac14$ theo phần 1 của @prop:cexp-random-bias, và $\mathbb{P}(X_4 = 1 \mid S_3 = 3) = \frac45$ theo phần 3.
3. $\frac{n + 1}{n + 2} \to 1$.
:::

::: answer chk:cexp-regular
1. $\kappa(y, dx) = \frac1y \mathbf{1}_{(0, y)}(x) \, dx$, và $\mathbb{E}[X] = \int_0^1 \frac{y}{2} \, dy = \frac14$.
2. $\mathbb{P}(X \in B, Y \in A) = \mathbb{P}_X(B) \mathbb{P}_Y(A) = \int_A \mathbb{P}_X(B) \, \mathbb{P}_Y(dy)$, đó chính là @eq:cexp-regular.
3. $e^{-Y}$.
:::

::: answer chk:cexp-gaussian
1. $a = 1$, nên $\mathbb{E}[X \mid Y] = Y$, và $v = 4 - 1 = 3$.
2. $g_k \to 1$ và $m_k \to Y_k$, với $p_k \to 0$: trong giới hạn, một phép đo chính xác chính là câu trả lời.
3. $p_k = p_k^- r/(p_k^- + r) \le r$.
:::

## Bài tập

::: solution exr:cexp-die
1. $\mathbb{E}[X \mid \mathcal{G}]$ bằng $1.5$ trên $\{1, 2\}$ và bằng $4.5$ trên $\{3, 4, 5, 6\}$. $\mathbb{E}[X^2 \mid \mathcal{G}]$ bằng $\frac{1 + 4}{2} = 2.5$ và $\frac{9 + 16 + 25 + 36}{4} = 21.5$.
2. $\frac13 \cdot 1.5 + \frac23 \cdot 4.5 = 0.5 + 3 = 3.5$.
3. $2.5 - 2.25 = 0.25$ và $21.5 - 20.25 = 1.25$.
:::

::: solution exr:cexp-extremes
1. Các biến $\{\emptyset, \Omega\}$-đo được chỉ là các hằng số, và @eq:cexp-defining với $G = \Omega$ buộc hằng số đó là $\mathbb{E}[X]$. Tập có độ đo không duy nhất trong $\{\emptyset, \Omega\}$ là $\emptyset$, nên phiên bản là duy nhất tại mọi điểm.
2. $X$ là $\mathcal{F}$-đo được và khả tích, và nó thỏa mãn @eq:cexp-defining.
3. Hằng số $\mathbb{E}[X]$ là $\mathcal{G}$-đo được. Với $G \in \mathcal{G}$ có $\mathbb{P}(G) = 0$, cả hai vế của @eq:cexp-defining bằng $0$, và với $\mathbb{P}(G) = 1$, cả hai vế bằng $\mathbb{E}[X]$. Vậy $\mathbb{E}[X \mid \mathcal{G}] = \mathbb{E}[X]$.
:::

::: solution exr:cexp-tower-partitions
Cho $C$ là một ô của $\mathcal{Q}$, tức là hợp của các ô $B_i$ của $\mathcal{P}$ nằm trong nó. Trên $C$,
$$ \mathbb{E}\big[\mathbb{E}[X \mid \sigma(\mathcal{P})] \bigm| \sigma(\mathcal{Q})\big] = \frac{1}{\mathbb{P}(C)} \sum_{B_i \subseteq C} \frac{\mathbb{E}[X \mathbf{1}_{B_i}]}{\mathbb{P}(B_i)} \, \mathbb{P}(B_i) = \frac{\mathbb{E}[X \mathbf{1}_C]}{\mathbb{P}(C)} , $$
đó là $\mathbb{E}[X \mid \sigma(\mathcal{Q})]$ trên $C$. Trung bình của các trung bình, với trọng số là các khối lượng, chính là trung bình.
:::

::: solution exr:cexp-triangle
1. Hàm mật độ bằng $2$ trên tam giác. Khi biết $Y = y$, $X$ có phân phối đều trên $(y, 1)$, và khi biết $X = x$, $Y$ có phân phối đều trên $(0, x)$. Vậy $\mathbb{E}[X \mid Y] = \frac{1 + Y}{2}$ và $\mathbb{E}[Y \mid X] = \frac{X}{2}$.
2. $\mathbb{E}[X] = \int_0^1 2x \cdot x \, dx = \frac23$ và $\mathbb{E}[Y] = \int_0^1 2y(1 - y) \, dy = \frac13$. Khi đó $\mathbb{E}\big[\frac{1 + Y}{2}\big] = \frac23$ và $\mathbb{E}\big[\frac X2\big] = \frac13$.
3. $\kappa(y, dx) = \frac{1}{1 - y} \mathbf{1}_{(y, 1)}(x) \, dx$ với $0 < y < 1$, và một phân phối cố định với các $y$ còn lại.
:::

::: solution exr:cexp-total-variance
1. Đặt $Y = \mathbb{E}[X \mid \mathcal{G}] \in L^2$. Khai triển $(X - Y)^2$ và dùng phần 4 của @thm:cexp-properties: $\mathbb{E}[XY \mid \mathcal{G}] = Y^2$ và $\mathbb{E}[Y^2 \mid \mathcal{G}] = Y^2$. Vậy $\operatorname{Var}(X \mid \mathcal{G}) = \mathbb{E}[X^2 \mid \mathcal{G}] - 2Y^2 + Y^2$.
2. Theo phần 1 và phần 3 của @thm:cexp-properties, $\mathbb{E}[\operatorname{Var}(X \mid \mathcal{G})] = \mathbb{E}[X^2] - \mathbb{E}[Y^2]$, và $\operatorname{Var} Y = \mathbb{E}[Y^2] - \mathbb{E}[X]^2$. Cộng hai đẳng thức lại.
3. $\operatorname{Var} X = \frac{35}{12} = 2.9167$. $\mathbb{E}[\operatorname{Var}(X \mid \mathcal{G})] = \frac13 \cdot 0.25 + \frac23 \cdot 1.25 = 0.9167$, và $\operatorname{Var}(\mathbb{E}[X \mid \mathcal{G}]) = \frac13 (1.5 - 3.5)^2 + \frac23 (4.5 - 3.5)^2 = 2$.
:::

::: solution exr:cexp-exchangeable
1. Cả hai đều bằng $\frac{1! \, 1!}{3!} = \frac16$, theo phần 1 của @prop:cexp-random-bias.
2. Theo phần 1, xác suất của một dãy chỉ phụ thuộc vào số phần tử bằng một của dãy, và một hoán vị không làm thay đổi số này.
3. $\operatorname{Cov}(X_1, X_2) = \frac13 - \frac14 = \frac{1}{12}$. Theo phần 2, mọi cặp đều có hiệp phương sai này, nên $\operatorname{Var}(S_n) = \frac n4 + \frac{n(n - 1)}{12} = \frac{n(n + 2)}{12}$. Đây là phương sai của phân phối đều trên $\{0, \ldots, n\}$, đúng như phần 1 của @prop:cexp-random-bias đòi hỏi. Nó tăng như $n^2/12$, chứ không như $n/4$.
:::

::: solution exr:cexp-symmetric-sum
1. Đặt $S = X + X'$. Các cặp $(X, X')$ và $(X', X)$ có cùng phân phối, nên $\mathbb{E}[X \mathbf{1}\{S \in B\}] = \mathbb{E}[X' \mathbf{1}\{S \in B\}]$ với mỗi tập Borel $B$. Vậy một phiên bản của $\mathbb{E}[X \mid S]$ cũng thỏa mãn @eq:cexp-defining với $X'$.
2. Theo phần 1 và tính tuyến tính, $2 \, \mathbb{E}[X \mid S] = \mathbb{E}[X + X' \mid S] = S$.
3. Cùng lập luận đó cho mọi cặp cho ta $\mathbb{E}[X_i \mid S_n] = \mathbb{E}[X_1 \mid S_n]$ với mỗi $i$, và tổng của chúng là $S_n$. Vậy $\mathbb{E}[X_1 \mid S_n] = S_n/n$.
:::

::: solution exr:cexp-ci-examples
1. Ô $\{X + Z = 1\}$ có xác suất $\frac12$. Trên ô đó, $\mathbb{P}(X = 1 \mid X + Z) = \mathbb{P}(Z = 1 \mid X + Z) = \frac12$, nhưng $\mathbb{P}(X = 1, Z = 1 \mid X + Z) = 0 \ne \frac14$.
2. Khi biết $U$, @eq:cexp-bias-model cho tích $U^{x_1 + x_2}(1 - U)^{2 - x_1 - x_2}$ của hai phân phối có điều kiện. Phần 2 của @prop:cexp-random-bias chỉ ra rằng chúng không độc lập.
3. Phần 1 cho các biến độc lập nhưng không độc lập có điều kiện, và phần 2 cho điều ngược lại.
:::

::: solution exr:cexp-poisson-mixture
1. $\kappa(y, \{k\}) = e^{-y} y^k/k!$. Theo @thm:cexp-disintegration,
$$ \mathbb{P}(N = k) = \int_0^\infty e^{-y} \frac{y^k}{k!} \, e^{-y} \, dy = \frac{1}{k!} \int_0^\infty y^k e^{-2y} \, dy = \frac{1}{2^{k + 1}} , $$
một phân phối hình học trên $\{0, 1, 2, \ldots\}$.
2. $\mathbb{E}[N \mid Y] = Y$, nên $\mathbb{E}[N] = 1$. Theo @exr:cexp-total-variance, $\operatorname{Var} N = \mathbb{E}[Y] + \operatorname{Var} Y = 2$.
3. $\mathbb{P}(Y \in A, N = k) = \int_A e^{-2y} y^k/k! \, dy$. Chia cho $2^{-k - 1}$: khi biết $N = k$, $Y$ có hàm mật độ $2^{k + 1} y^k e^{-2y}/k!$, tức là phân phối gamma với tham số hình dạng $k + 1$ và cường độ $2$.
:::

::: solution exr:cexp-self-adjoint
1. $Z - PZ$ trực giao với $L^2(\mathcal{G})$, không gian chứa $PX$. Vậy $\mathbb{E}[Z \, PX] = \mathbb{E}[PZ \, PX]$. Đổi vai trò của $X$ và $Z$.
2. Tính tuyến tính là phần 1 của @thm:cexp-properties. $PX$ là $\mathcal{G}$-đo được, nên $P(PX) = PX$. Cận suy ra từ @prop:cexp-best-predictor với $Z = 0$.
3. $RX$ là $\mathcal{H}$-đo được, nên nó $\mathcal{G}$-đo được, và $P R X = R X$. Quy tắc tháp cho $R P X = R X$. Trong $L^2$, $L^2(\mathcal{H}) \subseteq L^2(\mathcal{G})$. Phép chiếu lên không gian con nhỏ hơn bằng phép chiếu lên không gian con lớn hơn, theo sau là phép chiếu lên không gian con nhỏ hơn.
:::

::: solution exr:cexp-gaussian-vector
1. Đặt $A = \Sigma_{XY} \Sigma_{YY}^{-1}$ và $W = X - \mu_X - A(Y - \mu_Y)$. Vectơ $(W, Y)$ là vectơ Gauss theo @prop:lind-gaussian-linear, và hiệp phương sai của $W$ và $Y$ là $\Sigma_{XY} - A \Sigma_{YY} = 0$. Theo @prop:lind-uncorrelated-independent, $W$ độc lập với $Y$. Ma trận hiệp phương sai của nó là
$$ \Sigma_{XX} - A \Sigma_{YX} - \Sigma_{XY} A^{\mathsf T} + A \Sigma_{YY} A^{\mathsf T} = \Sigma_{XX} - \Sigma_{XY} \Sigma_{YY}^{-1} \Sigma_{YX} . $$
2. Xét từng tọa độ, như trong @prop:cexp-gaussian, $\mathbb{E}[X \mid Y] = \mu_X + A(Y - \mu_Y)$. Phân phối $N\big(\mu_X + A(y - \mu_Y), \Sigma_{XX} - \Sigma_{XY} \Sigma_{YY}^{-1} \Sigma_{YX}\big)$ là một phân phối có điều kiện chính quy, theo cùng cách dùng định lý Tonelli.
:::

::: solution exr:cexp-kalman-steady
1. $f(p) = r - \frac{r^2}{p + q + r}$, nên $f'(p) = \frac{r^2}{(p + q + r)^2}$, nằm trong $(0, 1)$ với $p \ge 0$, vì $q > 0$.
2. $f$ ánh xạ $[0, \infty)$ vào $[0, r)$, và $\lvert f(p) - f(p') \rvert \le \frac{r^2}{(q + r)^2} \lvert p - p' \rvert$, tức là một ánh xạ co. Vậy $p_k$ hội tụ tới điểm bất động. $f(p) = p$ nghĩa là $p(p + q + r) = (p + q) r$, tức là $p^2 + qp - qr = 0$, có một nghiệm dương. Vì $f$ tăng, $p_1 \ge p_0$ kéo theo $p_2 \ge p_1$ và cứ thế tiếp tục, còn $p_1 \le p_0$ kéo theo một dãy không tăng.
3. $p_\infty = \frac{-1 + \sqrt{17}}{2} = 1.5616$. Hệ số Kalman tiến tới $\frac{p_\infty + q}{p_\infty + q + r} = \frac{p_\infty}{r} = 0.3904$.
:::

::: solution exr:cexp-markov-ci
1. Trên mỗi ô $\{X_0 = i_0, \ldots, X_n = i\}$ có xác suất dương, @eq:markov-property cho $\mathbb{P}(X_{n+1} = j \mid \mathcal{F}_n) = P(i, j)$. Nhân với $f(j)$ và lấy tổng theo $j$, dùng định lý hội tụ bị trội có điều kiện cho chuỗi.
2. Theo quy tắc tháp và phần 4 của @thm:cexp-properties,
$$ \mathbb{P}(X_{n+1} = j, X_{n+2} = l \mid \mathcal{F}_n) = \mathbb{E}\big[\mathbf{1}\{X_{n+1} = j\} \, \mathbb{P}(X_{n+2} = l \mid \mathcal{F}_{n+1}) \bigm| \mathcal{F}_n\big] = P(X_n, j) P(j, l) . $$
3. Vế phải của phần 2 là $\sigma(X_n)$-đo được, nên theo quy tắc tháp, nó cũng là xác suất có điều kiện theo $X_n$. Mỗi biến cố của $\sigma(X_{n+1}, X_{n+2})$ là một hợp rời nhau đếm được của các biến cố $\{X_{n+1} = j, X_{n+2} = l\}$, và định lý hội tụ đơn điệu có điều kiện cộng chúng lại. Vì $\sigma(\sigma(X_n), \mathcal{F}_{n-1}) = \mathcal{F}_n$, @prop:cexp-ci-forms cho khẳng định.
:::

::: solution exr:cexp-borel-limits
1. $f_Y(y) = y + \frac12$, và $\kappa(y, dx) = \frac{x + y}{y + 1/2} \, dx$ trên $[0, 1]$. Hạch này liên tục theo $y$.
2. Theo phần 2 của @prop:cexp-borel-kolmogorov, giới hạn là $\kappa(\frac12, [0, \frac12]) = \int_0^{1/2} (x + \frac12) \, dx = \frac18 + \frac14 = \frac38$.
3. $X > 0$ hầu chắc chắn, và khi đó $Z = 0$ đúng khi $Y = \frac12$. Biến cố $\{\lvert Z \rvert < \varepsilon\}$ là $\{\lvert Y - \frac12 \rvert < \varepsilon X\}$, một hình nêm rộng ở nơi $X$ lớn. Vì $x + y$ tuyến tính theo $y$, với $\varepsilon \le \frac12$,
$$ \mathbb{P}\big(X \le \tfrac12, \lvert Z \rvert < \varepsilon\big) = \int_0^{1/2} 2\varepsilon x \big(x + \tfrac12\big) \, dx = 2\varepsilon \cdot \frac{5}{48} , $$
và tương tự $\mathbb{P}(\lvert Z \rvert < \varepsilon) = 2\varepsilon \cdot \frac{7}{12}$. Vậy giới hạn là $\frac{5}{28} = 0.1786$, chứ không phải $\frac38$. Hai biến $Y$ và $Z$ có cùng một biến cố không đáng kể, nhưng chúng tiến tới biến cố đó qua những biến cố khác nhau, như trên mặt cầu của @rem:ce-borel-kolmogorov.
:::

::: solution exr:cexp-kolmogorov1933
1. Kolmogorov cố định một hàm $u$ trên không gian các kết quả và định nghĩa $\mathbf{P}_u(B)$ như một hàm của giá trị của $u$. Hàm này thỏa mãn $\mathbb{P}(B \cap \{u \in A\}) = \int_A \mathbf{P}_u(B) \, \mathbb{P}^{(u)}(du)$ với các tập giá trị $A$, trong đó $\mathbb{P}^{(u)}$ là phân phối của $u$. Trong ký hiệu của ta, $\mathbf{P}_u(B)$ tại $u = Y(\omega)$ là một phiên bản của $\mathbb{P}(B \mid Y)$, và công thức đó là @eq:cexp-regular cho một tập $B$. Sự tồn tại đến từ định lý Nikodym [@nikodym1930].
2. Kolmogorov chứng minh các tiên đề cho $\mathbf{P}_u$ bên ngoài một tập có độ đo không phụ thuộc vào các biến cố liên quan. Đây là phát biểu trước @ex:cexp-bad-versions. Ví dụ đó chỉ ra rằng các tập có độ đo không của mọi dãy gộp lại có thể phủ toàn bộ không gian, nên $\mathbf{P}_u$ không nhất thiết là một xác suất với bất kỳ $u$ nào.
3. Kolmogorov giải thích nghịch lý Borel. Điều kiện nằm trên một đường tròn lớn là một biến cố có xác suất bằng không. Một xác suất có điều kiện theo biến cố đó tự nó không có ý nghĩa, mà chỉ có ý nghĩa như một phần của họ $\mathbf{P}_u$ với một hàm $u$. Đây là phần 1 của @prop:cexp-borel-kolmogorov. Phần 2 bổ sung giới hạn theo các biến cố co lại, giới hạn này chọn ra một giá trị khi hạch liên tục.
:::

::: solution exr:cexp-doob1953
1. Doob định nghĩa kỳ vọng có điều kiện đối với một trường Borel bằng tính chất định nghĩa @eq:cexp-defining, và ông chứng minh sự tồn tại bằng định lý Radon và Nikodym. Đây là N6, @def:radn-conditional.
2. Kỳ vọng có điều kiện theo nghĩa rộng là phép chiếu trực giao lên bao tuyến tính đóng của các hằng số và các biến điều kiện. Nói chung nó là một dự đoán kém hơn @thm:cexp-l2-projection, vốn chiếu lên toàn bộ $L^2(\mathcal{G})$. Với một vectơ Gauss, phần 1 của @prop:cexp-gaussian chỉ ra rằng $\mathbb{E}[X \mid Y]$ là afin theo $Y$, nên nó nằm trong bao tuyến tính, và hai phép chiếu trùng nhau.
3. Doob chứng minh sự tồn tại thông qua các giá trị hữu tỉ của một hàm phân phối có điều kiện, như trong @thm:cexp-regular-exists. Các giới hạn đơn điệu điền vào các giá trị còn lại, và tập ngoại lệ có độ đo không là một hợp đếm được. Doob cũng mở rộng kết quả cho các giá trị trong một không gian có một song ánh đo được, với nghịch đảo đo được, lên một tập Borel của đường thẳng thực.
:::

::: solution exr:cexp-binned
1. Lần chạy cho:

| ô của $Y$ | số lượng | trung bình của $Y$ | trung bình của $X$ | $0.8 \times$ trung bình của $Y$ |
| --- | --- | --- | --- | --- |
| $[-2.5, -2)$ | $1708$ | $-2.2145$ | $-1.7659$ | $-1.7716$ |
| $[-2, -1.5)$ | $4341$ | $-1.7143$ | $-1.3891$ | $-1.3715$ |
| $[-1.5, -1)$ | $9086$ | $-1.2248$ | $-0.9813$ | $-0.9799$ |
| $[-1, -0.5)$ | $14998$ | $-0.7341$ | $-0.5920$ | $-0.5873$ |
| $[-0.5, 0)$ | $19276$ | $-0.2456$ | $-0.1968$ | $-0.1965$ |
| $[0, 0.5)$ | $19247$ | $0.2470$ | $0.1943$ | $0.1976$ |
| $[0.5, 1)$ | $14842$ | $0.7351$ | $0.5883$ | $0.5881$ |
| $[1, 1.5)$ | $9025$ | $1.2226$ | $0.9680$ | $0.9781$ |
| $[1.5, 2)$ | $4493$ | $1.7139$ | $1.3764$ | $1.3711$ |
| $[2, 2.5)$ | $1668$ | $2.2049$ | $1.7775$ | $1.7639$ |

Sai khác giữa hai cột cuối nằm trong khoảng hai sai số chuẩn $0.6/\sqrt{\text{số lượng}}$.

2. Theo @prop:cexp-gaussian, $X = \rho Y + W$ với $W$ độc lập với $Y$ và $\operatorname{Var} W = 1 - \rho^2$. Khi biết $Y \in J$, phân phối của $W$ không đổi, và $\operatorname{Var}(X \mid Y \in J) = \rho^2 \operatorname{Var}(Y \mid Y \in J) + 1 - \rho^2$. Trong một ô có độ rộng $0.5$ mà trên đó hàm mật độ của $Y$ gần như phẳng, $\operatorname{Var}(Y \mid Y \in J)$ gần bằng $0.5^2/12 = 0.0208$, nên phương sai mẫu gần bằng $0.36 + 0.64 \cdot 0.0208 = 0.373$.
3. Bây giờ $\operatorname{Var}(X \mid Y \in J)$ vào khoảng $0.75$, nên một ô có $n_J$ cặp có sai số chuẩn khoảng $\sqrt{0.75/n_J}$, và ta cần $n_J \ge 30\,000$. Các ô bên trong $[-1, 1]$ có khối lượng nhỏ nhất là $[-1, -0.9)$ và $[0.9, 1)$, với $\Phi(1) - \Phi(0.9) = 0.0254$. Vậy cần khoảng $30\,000/0.0254 \approx 1.2 \times 10^6$ cặp.
:::

::: solution exr:cexp-lean-independent
σ-đại số của $X$ nằm trong `mΩ` vì $X$ đo được, và $X$ đo được mạnh đối với σ-đại số của chính nó. Định lý cần độ đo là σ-hữu hạn trên `𝒢`, điều này đúng với một xác suất.

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} {𝒢 : MeasurableSpace Ω} [mΩ : MeasurableSpace Ω] {μ : Measure Ω}
    [IsProbabilityMeasure μ] {X : Ω → ℝ} (hX : Measurable X) (h𝒢 : 𝒢 ≤ mΩ)
    (hind : Indep (MeasurableSpace.comap X inferInstance) 𝒢 μ) :
    μ[X | 𝒢] =ᵐ[μ] fun _ => μ[X] := by
  have : SigmaFinite (μ.trim h𝒢) := by infer_instance
  exact condExp_indep_eq hX.comap_le h𝒢 (comap_measurable X).stronglyMeasurable hind
```
:::
