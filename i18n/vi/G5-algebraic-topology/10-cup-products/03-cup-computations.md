---
title: "Các phép tính"
source: content/G5-algebraic-topology/10-cup-products/03-cup-computations.md
source_hash: "fe20bb86"
translator: agent
reviewed_by: ""
---

Mục này tính tích cup trên các phức Delta của Mục 6.3, nhờ phần 3 của @thm:cup-properties.

## Mặt xuyến

Lấy phức Delta của mặt xuyến $T$ từ @prop:shom-torus: một đỉnh $v$, các cạnh $a$, $b$, $c$ và các tam giác $\sigma$, $\tau$ của @fig:cup-torus-delta, với
$$ \begin{gathered} \sigma = [(0,0), (1,0), (1,1)] , \quad (d_0 \sigma, d_1 \sigma, d_2 \sigma) = (b, c, a) , \\ \tau = [(0,0), (0,1), (1,1)] , \quad (d_0 \tau, d_1 \tau, d_2 \tau) = (a, c, b) . \end{gathered} $$
Vậy $\partial \sigma = \partial \tau = a + b - c$. Với một đơn hình $2$ chiều, cạnh trước là $d_2$ và cạnh sau là $d_0$. Cạnh trước và cạnh sau của $\sigma$ là $a$ và $b$, còn của $\tau$ là $b$ và $a$.

::: figure fig:cup-torus-delta {fig=g5-cup-torus-delta width=0.8}
Phức Delta của mặt xuyến, một hình vuông với các cạnh đối diện được dán lại và đường chéo $c$. Đối chu trình $\alpha = a^* + c^*$ được vẽ thành đường cong thẳng đứng $A'$, cắt $a$ và $c$ một lần và không gặp $b$. Đối chu trình $\beta = b^* + c^*$ là đường cong nằm ngang $B'$. Trong mỗi tam giác, một mũi tên nét liền đánh dấu cạnh trước, được nhân tử thứ nhất của tích cup đọc, và một mũi tên nét đứt đánh dấu cạnh sau, được nhân tử thứ hai đọc.
:::

::: proposition prop:cup-torus (Vành của mặt xuyến) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $\alpha, \beta \in H^1(T)$ là cơ sở đối ngẫu với các vòng $a$ và $b$, và cho $\gamma \in H^2(T)$ là phần tử sinh với $\gamma [T] = 1$, trong đó $[T] = [\sigma - \tau]$ sinh ra $H_2(T)$. Khi đó
$$ \alpha \smile \alpha = \beta \smile \beta = 0 , \qquad \alpha \smile \beta = \gamma = - \beta \smile \alpha . $$ {#eq:cup-torus}
:::

::: proof
Đối xích $a^* + c^*$ nhận giá trị $1 - 1 = 0$ trên $a + b - c$, nên nó là một đối chu trình. Nó bằng $1$ trên $a$ và bằng $0$ trên $b$, nên nó đại diện cho $\alpha$ theo @prop:coh-free-case. Tương tự, $\beta = [b^* + c^*]$. Theo @eq:cup-cup, $(\varphi \smile \psi)(\sigma) = \varphi(a) \psi(b)$ và $(\varphi \smile \psi)(\tau) = \varphi(b) \psi(a)$. Với $\varphi$, $\psi$ thuộc $\{ a^* + c^*, b^* + c^* \}$, điều này cho
$$ (a^* + c^*) \smile (b^* + c^*) = \sigma^* , \qquad (b^* + c^*) \smile (a^* + c^*) = \tau^* , $$
và $0$ cho hai bình phương. Vì $\sigma^*(\sigma - \tau) = 1$, ta có $[\sigma^*] = \gamma$. Vì $\delta c^* = - \sigma^* - \tau^*$, lớp của $\tau^*$ là $- \gamma$.
:::

Giá trị $(\alpha \smile \beta)[T] = 1$ có một hình ảnh trực quan. Các đường cong $A'$ và $B'$ gặp nhau tại một điểm, trong tam giác $\sigma$, nơi $\alpha$ đọc cạnh trước $a$ và $\beta$ đọc cạnh sau $b$ (@fig:cup-intersection). Chương 11 làm cho điều này chính xác: tích cup đối ngẫu với giao của các đường cong.

::: figure fig:cup-intersection {fig=g5-cup-intersection width=0.85}
Tích cup trên mặt xuyến như một giao điểm. (a) Các đường cong $A'$ và $B'$ trên hình vuông, nơi chúng gặp nhau tại một điểm. (b) Cùng các đường cong đó trên mặt xuyến trong không gian, đường kinh tuyến và đường vĩ tuyến qua một điểm. Số $(\alpha \smile \beta)[T] = 1$ đếm điểm đó.
:::

## Mặt phẳng xạ ảnh và chai Klein

Trên $\mathbb{Z}$, các lớp bậc $1$ trên $\mathbb{R}P^2$ và trên chai Klein cho ít thông tin: $H^1(\mathbb{R}P^2) = 0$, và $H^1(K) \cong \mathbb{Z}$ được sinh bởi $\varphi = a^* + c^*$, với $\varphi \smile \varphi = 0$ trên các đối xích. Với hệ số $\mathbb{Z}/2$ có nhiều lớp hơn, và một số lớp có bình phương khác $0$.

::: example ex:cup-rp2 (Mặt phẳng xạ ảnh)
Lấy phức Delta của $\mathbb{R}P^2$ của @prop:shom-rp2, với $\partial \sigma = b - a + c$ và $\partial \tau = a - b + c$. Cạnh trước của cả hai tam giác là $c$, còn các cạnh sau là $b$ với $\sigma$ và $a$ với $\tau$. Theo phép tính sau @eq:coh-rp2-delta, $H^1(\mathbb{R}P^2; \mathbb{Z}/2)$ được sinh bởi $\alpha = [a^* + c^*]$. Ngoài ra $H^2(\mathbb{R}P^2; \mathbb{Z}/2) \cong \mathbb{Z}/2$, trong đó các đối biên là $0$ và $\sigma^* + \tau^*$. Khi đó
$$ (a^* + c^*) \smile (a^* + c^*) = 0 \cdot \sigma^* + 1 \cdot \tau^* = \tau^* , $$
vì các nhân tử đọc $c$ và $b$ trên $\sigma$, và $c$ và $a$ trên $\tau$. Đối xích $\tau^*$ không phải là một đối biên. Vậy $\alpha \smile \alpha \ne 0$ (@fig:cup-rp2), và $H^*(\mathbb{R}P^2; \mathbb{Z}/2)$ có cơ sở $1$, $\alpha$, $\alpha^2$.
:::

::: figure fig:cup-rp2 {fig=g5-cup-rp2 width=0.85}
Bình phương $\alpha^2$ trên $\mathbb{R}P^2$. (a) Phức Delta, với đối chu trình $a^* + c^*$ được vẽ thành một đường cong. (b) Mặt phẳng xạ ảnh như một hình tròn có các điểm xuyên tâm đối trên biên được dán lại. Lớp $\alpha$ đối ngẫu với một đường thẳng xạ ảnh, và hai đường thẳng xạ ảnh gặp nhau tại một điểm. Vậy $\alpha^2 \ne 0$ theo modulo $2$.
:::

::: example ex:cup-klein (Chai Klein)
Lấy phức Delta của $K$ của @prop:shom-klein, với $\partial \sigma = b - a + c$ và $\partial \tau = a - c + b$. Cạnh trước và cạnh sau là $c$ và $b$ với $\sigma$, và $b$ và $a$ với $\tau$. Theo modulo $2$, mỗi cạnh có đối biên $\sigma^* + \tau^*$, nên $\alpha = [a^* + c^*]$ và $\beta = [b^* + c^*]$ lập thành một cơ sở của $H^1(K; \mathbb{Z}/2)$. Trong $H^2(K; \mathbb{Z}/2) \cong \mathbb{Z}/2$, các lớp $[\sigma^*]$ và $[\tau^*]$ bằng nhau và là phần tử sinh. Đọc các cạnh như với mặt xuyến, ta được
$$ \alpha^2 = 0 , \qquad \alpha \beta = \sigma^* , \qquad \beta \alpha = \tau^* , \qquad \beta^2 = \sigma^* . $$
Vậy trong cơ sở $\alpha$, $\beta$, tích cup $H^1 \times H^1 \to H^2$ có ma trận $\left( \begin{smallmatrix} 0 & 1 \\ 1 & 1 \end{smallmatrix} \right)$. Với mặt xuyến theo modulo $2$, ma trận là $\left( \begin{smallmatrix} 0 & 1 \\ 1 & 0 \end{smallmatrix} \right)$, và mỗi $x \in H^1(T; \mathbb{Z}/2)$ có $x^2 = 0$, vì $(s \alpha + t \beta)^2 = 2 s t \gamma = 0$. Trên $K$, lớp $\beta$ có $\beta^2 \ne 0$.
:::

## Tổng nêm

Cho $x_0 \in X$ và $y_0 \in Y$ là các điểm sao cho $(X, \{ x_0 \})$ và $(Y, \{ y_0 \})$ là các cặp tốt. Cho $i_X \colon X \to X \vee Y$ và $i_Y$ là các phép nhúng, cho $r_X \colon X \vee Y \to X$ là ánh xạ gửi $Y$ tới $x_0$, và $r_Y$ là ánh xạ tương tự cho $Y$.

::: proposition prop:cup-wedge (Vành của một tổng nêm) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Với $n \ge 1$, ánh xạ $(a, b) \mapsto r_X^* a + r_Y^* b$ là một đẳng cấu $H^n(X; R) \oplus H^n(Y; R) \to H^n(X \vee Y; R)$, với nghịch đảo $(i_X^*, i_Y^*)$. Với $a \in H^p(X; R)$ và $b \in H^q(Y; R)$ trong đó $p, q \ge 1$,
$$ r_X^* a \smile r_Y^* b = 0 . $$
Vậy ở các bậc $n \ge 1$, vành của $X \vee Y$ là tích của các vành của $X$ và $Y$.
:::

::: proof
Các phép nhúng cho một ánh xạ xích $C_\bullet(X, x_0) \oplus C_\bullet(Y, y_0) \to C_\bullet(X \vee Y, x_0)$ giữa các phức xích tự do. Nó là một đẳng cấu trên đồng điều theo @eq:exc-wedge, nên theo @cor:coh-quasi-iso nó là một đẳng cấu trên đối đồng điều. Với $n \ge 1$, các nhóm tương đối của một cặp $(Z, \text{point})$ bằng các nhóm tuyệt đối, theo dãy của cặp. Vậy $(i_X^*, i_Y^*)$ là một đẳng cấu với $n \ge 1$. Bây giờ $r_X i_X$ là ánh xạ đồng nhất, còn $r_X i_Y$ là hằng, nên nó cảm sinh $0$ ở các bậc $n \ge 1$. Do đó $(i_X^*, i_Y^*)$ gửi $r_X^* a + r_Y^* b$ tới $(a, b)$, và nó là ánh xạ ngược. Về tích, $i_X^*(r_X^* a \smile r_Y^* b) = a \smile (r_Y i_X)^* b = 0$, và tương tự $i_Y^*$ của tích là $0$. Vì $(i_X^*, i_Y^*)$ là đơn ánh ở bậc $p + q$, tích bằng $0$.
:::

::: proposition prop:cup-torus-not-wedge (Mặt xuyến không phải là một tổng nêm) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Mặt xuyến $T^2$ và $W = S^1 \vee S^1 \vee S^2$ có các nhóm đối đồng điều đẳng cấu nhưng không tương đương đồng luân. Với mọi vành hệ số $R \ne 0$, mỗi tích của hai lớp bậc $1$ bằng $0$ trong $H^*(W; R)$, nhưng không như vậy trong $H^*(T^2; R)$.
:::

::: proof
Theo @prop:cup-wedge, áp dụng hai lần, mỗi lớp bậc $1$ trên $W$ là $r_1^* x + r_2^* y$ với $x, y$ đến từ hai đường tròn. Tích của các lớp từ các hạng tử khác nhau bằng $0$, và $x \smile x' \in H^2(S^1; R) = 0$. Vậy mọi tích của các lớp bậc $1$ trên $W$ đều triệt tiêu. Trên mặt xuyến, $\alpha \smile \beta = \gamma$ theo @eq:cup-torus, và theo phần 4 của @thm:cup-properties, điều tương tự đúng cho ảnh của $\alpha$, $\beta$, $\gamma$ trên $R$. Vì $H_1(T^2)$ tự do, @thm:coh-uct cho $H^2(T^2; R) \cong \operatorname{Hom}(H_2(T^2), R) \cong R$, và ảnh của $\gamma$ nhận giá trị $1$ trên $[T]$, nên nó khác $0$. Một tương đương đồng luân $W \to T^2$ sẽ cảm sinh một đẳng cấu vành (@thm:cup-properties), và nó sẽ gửi $\alpha \smile \beta \ne 0$ tới một tích của hai lớp bậc $1$ trên $W$, mà tích này bằng $0$.
:::

## Các mặt giống g

Cho $M_g$ là mặt của từ $a_1 b_1 a_1^{-1} b_1^{-1} \cdots a_g b_g a_g^{-1} b_g^{-1}$ (@prop:svk-surfaces), với một đỉnh, $2 g$ vòng $a_i$, $b_i$ và một ô $2$ chiều. Trong đa giác $4 g$ cạnh $P$, hãy vẽ $g - 1$ đường chéo từ góc thứ nhất tới các góc nơi các khối $a_i b_i a_i^{-1} b_i^{-1}$ gặp nhau. Chúng cắt $P$ thành $g$ đa giác $P_1, \ldots, P_g$, trong đó $P_i$ mang khối của $a_i$ và $b_i$. Trong $M_g$, mỗi đường chéo là một vòng tại đỉnh. Co tất cả các đường chéo về đỉnh biến $P_i$ thành hình vuông của một mặt xuyến $T_i$, và cho một ánh xạ thương
$$ q \colon M_g \to T_1 \vee \cdots \vee T_g $$
là ánh xạ đồng nhất trên các vòng $a_i$ và $b_i$ (@fig:cup-genus-two).

::: figure fig:cup-genus-two {fig=g5-cup-genus-two width=0.95}
Mặt $M_2$ giống $2$. (a) Hình bát giác với từ $a_1 b_1 a_1^{-1} b_1^{-1} a_2 b_2 a_2^{-1} b_2^{-1}$ và đường chéo cắt nó thành $P_1$ và $P_2$. (b) Các đường cong trên mặt đại diện cho các lớp $\alpha_1, \beta_1, \alpha_2, \beta_2$, giống như $A'$ và $B'$ đại diện cho $\alpha$ và $\beta$ trong @fig:cup-torus-delta. Các đường cong của $\alpha_i$ và $\beta_i$ gặp nhau tại một điểm, còn các đường cong của các quai khác nhau thì không gặp nhau. Vậy $\alpha_i \beta_i$ là phần tử sinh, và các tích khác của hai đường cong khác nhau bằng $0$.
:::

::: proposition prop:cup-surfaces (Vành của một mặt) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $\alpha_1, \beta_1, \ldots, \alpha_g, \beta_g \in H^1(M_g)$ là cơ sở đối ngẫu với các vòng $a_1, b_1, \ldots, a_g, b_g$, và cho $\gamma \in H^2(M_g)$ là phần tử sinh với $\gamma [M_g] = 1$. Khi đó
$$ \alpha_i \beta_i = \gamma = - \beta_i \alpha_i , $$
và mọi tích khác của hai phần tử cơ sở bằng $0$. Vậy ma trận của tích cup trên $H^1(M_g)$ là ma trận khối với $g$ khối $\left( \begin{smallmatrix} 0 & 1 \\ -1 & 0 \end{smallmatrix} \right)$ trên đường chéo.
:::

::: proof
Cho $M_g$ cấu trúc với $g$ ô $P_i$ và các đường chéo là các cạnh thêm vào. Xích $P_1 + \cdots + P_g$ là một chu trình tế bào, vì mỗi đường chéo nằm trên hai trong các $P_i$ với dấu ngược nhau, và mỗi chữ cái triệt tiêu như trong @prop:cell-surfaces. Các hệ số của nó bằng $1$, nên nó sinh ra $H_2(M_g) \cong \mathbb{Z}$, và nó là $[M_g]$. Ánh xạ $q$ gửi $P_i$ lên ô $2$ chiều của $T_i$, nên $q_* [M_g] = [T_1] + \cdots + [T_g]$.

Cho $r_i$ là ánh xạ từ tổng nêm tới $T_i$ co các mặt xuyến khác lại, và cho $\alpha$, $\beta$, $\gamma_T$ là các lớp của @prop:cup-torus. Lớp $q^* r_i^* \alpha$ bằng $1$ trên $a_i$ và bằng $0$ trên các vòng khác, nên nó là $\alpha_i$. Tương tự, $q^* r_i^* \beta = \beta_i$. Ngoài ra $(q^* r_i^* \gamma_T)[M_g] = \gamma_T [T_i] = 1$, nên $q^* r_i^* \gamma_T = \gamma$. Theo tính tự nhiên và @eq:cup-torus, $\alpha_i \beta_i = q^* r_i^* (\alpha \beta) = \gamma$, và $\alpha_i^2 = \beta_i^2 = 0$. Với $i \ne j$, tích của một lớp từ $T_i$ và một lớp từ $T_j$ bằng $0$ trên tổng nêm theo @prop:cup-wedge, và ảnh của nó qua $q^*$ cũng vậy.
:::

## Tính tích bằng máy tính

Một phức Delta hữu hạn là một danh sách các đơn hình cùng các mặt của chúng. Ở mỗi chiều $n$, các đơn hình được đánh số $0, \ldots, c_n - 1$, và một đối xích là một vectơ có độ dài $c_n$.

::: algorithm alg:cup-aw (Tích cup của hai đối xích)
1. đầu vào: một phức Delta, một đối xích bậc $p$ là $\varphi$, một đối xích bậc $q$ là $\psi$ và một môđun $m$, với $m = 0$ cho $\mathbb{Z}$
2. với mỗi đơn hình $(p + q)$ chiều $x$, tìm mặt trước $f = d_{p+1} \cdots d_{p+q} x$ của nó bằng cách áp dụng $d_{p+q}$ trước, và mặt sau $b = d_0^{\, p} x$ của nó
3. đặt $\xi(x) = \varphi(f) \, \psi(b)$, rút gọn theo modulo $m$
4. trả về đối xích bậc $(p+q)$ là $\xi$
:::

::: algorithm alg:cup-table (Ma trận tích cup trên đối đồng điều bậc một)
1. đầu vào: một phức Delta có số chiều $2$ và một số nguyên tố $\ell$
2. tính các ma trận đối biên $\delta_0$, $\delta_1$ theo modulo $\ell$, và các đối chu trình $\alpha_1, \ldots, \alpha_r$ bậc $1$ có các lớp lập thành một cơ sở của $H^1$
3. nếu đối hạt nhân của $\delta_1$ có số chiều $\ne 1$ thì dừng; nếu không, cố định một đối xích bậc $2$ là $\omega$ có lớp sinh ra $H^2$
4. với mỗi cặp $(i, j)$, tính $\alpha_i \smile \alpha_j$ bằng @alg:cup-aw, và viết lớp của nó dưới dạng $t_{i j} [\omega]$ bằng cách giải một hệ tuyến tính theo modulo $\ell$
5. trả về ma trận $(t_{i j})$
:::

Các hàm `Cup` và `Table` của `examples/G5/cup/cup.go` làm theo hai thuật toán này, còn `FromFacets` xây dựng một phức đơn hình có thứ tự.

::: check chk:cup-computations
1. Hãy tính $(\alpha + \beta) \smile (\alpha - \beta)$ và $(\alpha + \beta)^2$ trong $H^2(T)$ bằng @eq:cup-torus.
2. Trên chai Klein với hệ số $\mathbb{Z}$, hãy chứng tỏ rằng $\varphi \smile \varphi = 0$ trên các đối xích, với $\varphi = a^* + c^*$.
3. Cho $X = S^1 \vee S^2$. Hãy mô tả vành $H^*(X)$.
:::
