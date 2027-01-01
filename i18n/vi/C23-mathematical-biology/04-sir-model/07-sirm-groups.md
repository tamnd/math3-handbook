---
title: Quy mô cuối cùng theo nhóm
source: content/C23-mathematical-biology/04-sir-model/07-sirm-groups.md
source_hash: "4d5b17e3"
translator: agent
reviewed_by: ""
---

Một thị trấn có những người năng động và những người thận trọng. Những người năng động gặp nhiều người khác hơn, nên họ bị nhiễm sớm hơn và lây bệnh thường xuyên hơn. Cuối cùng tỉ phần nào của mỗi nhóm bị nhiễm, và câu trả lời có còn là một phương trình không?

## Mô hình theo nhóm

Giả sử quần thể gồm $n$ nhóm, và gọi $s_i$ và $i_i$ là các tỉ phần dễ nhiễm và đang nhiễm của nhóm $i$. Một người dễ nhiễm của nhóm $i$ bị nhiễm với tốc độ $\sum_j \beta_{ij} i_j$, và một người đang nhiễm của nhóm $j$ hồi phục với tốc độ $\gamma_j$:
$$ s_i' = -s_i \sum_{j=1}^n \beta_{ij} i_j , \qquad i_i' = s_i \sum_{j=1}^n \beta_{ij} i_j - \gamma_i i_i . $$ {#eq:sirm-groups}
Ở đây $\beta_{ij} \ge 0$ chứa các tiếp xúc giữa hai nhóm và cỡ của nhóm $j$. Gần $s = (1, \dots, 1)$, các tỉ phần đang nhiễm là nghiệm của $i' = (F - V) i$ với $F = (\beta_{ij})$ và $V = \operatorname{diag}(\gamma_1, \dots, \gamma_n)$. Vậy ma trận thế hệ kế tiếp của @def:sirm-next-generation là
$$ K = F V^{-1} , \qquad K_{ij} = \frac{\beta_{ij}}{\gamma_j} , \qquad R_0 = \rho(K) . $$
Cho nhóm $i$ chiếm tỉ phần $\pi_i$ của quần thể. Khi đó $(\pi_i/\pi_j) K_{ij}$ là số trung bình những người của nhóm $i$ mà một người đang nhiễm của nhóm $j$ lây nhiễm trong một quần thể không có miễn dịch. Ma trận này đồng dạng với $K$, nên nó có cùng bán kính phổ. Với $n = 1$, đây là $R_0 = \beta/\gamma$. Gọi $z_i = 1 - s_i^\infty$ là tỉ phần của nhóm $i$ cuối cùng bị nhiễm. Mục 4.2 gợi ý các phương trình $z = G(z)$ với
$$ G(z)_i = 1 - \exp\Big( -\sum_{j=1}^n K_{ij} z_j \Big) \qquad (i = 1, \dots, n) . $$ {#eq:sirm-groups-map}
Ta gọi $y \in [0, 1]^n$ là một nghiệm trên nếu $G(y) \le y$. Các bất đẳng thức giữa các vectơ được hiểu theo từng phần tử.

::: theorem thm:sirm-final-groups (Quy mô cuối cùng theo nhóm) {lean="none: chứng minh dùng định lý Perron-Frobenius của A2, định lý này chưa có chứng minh Lean trong bộ sách này"}
Cho $K \ge 0$ là một ma trận bất khả quy $n \times n$, và cho $G$ là ánh xạ @eq:sirm-groups-map. Điểm $z = 0$ là một nghiệm của $z = G(z)$.

1. Nếu $y \ne 0$ là một nghiệm trên thì $y_i > 0$ với mọi $i$. Mọi nghiệm $z \ne 0$ trong $[0, 1]^n$ có $0 < z_i < 1$ với mọi $i$.
2. Nếu $\rho(K) \le 1$, thì $z = 0$ là nghiệm duy nhất trong $[0, 1]^n$.
3. Nếu $\rho(K) > 1$, có đúng một nghiệm $z^* \ne 0$ trong $[0, 1]^n$. Nếu $y \ne 0$ là một nghiệm trên thì $y \ge z^*$.
:::

Kế hoạch: tính bất khả quy lan một phần tử bằng $0$ của một nghiệm trên ra mọi phần tử. Vectơ Perron bên trái của $K$ loại trừ một nghiệm $z \ne 0$ khi $\rho(K) \le 1$. Khi $\rho(K) > 1$, một bội nhỏ của vectơ Perron bên phải khởi đầu một phép lặp tăng. Cuối cùng, tính lõm của $G$ so sánh mỗi nghiệm trên với nghiệm mà phép lặp cho.

::: proof
Đặt $\varphi(u) = 1 - e^{-u}$. Hàm này tăng, $\varphi(u) < u$ với $u > 0$, và $\varphi'' < 0$. Vì $K \ge 0$, ánh xạ $G$ tăng: $y \le y'$ cho $G(y) \le G(y')$. Do tính bất khả quy, với mọi $i$ và $j$ có một chuỗi $i = k_0, k_1, \dots, k_l = j$ với $l \ge 1$ và $K_{k_{r-1} k_r} > 0$ với mỗi $r$ (@def:man-irreducible). Đặc biệt, mỗi hàng của $K$ có một phần tử dương.

*Phần 1.* Cho $y \ne 0$ là một nghiệm trên, và gọi $Z$ là tập các $i$ với $y_i = 0$. Với $i \in Z$ ta được $0 \le G(y)_i \le 0$, nên $\sum_j K_{ij} y_j = 0$, và $y_j = 0$ mỗi khi $K_{ij} > 0$. Vậy $Z$ chứa mỗi $j$ có $K_{ij} > 0$ với một $i \in Z$ nào đó. Nếu $Z$ có một phần tử $i$, một chuỗi từ $i$ đến một $j$ bất kỳ sẽ nằm trong $Z$, và do đó $y = 0$. Vậy $Z$ rỗng và $y > 0$. Một nghiệm $z \ne 0$ là một nghiệm trên, nên $z > 0$, và $z_i = \varphi((K z)_i) < 1$.

*Phần 2.* Cho $z \ne 0$ là một nghiệm trong $[0, 1]^n$. Theo phần 1, $z > 0$, nên $(K z)_i > 0$ với mỗi $i$, và $z_i = \varphi((K z)_i) < (K z)_i$. Ma trận $K^{\mathsf T}$ cũng bất khả quy, nên phần 1 của @thm:man-perron-frobenius cho một $v > 0$ với $v^{\mathsf T} K = \rho(K) v^{\mathsf T}$. Khi đó $v^{\mathsf T} z < v^{\mathsf T} K z = \rho(K) v^{\mathsf T} z$, nên $\rho(K) > 1$. Vậy với $\rho(K) \le 1$ không có nghiệm $z \ne 0$ nào.

*Phần 3, sự tồn tại.* Cho $\rho = \rho(K) > 1$, và cho $w > 0$ với $K w = \rho w$, theo @thm:man-perron-frobenius. Hàm $\varphi(u) - u + u^2/2$ bằng $0$ tại $u = 0$ và có đạo hàm $e^{-u} - 1 + u \ge 0$, nên $\varphi(u) \ge u - u^2/2$ với $u \ge 0$. Đặt $\varepsilon = 2(\rho - 1)/(\rho^2 \max_i w_i)$. Khi đó
$$ G(\varepsilon w)_i \ge \varepsilon \rho w_i - \frac{\varepsilon^2 \rho^2 w_i^2}{2} = \varepsilon w_i \Big( \rho - \frac{\varepsilon \rho^2 w_i}{2} \Big) \ge \varepsilon w_i . $$
Vậy $\varepsilon w \le G(\varepsilon w)$, và vì $G$ tăng, dãy $z^{(k)} = G^k(\varepsilon w)$ tăng. Các số hạng với $k \ge 1$ của nó nằm trong $[0, 1]^n$, nên nó hội tụ tới một $z^*$ nào đó. Do tính liên tục $G(z^*) = z^*$, và $z^* \ge \varepsilon w$, nên $z^* \ne 0$.

*Phần 3, phép so sánh.* Cho $y \ne 0$ là một nghiệm trên. Theo phần 1, $y > 0$ và $z^* > 0$. Vậy số $t \ge 0$ lớn nhất với $t z^* \le y$ tồn tại và dương. Giả sử $t < 1$. Với $u > 0$, tính lõm ngặt của $\varphi$ và $\varphi(0) = 0$ cho $\varphi(t u) > t \varphi(u)$. Với $u = (K z^*)_i > 0$, điều này cho $G(t z^*)_i > t \varphi((K z^*)_i) = t z^*_i$. Vì $G$ tăng và $t z^* \le y$,
$$ y \ge G(y) \ge G(t z^*) > t z^* , $$
với bất đẳng thức ngặt ở mỗi phần tử. Vậy $(t + \eta) z^* \le y$ với một $\eta > 0$ nào đó, trái với cách chọn $t$. Vậy $t \ge 1$ và $y \ge z^*$.

*Phần 3, tính duy nhất.* Cho $z \ne 0$ là một nghiệm. Nó là một nghiệm trên, nên $z \ge z^*$. Phép so sánh chỉ dùng việc $z^*$ là một nghiệm dương và $y$ là một nghiệm trên dương. Vậy nó cũng đúng với $z$ thay cho $z^*$ và $z^*$ thay cho $y$, và cho $z^* \ge z$. Vậy $z = z^*$.
:::

Hàm `FinalGroups` của phần ví dụ tính $z^*$ bằng phép lặp từ $z = (1, \dots, 1)$. Vectơ $(1, \dots, 1)$ là một nghiệm trên, nên các phần tử lặp giảm. Theo phần 3, chúng luôn $\ge z^*$, và giới hạn của chúng là một nghiệm $\ne 0$, nên giới hạn đó là $z^*$.

::: corollary cor:sirm-final-groups (Quy mô cuối cùng là giới hạn của một điểm xuất phát nhỏ) {lean="none: phụ thuộc vào định lý ở trên, định lý này chưa có chứng minh Lean ở đây"}
Cho $\beta_{ij} \ge 0$ và $\gamma_i > 0$, và cho $K = (\beta_{ij}/\gamma_j)$ bất khả quy. Với $\delta \in [0, 1)^n$ và $\delta \ne 0$, cho $(s, i)$ là nghiệm của @eq:sirm-groups với $s_i(0) = 1 - \delta_i$ và $i_i(0) = \delta_i$.

1. Nghiệm tồn tại với mọi $t \ge 0$, với $s_i(t) > 0$ và $i_i(t) \ge 0$. Các giới hạn $s_i^\infty = \lim_{t \to \infty} s_i(t)$ tồn tại và dương, và vectơ $z(\delta)$ với $z_i(\delta) = 1 - s_i^\infty$ thỏa mãn $1 - z_i = (1 - \delta_i) \exp(-(K z)_i)$ với mỗi $i$.
2. Khi $\delta \to 0$, vectơ $z(\delta)$ dần tới $z^*$ nếu $\rho(K) > 1$, và dần tới $0$ nếu $\rho(K) \le 1$.
:::

::: proof
*Phần 1.* Vế phải của @eq:sirm-groups là một đa thức, nên có một nghiệm cực đại duy nhất. Trên khoảng của nó, $s_i(t) = s_i(0) \exp(-\int_0^t \sum_j \beta_{ij} i_j) > 0$. Khi đó $i$ là nghiệm của hệ tuyến tính $i' = D(t) i$, trong đó $D(t) = \operatorname{diag}(s(t)) F - V$ có các phần tử ngoài đường chéo $\ge 0$. Với $\varepsilon > 0$, cho $u$ là nghiệm của $u' = D(t) u + \varepsilon \mathbf{1}$ với $u(0) = i(0) + \varepsilon \mathbf{1}$, trong đó $\mathbf{1} = (1, \dots, 1)$. Tại thời điểm đầu tiên mà một $u_k$ nào đó bằng $0$, ta sẽ có $u_k' \le 0$, nhưng tại đó $u_k' \ge \varepsilon > 0$. Vậy $u > 0$, và bất đẳng thức Grönwall cho $u \to i$ trên mỗi khoảng bị chặn khi $\varepsilon \to 0$. Đây là bước 2 của chứng minh @thm:lvco-planar-monotone, với $n$ tọa độ. Vậy $i \ge 0$. Vì $(s_j + i_j)' = -\gamma_j i_j \le 0$, nghiệm nằm lại trong tập compact nơi $s, i \ge 0$ và $s_j + i_j \le 1$. Theo @thm:exu-blowup, nó tồn tại với mọi $t \ge 0$.

Các hàm $s_j$ và $s_j + i_j$ giảm và $\ge 0$, nên chúng có giới hạn, và $i_j$ cũng vậy. Ngoài ra $\gamma_j \int_0^\infty i_j = 1 - \lim (s_j + i_j) \le 1$, nên giới hạn của $i_j$ là $0$, và $\gamma_j \int_0^\infty i_j = 1 - s_j^\infty = z_j$. Bây giờ $(\ln s_i)' = -\sum_j \beta_{ij} i_j$ cho
$$ \ln \frac{1 - \delta_i}{s_i(t)} = \sum_{j=1}^n \beta_{ij} \int_0^t i_j \to \sum_{j=1}^n K_{ij} z_j . $$
Vậy $s_i^\infty = (1 - \delta_i) e^{-(K z)_i} > 0$, tức là phần 1.

*Phần 2.* Phần 1 cho $1 - z_i \le e^{-(K z)_i}$, nên $z(\delta)$ là một nghiệm trên. Ngoài ra $z_i(\delta) \ge \delta_i$, vì $s_i$ giảm, nên $z(\delta) \ne 0$. Cho $\delta^{(k)} \to 0$ là một dãy sao cho $z(\delta^{(k)})$ hội tụ tới một $\zeta$ nào đó. Qua giới hạn, phần 1 cho $\zeta = G(\zeta)$. Nếu $\rho(K) \le 1$, phần 2 của @thm:sirm-final-groups cho $\zeta = 0$. Nếu $\rho(K) > 1$, phần 3 cho $z(\delta^{(k)}) \ge z^*$, nên $\zeta \ge z^*$, $\zeta \ne 0$, và $\zeta = z^*$. Các vectơ $z(\delta)$ nằm trong tập compact $[0, 1]^n$, và mọi dãy hội tụ của chúng có cùng một giới hạn. Vậy $z(\delta)$ dần tới giới hạn này.
:::

Vậy các ca lây nhiễm đầu tiên có thể đều nằm trong một nhóm. Trong giới hạn của một điểm xuất phát nhỏ, quy mô cuối cùng của mỗi nhóm chỉ phụ thuộc vào $K$.

::: example ex:sirm-two-groups (Những người năng động và những người thận trọng)
Cho thị trấn có hai nửa, $\pi_1 = \pi_2 = 1/2$, với các mức hoạt động $a_1 = 2$ và $a_2 = 1$. Một người của nhóm $i$ gặp người khác với tốc độ tỉ lệ với $a_i$, và gặp người của nhóm $j$ theo tỉ lệ $a_j \pi_j$. Với $\gamma_1 = \gamma_2$ và một đơn vị thích hợp của tốc độ tiếp xúc, điều này cho $K_{ij} = a_i a_j \pi_j$:
$$ K = \begin{pmatrix} 2 & 1 \\ 1 & 0.5 \end{pmatrix} . $$
Ma trận có hạng $1$ và vết $2.5$, nên $R_0 = \rho(K) = 2.5 = \sum_j a_j^2 \pi_j$. Vì $(K z)_i = a_i \theta$ với $\theta = \sum_j a_j \pi_j z_j$, nghiệm có $z_i = 1 - e^{-a_i \theta}$, trong đó $\theta > 0$ là nghiệm của
$$ \theta = \big( 1 - e^{-2\theta} \big) + \tfrac12 \big( 1 - e^{-\theta} \big) . $$
Điều này cho $\theta = 1.2852$, $z_1 = 0.92349$ và $z_2 = 0.72340$. Tổng cộng, $0.82345$ thị trấn bị nhiễm. Một thị trấn gồm những người như nhau với cùng $R_0 = 2.5$ có quy mô cuối cùng $0.8926$ theo @eq:sirm-final-size.

Một nghiệm số của @eq:sirm-groups với $\gamma = 1$ và một điểm xuất phát $\delta$ chỉ ở nhóm thận trọng cho thấy giới hạn của @cor:sirm-final-groups:

| $\delta_2$ | $z_1(\delta)$ | $z_2(\delta)$ |
| --- | --- | --- |
| $10^{-2}$ | $0.9238$ | $0.7267$ |
| $10^{-4}$ | $0.92350$ | $0.72344$ |
| $10^{-6}$ | $0.923495$ | $0.723404$ |
:::

Những người năng động bị nhiễm trước và lây bệnh thường xuyên hơn. Khi họ đã có miễn dịch, phần còn lại của thị trấn gặp ít người đang lây nhiễm hơn. Vậy mức hoạt động không đều làm giảm quy mô cuối cùng, mặc dù nó làm tăng $R_0$. Nếu mọi người có mức hoạt động trung bình $1.5$, thì $R_0 = 2.25$, và quy mô cuối cùng sẽ là $0.8534$. Mục 4.8 trở lại hiệu ứng này.

::: pitfall pit:sirm-mean-group (Quy mô cuối cùng của người trung bình)
Công thức $1 - z = e^{-R_0 z}$ của @prop:sirm-final-equation đúng cho một nhóm. Với $R_0 = 2.5$, nó cho $0.8926$ cho thị trấn của @ex:sirm-two-groups, trong khi các nhóm cho $0.82345$. Đừng đưa $R_0$ của một quần thể không đồng nhất vào công thức cho những người như nhau.
:::

::: check chk:sirm-groups
1. Cho $K = \begin{pmatrix} 0 & k \\ k & 0 \end{pmatrix}$ với $k > 0$, cho hai nhóm chỉ lây nhiễm cho nhau. Tìm $\rho(K)$, và chứng minh rằng $z_1 = z_2$ là nghiệm của $1 - z = e^{-k z}$.
2. Kiểm tra $z_1 = 0.92349$ và $z_2 = 0.72340$ trong @ex:sirm-two-groups từ $\theta = 1.2852$.
3. Phép so sánh trong phần 3 của chứng minh dùng $G(z^*) = z^*$, chứ không chỉ $G(z^*) \le z^*$, ở đâu?
:::
