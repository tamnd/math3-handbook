---
title: "Các phép đối hợp Cartan"
source: content/G12-lie-groups/11-noncompact-groups/02-ncss-involution.md
source_hash: "3ac210f5"
translator: agent
reviewed_by: ""
---

Một ma trận thực là tổng của một phần phản đối xứng và một phần đối xứng. Ánh xạ $\theta X = -X^T$ là $1$ trên phần thứ nhất và $-1$ trên phần thứ hai, và nó là một tự đẳng cấu của $\mathfrak{sl}(n, \mathbb{R})$. Ta tìm một ánh xạ như vậy trên mỗi đại số nửa đơn $\mathfrak{g}$. Dạng Killing nói "đối xứng" có nghĩa là gì.

::: definition def:ncss-cartan-involution (Phép đối hợp Cartan)
Một **phép đối hợp Cartan** của $\mathfrak{g}$ là một tự đẳng cấu $\theta$ với $\theta^2 = 1$ sao cho dạng đối xứng
$$ \kappa_\theta(X, Y) = -\kappa(X, \theta Y) $$ {#eq:ncss-kappa-theta}
xác định dương. Các không gian riêng của nó là $\mathfrak{k} = \{X : \theta X = X\}$ và $\mathfrak{p} = \{X : \theta X = -X\}$.
:::

::: lean def:ncss-cartan-involution
:::

Dạng $\kappa_\theta$ đối xứng vì các tự đẳng cấu bảo toàn $\kappa$ (@prop:kill-iso). Ánh xạ đồng nhất là một phép đối hợp Cartan đúng khi $\kappa$ xác định âm. Khi đó $\mathfrak{p} = 0$. Theo @thm:lhaa-compact-algebra, đây là trường hợp của một đại số Lie compact.

::: lemma lem:ncss-brackets (Hai phần) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\theta$ là một phép đối hợp Cartan của $\mathfrak{g}$.

1. $\mathfrak{g} = \mathfrak{k} \oplus \mathfrak{p}$, với $[\mathfrak{k}, \mathfrak{k}] \subseteq \mathfrak{k}$, $[\mathfrak{k}, \mathfrak{p}] \subseteq \mathfrak{p}$ và $[\mathfrak{p}, \mathfrak{p}] \subseteq \mathfrak{k}$.
2. $\kappa$ xác định âm trên $\mathfrak{k}$ và xác định dương trên $\mathfrak{p}$, và $\kappa(\mathfrak{k}, \mathfrak{p}) = 0$.
3. Chuyển vị của $\operatorname{ad} X$ đối với $\kappa_\theta$ là $-\operatorname{ad}\theta X$. Vậy $\operatorname{ad} X$ phản đối xứng với $X \in \mathfrak{k}$ và đối xứng với $X \in \mathfrak{p}$.
4. $\theta$ giữ mỗi iđêan đơn của $\mathfrak{g}$, và nó là $1$ trên một iđêan đơn đúng khi iđêan này compact.
:::

::: proof
1\. Viết $X = \frac12(X + \theta X) + \frac12(X - \theta X)$. Các công thức về móc suy ra từ $\theta[X, Y] = [\theta X, \theta Y]$.

2\. Trên $\mathfrak{k}$ ta có $\kappa = -\kappa_\theta$, và trên $\mathfrak{p}$ ta có $\kappa = \kappa_\theta$. Với $X \in \mathfrak{k}$ và $Y \in \mathfrak{p}$, số $\kappa(X, Y) = \kappa(\theta X, \theta Y) = -\kappa(X, Y)$ là $0$.

3\. Do tính bất biến của $\kappa$, ta được $\kappa_\theta([X, Y], Z) = -\kappa([X, Y], \theta Z) = \kappa(Y, [X, \theta Z]) = \kappa(Y, \theta[\theta X, Z]) = \kappa_\theta(Y, -[\theta X, Z])$.

4\. Cho $\mathfrak{s}$ là một iđêan đơn. Khi đó $\theta\mathfrak{s}$ là một iđêan đơn. Nếu nó không phải là $\mathfrak{s}$ thì $\kappa(\mathfrak{s}, \theta\mathfrak{s}) = 0$ (@thm:kill-simple-ideals), nên $\kappa_\theta = 0$ trên $\mathfrak{s}$, mâu thuẫn. Nếu $\theta = 1$ trên $\mathfrak{s}$ thì $\kappa$ xác định âm trên đó. Ngược lại, cho $\kappa$ xác định âm trên $\mathfrak{s}$. Theo phần 2, không có $X \ne 0$ nào trong $\mathfrak{s}$ có $\theta X = -X$, nên $\theta = 1$ trên $\mathfrak{s}$.
:::

Với các ma trận có một công thức cho $\theta$.

::: proposition prop:ncss-star (Các đại số ma trận) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\mathfrak{g} \ne 0$ là một đại số Lie thực gồm các ma trận phức $n \times n$, có tâm $0$ và chứa $X^*$ cùng với mỗi $X$. Khi đó $\mathfrak{g}$ nửa đơn, và $\theta X = -X^*$ là một phép đối hợp Cartan.
:::

::: proof
Ánh xạ $\theta$ là một tự đẳng cấu của $\mathfrak{g}$, vì $-[X, Y]^* = [X^*, Y^*]$. Trên $\mathfrak{g}$, dùng tích vô hướng $\langle X, Y \rangle = \operatorname{Re}\operatorname{tr}(XY^*)$. Khi đó $\langle [X, Y], Z \rangle = \operatorname{Re}\operatorname{tr}(XYZ^* - YXZ^*) = \langle Y, [X^*, Z] \rangle$, nên $\operatorname{ad} X^*$ là chuyển vị của $\operatorname{ad} X$. Do đó $-\kappa(X, \theta X) = \operatorname{tr}(\operatorname{ad} X\,(\operatorname{ad} X)^T)$ là tổng các bình phương của các phần tử của $\operatorname{ad} X$ trong một cơ sở trực chuẩn. Tổng này dương, trừ khi $X$ nằm trong tâm $0$. Vậy $\kappa$ không suy biến, $\mathfrak{g}$ nửa đơn (@thm:kill-cartan-semisimple), và $\kappa_\theta$ xác định dương.
:::

::: example ex:ncss-involutions (Hai phép đối hợp)
1. Trong $\mathfrak{sl}(2, \mathbb{R})$, viết $X = \begin{pmatrix} x & y + z \\ y - z & -x \end{pmatrix}$. Theo @prop:kill-sl-n
$$ \kappa(X, X) = 4\operatorname{tr}(X^2) = 8(x^2 + y^2 - z^2) . $$ {#eq:ncss-kappa-sl2}
Ở đây $\mathfrak{k}$ là trục $z$ và $\mathfrak{p}$ là mặt phẳng $z = 0$ (@fig:ncss-involution). Mỗi đường thẳng khác nằm bên trong nón $\kappa = 0$, cùng với mặt phẳng trực giao với nó đối với $\kappa$, thuộc về một phép đối hợp Cartan khác.
2. Đại số phức $\mathfrak{sl}(n, \mathbb{C})$ cũng là một đại số thực. Khi đó $\mathfrak{k} = \mathfrak{su}(n)$, và $\mathfrak{p} = i\,\mathfrak{su}(n)$ là không gian các ma trận Hermite có vết $0$.
:::

::: figure fig:ncss-involution {fig=g12-ncss-involution width=0.62}
Đại số $\mathfrak{sl}(2, \mathbb{R})$ trong các tọa độ của @eq:ncss-kappa-sl2, với nón $\kappa(X, X) = 0$. Đường thẳng $\mathfrak{k}$ nằm bên trong nón, nơi $\kappa < 0$. Mặt phẳng $\mathfrak{p}$ chỉ gặp nón tại $0$.
:::

## Sự tồn tại {#sec:ncss-existence}

Phức hóa của $\mathfrak{g}$ có một [[compact-real-form]] (@thm:ccls-compact-form). Ta xoay dạng này cho đến khi nó khớp với $\mathfrak{g}$.

::: theorem thm:ncss-exists (Phép đối hợp Cartan tồn tại) {lean="none: chứng minh cần dạng thực compact của một đại số Lie phức, mà thư viện này chưa phát biểu"}
Mỗi đại số Lie nửa đơn thực $\mathfrak{g} \ne 0$ có một phép đối hợp Cartan.
:::

*Kế hoạch:* $\mathfrak{g}$ và dạng compact cho hai phép liên hợp $\sigma$ và $\tau$ của $\mathfrak{g}_{\mathbb{C}}$. Nếu chúng giao hoán thì $\tau$ giữ $\mathfrak{g}$ và là phép đối hợp cần tìm. Nếu không, tích $N = \sigma\tau$ của chúng không phải là nghịch đảo của chính nó. Tích này tự liên hợp, và một căn của $N^2$ sửa được $\tau$.

::: proof
*Hai phép liên hợp.* Cho $\mathfrak{l} = \mathfrak{g}_{\mathbb{C}}$. Dạng Killing của nó là mở rộng song tuyến tính phức của $\kappa$, và ta cũng viết $\kappa$ cho dạng này. Nó không suy biến, nên $\mathfrak{l}$ nửa đơn. Cho $\sigma(X + iY) = X - iY$ với $X, Y \in \mathfrak{g}$. Theo @thm:ccls-compact-form có một đại số con thực $\mathfrak{u}$ với $\mathfrak{l} = \mathfrak{u} \oplus i\mathfrak{u}$ mà trên đó $\kappa$ xác định âm. Cho $\tau(U + iV) = U - iV$ với $U, V \in \mathfrak{u}$. Cả hai ánh xạ đều phản tuyến tính, bảo toàn móc và có bình phương $1$. Nếu $\omega$ là một trong hai ánh xạ thì $\operatorname{ad}\omega x = \omega\operatorname{ad} x\,\omega$, nên $\kappa(\omega x, \omega y) = \overline{\kappa(x, y)}$. Dạng $\langle x, y \rangle = -\kappa(x, \tau y)$ là dạng Hermite, và $\langle U + iV, U + iV \rangle = -\kappa(U, U) - \kappa(V, V)$. Vậy nó xác định dương.

*Toán tử $N$.* Ánh xạ $N = \sigma\tau$ là một tự đẳng cấu tuyến tính phức của $\mathfrak{l}$, và $N^{-1} = \tau\sigma$. Nó tự liên hợp: $\langle Nx, y \rangle = -\kappa(Nx, \tau y) = -\kappa(x, \tau\sigma\tau y) = \langle x, Ny \rangle$. Vậy có một cơ sở $x_1, \dots, x_m$ của $\mathfrak{l}$ với $Nx_i = \lambda_ix_i$ và $\lambda_i \ne 0$ thực. Với $t \in \mathbb{R}$, cho $P^t$ là ánh xạ tuyến tính với $P^tx_i = |\lambda_i|^{2t}x_i$. Khi đó $P^sP^t = P^{s + t}$, $P^1 = N^2$, và $P^t$ giao hoán với $N$.

*$P^t$ là một tự đẳng cấu.* Cho $[x_i, x_j] = \sum_k c_{ijk}x_k$. Áp dụng $N$: nếu $c_{ijk} \ne 0$ thì $\lambda_i\lambda_j = \lambda_k$. Vậy $|\lambda_i|^{2t}|\lambda_j|^{2t} = |\lambda_k|^{2t}$, và $P^t[x_i, x_j] = [P^tx_i, P^tx_j]$.

*Liên hợp bởi $\sigma$ và $\tau$.* Ta có $\tau N\tau = \tau\sigma = N^{-1}$ và $\sigma N\sigma = \tau\sigma = N^{-1}$. Vậy $\tau$ và $\sigma$ đưa không gian riêng của $N^2$ ứng với số $\mu > 0$ đến không gian riêng ứng với $\mu^{-1}$. Do đó $\tau P^t\tau = P^{-t}$ và $\sigma P^t\sigma = P^{-t}$.

*Phép liên hợp đã sửa.* Cho $\tau' = P^{1/4}\tau P^{-1/4}$. Đây là phép liên hợp ứng với dạng thực compact $P^{1/4}\mathfrak{u}$. Vì $\tau P^{-1/4} = P^{1/4}\tau$, ta được $\tau' = P^{1/2}\tau$. Do đó $\sigma\tau' = \sigma P^{1/2}\tau = P^{-1/2}N$ và $\tau'\sigma = P^{1/2}\tau\sigma = P^{1/2}N^{-1}$. Hai ánh xạ này bằng nhau, vì $N^2 = P$. Vậy $\tau'$ giao hoán với $\sigma$ và giữ $\mathfrak{g} = \{x : \sigma x = x\}$. Cho $\theta$ là thu hẹp của $\tau'$ lên $\mathfrak{g}$, một tự đẳng cấu với $\theta^2 = 1$. Với $X \ne 0$ trong $\mathfrak{g}$, cho $y = P^{-1/4}X$. Khi đó $-\kappa(X, \theta X) = -\kappa(P^{1/4}y, P^{1/4}\tau y) = \langle y, y \rangle > 0$.
:::

## Tính duy nhất {#sec:ncss-uniqueness}

Cùng một thủ thuật, bây giờ ở trong $\mathfrak{g}$, so sánh hai phép đối hợp Cartan.

::: theorem thm:ncss-conjugate (Các phép đối hợp Cartan liên hợp với nhau) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\theta$ và $\theta'$ là các phép đối hợp Cartan của $\mathfrak{g}$. Có một $X \in \mathfrak{g}$ với $\theta' = \varphi\theta\varphi^{-1}$ trong đó $\varphi = e^{\operatorname{ad} X}$.
:::

::: proof
*Toán tử.* Cho $N = \theta'\theta$, nên $N^{-1} = \theta\theta'$. Như trên, $\kappa_\theta(NY, Z) = -\kappa(Y, \theta\theta'\theta Z) = \kappa_\theta(Y, NZ)$. Vậy $N$ có một cơ sở gồm các vectơ riêng trong $\mathfrak{g}$, và như trên ta được các tự đẳng cấu $P^t$ của $\mathfrak{g}$ với $P^1 = N^2$. Đạo hàm $D$ của $P^t$ tại $t = 0$ là một phép suy dẫn, nên $D = \operatorname{ad} Z$ với $Z \in \mathfrak{g}$ (@thm:kill-derivations-inner), và $P^t = e^{t\operatorname{ad} Z}$. Cho $X = \frac14Z$ và $\varphi = P^{1/4} = e^{\operatorname{ad} X}$.

*Các phép đối hợp giao hoán.* Phép liên hợp bởi $\theta$ và phép liên hợp bởi $\theta'$ đều đưa $N$ đến $N^{-1}$, và do đó đưa $P^t$ đến $P^{-t}$. Do đó $\theta'' = \varphi\theta\varphi^{-1} = P^{1/2}\theta$. Bây giờ $\theta'\theta'' = P^{-1/2}N$ và $\theta''\theta' = P^{1/2}N^{-1}$ bằng nhau. Vậy $\theta''$ và $\theta'$ giao hoán, và cả hai là các phép đối hợp Cartan.

*Chúng bằng nhau.* Nếu không, có một vectơ $Y \ne 0$ mà trên đó một trong hai phép là $1$ và phép kia là $-1$. Phép thứ nhất cho $\kappa(Y, Y) < 0$, và phép thứ hai cho $\kappa(Y, Y) > 0$. Đây là một mâu thuẫn, nên $\theta' = \theta''$.
:::

Vậy các số $\dim\mathfrak{k}$ và $\dim\mathfrak{p}$ chỉ phụ thuộc vào $\mathfrak{g}$, và theo @lem:ncss-brackets chúng là ký số của $\kappa$.

::: corollary cor:ncss-compact-forms (Các dạng thực compact liên hợp với nhau) {lean="none: chứng minh cần tính liên hợp của các phép đối hợp Cartan, mà thư viện này chưa phát biểu"}
Cho $\mathfrak{u}_1$ và $\mathfrak{u}_2$ là các dạng thực compact của một đại số Lie nửa đơn phức $\mathfrak{l} \ne 0$. Có một $x \in \mathfrak{l}$ với $e^{\operatorname{ad} x}\mathfrak{u}_1 = \mathfrak{u}_2$.
:::

::: proof
Cho $\mathfrak{l}_{\mathbb{R}}$ là $\mathfrak{l}$ được xem như một đại số Lie thực. Vết trên $\mathbb{R}$ của một ánh xạ tuyến tính phức gấp đôi phần thực của vết của nó trên $\mathbb{C}$. Vậy dạng Killing của $\mathfrak{l}_{\mathbb{R}}$ là $2\operatorname{Re}\kappa$. Nó không suy biến. Đại số $\mathfrak{u}_j$ compact và có tâm $0$, nên $\kappa$ xác định âm trên nó (@thm:lhaa-compact-algebra). Cho $\tau_j$ là phép liên hợp của $\mathfrak{l}$ ứng với $\mathfrak{u}_j$. Nó là một tự đẳng cấu của $\mathfrak{l}_{\mathbb{R}}$ với $\tau_j^2 = 1$, và $-2\operatorname{Re}\kappa(x, \tau_jx) > 0$ với $x \ne 0$, như trong chứng minh của @thm:ncss-exists. Vậy $\tau_1$ và $\tau_2$ là các phép đối hợp Cartan của $\mathfrak{l}_{\mathbb{R}}$. Theo @thm:ncss-conjugate, $\tau_2 = \varphi\tau_1\varphi^{-1}$ với $\varphi = e^{\operatorname{ad} x}$, và $\mathfrak{u}_2$, tập các điểm bất động của $\tau_2$, là $\varphi\mathfrak{u}_1$.
:::

::: check chk:ncss-involution
1. Tìm $\mathfrak{k}$ và $\mathfrak{p}$ của $\mathfrak{su}(2) \oplus \mathfrak{sl}(2, \mathbb{R})$.
2. Chứng minh rằng $X \mapsto DXD$ với $D = \operatorname{diag}(1, -1)$ là một phép đối hợp của $\mathfrak{sl}(2, \mathbb{R})$ nhưng không phải là một phép đối hợp Cartan.
:::
