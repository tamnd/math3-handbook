---
title: "Các dãy nhạy với nhiễu"
source: content/D9-boolean-functions/04-noise-stability/08-nstb-sequences.md
source_hash: "435a7a33"
translator: agent
reviewed_by: ""
---

Một hàm riêng lẻ có một độ ổn định với nhiễu nào đó. Để nói về các quy tắc chống lại được nhiễu, hay các quy tắc mất hết thông tin của chúng dưới nhiễu, ta cần một dãy hàm với ngày càng nhiều bit. Năm 1999, Benjamini, Kalai và Schramm đưa ra các khái niệm này để nghiên cứu mô hình thấm.

::: definition def:nstb-sensitive (Dãy nhạy với nhiễu và dãy ổn định với nhiễu) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Cho $f_m \colon \{-1, 1\}^{n_m} \to \{-1, 1\}$ với $m = 1, 2, \dots$, và cho $(x, y)$ là một cặp đầu vào tương quan với hệ số $\rho$ trên $\{-1, 1\}^{n_m}$.

1. Dãy này *nhạy với nhiễu* nếu $\operatorname{Cov}(f_m(x), f_m(y)) \to 0$ khi $m \to \infty$, với mỗi $\rho \in (0, 1)$.
2. Dãy này *ổn định với nhiễu* nếu $\sup_m \operatorname{NS}_\delta[f_m] \to 0$ khi $\delta \to 0$.
:::

Cả $x$ và $y$ đều có phân phối đều, nên $\mathbb{E}[f_m(x)] = \mathbb{E}[f_m(y)] = \hat{f}_m(\emptyset)$, và theo @eq:nstb-stability,
$$ \operatorname{Cov}(f_m(x), f_m(y)) = \operatorname{Stab}_\rho[f_m] - \hat{f}_m(\emptyset)^2 = \sum_{k \ge 1} \rho^k W^k[f_m] . $$ {#eq:nstb-covariance}
Vậy một dãy nhạy với nhiễu làm cho $f_m(y)$ gần như độc lập với $f_m(x)$, dù nhiễu nhỏ đến đâu. Viết $W^{[1, k]}[f] = \sum_{j=1}^{k} W^j[f]$ và $W^{> k}[f] = \sum_{j > k} W^j[f]$.

::: proposition prop:nstb-sensitive (Độ nhạy và các trọng lượng) {lean="none: planned for Math3/D9/Ch04Noise.lean, which is not written yet"}
Cho $(f_m)$ là một dãy hàm Boole.

1. Dãy này nhạy với nhiễu khi và chỉ khi $W^{[1, k]}[f_m] \to 0$ khi $m \to \infty$, với mỗi $k \ge 1$.
2. Dãy này ổn định với nhiễu khi và chỉ khi với mỗi $\varepsilon > 0$ tồn tại một $k$ sao cho $W^{> k}[f_m] \le \varepsilon$ với mọi $m$.
:::

::: proof
*Phần 1.* Cố định $\rho \in (0, 1)$. Mọi số hạng của @eq:nstb-covariance đều không âm. Nếu dãy nhạy với nhiễu, thì $\rho^k W^{[1, k]}[f_m] \le \operatorname{Cov}(f_m(x), f_m(y)) \to 0$, nên $W^{[1, k]}[f_m] \to 0$. Ngược lại, các số hạng với $j > k$ có tổng không vượt quá $\rho^{k+1}$, vì tổng các trọng lượng bằng $1$. Vậy hiệp phương sai không vượt quá $W^{[1, k]}[f_m] + \rho^{k+1}$, và giới hạn trên của nó khi $m \to \infty$ không vượt quá $\rho^{k+1}$. Điều này đúng với mỗi $k$, nên giới hạn bằng $0$.

*Phần 2.* Giả sử điều kiện được thỏa. Cho $\varepsilon > 0$, và lấy số $k$ tương ứng; ta có thể lấy $k \ge 1$. Với $0 < \delta \le \frac{1}{2}$ và $j \ge 1$, bất đẳng thức Bernoulli cho $1 - (1 - 2\delta)^j \le 2 j \delta$. Theo @eq:nstb-sensitivity, khi tách riêng các số hạng $j \le k$ và $j > k$,
$$ \operatorname{NS}_\delta[f_m] \le \frac{1}{2} \big( 2 k \delta + W^{> k}[f_m] \big) \le k \delta + \frac{\varepsilon}{2} \quad \text{với mọi } m . $$
Vậy $\sup_m \operatorname{NS}_\delta[f_m] \le \varepsilon$ với $\delta \le \varepsilon / (2k)$. Ngược lại, giả sử dãy ổn định với nhiễu. Cho $\varepsilon > 0$, và lấy $\delta \in (0, \frac{1}{2}]$ với $\operatorname{NS}_\delta[f_m] \le \frac{\varepsilon}{4}$ với mọi $m$. Cho $k \ge \frac{1}{2\delta}$. Với $j > k$, $(1 - 2\delta)^j \le e^{-2\delta j} \le e^{-1} < \frac{1}{2}$, nên mỗi số hạng như vậy của @eq:nstb-sensitivity ít nhất bằng $\frac{1}{4} W^j[f_m]$. Vậy $\frac{1}{4} W^{> k}[f_m] \le \operatorname{NS}_\delta[f_m] \le \frac{\varepsilon}{4}$.
:::

Vậy một dãy nhạy với nhiễu đẩy trọng lượng của nó ra khỏi mỗi tập bị chặn gồm các mức $1, \dots, k$. Một dãy ổn định với nhiễu giữ trọng lượng của nó trên một tập bị chặn gồm các mức, đều theo $m$. Một dãy có $\operatorname{Var}[f_m] = 1 - \hat{f}_m(\emptyset)^2$ bị chặn dưới bởi một số dương không thể có cả hai tính chất. Sau đây là các ví dụ chính.

1. Các hàm độc tài ổn định với nhiễu, và các hàm đa số cũng vậy, theo @thm:nstb-peres: $\operatorname{NS}_\delta[\mathrm{Maj}_n] \le \sqrt{3\delta/2}$ với mọi $n$. Chúng không nhạy với nhiễu, vì $W^1[\mathrm{Maj}_n] \to \frac{2}{\pi}$.
2. Các hàm chẵn lẻ $\chi_{[m]}$ nhạy với nhiễu, vì $W^{[1, k]}[\chi_{[m]}] = 0$ với $m > k$. Chúng không ổn định với nhiễu, vì $\operatorname{NS}_\delta[\chi_{[m]}] = \frac{1}{2}(1 - (1 - 2\delta)^m) \to \frac{1}{2}$.

Hai ví dụ tiếp theo là các hàm tăng, giống như hàm đa số. Các hàm bộ lạc gần cân bằng, và hàm đa số đệ quy cân bằng. Nhưng cả hai đều nhạy với nhiễu.

::: example ex:nstb-tribes (Các hàm bộ lạc nhạy với nhiễu)
Cho $f_w = \mathrm{Tribes}_{w, s}$ với $s = s_w$ như trong @prop:infl-tribes, và cho $(x, y)$ là một cặp đầu vào tương quan với hệ số $\rho$, với $0 < \rho < 1$. Đặt $p = 2^{-w}$ và $P = (1 - p)^s = \Pr[f_w = 1]$, theo @eq:infl-tribes. Một bộ lạc có tất cả các bit bằng $-1$ trong cả $x$ và $y$ với xác suất $q = (\frac{1 + \rho}{4})^w$, theo @eq:nstb-correlated. Vậy theo nguyên lý bao hàm và loại trừ, một bộ lạc có tất cả các bit bằng $-1$ trong $x$ hoặc trong $y$ với xác suất $2p - q$. Các bộ lạc là độc lập, nên $f_w(x) = f_w(y) = 1$ với xác suất $A = (1 - 2p + q)^s$. Một phép đếm ngắn cho $\operatorname{Cov}(f_w(x), f_w(y)) = 4A - 4P^2$, và $P^2 = (1 - 2p + p^2)^s$. Vì $q \ge p^2$ và $u^s - v^s \le s(u - v)$ với $0 \le v \le u \le 1$,
$$ \begin{aligned} 0 \le \operatorname{Cov}(f_w(x), f_w(y)) &\le 4 s (q - p^2) \\ &\le 4 s p \Big( \frac{1 + \rho}{2} \Big)^w \le 4 \ln 2 \, \Big( \frac{1 + \rho}{2} \Big)^w , \end{aligned} $$
theo phần 1 của @prop:infl-tribes. Số này dần tới $0$, nên các hàm bộ lạc nhạy với nhiễu. Một chương trình tính $4A - 4P^2$ tại $\rho = \frac{1}{2}$:

| $w$ | $2$ | $6$ | $10$ | $14$ | $18$ |
| --- | --- | --- | --- | --- | --- |
| $\operatorname{Cov}$ | $0.376$ | $0.122$ | $0.039$ | $0.0124$ | $0.0039$ |

Mỗi lần $w$ tăng thêm $4$, giá trị này giảm đi khoảng $3$ lần, gần với $(\frac{4}{3})^4 = 3.16$.
:::

::: example ex:nstb-recursive (Hàm đa số đệ quy)
Cho $R_h$ trên $3^h$ bit là hàm đa số đệ quy của @exr:infl-recursive-majority, với $R_0(x_1) = x_1$. Mỗi $R_h$ là hàm lẻ, nên trung bình của nó bằng $0$. Cho $(x, y)$ là một cặp đầu vào tương quan với hệ số $\rho$. Cho $x^{(1)}, x^{(2)}, x^{(3)}$ là ba khối gồm $3^{h-1}$ bit của $x$. Chúng không có bit chung nào. Vậy các cặp $(R_{h-1}(x^{(j)}), R_{h-1}(y^{(j)}))$ của ba khối là độc lập. Mỗi cặp có các giá trị với phân phối đều và có hệ số tương quan $\operatorname{Stab}_\rho[R_{h-1}]$, nên nó là một cặp đầu vào tương quan trên một bit. Theo @ex:nstb-majority-three,
$$ \operatorname{Stab}_\rho[R_h] = \varphi(\operatorname{Stab}_\rho[R_{h-1}]) , \qquad \varphi(t) = \frac{3t + t^3}{4} . $$
Với $0 < t < 1$, ta có $0 < \varphi(t) < t$, vì $\varphi(t) - t = (t^3 - t)/4$. Vậy các giá trị giảm dần tới một điểm bất động của $\varphi$ trong $[0, \rho)$. Các điểm bất động là $0$ và $\pm 1$, nên $\operatorname{Stab}_\rho[R_h] \to 0$, và hàm đa số đệ quy nhạy với nhiễu. Một chương trình cho các giá trị tại $\rho = 0.8$, tức là $\delta = 0.1$:

| $h$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- |
| $\operatorname{Stab}_{0.8}[R_h]$ | $0.728$ | $0.64246$ | $0.54814$ | $0.45227$ |
| $\operatorname{NS}_{0.1}[R_h]$ | $0.136$ | $0.17877$ | $0.22593$ | $0.27386$ |

Các giá trị chính xác với $h = 2$ là $\frac{1254799}{1953125}$ và $\frac{349163}{1953125}$.
:::

::: example ex:nstb-neither (Một dãy không thuộc loại nào)
Đặt $f_m(x) = x_1$ nếu $x_2 = 1$, và $f_m(x) = x_3 x_4 \cdots x_{m+2}$ nếu $x_2 = -1$. Khi đó $f_m = \frac{1}{2}(x_1 + x_1 x_2 + \chi_P - x_2 \chi_P)$ với $\chi_P = x_3 \cdots x_{m+2}$. Mỗi số hạng trong bốn số hạng có trọng lượng $\frac{1}{4}$, ở các mức $1$, $2$, $m$ và $m + 1$. Theo phần 1 của @prop:nstb-sensitive, dãy này không nhạy với nhiễu, vì $W^1[f_m] = \frac{1}{4}$ với $m \ge 2$. Theo phần 2, nó không ổn định với nhiễu, vì $W^{> k}[f_m] \ge \frac{1}{2}$ với $m > k$.
:::

::: remark rem:nstb-least-stable (Hàm đa số có phải là nửa không gian kém ổn định nhất không?)
@ex:nstb-weighted cho một nửa không gian ổn định hơn $\mathrm{Maj}_5$. Benjamini, Kalai và Schramm đã phỏng đoán rằng hàm đa số luôn kém ổn định nhất: với $n$ lẻ, mọi hàm ngưỡng tuyến tính $f$ trên $n$ bit đều có $\operatorname{Stab}_\rho[f] \ge \operatorname{Stab}_\rho[\mathrm{Maj}_n]$ với mọi $\rho \in [0, 1]$. Sách của O'Donnell có nêu một phản ví dụ với $n = 5$ của Gopi và các cộng sự [@odonnell2014]. Jain đã đưa ra một nửa không gian trên $5$ bit có độ ổn định nhỏ hơn độ ổn định của $\mathrm{Maj}_5$ với $\rho$ nhỏ [@jain2017]. Năm 2026, Kamath, Kumar và Manurangsi nghiên cứu các nửa không gian có trung bình $0$ với $n \ge 5$ lẻ [@kamathkumarmanurangsi2026]. Phỏng đoán đúng với $\rho$ gần $1$ và sai với $\rho$ nhỏ hơn, và họ đã tìm ra ranh giới, chỉ còn một khoảng hở nhỏ. Theo bài báo của họ, Biswas và Sarkar đã chứng minh trường hợp $n \le 3$ vào năm 2023. Bài báo của Kamath, Kumar và Manurangsi là một bản thảo. Thay cho phỏng đoán này, O'Donnell đề xuất một dạng yếu hơn: $\operatorname{Stab}_\rho[f] \ge \frac{2}{\pi} \arcsin \rho$ với mọi nửa không gian $f$ và mọi $\rho \in [0, 1]$.
:::

Còn lại một câu hỏi: trọng lượng ở các bậc thấp giúp tìm $f$ từ các ví dụ như thế nào? Chương 5 trả lời câu hỏi này.

::: check chk:nstb-sequences

1. Dãy các hàm phản độc tài $-x_1$ có ổn định với nhiễu không?
2. Từ @eq:nstb-covariance, hãy chỉ ra rằng hiệp phương sai không âm với $\rho \in (0, 1)$.
3. Vì sao một dãy vừa nhạy với nhiễu vừa ổn định với nhiễu phải có $\operatorname{Var}[f_m] \to 0$?
:::
