---
title: Bất đẳng thức Janson
source: content/D4-probabilistic-method/09-janson/02-jsn-janson.md
source_hash: "d9fdfebd"
translator: agent
reviewed_by: ""
---

Cận trên trả giá cho các cặp phụ thuộc bằng số hạng $\Delta/2$ trong số mũ. Khi $\Delta$ nhỏ so với $\mu$, hai phía của ước lượng gặp nhau.

## Bất đẳng thức

Định lý sau đây là **bất đẳng thức Janson**. Chứng minh dưới đây là của R. Boppana và J. Spencer [@boppanaspencer1989]. Nó lấy điều kiện theo các biến cố đứng trước và dùng bất đẳng thức Harris lần lượt cho từng biến cố.

::: theorem thm:jsn-janson (Bất đẳng thức Janson) {lean="none: Janson's inequality is not in Mathlib; the proof uses Harris and conditional probabilities"}
Trong khung cảnh của @def:jsn-setting,
$$ \mathbb{P}\Big( \bigcap_{i=1}^{m} A_i^c \Big) \le e^{-\mu + \Delta/2} . $$ {#eq:jsn-janson}
:::

::: proof
Với $m = 0$, cả hai vế đều bằng $1$. Cho $m \ge 1$, và với $1 \le i \le m + 1$ đặt $C_i = \bigcap_{j < i} A_j^c$, để $C_1$ là toàn bộ không gian và $C_{m+1}$ là biến cố trong định lý. Nếu có $\mathbb{P}(C_i) = 0$ thì $\mathbb{P}(C_{m+1}) = 0$, vì $C_{m+1} \subseteq C_i$. Vậy ta giả sử mọi $\mathbb{P}(C_i) > 0$. Ta chứng minh rằng với mỗi $i \le m$,
$$ \mathbb{P}(A_i \mid C_i) \ge \mathbb{P}(A_i) - \sum_{j < i, \, j \sim i} \mathbb{P}(A_i \cap A_j) . $$ {#eq:jsn-step}
Nếu $\mathbb{P}(A_i) = 0$ thì vế phải không quá $0$, và @eq:jsn-step đúng. Giả sử $\mathbb{P}(A_i) > 0$. Tách $C_i = D \cap I$, trong đó $D = \bigcap_{j < i, \, j \sim i} A_j^c$ và $I = \bigcap_{j < i, \, j \not\sim i} A_j^c$. Khi đó $\mathbb{P}(I) \ge \mathbb{P}(C_i) > 0$, và
$$ \mathbb{P}(A_i \mid C_i) = \frac{\mathbb{P}(A_i \cap D \cap I)}{\mathbb{P}(D \cap I)} \ge \frac{\mathbb{P}(A_i \cap D \cap I)}{\mathbb{P}(I)} . $$
Biến cố $I$ chỉ phụ thuộc vào các điểm nằm ngoài $B_i$, còn $A_i$ chỉ phụ thuộc vào các điểm của $B_i$, nên $\mathbb{P}(A_i \cap I) = \mathbb{P}(A_i) \, \mathbb{P}(I)$. Do đó vế phải bằng $\mathbb{P}(A_i) \, \mathbb{P}(D \cap I \mid A_i) / \mathbb{P}(I \mid A_i)$.

Khi biết $A_i$, tập $R$ chứa các điểm của $B_i$ với xác suất $1$, và chứa mỗi điểm $x$ khác với xác suất $p_x$, một cách độc lập. Vậy phân phối có điều kiện của $R$ là độ đo tích với $p'_x = 1$ khi $x \in B_i$ và $p'_x = p_x$ trong trường hợp còn lại. Theo độ đo này, $D$ và $I$ là giao của các biến cố giảm, nên chúng là các tập dưới. Theo @thm:corr-harris, $\mathbb{P}(D \cap I \mid A_i) \ge \mathbb{P}(D \mid A_i) \, \mathbb{P}(I \mid A_i)$. Vậy
$$ \mathbb{P}(A_i \mid C_i) \ge \mathbb{P}(A_i) \, \mathbb{P}(D \mid A_i) \ge \mathbb{P}(A_i) \Big( 1 - \sum_{j < i, \, j \sim i} \mathbb{P}(A_j \mid A_i) \Big) , $$
theo cận hợp cho $D^c$. Đây chính là @eq:jsn-step.

Bây giờ $\mathbb{P}(C_{i+1}) = \mathbb{P}(C_i) \big( 1 - \mathbb{P}(A_i \mid C_i) \big)$. Theo @eq:jsn-step và $1 + x \le e^x$,
$$ \mathbb{P}(C_{m+1}) = \prod_{i=1}^{m} \big( 1 - \mathbb{P}(A_i \mid C_i) \big) \le \exp\Big( -\sum_{i=1}^{m} \mathbb{P}(A_i) + \sum_{i=1}^{m} \sum_{j < i, \, j \sim i} \mathbb{P}(A_i \cap A_j) \Big) . $$
Mỗi cặp không thứ tự $\{i, j\}$ với $i \sim j$ xuất hiện một lần trong tổng kép và hai lần trong $\Delta$. Vậy số mũ bằng $-\mu + \Delta/2$.
:::

Việc lấy điều kiện theo các biến cố độc lập đứng trước không tốn gì, còn các biến cố phụ thuộc đứng trước làm giảm xác suất có điều kiện của $A_i$ không quá cận hợp của chúng. Số hạng $\Delta/2$ là cần thiết. Với $B_1 = B_2 = \{1\}$ và $p_1 = 1/2$, hai biến cố bằng nhau, với $\mu = 1$ và $\Delta = 1$. Xác suất để không biến cố nào xảy ra là $1/2$, lớn hơn $e^{-\mu} \approx 0.37$ và nhỏ hơn $e^{-1/2} \approx 0.61$.

Cùng với @eq:jsn-harris, định lý cho ta hai phía. Nếu mọi $\mathbb{P}(A_i) \le \varepsilon < 1$ thì
$$ e^{-\mu / (1 - \varepsilon)} \le \mathbb{P}\Big( \bigcap_{i=1}^{m} A_i^c \Big) \le e^{-\mu + \Delta/2} . $$ {#eq:jsn-two-sides}
Vậy với một dãy các họ biến cố có $\varepsilon \to 0$ và $\Delta = o(\mu)$, lôgarit của xác suất bằng $-(1 + o(1)) \mu$.

::: proposition prop:jsn-triangle-free (Không có tam giác trong G(n, p)) {lean="none: rests on thm:jsn-janson"}
Cho $n \ge 3$, gọi $X$ là số tam giác của $G(n, p)$, và đặt $\mu = \binom{n}{3} p^3$, $\Delta = 3 (n - 3) p^2 \mu$.

1. Nếu $0 \le p < 1$ thì $e^{-\mu / (1 - p^3)} \le \mathbb{P}(X = 0) \le e^{-\mu + \Delta/2}$. Vậy nếu $p > 0$ và $p \, n^{1/2} \to 0$ thì $\ln \mathbb{P}(X = 0) = -(1 + o(1)) \mu$.
2. Nếu $3 (n - 3) p^2 \ge 1$ thì $(1 - p)^{\binom{n}{2}} \le \mathbb{P}(X = 0) \le e^{-n^2 p / 36}$.
:::

::: proof
1. Đây là @eq:jsn-two-sides áp dụng cho @ex:jsn-triangles, với $\varepsilon = p^3$. Nếu $p \, n^{1/2} \to 0$ thì $\Delta / \mu = 3 (n - 3) p^2 \to 0$ và $p^3 \to 0$.
2. Đồ thị không có cạnh nào thì không có tam giác, và điều này cho cận dưới. Điều kiện nói rằng $\Delta \ge \mu$, và $\mu > 0$. Vậy @thm:jsn-extended dưới đây cho $\mathbb{P}(X = 0) \le e^{-\mu^2/(2\Delta)}$, với
$$ \frac{\mu^2}{2 \Delta} = \frac{\mu}{6 (n - 3) p^2} = \frac{n (n - 1)(n - 2) \, p}{36 (n - 3)} \ge \frac{n^2 p}{36} , $$
vì $(n - 1)(n - 2) \ge n (n - 3)$.
:::

Tại $p = c/n$, các cận của phần 1 dần tới $e^{-c^3/6}$, giới hạn trong @prop:gnp-cycles-poisson. Với $3(n - 3)p^2 \ge 1$ và $p \le 1/2$, cả hai cận của phần 2 đều là $e^{-\Theta(n^2 p)}$, vì ở đó $\ln(1 - p) \ge -2p$. Vậy bậc của $-\ln \mathbb{P}(X = 0)$ đổi từ $n^3 p^3$ sang $n^2 p$ ở gần $p = n^{-1/2}$.

## Các cận và các ước lượng

Một chương trình tính cả hai cận cho các tam giác từ các công thức của @ex:jsn-triangles.

::: algorithm alg:jsn-bounds (Các cận Harris và Janson cho tam giác)
1. tính $\mu = \binom{n}{3} p^3$ và $\Delta = 3(n - 3) p^2 \mu$, cả hai bằng $0$ khi $n < 3$
2. tính cận dưới $(1 - p^3)^{\binom{n}{3}}$ dưới dạng $\exp\big(\binom{n}{3} \ln(1 - p^3)\big)$, dùng một hàm tính $\ln(1 + x)$ vẫn chính xác khi $x$ nhỏ
3. tính cận trên là số nhỏ nhất trong $1$ và $e^{-\mu + \Delta/2}$, và thêm cả $e^{-\mu^2/(2\Delta)}$ nếu $\Delta \ge \mu > 0$
4. trả về hai cận
:::

```go file=examples/D4/janson/janson.go region=bounds
mu, delta := TriangleMuDelta(n, p)
harris = 1.0
if n >= 3 {
    // math.Log1p keeps the bound accurate when p^3 is tiny; at p = 1 it gives -Inf and harris = 0.
    harris = math.Exp(binom(n, 3) * math.Log1p(-p*p*p))
}
janson = math.Min(1, math.Exp(-mu+delta/2))
if delta >= mu && mu > 0 {
    janson = math.Min(janson, math.Exp(-mu*mu/(2*delta)))
}
```

Với $G(6, 1/2)$, chương trình cho $0.0692$ và $0.574$, hai bên giá trị chính xác $0.177$. Ở đây $e^{-\mu + \Delta/2} \approx 1.37$ không cho thông tin gì, và cận $0.574$ đến từ dạng mở rộng dưới đây. Với $G(100, 0.03)$, các cận là $0.0127$ và $0.0225$. @fig:jsn-bounds chia các cận và các ước lượng cho $e^{-\mu}$. Phép kiểm thử của gói rút $20000$ mẫu cho mỗi giá trị trong mười giá trị của $p$, mỗi giá trị với hạt giống riêng, và kiểm tra rằng mỗi ước lượng nằm giữa hai cận với sai lệch không quá ba lần sai số chuẩn.

::: figure fig:jsn-bounds {fig=d4-jsn-bounds width=1}
Cận Harris (xám) và cận Janson (xanh lam) cho xác suất để $G(100, p)$ không có tam giác, cùng các ước lượng của @fig:jsn-opening (hạt giống 2026) với các thanh dài hai lần sai số chuẩn, tất cả đều chia cho $e^{-\mu}$. Cận Harris luôn cách $1$ không quá $0.001$. Tại $pn = 3$, ước lượng bằng $1.50$ lần và cận Janson bằng $1.77$ lần $e^{-\mu}$. Các ước lượng tại $pn = 0.3$, $0.9$ và $1.8$ nằm trên cận Janson không quá $1.1$ lần sai số chuẩn.
:::

## Dạng mở rộng

Khi $\Delta \ge \mu$, cận $e^{-\mu + \Delta/2}$ ít nhất bằng $e^{-\mu/2}$, và khi $\Delta \ge 2\mu$ nó ít nhất bằng $1$. Một họ biến cố nhỏ hơn có $\Delta$ nhỏ hơn, và một cách chọn họ con thích hợp cho một cận có ích.

::: theorem thm:jsn-extended (Bất đẳng thức Janson mở rộng) {lean="none: rests on thm:jsn-janson"}
Trong khung cảnh của @def:jsn-setting, giả sử $\Delta \ge \mu > 0$. Khi đó
$$ \mathbb{P}\Big( \bigcap_{i=1}^{m} A_i^c \Big) \le e^{-\mu^2 / (2 \Delta)} . $$ {#eq:jsn-extended}
:::

::: proof
Với một tập $S \subseteq [m]$, đặt $\mu_S = \sum_{i \in S} \mathbb{P}(A_i)$, và gọi $\Delta_S$ là tổng của $\mathbb{P}(A_i \cap A_j)$ trên các cặp có thứ tự $i, j \in S$ với $i \sim j$. Các biến cố $A_i$ với $i \in S$ vẫn nằm trong khung cảnh của @def:jsn-setting. Theo @thm:jsn-janson,
$$ \mathbb{P}\Big( \bigcap_{i=1}^{m} A_i^c \Big) \le \mathbb{P}\Big( \bigcap_{i \in S} A_i^c \Big) \le e^{-\mu_S + \Delta_S / 2} . $$
Bây giờ cho $S$ ngẫu nhiên, mỗi $i$ thuộc $S$ với xác suất $q \in [0, 1]$, một cách độc lập. Một chỉ số thuộc $S$ với xác suất $q$, và một cặp $i \ne j$ với xác suất $q^2$, nên $\mathbb{E}[\mu_S - \Delta_S/2] = q \mu - q^2 \Delta / 2$. Có một tập $S$ với $\mu_S - \Delta_S/2$ ít nhất bằng trung bình này. Chọn $q = \mu / \Delta$, một số thuộc $(0, 1]$. Khi đó $q \mu - q^2 \Delta/2 = \mu^2/\Delta - \mu^2/(2\Delta) = \mu^2/(2\Delta)$.
:::

Gộp hai dạng lại, với $\mu > 0$ ta có
$$ \mathbb{P}\Big( \bigcap_{i=1}^{m} A_i^c \Big) \le \exp\Big( -\frac12 \min\Big( \mu, \frac{\mu^2}{\Delta} \Big) \Big) , $$ {#eq:jsn-combined}
trong đó $\mu^2/\Delta$ được hiểu là $+\infty$ khi $\Delta = 0$. Thật vậy, khi $\Delta < \mu$, số mũ trong @eq:jsn-janson không quá $-\mu/2$.

::: example ex:jsn-k4 (Không có bản sao của $K_4$ trong $G(100, p)$)
Gọi $B_S$ là sáu cặp đỉnh của một tập $S$ gồm $4$ đỉnh. Hai tập $4$ đỉnh phụ thuộc nhau khi chúng có chung $2$ hoặc $3$ đỉnh, và khi đó hợp của chúng chứa $11$ hoặc $9$ cạnh. Do đó
$$ \mu = \binom{n}{4} p^6 , \qquad \Delta = \binom{n}{4} \Big( 6 \binom{n - 4}{2} p^{11} + 4 (n - 4) p^9 \Big) . $$
Với $n = 100$ và $p = 0.1$, ta được $\mu = 3.92$ và $\Delta = 2.58$, và cận Janson là $e^{-2.63}$. Tại $p = 0.1114$, hai tổng bằng nhau. Với $p$ lớn hơn, cận $e^{-\mu + \Delta/2}$ quay đầu đi lên, và vượt qua $1$ tại $p = 0.132$. Tại $p = 0.3$ ta có $\mu = 2859$, và dạng mở rộng cho $e^{-18.6}$. @fig:jsn-extended cho thấy ba cận theo $p$.
:::

::: figure fig:jsn-extended {fig=d4-jsn-extended width=1}
Lôgarit tự nhiên của ba cận cho xác suất để $G(100, p)$ không có bản sao nào của $K_4$. Cận Janson (xanh lam) đạt giá trị nhỏ nhất, khoảng $-3.95$, gần $p = 0.117$, và vượt qua $0$ tại $p = 0.132$. Dạng mở rộng (cam) bắt đầu từ chỗ $\Delta = \mu$, tại đường nét đứt $p = 0.1114$, và giảm xuống $-18.6$ tại $p = 0.3$. Cận dưới Harris (xám) xuống dưới $-20$ trước $p = 0.14$.
:::

Với $p$ lớn, số hạng $6 \binom{n-4}{2} p^{11}$ trội trong $\Delta$, và $\mu^2 / \Delta$ xấp xỉ $n^2 p / 72$. Cận dưới Harris xấp xỉ $e^{-\mu}$, với $\mu$ có bậc $n^4 p^6$. Vậy với $K_4$, hai phía cách xa nhau khi $p$ lớn. Với tam giác, phần 2 của @prop:jsn-triangle-free cho thấy dạng mở rộng cho đúng bậc.

::: check chk:jsn-janson
1. Chứng minh của @thm:jsn-janson dùng tính độc lập của $A_i$ và $I$ ở đâu?
2. Hãy kiểm tra @eq:jsn-janson với $\Omega = \{1, 2, 3\}$, mọi $p_x = 1/2$, $B_1 = \{1, 2\}$ và $B_2 = \{2, 3\}$.
3. Với $q$ nào thì chứng minh của @thm:jsn-extended cho $e^{-\mu + \Delta/2}$?
:::
