---
title: "Các kiểu và phép đối ngẫu"
source: content/G8-riemannian-geometry/11-symmetric-spaces/06-rsym-duality.md
source_hash: "2779fbd0"
translator: agent
reviewed_by: ""
---

Các không gian $S^2$ và $\mathbb{H}^2$ có cùng một đại số, chỉ khác một dấu. Đây là một khuôn mẫu tổng quát.

Với một đại số Lie $\mathfrak{g}$, gọi $B(X, Y) = \operatorname{tr}(\operatorname{ad} X \operatorname{ad} Y)$ là dạng Killing của nó. Dạng này đối xứng. Mỗi tự đẳng cấu $\alpha$ của $\mathfrak{g}$ bảo toàn nó, vì $\operatorname{ad}(\alpha X) = \alpha \operatorname{ad} X \, \alpha^{-1}$. Hơn nữa, ta có
$$ B([X, Y], Z) = B(X, [Y, Z]) . $$ {#eq:rsym-invariant}

Ta gọi cặp $(G, K)$ là *hữu hiệu* nếu từ $U \in \mathfrak{k}$ và $[U, \mathfrak{p}] = 0$ suy ra $U = 0$. Cặp của @prop:rsym-converse là hữu hiệu. Thật vậy, nếu $[U, \mathfrak{p}] = 0$, thì $\exp(tU)$ cố định $o$ với đạo hàm $\mathrm{Ad}(\exp tU) = 1$ trên $\mathfrak{p}$, nên nó là ánh xạ đồng nhất của $M$, và $U = 0$.

::: lemma lem:rsym-killing (Dạng Killing của một cặp)
Cho $(G, K)$ là một cặp đối xứng hữu hiệu. Khi đó $B(\mathfrak{k}, \mathfrak{p}) = 0$, và $B(U, U) < 0$ với $U \in \mathfrak{k}$, $U \ne 0$. Với mỗi mêtric trên $M = G/K$ được $G$ bảo toàn, ta có
$$ \operatorname{Ric}(X, Y) = -\tfrac{1}{2} B(X, Y) \qquad (X, Y \in \mathfrak{p}) . $$ {#eq:rsym-ricci}
:::

::: proof
Ánh xạ $\theta$ bảo toàn $B$, nên $B(U, X) = B(U, -X) = 0$ với $U \in \mathfrak{k}$ và $X \in \mathfrak{p}$. Bằng cách lấy trung bình trên nhóm compact $K$, ta được một tích trong trên $\mathfrak{g}$ được $\mathrm{Ad}(K)$ bảo toàn. Với $U \in \mathfrak{k}$, ánh xạ $\operatorname{ad} U$ phản đối xứng đối với tích trong này. Vậy $B(U, U) = \operatorname{tr}(\operatorname{ad} U)^2 = -|\operatorname{ad} U|^2 \le 0$. Nếu số này bằng $0$, thì $\operatorname{ad} U = 0$ và $U = 0$.

Theo @eq:rsym-curvature, $R(X, Y)Y = -[[X, Y], Y] = -(\operatorname{ad} Y)^2 X$. Vậy $\operatorname{Ric}(Y, Y) = -\operatorname{tr} \big( (\operatorname{ad} Y)^2|_{\mathfrak{p}} \big)$. Ánh xạ $\operatorname{ad} Y$ hoán đổi $\mathfrak{k}$ và $\mathfrak{p}$. Vì $\operatorname{tr}(ST) = \operatorname{tr}(TS)$, bình phương của nó có cùng vết trên $\mathfrak{k}$ và trên $\mathfrak{p}$. Vậy $B(Y, Y) = -2\operatorname{Ric}(Y, Y)$. Cả hai dạng đều đối xứng.
:::

::: definition def:rsym-types (Các kiểu)
Một không gian đối xứng có *kiểu compact* nếu $\operatorname{Ric}$ xác định dương, có *kiểu không compact* nếu $\operatorname{Ric}$ xác định âm, và có *kiểu phẳng* nếu $R = 0$.
:::

::: theorem thm:rsym-types (Dấu của độ cong)
Cho $(G, K)$ là một cặp đối xứng hữu hiệu, và cho $M = G/K$ có một mêtric được $G$ bảo toàn.

1. Nếu $M$ có kiểu compact, thì mọi độ cong thiết diện đều $\ge 0$, $M$ compact, và $\pi_1(M)$ hữu hạn.
2. Nếu $M$ có kiểu không compact, thì mọi độ cong thiết diện đều $\le 0$, và $\exp_o \colon T_oM \to M$ là một vi phôi. Vậy $M$ là một đa tạp Hadamard.

Trong cả hai trường hợp, mặt phẳng của $X, Y \in \mathfrak{p}$ có độ cong $0$ khi và chỉ khi $[X, Y] = 0$.
:::

*Kế hoạch:* tách $\mathfrak{p}$ thành các phần mà trên đó mêtric là một bội của $B$, và chứng minh rằng các phần này giao hoán với nhau.

::: proof
*Dấu của độ cong.* Viết $B(X, Y) = \langle AX, Y \rangle$ trên $\mathfrak{p}$ với một ánh xạ đối xứng $A$. Theo @eq:rsym-ricci, các trị riêng $\lambda_1, \lambda_2, \dots$ của $A$ đều âm với kiểu compact và đều dương với kiểu không compact. Gọi $\mathfrak{p}_i$ là các không gian riêng. Với $U \in \mathfrak{k}$, ánh xạ $\operatorname{ad} U$ trên $\mathfrak{p}$ phản đối xứng đối với mêtric và đối với $B$. Vậy nó giao hoán với $A$ và biến mỗi $\mathfrak{p}_i$ vào chính nó. Cho $X \in \mathfrak{p}_i$ và $Y \in \mathfrak{p}_j$ với $i \ne j$, và đặt $U = [X, Y]$. Khi đó $B(U, U) = B(X, [Y, U]) = 0$, vì $[Y, U] \in \mathfrak{p}_j$ trực giao với $\mathfrak{p}_i$ đối với $B$. Vậy $U = 0$ theo @lem:rsym-killing.

Bây giờ cho $X = \sum X_i$ và $Y = \sum Y_i$ với $X_i, Y_i \in \mathfrak{p}_i$, và đặt $U_i = [X_i, Y_i]$. Khi đó $[X, Y] = \sum U_i$, và $[U_i, Y_j] = 0$ với $i \ne j$ theo đồng nhất thức Jacobi. Vậy
$$ \langle R(X, Y)Y, X \rangle = -\sum_i \langle [U_i, Y_i], X_i \rangle = -\sum_i \frac{B([U_i, Y_i], X_i)}{\lambda_i} = \sum_i \frac{B(U_i, U_i)}{\lambda_i} . $$ {#eq:rsym-norm}
Vì $B(U_i, U_i) \le 0$, tổng này $\ge 0$ với kiểu compact và $\le 0$ với kiểu không compact. Nó chỉ bằng $0$ khi mọi $U_i$ bằng $0$, và khi đó $[X, Y] = 0$. Ngược lại, $[X, Y] = 0$ cho độ cong $0$ theo @eq:rsym-curvature.

*Phần 1.* Không gian này thuần nhất, nên $\operatorname{Ric} \ge c > 0$ với một hằng số $c$ chung. Theo @thm:svar-bonnet-myers, $M$ compact, và theo @cor:svar-finite-group, $\pi_1(M)$ hữu hạn.

*Phần 2.* Theo @thm:chad-cartan-hadamard, $\exp_o$ là một ánh xạ phủ. Vậy chỉ cần chứng minh rằng từ $\exp_o(X) = o$ suy ra $X = 0$. Ta có $\exp_o(X) = \exp(X)o$, nên $k = \exp X \in K$ và $\sigma(k) = k$. Điều này nghĩa là $\exp(-X) = \exp(X)$, nên $\exp(2X) = e$ và $e^{2\operatorname{ad} X} = 1$. Dạng $-B(U, \theta V)$ là một tích trong trên $\mathfrak{g}$, vì $B$ âm trên $\mathfrak{k}$ và dương trên $\mathfrak{p}$. Đối với nó, $\operatorname{ad} X$ đối xứng, vì @eq:rsym-invariant cho $-B([X, U], \theta V) = B(U, [X, \theta V]) = -B(U, \theta[X, V])$. Một ánh xạ đối xứng với $e^{2\operatorname{ad} X} = 1$ bằng $0$. Vậy $B(X, X) = 0$ và $X = 0$.
:::

Nếu mêtric là $\langle \, , \rangle = \mp B$ trên $\mathfrak{p}$, thì @eq:rsym-norm nói rằng $K(X, Y) = \pm |[X, Y]|^2$ với $X, Y$ trực chuẩn, trong đó chuẩn trên $\mathfrak{k}$ là chuẩn của $-B$.

## Cặp đối ngẫu

Bên trong đại số Lie phức $\mathfrak{g} \otimes \mathbb{C}$, xét không gian con thực $\mathfrak{g}^* = \mathfrak{k} \oplus i\mathfrak{p}$. Theo @eq:rsym-brackets, nó đóng đối với móc. Nói riêng, $[iX, iY] = -[X, Y] \in \mathfrak{k}$ với $X, Y \in \mathfrak{p}$.

::: definition def:rsym-dual (Các cặp đối ngẫu)
Hai cặp đối xứng $(G, K)$ và $(G^*, K^*)$ là *đối ngẫu* nếu có một đẳng cấu từ $\mathfrak{g}^*$ lên đại số Lie của $G^*$, đưa $\mathfrak{k}$ đến $\mathfrak{k}^*$ và đưa $i\mathfrak{p}$ đến $\mathfrak{p}^*$. Quan hệ này là **đối ngẫu của các không gian đối xứng**.
:::

::: proposition prop:rsym-dual (Độ cong của cặp đối ngẫu)
Cho $(G, K)$ và $(G^*, K^*)$ là hai cặp đối ngẫu với $K^*$ liên thông. Chuyển tích trong của $\mathfrak{p}$ sang $\mathfrak{p}^* = i\mathfrak{p}$ bằng $X \mapsto iX$. Cách làm này cho một mêtric trên $G^*/K^*$ được $G^*$ bảo toàn, và
$$ R^*(iX, iY)iZ = -i \, R(X, Y)Z , \qquad \langle R^*(iX, iY)iY, iX \rangle = -\langle R(X, Y)Y, X \rangle . $$
Vậy phép đối ngẫu hoán đổi kiểu compact và kiểu không compact.
:::

::: proof
Với $U \in \mathfrak{k}$, ánh xạ $\operatorname{ad} U$ phản đối xứng trên $\mathfrak{p}$, nên nó phản đối xứng trên $i\mathfrak{p}$. Do đó $\mathrm{Ad}(\exp U)$ bảo toàn tích trong, và các phần tử này sinh ra nhóm liên thông $K^*$ (@lem:lgp-generated). Theo @eq:rsym-curvature, $R^*(iX, iY)iZ = -[[iX, iY], iZ] = i[[X, Y], Z] = -iR(X, Y)Z$.
:::

::: example ex:rsym-sphere-dual (Mặt cầu và không gian hyperbolic)
Với $S^n = \mathrm{SO}(n + 1)/\mathrm{SO}(n)$, các phần tử của $\mathfrak{p}$ là $X = \begin{pmatrix} 0 & -v^{\mathsf{T}} \\ v & 0 \end{pmatrix}$ với $v \in \mathbb{R}^n$. Phép liên hợp bởi $\operatorname{diag}(i, 1, \dots, 1)$ đưa $iX$ đến $\begin{pmatrix} 0 & v^{\mathsf{T}} \\ v & 0 \end{pmatrix}$ và bảo toàn $\mathfrak{k}$. Các ma trận này thuộc đại số Lie $\mathfrak{so}(1, n)$ của nhóm bảo toàn $-x_0^2 + x_1^2 + \dots + x_n^2$. Vậy đối ngẫu của $S^n$ là $\mathbb{H}^n$. Các đường cong $\exp(tX)o$ là $(\cos t, v\sin t)$ và $(\cosh t, v\sinh t)$ với $|v| = 1$, như trong @fig:rsym-duality.
:::

::: figure fig:rsym-duality {fig=g8-rsym-duality width=1.0}
Các không gian đối ngẫu là quỹ đạo của điểm $o$: (a) mặt cầu, dưới tác động của $\mathrm{SO}(3)$, (b) mặt hyperboloid, dưới tác động của thành phần đơn vị của $\mathrm{SO}(1, 2)$. Các đường cong màu xanh lam là các đường trắc địa $\exp(tX)o$, với một điểm sau mỗi $0.5$ đơn vị độ dài. Các đường tròn là các quỹ đạo của nhóm chung $K = \mathrm{SO}(2)$, với các bán kính $\sin r$ và $\sinh r$.
:::

::: pitfall pit:rsym-dual-spaces (Các cặp đối ngẫu không phải là các không gian đối ngẫu)
Các cặp của $S^n$ và của $\mathbb{R}P^n$ có cùng các đại số Lie, nên $\mathbb{H}^n$ đối ngẫu với cả hai. Đại số Lie chỉ xác định một không gian khi ta không phân biệt các phủ. Trong các ví dụ của chương này, nhóm với đại số Lie $\mathfrak{g}^*$ là một nhóm ma trận. Nói chung, nhóm này tồn tại theo một định lý của Lie mà cuốn sách này không cần đến.
:::

## Tách thành tích

::: proposition prop:rsym-splitting (Ba nhân tử)
Mỗi không gian đối xứng đơn liên $M$ đẳng cự với một tích $M_0 \times M_+ \times M_-$. Ở đây $M_0$ là một $\mathbb{R}^k$ nào đó với $k \ge 0$. Nhân tử $M_+$ là một không gian đối xứng đơn liên có kiểu compact hoặc là một điểm, và $M_-$ là một không gian như vậy có kiểu không compact hoặc là một điểm.
:::

::: proof
Giả sử $\dim M \ge 1$, và viết $M = G/K$ với cặp hữu hiệu của @prop:rsym-converse. Viết $T_oM = V_0 \oplus V_+ \oplus V_-$, trong đó mỗi hạng tử là tổng của các không gian riêng của $\operatorname{Ric}$ với trị riêng lần lượt bằng không, dương và âm. Như trong chứng minh của @thm:rsym-types, ba không gian này giao hoán với nhau, và $\operatorname{ad} \mathfrak{k}$ biến mỗi không gian đó vào chính nó. Với $X, Y \in V_0$ và $U = [X, Y]$, từ $\operatorname{Ric}(X, \cdot) = 0$ ta được $B(U, U) = B(X, [Y, U]) = 0$, nên $U = 0$. Do đó, với các vectơ có các phần $X_a, Y_a, Z_a \in V_a$, ta có
$$ R(X, Y)Z = R(X_+, Y_+)Z_+ + R(X_-, Y_-)Z_- , $$ {#eq:rsym-split}
với các giá trị trong $V_+$ và $V_-$.

*Các nhân tử.* Cho $a \in \{0, +, -\}$, và gọi $\iota_a$ là ánh xạ bằng $1$ trên $V_a$ và bằng $-1$ trên hai không gian còn lại. Theo @eq:rsym-split, nó bảo toàn độ cong. Theo @thm:rsym-global, có một phép đẳng cự $\Phi_a$ của $M$ với $\Phi_a(o) = o$ và đạo hàm $\iota_a$. Gọi $N_a$ là thành phần chứa $o$ của tập các điểm bất động của nó. Theo @prop:rgeo-fixed-set, $N_a$ là một đa tạp con đóng, hoàn toàn trắc địa với $T_oN_a = V_a$. Vậy $N_a$ đầy đủ, và tenxơ độ cong của nó là thu hẹp của $R$. Tenxơ này song song, nên $N_a$ đối xứng địa phương.

*Tích.* Gọi $M_a$ là phủ phổ dụng của $N_a$, với mêtric làm cho phép phủ thành một phép đẳng cự địa phương. Tích $M_0 \times M_+ \times M_-$ đầy đủ, đơn liên và đối xứng địa phương. Tại điểm nằm trên $o$, độ cong của nó là @eq:rsym-split. Vậy theo @thm:rsym-global, nó đẳng cự với $M$. Cùng định lý đó cho thấy mỗi $M_a$ là một không gian đối xứng và không gian phẳng $M_0$ là $\mathbb{R}^k$. Độ cong Ricci của $M_\pm$ xác định dấu tại một điểm, nên nó xác định dấu tại mọi điểm.
:::

Định lý de Rham tách mỗi đa tạp đầy đủ đơn liên thành các nhân tử không tách tiếp được thành tích [@kobayashinomizu1963]. Cuốn sách này không chứng minh và cũng không dùng định lý đó.

::: check chk:rsym-duality
1. Không gian $S^2 \times \mathbb{H}^2$ có kiểu nào? Các nhân tử của nó trong @prop:rsym-splitting là gì?
2. Đối ngẫu của một không gian phẳng là gì?
3. Vì sao cặp $(\mathrm{U}(n + 1), \mathrm{U}(1) \times \mathrm{U}(n))$ của $\mathbb{C}P^n$ không hữu hiệu?
:::
