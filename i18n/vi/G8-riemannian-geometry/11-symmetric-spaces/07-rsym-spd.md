---
title: "Không gian các ma trận xác định dương"
source: content/G8-riemannian-geometry/11-symmetric-spaces/07-rsym-spd.md
source_hash: "e5918c97"
translator: agent
reviewed_by: ""
---

Các ma trận hiệp phương sai và các ma trận Gram khả nghịch, cùng các tenxơ khuếch tán, là những điểm của không gian $\mathcal{P}_n$ các ma trận đối xứng xác định dương cỡ $n \times n$. Với $V, W \in \operatorname{Sym}(n) = T_A\mathcal{P}_n$, đặt
$$ \langle V, W \rangle_A = \operatorname{tr} (A^{-1} V A^{-1} W) . $$ {#eq:rsym-spd-metric}
Đây là **mêtric bất biến afin**; chuẩn của nó nằm trong @ex:rsym-inverse. Tên gọi này đến từ tính bất biến dưới mỗi phép đổi tọa độ của $\mathbb{R}^n$, tác động bằng $A \mapsto gAg^{\mathsf{T}}$.

::: theorem thm:rsym-spd (Các ma trận xác định dương)
Cho $n \ge 1$, và gọi $G$ là thành phần chứa $1$ của $\mathrm{GL}(n, \mathbb{R})$.

1. Các ánh xạ $A \mapsto gAg^{\mathsf{T}}$ với $g \in \mathrm{GL}(n, \mathbb{R})$ là các phép đẳng cự, và $G$ tác động bắc cầu. Không gian $\mathcal{P}_n = G/\mathrm{SO}(n)$ là một không gian đối xứng với $s_P(A) = PA^{-1}P$.
2. Ta có $\exp_1(V) = e^V$. Với $A, B \in \mathcal{P}_n$, có đúng một đường trắc địa $\gamma$ với $\gamma(0) = A$ và $\gamma(1) = B$:
$$ \gamma(t) = A^{1/2} \big( A^{-1/2} B A^{-1/2} \big)^t A^{1/2} , \qquad d(A, B) = \Big( \sum_{i=1}^n (\log \lambda_i)^2 \Big)^{1/2} , $$ {#eq:rsym-spd-distance}
trong đó $\lambda_1, \dots, \lambda_n$ là các trị riêng của $A^{-1}B$.
3. Tại điểm $1$, ta có $R(V, W)Z = -\frac{1}{4}[[V, W], Z]$, nên $K(V, W) = \frac{1}{4} \operatorname{tr} \big( [V, W]^2 \big) \le 0$ với $V, W$ trực chuẩn. Không gian $\mathcal{P}_n$ là một đa tạp Hadamard.
:::

::: proof
*Phần 1.* Với $A' = gAg^{\mathsf{T}}$ và $V' = gVg^{\mathsf{T}}$, ta có $A'^{-1}V' = (g^{\mathsf{T}})^{-1}A^{-1}Vg^{\mathsf{T}}$. Vậy các vết bằng nhau. Mỗi $A \in \mathcal{P}_n$ là $gg^{\mathsf{T}}$ với $g = A^{1/2} = \exp(\frac{1}{2}\log A) \in G$. Theo @ex:rsym-inverse, $s_1(A) = A^{-1}$ là phép đối xứng tại $1$. Từ @eq:rsym-conjugate với $\varphi(A) = P^{1/2}AP^{1/2}$, ta được $s_P(A) = PA^{-1}P$.

Đặt $\sigma(g) = (g^{\mathsf{T}})^{-1}$ trên $G$. Trên $G$, định thức dương, nên $G^\sigma = G \cap \mathrm{O}(n) = \mathrm{SO}(n)$. Đây cũng là nhóm con ổn định của $1$. Vậy $(G, \mathrm{SO}(n))$ là một cặp đối xứng, $\mathfrak{p} = \operatorname{Sym}(n)$, và $G/\mathrm{SO}(n) \to \mathcal{P}_n$, $g \mapsto gg^{\mathsf{T}}$, là một vi phôi theo @thm:lgp-homogeneous. Một phần tử $X \in \mathfrak{p}$ là vectơ tiếp xúc
$$ \tfrac{d}{dt}\Big|_{t=0} e^{tX} \cdot 1 \cdot (e^{tX})^{\mathsf{T}} = 2X . $$ {#eq:rsym-two}

*Phần 3, độ cong.* Đặt $V = 2X$, $W = 2Y$ và $Z = 2T$. Theo @eq:rsym-curvature, $R(V, W)Z = -2[[X, Y], T] = -\frac{1}{4}[[V, W], Z]$. Với $V, W$ trực chuẩn, ta có
$$ K(V, W) = -\tfrac{1}{4}\operatorname{tr}([[V, W], W]V) = -\tfrac{1}{4}\operatorname{tr}([V, W][W, V]) = \tfrac{1}{4}\operatorname{tr}([V, W]^2) . $$
Ma trận $C = [V, W]$ phản đối xứng, nên $\operatorname{tr}(C^2) = -\operatorname{tr}(CC^{\mathsf{T}}) \le 0$. Do tính thuần nhất, không độ cong thiết diện nào dương.

*Phần 2.* Theo @thm:rsym-curvature và @eq:rsym-two, đường trắc địa xuất phát từ $1$ với vận tốc $V = 2X$ là $e^{tX}e^{tX} = e^{tV}$. Vậy $\exp_1(V) = e^V$. Theo định lý phổ, $V \mapsto e^V$ là một song ánh từ $\operatorname{Sym}(n)$ lên $\mathcal{P}_n$, với ánh xạ ngược $\log$. Vậy có đúng một đường trắc địa từ $1$ đến $B$, đó là $B^t$. Nó là đường ngắn nhất, và $d(1, B) = |\log B|$ là căn bậc hai của tổng các bình phương $(\log \lambda_i)^2$ ứng với các trị riêng của $B$. Phép đẳng cự cho bởi $g = A^{1/2}$ chuyển kết quả này đến $A$. Ma trận $A^{-1/2}BA^{-1/2}$ có cùng các trị riêng với $A^{-1}B$. Theo @thm:chad-cartan-hadamard, $\exp_1$ là một ánh xạ phủ. Nó đơn ánh, nên $\mathcal{P}_n$ đơn liên và là một đa tạp Hadamard.
:::

Số $\frac{1}{4}$ trong độ cong đến từ thừa số $2$ trong @eq:rsym-two. Không gian này với $n = 2$ được vẽ trong @fig:rsym-cone dưới đây.

::: figure fig:rsym-cone {fig=g8-rsym-cone width=0.85}
Nón $\mathcal{P}_2$, với các tọa độ $x = \frac{1}{2}(a_{11} - a_{22})$, $y = a_{12}$, $z = \frac{1}{2}(a_{11} + a_{22})$, nên $\det A = z^2 - x^2 - y^2$. Mặt được vẽ là $\det A = 1$, đến khoảng cách $1.6$ tính từ ma trận $1$. Các đường cong là các đường trắc địa $e^{tV}$ xuất phát từ $1$. Với $\operatorname{tr} V = 0$ (màu xanh lam), chúng ở lại trong mặt này. Đường nét đứt là $e^t \cdot 1$. Phần phía trước của nón được bỏ đi.
:::

## Tách định thức ra

::: proposition prop:rsym-spd-one (Định thức một)
Cho $n \ge 2$ và đặt $\mathcal{P}_n^1 = \{A \in \mathcal{P}_n : \det A = 1\}$.

1. Ánh xạ $(t, A) \mapsto e^{t/\sqrt{n}}A$ là một phép đẳng cự từ $\mathbb{R} \times \mathcal{P}_n^1$ lên $\mathcal{P}_n$.
2. Không gian $\mathcal{P}_n^1 = \mathrm{SL}(n, \mathbb{R})/\mathrm{SO}(n)$ là một không gian đối xứng có kiểu không compact và là một đa tạp Hadamard.
:::

::: proof
*Phần 1.* Ánh xạ ngược là $B \mapsto (\frac{1}{\sqrt{n}}\log\det B, (\det B)^{-1/n}B)$. Các vectơ tiếp xúc của $\mathcal{P}_n^1$ tại $A$ là các $V$ với $\operatorname{tr}(A^{-1}V) = 0$. Đạo hàm của ánh xạ đưa $(r, V)$ đến một vectơ $V'$ tại $A' = e^{t/\sqrt{n}}A$ với $A'^{-1}V' = \frac{r}{\sqrt{n}} + A^{-1}V$. Vết của bình phương của nó là $r^2 + |V|_A^2$.

*Phần 2.* Một nhân tử của một tích là hoàn toàn trắc địa, ở đây còn đóng, và $s_P$ biến $\mathcal{P}_n^1$ thành chính nó khi $\det P = 1$. Vậy $\mathcal{P}_n^1$ là một không gian đối xứng. Nó vi phôi với $\{V \in \operatorname{Sym}(n) : \operatorname{tr} V = 0\}$ bằng $\log$, nên nó là một đa tạp Hadamard. Mỗi $g \in \mathrm{SL}(n, \mathbb{R})$ là $(gg^{\mathsf{T}})^{1/2}k$ với $k \in \mathrm{SO}(n)$. Vậy nhóm này liên thông, và chứng minh của @thm:rsym-spd cho cặp với $\mathfrak{p} = \{X \in \operatorname{Sym}(n) : \operatorname{tr} X = 0\}$. Vì không độ cong thiết diện nào dương, $\operatorname{Ric}(X, X) = 0$ chỉ đúng khi $[X, Y] = 0$ với mọi $Y \in \mathfrak{p}$. Khi đó $X$ là một bội của $1$ có vết $0$, nên $X = 0$. Do đó $\operatorname{Ric} < 0$.
:::

::: example ex:rsym-spd2 (Trường hợp hai nhân hai)
Trong $\mathcal{P}_2^1$, tại điểm $1$, đặt $V = \frac{1}{\sqrt{2}}\operatorname{diag}(1, -1)$ và $W = \frac{1}{\sqrt{2}}\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Chúng trực chuẩn, vì $\operatorname{tr} V^2 = \operatorname{tr} W^2 = 1$. Bình phương của $[V, W] = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ có vết $-2$. Vậy $K(V, W) = -\frac{1}{2}$, và $\mathcal{P}_2^1$ là mặt phẳng hyperbolic với mọi độ dài nhân với $\sqrt{2}$.

Các khoảng cách phù hợp với điều này. Ma trận $g = \operatorname{diag}(e^{1/2}, e^{-1/2})$ đưa $i$ đến $ei$, ở khoảng cách $1$ trong $\mathbb{H}^2$. Trong $\mathcal{P}_2^1$, nó đưa $1$ đến $\operatorname{diag}(e, \frac{1}{e})$, ở khoảng cách $\sqrt{1 + 1} = \sqrt{2}$.
:::

Dọc theo một đường trắc địa, định thức là $\det \gamma(t) = (\det A)^{1-t}(\det B)^t$ (@exr:rsym-determinant). Đoạn thẳng từ $A$ đến $B$ có định thức lớn hơn ở giữa, như @fig:rsym-ellipses cho thấy.

::: figure fig:rsym-ellipses {fig=g8-rsym-ellipses width=1.0}
Từ $A$ đến $B$, vẽ bằng các elip $\{A^{1/2}u : |u| = 1\}$. Cả hai có diện tích $\pi$, các bán trục $2$ và $\frac{1}{2}$, và hai trục dài tạo với nhau góc $60°$. Trên: đường trắc địa của @eq:rsym-spd-distance tại $t = 0, \frac{1}{4}, \frac{1}{2}, \frac{3}{4}, 1$. Mọi diện tích đều là $\pi$. Dưới: đoạn thẳng $(1 - t)A + tB$. Elip ở giữa của nó có diện tích $1.907\pi$.
:::

## Các không gian ma trận khác

Các bước tương tự cho các không gian của bảng sau. Trong cột $G/K$ của bảng, phép đối hợp là $g \mapsto DgD$ với một ma trận đường chéo $D$ gồm các dấu, hoặc $g \mapsto \bar{g}$, hoặc phép hoán đổi hai nhân tử.

| Không gian | $G/K$ | Số chiều | Hạng | Không gian đối ngẫu |
| --- | --- | --- | --- | --- |
| mặt cầu $S^n$ | $\mathrm{SO}(n + 1)/\mathrm{SO}(n)$ | $n$ | $1$ | $\mathbb{H}^n$ |
| $\mathbb{C}P^n$ | $\mathrm{SU}(n + 1)/\mathrm{S}(\mathrm{U}(1) \times \mathrm{U}(n))$ | $2n$ | $1$ | $\mathrm{SU}(1, n)/K$ |
| các $p$-phẳng có định hướng trong $\mathbb{R}^{p+q}$ | $\mathrm{SO}(p + q)/(\mathrm{SO}(p) \times \mathrm{SO}(q))$ | $pq$ | $\min(p, q)$ | $\mathrm{SO}(p, q)_0/K$ |
| nhóm $\mathrm{SU}(n)$ | $\mathrm{SU}(n)^2/\mathrm{SU}(n)$ | $n^2 - 1$ | $n - 1$ | $\mathrm{SL}(n, \mathbb{C})/\mathrm{SU}(n)$ |
| $\mathrm{SU}(n)/\mathrm{SO}(n)$ | như cột trước | $\frac{(n - 1)(n + 2)}{2}$ | $n - 1$ | $\mathcal{P}_n^1$ |

Mục tiếp theo định nghĩa hạng. Hàng cuối là $\mathfrak{g}^*$ của $\mathcal{P}_n^1$: các ma trận $U + iX$ với $U$ phản đối xứng và $X$ đối xứng có vết $0$ tạo thành $\mathfrak{su}(n)$.

::: check chk:rsym-spd
1. Tính $d(1, 4 \cdot 1)$ trong $\mathcal{P}_2$ và trong $\mathcal{P}_3$.
2. Với những $V, W \in \operatorname{Sym}(n)$ nào thì $K(V, W) = 0$ tại điểm $1$?
3. Nếu không kể cách tham số hóa, đoạn thẳng $(1 - t) \cdot 1 + tB$ có phải là một đường trắc địa không, với $B = 4 \cdot 1$ và với $B = \operatorname{diag}(1, 4)$?
:::
