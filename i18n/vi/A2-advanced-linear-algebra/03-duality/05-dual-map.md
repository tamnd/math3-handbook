---
title: Ánh xạ đối ngẫu
source: content/A2-advanced-linear-algebra/03-duality/05-dual-map.md
source_hash: "f4b264fd"
translator: agent
reviewed_by: ""
---

Một ánh xạ tuyến tính $T \colon V \to W$ chuyển các vectơ từ $V$ sang $W$. Nó cũng chuyển các phiếm hàm, nhưng theo chiều ngược lại: một phiếm hàm trên $W$ trở thành một phiếm hàm trên $V$ khi ta áp dụng $T$ trước. Mục này định nghĩa ánh xạ đối ngẫu đó và chỉ ra rằng ma trận của nó là ma trận chuyển vị.

## Định nghĩa

::: definition def:dual-map (Ánh xạ đối ngẫu)
Cho $T \colon V \to W$ là tuyến tính. **Ánh xạ đối ngẫu** của $T$ là
$$ T' \colon W^{*} \to V^{*}, \qquad T'(\psi) = \psi \circ T . $$
:::

::: lean def:dual-map
:::

Hợp thành $\psi \circ T$ là tuyến tính từ $V$ vào $F$, nên nó nằm trong $V^{*}$. Ánh xạ $T'$ là tuyến tính: $(\psi_1 + \psi_2) \circ T = \psi_1 \circ T + \psi_2 \circ T$, và $(c\psi) \circ T = c(\psi \circ T)$. @fig:dual-map-diagram trình bày định nghĩa dưới dạng một sơ đồ. Cho $\psi$ trên $W$, có một cách hiển nhiên để có một phiếm hàm trên $V$, và $T'$ chính là cách đó.

::: figure fig:dual-map-diagram {fig=a2-dual-map-diagram width=0.85}
Ánh xạ đối ngẫu. Một phiếm hàm $\psi$ trên $W$ và ánh xạ $T$ kết hợp thành phiếm hàm $\psi \circ T$ trên $V$, là mũi tên cong. Ánh xạ đối ngẫu $T'$ là quy tắc $\psi \mapsto \psi \circ T$, và nó đi từ $W^{*}$ ngược về $V^{*}$.
:::

Ánh xạ đối ngẫu còn được gọi là chuyển vị của $T$. Nhiều sách viết nó là $T^{*}$ hoặc $T^{t}$. Tập này giữ $T^{*}$ cho ánh xạ liên hợp ở Chương 8, một ánh xạ cần đến tích trong.

::: example ex:dual-map-matrix-example (Ánh xạ đối ngẫu của một ánh xạ từ R^2 sang R^3)
Cho $T \colon \mathbb{R}^2 \to \mathbb{R}^3$ là $T(x, y) = (x + y, 2y, x)$, và cho $\psi(u, v, w) = u - w$ trên $\mathbb{R}^3$. Khi đó
$$ T'(\psi)(x, y) = \psi(x + y, 2y, x) = (x + y) - x = y . $$
Viết theo hàng: $\psi$ là hàng $(1, 0, -1)$, và $T'(\psi)$ là hàng $(0, 1)$. Đó là hàng của $\psi$ nhân với ma trận của $T$:
$$ \begin{pmatrix} 1 & 0 & -1 \end{pmatrix} \begin{pmatrix} 1 & 1 \\ 0 & 2 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 0 & 1 \end{pmatrix} . $$
:::

Tổng quát, nếu $T$ là ma trận $A$ tác động lên các cột và $\psi$ là hàng $a$, thì $T'(\psi)$ là hàng $aA$. Viết dưới dạng cột, đó là $A^{\mathsf T} a^{\mathsf T}$, nên ma trận của $T'$ là $A^{\mathsf T}$. Định lý tiếp theo nói điều này với mọi cơ sở.

## Ma trận của ánh xạ đối ngẫu

::: theorem thm:dual-map-matrix (Ma trận của ánh xạ đối ngẫu là ma trận chuyển vị)
Cho $T \colon V \to W$ là tuyến tính, cho $b_1, \dots, b_n$ là một cơ sở của $V$ và $c_1, \dots, c_m$ là một cơ sở của $W$, và cho $A$ là ma trận của $T$ trong các cơ sở này. Khi đó ma trận của $T'$ trong các cơ sở đối ngẫu $\psi_1, \dots, \psi_m$ của $W^{*}$ và $\varphi_1, \dots, \varphi_n$ của $V^{*}$ là $A^{\mathsf T}$.
:::

::: proof
Ma trận $A = (a_{ij})$ được định nghĩa bởi $T b_j = \sum_i a_{ij} c_i$. Áp dụng $T'(\psi_i)$ vào $b_j$:
$$ T'(\psi_i)(b_j) = \psi_i(T b_j) = \psi_i \Big( \sum_k a_{kj} c_k \Big) = a_{ij} . $$
Theo @eq:dual-expansions, một phiếm hàm là tổng các giá trị của nó trên cơ sở nhân với cơ sở đối ngẫu, nên $T'(\psi_i) = \sum_j a_{ij} \varphi_j$. Cột của ma trận của $T'$ ứng với $\psi_i$ chứa các tọa độ $a_{i1}, \dots, a_{in}$, là hàng $i$ của $A$. Vậy ma trận của $T'$ là $A^{\mathsf T}$.
:::

::: lean thm:dual-map-matrix
:::

Vậy [[transpose|phép chuyển vị]] của A1 không phải là một mẹo hình thức. Nó là ma trận của một ánh xạ chạy theo chiều ngược lại, giữa các không gian đối ngẫu. Khi đó quy tắc $(AB)^{\mathsf T} = B^{\mathsf T} A^{\mathsf T}$ của A1 có một lý do, mà mệnh đề tiếp theo đưa ra.

::: proposition prop:dual-map-rules (Các quy tắc cho ánh xạ đối ngẫu)
Cho $T \colon U \to V$ và $S \colon V \to W$ là tuyến tính. Khi đó $(S T)' = T' S'$ và $I_V' = I_{V^{*}}$. Nếu $T$ là một đẳng cấu thì $T'$ cũng vậy, và $(T^{-1})' = (T')^{-1}$.
:::

::: proof
Với $\psi$ trong $W^{*}$, $(ST)'(\psi) = \psi \circ S \circ T = T'(\psi \circ S) = T'(S'(\psi))$. Đẳng thức với ánh xạ đồng nhất là hiển nhiên. Nếu $T$ có nghịch đảo $T^{-1}$ thì $T' (T^{-1})' = (T^{-1} T)' = I'$, và tương tự $(T^{-1})' T' = I'$.
:::

::: lean prop:dual-map-rules
:::

Thứ tự bị đảo vì $T'$ đi ngược. Để kéo một phiếm hàm trên $W$ về $U$, trước hết kéo nó về $V$ qua $S$, rồi về $U$ qua $T$.

## Hạt nhân của ánh xạ đối ngẫu

$T'$ gửi những phiếm hàm nào tới 0? Đó là những phiếm hàm với $\psi \circ T = 0$, tức là những phiếm hàm triệt tiêu tại mọi vectơ $Tv$.

::: proposition prop:dual-map-kernel (Hạt nhân của ánh xạ đối ngẫu)
Với mọi ánh xạ tuyến tính $T \colon V \to W$, với số chiều bất kỳ,
$$ \ker T' = (\operatorname{im} T)^0 . $$ {#eq:dual-kernel}
:::

::: proof
$T'(\psi) = 0$ nghĩa là $\psi(Tv) = 0$ với mọi $v$ trong $V$, tức là $\psi$ bằng không trên $\operatorname{im} T$.
:::

::: lean prop:dual-map-kernel
:::

Vậy $T'$ là đơn ánh đúng khi $\operatorname{im} T$ có linh hóa tử bằng 0, tức là khi $T$ là toàn ánh. Ở đây ta dùng việc một không gian con khác $W$ có linh hóa tử khác không, điều mà bước đầu của chứng minh @prop:dual-annihilator-match chỉ ra với số chiều bất kỳ. Một bài tập mức 2 yêu cầu mệnh đề ảnh gương, rằng $T'$ là toàn ánh đúng khi $T$ là đơn ánh.

::: example ex:dual-map-derivative (Đối ngẫu của đạo hàm)
Cho $D$ là phép lấy đạo hàm trên không gian $\mathcal{P}_2$ các đa thức bậc không quá 2. Khi đó $D'(\operatorname{ev}_0)$ là phiếm hàm $p \mapsto p'(0)$, và $D'(I)$ với $I(p) = \int_0^1 p$ là $p \mapsto \int_0^1 p' = p(1) - p(0)$. Vậy $D'(I) = \operatorname{ev}_1 - \operatorname{ev}_0$: định lý cơ bản của giải tích là một mệnh đề về một ánh xạ đối ngẫu. Ảnh của $D$ là $\mathcal{P}_1$, nên $\ker D'$ là $\mathcal{P}_1^0$, đường thẳng sinh bởi phiếm hàm đọc hệ số của $x^2$.
:::

::: check chk:dual-map
1. Cho $T(x, y) = (2x - y, x + 3y)$ và $\psi(u, v) = u + v$. Tìm $T'(\psi)$.
2. Một ma trận $A$ có cỡ $3 \times 5$. Ánh xạ đối ngẫu của $x \mapsto Ax$ đi giữa những không gian nào, và ma trận của nó trong các cơ sở chính tắc đối ngẫu là gì?
3. Nếu $T$ là ánh xạ không thì $T'$ là gì?
:::
