---
title: Ước lượng phương sai, và các phép ghép cặp
source: content/C13-monte-carlo-methods/08-drift-minorization-coupling/09-drmc-batch-means.md
source_hash: "312667ec"
translator: agent
reviewed_by: ""
---

Định lý giới hạn trung tâm của @sec:drmc-chain-clt cho thanh sai số $1.96\,\sigma_\infty(f)/\sqrt n$ cho một trung bình theo xích, nhưng $\sigma^2_\infty(f)$ là một tổng của vô hạn hiệp phương sai và ta không biết nó. Mục này ước lượng nó từ cùng một lần chạy, và kết thúc bằng các phép ghép cặp, con đường kia dẫn tới các tốc độ của chương này.

## Trung bình theo lô

::: definition def:drmc-batch-means (Ước lượng trung bình theo lô) {lean="none: not in Mathlib"}
Đặt $Y_i = f(X_i)$ với $1 \le i \le n$, và cho $n = ab$ với các số nguyên $a \ge 2$ và $b \ge 1$. Các trung bình theo lô là $\bar Y_j = \frac1b \sum_{i = (j-1)b + 1}^{jb} Y_i$ với $1 \le j \le a$, và $\bar Y = \frac1a \sum_j \bar Y_j$. **Ước lượng trung bình theo lô** của $\sigma^2_\infty(f)$ là
$$ \hat\sigma^2_{BM} = \frac{b}{a - 1} \sum_{j=1}^a \bigl( \bar Y_j - \bar Y \bigr)^2 . $$
:::

Đây là [[batch-means-estimator|ước lượng trung bình theo lô]] của Flegal và Jones [@flegaljones2010, eq. (6)]. Ý tưởng là định lý giới hạn trung tâm ở thang $b$: mỗi $\sqrt b(\bar Y_j - \pi(f))$ gần với $\mathcal{N}(0, \sigma^2_\infty(f))$, và các lô cách xa nhau thì gần như độc lập. Vậy $\hat\sigma^2_{BM}$ gần với một phương sai mẫu của $a$ mẫu gần như độc lập từ phân phối này. Hai sai số cạnh tranh nhau. Một $b$ nhỏ để lại một độ chệch, vì các hiệp phương sai ở các độ trễ lớn hơn $b$ bị mất. Một số lô $a$ nhỏ để lại một phương sai lớn.

::: proposition prop:drmc-batch-means (Tính vững của trung bình theo lô, chỉ phát biểu) {lean="none: stated result; not in Mathlib"}
Cho xích xuất phát từ $\pi$ và ergodic hình học, cho $P(x, \cdot) \ge s(x) Q$ với một hàm đo được $s : E \to [0, 1]$ và một xác suất $Q$, và cho $\mathbb{E}_\pi|f|^{4 + \delta + \eta} < \infty$ với một $\delta > 0$ và một $\eta > 0$ nào đó. Cho $b_n \to \infty$ và $n/b_n \to \infty$, cả hai đều không giảm, và cho hằng số ngẫu nhiên của một nguyên lý bất biến mạnh cho $f$ có mômen bậc bốn hữu hạn [@flegaljones2010, eq. (14)]. Đặt $\alpha = 1/(4 + \delta)$.

1. Nếu $b_n^{-1} n^{2\alpha} (\log n)^3 \to 0$, thì $\mathbb{E}\bigl( \hat\sigma^2_{BM} - \sigma^2_\infty(f) \bigr)^2 \to 0$.
2. Nếu $b_n^{-1} n^{1/2 + \alpha} (\log n)^{3/2} \to 0$, thì $\frac{n}{b_n} \operatorname{Var}(\hat\sigma^2_{BM}) \to 2\sigma^4_\infty(f)$.
:::

Đây là Theorem 3 và Theorem 4 của Flegal và Jones [@flegaljones2010]. Họ cũng dẫn một khai triển của độ chệch, $b \, (\mathbb{E}\hat\sigma^2_{BM} - \sigma^2_\infty) \to \Gamma = -2\sum_{k \ge 1} k\gamma_k$, cho các xích ergodic đều [@flegaljones2010, eq. (8)]. Độ chệch và phương sai cùng nhau cho một sai số bình phương trung bình vào khoảng $\Gamma^2/b^2 + 2b\sigma^4_\infty/n$, và sai số này nhỏ nhất khi $b$ tỉ lệ với $n^{1/3}$ [@flegaljones2010, Section 3.2]. Trong các ví dụ của họ, $b = \lfloor n^{1/2} \rfloor$ cho kết quả tốt, và họ khuyên dùng mặc định một ước lượng phương sai phổ với cửa sổ Tukey-Hanning và cùng $b$ đó [@flegaljones2010, Section 4.3].

Với AR(1) với $\rho = 0.9$ và $f(x) = x$, ta có $\gamma_k = \rho^k$, nên $\sigma^2_\infty = 19$ và $\Gamma = -2\rho/(1 - \rho)^2 = -180$. Chương trình chạy $20$ xích độ dài $n = 10^6$ xuất phát từ $\pi$, với các hạt giống từ $(2026, 890)$ đến $(2026, 909)$. Khi $b$ không chia hết $n$, chương trình dùng $ab$ giá trị đầu tiên, với $a = \lfloor n/b \rfloor$. Với mỗi $b$, chương trình cho trung bình của $20$ ước lượng, kèm sai số chuẩn của nó, và độ lệch chuẩn của chúng.

| $b$ | trung bình (sai số chuẩn) | độ lệch chuẩn | $19 - 180/b$ | $19\sqrt{2b/n}$ |
| --- | --- | --- | --- | --- |
| $10$ | $7.28$ $(0.01)$ | $0.05$ | $1.00$ | $0.08$ |
| $30$ | $13.27$ $(0.03)$ | $0.13$ | $13.00$ | $0.15$ |
| $100$ | $17.21$ $(0.05)$ | $0.24$ | $17.20$ | $0.27$ |
| $300$ | $18.49$ $(0.10)$ | $0.45$ | $18.40$ | $0.47$ |
| $1000$ | $18.89$ $(0.20)$ | $0.89$ | $18.82$ | $0.85$ |
| $3000$ | $19.07$ $(0.24)$ | $1.06$ | $18.94$ | $1.47$ |
| $10000$ | $19.17$ $(0.63)$ | $2.80$ | $18.98$ | $2.69$ |

@fig:drmc-batch-means vẽ bảng này. Với xích này, ta biết chính xác trung bình của ước lượng. Đặt $V_m = m \operatorname{Var}_\pi\bigl( \frac1m \sum_{i=1}^m X_i \bigr) = 1 + 2\sum_{1 \le k < m} (1 - k/m) \rho^k$. Một tổng cấp số nhân cho $V_m = 19 - 180(1 - 0.9^m)/m$ với $\rho = 0.9$. Vì $\pi(f) = 0$, nên $\sum_j (\bar Y_j - \bar Y)^2 = \sum_j \bar Y_j^2 - a \bar Y^2$, do đó $\mathbb{E}\hat\sigma^2_{BM} = \frac{b}{a - 1} \bigl( a V_b/b - V_{ab}/b \bigr) = V_b - (V_{ab} - V_b)/(a - 1)$. Với $n = 10^6$, số hạng cuối nhỏ hơn $0.0002$ với mọi $b$ trong bảng. Vậy trung bình chính xác là $19 - 180(1 - 0.9^{b})/b$ đến độ chính xác của bảng, và nó khác khai triển $19 - 180/b$ một lượng $180 \cdot 0.9^{b}/b$. Số hạng này nhỏ hơn $10^{-3}$ với $b \ge 100$, và tại đó khai triển độ chệch khớp trong phạm vi hai sai số chuẩn, mặc dù AR(1) không ergodic đều. Với $b = 30$, khai triển thấp hơn $0.27$, khoảng chín sai số chuẩn. Trung bình chính xác $19 - 6(1 - 0.9^{30}) = 13.25$ giải thích khoảng chênh này, vì khai triển bỏ qua $180 \cdot 0.9^{30}/30 = 0.25$. Với $b = 10$, khai triển thất bại. Nó dự đoán $1.00$, nhưng trung bình chính xác $19 - 180(1 - 0.9^{b})/b$ là $7.28$, vì số hạng bị bỏ qua $180 \cdot 0.9^{b}/b$ không nhỏ. Ước lượng vẫn thấp hơn $19$ rất nhiều. Các độ lệch chuẩn khớp một cách thô với $19\sqrt{2b/n}$. Trong các $b \ge 30$, trường hợp xấu nhất là $b = 3000$, và một độ lệch chuẩn tính từ $20$ lần chạy tự nó cũng không chắc chắn. Quy tắc $b = \lfloor n^{1/2} \rfloor = 1000$ gần với giá trị $b^* = (\Gamma^2 n/\sigma^4_\infty)^{1/3} = 448$ làm cực tiểu sai số bình phương trung bình xấp xỉ.

::: figure fig:drmc-batch-means {fig=c13-drmc-batch-means width=0.85}
Các ước lượng trung bình theo lô của $\sigma^2_\infty = 19$ cho AR(1) với $\rho = 0.9$ và $n = 10^6$, theo cỡ lô $b$ trên thang lôgarit. Chấm tròn: trung bình của $20$ lần chạy, với các thanh dài hai độ lệch chuẩn của một lần chạy. Nét đứt: khai triển độ chệch $19 - 180/b$. Nét chấm: giá trị đúng $19$.
:::

*Cỡ mẫu hiệu dụng.* Một trung bình của $n$ mẫu độc lập từ $\pi$ có phương sai $\operatorname{Var}_\pi f / n$; trung bình theo xích có phương sai vào khoảng $\sigma^2_\infty(f)/n$. Vậy xích có giá trị bằng $n \operatorname{Var}_\pi f / \sigma^2_\infty(f)$ mẫu độc lập, và số này là *cỡ mẫu hiệu dụng* của nó. Với AR(1) với $\rho = 0.9$, số này là $n/19 = 0.0526\,n$. Với bộ lấy mẫu Gibbs của phân phối chuẩn hai chiều chuẩn tắc với hệ số tương quan $\rho$, Mục 7.5 đã chỉ ra rằng tọa độ thứ nhất là một xích AR(1) với hệ số $\rho^2$. Vậy $\sigma^2_\infty = (1 + \rho^2)/(1 - \rho^2) = 9.5263$ với $\rho = 0.9$, và cỡ mẫu hiệu dụng là $0.1050\,n$. Phương pháp trung bình theo lô với $b = 1000$ trên $20$ xích độ dài $10^6$, với các hạt giống từ $(2026, 910)$ đến $(2026, 929)$, cho $9.32$, và độ phân tán của $20$ lần chạy cho sai số chuẩn $0.11$. Lý thuyết cho sai số chuẩn $9.5263\sqrt{2 \cdot 1000/10^6}/\sqrt{20} = 0.095$. Khai triển với $\Gamma = -2 \cdot 0.81/0.19^2 = -44.9$ cho trung bình $9.5263 - 44.9/1000 = 9.48$. Vậy ước lượng thấp hơn $1.7$ sai số chuẩn lý thuyết, một độ lệch không hiếm gặp.

## Các phép ghép cặp

Một phép ghép cặp của hai xích với hạch $P$ là một cặp $(X_n, X'_n)$ trên cùng một không gian xác suất mà hai tọa độ của nó là các xích với hạch $P$. Nếu $X'_0 \sim \pi$, thì bất đẳng thức ghép cặp (@lem:coupling-inequality) cho $d_{TV}(\mathcal{L}(X_n), \pi) \le \mathbb{P}(X_n \ne X'_n)$. Dưới điều kiện Doeblin, ở mỗi bước hai bản sao tung chung một đồng xu có xác suất ra mặt ngửa là $\varepsilon$, và khi ra mặt ngửa cả hai rút cùng một điểm từ $\nu$. Chúng gặp nhau ở lần ra mặt ngửa đầu tiên, nên $\mathbb{P}(X_n \ne X'_n) \le (1 - \varepsilon)^n$; đây là chứng minh của @thm:gssc-doeblin.

Dưới một điều kiện trôi, chỉ dùng được cùng đồng xu đó khi cả hai bản sao nằm trong $C = \{V \le R\}$. Độ trôi của $V(x) + V(y)$ đưa cặp quay lại $C \times C$ với tốc độ hình học, như trong Trường hợp A của chứng minh của @thm:drmc-harris-contraction. Mỗi lần ghé thăm là một cơ hội để gặp nhau. Rosenthal đã làm cho điều này thành định lượng [@rosenthal1995, Theorem 12]. Cho $V$ thỏa mãn @eq:drmc-drift, và cho $P(x, \cdot) \ge \varepsilon Q$ trên $\{V \le d\}$ với một xác suất $Q$, với $d > 2K/(1 - \gamma)$. Khi đó với $0 < r < 1$ và phân phối ban đầu $\mu$,
$$ \begin{aligned} d_{TV}\bigl( \mu P^k, \pi \bigr) &\le (1 - \varepsilon)^{rk} + \bigl( \alpha^{-(1-r)} A^r \bigr)^k \Bigl( 1 + \frac{K}{1 - \gamma} + \mu(V) \Bigr) , \\ \alpha^{-1} &= \frac{1 + 2K + \gamma d}{1 + d} , \qquad A = 1 + 2(\gamma d + K) . \end{aligned} $$
Ở đây $\alpha$, $A$, $d$ và $r$ là các hằng số của Rosenthal, chỉ dùng trong công thức này.

Các phép ghép cặp cũng loại bỏ độ chệch của một lần chạy hữu hạn. Chạy hai bản sao, một bản đi sau bản kia một bước, với một phép ghép cặp làm cho chúng gặp nhau tại một thời điểm ngẫu nhiên và đi cùng nhau sau thời điểm đó. Khi đó một tổng lồng của các hiệu giữa hai bản sao hiệu chỉnh trung bình của một lần chạy ngắn, và kết quả có trung bình đúng bằng $\pi(f)$. Chương này không cho định lý nào về điều đó.

::: check chk:drmc-batch-means

1. Với AR(1) với $\rho = 0.5$ và $f(x) = x$, tính $\sigma^2_\infty$, $\Gamma$ và cỡ mẫu hiệu dụng của một lần chạy $10^4$ bước.
2. Vì sao $\hat\sigma^2_{BM}$ đánh giá thấp $\sigma^2_\infty$ cho các xích tương quan dương khi $b$ nhỏ?
3. Trong cận của Rosenthal, vì sao $r$ phải nhỏ?
:::
