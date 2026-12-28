---
title: "Lời giải"
source: content/D9-boolean-functions/04-noise-stability/solutions.md
source_hash: "37520860"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nstb-opening

1. Hàm độc tài đổi người thắng khi và chỉ khi máy đọc sai phiếu thứ nhất. Điều này có xác suất $\frac{1}{4}$.
2. Hàm chẵn lẻ đổi người thắng khi và chỉ khi có một số lẻ trong ba phiếu bị đọc sai. Với $p = \frac{1}{10}$, định lý nhị thức cho $(1 - p + p)^3 - (1 - p - p)^3 = 2 \sum_{j \text{ lẻ}} \binom{3}{j} p^j (1 - p)^{3 - j}$. Vậy xác suất này là $\frac{1}{2}(1 - 0.8^3) = 0.244$.
3. Một hàm hằng có cùng một giá trị tại các phiếu thật và tại các phiếu đọc được. Vậy xác suất này bằng $0$.
:::

::: answer chk:nstb-operator

1. Theo @prop:nstb-noise-operator, $T_\rho (x_1 x_2) = \rho^2 x_1 x_2$. Tại $\rho = 0$, nó là hàm không, tức là trung bình của $x_1 x_2$.
2. Với $\rho = -1$, @eq:nstb-correlated cho $\Pr[x_i = a, y_i = b] = 0$ với $b = a$. Vậy $y = -x$, và $\operatorname{Stab}_{-1}[f] = \mathbb{E}[f(x) f(-x)]$. Nếu $f(-x) = -f(x)$, giá trị này là $-\mathbb{E}[f^2] = -1$.
3. Không. Giá trị của nó tại $(1, 1, 1)$ là $0.944$, theo @ex:nstb-majority-three. Một trung bình của các giá trị $\pm 1$ nằm trong $[-1, 1]$, nhưng nói chung nó không bằng $\pm 1$.
:::

::: answer chk:nstb-majority

1. Với $\delta = \frac{1}{2}$, bản sao $y$ là một cuộc bầu cử mới, độc lập với $x$. Khi đó một quy tắc cân bằng cho hai kết quả độc lập và công bằng, và chúng khác nhau với xác suất $\frac{1}{2}$. Vậy giới hạn là $\frac{1}{2}$, như đẳng thức $\frac{1}{\pi} \arccos 0 = \frac{1}{2}$ xác nhận.
2. $\frac{2}{\pi} \arcsin(-\frac{1}{2}) = \frac{2}{\pi} \cdot (-\frac{\pi}{6}) = -\frac{1}{3}$.
3. Với $n$ lẻ, $\mathrm{Maj}_n(-x) = -\mathrm{Maj}_n(x)$. Nếu $|S|$ chẵn, thì $\chi_S(-x) = \chi_S(x)$. Phép thế $x \mapsto -x$ giữ nguyên phân phối đều, nên $\hat{f}(S) = \mathbb{E}[f(-x) \chi_S(-x)] = -\hat{f}(S)$, và $\hat{f}(S) = 0$.
:::

::: answer chk:nstb-condorcet

1. $x_i = 1$ đặt $b$ trên $a$, $y_i = -1$ đặt $b$ trên $c$, và $z_i = 1$ đặt $a$ trên $c$. Vậy thứ tự xếp hạng là $b > a > c$.
2. $\operatorname{Stab}_{-1/3}[\chi_{[3]}] = (-\frac{1}{3})^3 = -\frac{1}{27}$, nên @eq:nstb-kalai cho $\frac{3}{4} + \frac{1}{36} = \frac{7}{9}$.
3. Trong ba thứ tự xếp hạng có $a$ trên $b$, chỉ có $a > b > c$ là cũng có $b$ trên $c$. Vậy nếu một người bỏ phiếu xếp $a$ trên $b$, thì mệnh đề “$b$ thắng $c$” là đúng với người này với xác suất chỉ bằng $\frac{1}{3}$. Hai phiếu theo cặp khác nhau thường xuyên hơn là trùng nhau.
:::

::: answer chk:nstb-arrow

1. Chúng tôn trọng các phiếu nhất trí, nhưng bộ phiếu của @ex:nstb-three-voters cho một vòng quẩn. Vậy điều kiện “mọi bộ phiếu đều cho kết quả hợp lý” không thỏa.
2. Một quy tắc trên một bit tôn trọng các phiếu nhất trí có $f(-1) = -1$ và $f(1) = 1$, nên $f = x_1$. Bộ ba duy nhất là $f = g = h = x_1$, và nó cho một kết quả hợp lý.
3. Mỗi bộ ba $(x_i, -x_i, 1)$ có các phần tử không đồng thời bằng nhau, nên nó là bộ ba của một thứ tự xếp hạng. Mỗi người bỏ phiếu có thể chọn một thứ tự xếp hạng bất kỳ, nên $n$ thứ tự xếp hạng này tạo thành một bộ phiếu.
:::

::: answer chk:nstb-robust

1. $W^1[\mathrm{Maj}_3] = \frac{3}{4}$, nên cận này là $\frac{7}{9} + \frac{1}{6} = \frac{17}{18}$. Đây là giá trị chính xác. Trọng lượng của $\mathrm{Maj}_3$ bên ngoài mức 1 nằm ở mức 3, nơi $(-\frac{1}{3})^3 = -\frac{1}{27}$ làm cho bất đẳng thức của chứng minh trở thành đẳng thức.
2. Với $\varepsilon = \frac{1}{100}$, $W^1[f] \ge 1 - \frac{9}{200} = 0.955$.
3. Phần 3 so sánh $f$ với $\operatorname{sgn} \ell$. Nửa không gian $\operatorname{sgn} \ell$ có thể có các trọng số trải ra trên nhiều người bỏ phiếu, như trong hàm đa số. Để biết rằng một hàm Boole với $W^1$ gần $1$ thì gần một hàm độc tài, ta cần định lý Friedgut-Kalai-Naor của Chương 6.
:::

::: answer chk:nstb-peres

1. Không. Giả sử $x_1 x_2 = \operatorname{sgn}(a_0 + a_1 x_1 + a_2 x_2)$ với một tổng không bao giờ bằng $0$. Các điểm $(1, 1)$ và $(-1, -1)$ cho $a_0 + a_1 + a_2 > 0$ và $a_0 - a_1 - a_2 > 0$, nên $a_0 > 0$. Các điểm $(1, -1)$ và $(-1, 1)$ cho $a_0 + a_1 - a_2 < 0$ và $a_0 - a_1 + a_2 < 0$, nên $a_0 < 0$.
2. $m = 4$, nên $\operatorname{NS}_{1/4}[f] \le \frac{1}{2}$ với mọi nửa không gian. Cận thứ hai chỉ cho $\sqrt{3/8} \approx 0.612$.
3. Nếu không có các dấu, thì $x_i = w_{\pi(i)}$, và mọi bit của một nhóm đều bằng nhau. Khi đó $x$ không có phân phối đều, và $(x, x')$ không phải là một cặp đầu vào tương quan.
:::

::: answer chk:nstb-sequences

1. Có. $\operatorname{NS}_\delta[-x_1] = \delta$ với mọi $m$, theo @exr:nstb-dictator, và $\delta \to 0$.
2. Mỗi số hạng $\rho^k W^k[f_m]$ là tích của hai số không âm.
3. $\operatorname{Var}[f_m] = W^{[1, k]}[f_m] + W^{> k}[f_m]$ với mỗi $k$. Cho $\varepsilon > 0$, và lấy $k$ từ phần 2 của @prop:nstb-sensitive. Theo phần 1, $W^{[1, k]}[f_m] \to 0$. Vậy $\limsup_m \operatorname{Var}[f_m] \le \varepsilon$ với mỗi $\varepsilon$.
:::

## Bài tập

::: solution exr:nstb-and-two
Theo @ex:wcub-and-two, $\mathrm{AND}_2 = \frac{1}{2} + \frac{1}{2} x_1 + \frac{1}{2} x_2 - \frac{1}{2} x_1 x_2$. Theo @eq:nstb-noise-operator và @eq:nstb-stability,
$$ \begin{aligned} T_\rho \mathrm{AND}_2 &= \frac{1}{2} + \frac{\rho}{2}(x_1 + x_2) - \frac{\rho^2}{2} x_1 x_2 , \\ \operatorname{Stab}_\rho[\mathrm{AND}_2] &= \frac{(1 + \rho)^2}{4} . \end{aligned} $$
Tại $x = (-1, -1)$, công thức cho $\frac{1}{2} - \rho - \frac{\rho^2}{2}$. Tính trực tiếp: bản sao $y$ bằng $(-1, -1)$ với xác suất $(\frac{1 + \rho}{2})^2$, và khi đó $\mathrm{AND}_2(y) = -1$. Trong trường hợp còn lại, $\mathrm{AND}_2(y) = 1$. Vậy $T_\rho \mathrm{AND}_2(x) = 1 - 2 (\frac{1 + \rho}{2})^2 = \frac{1}{2} - \rho - \frac{\rho^2}{2}$. Tại $\rho = \frac{1}{2}$, $\operatorname{Stab}_{1/2}[\mathrm{AND}_2] = \frac{9}{16}$ và $T_{1/2} \mathrm{AND}_2(-1, -1) = -\frac{1}{8}$.

Với $\rho = 1 - 2\delta$, ta có $\frac{1 + \rho}{2} = 1 - \delta$. Vậy @eq:nstb-sensitivity cho $\operatorname{NS}_\delta[\mathrm{AND}_2] = \frac{1}{2} - \frac{1}{2}(1 - \delta)^2 = \delta - \frac{\delta^2}{2}$. Tại $\delta = \frac{1}{10}$, giá trị này là $\frac{19}{200} = 0.095$.
:::

::: solution exr:nstb-parity
Hệ số duy nhất của $\chi_S$ là $1$ tại $S$, nên @eq:nstb-stability cho $\rho^k$. Tính trực tiếp: $\chi_S(x) \chi_S(y) = \prod_{i \in S} x_i y_i$. Các thừa số là độc lập, và mỗi thừa số có trung bình $\rho$, theo nhận xét sau @def:nstb-correlated. Vậy trung bình là $\rho^k$. Theo @eq:nstb-sensitivity, $\operatorname{NS}_\delta[\chi_S] = \frac{1}{2}(1 - (1 - 2\delta)^k)$. Với $k = 0$, giá trị này bằng $0$. Với $k \ge 1$, nó bằng $\frac{1}{2}$ khi và chỉ khi $(1 - 2\delta)^k = 0$, tức là khi $\delta = \frac{1}{2}$.
:::

::: solution exr:nstb-dictator
$x_i \ne y_i$ khi và chỉ khi nhiễu đổi dấu tọa độ $i$, nên $\operatorname{NS}_\delta[x_i] = \delta$. Theo @eq:nstb-sensitivity, hàm độc tài có toàn bộ trọng lượng ở mức 1, và $\frac{1}{2}(1 - (1 - 2\delta)) = \delta$. Với mọi hàm Boole $f$, $-f(x) \ne -f(y)$ khi và chỉ khi $f(x) \ne f(y)$, nên hai xác suất này bằng nhau.
:::

::: solution exr:nstb-mean
Theo @eq:nstb-noise-operator, hệ số của $T_\rho f$ tại $\emptyset$ là $\rho^0 \hat{f}(\emptyset) = \hat{f}(\emptyset)$, và hệ số này là trung bình. Không dùng hệ số Fourier: $\mathbb{E}[T_\rho f(x)] = \mathbb{E}[\mathbb{E}[f(y) \mid x]] = \mathbb{E}[f(y)]$, và $y$ có phân phối đều, nên giá trị này là $\mathbb{E}[f]$. Nếu $f = c$ là hằng số, thì $T_\rho f(x) = \mathbb{E}[c] = c$ với mỗi $x$.
:::

::: solution exr:nstb-rankings
Người bỏ phiếu $i$ có $x_i = -1$ khi $a$ ở trên $b$, và điều này đúng với người bỏ phiếu 1 và 4. Vậy $x = (-1, 1, 1, -1, 1)$. Theo cùng cách đó, $y = (-1, -1, 1, 1, -1)$, vì người bỏ phiếu 1, 2 và 5 xếp $b$ trên $c$, và $z = (1, 1, -1, 1, -1)$, vì người bỏ phiếu 3 và 5 xếp $c$ trên $a$. Hàm đa số cho $\mathrm{Maj}_5(x) = 1$, $\mathrm{Maj}_5(y) = -1$ và $\mathrm{Maj}_5(z) = 1$. Vậy xã hội xếp $b$ trên $a$, $b$ trên $c$, và $a$ trên $c$. Kết quả là hợp lý: đó là thứ tự xếp hạng $b > a > c$ của người bỏ phiếu 2. Một chương trình xác nhận ba vectơ và ba kết quả này.
:::

::: solution exr:nstb-increasing
Theo @eq:nstb-stability, $\operatorname{Stab}_\rho[f] = \sum_k \rho^k W^k[f]$ với $W^k[f] \ge 0$. Mỗi ánh xạ $\rho \mapsto \rho^k$ tăng trên $[0, 1]$, nên tổng tăng trên đoạn đó. Trên $[-1, 1]$, hàm chẵn lẻ $x_1 x_2$ có $\operatorname{Stab}_\rho = \rho^2$, và hàm này giảm trên $[-1, 0]$. Với hàm Boole $f$, $\operatorname{NS}_\delta[f] = \frac{1}{2} - \frac{1}{2} \operatorname{Stab}_{1 - 2\delta}[f]$. Khi $\delta$ tăng trong $[0, \frac{1}{2}]$, $1 - 2\delta$ giảm trong $[0, 1]$, nên độ ổn định không tăng, và $\operatorname{NS}_\delta[f]$ không giảm.
:::

::: solution exr:nstb-tribes
Đặt $p = \frac{1}{8}$ và $s = 5$. Khi đó $P = (\frac{7}{8})^5 = \frac{16807}{32768}$ và $\mathbb{E}[f] = 2P - 1 = \frac{423}{16384} \approx 0.02582$. Tại $\rho = \frac{1}{2}$, $q = (\frac{3}{8})^3 = \frac{27}{512}$ và $A = (1 - 2p + q)^5 = (\frac{411}{512})^5$. Đếm theo các trường hợp của hai giá trị: $\Pr[f(x) \ne f(y)] = 2(P - A)$, nên $\operatorname{Stab}_{1/2}[f] = 1 - 4P + 4A$. Cả hai phương pháp đều cho
$$ \operatorname{Stab}_{1/2}[\mathrm{Tribes}_{3, 5}] = \frac{2477313229291}{8796093022208} \approx 0.28164 , $$
trong đó mẫu số là $2^{43}$. Hiệp phương sai là $\operatorname{Stab}_{1/2}[f] - \mathbb{E}[f]^2 \approx 0.28097$. Cận là $4 s (q - p^2) = 20 \cdot \frac{19}{512} = \frac{95}{128} \approx 0.74219$, nên cận này đúng và còn cách giá trị thật khá xa. Phép thử `TestExercises` trong `examples/D9/noise` kiểm tra các số này.
:::

::: solution exr:nstb-influence-bound
Vì $0 \le \delta \le 1$, số $t = -2\delta$ thỏa $t \ge -2$ và $1 + t \ge -1$. Bất đẳng thức Bernoulli $(1 + t)^k \ge 1 + k t$ với $1 + t \ge -1$ và $k \ge 0$ cho $1 - (1 - 2\delta)^k \le 2 k \delta$. Theo @eq:nstb-sensitivity và @prop:infl-fourier,
$$ \operatorname{NS}_\delta[f] \le \frac{1}{2} \sum_k 2 k \delta \, W^k[f] = \delta \, \mathbf{I}[f] . $$
Với $k \ge 2$ và $\delta > 0$, bất đẳng thức $(1 - 2\delta)^k > 1 - 2k\delta$ là ngặt. Với $k = 0$ và $k = 1$, nó là đẳng thức. Vậy đẳng thức xảy ra khi và chỉ khi $W^k[f] = 0$ với mọi $k \ge 2$, tức là khi $f = a_0 + \sum_i a_i x_i$. Như trong chứng minh của @lem:nstb-degree-one, $f(x) - f(x^{\oplus i}) = 2 a_i x_i$ cho $a_i \in \{-1, 0, 1\}$ với $i \ge 1$, và $\sum_{j \ge 0} a_j^2 = 1$ theo đẳng thức Parseval. Nếu có một $a_i$ với $i \ge 1$ bằng $\pm 1$, thì mọi $a_j$ khác bằng $0$, và $f = \pm x_i$. Trong trường hợp còn lại, $a_0^2 = 1$, và $f$ là hằng số $1$ hoặc $-1$.

Với $\mathrm{Maj}_9$, một chương trình cho $\mathbf{I}[\mathrm{Maj}_9] = \frac{315}{128}$, nên cận là $0.24609$. Giá trị thật là $0.17590$, theo @sec:nstb-opening.
:::

::: solution exr:nstb-contraction
Cố định $x$, và cho $y$ là một bản sao của $x$ tương quan với hệ số $\rho$. Hàm $t \mapsto |t|^p$ là hàm lồi với $p \ge 1$. Theo @thm:jensen, áp dụng cho phân phối hữu hạn của $y$,
$$ |T_\rho f(x)|^p = \big| \mathbb{E}[f(y)] \big|^p \le \mathbb{E}\big[ |f(y)|^p \big] . $$
Bây giờ lấy trung bình theo một $x$ có phân phối đều. Vế phải trở thành $\mathbb{E}[|f(y)|^p]$ với một cặp đầu vào tương quan với hệ số $\rho$, và $y$ có phân phối đều, nên vế phải là $\lVert f \rVert_p^p$. Vậy $\lVert T_\rho f \rVert_p^p \le \lVert f \rVert_p^p$. Với $p = \infty$, $|T_\rho f(x)| \le \mathbb{E}[|f(y)|] \le \max |f|$.
:::

::: solution exr:nstb-dictator-rational

1. Kết quả là $(x_1, y_1, z_1)$, bộ ba của người bỏ phiếu 1. Một thứ tự xếp hạng không bao giờ là một vòng quẩn, nên kết quả luôn là thứ tự xếp hạng của người bỏ phiếu 1.
2. Mọi bộ phiếu đều cho kết quả $(1, 1, 1)$: xã hội xếp $b$ trên $a$, $c$ trên $b$ và $a$ trên $c$. Đây là một vòng quẩn, nên $\Pr[\text{hợp lý}] = 0$. Công thức cho cùng kết quả: $\operatorname{Stab}_{-1/3}[1] = 1$, và $\frac{3}{4} - \frac{3}{4} = 0$.
3. Theo @exr:nstb-and-two, $\operatorname{Stab}_{-1/3}[\mathrm{AND}_2] = \frac{1}{4} (\frac{2}{3})^2 = \frac{1}{9}$. Vậy $\Pr[\text{hợp lý}] = \frac{3}{4} - \frac{1}{12} = \frac{2}{3}$. Một chương trình đếm được $24$ kết quả hợp lý trong $36$ bộ phiếu.
4. Ở phần 2, cả hai điều kiện đều không thỏa. Hằng số $1$ không tôn trọng các phiếu nhất trí, vì giá trị của nó tại $-\mathbf{1}$ là $1$, và mọi bộ phiếu đều cho một vòng quẩn. Hàm $\mathrm{AND}_2$ tôn trọng các phiếu nhất trí, vì $\mathrm{AND}_2(-1, -1) = -1$ và $\mathrm{AND}_2(1, 1) = 1$. Vậy ở phần 3, chỉ có điều kiện “mọi bộ phiếu đều cho kết quả hợp lý” là không thỏa.
:::

::: solution exr:nstb-culture

1. Thứ tự xếp hạng $a > b > c$ cho bộ ba $(-1, -1, 1)$, và $c > b > a$ cho $(1, 1, -1)$. Vậy mọi bộ phiếu loại này đều có $y = x$ và $z = -x$. Với một hàm lẻ $f$, kết quả là $(f(x), f(x), -f(x))$, và các phần tử của nó không đồng thời bằng nhau.
2. Ba thứ tự xếp hạng cho các bộ ba $(-1, -1, 1)$, $(1, -1, -1)$ và $(-1, 1, -1)$. Vậy $x_i = -1$ với xác suất $\frac{2}{3}$, và $x_i$ không có phân phối đều. Các tích $x_i y_i$ là $1$, $-1$ và $-1$, nên $\mathbb{E}[x_i y_i] = -\frac{1}{3}$.
3. Mỗi bộ ba có đúng một phần tử bằng $1$, nên ba phiếu theo cặp của ba người bỏ phiếu có tổng cộng ba phần tử bằng $1$. Ba kết quả bằng $1$ cần hai phần tử bằng $1$ trong mỗi vectơ $x$, $y$ và $z$, tức là sáu phần tử. Vậy vòng quẩn duy nhất là $\mathrm{Maj}_3 = -1$ với cả ba cặp. Khi đó mỗi vectơ $x$, $y$, $z$ có nhiều nhất một phần tử bằng $1$, nên có đúng một. Khi đó ánh xạ cho mỗi người bỏ phiếu ứng với vectơ có phần tử bằng $1$ của người đó là một song ánh. Điều này xảy ra với $3! = 6$ trong $27$ bộ phiếu, với xác suất $\frac{2}{9}$. Một chương trình xác nhận phép đếm này. Trong mô hình văn hóa vô tư, xác suất này là $\frac{1}{18}$. Không áp dụng được @thm:nstb-kalai: ở đây $x$ không có phân phối đều, nên $(x, y)$ không phải là một cặp đầu vào tương quan theo nghĩa của @def:nstb-correlated, và @eq:nstb-stability không cho $\mathbb{E}[f(x) f(y)]$.
:::

::: solution exr:nstb-recursive

1. Theo @ex:nstb-recursive, $t_h = \varphi(t_{h-1})$ với $t_0 = \rho$, và $0 < t_h \le \rho$. Với $0 < t \le \rho$, $\varphi(t) = t \cdot \frac{3 + t^2}{4} \le t \cdot \frac{3 + \rho^2}{4}$. Theo quy nạp, $t_h \le \rho (\frac{3 + \rho^2}{4})^h$. Thừa số $\frac{3 + \rho^2}{4}$ nhỏ hơn $1$, nên $t_h \to 0$ và $\operatorname{NS}_\delta[R_h] = \frac{1}{2}(1 - t_h) \to \frac{1}{2}$, với $\rho = 1 - 2\delta$.
2. Một chương trình lặp $\varphi$ bắt đầu từ $0.8$. Nó cho $\operatorname{NS}_{0.1}[R_7] \approx 0.39078$ và $\operatorname{NS}_{0.1}[R_8] \approx 0.41678$. Vậy $h = 8$, với $3^8 = 6561$ bit.
3. Với $\delta = \frac{1}{2}$, ta có $\rho = 0$ và $\operatorname{NS}_\delta[R_h] = \frac{1}{2}$ với mọi $h$. Với $\frac{1}{2} < \delta < 1$, ta có $\rho \in (-1, 0)$. Vì $\varphi$ là hàm lẻ, $t_h = -\varphi^h(|\rho|)$, và theo phần 1, số này dần tới $0$. Vậy $\operatorname{NS}_\delta[R_h] \to \frac{1}{2}$ một lần nữa, lần này từ phía trên.
:::

::: solution exr:nstb-polynomial
Theo @eq:nstb-noise-operator, $T_\rho f(x) = \sum_k \rho^k \sum_{|S| = k} \hat{f}(S) \chi_S(x) = \sum_{k=0}^{n} \rho^k f^{=k}(x)$, một đa thức có bậc không quá $n$.

Không dùng mệnh đề đó: khi biết $x$, các tọa độ của bản sao là độc lập, và $y_i = x_i$ với xác suất $\frac{1 + \rho}{2}$. Trong cả hai trường hợp, xác suất của $y_i$ là $\frac{1 + \rho x_i y_i}{2}$. Vậy $\Pr[y \mid x] = \prod_i \frac{1 + \rho x_i y_i}{2}$, và từ đó ta được công thức. Khai triển tích:
$$ \prod_{i=1}^{n} \frac{1 + \rho x_i y_i}{2} = 2^{-n} \sum_{S \subseteq [n]} \rho^{|S|} \chi_S(x) \chi_S(y) . $$
Vậy $T_\rho f(x) = \sum_S \rho^{|S|} \chi_S(x) \, 2^{-n} \sum_y f(y) \chi_S(y) = \sum_S \rho^{|S|} \hat{f}(S) \chi_S(x)$. Đây là một chứng minh thứ hai của @eq:nstb-noise-operator. Cuối cùng, $\operatorname{Stab}_\rho[f] = \sum_k W^k[f] \rho^k$ là một đa thức, và một đa thức trên $[-1, 1]$ xác định các hệ số của nó, nên nó xác định mỗi $W^k[f]$.
:::

::: solution exr:nstb-derivative

1. Đạo hàm của $\sum_k \rho^k W^k[f]$ tại $\rho = 1$ là $\sum_k k \, W^k[f]$, và theo @prop:infl-fourier, số này là $\mathbf{I}[f]$. Với $\mathrm{Maj}_3$, $\operatorname{Stab}_\rho = \frac{3}{4} \rho + \frac{1}{4} \rho^3$ có đạo hàm $\frac{3}{4} + \frac{3}{4} = \frac{3}{2}$ tại $1$, và $\mathbf{I}[\mathrm{Maj}_3] = \frac{3}{2}$.
2. $\operatorname{NS}_\delta[f] = \frac{1}{2}(1 - S(1 - 2\delta))$ với đa thức $S(\rho) = \operatorname{Stab}_\rho[f]$ và $S(1) = 1$. Theo công thức Taylor, $S(1 - 2\delta) = 1 - 2\delta S'(1) + O(\delta^2)$. Vậy $\operatorname{NS}_\delta[f] = \delta \, \mathbf{I}[f] + O(\delta^2)$.
3. Cho $N$ là số tọa độ mà nhiễu làm thay đổi. Khi biết $N = 1$ và tọa độ bị đổi là $i$, ta có $y = x^{\oplus i}$ với một $x$ có phân phối đều. Vậy $\Pr[N = 1, \text{chỉ } i \text{ bị đổi}, f(x) \ne f(y)] = \delta (1 - \delta)^{n-1} \operatorname{Inf}_i[f]$ theo @def:infl-influence. Lấy tổng theo $i$: phần này của $\operatorname{NS}_\delta[f]$ là $\delta (1 - \delta)^{n-1} \mathbf{I}[f]$. Phần còn lại không vượt quá $\Pr[N \ge 2] \le \binom{n}{2} \delta^2$, theo cận hợp trên các cặp tọa độ. Vì $1 \ge (1 - \delta)^{n-1} \ge 1 - (n - 1)\delta$ và $\mathbf{I}[f] \le n$, hiệu giữa $\operatorname{NS}_\delta[f]$ và $\delta \, \mathbf{I}[f]$ không vượt quá $n(n - 1)\delta^2 + \binom{n}{2}\delta^2$.
:::

::: solution exr:nstb-odd-negative

1. Một hàm lẻ $f$ có $\hat{f}(S) = 0$ với $|S|$ chẵn, như trong Bước 2 của chứng minh @thm:nstb-arrow. Vậy chỉ có các $k$ lẻ xuất hiện trong @eq:nstb-stability, và $\rho^k = -(-\rho)^k$ với $k$ lẻ.
2. Một hàm Boole lẻ $f$ có trung bình $0$. Theo phần 3 của @prop:nstb-stability với $-\rho \in (0, 1)$, ta có $\operatorname{Stab}_{-\rho}[f] \le -\rho$, và đẳng thức chỉ xảy ra với $\pm x_i$. Phần 1 cho $\operatorname{Stab}_\rho[f] \ge \rho$, với cùng trường hợp đẳng thức.
3. Với $k \ne 1$, $\rho^k > \rho$: với $k = 0$, vế trái bằng $1$, với $k \ge 2$ chẵn, nó dương, và với $k \ge 3$ lẻ, nó âm với $|\rho|^k < |\rho|$. Vậy $\operatorname{Stab}_\rho[f] = \sum_k \rho^k W^k[f] \ge \rho \sum_k W^k[f] = \rho$, và đẳng thức chỉ xảy ra nếu $W^k[f] = 0$ với mọi $k \ne 1$. Khi đó $W^1[f] = 1$, và @lem:nstb-degree-one cho $f = \pm x_i$.
4. Tại $\rho = -1$, $\operatorname{Stab}_{-1}[f] = \mathbb{E}[f(x) f(-x)] \ge -1$, và mọi hàm Boole lẻ $f$ đều cho $-1$, theo @chk:nstb-operator. Vậy giá trị nhỏ nhất không còn chỉ ra riêng các hàm độc tài: $\mathrm{Maj}_3$ cũng đạt giá trị đó.
5. Nếu mọi bộ phiếu đều cho kết quả hợp lý và $f = g = h$, thì @eq:nstb-kalai cho $\operatorname{Stab}_{-1/3}[f] = -\frac{1}{3}$. Phần 3 với $\rho = -\frac{1}{3}$ cho $f = \pm x_i$, và điều kiện phiếu nhất trí loại $-x_i$. Vẫn cần Bước 1 để chỉ ra rằng $f = g = h$, vì @thm:nstb-kalai là một phát biểu về một quy tắc cho cả ba cặp.
:::

::: solution exr:nstb-three-rules

1. Như trong chứng minh của @thm:nstb-kalai, $\Pr[\text{hợp lý}] = \frac{3}{4} - \frac{1}{4}(\mathbb{E}[f(x) g(y)] + \mathbb{E}[g(y) h(z)] + \mathbb{E}[h(z) f(x)])$. Theo chứng minh đó, các cặp $(x, y)$, $(y, z)$ và $(z, x)$ là các cặp đầu vào tương quan với hệ số $-\frac{1}{3}$. Phần 1 của @prop:nstb-stability cho $\mathbb{E}[f(x) g(y)] = \sum_S (-\frac{1}{3})^{|S|} \hat{f}(S) \hat{g}(S)$, và điều tương tự đúng với hai trung bình kia.
2. Chỉ có $S = \{1\}$ đóng góp, và chỉ vào $\hat{f}\hat{g}$, với $(-\frac{1}{3}) \cdot 1$. Vậy $\Pr[\text{hợp lý}] = \frac{3}{4} + \frac{1}{12} = \frac{5}{6}$. Đếm: kết quả $(x_1, y_1, z_2)$ là một vòng quẩn khi $x_1 = y_1$ và $z_2 = x_1$. Người bỏ phiếu 1 có $x_1 = y_1$ với $2$ trong $6$ thứ tự xếp hạng, và khi đó người bỏ phiếu 2 cần $z_2 = x_1$, với $3$ trong $6$ thứ tự xếp hạng. Vậy $6$ trong $36$ bộ phiếu cho một vòng quẩn và $30$ bộ phiếu cho kết quả hợp lý. Một chương trình xác nhận phép đếm này.
3. Ba hàm này không có tập $S$ chung nào có hệ số khác $0$, nên mọi tích đều bằng $0$ và $\Pr[\text{hợp lý}] = \frac{3}{4}$. Không dùng hệ số: kết quả $(x_1, y_2, z_3)$ đến từ ba người bỏ phiếu khác nhau, nên các phần tử của nó là độc lập và có phân phối đều. Chúng đồng thời bằng nhau với xác suất $\frac{2}{8} = \frac{1}{4}$.
:::

::: solution exr:nstb-decisive-arrow
Ta chỉ dùng các sự kiện sau: mỗi quy tắc $f_{uw}$ chỉ phụ thuộc vào các phiếu về $\{u, w\}$, nó tôn trọng các phiếu nhất trí, và kết quả luôn là một thứ tự xếp hạng.

*Bước 1.* Giả sử tất cả những người bỏ phiếu đều đặt $b$ ở đầu hoặc ở cuối, nhưng xã hội có $a$ trên $b$ và $b$ trên $c$ với một $a$ và một $c$ nào đó. Thay đổi mỗi thứ tự xếp hạng: chuyển $c$ đến vị trí ngay trên $a$, và để $b$ ở chỗ cũ. Vì $b$ ở một đầu của mỗi thứ tự xếp hạng, không người bỏ phiếu nào thay đổi thứ tự của $a$ và $b$ hay của $b$ và $c$. Vậy các phiếu về hai cặp này không thay đổi, và xã hội vẫn có $a$ trên $b$ và $b$ trên $c$. Kết quả là một thứ tự xếp hạng, nên xã hội có $a$ trên $c$. Nhưng bây giờ tất cả những người bỏ phiếu đều xếp $c$ trên $a$, và điều kiện phiếu nhất trí cho $c$ trên $a$. Mâu thuẫn này chứng minh Bước 1.

*Bước 2.* Cho $P_j$ là bộ phiếu trong đó những người bỏ phiếu $1, \dots, j$ đã chuyển $b$ lên đầu, với $j = 0, 1, \dots, n$. Trong $P_0$, tất cả những người bỏ phiếu đều đặt $b$ ở cuối, nên theo điều kiện phiếu nhất trí, xã hội đặt $b$ dưới mọi ứng viên khác. Theo cùng cách đó, trong $P_n$ xã hội đặt $b$ ở đầu. Theo Bước 1, trong mỗi $P_j$ xã hội đặt $b$ ở đầu hoặc ở cuối. Cho $i$ là chỉ số $j$ nhỏ nhất mà tại đó $b$ ở đầu. Khi đó $i \ge 1$, $b$ ở cuối đối với xã hội trong $P_{i-1}$, và ở đầu trong $P_i$.

*Bước 3.* Cho $a$ và $c$ khác $b$, và lấy một bộ phiếu $Q$ trong đó người bỏ phiếu $i$ xếp $a$ trên $c$. Đổi $Q$ thành $Q'$: những người bỏ phiếu $j < i$ chuyển $b$ lên đầu, những người bỏ phiếu $j > i$ chuyển $b$ xuống cuối, và người bỏ phiếu $i$ chuyển $b$ đến vị trí ngay dưới $a$, để người bỏ phiếu $i$ có $a > b > c$. Thứ tự của $a$ và $c$ không thay đổi với người bỏ phiếu nào. Trong $Q'$, các phiếu về $\{a, b\}$ là các phiếu của $P_{i-1}$: những người bỏ phiếu trước $i$ xếp $b$ trên $a$, còn người bỏ phiếu $i$ và những người bỏ phiếu sau $i$ xếp $a$ trên $b$. Trong $P_{i-1}$, xã hội có $b$ ở cuối, nên xã hội xếp $a$ trên $b$, và trong $Q'$ cũng vậy. Các phiếu về $\{b, c\}$ trong $Q'$ là các phiếu của $P_i$, và ở đó xã hội có $b$ ở đầu. Vậy xã hội có $b$ trên $c$ trong $Q'$. Kết quả là một thứ tự xếp hạng, nên xã hội xếp $a$ trên $c$ trong $Q'$, và do đó trong $Q$, vì các phiếu về $\{a, c\}$ là như nhau. Đổi vai trò của $a$ và $c$: nếu người bỏ phiếu $i$ xếp $c$ trên $a$, thì xã hội cũng vậy. Vậy $f_{ac} = x_i$, theo quy ước của @cor:nstb-arrow-many.

*Bước 4.* Cho $a \ne b$, và lấy một ứng viên thứ ba $c$, ứng viên này tồn tại vì $m \ge 3$. Bước 2 và Bước 3 với $c$ thay cho $b$ cho một người bỏ phiếu $j$ với $f_{uw} = x_j$ với mọi cặp $\{u, w\}$ không chứa $c$. Cặp $\{a, b\}$ không chứa $c$, nên $f_{ab} = x_j$. Trong $P_{i-1}$ và $P_i$, xã hội lần lượt xếp $a$ trên $b$ và $b$ trên $a$, và các phiếu về $\{a, b\}$ chỉ khác nhau ở người bỏ phiếu $i$. Một quy tắc $x_j$ với $j \ne i$ sẽ cho cùng một kết quả ở cả hai bộ phiếu. Vậy $j = i$, và $f_{ab} = x_i$. Cùng với Bước 3, mọi cặp đều do người bỏ phiếu $i$ quyết định.
:::

::: solution exr:nstb-lean-one-bit
Sau khi mở định nghĩa, vế trái là một tổng của bốn số hạng theo `f b`, `f (!b)` và `f (!!b)`. Bổ đề `Bool.not_not` biến `!!b` thành `b`. Khi đó cả hai vế đều tuyến tính theo `f b` và `f (!b)`, với các hệ số $\frac{1 + \rho\sigma}{2}$ và $\frac{1 - \rho\sigma}{2}$, và `ring` kết thúc chứng minh.

```lean
import Mathlib.Tactic

noncomputable def T (ρ : ℝ) (f : Bool → ℝ) (b : Bool) : ℝ := (1 + ρ) / 2 * f b + (1 - ρ) / 2 * f (!b)

theorem T_comp (ρ σ : ℝ) (f : Bool → ℝ) (b : Bool) : T ρ (T σ f) b = T (ρ * σ) f b := by
  simp only [T, Bool.not_not]
  ring
```
:::
