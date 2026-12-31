---
title: "Các đa diện lồi có chung một quạt"
source: content/G26-convex-geometry/07-alexandrov-fenchel/03-alfe-fan.md
source_hash: "f0d77937"
translator: agent
reviewed_by: ""
---

## Một lớp đa diện lồi

Chứng minh bất đẳng thức trước hết làm việc với các đa diện lồi có cùng các pháp tuyến của mặt tối đa và cùng cấu trúc tổ hợp. Trong mục này $n \ge 1$.

::: definition def:alfe-class (Lớp của một đa diện đơn) {lean="none: Mathlib không có quạt pháp tuyến"}
Cho $P_0 \subseteq \mathbb{R}^n$ là một đa diện đơn có điểm trong. Lớp của $P_0$ là tập $\mathcal{C}$ gồm mọi đa diện lồi trong $\mathbb{R}^n$ đẳng cấu mạnh với $P_0$ (@def:pltp-strongly-isomorphic). Viết $U(P_0) = \{u_1, \dots, u_m\}$, và với một đa diện lồi $K \in \mathcal{C}$, gọi $h(K) = (h_K(u_1), \dots, h_K(u_m)) \in \mathbb{R}^m$ là vectơ số tựa của nó.
:::

::: proposition prop:alfe-class (Các phần tử của một lớp) {lean="none: Mathlib không có quạt pháp tuyến"}
Cho $\mathcal{C}$ là lớp của $P_0$.

1. Mỗi $K \in \mathcal{C}$ là đa diện đơn, có điểm trong và có quạt pháp tuyến của $P_0$, và $U(K) = \{u_1, \dots, u_m\}$.
2. Mỗi $K \in \mathcal{C}$ thỏa mãn $K = \{ x : \langle u_i, x \rangle \le h_K(u_i), \ i = 1, \dots, m \}$. Vậy $h(K)$ xác định $K$.
3. Nếu $K, L \in \mathcal{C}$, $\alpha, \beta > 0$ và $z \in \mathbb{R}^n$, thì $\alpha K + \beta L + z \in \mathcal{C}$ và $h(\alpha K + \beta L + z) = \alpha h(K) + \beta h(L) + t(z)$, trong đó $t(z) = (\langle u_1, z \rangle, \dots, \langle u_m, z \rangle)$.
:::

::: proof

1. Ta có $\dim K = \dim F(K, 0) = \dim F(P_0, 0) = n$. Theo @prop:pltp-strong-fan, $K$ có quạt của $P_0$, và theo @lem:pltp-simple-fan, nó là đa diện đơn. Một mặt $F(K, u)$ là mặt tối đa khi và chỉ khi $\dim F(K, u) = n - 1$, tức là khi $F(P_0, u)$ là mặt tối đa. Vậy $U(K) = U(P_0)$.
2. Đây là @thm:pltp-facets, phần 1, với $A = \mathbb{R}^n$.
3. Quạt của $\alpha K$ là quạt của $K$, và phép tịnh tiến không làm thay đổi các nón pháp tuyến. Theo @prop:pltp-fan, phần 2, các nón của một quạt là các nón nhỏ nhất chứa các vectơ $u$. Theo @prop:pltp-sum, phần 3, nón nhỏ nhất của $\mathcal{N}(\alpha K + \beta L)$ chứa $u$ là giao của các nón nhỏ nhất của $\mathcal{N}(K)$ và của $\mathcal{N}(L)$ chứa $u$, và hai nón này bằng nhau. Vậy $\alpha K + \beta L + z$ có quạt của $P_0$, và theo @prop:pltp-strong-fan, nó thuộc $\mathcal{C}$. Công thức cho $h$ là @prop:cbod-support-rules.
:::

Các hình chữ nhật của Mục 7.1 lập thành lớp của $P_0 = [0, 1]^2$, với $u_1 = e_1$, $u_2 = e_2$, $u_3 = -e_1$ và $u_4 = -e_2$. Hình chữ nhật $[0, a] \times [0, b]$ có $h = (a, b, 0, 0)$, và một phần tử tổng quát có $h = (h_1, h_2, h_3, h_4)$ với $h_1 + h_3 > 0$ và $h_2 + h_4 > 0$.

@fig:alfe-class vẽ một ngũ giác $K$ và đa diện lồi nhận được khi ta dời một đường thẳng chứa cạnh ra phía ngoài một khoảng nhỏ. Đa diện này có cùng các pháp tuyến và cùng quạt, nên nó thuộc lớp của $K$. Với ngũ giác đều, cạnh của đường thẳng được dời ngắn lại. Nếu ta dời đường thẳng quá xa, cạnh này co lại thành một điểm, và đa giác trở thành một tứ giác, không thuộc lớp đó.

::: figure fig:alfe-class {fig=g26-alfe-class width=0.9}
(a) Một ngũ giác $K$ (nét đậm) và ngũ giác cùng lớp nhận được khi một đường thẳng chứa cạnh dời ra phía ngoài (nét mảnh). (b) Khi đường thẳng chứa cạnh dời quá xa, chính cạnh của nó co lại thành một điểm: tứ giác có ít cạnh hơn và ra khỏi lớp.
:::

## Không gian các số tựa

::: lemma lem:alfe-strong-space (Nón các số tựa) {lean="none: Mathlib không có quạt pháp tuyến"}
Cho $\mathcal{C}$ là lớp của $P_0$, và đặt $H = \{ h(K) : K \in \mathcal{C} \} \subseteq \mathbb{R}^m$. Khi đó $H$ là một nón lồi mở, và mỗi $x \in \mathbb{R}^m$ là một hiệu $x = a - b$ với $a, b \in H$.
:::

::: proof
Theo @prop:alfe-class, phần 3, $H$ đóng với phép cộng và phép nhân với số dương, nên nó là một nón lồi. Cho $K \in \mathcal{C}$ và $h = h(K)$, và viết $K$ bằng các hàng của các mặt tối đa như trong phần 2. Theo @prop:pltp-simple-stable, có một $\delta > 0$ sao cho với $|t_i| < \delta$, đa diện lồi $K(t) = \{ x : \langle u_i, x \rangle \le h_i + t_i \}$ có quạt của $K$ và mỗi hàng cho một mặt tối đa với pháp tuyến $u_i$. Vậy theo @prop:pltp-strong-fan, $K(t) \in \mathcal{C}$, và $h_{K(t)}(u_i) = h_i + t_i$, vì mặt tối đa nằm trong siêu phẳng $\langle u_i, x \rangle = h_i + t_i$. Vậy $h + t \in H$ với mọi $t$ nhỏ, và $H$ mở. Với $x \in \mathbb{R}^m$, chọn $\varepsilon > 0$ sao cho $h + \varepsilon x \in H$. Khi đó $x = (h + \varepsilon x)/\varepsilon - h/\varepsilon$, và cả hai số hạng đều thuộc nón $H$.
:::

Thể tích hỗn hợp của các phần tử của $\mathcal{C}$ chỉ phụ thuộc vào các vectơ số tựa của chúng, và nó tuyến tính theo mỗi vật thể với các hệ số dương (@thm:mixv-rules). Bổ đề biến nó thành một dạng đa tuyến tính.

::: proposition prop:alfe-multilinear (Thể tích hỗn hợp như một dạng) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $\mathcal{C}$ là lớp của $P_0$. Có đúng một dạng $n$-tuyến tính đối xứng $V$ trên $\mathbb{R}^m$ với $V(h(K_1), \dots, h(K_n)) = V(K_1, \dots, K_n)$ với mọi $K_1, \dots, K_n \in \mathcal{C}$. Ngoài ra $V(x_1, \dots, x_{n-1}, t(z)) = 0$ với mọi $x_j \in \mathbb{R}^m$ và $z \in \mathbb{R}^n$.
:::

::: proof
Trước hết cho $g : H \to \mathbb{R}$ thỏa mãn $g(a + b) = g(a) + g(b)$ và $g(\alpha a) = \alpha g(a)$ với $a, b \in H$ và $\alpha > 0$. Ta khẳng định rằng $g$ có đúng một mở rộng tuyến tính $\tilde g$ lên $\mathbb{R}^m$. Một mở rộng tuyến tính phải thỏa mãn $\tilde g(a - b) = g(a) - g(b)$, nên có nhiều nhất một mở rộng, và theo @lem:alfe-strong-space, công thức này định nghĩa $\tilde g$ trên toàn bộ $\mathbb{R}^m$. Nó không phụ thuộc vào cách chọn $a$ và $b$: nếu $a - b = a' - b'$, thì $a + b' = a' + b$, nên $g(a) + g(b') = g(a') + g(b)$. Ánh xạ $\tilde g$ cộng tính, $\tilde g(-x) = -\tilde g(x)$, và $\tilde g(\alpha x) = \alpha \tilde g(x)$ với $\alpha > 0$. Vậy nó tuyến tính.

Theo @prop:alfe-class, phần 2, hàm $(h(K_1), \dots, h(K_n)) \mapsto V(K_1, \dots, K_n)$ được định nghĩa tốt trên $H^n$, và theo @thm:mixv-rules, phần 2, nó thỏa mãn giả thiết về $g$ ở mỗi vị trí. Mở rộng nó ở vị trí thứ nhất, với các vị trí khác cố định trong $H$. Kết quả tuyến tính ở vị trí thứ nhất trên $\mathbb{R}^m$ và vẫn thỏa mãn giả thiết ở các vị trí khác, nên ta có thể mở rộng nó ở vị trí thứ hai, và cứ thế tiếp tục. Hai dạng $n$-tuyến tính bằng nhau trên $H^n$ thì bằng nhau ở mọi nơi, vì ta có thể viết mỗi đối số thành một hiệu của các vectơ thuộc $H$ rồi khai triển. Điều này cho tính duy nhất, và cùng với @thm:mixv-rules, phần 1, cho tính đối xứng. Cuối cùng $h(K_n + z) = h(K_n) + t(z)$, và phần 3 của @thm:mixv-rules cho $V(h(K_1), \dots, h(K_{n-1}), t(z)) = 0$ với $K_j \in \mathcal{C}$. Do tính tuyến tính, điều này đúng với mọi $x_j$.
:::

Ta viết $V(x_1, \dots, x_n)$ cho dạng này, và $V(x, y, C_3, \dots, C_n)$ khi một số đối số là $h(C_j)$ với $C_j \in \mathcal{C}$. Dạng này phụ thuộc vào lớp. Với các hình chữ nhật,
$$ V(x, y) = \frac{(x_1 + x_3)(y_2 + y_4) + (x_2 + x_4)(y_1 + y_3)}{2} , $$
vì $x_1 + x_3$ và $x_2 + x_4$ là các cạnh. Vậy $2V(x, y) = x^{\mathsf T} M y$, trong đó $M$ là ma trận của chu trình $1, 2, 3, 4$: $M_{ij} = 1$ nếu $i - j$ lẻ và $M_{ij} = 0$ trong các trường hợp khác. Các trị riêng của nó là $2$, $0$, $0$ và $-2$. Các vectơ $t(z) = (z_1, z_2, -z_1, -z_2)$ lấp đầy hạt nhân, và trên các hướng khác ta thấy dạng của Mục 7.1.

## Các mặt tối đa của một lớp

Các mặt tối đa của các phần tử của một lớp lập thành những lớp có số chiều nhỏ hơn một đơn vị. Để mô tả chúng ta cần các láng giềng của một mặt tối đa. Với $K \in \mathcal{C}$, đặt $F_i(K) = F(K, u_i)$, và với $x \in K$, đặt $I(x) = \{ i : \langle u_i, x \rangle = h_K(u_i) \}$. Vì $K$ là đa diện đơn, một đỉnh $v$ nằm trong đúng $n$ mặt tối đa, nên $I(v)$ có $n$ phần tử. Theo @prop:pltp-faces, phần 4, các $u_k$ với $k \in I(v)$ sinh ra $\mathbb{R}^n$, nên chúng lập thành một cơ sở.

::: lemma lem:alfe-facets (Các mặt tối đa của một lớp) {lean="none: Mathlib không có quạt pháp tuyến"}
Cho $n \ge 2$, cho $\mathcal{C}$ là lớp của $P_0$, và cho $\pi_i$ là phép chiếu vuông góc lên $u_i^\perp$. Ta gọi $i \ne j$ là láng giềng nếu $F_i(P_0) \cap F_j(P_0)$ có số chiều $n - 2$, và gọi $J(i)$ là tập các láng giềng của $i$.

1. Với $K \in \mathcal{C}$ và $i \ne j$, tập $F_i(K) \cap F_j(K)$ có số chiều $n - 2$ khi và chỉ khi $i$ và $j$ là láng giềng.
2. Cho $j \in J(i)$. Góc $\theta_{ij}$ giữa $u_i$ và $u_j$ nằm trong $(0, \pi)$, và $v_{ij} = (u_j - \cos\theta_{ij} \, u_i)/\sin\theta_{ij}$ là một vectơ đơn vị trong $u_i^\perp$. Với $K \in \mathcal{C}$, các mặt tối đa của đa diện lồi $\pi_i F_i(K)$ trong $u_i^\perp$ là các tập $F(\pi_i F_i(K), v_{ij}) = \pi_i(F_i(K) \cap F_j(K))$, $j \in J(i)$, và các $v_{ij}$ đôi một khác nhau. Số tựa là
$$ h_{\pi_i F_i(K)}(v_{ij}) = \frac{h_K(u_j) - \cos\theta_{ij} \, h_K(u_i)}{\sin\theta_{ij}} . $$ {#eq:alfe-facet-numbers}

3. Các đa diện lồi $\pi_i F_i(K)$, $K \in \mathcal{C}$, lập thành lớp $\mathcal{C}_i$ của $\pi_i F_i(P_0)$ trong không gian $u_i^\perp$ có số chiều $n - 1$. Ánh xạ tuyến tính $L_i : \mathbb{R}^m \to \mathbb{R}^{J(i)}$ với $(L_i x)_j = (x_j - \cos\theta_{ij} \, x_i)/\sin\theta_{ij}$ biến $h(K)$ thành vectơ số tựa của $\pi_i F_i(K)$.
:::

::: proof
Cố định $K \in \mathcal{C}$, viết $F_i = F_i(K)$ và $h_i = h_K(u_i)$.

1. Ta chứng minh: $F_i \cap F_j$ có số chiều $n - 2$ khi và chỉ khi có một đỉnh $v$ với $i, j \in I(v)$. Nếu số chiều là $n - 2$, thì theo @prop:pltp-faces, phần 5, tập này là một mặt khác rỗng, và theo phần 4, nó chứa một đỉnh của $K$. Ngược lại, cho $v$ là một đỉnh với $i, j \in I(v)$. Các $u_k$ với $k \in I(v)$ lập thành một cơ sở, nên có một $d$ với $\langle u_i, d \rangle = \langle u_j, d \rangle = 0$ và $\langle u_k, d \rangle = -1$ với các $k$ khác thuộc $I(v)$. Với $s > 0$ nhỏ, điểm $x = v + sd$ thuộc $K$ và $I(x) = \{i, j\}$. Mọi hàng khác đúng với dấu bất đẳng thức ngặt gần $x$, nên $F_i \cap F_j$ chứa một lân cận của $x$ trong không gian afin $\{ y : \langle u_i, y \rangle = h_i, \ \langle u_j, y \rangle = h_j \}$ có số chiều $n - 2$, và nó nằm trong không gian này. Bây giờ, các tập $I(v)$ không phụ thuộc vào $K$. Thật vậy, theo @prop:pltp-fan, phần 1 và phần 3, các nón có số chiều $n$ của quạt là các nón $N(K, v) = \operatorname{pos}\{ u_k : k \in I(v) \}$, và $u_l$ thuộc một nón như vậy khi và chỉ khi $l \in I(v)$, vì $u_l \in N(K, v)$ nghĩa là $v \in F(K, u_l) = F_l(K)$. Mọi phần tử của $\mathcal{C}$ có cùng quạt, nên chúng có cùng các tập $I(v)$, và phần 1 được chứng minh.
2. Nếu $u_j = -u_i$, một điểm $x \in F_i \cap F_j$ cho $h_i = -h_j$, và $K$ nằm trong siêu phẳng $\langle u_i, y \rangle = h_i$, điều này sai. Vậy $\theta_{ij} \in (0, \pi)$, và $|u_j - \cos\theta_{ij} \, u_i|^2 = \sin^2\theta_{ij}$. Trên siêu phẳng $\langle u_i, x \rangle = h_i$, ánh xạ $\pi_i$ là phép tịnh tiến $x \mapsto x - h_i u_i$. Với $y \in u_i^\perp$ và $x = y + h_i u_i$ ta có $\langle u_k, x \rangle = \langle \pi_i u_k, y \rangle + h_i \cos\theta_{ik}$, trong đó $\cos\theta_{ik} = \langle u_i, u_k \rangle$ với mọi $k \ne i$, nên
$$ \pi_i F_i = \{ y \in u_i^\perp : \langle \pi_i u_k, y \rangle \le h_k - h_i \cos\theta_{ik} \text{ với mọi } k \ne i \} . $$
Với $j \in J(i)$, $\pi_i u_j = \sin\theta_{ij} \, v_{ij}$, nên hàng $j$ nói rằng $\langle v_{ij}, y \rangle$ không vượt quá vế phải của @eq:alfe-facet-numbers, với dấu bằng xảy ra đúng trên $\pi_i(F_i \cap F_j)$. Tập này khác rỗng, nên nó là $F(\pi_i F_i, v_{ij})$, và @eq:alfe-facet-numbers đúng. Theo phần 1, nó có số chiều $n - 2$, nên nó là một mặt tối đa. Ngược lại, cho $G$ là một mặt tối đa của $\pi_i F_i$. Khi đó $G' = G + h_i u_i$ là một mặt tối đa của $F_i$, nên là một mặt của $K$ có số chiều $n - 2$ (@prop:pltp-faces, phần 5). Theo @prop:pltp-ridge, nó nằm trong đúng một mặt tối đa $F_j$ với $j \ne i$. Mặt $F_i \cap F_j$ chứa $G'$, và theo @prop:pltp-faces, phần 2, nó có số chiều không quá $n - 2$, vì các hàng $i$ và $j$ tích cực trên nó. Vậy $j \in J(i)$. Nếu $G' = F(F_i, w)$, thì cũng có $G' = F(F_i \cap F_j, w)$, một mặt có cùng số chiều, nên theo @prop:pltp-faces, phần 3, $G' = F_i \cap F_j$. Nếu $v_{ij} = v_{ik}$ với $j \ne k$, thì $F_i \cap F_j = F_i \cap F_k$, và gờ này nằm trong ba mặt tối đa, trái với @prop:pltp-ridge.

3. Cho $v$ là một đỉnh của $F_i$. Nó là một đỉnh của $K$, nên $I(v) = \{i\} \cup J'$ với $J'$ có $n - 1$ phần tử, và theo phần 1, mỗi $j \in J'$ là một láng giềng. Theo phần 2, $v$ nằm trong các mặt tối đa $\pi_i(F_i \cap F_j)$ của $\pi_i F_i$ với $j \in J'$ và không nằm trong mặt tối đa nào khác. Vậy $\pi_i F_i$ là đa diện đơn, và nó có số chiều $n - 1$. Bây giờ cho $w \in u_i^\perp$. Gọi $g > 0$ là giá trị nhỏ nhất của $h_i - \langle u_i, v \rangle$ trên các đỉnh $v \notin F_i$, và gọi $R$ là chuẩn lớn nhất của một đỉnh. Nếu $2sR|w| < g$, mỗi đỉnh thuộc $F_i$ cho $u_i + sw$ một giá trị lớn hơn mỗi đỉnh nằm ngoài $F_i$. Vậy các đỉnh của $K$ làm cực đại $u_i + sw$ là các đỉnh của $F_i$ làm cực đại $w$. Theo @prop:pltp-faces, phần 4, $F(K, u_i + sw) = F(F_i, w)$, và $F(\pi_i F_i, w) = \pi_i F(F_i, w)$. Với $K, K' \in \mathcal{C}$, lấy $s$ đủ nhỏ cho cả hai. Khi đó $\dim F(\pi_i F_i(K), w) = \dim F(K, u_i + sw) = \dim F(K', u_i + sw) = \dim F(\pi_i F_i(K'), w)$. Vậy các mặt tối đa đã chiếu đẳng cấu mạnh trong $u_i^\perp$, và chúng lập thành lớp $\mathcal{C}_i$. Khẳng định về $L_i$ là @eq:alfe-facet-numbers.
:::

Gọi $V_i$ là dạng của @prop:alfe-multilinear cho lớp $\mathcal{C}_i$ trong $u_i^\perp$. Nó là dạng $(n-1)$-tuyến tính trên $\mathbb{R}^{J(i)}$. Với $n = 2$, tập $\pi_i F_i(K)$ là một đoạn thẳng, và $V_i(y)$ là độ dài của nó, tức là tổng hai tọa độ của $y$.

::: proposition prop:alfe-facet-formula (Công thức theo các mặt tối đa cho một lớp) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $n \ge 2$, và cho $\mathcal{C}$ là một lớp. Với mọi $x_1, \dots, x_n \in \mathbb{R}^m$,
$$ n V(x_1, \dots, x_n) = \sum_{i=1}^m (x_n)_i \, V_i(L_i x_1, \dots, L_i x_{n-1}) . $$ {#eq:alfe-facet-formula}
:::

::: proof
Cho $x_j = h(K_j)$ với $K_j \in \mathcal{C}$. Tổng $K_1 + \dots + K_{n-1}$ thuộc $\mathcal{C}$, nên các pháp tuyến của các mặt tối đa của nó là $u_1, \dots, u_m$, và $F(K_j, u_i) = F_i(K_j)$. Trong @eq:mixv-facet-formula, số $v(F_i(K_1), \dots, F_i(K_{n-1}))$ là thể tích hỗn hợp trong $u_i^\perp$ của các ảnh tịnh tiến $\pi_i F_i(K_j)$. Theo @lem:alfe-facets, phần 3, nó bằng $V_i(L_i x_1, \dots, L_i x_{n-1})$. Vậy @eq:alfe-facet-formula đúng trên $H^n$. Cả hai vế đều $n$-tuyến tính, nên theo @lem:alfe-strong-space, chúng bằng nhau trên $(\mathbb{R}^m)^n$.
:::

Với một lớp đa giác, @eq:alfe-facet-formula cho $2V(x, y) = x^{\mathsf T} M y$ với
$$ M_{ij} = \frac{1}{\sin\theta_{ij}} \ \text{ với } j \in J(i) , \qquad M_{ii} = -\sum_{j \in J(i)} \cot\theta_{ij} , $$ {#eq:alfe-polygon-matrix}
và $M_{ij} = 0$ với các cặp khác. Với các hình chữ nhật, $\theta_{ij} = \pi/2$, và ta lại được ma trận của chu trình. Với ngũ giác đều có $h_i = 1$, mọi $\theta_{ij} = 2\pi/5$. Chương trình của @sec:alfe-proof tìm được các trị riêng $2\tan(\pi/5) \approx 1.4531$, $0$, $0$ và trị riêng kép $-2.3511$.

::: check chk:alfe-fan

1. Với lớp của $[0, 1]^2$, những vectơ $h \in \mathbb{R}^4$ nào thuộc $H$? Viết $h = (1, 0, 0, 0)$ thành hiệu của hai vectơ thuộc $H$.
2. Với lớp của hình lập phương $[0, 1]^3$, liệt kê các láng giềng của mặt tối đa có pháp tuyến $e_1$ và tính $L_1 h$ với $h = h([0, 2]^3)$.
3. Vì sao tam giác có các đỉnh $0$, $e_1$, $e_2$ thuộc một lớp, và các láng giềng của nó là gì?
:::
