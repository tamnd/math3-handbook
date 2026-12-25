---
title: Quá trình điểm Poisson
source: content/P4-stochastic-processes/05-poisson-processes/03-ppp-poisson.md
source_hash: "f6ab9f8d"
translator: agent
reviewed_by: ""
---

Phần mở đầu gợi ý hai tính chất: một số đếm Poisson trong mỗi vùng, và các số đếm độc lập trong các vùng rời nhau. Ta lấy chúng làm định nghĩa. Phân phối $\operatorname{Poisson}(0)$ là khối lượng điểm tại $0$, và $\operatorname{Poisson}(\infty)$ là khối lượng điểm tại $\infty$.

::: definition def:ppp-poisson (Quá trình điểm Poisson)
Cho $\Lambda$ là một độ đo σ-hữu hạn trên các tập Borel của một không gian Ba Lan $S$. Một quá trình điểm $N$ trên $S$ là một **quá trình điểm Poisson** với cường độ $\Lambda$ nếu

1. ta có $N(A) \sim \operatorname{Poisson}(\Lambda(A))$ với mỗi $A \in \mathcal{B}(S)$;
2. các số đếm $N(A_1), \ldots, N(A_k)$ độc lập với mọi tập rời nhau $A_1, \ldots, A_k \in \mathcal{B}(S)$.
:::

::: lean def:ppp-poisson
:::

Trung bình của $\operatorname{Poisson}(m)$ là $m$, nên $\Lambda$ là độ đo cường độ của $N$. Trên $\mathbb{R}^d$, quá trình với $\Lambda = \lambda \cdot \text{độ đo Lebesgue}$ là quá trình Poisson thuần nhất cường độ $\lambda$.

::: lemma lem:ppp-poisson-sum (Tổng các biến Poisson độc lập) {lean="none: thư viện này chỉ có các tổng hữu hạn, chưa có các tổng đếm được và kỳ vọng vô hạn"}
Cho $Z_1, Z_2, \ldots$ độc lập với $Z_j \sim \operatorname{Poisson}(m_j)$, $m_j \in [0, \infty]$. Khi đó $\sum_j Z_j \sim \operatorname{Poisson}\big(\sum_j m_j\big)$.
:::

::: proof
Nếu có một $m_j = \infty$ thì cả hai vế đều vô hạn. Vậy giả sử mọi $m_j$ hữu hạn, và đặt $T_n = Z_1 + \cdots + Z_n$ và $M_n = m_1 + \cdots + m_n$. Theo @prop:chf-sum và @prop:chf-table, $T_n$ có hàm đặc trưng $\prod_{j \le n} \exp(m_j(e^{it} - 1)) = \exp(M_n(e^{it} - 1))$. Đây là hàm đặc trưng của $\operatorname{Poisson}(M_n)$, nên $T_n \sim \operatorname{Poisson}(M_n)$ theo @thm:chf-uniqueness. Các biến cố $\{T_n \le k\}$ giảm về $\{\sum_j Z_j \le k\}$, nên $\mathbb{P}(\sum_j Z_j \le k) = \lim_n \sum_{i=0}^{k} e^{-M_n} M_n^i / i!$. Đặt $M = \lim M_n$. Nếu $M < \infty$ thì giới hạn là tổng với $M$ thay cho $M_n$. Nếu $M = \infty$ thì giới hạn bằng $0$ với mỗi $k$, nên $\sum_j Z_j = \infty$ hầu chắc chắn.
:::

## Sự tồn tại và tính duy nhất

::: theorem thm:ppp-existence (Sự tồn tại của các quá trình điểm Poisson) {lean="none: cách dựng như một tổng các quá trình nhị thức hỗn hợp độc lập là dài và Lean chưa có"}
Cho $\Lambda$ là một độ đo σ-hữu hạn trên các tập Borel của một không gian Ba Lan khác rỗng $S$.

1. Có một quá trình điểm Poisson với cường độ $\Lambda$.
2. Mọi quá trình điểm Poisson với cường độ $\Lambda$ đều có cùng một phân phối.
3. Nếu $\Lambda(\{x\}) = 0$ với mỗi $x \in S$ thì hầu chắc chắn không có hai điểm nào của quá trình trùng nhau.
:::

::: proof
*Bước 1: một mảnh có khối lượng hữu hạn.* Cho $B$ là một tập Borel với $0 < \Lambda(B) < \infty$, và đặt $\mu = \Lambda(\cdot \cap B) / \Lambda(B)$. Cho $\kappa \sim \operatorname{Poisson}(\Lambda(B))$, và cho $X_1, X_2, \ldots$ có phân phối $\mu$, tất cả đều độc lập. Chúng tồn tại theo phần 1 của @cor:kext-existence. Gọi $N_B(A)$ là số các $i \le \kappa$ với $X_i \in A$. Cho $A_1, \ldots, A_k$ rời nhau với hợp là $B$, và đặt $n = n_1 + \cdots + n_k$. Theo @eq:ppp-multinomial,
$$ \begin{aligned} \mathbb{P}(N_B(A_1) = n_1, \ldots, N_B(A_k) = n_k) &= e^{-\Lambda(B)} \frac{\Lambda(B)^n}{n!} \cdot \frac{n!}{n_1! \cdots n_k!} \prod_{j=1}^{k} \Big(\frac{\Lambda(A_j)}{\Lambda(B)}\Big)^{n_j} \\ &= \prod_{j=1}^{k} e^{-\Lambda(A_j)} \frac{\Lambda(A_j)^{n_j}}{n_j!} . \end{aligned} $$ {#eq:ppp-split}
Các thừa số $\Lambda(B)^n$ và $n!$ triệt tiêu nhau, và $\Lambda(B) = \sum_j \Lambda(A_j)$. Vậy các số đếm $N_B(A_j)$ độc lập với các phân phối $\operatorname{Poisson}(\Lambda(A_j))$. Một danh sách các tập rời nhau không lấp đầy $B$ sẽ lấp đầy được khi ta thêm phần còn lại của $B$. Do đó $N_B$ là một quá trình điểm Poisson với cường độ $\Lambda(\cdot \cap B)$.

*Bước 2: ghép tất cả các mảnh.* Vì $\Lambda$ là σ-hữu hạn, $S$ là hợp của các tập Borel rời nhau $B_1, B_2, \ldots$ có khối lượng hữu hạn. Với mỗi $j$ có $\Lambda(B_j) > 0$, ta dựng $N_{B_j}$ như ở Bước 1, với tất cả các biến của mọi $j$ đều độc lập. Đây lại là @cor:kext-existence, cho một tập chỉ số đếm được. Nếu $\Lambda(B_j) = 0$, đặt $N_{B_j} = 0$. Đặt $N = \sum_j N_{B_j}$. Các điểm của nó là các điểm của tất cả các mảnh. Các cặp gồm một mảnh $j$ và một số $i$ không vượt quá số đếm của mảnh đó là đếm được, nên ta có thể liệt kê các điểm thành một dãy. Ngoài ra $N(B_1 \cup \cdots \cup B_n) < \infty$ hầu chắc chắn. Vậy $N$ là một quá trình điểm.

Theo @lem:ppp-poisson-sum, $N(A) = \sum_j N_{B_j}(A)$ có phân phối $\operatorname{Poisson}(\sum_j \Lambda(A \cap B_j)) = \operatorname{Poisson}(\Lambda(A))$. Với các tập rời nhau $A_1, \ldots, A_k$, mọi biến $N_{B_j}(A_i)$ đều độc lập: theo $j$ là do cách dựng, và theo $i$ là do Bước 1. Vậy các tổng theo $j$, với $i = 1, \ldots, k$, là độc lập theo @thm:indep-grouping. Điều này chứng minh phần 1.

*Bước 3: tính duy nhất.* Định nghĩa cho phân phối đồng thời của các số đếm trên các tập rời nhau. Vậy phần 2 suy ra từ @prop:ppp-law.

*Bước 4: các điểm phân biệt.* Cho $\Lambda(C) < \infty$ và $\varepsilon > 0$. Với mỗi $x$, các hình cầu $D(x, r)$ thỏa mãn $\Lambda(C \cap D(x, r)) \to \Lambda(C \cap \{x\}) = 0$ khi $r \to 0$. Vậy mỗi $x$ là tâm của một hình cầu $D$ với $\Lambda(C \cap D) < \varepsilon$. Không gian khả li, nên đếm được các hình cầu như vậy phủ $S$. Ta cắt chúng thành các tập Borel rời nhau $D_1, D_2, \ldots$, và đặt $m_j = \Lambda(C \cap D_j) < \varepsilon$. Nếu hai điểm của $N$ trong $C$ trùng nhau thì có một tập $C \cap D_j$ chứa ít nhất hai điểm. Với $Z \sim \operatorname{Poisson}(m)$, $\mathbb{P}(Z \ge 2) = 1 - e^{-m}(1 + m) \le 1 - (1 - m)(1 + m) = m^2$. Do đó xác suất có một sự trùng nhau trong $C$ không vượt quá $\sum_j m_j^2 \le \varepsilon \sum_j m_j = \varepsilon \, \Lambda(C)$. Cho $\varepsilon \to 0$, rồi cho $C$ chạy qua $B_1 \cup \cdots \cup B_n$ với $n = 1, 2, \ldots$.
:::

Bước 1 cũng là một thuật toán. Hàm `PoissonNumber` rút từ phân phối Poisson bằng phương pháp nghịch đảo.

::: algorithm alg:ppp-sample (Lấy mẫu một quá trình điểm Poisson có khối lượng hữu hạn) {lean="none: chứng minh rằng phương pháp đúng dựa vào sự tồn tại của các quá trình điểm Poisson, mà Lean chưa có"}
```go file=examples/P4/pointproc/pointproc.go region=sample
// Sample returns the points of a Poisson point process with an intensity
// measure of finite total mass m: a Poisson number of independent points,
// each drawn from the normalized intensity.
func Sample[P any](rng *rand.Rand, m float64, draw func(*rand.Rand) P) []P {
    pts := make([]P, PoissonNumber(rng, m))
    for i := range pts {
        pts[i] = draw(rng)
    }
    return pts
}
```
:::

::: figure fig:ppp-plane {fig=p4-ppp-plane width=1.0 panels=2}
Một quá trình Poisson mô phỏng trên hình vuông đơn vị với cường độ $50$, từ hạt giống numpy $5$. (a) Các điểm. (b) Các số đếm trong $25$ ô của một lưới, độc lập với phân phối $\operatorname{Poisson}(2)$.
:::

::: example ex:ppp-nearest (Lần trúng gần nhất)
Ta mô hình hóa các lần trúng ở London bằng một quá trình Poisson thuần nhất trong mặt phẳng với cường độ $\lambda = 537/144 = 3.729$ trên mỗi kilômét vuông. Cố định một ngôi nhà, và gọi $R$ là khoảng cách từ nó đến lần trúng gần nhất. Biến cố $R > r$ nói rằng một hình tròn diện tích $\pi r^2$ không chứa điểm nào, nên $\mathbb{P}(R > r) = e^{-\lambda \pi r^2}$. Với $r = 0.5$ km, xác suất này là $e^{-2.929} = 0.0535$. Khoảng cách trung bình là $\int_0^\infty e^{-\lambda \pi r^2} \, dr = 1/(2 \sqrt{\lambda}) = 0.259$ km.
:::

## Khi biết số điểm

::: proposition prop:ppp-conditional (Các điểm khi biết số lượng của chúng) {lean="none: phân phối của các điểm khi biết số lượng của chúng cần cách dựng trong định lý tồn tại, mà Lean chưa có"}
Cho $N$ là một quá trình điểm Poisson với cường độ $\Lambda$, cho $0 < \Lambda(B) < \infty$ và $n \ge 1$. Khi biết $N(B) = n$, phép thu hẹp $A \mapsto N(A \cap B)$ có phân phối của quá trình gồm $n$ điểm độc lập với phân phối $\Lambda(\cdot \cap B) / \Lambda(B)$.
:::

::: proof
Cho $A_1, \ldots, A_k$ là các tập rời nhau với hợp là $B$, và cho $n_1 + \cdots + n_k = n$. Vế phải của @eq:ppp-split là $\mathbb{P}(N(A_1) = n_1, \ldots, N(A_k) = n_k)$, vì các số đếm độc lập và có phân phối Poisson. Biến cố này là một phần của $\{N(B) = n\}$. Vậy xác suất có điều kiện của nó là vế phải chia cho $e^{-\Lambda(B)} \Lambda(B)^n / n!$. Lại theo @eq:ppp-split, thương này là xác suất đa thức @eq:ppp-multinomial với $\mu = \Lambda(\cdot \cap B) / \Lambda(B)$. Các tập rời nhau bất kỳ trở thành một danh sách như vậy khi ta lấy giao của chúng với $B$ và thêm phần còn lại của $B$. Vậy khẳng định suy ra từ @prop:ppp-law, áp dụng dưới xác suất $\mathbb{P}(\cdot \mid N(B) = n)$.
:::

Trên $S = [0, \infty)$ với $B = [0, t]$ và $\Lambda = \lambda \, dx$, đây là @prop:mkv-order-statistics.

::: example ex:ppp-line (Quá trình Poisson trên đường thẳng)
Cho $N$ là một quá trình Poisson thuần nhất cường độ $\lambda$ trên $[0, \infty)$, và đặt $N_t = N([0, t])$. Quỹ đạo $t \mapsto N_t$ là tăng, liên tục bên phải và hữu hạn, với $N_0 = 0$ hầu chắc chắn. Các bước nhảy của nó hầu chắc chắn có cỡ $1$, theo phần 3 của @thm:ppp-existence. Các số gia $N_t - N_s = N((s, t])$ độc lập trên các khoảng rời nhau, với các phân phối $\operatorname{Poisson}(\lambda(t - s))$. Vậy $(N_t)$ là một quá trình Poisson theo nghĩa của @def:mkv-poisson-process, sau khi sửa trên một tập có độ đo không.

Ngược lại, cho $(N_t)$ là một quá trình Poisson cường độ $\lambda$ như trong P3, với các thời điểm nhảy $T_1 < T_2 < \cdots$. Vì $\{T_n \le t\} = \{N_t \ge n\}$, phân phối của $(N_t)$ xác định phân phối của $(T_n)$, và do đó xác định phân phối của quá trình điểm có các điểm $T_n$. Vậy các thời điểm nhảy tạo thành một quá trình Poisson thuần nhất, và $\#\{n : T_n \in A\}$ có phân phối Poisson với mỗi tập Borel $A$, chứ không chỉ với các khoảng.
:::

## Phiếm hàm Laplace

Công thức tiếp theo biến các khẳng định về quá trình Poisson thành những phép tính ngắn.

::: proposition prop:ppp-laplace (Phiếm hàm Laplace của một quá trình Poisson) {lean="none: phiếm hàm Laplace cần cách dựng trong định lý tồn tại và các giới hạn đơn điệu, mà Lean chưa có"}
Một quá trình điểm $N$ là một quá trình điểm Poisson với cường độ σ-hữu hạn $\Lambda$ khi và chỉ khi, với mỗi hàm đo được $f \colon S \to [0, \infty]$,
$$ \mathbb{E}\Big[\exp\Big(-\int f \, dN\Big)\Big] = \exp\Big(-\int (1 - e^{-f}) \, d\Lambda\Big) . $$ {#eq:ppp-laplace}
:::

::: proof
Với $Z \sim \operatorname{Poisson}(m)$ và $a > 0$, ta có $\mathbb{E}[e^{-aZ}] = \sum_k e^{-m} (m e^{-a})^k / k! = \exp(-m(1 - e^{-a}))$. Đẳng thức này cũng đúng với $m = \infty$, khi cả hai vế bằng $0$. Cho $N$ là quá trình Poisson, và cho $f = \sum_j a_j \mathbf{1}_{A_j}$ là hàm đơn giản với các $A_j$ rời nhau và $a_j \in (0, \infty)$. Các số đếm $N(A_j)$ độc lập, nên
$$ \mathbb{E}\Big[\exp\Big(-\sum_j a_j N(A_j)\Big)\Big] = \prod_j \exp(-\Lambda(A_j)(1 - e^{-a_j})) = \exp\Big(-\int (1 - e^{-f}) \, d\Lambda\Big) . $$
Với một hàm $f$ tổng quát, lấy các hàm đơn giản $f_n \uparrow f$. Khi đó $\int f_n \, dN \uparrow \int f \, dN$ và $\int (1 - e^{-f_n}) \, d\Lambda \uparrow \int (1 - e^{-f}) \, d\Lambda$ theo định lý hội tụ đơn điệu. Các vế trái hội tụ theo định lý hội tụ bị trội, vì các hàm dưới dấu kỳ vọng không vượt quá $1$. Điều này chứng minh @eq:ppp-laplace.

Ngược lại, cho $N$ thỏa mãn @eq:ppp-laplace. Một quá trình điểm Poisson với cường độ $\Lambda$ tồn tại và có cùng phiếm hàm Laplace. Vậy $N$ có phân phối của nó, theo @prop:ppp-law.
:::

::: check chk:ppp-poisson
1. Cho $N$ là một quá trình Poisson thuần nhất cường độ $2$ trên $\mathbb{R}^2$. Hãy tìm xác suất để hình tròn đơn vị không chứa điểm nào và hình vuông $[2, 3]^2$ chứa đúng một điểm.
2. Biết rằng hình vuông đơn vị chứa ba điểm của quá trình này, xác suất để cả ba điểm nằm trong $[0, \frac12] \times [0, 1]$ là bao nhiêu?
3. Cho $\Lambda = 3 \delta_0$ trên $\mathbb{R}$. Hãy mô tả quá trình điểm Poisson với cường độ $\Lambda$. Phần nào của @thm:ppp-existence không còn đúng?
:::
