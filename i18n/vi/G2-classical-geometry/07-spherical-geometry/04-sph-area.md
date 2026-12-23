---
title: Diện tích
source: content/G2-classical-geometry/07-spherical-geometry/04-sph-area.md
source_hash: "d7071fd0"
translator: agent
reviewed_by: ""
---

Diện tích của một tam giác cầu chỉ phụ thuộc vào các góc của nó. Ta lấy từ giải tích ba sự kiện về diện tích:

- cả mặt cầu có diện tích $4\pi$, như Archimedes đã chứng minh [@heath1897];
- diện tích có tính cộng: nếu hai miền chỉ gặp nhau dọc theo các cung, diện tích của hợp của chúng là tổng các diện tích của chúng, và một cung có diện tích $0$;
- một phép đẳng cự giữ nguyên diện tích.

Từ tính cộng, một miền nằm trong một miền khác có diện tích nhỏ hơn hoặc bằng.

## Múi cầu

Hai đường tròn lớn đi qua một điểm $x$ cũng gặp nhau tại $-x$, và chúng cắt mặt cầu thành bốn múi cầu, như trong @fig:sph-lune.

::: definition def:sph-lune (Múi cầu)
Một **múi cầu** là miền nằm giữa hai nửa đường tròn lớn đi từ một điểm $x$ đến điểm xuyên tâm đối $-x$ của nó. Góc của nó là góc $\theta$ giữa hai nửa đường tròn tại $x$, với $0 < \theta < 2\pi$.
:::

::: lean def:sph-lune
:::

::: figure fig:sph-lune {fig=g2-sph-lune width=0.38}
Một múi cầu có góc $\theta$ nằm giữa cực bắc $N$ và cực nam $-N$. Diện tích của nó là $2\theta$.
:::

::: proposition prop:sph-lune-area (Diện tích của một múi cầu) {lean="none: chứng minh cần độ đo diện tích trên mặt cầu, và chứng minh này dài"}
Một múi cầu có góc $\theta$ có diện tích $2\theta$.
:::

::: proof
Các phép quay đưa mỗi múi cầu tới mỗi múi cầu khác có cùng góc, nên diện tích của nó là một hàm $f(\theta)$ của góc của nó.

Hai múi cầu có các góc $\theta$ và $\varphi$ đặt cạnh nhau tạo thành một múi cầu có góc $\theta + \varphi$, nên $f(\theta + \varphi) = f(\theta) + f(\varphi)$ khi $\theta + \varphi < 2\pi$. Các múi cầu có góc $2\pi/n$ nằm giữa $n$ kinh tuyến, tại các góc $2\pi k/n$, phủ mặt cầu và gặp nhau dọc theo các cung, nên $n f(2\pi/n) = 4\pi$. Khi đó tính cộng cho $f(2\pi k/n) = 4\pi k/n$ với $0 < k < n$.

Hàm $f$ tăng, vì một múi cầu chứa mỗi múi cầu có góc nhỏ hơn, có cùng đỉnh và có một cạnh chung với nó. Với mỗi $\theta$ và mỗi $n$, chọn $k$ với $2\pi k/n \le \theta < 2\pi (k + 1)/n$. Khi đó $4\pi k/n \le f(\theta) \le 4\pi(k + 1)/n$. Cả hai cận đều cách $2\theta$ không quá $4\pi/n$, và $n$ tùy ý, nên $f(\theta) = 2\theta$.
:::

## Định lý Girard

Một tam giác cầu $ABC$ bao quanh miền $T$ gồm các điểm nằm cùng phía với đỉnh đối diện đối với mỗi đường chứa cạnh. Với tam giác cực của @def:sph-polar-triangle,
$$T = \{ x \in S^2 : \langle x, A' \rangle \ge 0, \ \langle x, B' \rangle \ge 0, \ \langle x, C' \rangle \ge 0 \}.$$
Diện tích của tam giác là diện tích của $T$.

::: definition def:sph-excess (Số dư cầu)
**Số dư cầu** của một tam giác có các góc $A$, $B$, $C$ là $A + B + C - \pi$.
:::

::: lean def:sph-excess
:::

::: theorem thm:sph-girard (Định lý Girard) {lean="none: chứng minh cần diện tích của một múi cầu, mà thư viện này chưa phát biểu"}
Diện tích của một tam giác cầu bằng số dư cầu của nó:
$$\operatorname{area}(T) = A + B + C - \pi.$$
:::

Phát biểu này là **định lý Girard**. @fig:sph-girard minh họa chứng minh.

::: proof
Ba đường tròn lớn của các cạnh cắt mặt cầu thành tám tam giác. Mỗi điểm $x$ không nằm trên đường tròn nào trong số đó cho ba dấu của $\langle x, A' \rangle$, $\langle x, B' \rangle$, $\langle x, C' \rangle$, và mỗi miền có một bộ dấu. Tam giác $T$ có bộ dấu $(+, +, +)$. Cho $T_A$, $T_B$, $T_C$ là các miền có các bộ dấu $(-, +, +)$, $(+, -, +)$, $(+, +, -)$. Ánh xạ xuyên tâm đối đổi cả ba dấu, nên bốn miền còn lại là $-T$, $-T_A$, $-T_B$, $-T_C$.

Miền mà ở đó $\langle x, B' \rangle \ge 0$ và $\langle x, C' \rangle \ge 0$ là múi cầu tại $A$ nằm giữa các nửa đường tròn đi qua $B$ và đi qua $C$, có góc $A$. Nó là hợp của $T$ và $T_A$. Theo @prop:sph-lune-area và các kết quả tương tự tại $B$ và $C$,
$$\operatorname{area}(T) + \operatorname{area}(T_A) = 2A, \quad \operatorname{area}(T) + \operatorname{area}(T_B) = 2B, \quad \operatorname{area}(T) + \operatorname{area}(T_C) = 2C.$$
Tám miền phủ mặt cầu, và ánh xạ xuyên tâm đối là một phép đẳng cự, nên
$$2 \bigl( \operatorname{area}(T) + \operatorname{area}(T_A) + \operatorname{area}(T_B) + \operatorname{area}(T_C) \bigr) = 4\pi.$$
Cộng ba đẳng thức của các múi cầu, và dùng đẳng thức cuối: $2 \operatorname{area}(T) + 2\pi = 2(A + B + C)$.
:::

::: figure fig:sph-girard {fig=g2-sph-girard width=0.5}
Ba đường tròn lớn của các cạnh của một tam giác $T$ cắt mặt cầu thành $T$, ba miền kề $T_A$, $T_B$, $T_C$, và các ảnh xuyên tâm đối của bốn miền này. Múi cầu tại $A$, tô màu nhạt, là hợp của $T$ và $T_A$.
:::

Mỗi tam giác cầu có tổng các góc lớn hơn $\pi$, vì diện tích của nó dương, và một tam giác nhỏ có tổng các góc gần $\pi$. Trên một mặt cầu bán kính $R$, diện tích là $R^2(A + B + C - \pi)$.

## Không có tam giác đồng dạng

::: corollary cor:sph-no-similar (Các góc bằng nhau cho các tam giác bằng nhau) {lean="none: chứng minh cần định lý côsin đối ngẫu, mà thư viện này chưa phát biểu"}
Nếu hai tam giác cầu $ABC$ và $A_1 B_1 C_1$ có các góc bằng nhau tại các đỉnh tương ứng, thì có một phép đẳng cự của mặt cầu biến $A$, $B$, $C$ thành $A_1$, $B_1$, $C_1$.
:::

::: proof
Theo @thm:sph-dual-law-cosines, $\cos a = (\cos A + \cos B \cos C)/(\sin B \sin C)$, và điều tương tự đúng với $b$ và $c$. Vậy hai tam giác có các cạnh bằng nhau. Cho $N$ và $N_1$ là các ma trận có các cột $A, B, C$ và $A_1, B_1, C_1$. Ma trận $N^{\mathsf{T}} N$ có các phần tử $1$ trên đường chéo và các côsin của các cạnh ở những chỗ khác, nên $N^{\mathsf{T}} N = N_1^{\mathsf{T}} N_1$. Đặt $Q = N_1 N^{-1}$. Khi đó
$$Q^{\mathsf{T}} Q = N^{-\mathsf{T}} N_1^{\mathsf{T}} N_1 N^{-1} = N^{-\mathsf{T}} N^{\mathsf{T}} N N^{-1} = I,$$
nên $Q$ trực giao, và $Q$ biến $A$, $B$, $C$ thành $A_1$, $B_1$, $C_1$.
:::

So sánh với @thm:hax-parallel-equivalents: mặt cầu không có đường song song và không có các tam giác đồng dạng với kích thước khác nhau.

## Công thức Euler

Năm 1794, Adrien-Marie Legendre dùng định lý Girard để chứng minh công thức Euler cho các khối đa diện [@legendre1794]. Một đa giác lồi $n$ cạnh trên mặt cầu nằm trong một nửa mặt cầu được các cung đi từ một đỉnh cắt thành $n - 2$ tam giác. Tổng các góc của chúng bằng tổng các góc của đa giác. Vậy theo @thm:sph-girard, diện tích của nó là tổng các góc của nó trừ đi $(n - 2)\pi$.

::: theorem thm:sph-legendre-euler (Công thức Euler) {lean="none: phát biểu dùng các đỉnh, cạnh và mặt của một đa diện lồi, mà thư viện này chưa định nghĩa"}
Một khối đa diện lồi có $V$ đỉnh, $E$ cạnh và $F$ mặt thỏa $V - E + F = 2$.
:::

::: proof
Dời khối đa diện sao cho $0$ nằm bên trong nó. Ánh xạ $x \mapsto x / |x|$ biến biên của nó một đối một lên mặt cầu. Một cạnh và điểm $0$ sinh ra một mặt phẳng đi qua $0$, nên mỗi cạnh được biến thành một cung của một đường tròn lớn. Mỗi mặt $n$ cạnh được biến thành một đa giác cầu lồi $n$ cạnh. Ảnh của các mặt phủ mặt cầu và chỉ gặp nhau dọc theo các cung. Cộng diện tích của mọi mặt:
$$4\pi = \sum_{\text{các mặt}} \bigl( \text{tổng các góc} - (n - 2)\pi \bigr).$$
Tại mỗi đỉnh, các góc của các mặt cộng lại bằng $2\pi$, vì ảnh của các mặt lấp đầy một lân cận của ảnh của đỉnh. Vậy các tổng góc cộng lại bằng $2\pi V$. Mỗi cạnh nằm trên hai mặt, nên các số $n$ cộng lại bằng $2E$, và các số hạng $2\pi$ cộng lại bằng $2\pi F$. Do đó $4\pi = 2\pi V - 2\pi E + 2\pi F$. Chia cho $2\pi$.
:::

Leonhard Euler phát biểu công thức này năm 1758 [@euler1758]. Chứng minh cho thấy đây là một sự kiện về mặt cầu chứ không phải về các mặt phẳng dẹt.

::: check chk:sph-area
1. Một múi cầu có góc $\pi/3$. Nó phủ bao nhiêu phần của mặt cầu?
2. Một tam giác cầu có các góc $\pi/2$, $\pi/3$ và $\pi/4$. Tìm diện tích của nó.
3. Một tam giác cầu có thể có các góc $\pi/2$, $\pi/4$ và $\pi/4$ không?
:::
