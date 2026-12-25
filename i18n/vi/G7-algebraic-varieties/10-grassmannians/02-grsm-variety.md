---
title: "Đa tạp đại số Grassmann"
source: content/G7-algebraic-varieties/10-grassmannians/02-grsm-variety.md
source_hash: "6e868917"
translator: agent
reviewed_by: ""
---

## Từ một không gian con đến một điểm

Cho $0 < r < n$, và cho $e_0, \dots, e_{n - 1}$ là cơ sở chính tắc của $k^n$. Ta đánh số từ $0$, để các điểm $[x_0 : \dots : x_{n - 1}]$ của $\mathbb{P}^{n - 1}$ là các không gian con một chiều của $k^n$. Như trong A2, $\mathrm{Gr}(r, n)$ là tập các không gian con $r$ chiều của $k^n$. Một không gian con như thế cũng chính là một không gian con tuyến tính có số chiều $r - 1$ của $\mathbb{P}^{n - 1}$. Vậy $\mathrm{Gr}(1, n) = \mathbb{P}^{n - 1}$, và $\mathrm{Gr}(2, 4)$ là tập các đường thẳng của $\mathbb{P}^3$. Với $r = 0$ và với $r = n$ tập này có một phần tử, và ta bỏ qua các trường hợp đó.

Ta mô tả một không gian con $W$ bằng một ma trận $M$ cỡ $r \times n$ có các hàng là một cơ sở của $W$. Một cơ sở khác cho ma trận $gM$ với $g \in \mathrm{GL}_r(k)$. Với một tập $I$ gồm $r$ số cột, gọi $p_I(M)$ là định thức con của $M$ với các cột trong $I$, theo thứ tự tăng dần. Khi đó $p_I(gM) = \det(g) \, p_I(M)$. Đây là các [[plucker-coordinates|tọa độ Plücker]] của $W$ (@def:wedge-decomposable; ở đó các vectơ cơ sở là các cột). Với hai hàng $u$ và $v$ ta viết $p_{ij} = u_iv_j - u_jv_i$. Cách viết này có nghĩa với mọi $i$ và $j$, với $p_{ji} = -p_{ij}$.

::: example ex:grsm-line (Tọa độ của một đường thẳng)
Cho $L$ là đường thẳng trong $\mathbb{P}^3$ đi qua $[1 : 0 : 2 : 3]$ và $[0 : 1 : 4 : 5]$. Ma trận là
$$ M = \begin{pmatrix} 1 & 0 & 2 & 3 \\ 0 & 1 & 4 & 5 \end{pmatrix} , \qquad (p_{01}, p_{02}, p_{03}, p_{12}, p_{13}, p_{23}) = (1, 4, 5, -2, -3, -2) . $$
Sáu số này không độc lập với nhau: ta có $p_{01}p_{23} - p_{02}p_{13} + p_{03}p_{12} = -2 + 12 - 10 = 0$. Hai điểm khác $[1 : 1 : 6 : 8]$ và $[1 : -1 : -2 : -2]$ của $L$ cho $-2$ lần các số này, vì phép đổi cơ sở có định thức $-2$.
:::

Theo @prop:wedge-subspace điểm $[p_I(W)]$ xác định $W$. Với $r = 2$, @thm:wedge-decomposable mô tả các điểm xuất hiện bằng những phương trình bậc hai. Chứng minh tiếp theo tìm các phương trình bậc cao hơn cho mọi $r$.

::: theorem thm:grsm-embedding (Các không gian con lập thành một đa tạp xạ ảnh) {lean="none: thư viện này chỉ có các hệ thức Plücker cho r = 2, chưa có tính đơn ánh và ảnh đóng"}
Cho $0 < r < n$ và $N = \binom{n}{r} - 1$. Ánh xạ
$$ \mathrm{Gr}(r, n) \to \mathbb{P}^N , \qquad W \mapsto [p_I(W)]_I , $$ {#eq:grsm-embedding}
là đơn ánh, và ảnh của nó đóng trong $\mathbb{P}^N$. Với $r = 2$ ảnh là tập không điểm của các dạng $p_{ab}p_{cd} - p_{ac}p_{bd} + p_{ad}p_{bc}$ với $a < b < c < d$.
:::

::: proof
Đặt $V = k^n$. Gọi $w_1, \dots, w_r$ là một cơ sở của $W$. Các số $p_I$ là các tọa độ của vectơ $w_1 \wedge \dots \wedge w_r$ của $\Lambda^r V$ trong cơ sở gồm các tích ngoài $e_I$ (@eq:wedge-coords). Ánh xạ là đơn ánh theo @prop:wedge-subspace. Ảnh gồm các điểm $[\omega]$ với một $\omega \ne 0$ [[decomposable-k-vector|khả phân]]. Phát biểu cuối cùng là @thm:wedge-decomposable. Với $r = 2$ và $n = 3$ không có dạng nào như thế, và mọi điểm của $\mathbb{P}^2$ đều nằm trong ảnh.

Để chứng tỏ rằng ảnh là đóng, ta tìm xem khi nào $\omega$ khả phân. Cho $\omega \in \Lambda^r V$ với $\omega \ne 0$, và xét ánh xạ tuyến tính
$$ \mu_\omega : V \to \Lambda^{r + 1}V , \qquad v \mapsto v \wedge \omega . $$
Chọn một cơ sở $v_1, \dots, v_n$ của $V$ có $m$ vectơ đầu là một cơ sở của $\ker \mu_\omega$. Viết $\omega = \sum_J c_J v_J$ với các tích ngoài $v_J$ của các vectơ cơ sở. Cho $i \le m$. Các tích $v_i \wedge v_J$ với $i \notin J$ là các vectơ cơ sở khác nhau của $\Lambda^{r + 1}V$, sai khác dấu. Vậy $v_i \wedge \omega = 0$ cho $c_J = 0$ với mỗi $J$ không chứa $i$. Do đó chỉ các tập $J$ với $\{ 1, \dots, m \} \subseteq J$ xuất hiện trong $\omega$. Vì $\omega \ne 0$, ta được $m \le r$. Nếu $m = r$ thì $\omega = c \, v_1 \wedge \dots \wedge v_r$, nên $\omega$ khả phân. Ngược lại, nếu $\omega = w_1 \wedge \dots \wedge w_r \ne 0$ thì $r$ vectơ độc lập $w_i$ nằm trong hạt nhân, nên $m = r$.

Vậy $\omega$ khả phân khi và chỉ khi $\dim \ker \mu_\omega \ge r$, tức là khi và chỉ khi hạng của $\mu_\omega$ nhiều nhất là $n - r$. Các phần tử của ma trận của $\mu_\omega$ là $0$ hoặc là các tọa độ của $\omega$, sai khác dấu. Điều kiện về hạng nói rằng mọi định thức con cỡ $n - r + 1$ của ma trận này bằng $0$. Các định thức con này là các dạng theo các tọa độ của $\omega$, nên ảnh là một đa tạp xạ ảnh.
:::

::: definition def:grsm-variety (Đa tạp đại số Grassmann)
Cho $0 < r < n$. Ảnh của ánh xạ @eq:grsm-embedding là **đa tạp đại số Grassmann** $\mathrm{Gr}(r, n)$, một đa tạp xạ ảnh trong $\mathbb{P}^N$. Bản thân ánh xạ là **phép nhúng Plücker**.
:::

::: lean def:grsm-variety
:::

Từ bây giờ ta không phân biệt một không gian con $W$ và điểm $[p_I(W)]$ của nó. Một cơ sở khác của $k^n$ làm các tọa độ $p_I$ thay đổi theo một ánh xạ tuyến tính khả nghịch của $\Lambda^r k^n$. Vậy nó chỉ làm đa tạp thay đổi theo một ánh xạ xạ ảnh của $\mathbb{P}^N$, và mọi ma trận $g \in \mathrm{GL}_n(k)$ cho một tự đẳng cấu $W \mapsto g(W)$ của đa tạp $\mathrm{Gr}(r, n)$. Ta thường dùng điều này để đưa một không gian con về một vị trí tốt.

## Các bản đồ

Gần một điểm của $\mathbb{P}^{n - 1}$ ta chia cho một tọa độ khác $0$. Với $\mathrm{Gr}(r, n)$ ta nhân với nghịch đảo của một khối $r \times r$ khả nghịch.

::: example ex:grsm-chart (Các đường thẳng với $p_{01} \ne 0$)
Cho $W \in \mathrm{Gr}(2, 4)$ với $p_{01}(W) \ne 0$. Hai cột đầu của một ma trận $M$ của $W$ lập thành một ma trận khả nghịch $g$, và $g^{-1}M$ là ma trận duy nhất của $W$ có dạng
$$ \begin{pmatrix} 1 & 0 & a & b \\ 0 & 1 & c & d \end{pmatrix} , \qquad (p_{01}, p_{02}, p_{03}, p_{12}, p_{13}, p_{23}) = (1, c, d, -a, -b, ad - bc) . $$ {#eq:grsm-chart}
Vậy $a, b, c, d$ là các tọa độ trên tập $p_{01} \ne 0$, và mọi điểm của $\mathbb{A}^4$ đều xuất hiện. Bốn số này lại là các tọa độ Plücker, sai khác dấu, và tọa độ cuối cùng $p_{23} = ad - bc$ được suy ra từ các tọa độ khác. Trong @fig:grsm-chart có vẽ bản đồ này và một bản đồ khác.
:::

::: figure fig:grsm-chart {fig=g7-grsm-chart width=0.9}
Các bản đồ $p_{01} \ne 0$ và $p_{13} \ne 0$ của $\mathrm{Gr}(2, 4)$. Các cột tô màu chứa ma trận đơn vị, và bốn phần tử còn lại là tự do. Một đường thẳng có cả hai định thức con $p_{01}$ và $p_{13}$ khác $0$ thì có một ma trận thuộc mỗi dạng.
:::

::: proposition prop:grsm-charts (Các bản đồ của đa tạp Grassmann) {lean="none: Mathlib has no Grassmannian as a projective variety with its charts, so the isomorphism of G_I with affine space has no statement there"}
Cho $0 < r < n$. Với một tập $I \subset \{ 0, \dots, n - 1 \}$ có $r$ phần tử, gọi $G_I$ là tập mọi $W \in \mathrm{Gr}(r, n)$ với $p_I(W) \ne 0$.

1. Các tập $G_I$ là mở và phủ $\mathrm{Gr}(r, n)$, và mỗi $G_I$ đẳng cấu với $\mathbb{A}^{r(n - r)}$.
2. Đa tạp $\mathrm{Gr}(r, n)$ là một đa tạp trơn bất khả quy có số chiều $r(n - r)$. Nó là một đa tạp hữu tỉ.
:::

::: proof
1. Tập $G_I$ là phần của $\mathrm{Gr}(r, n)$ trong một mảnh afin chuẩn của $\mathbb{P}^N$, nên nó mở. Có một định thức con của $W$ khác $0$, nên các tập này lập thành một phủ.

   Gọi $i_1 < \dots < i_r$ là các phần tử của $I$. Như trong ví dụ, mỗi $W \in G_I$ có đúng một ma trận $X$ có các cột trong $I$ lập thành ma trận đơn vị. Ngược lại, mọi ma trận như thế có hạng $r$ và cho một điểm của $G_I$. Các phần tử còn lại $x_{lj}$, với $1 \le l \le r$ và $j \notin I$, là tùy ý. Đây là một song ánh giữa $G_I$ và $\mathbb{A}^{r(n - r)}$. Ta chứng tỏ rằng nó là một cấu xạ theo cả hai chiều, bằng @prop:mrat-to-affine.

   Từ $X$ đến $W$: ta có $p_I = 1$, và các tọa độ còn lại $p_J/p_I$ là các định thức con của $X$, nên chúng là các đa thức theo các $x_{lj}$. Từ $W$ đến $X$: gọi $J$ là tập $I$ với $i_l$ được thay bằng $j \notin I$. Lấy ma trận đơn vị trong các cột $I$, và đặt cột $j$ vào chỗ thứ $l$. Ma trận mới có định thức $x_{lj}$. Nó có các cột của $J$, có thể theo một thứ tự khác, nên $x_{lj} = \pm p_J/p_I$. Đây là một hàm chính quy trên $G_I$.

2. *Hai bản đồ bất kỳ giao nhau.* Cho $I \ne J$, và chọn một song ánh $\sigma : I \setminus J \to J \setminus I$. Cho $W$ sinh bởi các vectơ $e_i$ với $i \in I \cap J$ và $e_i + e_{\sigma(i)}$ với $i \in I \setminus J$. Trong các cột $I$, và cả trong các cột $J$, các vectơ này lập thành một ma trận đơn vị, sai khác thứ tự các cột. Vậy $p_I(W) \ne 0$ và $p_J(W) \ne 0$.

   *Bất khả quy.* Cho $O$ và $O'$ là các tập con mở khác rỗng của $\mathrm{Gr}(r, n)$. Khi đó $O$ giao với một $G_I$ nào đó, và $O'$ giao với một $G_J$ nào đó. Tập $G_I \cap G_J$ là mở và khác rỗng. Bản đồ $G_I$ bất khả quy, nên $O$ giao với $G_I \cap G_J$. Cũng như thế $O'$ giao với $G_I \cap G_J$. Tập này mở trong $G_I$, nên nó bất khả quy, và hai tập con mở khác rỗng của nó giao nhau. Do đó $O \cap O' \ne \emptyset$.

   *Phần còn lại.* Một tập con mở khác rỗng của một đa tạp bất khả quy có cùng số chiều (@thm:vdim-trdeg), nên số chiều là $r(n - r)$. Mỗi điểm có một lân cận đẳng cấu với một không gian afin, nên nó là một điểm trơn (@def:tspc-smooth). Bản đồ $G_I$ cũng đẳng cấu với một tập con mở của $\mathbb{P}^{r(n - r)}$. Vậy $\mathrm{Gr}(r, n)$ song hữu tỉ với không gian xạ ảnh này.
:::

Với $r = 1$ các bản đồ là các mảnh afin chuẩn của $\mathbb{P}^{n - 1}$. Các đường thẳng của $\mathbb{P}^3$ có số chiều $2 \cdot 2 = 4$, như ta đã đoán trong @sec:grsm-opening.

::: pitfall pit:grsm-charts (Một bản đồ không cho thấy mọi đường thẳng)
Xét một đường thẳng nằm trong mặt phẳng $x_0 = 0$, hoặc trong mặt phẳng $x_1 = 0$, hoặc cắt đường thẳng $x_0 = x_1 = 0$. Đường thẳng ấy không xuất hiện trong bản đồ @eq:grsm-chart. Mọi đường thẳng này có $p_{01} = 0$. Chúng nằm ở vô cực của bản đồ. Đếm số chiều trong một bản đồ thì an toàn, vì bản đồ là trù mật. Lập danh sách các đường thẳng đặc biệt thì không.
:::

## Giữa đường thẳng và tọa độ

Chứng minh của @prop:grsm-charts cũng cho một phương pháp để tìm không gian con.

::: algorithm alg:grsm-plucker (Tọa độ Plücker và chiều ngược lại)
*Đầu vào:* sáu phần tử $p_{01}, p_{02}, p_{03}, p_{12}, p_{13}, p_{23}$ của một trường, không phải tất cả bằng $0$. *Đầu ra:* hai điểm sinh ra đường thẳng có các tọa độ Plücker này, hoặc câu trả lời rằng không có đường thẳng nào như thế.

1. Nếu $p_{01}p_{23} - p_{02}p_{13} + p_{03}p_{12} \ne 0$, trả lời “không có đường thẳng” và dừng.
2. Chọn $a < b$ với $p_{ab} \ne 0$. Đặt $p_{ii} = 0$ và $p_{ji} = -p_{ij}$.
3. Trả về các điểm $[p_{a0} : p_{a1} : p_{a2} : p_{a3}]$ và $[p_{b0} : p_{b1} : p_{b2} : p_{b3}]$.
:::

Hai hàng có ma trận đơn vị trong các cột $a$ và $b$, sai khác nhân tử $p_{ab}$ cùng thứ tự và dấu của các hàng. Vậy đây là ma trận của bản đồ $p_{ab} \ne 0$. Với các số của @ex:grsm-line và $a = 0$, $b = 1$ ta được $(0, 1, 4, 5)$ và $(-1, 0, -2, -3)$. Hai hàng này sinh ra đường thẳng của ví dụ. Hàm `Line` trong `examples/G7/grassmannian` làm điều này trên $\mathbb{F}_p$.

```go file=examples/G7/grassmannian/grassmannian.go region=line
if Q(q, p) != 0 {
    return u, v, false
}
for n, ab := range pairs {
    if q[n] == 0 {
        continue
    }
    for i := range 4 {
        u[i] = mod(at(q, ab[0], i), p)
        v[i] = mod(at(q, ab[1], i), p)
    }
    return u, v, true
}
return u, v, false // all six numbers are 0
```

::: check chk:grsm-variety
1. Tìm một đường thẳng trong $\mathbb{P}^3$ có đúng một trong sáu tọa độ $p_{ij}$ khác $0$. Có bao nhiêu đường thẳng như thế?
2. Đường thẳng nào có các tọa độ $(p_{01}, p_{02}, p_{03}, p_{12}, p_{13}, p_{23}) = (0, 1, 1, 1, 1, 0)$?
:::
