---
title: "Một phép chiếu giữ lại những gì"
source: content/D15-randomized-algorithms/07-dimension-reduction-nns/04-dimr-keeps.md
source_hash: "43fa5393"
translator: agent
reviewed_by: ""
---

Một ánh xạ thỏa mãn @eq:dimr-jl giữ các bình phương khoảng cách. Nó cũng giữ các tích trong, với sai số nhiều nhất là $\varepsilon$ nhân với các bình phương độ dài. Công cụ là đẳng thức phân cực: khai triển $\lVert u \pm v \rVert^2 = \lVert u \rVert^2 \pm 2\langle u, v \rangle + \lVert v \rVert^2$ cho $4\langle u, v \rangle = \lVert u + v \rVert^2 - \lVert u - v \rVert^2$.

::: proposition prop:dimr-inner-product (Các tích trong) {lean="none: planned for Math3/D15/Ch07DimensionReduction.lean, which is not written yet"}
Cho $f : \mathbb{R}^d \to \mathbb{R}^k$ là ánh xạ tuyến tính, cho $0 < \varepsilon < 1$, và cho $x, y \in \mathbb{R}^d$ với $\lVert x \rVert \le 1$ và $\lVert y \rVert \le 1$. Giả sử $(1 - \varepsilon)\lVert x \pm y \rVert^2 \le \lVert f(x \pm y) \rVert^2 \le (1 + \varepsilon)\lVert x \pm y \rVert^2$ với cả hai dấu. Khi đó
$$ \bigl| \langle f(x), f(y) \rangle - \langle x, y \rangle \bigr|
    \le \frac{\varepsilon}{2}
    \bigl( \lVert x \rVert^2 + \lVert y \rVert^2 \bigr)
    \le \varepsilon . $$
:::

::: proof
Theo tính tuyến tính, $f(x \pm y) = f(x) \pm f(y)$, nên đẳng thức phân cực trong $\mathbb{R}^k$ và giả thiết cho
$$ 4\langle f(x), f(y) \rangle
    = \lVert f(x + y) \rVert^2 - \lVert f(x - y) \rVert^2
    \le (1 + \varepsilon)\lVert x + y \rVert^2 - (1 - \varepsilon)\lVert
    x - y \rVert^2 . $$
Theo đẳng thức phân cực trong $\mathbb{R}^d$, vế phải bằng $4\langle x, y \rangle + \varepsilon(\lVert x + y \rVert^2 + \lVert x - y \rVert^2)$. Theo đẳng thức hình bình hành (@prop:parallelogram-law), biểu thức trong ngoặc bằng $2\lVert x \rVert^2 + 2\lVert y \rVert^2$. Vậy $\langle f(x), f(y) \rangle - \langle x, y \rangle \le \frac{\varepsilon}{2}(\lVert x \rVert^2 + \lVert y \rVert^2)$. Cận dưới suy ra theo cùng cách từ $(1 - \varepsilon)\lVert x + y \rVert^2 - (1 + \varepsilon)\lVert x - y \rVert^2$.
:::

@exr:dimr-sharp chỉ ra rằng cận $\varepsilon$ đạt được. Để dùng mệnh đề cho $n$ điểm $x_1, \dots, x_n$ có độ dài nhiều nhất là $1$, hãy áp dụng @thm:dimr-jl cho $2n$ điểm $\pm x_i$. Các hiệu $x_i - x_j$ và $x_i + x_j = x_i - (-x_j)$ của chúng là tất cả các vectơ mà mệnh đề cần. Vậy $k \ge 4 \ln(2n)/D$ hàng giữ mọi tích trong trong phạm vi $\pm\varepsilon$ với xác suất dương. Với $n = 10^3$, điều này đòi $6516$, $1755$ và $365$ hàng cho $\varepsilon = 0.1$, $0.2$ và $0.5$. Các hàng này cũng giữ các bình phương độ dài trong phạm vi các thừa số $1 \pm \varepsilon$, vì $x_i - (-x_i) = 2x_i$.

Vậy chúng cũng giữ các góc. Cho $x$ và $y$ là hai trong các điểm đó, có độ dài $1$ và hợp với nhau góc $\theta$, sao cho $\cos\theta = \langle x, y \rangle$, và gọi $\theta'$ là góc giữa $f(x)$ và $f(y)$. Theo mệnh đề, $\lvert \langle f(x), f(y) \rangle - \cos\theta \rvert \le \varepsilon$. Các bình phương độ dài của $f(x)$ và $f(y)$ nằm trong $[1 - \varepsilon, 1 + \varepsilon]$, nên $N = \lVert f(x) \rVert \lVert f(y) \rVert$ nằm trong $[1 - \varepsilon, 1 + \varepsilon]$. Vì $\cos\theta' - \cos\theta = (\langle f(x), f(y) \rangle - \cos\theta)/N + \cos\theta \, (1 - N)/N$,
$$ \lvert \cos\theta' - \cos\theta \rvert
    \le \frac{\varepsilon}{1 - \varepsilon}
    + \frac{\varepsilon}{1 - \varepsilon}
    = \frac{2\varepsilon}{1 - \varepsilon} . $$
Gần $\theta = 0$ và $\theta = \pi$, hàm cosin gần như phẳng, và ở đó một thay đổi nhỏ của cosin có thể là một thay đổi lớn hơn của góc.

Số hàng tăng như $\ln n$ và như $1/\varepsilon^2$. Với $k = \lceil 4 \ln n/D \rceil$ và các giá trị chính xác của $D$, bảng cho $k$ ứng với ba giá trị của $\varepsilon$; hai cột cuối dùng $6 \ln n/D$, cận của phần 2 của @thm:dimr-jl. Chương trình tính $4 \ln n/D$ bằng số dấu phẩy động; mỗi giá trị cách một số nguyên ít nhất $0.06$, nên phép làm tròn lên là an toàn. @fig:dimr-k vẽ $k$ theo $n$.

| $\varepsilon$ | $D$ | $n = 10^3$ | $n = 10^6$ | $n = 10^3$, phần 2 | $n = 10^6$, phần 2 |
| --- | --- | --- | --- | --- | --- |
| $0.1$ | $7/1500$ | $5921$ | $11842$ | $8882$ | $17763$ |
| $0.2$ | $13/750$ | $1595$ | $3189$ | $2392$ | $4783$ |
| $0.5$ | $1/12$ | $332$ | $664$ | $498$ | $995$ |

::: figure fig:dimr-k {fig=d15-dimr-k width=0.85}
Số hàng $k = \lceil 4 \ln n/D \rceil$ theo số điểm $n$, trên thang lôgarit cho $n$, với $\varepsilon = 0.1$, $0.2$ và $0.5$. Mỗi đường là một đường thẳng, vì $k$ tăng như $\ln n$. Các chấm đánh dấu các giá trị tại $n = 10^3$ và $n = 10^6$.
:::

Thay $n$ bằng $n^2$ làm $\ln n$ tăng gấp đôi, nên nó làm $k$ tăng khoảng gấp đôi. Chia đôi $\varepsilon$ làm $k$ tăng khoảng $4$ lần. Với $n = 1000$ và $\varepsilon = 0.1$, ánh xạ chỉ có lợi khi $d$ lớn hơn $6000$ nhiều. Phần mở đầu chỉ dùng $300$ hàng cho $1000$ điểm, ít hơn rất nhiều so với $1595$ hàng mà phần 1 đòi khi $\varepsilon = 0.2$. Như trong @ex:dimr-ten-points, một tập điểm cụ thể có thể cần ít hàng hơn số hàng mà định lý đòi.

Một phép chiếu giúp tìm cặp gần nhất trong $n$ điểm. Cho $f$ thỏa mãn @eq:dimr-jl, cho $a, b$ là một cặp gần nhất trong các điểm, và cho $u, v$ là một cặp có các ảnh gần nhau nhất. Khi đó
$$ (1 - \varepsilon)\lVert u - v \rVert^2 \le \lVert f(u) - f(v) \rVert^2
    \le \lVert f(a) - f(b) \rVert^2
    \le (1 + \varepsilon)\lVert a - b \rVert^2 . $$
Vậy $u, v$ là một cặp gần nhất với sai lệch không quá thừa số $\sqrt{(1 + \varepsilon)/(1 - \varepsilon)}$. Một phép tìm kiếm toàn bộ trên các ảnh tính $\binom{n}{2}$ khoảng cách trong không gian $k$ chiều thay vì $d$ chiều.

::: check chk:dimr-keeps

1. Vì sao mệnh đề đòi cả hai dấu trong $x \pm y$?
2. Với $n = 10^6$ và $\varepsilon = 0.2$, phần 2 của @thm:dimr-jl đòi bao nhiêu hàng?
:::
