---
title: "Toán tử chuẩn tắc và toán tử unita"
source: content/N12-spectral-theory/03-bounded-spectral-theorem/07-spbd-normal.md
source_hash: "79ba4761"
translator: agent
reviewed_by: ""
---

Một toán tử chuẩn tắc $T \in B(\mathcal{H})$ đã có phép tính liên tục của @thm:gelf-functional-calculus trên $C(\sigma(T))$, trong đó $\sigma(T)$ là một tập con compact của $\mathbb{C}$. Nhận xét sau @thm:spbd-borel-calculus mở rộng nó tới các hàm Borel bị chặn, và các giá trị của nó tại các hàm chỉ thị lập thành một độ đo giá trị phép chiếu trên $\mathbb{C}$.

::: theorem thm:spbd-normal (Định lý phổ cho toán tử chuẩn tắc bị chặn)
Cho $T \in B(\mathcal{H})$ chuẩn tắc. Có đúng một độ đo giá trị phép chiếu $E$ trên $\mathbb{C}$ có giá bị chặn sao cho $T = \int z \, dE(z)$. Giá của nó là $\sigma(T)$, và trên $C(\sigma(T))$ ánh xạ $f \mapsto \int f \, dE$ là phép tính của @thm:gelf-functional-calculus.
:::

::: proof
*Độ đo.* Cho $K = \sigma(T)$, một tập con compact của $\mathbb{C}$. Theo @thm:gelf-functional-calculus, $f \mapsto f(T)$ là một ánh xạ tuyến tính và nhân tính từ $C(K)$ vào $B(\mathcal{H})$ với $\overline{f}(T) = f(T)^*$, $1(T) = I$, $\lVert f(T) \rVert = \lVert f \rVert_\infty$ và $u(T) = T$ với $u(z) = z$. Theo nhận xét sau @thm:spbd-borel-calculus, nó mở rộng tới $B_b(K)$ với các phần 1 đến 3. Như trong phép chứng minh của @thm:spbd-spectral, $E(\Omega) = \chi_{\Omega \cap K}(T)$ là một độ đo giá trị phép chiếu trên $\mathbb{C}$ với $E(\mathbb{C} \setminus K) = 0$, và $\int f \, dE = f(T)$ với mọi $f \in B_b(K)$. Với $f = u$, điều này cho $T = \int z \, dE$, và với $f$ liên tục, nó cho thấy $f \mapsto \int f \, dE$ là phép tính của @thm:gelf-functional-calculus trên $C(\sigma(T))$.

*Giá.* Giá của $E$ nằm trong $K$, vì $E(\mathbb{C} \setminus K) = 0$. Cho $z_0 \in K$, và giả sử $E(D) = 0$ với một đĩa mở $D$ tâm $z_0$ bán kính $r$. Khi đó $g(z) = (z - z_0)^{-1} \chi_{K \setminus D}(z)$ là một hàm Borel bị chặn trên $K$, và $(z - z_0) g(z) = \chi_{K \setminus D}(z)$. Theo phần 1, $(T - z_0) g(T) = g(T) (T - z_0) = E(K \setminus D) = I$, nên $z_0 \notin \sigma(T)$, mâu thuẫn. Vậy giá là $K$.

*Tính duy nhất.* Nếu $F$ là một độ đo khác như vậy, thì $\int p \, dF = p(T, T^*)$ với mọi đa thức $p$ theo $z$ và $\overline{z}$, theo @prop:spbd-pvm-integral. Các đa thức này trù mật trong $C(L)$ với mọi tập compact $L \subseteq \mathbb{C}$, vì các phần thực của chúng gồm mọi đa thức thực theo $\operatorname{Re} z$ và $\operatorname{Im} z$ (@thm:sw-stone-weierstrass). Vậy $\mu^F_x = \mu^E_x$, và $F = E$ như trong phép chứng minh của @thm:spbd-spectral.
:::

Một toán tử unita $U$ là chuẩn tắc với $\sigma(U) \subseteq \mathbb{T}$, vì $\lVert U \rVert = \lVert U^{-1} \rVert = 1$. Độ đo của nó sống trên đường tròn, và $U^n = \int z^n \, dE$ với mọi $n \in \mathbb{Z}$, vì $U^{-1} = U^* = \int \overline{z} \, dE$. Các số $c_n = \langle x, U^n x \rangle$ lập thành một dãy xác định dương: vì $(U^k)^* U^j = U^{j-k}$,
$$ \sum_{j, k = 0}^{N} c_{j-k} z_j \overline{z_k} = \Big\lVert \sum_{j=0}^{N} z_j U^j x \Big\rVert^2 \ge 0 . $$
Viết $z = e^{i\theta}$, $c_n = \int e^{in\theta} \, d\mu_x(\theta)$. Vậy độ đo của @thm:ltwo-herglotz cho $(c_n)$, với các hệ số $\int e^{-in\theta} \, d\nu$, là phép phản xạ $\nu(\Omega) = \mu_x(-\Omega)$, theo tính duy nhất trong định lý đó. Với phép dịch hai phía $(U u)(n) = u(n - 1)$ trên $\ell^2(\mathbb{Z})$, $c_n = \langle \delta_0, \delta_n \rangle$ bằng $1$ với $n = 0$ và bằng $0$ trong các trường hợp khác, nên $\mu_{\delta_0}$ là độ đo Lebesgue chuẩn hóa $d\theta / 2\pi$.

::: example ex:spbd-fourier
Phép biến đổi Fourier $\mathcal{F}$ của N8 là unita trên $L^2(\mathbb{R})$, và $\mathcal{F} e_n = (-i)^n e_n$ với cơ sở Hermite (@thm:plch-hermite-basis, @cor:plch-eigenvalues). Vậy $\sigma(\mathcal{F}) = \{1, -i, -1, i\}$, và độ đo giá trị phép chiếu của nó có bốn nguyên tử. Phép chiếu $P_k = E(\{(-i)^k\})$ là phép chiếu lên bao tuyến tính đóng của các $e_n$ với $n \equiv k \pmod 4$. Trên $\sigma(\mathcal{F})$, hàm chỉ thị của $(-i)^k$ là đa thức $\frac14 \sum_{m=0}^{3} (i^k z)^m$, nên
$$ P_k = \frac14 \sum_{m=0}^{3} i^{km} \mathcal{F}^m , \qquad k = 0, 1, 2, 3 . $$ {#eq:spbd-fourier-projections}
Chẳng hạn $P_0 + P_2 = \frac12 (I + \mathcal{F}^2)$ biến $f$ thành phần chẵn của nó, vì $\mathcal{F}^2 f(x) = f(-x)$. Độ đo phổ của $f$ là $\sum_k \lVert P_k f \rVert^2 \delta_{(-i)^k}$, và với hàm Gauss $e_0$, nó là $\delta_1$ (@fig:spbd-hermite).
:::

::: figure fig:spbd-hermite {fig=n12-spbd-hermite width=0.8}
Bốn trị riêng $1, -i, -1, i$ của phép biến đổi Fourier trên đường tròn đơn vị, mỗi trị riêng với hàm Hermite $e_0, e_1, e_2, e_3$ trong không gian riêng của nó.
:::

::: pitfall
Định lý cần tính chuẩn tắc. Mọi toán tử $\int f \, dE$ đều chuẩn tắc, vì nó giao hoán với toán tử liên hợp $\int \overline{f} \, dE$ của nó theo @prop:spbd-pvm-integral. Nếu $B$ và $C$ tự liên hợp, thì $T = B + i C$ có $T^* T - T T^* = 2 i (B C - C B)$. Vậy khi $B C \ne C B$, $T$ không chuẩn tắc, và không độ đo giá trị phép chiếu nào cho $T = \int z \, dE$.
:::

::: check chk:spbd-normal
1. Với $T = \operatorname{diag}(1, i, i)$ trên $\mathbb{C}^3$, tìm $E(\{i\})$ và độ đo phổ của $(1, 1, 1)$.
2. Áp dụng @eq:spbd-fourier-projections với $k = 1$ cho $e_1$ và cho $e_2$.
:::
