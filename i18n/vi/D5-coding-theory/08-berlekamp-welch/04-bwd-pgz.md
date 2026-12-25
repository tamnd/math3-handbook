---
title: "Peterson, Gorenstein và Zierler"
source: content/D5-coding-theory/08-berlekamp-welch/04-bwd-pgz.md
source_hash: "807a9373"
translator: agent
reviewed_by: ""
---

Với $1 \le \nu \le t$, gọi $H_\nu$ là ma trận cỡ $\nu \times \nu$ có phần tử $S_{i+j-1}$ ở hàng $i$ và cột $j$. Một ma trận có các phần tử chỉ phụ thuộc vào $i + j$ được gọi là một ma trận Hankel. Hệ thức truy hồi @eq:bwd-recurrence tuyến tính theo các ẩn $\Lambda_1, \dots, \Lambda_w$. Viết ra $w$ phương trình đầu tiên của nó, ta được
$$ H_w \, (\Lambda_w, \dots, \Lambda_1)^{\mathsf T} = -(S_{w+1}, \dots, S_{2w})^{\mathsf T} . $$ {#eq:bwd-pgz}
Ta không biết $w$, nhưng các ma trận cho ta biết.

::: theorem thm:bwd-pgz (Số lỗi) {lean="none: chứng minh cần phân tích ma trận Hankel của các hội chứng thành tích các ma trận Vandermonde; chứng minh dài"}
Cho $w \le t$. Nếu $w \ge 1$ thì $H_w$ khả nghịch. Với $w < \nu \le t$, ma trận $H_\nu$ suy biến.
:::

::: proof
Gọi $V_\nu$ là ma trận cỡ $\nu \times w$ có phần tử $X_l^{i-1}$ ở hàng $i$ và cột $l$, và gọi $D$ là ma trận đường chéo với các phần tử $Y_1 X_1, \dots, Y_w X_w$. Khi đó
$$ H_\nu = V_\nu D V_\nu^{\mathsf T} , $$ {#eq:bwd-hankel}
vì phần tử ở hàng $i$ và cột $j$ của vế phải là $\sum_l X_l^{i-1} \, Y_l X_l \, X_l^{j-1} = S_{i+j-1}$. Hạng của một tích không vượt quá hạng của $D$, tức là $w$. Vậy $H_\nu$ suy biến khi $\nu > w$. Với $\nu = w$, ma trận $V_w$ là một ma trận Vandermonde vuông với các $X_l$ phân biệt, nên nó khả nghịch (@prop:rsb-vandermonde). Các phần tử của $D$ khác 0. Vậy $H_w$ là tích của các ma trận khả nghịch.
:::

Với $w = 0$, mọi $H_\nu$ đều bằng 0. @fig:bwd-hankel cho thấy phép phân tích này.

::: figure fig:bwd-hankel {fig=d5-bwd-hankel width=1}
Phép phân tích $H_3 = V_3 D V_3^{\mathsf T}$ cho một từ của $\operatorname{RS}_{16}[15, 9]$ với $t = 3$ và hai lỗi. Một số $e$ thay cho $\alpha^e$, và một ô trống là 0. Ma trận ở giữa có cỡ 2, nên $H_3$ suy biến. Khối tô bóng là $H_2$, và nó khả nghịch.
:::

::: algorithm alg:bwd-pgz (Đa thức định vị theo Peterson, Gorenstein và Zierler)
1. đầu vào: các hội chứng $S_1, \dots, S_{2t}$
2. với $\nu = t, t - 1, \dots, 1$:
3. | nếu $H_\nu$ khả nghịch: giải @eq:bwd-pgz với $w = \nu$, và trả về $\Lambda = 1 + \Lambda_1 x + \dots + \Lambda_\nu x^\nu$
4. trả về $\Lambda = 1$
:::

Theo định lý, ma trận $H_\nu$ khả nghịch đầu tiên có $\nu = w$, và khi đó @eq:bwd-pgz chỉ có một nghiệm. Một lần khử cần $O(t^3)$ phép toán, và có nhiều nhất $t$ lần khử.

Trong @ex:bwd-key, ta có $H_2 = \begin{bmatrix} 1 & 1 \\ 1 & 2 \end{bmatrix}$ với định thức 1. Các phương trình $\Lambda_2 + \Lambda_1 = -2$ và $\Lambda_2 + 2\Lambda_1 = -2$ cho $\Lambda_1 = 0$ và $\Lambda_2 = 5$, như trước.

## Từ đa thức định vị đến từ mã

Các bộ giải mã của các Mục 8.4 đến 8.6 kết thúc bằng cùng ba bước. Tìm các không điểm của $\Lambda$ bằng tìm kiếm Chien (@alg:ffc-roots). Tính $\Omega$ bằng $\Lambda S$ modulo $x^{2t}$. Sau đó tính các giá trị lỗi từ [[formal-derivative|đạo hàm hình thức]] $\Lambda'$.

::: theorem thm:bwd-forney (Công thức Forney)
Cho $w \ge 1$. Với $1 \le l \le w$,
$$ Y_l = - \frac{\Omega(X_l^{-1})}{\Lambda'(X_l^{-1})} . $$ {#eq:bwd-forney}
:::

::: proof
Quy tắc tích (@prop:sepn-derivative-rules) cho $\Lambda' = -\sum_r X_r \prod_{m \ne r} (1 - X_m x)$. Tại $x = X_l^{-1}$ chỉ còn lại số hạng với $r = l$, nên $\Lambda'(X_l^{-1}) = -X_l \prod_{m \ne l} (1 - X_m X_l^{-1})$. Giá trị này khác 0, và thương của @eq:bwd-omega-value cho nó là $-Y_l$.
:::

::: lean thm:bwd-forney
:::

Một nhân tử hằng chung của $\Lambda$ và $\Omega$ không ảnh hưởng gì. Trong @ex:bwd-key, ta có $\Lambda' = 10x = 3x$. Với $X_1 = 3$, nghịch đảo là 5, và $Y_1 = -\Omega(5)/\Lambda'(5) = -6/1 = 1$. Với $X_2 = 4$, nghịch đảo là 2, và $Y_2 = -3/6 = 3$.

::: algorithm alg:bwd-forney (Sửa lỗi bằng tìm kiếm Chien và công thức Forney)
1. đầu vào: $y$ và các đa thức $\Lambda$, $\Omega$, đúng sai khác một nhân tử hằng chung
2. nếu $\Lambda(0) = 0$ hoặc $\deg \Lambda > t$: báo thất bại
3. với $i = 0, \dots, n - 1$: nếu $\Lambda(\alpha^{-i}) = 0$, trừ $-\Omega(\alpha^{-i})/\Lambda'(\alpha^{-i})$ khỏi $y_i$
4. nếu tìm được ít hơn $\deg \Lambda$ không điểm, hoặc nếu có một $\Lambda'(\alpha^{-i})$ bằng 0: báo thất bại
5. tính $n - k$ hội chứng của từ mới; nếu có một hội chứng khác 0, báo thất bại
6. trả về từ mới
:::

::: lean alg:bwd-forney
:::

Từ mới khác $y$ ở nhiều nhất $\deg \Lambda \le t$ vị trí. Vậy một từ vượt qua bước 5 chính là từ mã ở khoảng cách không quá $t$.

::: check chk:bwd-pgz
1. Cho $w \le t$ và cho $H_t$ khả nghịch. Có bao nhiêu lỗi?
2. Trên $\mathbb{F}_7$ với $t = 2$, các hội chứng là $1, 2, 4, 1$. Giả sử $w \le 2$. Tìm $w$, $\Lambda$ và lỗi.
3. Vì sao $\Lambda'(X_l^{-1}) \ne 0$, nếu lý giải bằng nghiệm bội?
:::
