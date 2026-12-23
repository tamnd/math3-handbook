---
title: Định lý đồ thị đóng
source: content/N7-functional-analysis/05-baire-at-work/05-omap-closed-graph.md
source_hash: "2cf73946"
translator: agent
reviewed_by: ""
---

Để chứng minh một ánh xạ tuyến tính $T$ bị chặn, ta phải chỉ ra rằng $x_n \to x$ kéo theo $T x_n \to T x$. Định lý đồ thị đóng cho phép ta giả sử rằng $T x_n$ hội tụ, và khi đó ta chỉ còn phải nhận diện giới hạn. Nhiều toán tử của giải tích chỉ tác động trên một không gian con, nên ta cho phép toán tử có một miền xác định.

## Toán tử đóng

Cho $X$ và $Y$ là các không gian định chuẩn. Tích $X \times Y$ có chuẩn $\lVert (x, y) \rVert = \lVert x \rVert + \lVert y \rVert$. Một dãy hội tụ trong $X \times Y$ khi và chỉ khi cả hai tọa độ đều hội tụ, và nếu $X$ và $Y$ là các không gian Banach thì $X \times Y$ cũng vậy.

::: definition def:omap-closed-operator (Toán tử đóng)
Cho $X$ và $Y$ là các không gian định chuẩn, cho $\operatorname{dom} T$ là một không gian con của $X$, và cho $T \colon \operatorname{dom} T \to Y$ tuyến tính. Đồ thị của $T$ là $\Gamma_T = \{ (x, T x) : x \in \operatorname{dom} T \} \subseteq X \times Y$. Toán tử $T$ là một **toán tử đóng** nếu $\Gamma_T$ đóng trong $X \times Y$.
:::

::: lean def:omap-closed-operator
:::

Vậy $T$ là một toán tử đóng khi nó có tính chất sau: nếu $x_n \in \operatorname{dom} T$, $x_n \to x$ và $T x_n \to y$, thì $x \in \operatorname{dom} T$ và $T x = y$. Một toán tử bị chặn trên toàn bộ $X$ là một toán tử đóng. Tính liên tục đòi hỏi $T x_n$ hội tụ và có giới hạn đúng. Tính đóng chỉ đòi hỏi giới hạn là đúng nếu nó tồn tại.

Chuẩn đồ thị của $T$ là $\lVert x \rVert_T = \lVert x \rVert + \lVert T x \rVert$ trên $\operatorname{dom} T$. Ánh xạ $x \mapsto (x, T x)$ là một phép đẳng cự từ $\operatorname{dom} T$ với chuẩn đồ thị lên $\Gamma_T$. Vậy nếu $X$ và $Y$ là các không gian Banach, thì $T$ là một toán tử đóng khi và chỉ khi chuẩn đồ thị làm cho $\operatorname{dom} T$ đầy đủ. Với chuẩn này, $T$ có chuẩn không quá $1$, vì $\lVert T x \rVert \le \lVert x \rVert_T$. Vậy một toán tử đóng trở thành một toán tử bị chặn khi ta trang bị cho miền xác định của nó chuẩn mạnh hơn này.

::: theorem thm:omap-closed-graph (Định lý đồ thị đóng)
Cho $X$ và $Y$ là các không gian Banach, và cho $T \colon X \to Y$ là một ánh xạ tuyến tính trên toàn bộ $X$. Nếu $T$ là một toán tử đóng, thì $T$ bị chặn.
:::

::: proof
Đồ thị $\Gamma_T$ là một không gian con đóng của không gian Banach $X \times Y$, nên nó là một không gian Banach. Ánh xạ $\Pi (x, T x) = x$ đi từ $\Gamma_T$ lên $X$, tuyến tính, đơn ánh và bị chặn, vì $\lVert x \rVert \le \lVert x \rVert + \lVert T x \rVert$. Vậy @thm:omap-bounded-inverse cho một cận $C$ của chuẩn của nghịch đảo $x \mapsto (x, T x)$ của nó. Khi đó $\lVert x \rVert + \lVert T x \rVert \le C \lVert x \rVert$, và $\lVert T x \rVert \le C \lVert x \rVert$.
:::

::: lean thm:omap-closed-graph
:::

Đây là **định lý đồ thị đóng**. @fig:omap-closed-graph minh họa chứng minh trên mặt phẳng.

::: figure fig:omap-closed-graph {fig=n7-omap-closed-graph width=0.5}
Chứng minh của định lý đồ thị đóng. Đồ thị $\Gamma_T$ là một tập đóng trong $X \times Y$, nên nó chứa giới hạn $(x, T x)$ của các điểm của nó, và $\Gamma_T$ là một không gian Banach. Phép chiếu $\Pi$ biến $\Gamma_T$ một cách đơn ánh lên $X$, và nghịch đảo $x \mapsto (x, T x)$ của nó là một toán tử bị chặn.
:::

## Đạo hàm

Đạo hàm là ví dụ đầu tiên về một toán tử đóng không bị chặn.

::: proposition prop:omap-derivative-closed (Đạo hàm là toán tử đóng)
Đặt $D f = f'$ với $\operatorname{dom} D = C^1[0, 1]$, xem như một toán tử từ $C[0, 1]$ vào $C[0, 1]$, cả hai đều với chuẩn max.

1. $D$ là một toán tử đóng.
2. $D$ không phải là một toán tử bị chặn.
3. Thu hẹp của $D$ lên các đa thức không phải là một toán tử đóng.
:::

::: proof
1. @exr:omap-derivative-closed yêu cầu bạn chứng minh phần này.
2. Đặt $f_n(x) = \sin(n x)/n$. Khi đó $\lVert f_n \rVert_\infty \le 1/n$, và $\lVert D f_n \rVert_\infty = \lVert \cos(n x) \rVert_\infty = 1$.
3. Đặt $p_n(x) = \sum_{k=0}^n x^k / k!$. Khi đó $p_n \to e^x$ và $p_n' = p_{n-1} \to e^x$ đều trên $[0, 1]$, nhưng $e^x$ không phải là một đa thức.
:::

::: lean prop:omap-derivative-closed
:::

Theo phần 1, chuẩn đồ thị $\lVert f \rVert_\infty + \lVert f' \rVert_\infty$ của $D$ làm cho $C^1[0, 1]$ đầy đủ, như Mục 5.3 đã dùng. @fig:omap-graph minh họa các hàm của phần 2. Các hàm nhỏ có thể có đạo hàm lớn, nên $D$ không phải là một toán tử bị chặn. Nhưng theo phần 1, $D$ là một toán tử đóng. Giờ đây định lý đồ thị đóng cho thấy miền xác định là quan trọng. Không có toán tử đóng nào trên toàn bộ $C[0, 1]$ mở rộng $D$, vì định lý đồ thị đóng sẽ cho một cận cho toán tử đó, và do đó cho $D$. Phần 3 chỉ ra rằng một miền xác định nhỏ hơn có thể làm mất tính đóng. Bao đóng của đồ thị của $D$ trên các đa thức là đồ thị của $D$ trên $C^1[0, 1]$. Thật vậy, với $f \in C^1[0, 1]$, @thm:sw-weierstrass cho các đa thức $q_n \to f'$ đều, và $p_n(x) = f(0) + \int_0^x q_n$ thỏa $p_n \to f$ và $p_n' = q_n \to f'$. Một toán tử là đóng được nếu bao đóng của đồ thị của nó là đồ thị của một toán tử, gọi là bao đóng của nó.

::: figure fig:omap-graph {fig=n7-omap-graph width=0.95}
Các hàm $f_n(x) = \sin(n x)/n$ trên $[0, \pi]$ với $n = 1, 4, 16$ (trái) dần tới $0$ đều. Các đạo hàm $\cos(n x)$ của chúng (phải) vẫn có chuẩn $1$. Hình vẽ dùng $[0, \pi]$ thay cho $[0, 1]$ để thấy trọn vòm của $\sin x$ khi $n = 1$.
:::

## Ma trận trên $\ell^2$

Định lý đồ thị đóng thường chứng minh được rằng một công thức cho một toán tử bị chặn. Cho $(a_{ij})$ là một ma trận thực vô hạn có các hàng $r_i = (a_{i1}, a_{i2}, \ldots)$ nằm trong $\ell^2$, và đặt
$$ (A x)_i = \sum_{j=1}^\infty a_{ij} x_j = \langle r_i, x \rangle , \qquad x \in \ell^2 . $$
Giả sử $A x \in \ell^2$ với mỗi $x \in \ell^2$. Khi đó $A$ là một toán tử bị chặn trên $\ell^2$.

Để chứng minh $A$ là một toán tử đóng, cho $x_n \to x$ và $A x_n \to y$ trong $\ell^2$. Với mỗi $i$, tọa độ $(A x_n)_i = \langle r_i, x_n \rangle$ dần tới $\langle r_i, x \rangle = (A x)_i$. Nó cũng dần tới $y_i$, vì $|z_i| \le \lVert z \rVert$ với mỗi $z \in \ell^2$. Vậy $y = A x$, và @thm:omap-closed-graph chỉ ra rằng $A$ là một toán tử bị chặn. Một chứng minh trực tiếp phải ước lượng $\sum_i \langle r_i, x \rangle^2$ cho mọi $x$ cùng một lúc. Định lý đồ thị đóng chỉ xét từng tọa độ một, và nó không cho cận nào của $\lVert A \rVert$. Cùng chứng minh đó đúng cho một ánh xạ tuyến tính $T \colon X \to Y$ giữa các không gian Banach khi $f \circ T$ là một phiếm hàm bị chặn với mỗi $f$ trong một họ các phiếm hàm bị chặn tách các điểm của $Y$.

## Toán tử đối xứng

Cho $H$ là một không gian Hilbert thực. Một ánh xạ tuyến tính $T \colon H \to H$ là đối xứng nếu $\langle T x, y \rangle = \langle x, T y \rangle$ với mọi $x, y \in H$.

::: theorem thm:omap-hellinger-toeplitz (Định lý Hellinger-Toeplitz)
Một ánh xạ tuyến tính đối xứng $T$ xác định trên toàn bộ một không gian Hilbert $H$ là bị chặn.
:::

::: proof
Ta chứng minh $T$ là một toán tử đóng. Cho $x_n \to x$ và $T x_n \to z$. Với mỗi $y \in H$,
$$ \langle z, y \rangle = \lim_n \langle T x_n, y \rangle = \lim_n \langle x_n, T y \rangle = \langle x, T y \rangle = \langle T x, y \rangle . $$
Vậy $z = T x$, và @thm:omap-closed-graph chỉ ra rằng $T$ là một toán tử bị chặn.
:::

::: lean thm:omap-hellinger-toeplitz
:::

Đây là **định lý Hellinger-Toeplitz**. Một toán tử đối xứng bị chặn là [[self-adjoint-operator|tự liên hợp]]. Định lý này có một hệ quả cho vật lý. Trong cơ học lượng tử, toán tử vị trí $(M f)(x) = x f(x)$ trên $L^2(\mathbb{R})$ là đối xứng trên các hàm có $x f \in L^2(\mathbb{R})$, và nó không phải là một toán tử bị chặn. Theo định lý, không có toán tử đối xứng nào trên toàn bộ $L^2(\mathbb{R})$ mở rộng nó. Vậy các toán tử của cơ học lượng tử chỉ tác động trên các không gian con trù mật. N12 nghiên cứu các toán tử như vậy: các toán tử đóng có miền xác định trù mật, các toán tử liên hợp của chúng, và lý thuyết phổ của chúng.

::: check chk:omap-closed-graph
1. Chứng minh rằng hạt nhân của một toán tử đóng là một không gian con đóng. Một ánh xạ tuyến tính $T \colon \ell^2 \to \ell^2$ với hạt nhân $\{0\}$ có luôn là một toán tử đóng không?
2. Trên $\ell^2$, đặt $M x = (k x_k)$, với miền xác định gồm các $x$ có $(k x_k) \in \ell^2$. Chứng minh rằng $M$ là một toán tử đóng nhưng không bị chặn.
3. Chứng minh của @thm:omap-hellinger-toeplitz dùng ở đâu giả thiết miền xác định của $T$ là toàn bộ $H$?
:::
