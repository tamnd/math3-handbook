---
title: "Một nhóm con chuẩn tắc"
source: content/A10-homological-algebra/10-grothendieck-spectral-sequence/04-grss-normal-subgroup.md
source_hash: "43354d74"
translator: agent
reviewed_by: ""
---

## Dãy phổ của Lyndon, Hochschild và Serre

Cho $N$ là một nhóm con chuẩn tắc của $G$, và $Q = G/N$. Theo @eq:grss-opening, hàm tử $A \mapsto A^G$ là hợp thành của $A \mapsto A^N$, từ các $G$-môđun đến các $Q$-môđun, và $B \mapsto B^Q$.

::: theorem thm:grss-lhs (Lyndon, Hochschild, Serre) {lean="none: Mathlib không có dãy phổ Lyndon Hochschild Serre"}
Cho $A$ là một $G$-môđun. Các nhóm $H^q(N, A)$ và $H_q(N, A)$ là các $Q$-môđun một cách tự nhiên, và có các dãy phổ tự nhiên ở góc phần tư thứ nhất
$$ E_2^{p,q} = H^p(Q, H^q(N, A)) \Rightarrow H^{p+q}(G, A) , \qquad E^2_{p,q} = H_p(Q, H_q(N, A)) \Rightarrow H_{p+q}(G, A) . $$ {#eq:grss-lhs}
:::

::: proof
Một $Q$-môđun $B$ là một $G$-môđun qua $G \to Q$, và hàm tử này là khớp. Một đồng cấu của các $G$-môđun $B \to A$ có ảnh nằm trong $A^N$. Vậy hàm tử này là liên hợp trái của $A \mapsto A^N$, và $A \mapsto A^N$ gửi các môđun nội xạ đến các môđun nội xạ (@prop:resl-adjoint). Vậy @thm:grss-grothendieck áp dụng được. Giới hạn là $H^{p+q}(G, A)$, và trang thứ hai là $H^p(Q, R^q(-)^N(A))$.

Còn phải tính $R^q(-)^N(A)$ như một nhóm. Một $G$-môđun nội xạ là nội xạ khi xem như $N$-môđun, vì phép thu hẹp về $N$ có hàm tử liên hợp trái khớp $\mathbb{Z}[G] \otimes_{\mathbb{Z}[N]} -$. Vậy một giải thức nội xạ $I$ của $G$-môđun $A$ là một giải thức nội xạ của $N$-môđun $A$, và $H^q(I^N) = H^q(N, A)$. Nhóm $Q$ tác động lên $I^N$, và do đó lên $H^q(N, A)$.

Với đồng điều, $A \mapsto A_N$ là liên hợp trái của cùng hàm tử khớp đó từ các $Q$-môđun đến các $G$-môđun, nên nó gửi các môđun xạ ảnh đến các môđun xạ ảnh. Ngoài ra $A_G = (A_N)_Q$, và một $G$-môđun xạ ảnh là xạ ảnh trên $N$. Bây giờ dùng @eq:grss-left.
:::

Đây là **dãy phổ Lyndon-Hochschild-Serre** (@fig:grss-lhs). Để tính toán, ta cần tác động của $Q$ lên các đối xích.

::: figure fig:grss-lhs {fig=a10-grss-lhs width=0.95}
Trang thứ hai của một nhóm con chuẩn tắc $N$ với nhóm thương $Q$. Cạnh dưới có đối đồng điều của $Q$ với giá trị trong $A^N$, và cạnh trái có các phần tử bất biến của $Q$ trên đối đồng điều của $N$.
:::

::: proposition prop:grss-action-rows (Tác động trên các hàng) {lean="none: phát biểu dùng dãy phổ Lyndon Hochschild Serre, mà Mathlib không có"}
Cho $x \in Q$ là lớp của $g \in G$. Trên các đối xích $f\colon N^q \to A$, tác động của $x$ lên $H^q(N, A)$ là
$$ (g \cdot f)(n_1, \dots, n_q) = g\, f(g^{-1}n_1g, \dots, g^{-1}n_qg) . $$ {#eq:grss-action}
:::

::: proof
Cho $P \to \mathbb{Z}$ là giải thức bar trên $\mathbb{Z}[G]$. Nó cũng là một giải thức xạ ảnh trên $\mathbb{Z}[N]$. Nhóm $G$ tác động lên $\operatorname{Hom}_N(P, A)$ bởi $(gh)(y) = g\,h(g^{-1}y)$, và $N$ tác động như ánh xạ đồng nhất. Vậy các nhóm $H^q(\operatorname{Hom}_N(P, A))$ là các $Q$-môđun, và chúng tạo thành một $\delta$-hàm tử từ các $G$-môđun đến các $Q$-môđun. Với $q > 0$ chúng bằng $0$ trên các môđun nội xạ, và với $q = 0$ chúng là $A^N$ với tác động của nó. Theo @thm:drvf-universal, $\delta$-hàm tử này là phổ dụng, và do đó nó đẳng cấu với $\delta$-hàm tử trong @thm:grss-lhs, với cùng tác động của $Q$.

Còn phải viết tác động này trên các đối xích của $N$. Ở dạng thuần nhất, một phần tử của $\operatorname{Hom}_N(P_q, A)$ là một hàm $h$ trên $G^{q+1}$ với $h(nx_0, \dots, nx_q) = n\,h(x_0, \dots, x_q)$. Phép thu hẹp về $N^{q+1}$ cho các đối xích của $N$. Phép nhân bên phải $\rho(x_0, \dots, x_q) = (x_0g, \dots, x_qg)$ giao hoán với $G$, và nó nâng ánh xạ đồng nhất của $\mathbb{Z}$. Vậy $h\rho$ và $h$ đối đồng điều với nhau, theo @thm:resl-comparison. Nhưng $(gh\rho)(x_0, \dots, x_q) = g\,h(g^{-1}x_0g, \dots, g^{-1}x_qg)$. Đây là dạng thuần nhất của @eq:grss-action.
:::

Chẳng hạn, cho $N$ tác động lên $A$ như ánh xạ đồng nhất. Khi đó $Q$ tác động lên $H^1(N, A) = \operatorname{Hom}(N, A)$ bởi $(g\varphi)(n) = g\varphi(g^{-1}ng)$. Nếu $N$ còn nằm trong tâm của $G$, thì $(g\varphi)(n) = g\varphi(n)$.

## Ánh xạ nâng và ánh xạ hạn chế

Cho $f$ là một đối xích của $Q$ với giá trị trong $A^N$. Ta hợp thành nó với $G \to Q$ và được một đối xích của $G$ với giá trị trong $A$. Điều này định nghĩa *ánh xạ nâng từ nhóm thương* (inflation) $\operatorname{inf}\colon H^n(Q, A^N) \to H^n(G, A)$, gọi tắt là ánh xạ nâng.

::: corollary cor:grss-inflation-restriction (Dãy nâng và hạn chế) {lean="none: Mathlib chỉ có ba số hạng đầu, ở bậc một"}
Cho $n \geq 1$, và cho $H^q(N, A) = 0$ với $0 < q < n$. Khi đó
$$ 0 \to H^n(Q, A^N) \xrightarrow{\ \operatorname{inf}\ } H^n(G, A) \xrightarrow{\ \operatorname{res}\ } H^n(N, A)^Q \xrightarrow{\ d_{n+1}\ } H^{n+1}(Q, A^N) \xrightarrow{\ \operatorname{inf}\ } H^{n+1}(G, A) $$ {#eq:grss-inflation-restriction}
là khớp. Đặc biệt, điều này đúng với $n = 1$ mà không cần điều kiện nào về $A$.
:::

::: proof
Giữa các hàng $0$ và $n$, mọi vị trí bằng $0$. Vậy vi phân đầu tiên chạm vào vị trí $(0, n)$ là $d_{n+1}\colon E_2^{0,n} \to E_2^{n+1,0}$. Ở bậc toàn phần $n$ chỉ còn lại các vị trí $(n, 0)$ và $(0, n)$. Không vi phân khác không nào đi đến $(n, 0)$, và chỉ $d_{n+1}$ đi đến $(n + 1, 0)$. Vậy dãy với các cấu xạ cạnh là khớp, như trong chứng minh của @thm:spsq-five-term.

*Các cạnh.* Theo @prop:grss-edges, ánh xạ thứ hai gửi lớp của một đối chu trình của $I^G$ đến lớp của nó trong $H^n(I^N)$, và đây là ánh xạ hạn chế. Với ánh xạ thứ nhất, cho $B$ là một $Q$-môđun, xem như một $G$-môđun. Một giải thức nội xạ $B \to J$ của các $Q$-môđun và một giải thức nội xạ $B \to I$ của các $G$-môđun có một cấu xạ $\varphi\colon J \to I$ của các phức $G$-môđun trên $B$. Theo @prop:grss-edges, cấu xạ cạnh là $H^n(Q, B) = H^n(J^Q) \to H^n(I^G) = H^n(G, B)$. Nó giao hoán với các cấu xạ nối, và nó là ánh xạ đồng nhất ở bậc $0$. Ánh xạ nâng cũng vậy. $\delta$-hàm tử $H^\ast(Q, -)$ là phổ dụng, nên hai ánh xạ bằng nhau. Với $B = A^N$, ta hợp thành với $H^n(G, A^N) \to H^n(G, A)$ và dùng tính tự nhiên.
:::

Đây là **dãy nâng và hạn chế** (@fig:grss-inflation). Ở bậc $1$ nó không cần định lý nào: một đồng cấu chéo trên $G$ mà bằng $0$ trên $N$ là một hàm trên $Q$. Ánh xạ $d_{n+1}$ từ cạnh trái đến cạnh dưới có một tên gọi cho mọi dãy phổ ở góc phần tư thứ nhất. **Ánh xạ vượt** (transgression) là vi phân $d_{n+1}\colon E_{n+1}^{0,n} \to E_{n+1}^{n+1,0}$. Nguồn của nó là một vật con của $E_2^{0,n}$ và đích của nó là một thương của $E_2^{n+1,0}$.

::: figure fig:grss-inflation {fig=a10-grss-inflation width=0.95}
Ánh xạ nâng và ánh xạ hạn chế như các cạnh, với $n = 2$ và $H^1(N, A) = 0$. Hàng $q = 1$ trống, nên $d_3$ là vi phân đầu tiên đi ra từ $(0, 2)$. Nó là ánh xạ vượt.
:::

::: check chk:grss-lhs
1. Cho $H^q(N, A) = 0$ với mọi $q > 0$. $H^n(G, A)$ là gì?
2. Cho $N$ là một nhóm tự do. Những hàng nào có thể khác không?
3. Cho $G = N \times Q$ và cho $A$ là một $G$-môđun tầm thường. Chỉ ra rằng $\operatorname{res}\colon H^n(G, A) \to H^n(N, A)$ là ánh xạ lên. Suy ra điều gì về các ánh xạ vượt?
:::
