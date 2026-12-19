---
title: Ánh xạ xoắn
source: content/N10-dynamical-systems/12-area-preserving/04-apm-twist.md
source_hash: "2aba3246"
translator: agent
reviewed_by: ""
---

Với $K = 0$, ánh xạ $T_0(\theta, r) = (\theta + r, r)$ giữ mọi đường tròn $r = c$ và quay nó một góc $c$. Các đường tròn có $r$ lớn hơn quay nhanh hơn, nên một đoạn thẳng theo phương bán kính bị nghiêng đi, nhiều hơn ở mỗi bước. @fig:apm-twist cho thấy điều này, và cho thấy một $K$ nhỏ uốn cong các ảnh mà không đổi hướng nghiêng.

::: figure fig:apm-twist {fig=n10-apm-twist panels=2 width=1.0}
Đoạn thẳng $V$ từ $(1, 0.4)$ tới $(1, 2.4)$ và các ảnh $T_K V$ và $T_K^2 V$ của nó trên mặt phẳng. (a)~$K = 0$: các ảnh thẳng và nghiêng sang phải, ảnh thứ hai nghiêng gấp đôi. (b)~$K = 0.97$: các ảnh cong, nhưng dọc theo mỗi ảnh góc vẫn tăng theo $r$, nên mỗi ảnh cắt mỗi đường thẳng đứng nhiều nhất một lần.
:::

::: definition def:apm-twist-map (Ánh xạ xoắn)
Cho $I$ là một khoảng. Một **ánh xạ xoắn** của mặt trụ $\mathbb{S} \times I$ là một ánh xạ bảo toàn diện tích mà phép nâng $F(\theta, r) = (\theta', r')$ của nó thỏa mãn $\partial\theta' / \partial r > 0$ tại mọi điểm. Nếu $I$ đóng, $F$ cũng biến mỗi đường biên $r = c$ của $\mathbb{R} \times I$ lên chính nó.
:::

Điều kiện nói rằng $\theta'$ tăng dọc theo mọi đoạn theo phương bán kính, đúng như @fig:apm-twist cho thấy.

::: definition def:apm-standard-map (Ánh xạ chuẩn)
Với $K \in \mathbb{R}$, **ánh xạ chuẩn** là ánh xạ $T_K$ của @eq:apm-standard, trên mặt trụ $\mathbb{S} \times \mathbb{R}$ hoặc trên mặt xuyến $\mathbb{S} \times \mathbb{S}$.
:::

Theo @eq:apm-jacobian, $\partial\theta'/\partial r = 1$, nên $T_K$ là một ánh xạ xoắn của mặt trụ. Tên gọi là của Chirikov [@chirikov1979], người đã chỉ ra rằng nhiều hệ quy về nó gần một cộng hưởng. @fig:apm-standard cho thấy chân dung pha của nó thay đổi thế nào theo $K$.

::: figure fig:apm-standard {fig=n10-apm-standard panels=3 width=1.0}
Ánh xạ chuẩn trên mặt xuyến với $K = 0.5$, $0.97$ và $2$. Trong $20$ quỹ đạo dài $800$ bước, các quỹ đạo mà dọc theo đó một vectơ tiếp xúc tăng chậm được vẽ đậm: lần lượt $19$, $11$ và $9$ quỹ đạo. Các ô nhạt của một lưới $90$ nhân $90$ là các ô mà quỹ đạo của $(0.001, 0.001)$ đi qua trong $10^5$ bước. Chúng chiếm ít hơn $5$ phần trăm số ô khi $K = 0.5$ và hơn một nửa khi $K = 2$.
:::

## Hàm sinh

Hai góc xác định một đoạn quỹ đạo. Cho $\theta$ và $\theta'$ của phép nâng, công thức của $T_K$ cho lại $r' = \theta' - \theta$ và $r = \theta' - \theta - K\sin\theta$. Với
$$ h(\theta, \theta') = \tfrac12 (\theta' - \theta)^2 - K\cos\theta $$ {#eq:apm-standard-h}
các đẳng thức này đọc là $r = -\partial_1 h(\theta, \theta')$ và $r' = \partial_2 h(\theta, \theta')$, trong đó $\partial_1$ và $\partial_2$ là các đạo hàm riêng theo hai biến. Một hàm có tính chất này là một hàm sinh của ánh xạ.

::: theorem thm:apm-generating-function (Hàm sinh)
Cho $h$ thuộc lớp $C^2$ trên một tập mở các cặp $(x, x')$ với $\partial_1 \partial_2 h < 0$. Giả sử $F(x, y) = (x', y')$ được định nghĩa bởi
$$ y = -\partial_1 h(x, x') , \qquad y' = \partial_2 h(x, x') . $$ {#eq:apm-generating}

1. $\det DF = 1$, nên $F$ bảo toàn diện tích ở nơi nó đơn ánh, và $\partial x'/\partial y = -1/\partial_1\partial_2 h > 0$.
2. Một dãy $(x_k, y_k)$ với $y_k = -\partial_1 h(x_k, x_{k+1})$ với mọi $k$ là một quỹ đạo của $F$ khi và chỉ khi
$$ \partial_2 h(x_{k-1}, x_k) + \partial_1 h(x_k, x_{k+1}) = 0 \quad \text{for every } k . $$ {#eq:apm-euler-lagrange}
:::

::: proof
1. Viết $h_{ij}$ cho các đạo hàm cấp hai tại $(x, x')$. Lấy đạo hàm $y = -\partial_1 h(x, x')$ khi giữ $x$ hoặc $y$ cố định cho $\partial x'/\partial y = -1/h_{12}$ và $\partial x'/\partial x = -h_{11}/h_{12}$. Khi đó $y' = \partial_2 h(x, x')$ cho $\partial y'/\partial y = -h_{22}/h_{12}$ và $\partial y'/\partial x = h_{12} - h_{11}h_{22}/h_{12}$. Định thức của $DF$ là
$$ \frac{h_{11}h_{22}}{h_{12}^2} + \frac{1}{h_{12}} \Big( h_{12} - \frac{h_{11}h_{22}}{h_{12}} \Big) = 1 . $$
2. Dãy là một quỹ đạo khi $y_k = \partial_2 h(x_{k-1}, x_k)$, nửa sau của @eq:apm-generating cho bước từ $k - 1$ tới $k$. Vì $y_k = -\partial_1 h(x_k, x_{k+1})$, đây là @eq:apm-euler-lagrange.
:::

Điều kiện 2 nói rằng tổng $\sum_{k=a}^{b-1} h(x_k, x_{k+1})$ có một điểm tới hạn theo mỗi biến $x_{a+1}, \dots, x_{b-1}$, với các điểm đầu mút giữ cố định. Vậy các quỹ đạo là các điểm tới hạn của một tác dụng rời rạc, như trong nguyên lý biến phân của cơ học. Với ánh xạ chuẩn, $\partial_1\partial_2 h = -1$, và @eq:apm-euler-lagrange trở thành
$$ \theta_{k+1} - 2\theta_k + \theta_{k-1} = K\sin\theta_k , $$ {#eq:apm-lagrange}
một dạng rời rạc của phương trình con lắc $\theta'' = K\sin\theta$. Một quỹ đạo là một dãy các góc, và các bán kính suy ra từ $r_k = \theta_k - \theta_{k-1}$.

## Quỹ đạo tuần hoàn như các điểm tới hạn

Một quỹ đạo của phép nâng có kiểu $p/q$, với $q \ge 1$ và $p$ nguyên, nếu $\theta_{k+q} = \theta_k + 2\pi p$ và $r_{k+q} = r_k$ với mọi $k$. Nó cho một quỹ đạo tuần hoàn chu kỳ $q$ trên mặt trụ, dọc theo đó góc quay $p$ vòng. Các quỹ đạo như vậy là các điểm tới hạn của
$$ W(\theta_0, \dots, \theta_{q-1}) = \sum_{k=0}^{q-1} h(\theta_k, \theta_{k+1}) , \qquad \theta_q = \theta_0 + 2\pi p . $$ {#eq:apm-action}
Thật vậy, $h(\theta + 2\pi, \theta' + 2\pi) = h(\theta, \theta')$, nên $\partial W/\partial\theta_k = 0$ là @eq:apm-lagrange tại $k$, kể cả với $k = 0$.

Hàm $W$ không đổi khi mọi $\theta_k$ tăng thêm $2\pi$, và $W \ge \frac12 \sum (\theta_{k+1} - \theta_k)^2 - q|K|$. Vậy $W$ tiến tới $+\infty$ khi các góc tản xa nhau, và nó đạt một giá trị nhỏ nhất. Ánh xạ chuẩn có một quỹ đạo tuần hoàn kiểu $p/q$ với mọi $p$ và mọi $q \ge 1$. Một điểm tới hạn thứ hai của $W$, kiểu yên ngựa, cho một quỹ đạo thứ hai. Với $K = 0.8$ và kiểu $1/3$, điểm cực tiểu là quỹ đạo qua $\theta = 0$, quỹ đạo này hyperbolic, và điểm yên ngựa là quỹ đạo qua $\theta = \pi$, quỹ đạo này eliptic (@fig:apm-birkhoff).

Hàm `PeriodicOrbit` của gói `symplectic` tìm các quỹ đạo như vậy bằng phương pháp Newton áp dụng cho @eq:apm-lagrange, xuất phát từ các góc $c + 2\pi pk/q$ với $c = 0$ hoặc $c = \pi$. Ma trận của nó là ma trận Hesse của $W$, ba đường chéo với các góc: $2 + K\cos\theta_k$ trên đường chéo và $-1$ bên cạnh.

::: algorithm alg:apm-standard-map (Các quỹ đạo của ánh xạ chuẩn)
1. đầu vào: $K$, một điểm xuất phát $(\theta, r)$ và số bước $n$
2. $M \leftarrow I$; rút gọn $\theta$ và $r$ modulo $2\pi$
3. lặp $n$ lần: $M \leftarrow DT_K(\theta) \, M$ theo @eq:apm-jacobian; $r \leftarrow r + K\sin\theta$; $\theta \leftarrow \theta + r$; rút gọn cả hai modulo $2\pi$ và ghi lại $(\theta, r)$
4. trả về các điểm và $M = DT_K^n$ tại điểm xuất phát, mà định thức phải bằng $1$
:::

Hàm `Orbit` làm theo thuật toán. Tích $M$ là đạo hàm của $T_K^n$ theo quy tắc dây chuyền, và nó dùng để kiểm tra các phép tính số học.

```go file=examples/N10/symplectic/symplectic.go region=standard
pts := make([][2]float64, 0, n+1)
M := Identity
theta, r = Mod2Pi(theta), Mod2Pi(r)
pts = append(pts, [2]float64{theta, r})
for k := 0; k < n; k++ {
    M = Jacobian(K, theta).Mul(M) // the chain rule
    theta, r = Standard(K, theta, r)
    theta, r = Mod2Pi(theta), Mod2Pi(r) // the map has period 2 pi in both
    pts = append(pts, [2]float64{theta, r})
}
return pts, M
```

Với $K = 0.97$ và $50$ bước từ $(1, 2)$, phần tử lớn nhất của $M$ có độ lớn $8.58$, và $\det M = 0.999999999999943$. Định thức lệch khỏi $1$ chỉ do làm tròn, vì mỗi thừa số có định thức đúng bằng $1$.

::: check chk:apm-twist
1. $(\theta, r) \mapsto (\theta - r, r)$ có là một ánh xạ xoắn theo nghĩa của @def:apm-twist-map không? Nghịch đảo của nó thì sao?
2. Tìm một hàm sinh cho $T_0$, và tìm các quỹ đạo của $T_0$ từ @eq:apm-euler-lagrange.
3. Tìm các quỹ đạo kiểu $0/1$ và $1/1$ của $T_K$ trên mặt trụ, với $0 < K < 2\pi$.
:::
