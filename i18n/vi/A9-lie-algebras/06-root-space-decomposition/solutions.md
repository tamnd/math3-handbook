---
title: "Lời giải"
source: content/A9-lie-algebras/06-root-space-decomposition/solutions.md
source_hash: "ea06ba85"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rtsp-opening
1. $h_1 - h_2 = 3$ và $h_1 - h_3 = 3$. Các hàm khác có các giá trị $0, 0, -3, -3$. Vậy hai hàm là $\varepsilon_1 - \varepsilon_2$ và $\varepsilon_1 - \varepsilon_3$.
2. $[E_{13}, E_{32}] = E_{12}$, và $(\varepsilon_1 - \varepsilon_3) + (\varepsilon_3 - \varepsilon_2) = \varepsilon_1 - \varepsilon_2$. $[E_{13}, E_{21}] = -E_{23}$, và $(\varepsilon_1 - \varepsilon_3) + (\varepsilon_2 - \varepsilon_1) = \varepsilon_2 - \varepsilon_3$.
3. Có $n(n - 1)$ hàm. Với $\dim H = n - 1$ tổng là $(n - 1)(n + 1) = n^2 - 1$.
:::

::: answer chk:rtsp-toral
1. Có. Ma trận có ba trị riêng khác nhau $1, -1, 0$, nên nó chéo hóa được. Nếu $g$ đưa nó về dạng đường chéo, thì $\operatorname{ad}$ của nó là đường chéo trong các đơn vị ma trận liên hợp. Vậy mọi bội của nó là phần tử nửa đơn.
2. Có. Ma trận là tam giác trên với đường chéo $-1, 0, 1$. Nó có ba trị riêng khác nhau, và lập luận của câu 1 áp dụng được.
3. Có. Với $x_i \in T_i$ toán tử $\operatorname{ad}(x_1 + x_2)$ là $\operatorname{ad} x_1$ trên $L_1$ và $\operatorname{ad} x_2$ trên $L_2$. Cả hai chéo hóa được, nên $x_1 + x_2$ nửa đơn.
:::

::: answer chk:rtsp-weights
1. Các tích $e_ie_j$ với $i \leq j$ là các vectơ riêng có trọng $\varepsilon_i + \varepsilon_j$. Vậy các trọng là $2\varepsilon_i$ và $\varepsilon_i + \varepsilon_j$ với $i < j$, đều có bội $1$.
2. $H^* = 0$, nên trọng duy nhất là $0$, với $V_0 = V$ và $L_0 = L$.
3. Các trị riêng $z_i - z_j$ là $0$ cho các vị trí trong khối $2 \times 2$, $3$ cho $E_{13}, E_{23}$ và $-3$ cho $E_{31}, E_{32}$. Trọng $0$ có bội $2 + 2 = 4$, từ $E_{12}, E_{21}$ và hai chiều của các ma trận đường chéo. Mỗi trọng có giá trị $\pm3$ tại $z$ có bội $2$, và $4 + 2 + 2 = 8$.
:::

::: answer chk:rtsp-cartan
1. Bước 2 không còn đúng: $C$ có số chiều $4$ và chứa $\operatorname{diag}(1, -1, 0)$, một phần tử nửa đơn không nằm trong $H$. Bước 1 và bước 3 đúng cho mọi đại số con xuyến $H$. Bước 4 dựa vào bước 2, và ở đây $C$ chứa một bản sao của $\mathfrak{sl}_2$ và không lũy linh. Các bước 5 và 6 dựa vào bước 4.
2. $\mathbb{C}x$ abel. Với $u = ax + by$, $[u, x] = -by$ chỉ nằm trong $\mathbb{C}x$ khi $b = 0$. Vậy $N_L(\mathbb{C}x) = \mathbb{C}x$, và nó là một đại số con Cartan. $\mathbb{C}y$ là một iđêan, nên chuẩn hóa tử của nó là $L$, và nó không phải là một đại số con Cartan.
3. $t_\alpha = \tfrac16\operatorname{diag}(0, 1, -1)$, vì $6\operatorname{tr}(t_\alpha h) = h_2 - h_3$. Vậy $\alpha(t_\alpha) = \tfrac16 + \tfrac16 = \tfrac13$.
:::

::: answer chk:rtsp-decomposition
1. $\kappa(x, x) = 0$, vì $\alpha + \alpha = 2\alpha \neq 0$. $\kappa$ khác $0$ trên tổng, vì với $x \neq 0$ trong $L_\alpha$ có $y \in L_{-\alpha}$ với $\kappa(x, y) \neq 0$.
2. Các phần là $\operatorname{diag}(1, 1, -2) \in H$, $E_{12} \in L_{\varepsilon_1 - \varepsilon_2}$ và $2E_{21} \in L_{\varepsilon_2 - \varepsilon_1}$. Chỉ các phần đối nhau ghép cặp: $\kappa(x, x) = 6(1 + 1 + 4) + 2 \cdot 6 \cdot 2\operatorname{tr}(E_{12}E_{21}) = 36 + 24 = 60$.
3. Tổng là $12$. Cùng với $\alpha$, $-\alpha$ cũng là một trọng của môđun phụ hợp, vì $\dim L_{-\alpha} = \dim L_\alpha$, và $-\alpha \neq \alpha$. Vậy các nghiệm đi thành cặp.
:::

::: answer chk:rtsp-sl2
1. Không. Vì $\dim L_{-\alpha} = 1$, $f_\alpha$ là một bội của một vectơ, và $[e_\alpha, f_\alpha] = h_\alpha$ cố định thừa số.
2. $\kappa(h_\alpha, h_\alpha) = 4\kappa(t_\alpha, t_\alpha)/\kappa(t_\alpha, t_\alpha)^2 = 4/\kappa(t_\alpha, t_\alpha)$. Trong $\mathfrak{sl}_3$ số này là $4/\tfrac13 = 12$, và $6\operatorname{tr}\operatorname{diag}(1, 1, 0) = 12$.
3. $H^*$ có số chiều $1$, nên mọi nghiệm là bội của một nghiệm $\alpha$. Theo @thm:rtsp-dim-one, $\Phi = \{\alpha, -\alpha\}$, và cả hai không gian nghiệm có số chiều $1$. Có một nghiệm, vì $\Phi$ sinh ra $H^*$. Vậy $\dim L = 1 + 2 = 3$.
:::

::: answer chk:rtsp-strings
1. $m = r + q = 3$, nên nó là $V(3)$. Các giá trị là $-3, -1, 1, 3$, và $\beta(h_\alpha) = r - q = 1$.
2. $r - q < 0$, nên $q > r \geq 0$ và $q \geq 1$. Vậy $\beta + \alpha$ nằm trong dây.
3. $\alpha_1 - \alpha_2$ không có trong danh sách, $\alpha_1 + \alpha_2$ thì có, và $\alpha_1 + 2\alpha_2$ thì không. Vậy dây là $\alpha_1, \alpha_1 + \alpha_2$, với $r = 0$ và $q = 1$, và $\alpha_1(h_{\alpha_2}) = -1$.
:::

::: answer chk:rtsp-euclidean
1. $h_\beta = \operatorname{diag}(1, 0, -1)$, nên $\langle\alpha, \beta\rangle = \alpha(h_\beta) = 1$. $h_\alpha = \operatorname{diag}(1, -1, 0)$, nên $\langle\beta, \alpha\rangle = 1$. Với $(\alpha, \alpha) = (\beta, \beta) = \tfrac13$ ta được $(\alpha, \beta) = \tfrac16$ và $\cos\theta = \tfrac12$, nên góc là $60$ độ.
2. $\Phi = \{\alpha, -\alpha\}$, và tổng các bình phương là $4 + 4 = 8$. Vậy $1/(\alpha, \alpha) = 2$ và $(\alpha, \alpha) = \tfrac12$.
3. Cả hai số là $(\alpha, \beta)$ nhân với một số khác $0$, nên mỗi số bằng $0$ khi và chỉ khi $(\alpha, \beta) = 0$.
:::

::: answer chk:rtsp-classical
1. Với $\mathfrak{so}_6$, $n = 3$ và $2n(n - 1) = 12$. Với $\mathfrak{sl}_4$ có $4 \cdot 3 = 12$. Trong cả hai trường hợp $\dim H = 3$. Cả hai đại số có số chiều $15$.
2. Cho $\beta = \varepsilon_1 - \varepsilon_2$ và $\alpha = 2\varepsilon_2$. Khi đó $\beta + \alpha = \varepsilon_1 + \varepsilon_2$ là một nghiệm, còn $\beta + 2\alpha$ và $\beta - \alpha = \varepsilon_1 - 3\varepsilon_2$ thì không. Vậy $r = 0$, $q = 1$ và $r - q = -1$. Đối nghiệm là $a_2$, và $\beta(a_2) = -1$.
3. Với $1' = 3$ và $2' = 4$ chúng là $x = E_{14} - E_{23}$ và $y = E_{12} - E_{43}$. Trong $xy$ các tích là $E_{14}E_{43} = E_{13}$ với dấu $-1$, và các tích khác bằng $0$, nên $xy = -E_{13}$. Trong $yx$ tích khác không duy nhất là $E_{12}E_{23}$ với dấu $-1$, nên $yx = -E_{13}$. Vậy $[x, y] = 0$.
:::

## Bài tập

::: solution exr:rtsp-sl3-roots
Ta có $\varepsilon_1 - \varepsilon_3 = \alpha_1 + \alpha_2$. Các giá trị suy ra từ $h_1 - h_2 = 4$ và $h_2 - h_3 = 1$.

| Nghiệm | Tổ hợp | Vectơ nghiệm | Giá trị |
| --- | --- | --- | --- |
| $\varepsilon_1 - \varepsilon_2$ | $\alpha_1$ | $E_{12}$ | $4$ |
| $\varepsilon_2 - \varepsilon_3$ | $\alpha_2$ | $E_{23}$ | $1$ |
| $\varepsilon_1 - \varepsilon_3$ | $\alpha_1 + \alpha_2$ | $E_{13}$ | $5$ |
| $\varepsilon_2 - \varepsilon_1$ | $-\alpha_1$ | $E_{21}$ | $-4$ |
| $\varepsilon_3 - \varepsilon_2$ | $-\alpha_2$ | $E_{32}$ | $-1$ |
| $\varepsilon_3 - \varepsilon_1$ | $-\alpha_1 - \alpha_2$ | $E_{31}$ | $-5$ |
:::

::: solution exr:rtsp-toral-sl2
1. Đại số con $0$ là đại số con xuyến. Nếu $x \neq 0$ nửa đơn, mọi bội của nó nửa đơn và giao hoán, nên $\mathbb{C}x$ là đại số con xuyến. Bây giờ cho $T$ là một đại số con xuyến. Nó abel, nên với $x \neq 0$ trong $T$ nó nằm trong không gian các phần tử giao hoán với $x$. Theo @ex:rtsp-toral-sl2 không gian này là $\mathbb{C}x$. Vậy $T = \mathbb{C}x$, và $x$ nửa đơn.
2. Theo @ex:ssla-sl2-types một phần tử khác $0$ nửa đơn khi và chỉ khi định thức của nó khác $0$. Với $e + h = \begin{bmatrix} 1 & 1 \\ 0 & -1 \end{bmatrix}$ nó là $-1$, và với $e - f = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ nó là $1$. Vậy hai đường thẳng này là đại số con xuyến. Với $h + e - f = \begin{bmatrix} 1 & 1 \\ -1 & -1 \end{bmatrix}$ nó là $-1 + 1 = 0$, nên đường thẳng này không phải là đại số con xuyến.
:::

::: solution exr:rtsp-a2-strings
Bốn nghiệm là $\pm\alpha_1$ và $\pm(\alpha_1 + \alpha_2)$.

- $\alpha = \alpha_1$: $\alpha_2 + \alpha_1$ là một nghiệm, $\alpha_2 + 2\alpha_1$ và $\alpha_2 - \alpha_1$ thì không. Dây là $\alpha_2, \alpha_2 + \alpha_1$, với $r = 0$, $q = 1$. Với $h_\alpha = \operatorname{diag}(1, -1, 0)$, $\alpha_2(h_\alpha) = -1$.
- $\alpha = -\alpha_1$: cũng hai nghiệm đó, với $r = 1$, $q = 0$ và $\alpha_2(h_\alpha) = 1$.
- $\alpha = \alpha_1 + \alpha_2$: $\alpha_2 - \alpha = -\alpha_1$ là một nghiệm, $\alpha_2 - 2\alpha$ và $\alpha_2 + \alpha$ thì không. Dây là $-\alpha_1, \alpha_2$, với $r = 1$, $q = 0$. Với $h_\alpha = \operatorname{diag}(1, 0, -1)$, $\alpha_2(h_\alpha) = 0 + 1 = 1$.
- $\alpha = -\alpha_1 - \alpha_2$: cũng hai nghiệm đó, với $r = 0$, $q = 1$ và $\alpha_2(h_\alpha) = -1$.

Trong cả bốn trường hợp $r - q = \alpha_2(h_\alpha)$.
:::

::: solution exr:rtsp-tensor-dual
Cho $e_1^*, e_2^*, e_3^*$ là cơ sở đối ngẫu. Trên môđun đối ngẫu $(he_j^*)(v) = -e_j^*(hv)$, nên $e_j^*$ có trọng $-\varepsilon_j$. Vậy $e_i \otimes e_j^*$ có trọng $\varepsilon_i - \varepsilon_j$. Các trọng là sáu hàm $\varepsilon_i - \varepsilon_j$ với $i \neq j$, có bội $1$, và $0$ có bội $3$, từ $e_1 \otimes e_1^*$, $e_2 \otimes e_2^*$, $e_3 \otimes e_3^*$. Tổng là $6 + 3 = 9$.

Môđun phụ hợp có cùng sáu trọng đó với bội $1$, và $0$ với bội $\dim H = 2$. Khác biệt là một trọng $0$. Nó đến từ các ma trận vô hướng: $\mathbb{C}^3 \otimes (\mathbb{C}^3)^* \cong \mathfrak{gl}_3 = \mathfrak{sl}_3 \oplus \mathbb{C}I$.
:::

::: solution exr:rtsp-toral-abelian
Cho $T$ là một đại số con xuyến. Như trong chứng minh thứ nhất, $\operatorname{ad} x$ chéo hóa được trên $T$ với $x \in T$. Nếu nó khác $0$ ở đó, thì có $y \neq 0$ trong $T$ và $a \neq 0$ với $[x, y] = ay$.

Không gian $K = \mathbb{C}\operatorname{ad} x + \mathbb{C}\operatorname{ad} y$ là một đại số con của $\mathfrak{gl}(L)$, vì $[\operatorname{ad} x, \operatorname{ad} y] = a\operatorname{ad} y$. Đại số dẫn xuất của nó là $\mathbb{C}\operatorname{ad} y$, và đại số này abel. Vậy $K$ giải được. Theo @cor:nsol-triangular có một cơ sở của $L$ mà trong đó $\operatorname{ad} x$ và $\operatorname{ad} y$ là tam giác trên. Khi đó $a\operatorname{ad} y$, là một hoán tử của các ma trận tam giác trên, có đường chéo $0$. Vậy $\operatorname{ad} y$ lũy linh. Nó cũng chéo hóa được, vì $y \in T$. Vậy $\operatorname{ad} y = 0$ và $ay = [x, y] = -(\operatorname{ad} y)(x) = 0$. Điều này mâu thuẫn với $a \neq 0$ và $y \neq 0$.
:::

::: solution exr:rtsp-additive
Cho $\varphi : L \otimes V \to V$ là ánh xạ tuyến tính với $\varphi(x \otimes v) = xv$. Với $y \in L$,
$$ \varphi(y(x \otimes v)) = \varphi([y, x] \otimes v + x \otimes yv) = [y, x]v + x(yv) = y(xv) = y\varphi(x \otimes v) . $$
Vậy $\varphi$ là một đồng cấu môđun. Cho $x \in L_\alpha$, $v \in V_\mu$ và $h \in H$. Khi đó $h(x \otimes v) = \alpha(h)x \otimes v + x \otimes \mu(h)v = (\alpha + \mu)(h)\,x \otimes v$. Một đồng cấu môđun đưa không gian trọng của $\alpha + \mu$ vào không gian trọng của $\alpha + \mu$, vì $h\varphi(u) = \varphi(hu)$. Vậy $xv = \varphi(x \otimes v) \in V_{\mu + \alpha}$.
:::

::: solution exr:rtsp-orthogonality
Cho $x \in L_\alpha$ và $y \in L_\beta$ với $\alpha + \beta \neq 0$. Theo @prop:rtsp-additive, $\operatorname{ad} y$ đưa $L_\gamma$ vào $L_{\gamma + \beta}$, và $\operatorname{ad} x \operatorname{ad} y$ đưa $L_\gamma$ vào $L_{\gamma + \alpha + \beta}$, với mọi trọng $\gamma$. Lấy một cơ sở của $L$ từ các cơ sở của các không gian trọng của nó. Ảnh của một vectơ cơ sở của $L_\gamma$ nằm trong một không gian trọng khác, hoặc bằng $0$, nên hệ số của chính nó trong ảnh là $0$. Vậy mọi phần tử trên đường chéo của ma trận của $\operatorname{ad} x \operatorname{ad} y$ bằng $0$, và $\kappa(x, y) = 0$.
:::

::: solution exr:rtsp-sp4
Theo @ex:lalg-block-shapes các phần tử của $\mathfrak{sp}_4$ là $\begin{bmatrix} A & B \\ C & -A^T \end{bmatrix}$ với $B$ và $C$ đối xứng. Vậy
$$ x = \begin{bmatrix} a & c & p & q \\ d & b & q & r \\ u & v & -a & -d \\ v & w & -c & -b \end{bmatrix} . $$
Có mười tham số. $H$ được cho bởi $a$ và $b$, tức là $h = \operatorname{diag}(a, b, -a, -b)$ với $\varepsilon_1(h) = a$ và $\varepsilon_2(h) = b$. Vị trí $(i, j)$ được nhân với hiệu của các phần tử $i$ và $j$ của $h$.

| Tham số | Ma trận | Nghiệm |
| --- | --- | --- |
| $c$ | $E_{12} - E_{43}$ | $\varepsilon_1 - \varepsilon_2$ |
| $d$ | $E_{21} - E_{34}$ | $\varepsilon_2 - \varepsilon_1$ |
| $p$ | $E_{13}$ | $2\varepsilon_1$ |
| $q$ | $E_{14} + E_{23}$ | $\varepsilon_1 + \varepsilon_2$ |
| $r$ | $E_{24}$ | $2\varepsilon_2$ |
| $u$ | $E_{31}$ | $-2\varepsilon_1$ |
| $v$ | $E_{32} + E_{41}$ | $-\varepsilon_1 - \varepsilon_2$ |
| $w$ | $E_{42}$ | $-2\varepsilon_2$ |

Trong mỗi hàng có hai vị trí, cả hai hiệu khớp nhau. Với $q$ chúng là $a - (-b)$ tại $(1, 4)$ và $b - (-a)$ tại $(2, 3)$. Mỗi $\operatorname{ad} h$ là đường chéo trong cơ sở gồm các ma trận của bảng và một cơ sở của $H$, nên $H$ là đại số con xuyến. Tám hàm khác nhau và khác $0$, nên các phần tử giao hoán với $H$ là các phần tử chỉ có $a$ và $b$. Vậy $H$ là đại số con xuyến tối đại, và mỗi không gian nghiệm là đường thẳng của ma trận trong hàng của nó.
:::

::: solution exr:rtsp-sln-length
Cho $\alpha = \varepsilon_i - \varepsilon_j$, với $h_\alpha = E_{ii} - E_{jj}$. Với $\gamma = \varepsilon_k - \varepsilon_l$ số $\gamma(h_\alpha)$ là phần tử của $h_\alpha$ ở vị trí $k$ trừ đi phần tử ở vị trí $l$.

- Nó là $2$ chỉ với $\gamma = \alpha$, và $-2$ chỉ với $\gamma = -\alpha$.
- Nó là $1$ với $k = i$ và $l \neq i, j$, và với $l = j$ và $k \neq i, j$. Đây là $2(n - 2)$ nghiệm. Tương tự nó là $-1$ với $2(n - 2)$ nghiệm.
- Nó là $0$ khi cả $k$ và $l$ khác $i$ và $j$. Đây là $(n - 2)(n - 3)$ nghiệm.

Tổng số là $2 + 4(n - 2) + (n - 2)(n - 3) = n^2 - n$, đúng như phải có. Tổng các bình phương là $2 \cdot 4 + 4(n - 2) = 4n$. Vậy $1/(\alpha, \alpha) = \tfrac14 \cdot 4n = n$.
:::

::: solution exr:rtsp-direct-sum
Với $x_i \in L_i$ toán tử $\operatorname{ad}(x_1 + x_2)$ tác động lên $L_1$ như $\operatorname{ad} x_1$ và lên $L_2$ như $\operatorname{ad} x_2$. Vậy với $h_i \in H_i$ phần tử $h_1 + h_2$ nửa đơn, và $H$ là đại số con xuyến. Nếu $x_1 + x_2$ giao hoán với $H$, thì $x_i$ giao hoán với $H_i$, nên $x_i \in C_{L_i}(H_i) = H_i$ theo @thm:rtsp-centralizer. Vậy $C_L(H) = H$. Một đại số con xuyến lớn hơn sẽ abel và sẽ nằm trong $C_L(H)$, nên $H$ tối đại.

Với $\alpha \in \Phi_1$ cho $\tilde\alpha \in H^*$ là hàm $h_1 + h_2 \mapsto \alpha(h_1)$, và định nghĩa $\tilde\beta$ với $\beta \in \Phi_2$ theo cùng một cách. Với $x \in (L_1)_\alpha$, $[h_1 + h_2, x] = \alpha(h_1)x$. Vậy các không gian nghiệm này thuộc về các trọng $\tilde\alpha$, và $L$ là tổng của $H$ và các không gian ứng với mọi $\tilde\alpha$ và $\tilde\beta$. Vậy các nghiệm của $L$ là các hàm $\tilde\alpha$ và $\tilde\beta$.

Dạng Killing của $L$ bằng $0$ giữa $L_1$ và $L_2$, vì $\operatorname{ad} x_1 \operatorname{ad} x_2 = 0$ trên $L$. Trên $L_1$ nó là dạng Killing của $L_1$ (@prop:kill-ideal-restriction). Vậy với $\alpha \in \Phi_1$ phần tử $t_{\tilde\alpha}$ là $t_\alpha \in H_1$: nó có các giá trị đúng trên $H_1$, và nó cho $0$ trên $H_2$. Vậy $(\tilde\beta, \tilde\alpha) = \tilde\beta(t_{\tilde\alpha}) = 0$.
:::

::: solution exr:rtsp-compute
Phép kiểm tra `TestPrint` của gói gọi `Roots` trên `SP(2)` và `SO(5)`, và in mỗi nghiệm bằng các giá trị của nó trên $a_1$ và $a_2$, cùng đường chéo của đối nghiệm của nó. Chạy nó bằng `go test ./A9/roots -run TestPrint -v` trong thư mục `examples`. Đầu ra cho một nghiệm của mỗi cặp như sau. Các nghiệm đối có các đối nghiệm ngược dấu.

| Đại số | Các giá trị trên $a_1, a_2$ | Nghiệm | Đường chéo của đối nghiệm | Theo $a_1, a_2$ |
| --- | --- | --- | --- | --- |
| $\mathfrak{sp}_4$ | $2, 0$ | $2\varepsilon_1$ | $1, 0, -1, 0$ | $a_1$ |
| $\mathfrak{sp}_4$ | $0, 2$ | $2\varepsilon_2$ | $0, 1, 0, -1$ | $a_2$ |
| $\mathfrak{sp}_4$ | $1, 1$ | $\varepsilon_1 + \varepsilon_2$ | $1, 1, -1, -1$ | $a_1 + a_2$ |
| $\mathfrak{sp}_4$ | $1, -1$ | $\varepsilon_1 - \varepsilon_2$ | $1, -1, -1, 1$ | $a_1 - a_2$ |
| $\mathfrak{so}_5$ | $1, 0$ | $\varepsilon_1$ | $2, 0, -2, 0, 0$ | $2a_1$ |
| $\mathfrak{so}_5$ | $0, 1$ | $\varepsilon_2$ | $0, 2, 0, -2, 0$ | $2a_2$ |
| $\mathfrak{so}_5$ | $1, 1$ | $\varepsilon_1 + \varepsilon_2$ | $1, 1, -1, -1, 0$ | $a_1 + a_2$ |
| $\mathfrak{so}_5$ | $1, -1$ | $\varepsilon_1 - \varepsilon_2$ | $1, -1, -1, 1, 0$ | $a_1 - a_2$ |

Cột cuối khớp với @eq:rtsp-classical-coroots. Với mỗi nghiệm $\alpha$ giá trị $\alpha(h_\alpha)$ là $2$: ví dụ, $2\varepsilon_1$ có giá trị $2 \cdot 1$ tại $a_1$, và $\varepsilon_1$ có giá trị $2$ tại $2a_1$.
:::

::: solution exr:rtsp-lean
```lean
import Mathlib

open LieAlgebra LieModule

example (K L : Type*) [Field K] [CharZero K] [LieRing L] [LieAlgebra K L]
    [FiniteDimensional K L] [LieAlgebra.IsKilling K L]
    (H : LieSubalgebra K L) [H.IsCartanSubalgebra] [IsTriangularizable K H L]
    (α : Weight K H L) (hα : α.IsNonZero) :
    Module.finrank K (rootSpace H α) = 1 :=
  LieAlgebra.IsKilling.finrank_rootSpace_eq_one α hα
```

`IsKilling` nói rằng dạng Killing không suy biến. `IsTriangularizable` nói rằng các phần tử của $H$ tác động lên $L$ với mọi trị riêng nằm trong $K$, và trên $\mathbb{C}$ điều này tự động đúng. Trong Mathlib một `Weight` là một hàm có không gian trọng khác không, nên `hα` làm cho nó là một nghiệm.
:::

::: solution exr:rtsp-dim-one
Cho $e, h, f$ là bộ ba của $\alpha$, với $h = h_\alpha$, và cho
$$ P = \mathbb{C}f \oplus H \oplus \bigoplus_{k \geq 1} L_{k\alpha} . $$
*$P$ ổn định dưới $\operatorname{ad} e$, $\operatorname{ad} f$ và $\operatorname{ad} h$.* Với $\operatorname{ad} h$ điều này đúng cho mỗi hạng tử. $\operatorname{ad} e$ đưa $f$ đến $h \in H$, $H$ vào $L_\alpha$ và $L_{k\alpha}$ vào $L_{(k + 1)\alpha}$. $\operatorname{ad} f$ đưa $f$ đến $0$, $H$ vào $\mathbb{C}f$, $L_\alpha$ vào $H$ và $L_{k\alpha}$ vào $L_{(k - 1)\alpha}$ với $k \geq 2$.

*Vết.* Trên $P$ ta có $\operatorname{ad} h = [\operatorname{ad} e, \operatorname{ad} f]$, nên vết của nó là $0$. Trên các hạng tử $h$ tác động bằng các số $-2$, $0$ và $2k$. Vậy
$$ 0 = -2 + 2\dim L_\alpha + 4\dim L_{2\alpha} + 6\dim L_{3\alpha} + \dots . $$
Vì $\dim L_\alpha \geq 1$, ta được $\dim L_\alpha = 1$ và $L_{k\alpha} = 0$ với $k \geq 2$. Điều này đúng cho mọi nghiệm. Vậy $k\alpha \notin \Phi$ với các số nguyên $k \geq 2$, và theo @lem:rtsp-root-facts cả với $k \leq -2$.

*Mọi bội phức.* Cho $c\alpha \in \Phi$ với $c \in \mathbb{C}$. Khi đó $c \neq 0$. Các trị riêng của $h_\alpha$ trên môđun $L$ là các số nguyên (@cor:ssla-integer-eigenvalues), nên $2c = (c\alpha)(h_\alpha) \in \mathbb{Z}$. Với nghiệm $\gamma = c\alpha$ ta có $\alpha = \tfrac1c\gamma$, nên cũng có $\tfrac2c \in \mathbb{Z}$. Các số nguyên $2c$ và $2/c$ có tích $4$, nên $2c \in \{\pm1, \pm2, \pm4\}$. Trường hợp $c = \pm2$ đã bị loại trừ. Nếu $c = \pm\tfrac12$, thì $\alpha = \pm2\gamma$, điều đã bị loại trừ cho nghiệm $\gamma$. Vậy $c = \pm1$.
:::

::: solution exr:rtsp-string
Cho $e, h, f$ là bộ ba của $\alpha$. Cho $a \leq i \leq b$ là một dãy liên tiếp như trong bài tập, và $R$ là tổng của các không gian nghiệm của nó. Vì $L_{\beta + (a - 1)\alpha} = 0$ và $L_{\beta + (b + 1)\alpha} = 0$, $R$ ổn định dưới $\operatorname{ad} e$ và $\operatorname{ad} f$. Vậy vết của $\operatorname{ad} h = [\operatorname{ad} e, \operatorname{ad} f]$ trên $R$ là $0$. Các không gian nghiệm có số chiều $1$, nên
$$ 0 = \sum_{i=a}^b (\beta(h) + 2i) = (b - a + 1)(\beta(h) + a + b), \qquad \beta(h) = -(a + b) . $$

*Các phần 1 và 2.* Giả sử có hai dãy liên tiếp khác nhau, $a \leq i \leq b$ và $a' \leq i \leq b'$, với $b < a'$. Khi đó $a < a'$ và $b < b'$, nhưng $a + b = -\beta(h) = a' + b'$. Đây là một mâu thuẫn. Vậy có một dãy liên tiếp duy nhất. Nó chứa $0$, nên $a = -r$ và $b = q$ với $r, q \geq 0$, và $\beta(h) = r - q$.

*Phần 3.* Cho $\alpha + \beta \in \Phi$, nên $q \geq 1$. Giả sử $[e, L_\beta] = 0$. Khi đó tổng của các $L_{\beta + i\alpha}$ với $-r \leq i \leq 0$ ổn định dưới $\operatorname{ad} e$ và $\operatorname{ad} f$. Cùng lập luận về vết đó cho $\beta(h) = r$. Nhưng $\beta(h) = r - q$, nên $q = 0$, một mâu thuẫn. Vậy $[e, L_\beta]$ là một không gian con khác không của đường thẳng $L_{\alpha + \beta}$, và nó bằng đường thẳng này.
:::

::: solution exr:rtsp-so-odd
Cho $L = \mathfrak{so}_{2n+1}$, gồm các toán tử $x$ của $V$ có $B(xu, u') + B(u, xu') = 0$.

*Ảnh nằm trong $L$.* Đặt $y = \varphi(v \wedge w)$. Ánh xạ $(v, w) \mapsto y$ song tuyến tính và thay phiên, nên $\varphi$ được định nghĩa trên $\Lambda^2V$. Bây giờ $B(yu, u') = B(w, u)B(v, u') - B(v, u)B(w, u')$. Đổi chỗ $u$ và $u'$ làm đổi dấu, nên $B(yu, u') + B(u, yu') = 0$.

*$\varphi$ là một đồng cấu.* Với $x \in L$, dùng $B(w, xu) = -B(xw, u)$:
$$ \begin{aligned} [x, y]u &= x(yu) - y(xu) \\ &= B(w, u)xv - B(v, u)xw + B(xw, u)v - B(xv, u)w \\ &= \varphi(xv \wedge w)u + \varphi(v \wedge xw)u . \end{aligned} $$
Vậy $[x, \varphi(v \wedge w)] = \varphi(x(v \wedge w))$.

*$\varphi$ là song ánh.* Với một vectơ cơ sở $e_a$ cho $e_{\bar a}$ là vectơ có $B(e_a, e_{\bar a}) = 1$, nên $\bar i = i'$, $\overline{i'} = i$, $\bar o = o$. Khi đó $\varphi(e_a \wedge e_b) = E_{a\bar b} - E_{b\bar a}$. Với các cặp $a \neq b$ khác nhau các ma trận này độc lập, vì chúng dùng các vị trí khác nhau. Vậy $\varphi$ là đơn ánh. Cả hai không gian có số chiều $n(2n + 1)$, nên $\varphi$ là một đẳng cấu.

*Các nghiệm.* $V$ có các trọng $\varepsilon_i, -\varepsilon_i, 0$, mỗi trọng có bội $1$. Nếu $v$ và $w$ có các trọng $\mu$ và $\nu$, thì $v \wedge w$ có trọng $\mu + \nu$. Vậy các trọng của $\Lambda^2V$ là các tổng trên các cặp gồm hai vectơ cơ sở khác nhau. Các cặp $\varepsilon_i, -\varepsilon_i$ cho trọng $0$ với bội $n = \dim H$. Các trọng khác là $\pm\varepsilon_i \pm \varepsilon_j$ với $i < j$, và $\pm\varepsilon_i + 0$, mỗi trọng một lần. Vậy $\Phi$ có $4 \cdot \tfrac12n(n - 1) + 2n = 2n^2$ phần tử, như trong bảng.
:::

::: solution exr:rtsp-nilpotent-cartan
1. $K$ tác động lên không gian thương $L/K$ bởi $y(x + K) = [y, x] + K$, và tác động này xác định tốt vì $[K, K] \subseteq K$. Với $y \in K$ toán tử $\operatorname{ad} y$ lũy linh trên $L$, vì $L$ lũy linh. Vậy $y$ tác động lên $L/K$ như một toán tử lũy linh. Vì $L/K \neq 0$, @thm:nsol-engel-common cho một vectơ $x + K \neq 0$ mà mọi $y \in K$ đưa về $0$. Điều này nói rằng $x \notin K$ và $[y, x] \in K$ với mọi $y \in K$. Vậy $x \in N_L(K)$ và $x \notin K$.
2. $L$ lũy linh, và $N_L(L) = L$. Vậy $L$ là một đại số con Cartan. Một đại số con $K \neq L$ không bằng chuẩn hóa tử của nó theo phần 1, nên nó không phải là đại số con Cartan. Trong đại số Heisenberg cho $x = ap + bq + cz$. Khi đó $[x, p] = -bz$, chỉ nằm trong $\mathbb{C}p$ khi $b = 0$. Vậy $N_L(\mathbb{C}p) = \mathbb{C}p \oplus \mathbb{C}z$, lớn hơn $\mathbb{C}p$.
:::

::: solution exr:rtsp-sln-conjugate
1. Mỗi $x \in T$ là một phần tử nửa đơn của $\mathfrak{sl}_n$, nên nó tác động lên $\mathbb{C}^n$ bằng một ma trận chéo hóa được (@thm:ssla-preserve-jordan). Theo @prop:rtsp-weight-decomposition, $\mathbb{C}^n$ có một cơ sở gồm các vectơ riêng chung $v_1, \dots, v_n$ của $T$. Nhân $v_1$ với một số để ma trận $P$ có các cột này có định thức $1$. Khi đó $P^{-1}xP$ là đường chéo có vết $0$ với mọi $x \in T$. Đặt $g = P^{-1}$.

2. Ánh xạ $x \mapsto gxg^{-1}$ là một tự đẳng cấu của $\mathfrak{sl}_n$. Vậy nó đưa một đại số con xuyến tối đại $T$ lên một đại số con xuyến tối đại, và theo phần 1 đại số con này nằm trong $D$. $D$ là đại số con xuyến, nên $gTg^{-1} = D$ và $T = g^{-1}Dg$.

3. Cho $x \in K$. Theo @thm:ssla-abstract-jordan, $\operatorname{ad} x_s$ là phần chéo hóa được của $\operatorname{ad} x$. Vậy nó là một đa thức theo $\operatorname{ad} x$ (@thm:minp-jordan-chevalley). Đa thức này không có hằng số: với $x \neq 0$ phương trình $[x, x] = 0$ chỉ ra rằng $0$ là một trị riêng của $\operatorname{ad} x$, và $\operatorname{ad} x_s$ bằng $0$ trên vectơ riêng $x$ của nó. Vậy đa thức có giá trị $0$ tại $0$. Vì $[x, K] \subseteq K$, ta được $[x_s, K] \subseteq K$. Vậy $x_s \in N(K) = K$, và $x_n = x - x_s \in K$.

$K$ lũy linh, nên $\operatorname{ad} x$ lũy linh trên $K$. Vậy $\operatorname{ad} x_s$, một đa thức theo $\operatorname{ad} x$ không có hằng số, lũy linh trên $K$. Nó cũng chéo hóa được. Vậy $[x_s, K] = 0$. Theo @prop:rtsp-commuting-toral, không gian $T$ sinh bởi các $x_s$ là một đại số con xuyến. Nó nằm trong $K$, và $[T, K] = 0$. Mỗi phần tử của $T$ nửa đơn và nằm trong $K$, nên nó là phần $x_s$ của chính nó. Vậy $T$ là tập các $x_s$.

4. Cho $\mathbb{C}^n = V_1 \oplus \dots \oplus V_r$ là phân tích thành các không gian trọng của $T$. Vì $K$ giao hoán với $T$, mỗi $V_i$ ổn định dưới $K$. Trên $V_i$ mỗi $x \in K$ có một trị riêng duy nhất, là trị riêng của $x_s$, vì $x_n$ lũy linh và giao hoán với $x_s$. Theo @cor:nsol-triangular chọn trong mỗi $V_i$ một cơ sở mà trong đó $K$ là tam giác trên. Gộp lại chúng thành một cơ sở của $\mathbb{C}^n$. Cho $\mathfrak{n}$ là tập các ma trận đưa mỗi $V_i$ vào chính nó và là tam giác trên ngặt ở đó. Vậy $x_n \in \mathfrak{n}$ với $x \in K$, và $K = T \oplus \mathfrak{m}$ với $\mathfrak{m} = K \cap \mathfrak{n}$.

*$\mathfrak{m} = \mathfrak{n}$.* Đại số $\mathfrak{n}$ lũy linh. Nếu $\mathfrak{m} \neq \mathfrak{n}$, thì theo @exr:rtsp-nilpotent-cartan có $y \in \mathfrak{n}$, $y \notin \mathfrak{m}$, với $[y, \mathfrak{m}] \subseteq \mathfrak{m}$. Ngoài ra $[y, T] = 0$, vì $T$ tác động lên mỗi $V_i$ bằng các vô hướng. Vậy $y \in N(K) = K$ và $y \in K \cap \mathfrak{n} = \mathfrak{m}$, một mâu thuẫn.

*Mọi $V_i$ có số chiều $1$.* Giả sử $\dim V_i \geq 2$. Cho $u$ là ma trận đường chéo có các phần tử $1, -1$ tại hai vectơ cơ sở đầu tiên của $V_i$ và $0$ ở các chỗ khác. Nó có vết $0$, nó giao hoán với $T$, và $[u, \mathfrak{n}] \subseteq \mathfrak{n}$. Vậy $u \in N(K) = K = T \oplus \mathfrak{n}$. Nhưng các phần tử của $T \oplus \mathfrak{n}$ có các phần tử trên đường chéo bằng nhau trên $V_i$, một mâu thuẫn.

Vậy $\mathfrak{n} = 0$ và $K = T$ là một đại số con xuyến. Nó tối đại: một đại số con xuyến lớn hơn là abel, nên nó nằm trong $N(K) = K$. Theo phần 2, $K$ liên hợp với $D$.
:::

::: solution exr:rtsp-g2
1. Vì $\beta(h_\alpha) = -3 \neq \pm2$, ta có $\beta \neq \pm\alpha$. Cho $r - q = \beta(h_\alpha) = -3$ là số của dây của $\beta$ dọc theo $\alpha$. Vậy $q \geq 3$, và $\beta + \alpha$, $\beta + 2\alpha$, $\beta + 3\alpha$ là các nghiệm. Giá trị của $\gamma = 3\alpha + \beta$ tại $h_\beta$ là $3 \cdot (-1) + 2 = -1$. Theo @cor:rtsp-reflection-closed, $\gamma + \beta = 3\alpha + 2\beta$ là một nghiệm. Cùng với mỗi nghiệm, nghiệm đối của nó là một nghiệm. Điều này cho $12$ hàm. Chúng khác nhau, vì $\alpha$ và $\beta$ độc lập.

2. Từ $2(\beta, \alpha)/(\alpha, \alpha) = -3$ và $2(\beta, \alpha)/(\beta, \beta) = -1$ ta được $(\beta, \beta) = 3(\alpha, \alpha)$. Chọn đơn vị sao cho $(\alpha, \alpha) = 1$. Khi đó $(\beta, \beta) = 3$ và $(\alpha, \beta) = -\tfrac32$. Vậy $\cos\theta = -\tfrac{3}{2\sqrt3} = -\tfrac{\sqrt3}{2}$, và góc từ $\alpha$ đến $\beta$ là $150$ độ. Trong tọa độ $\alpha = (1, 0)$ và $\beta = (-\tfrac32, \tfrac{\sqrt3}{2})$. Điều này cho:

| Nghiệm | Vectơ | Bình phương độ dài | Góc |
| --- | --- | --- | --- |
| $\alpha$ | $(1, 0)$ | $1$ | $0$ |
| $3\alpha + \beta$ | $(\tfrac32, \tfrac{\sqrt3}{2})$ | $3$ | $30$ |
| $2\alpha + \beta$ | $(\tfrac12, \tfrac{\sqrt3}{2})$ | $1$ | $60$ |
| $3\alpha + 2\beta$ | $(0, \sqrt3)$ | $3$ | $90$ |
| $\alpha + \beta$ | $(-\tfrac12, \tfrac{\sqrt3}{2})$ | $1$ | $120$ |
| $\beta$ | $(-\tfrac32, \tfrac{\sqrt3}{2})$ | $3$ | $150$ |

Cùng với các vectơ đối, có một trong $12$ vectơ tại mỗi bội của $30$ độ. Giả sử có thêm một nghiệm $\gamma$. Theo @thm:rtsp-dim-one nó không phải là một bội của nghiệm nào trong số đó. Vậy nó tạo một góc $\theta$ với $0 < \theta \leq 15$ độ với một $\delta$ nào đó trong $12$ nghiệm. Khi đó
$$ \langle\gamma, \delta\rangle\langle\delta, \gamma\rangle = \frac{4(\gamma, \delta)^2}{(\gamma, \gamma)(\delta, \delta)} = 4\cos^2\theta . $$
Vế trái là một số nguyên. Vế phải nhỏ hơn $4$ và ít nhất là $4\cos^2 15^\circ = 2 + \sqrt3 > 3.7$. Đây là một mâu thuẫn. Vậy $\Phi$ có đúng $12$ phần tử.

3. Trên $H$ toán tử $\operatorname{ad} h$ bằng $0$, và trên mỗi $L_\gamma$, có số chiều $1$, nó là $\gamma(h)$. Vậy $\dim L = 2 + 12 = 14$, và đa thức đặc trưng là
$$ \begin{gathered} t^2(t^2 - a^2)(t^2 - b^2)(t^2 - (a + b)^2)(t^2 - (2a + b)^2) \\ {} \cdot (t^2 - (3a + b)^2)(t^2 - (3a + 2b)^2) . \end{gathered} $$
Bài tập cho thấy $L$ phải trông như thế nào. Việc có một đại số như vậy là một sự kiện riêng, mà Chương 9 chứng minh.
:::
