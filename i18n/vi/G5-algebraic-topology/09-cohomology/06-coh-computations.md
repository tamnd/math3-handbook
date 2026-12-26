---
title: "Các phép tính"
source: content/G5-algebraic-topology/09-cohomology/06-coh-computations.md
source_hash: "e3c0d887"
translator: agent
reviewed_by: ""
---

Mục này tính đối đồng điều của các không gian xạ ảnh, chai Klein, các không gian thấu kính và các không gian có đồng điều tự do.

## Các không gian xạ ảnh thực

::: proposition prop:coh-rpn (Đối đồng điều của các không gian xạ ảnh thực) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $n \ge 1$. Với hệ số nguyên,
$$ H^k(\mathbb{R}P^n) \cong \begin{cases} \mathbb{Z} & k = 0, \text{ or } k = n \text{ odd} , \\ \mathbb{Z}/2 & k \text{ even}, \ 0 < k \le n , \\ 0 & \text{otherwise} . \end{cases} $$ {#eq:coh-rpn}
Với hệ số trong $\mathbb{Z}/2$, $H^k(\mathbb{R}P^n; \mathbb{Z}/2) \cong \mathbb{Z}/2$ với $0 \le k \le n$, và các nhóm bằng $0$ với $k > n$.
:::

::: proof
Lấy cấu trúc CW của @prop:cw-projective, với một ô trong mỗi chiều $0 \le k \le n$. Theo @prop:cell-rpn, biên tế bào $d_k$ của nó bằng $\pm 2$ với $k$ chẵn và bằng $0$ với $k$ lẻ. Các dấu không làm thay đổi các nhóm, nên ta lấy chúng là $+$. Đối biên $\delta^k$ là chuyển vị của $d_{k+1}$, nên nó bằng $2$ với $k < n$ lẻ và bằng $0$ với $k$ chẵn và với $k = n$. Phức đối xích tế bào là
$$ \mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{2} \mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{2} \cdots \to \mathbb{Z} , $$
với nhóm cuối cùng ở bậc $n$. Ở bậc $0$ hạt nhân là $\mathbb{Z}$. Với $k$ chẵn và $0 < k \le n$, hạt nhân là $\mathbb{Z}$ và ảnh của $\delta^{k-1}$ là $2 \mathbb{Z}$, nên $H^k \cong \mathbb{Z}/2$. Với $k < n$ lẻ, ánh xạ $\delta^k$ là đơn ánh, nên $H^k = 0$. Với $k = n$ lẻ, hạt nhân là $\mathbb{Z}$ và ảnh của $\delta^{n-1} = 0$ là $0$, nên $H^n \cong \mathbb{Z}$. Với hệ số $\mathbb{Z}/2$, mỗi ánh xạ $\delta^k$ bằng $0$ hoặc bằng $2 = 0$, nên mỗi nhóm là $\mathbb{Z}/2$. Theo @prop:coh-cellular, đây là các nhóm kỳ dị.
:::

Định lý hệ số phổ dụng cho cùng các nhóm đó (@fig:coh-rpn-table) từ đồng điều: $H_0 = \mathbb{Z}$, $H_k = \mathbb{Z}/2$ với $k < n$ lẻ, $H_n = \mathbb{Z}$ với $n$ lẻ, và $0$ trong các trường hợp còn lại.

::: figure fig:coh-rpn-table {fig=g5-coh-rpn-table width=0.9}
Các nhóm $H^k(\mathbb{R}P^n)$ ở (a) và $H^k(\mathbb{R}P^n; \mathbb{Z}/2)$ ở (b), với $1 \le n \le 6$ theo hàng và $0 \le k \le 6$ theo cột. Ở (a) các nhóm $\mathbb{Z}/2$ nằm ở các bậc chẵn, và một nhóm $\mathbb{Z}$ nằm ở bậc cao nhất khi $n$ lẻ. Ở (b) mỗi ô với $k \le n$ chứa $\mathbb{Z}/2$.
:::

## Chai Klein

Lấy phức Delta của chai Klein $K$ ở Mục 6.3 (@prop:shom-klein). Nó có một đỉnh $v$, ba cạnh $a$, $b$, $c$ và hai tam giác, với
$$ \partial \sigma = b - a + c , \qquad \partial \tau = a - c + b , \qquad \partial a = \partial b = \partial c = 0 . $$ {#eq:coh-klein-boundary}
Đối biên của $v^*$ bằng $0$, vì mỗi cạnh bắt đầu và kết thúc tại $v$. Đối ngẫu của @eq:coh-klein-boundary cho
$$ \delta a^* = - \sigma^* + \tau^* , \qquad \delta b^* = \sigma^* + \tau^* , \qquad \delta c^* = \sigma^* - \tau^* . $$
Vậy $H^0(K) \cong \mathbb{Z}$. Đối xích $x a^* + y b^* + z c^*$ có đối biên $(-x + y + z) \sigma^* + (x + y - z) \tau^*$. Nó là một đối chu trình khi $y + z = x$ và $x + y = z$. Cộng hai phương trình cho $2 y = 0$, nên $y = 0$ và $z = x$. Các đối chu trình là các bội của $\varphi = a^* + c^*$ (@fig:coh-klein). Không có đối biên nào ở bậc $1$, nên $H^1(K) \cong \mathbb{Z}$, sinh bởi $\varphi$. Ở bậc $2$, các đối biên được căng bởi $\tau^* - \sigma^*$ và $\sigma^* + \tau^*$, và chúng chứa $\delta b^* - \delta a^* = 2 \sigma^*$. Chúng tạo thành một nhóm con có chỉ số $2$, nên $H^2(K) \cong \mathbb{Z}/2$, sinh bởi lớp của $\sigma^*$.

Đồng điều là $H_1(K) \cong \mathbb{Z} \oplus \mathbb{Z}/2$ và $H_2(K) = 0$. Định lý hệ số phổ dụng cho $H^1(K) \cong \operatorname{Hom}(\mathbb{Z} \oplus \mathbb{Z}/2, \mathbb{Z}) \cong \mathbb{Z}$ và $H^2(K) \cong \operatorname{Ext}(\mathbb{Z} \oplus \mathbb{Z}/2, \mathbb{Z}) \cong \mathbb{Z}/2$, cùng một đáp số.

::: figure fig:coh-klein {fig=g5-coh-klein width=0.9}
Chai Klein như một hình vuông có các cạnh được dán, được đường chéo $c$ cắt thành các tam giác $\sigma$ và $\tau$. (a) Đối chu trình $\varphi = a^* + c^*$, vẽ như một đường cong cắt $a$ và $c$ mỗi cạnh một lần và không gặp $b$. Nó không phải là một đối biên, vì giá trị của nó trên chu trình $a$ bằng $1$. (b) Đối xích $\sigma^*$. Nó là một đối chu trình không phải là đối biên, nhưng hai lần nó là đối biên $\delta b^* - \delta a^*$.
:::

## Các không gian thấu kính

Không gian thấu kính $L(m, r)$ có một cấu trúc CW với một ô trong mỗi chiều $0, 1, 2, 3$ (@prop:cw-lens). Mục 8.4 tính các biên tế bào của nó: $d_1 = 0$, $d_2 = m$ và $d_3 = 0$. Vậy phức đối xích tế bào là
$$ \mathbb{Z} \xrightarrow{0} \mathbb{Z} \xrightarrow{m} \mathbb{Z} \xrightarrow{0} \mathbb{Z} , $$
và
$$ H^0(L(m, r)) \cong \mathbb{Z} , \quad H^1(L(m, r)) = 0 , \quad H^2(L(m, r)) \cong \mathbb{Z}/m , \quad H^3(L(m, r)) \cong \mathbb{Z} . $$ {#eq:coh-lens}
Đồng điều là $\mathbb{Z}, \mathbb{Z}/m, 0, \mathbb{Z}$, và @eq:coh-uct-z cho cùng các nhóm đó. Với $m = 2$, đây là $\mathbb{R}P^3 = L(2, 1)$, như trong @eq:coh-rpn. Các nhóm không phụ thuộc vào $r$.

## Khi đồng điều là tự do

::: proposition prop:coh-free-case (Các không gian có đồng điều tự do) {lean="none: phát biểu dùng đối đồng điều kỳ dị, mà Mathlib không có"}
Cho $X$ là một không gian sao cho mỗi $H_n(X)$ là tự do với hạng hữu hạn $b_n$. Khi đó với mỗi nhóm abel $G$ và mỗi $n$,
$$ H^n(X; G) \cong \operatorname{Hom}(H_n(X), G) \cong G^{b_n} . $$
Nếu $z_1, \dots, z_{b_n}$ là các chu trình có các lớp tạo thành một cơ sở của $H_n(X)$, thì có các đối chu trình $\varphi_1, \dots, \varphi_{b_n}$ với $\varphi_j(z_i) = 1$ khi $i = j$ và bằng $0$ trong trường hợp còn lại. Các lớp của chúng tạo thành một cơ sở của $H^n(X)$.
:::

::: proof
Các nhóm $H_{n-1}(X)$ là tự do, nên $\operatorname{Ext}(H_{n-1}(X), G) = 0$ theo @prop:coh-ext-cyclic. Khi đó @thm:coh-uct cho $\operatorname{ev} \colon H^n(X; G) \cong \operatorname{Hom}(H_n(X), G)$. Ngoài ra $\operatorname{Hom}(\mathbb{Z}^{b_n}, G) \cong G^{b_n}$. Với $G = \mathbb{Z}$, cho $\psi_j \colon H_n(X) \to \mathbb{Z}$ là cơ sở đối ngẫu, với $\psi_j[z_i] = 1$ khi $i = j$ và bằng $0$ trong trường hợp còn lại. Vì $\operatorname{ev}$ là một đẳng cấu, có các đối chu trình $\varphi_j$ với $\operatorname{ev}[\varphi_j] = \psi_j$, và các lớp của chúng tạo thành một cơ sở.
:::

Mệnh đề áp dụng cho các mặt cầu, cho các mặt $M_g$, với $H^* \cong \mathbb{Z}, \mathbb{Z}^{2 g}, \mathbb{Z}$ (@prop:cell-surfaces), và cho $\mathbb{C}P^n$, với $H^k(\mathbb{C}P^n) \cong \mathbb{Z}$ khi $k \le 2 n$ chẵn và bằng $0$ trong trường hợp còn lại (@prop:cell-cpn). Trong các ví dụ này đối đồng điều không cho nhóm mới nào, và Chương 10 bổ sung tích của nó.

::: check chk:coh-computations
1. Hãy tìm $H^k(\mathbb{R}P^5)$ và $H^k(\mathbb{R}P^6)$ với mọi $k$.
2. Hãy tìm $H^k(L(6, 1); \mathbb{Z}/4)$ với mọi $k$.
3. Hãy tìm $H^1$ và $H^2$ của mặt không định hướng được $N_3$, từ $H_1(N_3) \cong \mathbb{Z}^2 \oplus \mathbb{Z}/2$ và $H_2(N_3) = 0$.
:::
