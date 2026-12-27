---
title: Mặt cầu, mặt xuyến và số Betti
source: content/G4-manifolds/10-de-rham/04-drc-spheres-tori.md
source_hash: "4df620bf"
translator: agent
reviewed_by: ""
---

Chương 9 đã chỉ ra rằng dạng diện tích của $S^2$ là đóng và không khớp, vì tích phân của nó bằng $4\pi$. Vậy $H^2(S^2) \ne 0$. Bây giờ dãy Mayer-Vietoris cho câu trả lời đầy đủ với mọi mặt cầu, bằng quy nạp theo số chiều.

## Các mặt cầu

::: theorem thm:drc-spheres (Đối đồng điều của các mặt cầu) {lean="none: phát biểu dùng đối đồng điều de Rham, mà Mathlib không có"}
Cho $n \ge 1$. Khi đó $H^k(S^n) \cong \mathbb{R}$ với $k = 0$ và $k = n$, và $H^k(S^n) = 0$ với mọi $k$ khác. Lớp của dạng thể tích của $S^n$ sinh ra $H^n(S^n)$.
:::

::: proof
Trường hợp $n = 1$ là @prop:drc-circle. Cho $n \ge 2$, và giả sử kết quả đúng với $S^{n-1}$. Đặt $U = S^n \setminus \{N\}$ và $V = S^n \setminus \{S\}$, mặt cầu bỏ đi cực bắc và bỏ đi cực nam. Các phép chiếu nổi là các vi phôi từ $U$ và $V$ lên $\mathbb{R}^n$, và chúng biến $U \cap V$ lên $\mathbb{R}^n \setminus \{0\}$. Vậy $U$ và $V$ có đối đồng điều $\mathbb{R}$ ở bậc $0$ và $0$ ở các bậc cao hơn (@thm:drc-poincare-lemma), và $H^k(U \cap V) \cong H^k(S^{n-1})$ theo @eq:drc-punctured.

1. Với $k \ge 1$, đoạn $H^k(U) \oplus H^k(V) \to H^k(U \cap V) \to H^{k+1}(S^n) \to H^{k+1}(U) \oplus H^{k+1}(V)$ của @eq:drc-mayer-vietoris có $0$ ở cả hai đầu. Vậy $\delta \colon H^k(S^{n-1}) \cong H^{k+1}(S^n)$. Theo giả thiết quy nạp, điều này cho $H^n(S^n) \cong \mathbb{R}$ và $H^{k+1}(S^n) = 0$ với $1 \le k \le n - 2$.
2. Ở bậc $0$, dãy là $0 \to H^0(S^n) \to \mathbb{R}^2 \to H^0(U \cap V) \to H^1(S^n) \to 0$. Ở đây $U \cap V$ liên thông và $H^0(U \cap V) \cong \mathbb{R}$. Ánh xạ $\beta^*(a, b) = b - a$ là toàn ánh, nên $H^1(S^n) = 0$, và $H^0(S^n) \cong \mathbb{R}$.
3. Trên bậc $n$, mọi nhóm đều bằng $0$. Dạng thể tích có tích phân dương, nên nó không khớp (@prop:stk-exact-zero), và lớp của nó sinh ra đường thẳng $H^n(S^n)$.
:::

@fig:drc-staircase vẽ trường hợp $n = 2$. Có ngay hai hệ quả. Thứ nhất, $H^{n-1}(\mathbb{R}^n \setminus \{0\}) \cong \mathbb{R}$ với $n \ge 2$, theo @eq:drc-punctured. Thứ hai, nếu $m \ne n$, các mặt cầu $S^m$ và $S^n$ không tương đương đồng luân, vì các nhóm de Rham của chúng khác nhau. Theo @eq:drc-punctured, điều tương tự đúng với $\mathbb{R}^m \setminus \{0\}$ và $\mathbb{R}^n \setminus \{0\}$. Đạo hàm của một vi phôi đã cho thấy $\mathbb{R}^m$ và $\mathbb{R}^n$ không vi phôi với nhau, nhưng tương đương đồng luân là một quan hệ yếu hơn.

## Mặt xuyến

Mặt xuyến $T^2 = S^1 \times S^1$ có các tọa độ góc $\theta$ và $\varphi$, xác định sai khác bội của $2\pi$. Các dạng $d\theta$ và $d\varphi$ là các $1$-dạng đóng trên $T^2$, và $d\theta \wedge d\varphi$ là một $2$-dạng. Cho $a$ là vòng kín $t \mapsto (t, 0)$ và $b$ là vòng kín $t \mapsto (0, t)$ với $t \in [0, 2\pi]$, hai vòng kín của @fig:drc-opening.

::: proposition prop:drc-torus (Mặt xuyến) {lean="none: phát biểu dùng đối đồng điều de Rham, mà Mathlib không có"}
$H^0(T^2) \cong \mathbb{R}$. $H^1(T^2) \cong \mathbb{R}^2$, với cơ sở $[d\theta], [d\varphi]$, và lớp của một $1$-dạng đóng $\omega$ là $\frac{1}{2\pi} \big( \int_a \omega \big) [d\theta] + \frac{1}{2\pi} \big( \int_b \omega \big) [d\varphi]$. $H^2(T^2) \cong \mathbb{R}$, sinh bởi $[d\theta \wedge d\varphi]$.
:::

::: proof
1. Mặt xuyến liên thông. Cho $\omega$ là một $1$-dạng đóng, và đặt $\omega' = \omega - \frac{1}{2\pi} (\int_a \omega) d\theta - \frac{1}{2\pi} (\int_b \omega) d\varphi$. Khi đó $\omega'$ đóng với $\int_a \omega' = \int_b \omega' = 0$. Cho $P \colon \mathbb{R}^2 \to T^2$ là ánh xạ phủ $P(s, t) = (s, t)$ theo các góc. Theo @thm:drc-poincare-lemma, $P^*\omega' = df$ với một hàm $f$ trên $\mathbb{R}^2$, với $f(s, t) = \int_\gamma \omega'$ dọc theo một đường $\gamma$ từ $(0, 0)$ đến $(s, t)$ theo @eq:drc-ray-primitive.
2. Hàm $g(s, t) = f(s + 2\pi, t) - f(s, t)$ có $dg = 0$, nên nó là hằng. Giá trị của nó tại $(0, 0)$ là $\int_a \omega' = 0$. Tương tự $f(s, t + 2\pi) = f(s, t)$. Vậy $f$ là kéo lùi của một hàm $\bar{f}$ trên $T^2$, và $P^*(d\bar{f}) = P^*\omega'$. Vì $P$ là một vi phôi địa phương, $d\bar{f} = \omega'$. Điều này chứng minh công thức cho $[\omega]$, nên $[d\theta]$ và $[d\varphi]$ sinh ra $H^1(T^2)$.
3. Chúng độc lập, vì $\int_a d\theta = 2\pi$, $\int_b d\theta = 0$, $\int_a d\varphi = 0$, $\int_b d\varphi = 2\pi$, và tích phân của một dạng đóng trên một vòng kín chỉ phụ thuộc vào lớp của nó.
4. Với $H^2$, cắt mặt xuyến dọc theo các đường tròn $\theta = 0$ và $\theta = \pi$. Cho $U$ và $V$ là mặt xuyến bỏ đi đường tròn thứ nhất và bỏ đi đường tròn thứ hai. Mỗi tập là một hình trụ $(\text{khoảng}) \times S^1$, tương đương đồng luân với $S^1$, và $U \cap V$ gồm hai hình trụ như vậy. Phần cuối của @eq:drc-mayer-vietoris có dạng $H^1(U) \oplus H^1(V) \to H^1(U \cap V) \to H^2(T^2) \to 0$, tức là $\mathbb{R}^2 \to \mathbb{R}^2 \to H^2(T^2) \to 0$. Mỗi $H^1$ được sinh bởi lớp của $d\varphi$, và ánh xạ thứ nhất là $(a, b) \mapsto (b - a, b - a)$, có hạng $1$. Vậy $H^2(T^2) \cong \mathbb{R}$. Dạng $d\theta \wedge d\varphi$ có tích phân $4\pi^2 \ne 0$, nên lớp của nó sinh ra nhóm này.
:::

Cấu trúc vành @eq:drc-wedge hiện rõ ở đây: $[d\theta] \wedge [d\varphi]$ sinh ra $H^2(T^2)$, trong khi $[d\theta] \wedge [d\theta] = 0$. @exr:drc-torus-mv tính $H^1(T^2)$ từ cùng phủ đó.

Cùng một mô hình đúng cho tích nói chung. Nếu $M$ và $N$ có các phủ tốt hữu hạn (@def:drc-good-cover, được định nghĩa trong @sec:drc-de-rham-theorem), thì công thức Künneth
$$ H^k(M \times N) \cong \bigoplus_{i + j = k} H^i(M) \otimes H^j(N) $$ {#eq:drc-kunneth}
đúng, với $[\omega] \otimes [\eta] \mapsto [\pi_M^*\omega \wedge \pi_N^*\eta]$. Ta không chứng minh nó ở đây [@bott1982, Section 5]. Với mặt xuyến $T^n = (S^1)^n$, nó cho $\dim H^k(T^n) = \binom{n}{k}$, với cơ sở gồm các lớp $[d\theta^{i_1} \wedge \dots \wedge d\theta^{i_k}]$ với $i_1 < \dots < i_k$.

## Số Betti

::: definition def:drc-betti-number (Số Betti) {lean="none: định nghĩa dùng đối đồng điều de Rham, mà Mathlib không có"}
Cho $M$ là một đa tạp. Nếu $H^k(M)$ hữu hạn chiều, thì **số Betti** là $b_k(M) = \dim H^k(M)$. Nếu mọi số Betti đều hữu hạn, thì **đặc trưng Euler của đa tạp** $M$ có số chiều $n$ là
$$ \chi(M) = \sum_{k=0}^n (-1)^k b_k(M) . $$ {#eq:drc-euler-characteristic}
:::

Đến đây ta có: $b_0$ đếm số thành phần liên thông, $\chi(S^n) = 1 + (-1)^n$, và $\chi(T^2) = 1 - 2 + 1 = 0$. Mặt đóng $\Sigma_g$ giống $g$ là liên thông và định hướng được, và @ex:drc-genus tính các số Betti của nó.

::: example ex:drc-genus (Mặt giống $g$)
Cho $S$ là một mặt compact liên thông đã định hướng với $H^2(S) \cong \mathbb{R}$, cho $D$ là một đĩa mở trong $S$, và cho $S^\circ$ là $S$ bỏ đi một đĩa đóng nhỏ hơn nằm trong $D$. Khi đó $S = S^\circ \cup D$, và $A = S^\circ \cap D$ là một hình vành khăn, với $H^1(A)$ sinh bởi $[\sigma]$, $\sigma = d\theta / 2\pi$.

1. Cả ba tập đều liên thông, nên trong @eq:drc-mayer-vietoris đồng cấu $\delta$ đầu tiên bằng $0$. Vì $H^1(D) = H^2(D) = H^2(A) = 0$, dãy tiếp tục với $0 \to H^1(S) \to H^1(S^\circ) \to H^1(A) \xrightarrow{\delta} H^2(S) \to H^2(S^\circ) \to 0$.
2. Theo @eq:drc-connecting, $\delta[\sigma]$ là lớp của $d\rho \wedge \sigma$, với $\rho$ là một hàm của bán kính tăng từ $0$ lên $1$ khi đi qua $A$. Tích phân của nó bằng $\pm 1$, nên $\delta \ne 0$ (@prop:stk-exact-zero).
3. Vậy $\delta$ là một đẳng cấu lên $H^2(S)$. Do đó $H^1(S^\circ) \to H^1(A)$ bằng $0$, $H^1(S^\circ) \cong H^1(S)$, và $H^2(S^\circ) = 0$.

Bây giờ cho $g \ge 1$. Dán $U = \Sigma_{g-1}^\circ$ và $V = (T^2)^\circ$ dọc theo các hình vành khăn của chúng, sao cho $\Sigma_g = U \cup V$ và $U \cap V = A$. Một lần nữa $\delta$ đầu tiên bằng $0$, và dãy có dạng
$$ 0 \to H^1(\Sigma_g) \to H^1(U) \oplus H^1(V) \to H^1(A) \xrightarrow{\delta} H^2(\Sigma_g) \to H^2(U) \oplus H^2(V) . $$
Áp dụng bước 3 cho $\Sigma_{g-1}$, với $H^2 \cong \mathbb{R}$ theo quy nạp, và cho $T^2$ (@prop:drc-torus). Khi đó ánh xạ thứ ba và nhóm cuối cùng bằng $0$. Vậy $b_1(\Sigma_g) = b_1(\Sigma_{g-1}) + 2$ và $H^2(\Sigma_g) \cong \mathbb{R}$. Quy nạp từ $\Sigma_0 = S^2$ (@thm:drc-spheres) cho $b_1(\Sigma_g) = 2g$, $b_2(\Sigma_g) = 1$ và $\chi(\Sigma_g) = 2 - 2g$.
:::

Đây là giá trị của G3 (@def:ggb-euler-characteristic). @sec:drc-link-g3 giải thích vì sao hai định nghĩa trùng nhau. @fig:drc-betti-table liệt kê các số Betti mà chương này tính. Trên một đa tạp compact, mọi số Betti đều hữu hạn (@sec:drc-de-rham-theorem).

::: figure fig:drc-betti-table {fig=g4-drc-betti-table width=1.0}
Các số Betti $b_0, b_1, b_2, b_3$ của sáu đa tạp compact, vẽ thành các cột, với đặc trưng Euler bên dưới mỗi đa tạp: $S^1$, $S^2$, mặt xuyến $T^2$, mặt $\Sigma_2$ giống $2$, mặt phẳng xạ ảnh $\mathbb{R}P^2$ và $SO(3)$. Nhóm $SO(3)$ đồng phôi với $\mathbb{R}P^3$. Với các đa tạp định hướng được, hàng cột đối xứng qua điểm giữa, như đối ngẫu Poincaré khẳng định. $\mathbb{R}P^2$ không định hướng được, và hàng cột của nó không đối xứng.
:::

::: check chk:drc-spheres-tori
1. Dùng @thm:drc-spheres để tìm các nhóm de Rham của $\mathbb{R}^3$ bỏ đi gốc tọa độ, và của quả cầu đóng bỏ đi tâm.
2. Tìm $\chi(T^3)$ và $\chi(S^2 \times S^2)$ từ @eq:drc-kunneth.
3. Chứng minh rằng $\omega = \cos\theta \, d\theta + 3 \, d\varphi$ trên $T^2$ là đóng, và viết lớp của nó theo cơ sở $[d\theta], [d\varphi]$.
:::
