---
title: "Chứng minh"
source: content/G26-convex-geometry/07-alexandrov-fenchel/04-alfe-proof.md
source_hash: "f64675c7"
translator: agent
reviewed_by: ""
---

## Một ma trận cho một lớp đa giác

Trước hết ta xem ma trận của chứng minh trong mặt phẳng. Cho $\mathcal{C}$ là một lớp đa giác, và cho $M$ là ma trận @eq:alfe-polygon-matrix, sao cho $2V(x, y) = x^{\mathsf T} M y$. Hàng $i$ của $Mx$ là độ dài của cạnh có pháp tuyến $u_i$, như một hàm tuyến tính của $x$. Cố định một đa giác $K \in \mathcal{C}$ nhận $0$ làm một điểm trong, và đặt $c = h(K)$. Khi đó mọi $c_i > 0$. Gọi $\ell_i = (Mc)_i$ là độ dài của cạnh $i$ của $K$, đặt $p_i = \ell_i / c_i$, gọi $P$ là ma trận chéo có các phần tử $p_i$, và đặt $A = P^{-1} M$. Khi đó $Ac = c$, và $\langle x, Ay \rangle_p = x^{\mathsf T} M y = 2V(x, y)$.

Với ngũ giác đều có $c_i = 1$, mỗi cạnh có độ dài $2\tan(\pi/5)$, nên $A = M / (2\tan(\pi/5))$. Chương trình dưới đây dựng $M$, và một phương pháp quay Jacobi tìm các trị riêng của $A$:
$$ 1 , \quad 0 , \quad 0 , \quad -1.618034 , \quad -1.618034 . $$
Trị riêng âm là $-\varphi$, trong đó $\varphi = (1 + \sqrt 5)/2$. Hai trị riêng bằng $0$, vì các phép tịnh tiến $t(z)$ nằm trong hạt nhân. Có đúng một trị riêng dương, nên theo @lem:alfe-hyperbolic, dạng $V$ của lớp có một hướng dương.

```go file=examples/G26/alexandrov/alexandrov.go region=polygonform
// PolygonForm returns the m x m matrix M with 2V(x, y) = x^T M y on the
// class of polygons whose outer normals have the angles phi[0] < ... <
// phi[m-1] (counterclockwise, each gap less than pi). Row i is the edge
// length of the facet with normal i, as a linear function of the numbers.
func PolygonForm(phi []float64) [][]float64 {
    m := len(phi)
    M := make([][]float64, m)
    for i := range M {
        M[i] = make([]float64, m)
    }
    for i := 0; i < m; i++ {
        j := (i + 1) % m
        th := phi[j] - phi[i]
        if j == 0 {
            th += 2 * math.Pi
        }
        // The facets i and j are neighbours at the angle th.
        M[i][j] += 1 / math.Sin(th)
        M[j][i] += 1 / math.Sin(th)
        M[i][i] -= math.Cos(th) / math.Sin(th)
        M[j][j] -= math.Cos(th) / math.Sin(th)
    }
    return M
}
```

Với lớp của hình vuông và $c = (1, 1, 1, 1)$, các bước như trên cho $A = M/2$, trong đó $M$ là ma trận của chu trình, và các trị riêng $1$, $0$, $0$ và $-1$. @fig:alfe-spectrum vẽ các phổ này. Trong mỗi phổ, trị riêng $1$ là đơn, và không có trị riêng nào nằm hẳn giữa $0$ và $1$. Chứng minh dưới đây cho thấy lý do.

::: figure fig:alfe-spectrum {fig=g26-alfe-spectrum width=0.9}
Các trị riêng của ma trận $A$ cho ba lớp: lớp hình vuông, lớp của ngũ giác đều và lớp của hình lập phương với $C_3 = [-1, 1]^3$. Một vạch đánh dấu một trị riêng kép hoặc bội ba. Khoảng được tô màu từ $0$ đến $1$ không chứa trị riêng nào, và $1$ là trị riêng đơn.
:::

## Bất đẳng thức cho một lớp

::: theorem thm:alfe-polytopes (Bất đẳng thức cho một lớp đa diện lồi) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $n \ge 2$, cho $\mathcal{C}$ là một lớp trong $\mathbb{R}^n$ với nón $H$, và cho $C_3, \dots, C_n \in \mathcal{C}$. Với mọi $x \in \mathbb{R}^m$ và $y \in H$,
$$ V(x, y, C_3, \dots, C_n)^2 \ge V(x, x, C_3, \dots, C_n) \, V(y, y, C_3, \dots, C_n) . $$ {#eq:alfe-polytopes}
Nói riêng, @eq:alfe-af đúng với mọi $K, L, C_3, \dots, C_n \in \mathcal{C}$.
:::

Kế hoạch của chứng minh có bốn bước.

1. Dời $C_3$ sao cho các số tựa $c$ của nó dương, và dựng một ma trận $A$ với $Ac = c$ và $\langle x, Ay \rangle_p = nV(x, y, C_3, \dots, C_n)$.
2. Bất đẳng thức trong số chiều $n - 1$, áp dụng cho các mặt tối đa, cho $\langle Ax, Ax \rangle_p \ge \langle x, Ax \rangle_p$, nên không có trị riêng nào nằm trong $(0, 1)$.
3. Các phần tử ngoài đường chéo của $A$ đều $\ge 0$ và dương với các láng giềng. Vậy theo đồ thị các mặt tối đa và @lem:alfe-perron, trị riêng $1$ là trị riêng lớn nhất, và nó là trị riêng đơn.
4. Vậy $A$ có đúng một trị riêng dương, và @lem:alfe-hyperbolic cho @eq:alfe-polytopes.

::: proof
Ta quy nạp theo $n$, cho mọi lớp cùng một lúc. Viết $C = (C_3, \dots, C_n)$, và đặt $Q(x, y) = V(x, y, C)$. Với $y \in H$ ta có $y = h(L)$ với $L \in \mathcal{C}$, và theo @prop:mixv-positive, $Q(y, y) > 0$, vì mọi phần tử đều có điểm trong.

*Trường hợp $n = 2$.* Ở đây $C$ rỗng. Cho $x \in \mathbb{R}^m$ và $y \in H$. Vì $H$ mở, $y + \varepsilon x \in H$ với một $\varepsilon > 0$ nhỏ, nên $y = h(K)$ và $y + \varepsilon x = h(L)$ với $K, L \in \mathcal{C}$. Theo @eq:alfe-plane, $V(y, y + \varepsilon x)^2 \ge V(y, y) \, V(y + \varepsilon x, y + \varepsilon x)$. Theo @eq:alfe-gram với $u = y$ và $v = y + \varepsilon x$, hiệu của hai vế là $\varepsilon^2 (V(x, y)^2 - V(x, x) V(y, y))$. Vậy số này $\ge 0$.

*Bước 1.* Cho $n \ge 3$, và giả thiết định lý đúng trong số chiều $n - 1$. Theo @prop:alfe-multilinear, ta có thể dời $C_3$ theo một vectơ $z$, và $Q$ không thay đổi. Vậy ta có thể giả thiết rằng $0$ là một điểm trong của $C_3$. Khi đó $c = h(C_3)$ có mọi tọa độ $c_i > 0$. Với mỗi mặt tối đa $i$, viết $F^i = (L_i h(C_4), \dots, L_i h(C_n))$, danh sách các vectơ số tựa của $n - 3$ phần tử $\pi_i F_i(C_4), \dots, \pi_i F_i(C_n)$ của $\mathcal{C}_i$ (@lem:alfe-facets, phần 3). Định nghĩa ma trận $M$ cỡ $m \times m$ bởi
$$ (Mx)_i = V_i(L_i x, L_i c, F^i) . $$
Theo @eq:alfe-facet-formula với $x_n = y$, ta có $y^{\mathsf T} M x = nV(x, c, C_4, \dots, C_n, y) = nQ(x, y)$. Vậy $M$ đối xứng. Số $(Mc)_i$ là thể tích hỗn hợp của các mặt tối đa $F_i(C_3), F_i(C_3), F_i(C_4), \dots, F_i(C_n)$ trong $u_i^\perp$. Các mặt tối đa này có điểm trong trong $u_i^\perp$, nên theo @prop:mixv-positive, $(Mc)_i > 0$. Đặt $p_i = (Mc)_i / c_i > 0$, gọi $P$ là ma trận chéo có các phần tử $p_i$, và đặt $A = P^{-1} M$. Khi đó
$$ Ac = c , \qquad \langle x, Ay \rangle_p = x^{\mathsf T} M y = nQ(x, y) . $$ {#eq:alfe-matrix}

*Bước 2.* Cho $x \in \mathbb{R}^m$. Trong lớp $\mathcal{C}_i$ của không gian $u_i^\perp$, ta áp dụng định lý trong số chiều $n - 1$ cho các vectơ $L_i x$ và $L_i c \in H_i$, trong đó $H_i$ là nón của lớp $\mathcal{C}_i$ (@lem:alfe-strong-space), và cho danh sách $F^i$:
$$ (Mx)_i^2 = V_i(L_i x, L_i c, F^i)^2 \ge V_i(L_i x, L_i x, F^i) \, V_i(L_i c, L_i c, F^i) = V_i(L_i x, L_i x, F^i) \, p_i c_i . $$
Chia cho $p_i$, cộng theo $i$, và dùng @eq:alfe-facet-formula với $x_n = c$:
$$ \langle Ax, Ax \rangle_p = \sum_i \frac{(Mx)_i^2}{p_i} \ge \sum_i c_i V_i(L_i x, L_i x, F^i) = nV(x, x, C_4, \dots, C_n, c) = \langle x, Ax \rangle_p . $$
Theo nhận xét sau @lem:alfe-perron, $A$ đối xứng đối với $\langle \cdot, \cdot \rangle_p$, nên nó có các trị riêng thực. Nếu $Ax = \lambda x$ với $x \ne 0$, điều này cho $\lambda^2 \ge \lambda$. Vậy mỗi trị riêng $\ge 1$ hoặc $\le 0$.

*Bước 3.* Cho $i \ne j$. Nếu $j \notin J(i)$, tọa độ $x_j$ không xuất hiện trong $L_i x$, nên $M_{ij} = 0$. Cho $j \in J(i)$. Khi đó $L_i e_j = e'_j / \sin\theta_{ij}$, trong đó $e'_j$ là vectơ đơn vị của $\mathbb{R}^{J(i)}$ ứng với $j$. Áp dụng @eq:alfe-facet-formula trong lớp $\mathcal{C}_i$ có số chiều $n - 1 \ge 2$, với $e'_j$ ở vị trí cuối. Chỉ mặt tối đa $j$ của $\pi_i F_i$ đóng góp:
$$ M_{ij} = \frac{V_{ij}(G_3, \dots, G_n)}{(n - 1) \sin\theta_{ij}} , $$
trong đó $V_{ij}$ là thể tích hỗn hợp trong không gian của gờ, có số chiều $n - 2$, và $G_k$ là gờ của $C_k$ ứng với $u_i$ và $u_j$, được dời vào không gian đó. Các gờ có số chiều $n - 2$, nên theo @prop:mixv-positive, $M_{ij} > 0$. Với $n = 3$, số $V_{ij}(G_3)$ là độ dài của cạnh của $C_3$. Vậy đồ thị của $M$ là đồ thị các mặt tối đa của $P_0$, và theo @cor:fltc-facet-graph, đồ thị này liên thông. Đặt $S = P^{-1/2} M P^{-1/2}$. Ma trận này đối xứng và bất khả quy, các phần tử ngoài đường chéo của nó đều $\ge 0$, và $P^{1/2} c$ là một vectơ riêng dương của $S$ ứng với trị riêng $1$. Theo @lem:alfe-perron, $1$ là trị riêng lớn nhất của $S$, và nó là trị riêng đơn.

*Bước 4.* Các ma trận $A$ và $S$ có cùng các trị riêng. Theo Bước 2 và Bước 3, có đúng một trị riêng dương. Dạng $nQ(x, y) = x^{\mathsf T} M y$ bằng $(P^{1/2} x)^{\mathsf T} S (P^{1/2} y)$. Vậy theo điều kiện 5 của @lem:alfe-hyperbolic và nhận xét về phép đổi biến sau bổ đề đó, $Q$ có một hướng dương. Với $y \in H$ ta có $Q(y, y) > 0$, và điều kiện 4 cho @eq:alfe-polytopes.
:::

Chứng minh này theo phác thảo cho đa diện lồi của Shenfeld và van Handel [@shenfeldvanhandel2019, Section 5]. Chứng minh chính của họ dùng các vật thể trơn, và chứng minh đầu tiên của Alexandrov dùng đa diện lồi. Phép quy nạp không cho trực tiếp @eq:alfe-polytopes. Nó cho một phát biểu yếu hơn: không có trị riêng nào của $A$ nằm trong $(0, 1)$. Bổ đề Perron làm nốt phần còn lại.

## Lớp của hình lập phương

Cho $\mathcal{C}$ là lớp của hình lập phương, với các pháp tuyến $e_1, -e_1, e_2, -e_2, e_3, -e_3$, và cho $n = 3$ và $C_3 = [-1, 1]^3$. Khi đó $c = (1, \dots, 1)$. Hai pháp tuyến là láng giềng, trừ khi chúng đối nhau, và mọi góc đều bằng $\pi/2$. Theo Bước 3, $M_{ij}$ là độ dài $2$ của một cạnh chia cho $2$, nên $M_{ij} = 1$ với các láng giềng. Các phần tử đường chéo bằng $0$, vì $(L_i e_i)_j = -\cot\theta_{ij} = 0$. Vậy $M$ là ma trận của đồ thị của khối bát diện. Mỗi hàng có bốn phần tử $1$, nên $p_i = 4$ và $A = M/4$. Các trị riêng của $M$ là $4$, trị riêng bội ba $0$ và trị riêng kép $-2$, nên các trị riêng của $A$ là
$$ 1 , \quad 0 , \quad 0 , \quad 0 , \quad -\tfrac12 , \quad -\tfrac12 . $$
Một lần nữa $1$ là trị riêng đơn, và ba số không đến từ các phép tịnh tiến. Để kiểm tra, $c^{\mathsf T} M c = 24 = 3 \operatorname{vol}(C_3)$. Chương trình cũng dựng $M$ cho một hộp $C_3$ có các cạnh $2$, $4$ và $6$, trong đó $M_{ij}$ bằng nửa độ dài của cạnh chung, và nó co giãn $M$ như trong Bước 1. Nó tìm được cùng sáu trị riêng của $A$.

```go file=examples/G26/alexandrov/alexandrov.go region=scaled
// ScaledForm returns S = P^(-1/2) M P^(-1/2), where p_i = (Mh)_i / h_i
// for the vector h of the body C_3 (all h_i > 0). Then Ah = h for
// A = P^(-1) M, and S has the same eigenvalues as A.
func ScaledForm(M [][]float64, h []float64) [][]float64 {
    m := len(M)
    p := make([]float64, m)
    for i := 0; i < m; i++ {
        for j := 0; j < m; j++ {
            p[i] += M[i][j] * h[j]
        }
        p[i] /= h[i]
    }
    S := make([][]float64, m)
    for i := range S {
        S[i] = make([]float64, m)
        for j := range S[i] {
            S[i][j] = M[i][j] / math.Sqrt(p[i]*p[j])
        }
    }
    return S
}
```

::: check chk:alfe-proof

1. Trong chứng minh cho $n = 2$, vì sao ta cần $y \in H$ mà không chỉ cần $Q(y, y) > 0$?
2. Với lớp của hình lập phương và $C_3 = [-1, 1]^3$, tính $(Mx)_1$ khi $x$ là vectơ đơn vị thứ nhất và khi $x$ là vectơ đơn vị thứ ba của $\mathbb{R}^6$, với các pháp tuyến theo thứ tự $e_1, -e_1, e_2, -e_2, e_3, -e_3$.
3. Bước nào của chứng minh dùng tính liên thông của đồ thị các mặt tối đa, và điều gì hỏng nếu không có nó?
:::
