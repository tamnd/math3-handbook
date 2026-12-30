---
title: Bán kính số
source: content/A17-matrix-analysis/01-unitary-similarity/07-usim-numerical-radius.md
source_hash: "5827f519"
translator: agent
reviewed_by: ""
---

Bán kính phổ $\rho(A)$ là môđun lớn nhất của một trị riêng, và chuẩn toán tử $\lVert A \rVert$ là độ kéo giãn lớn nhất của một vectơ đơn vị. Với một ma trận chuẩn tắc, hai số này bằng nhau. Với ma trận lũy linh $N$ của @ex:usim-nilpotent-disc, chúng là $0$ và $1$. Miền giá trị số cho một số thứ ba, nằm giữa hai số đó và giữ được một số tính chất tốt của cả hai.

## Định nghĩa và các cận

::: definition def:usim-numerical-radius (Bán kính số) {lean="none: Mathlib không có miền giá trị số"}
**Bán kính số** của $A \in M_n$ là
$$ w(A) = \max \{ |z| : z \in W(A) \} = \max_{\lVert x \rVert = 1} |\langle x, Ax \rangle| . $$
:::

Giá trị lớn nhất tồn tại vì $W(A)$ compact (@prop:usim-range-basic). Các trị riêng nằm trong $W(A)$, nên $\rho(A) \le w(A)$, và phép đồng dạng unita không làm thay đổi $w(A)$. Với mỗi $z$, $|z|$ là số lớn nhất trong các số $\operatorname{Re}(e^{-i\theta}z)$, nên @prop:usim-support cho một công thức mà máy tính có thể dùng:
$$ w(A) = \max_{z \in W(A)} \max_\theta \operatorname{Re}(e^{-i\theta}z) = \max_\theta \lambda_1(H_\theta) . $$ {#eq:usim-radius-support}
Hàm `Radius` của `examples/A17/numrange` lấy giá trị lớn nhất trên $m$ góc cách đều nhau. Giá trị này nằm giữa $w(A)\cos(\pi/m)$ và $w(A)$.

::: proposition prop:usim-radius (Bán kính số là một chuẩn) {lean="none: Mathlib không có miền giá trị số"}
Ánh xạ $A \mapsto w(A)$ là một chuẩn trên $M_n$, và với mọi $A \in M_n$
$$ \tfrac12 \lVert A \rVert \le w(A) \le \lVert A \rVert . $$ {#eq:usim-radius-bounds}
Cận trên là một đẳng thức với mỗi ma trận chuẩn tắc, và cận dưới là một đẳng thức với $N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$.
:::

::: proof
Cận trên. Với một vectơ đơn vị $x$, bất đẳng thức Cauchy-Schwarz cho $|\langle x, Ax \rangle| \le \lVert x \rVert \lVert Ax \rVert \le \lVert A \rVert$.

Cận dưới. Viết $A = H + iK$ với các ma trận Hermite $H = (A + A^*)/2$ và $K = (A - A^*)/(2i)$. Theo ký hiệu của @eq:usim-h-theta, $H = H_0$ và $K = H_{\pi/2}$. Với một vectơ đơn vị $x$, $\langle x, H_\theta x \rangle = \operatorname{Re}(e^{-i\theta}\langle x, Ax \rangle)$ nằm trong $[-w(A), w(A)]$. Vậy mỗi trị riêng của ma trận Hermite $H_\theta$ nằm trong khoảng này. Chuẩn của một ma trận Hermite là môđun lớn nhất của một trị riêng (điều kiện 6 của @thm:usim-normal-list), nên $\lVert H \rVert \le w(A)$ và $\lVert K \rVert \le w(A)$. Do đó $\lVert A \rVert \le \lVert H \rVert + \lVert K \rVert \le 2w(A)$.

Chuẩn. Nếu $w(A) = 0$ thì $A = 0$ theo cận dưới. Ngoài ra $w(\alpha A) = |\alpha| w(A)$, và $|\langle x, (A + B)x \rangle| \le w(A) + w(B)$ với $x$ đơn vị cho bất đẳng thức tam giác.

Đẳng thức. Nếu $A$ chuẩn tắc thì $\lVert A \rVert = \rho(A) \le w(A)$ theo điều kiện 6 của @thm:usim-normal-list. Với $N$, $\lVert N \rVert = 1$ và $w(N) = \tfrac12$ theo @ex:usim-nilpotent-disc.
:::

Chuẩn $w$ không nhân tính dưới: $w(NN^*) = w\bigl( \operatorname{diag}(1, 0) \bigr) = 1$, nhưng $w(N)\,w(N^*) = \tfrac14$. Với các lũy thừa của một ma trận, bất đẳng thức đúng.

## Bất đẳng thức lũy thừa

::: theorem thm:usim-power (Bất đẳng thức lũy thừa) {lean="none: Mathlib không có miền giá trị số"}
Với mọi $A \in M_n$ và mọi số nguyên $k \ge 1$,
$$ w(A^k) \le w(A)^k . $$
:::

Ta trình bày chứng minh ngắn của Pearcy [@pearcy1966]. Chứng minh biến $w(A) \le 1$ thành một điều kiện về nghịch đảo của $I - zA$, rồi lấy trung bình trên các căn của đơn vị.

::: lemma lem:usim-radius-resolvent (Bán kính số và các nghịch đảo) {lean="none: Mathlib không có miền giá trị số"}
Cho $A \in M_n$. Khi đó $w(A) \le 1$ khi và chỉ khi, với mọi $z \in \mathbb{C}$ có $|z| < 1$, ma trận $I - zA$ khả nghịch và
$$ \operatorname{Re} \langle x, (I - zA)^{-1}x \rangle \ge 0 \quad \text{với mọi } x \in \mathbb{C}^n . $$
:::

::: proof
Với $|z| < 1$ và $y \in \mathbb{C}^n$,
$$ \operatorname{Re} \langle y, (I - zA)y \rangle = \lVert y \rVert^2 - \operatorname{Re}\bigl( z \langle y, Ay \rangle \bigr) . $$ {#eq:usim-resolvent-form}
Nếu $x = (I - zA)y$ thì $\langle x, (I - zA)^{-1}x \rangle = \langle (I - zA)y, y \rangle$ là số liên hợp của $\langle y, (I - zA)y \rangle$, nên hai số có cùng phần thực.

Cho $w(A) \le 1$. Khi đó @eq:usim-resolvent-form ít nhất là $(1 - |z|)\lVert y \rVert^2 > 0$ với $y \ne 0$. Vậy $I - zA$ khả nghịch, và các phần thực đều $\ge 0$.

Ngược lại, cho $y$ là một vectơ đơn vị với $\langle y, Ay \rangle = re^{i\varphi}$, $r > 0$, và đặt $z = te^{-i\varphi}$ với $0 < t < 1$. Khi đó @eq:usim-resolvent-form bằng $1 - tr$, và theo nhận xét trên, số này $\ge 0$. Vậy $tr \le 1$ với mọi $t < 1$, do đó $r \le 1$, và $w(A) \le 1$.
:::

::: lemma lem:usim-roots-of-unity (Một trung bình trên các căn của đơn vị) {lean="none: một bổ đề phụ cho một chứng minh"}
Cho $k \ge 1$ và $\omega = e^{2\pi i/k}$. Xem như đa thức theo $u$, ta có
$$ \prod_{l=0}^{k-1} (1 - \omega^l u) = 1 - u^k , \qquad \frac{1}{k} \sum_{j=0}^{k-1} \prod_{l \ne j} (1 - \omega^l u) = 1 . $$
:::

::: proof
Hai vế của đẳng thức thứ nhất có bậc $k$, có giá trị $1$ tại $u = 0$, và có $k$ nghiệm phân biệt $\omega^{-l}$. Vậy chúng bằng nhau. Cố định $j$. Vì $(\omega^j u)^k = u^k$, ta có $1 - u^k = (1 - \omega^j u) \sum_{m=0}^{k-1} \omega^{jm}u^m$. Chia đẳng thức thứ nhất cho $1 - \omega^j u$: tích trên các $l \ne j$ là $\sum_{m=0}^{k-1} \omega^{jm}u^m$. Với $1 \le m \le k - 1$, $\omega^m \ne 1$ và $\sum_j \omega^{jm} = (1 - \omega^{mk})/(1 - \omega^m) = 0$. Vậy trung bình theo $j$ chỉ giữ lại số hạng $m = 0$, và số hạng này bằng $1$.
:::

::: proof (Chứng minh bất đẳng thức lũy thừa)
Nếu $A = 0$ thì không có gì phải chứng minh. Trong trường hợp còn lại, đặt $B = A/w(A)$, sao cho $w(B) = 1$, và chỉ cần chỉ ra rằng $w(B^k) \le 1$.

Cho $|\zeta| < 1$, và chọn $z$ với $z^k = \zeta$. Khi đó $|\omega^j z| < 1$, nên mỗi $I - \omega^j zB$ khả nghịch theo @lem:usim-radius-resolvent. Đặt $u = zB$ trong @lem:usim-roots-of-unity; các đẳng thức vẫn đúng, vì mọi thừa số đều là đa thức theo $B$. Đẳng thức thứ nhất cho $\prod_l (I - \omega^l zB) = I - \zeta B^k$, nên $I - \zeta B^k$ khả nghịch. Nhân đẳng thức thứ hai với $(I - \zeta B^k)^{-1}$; theo đẳng thức thứ nhất, mỗi tích trên các $l \ne j$ trở thành $(I - \omega^j zB)^{-1}$:
$$ (I - \zeta B^k)^{-1} = \frac{1}{k} \sum_{j=0}^{k-1} (I - \omega^j zB)^{-1} . $$
Với mỗi $x$ và $j$, $\operatorname{Re} \langle x, (I - \omega^j zB)^{-1}x \rangle \ge 0$ theo @lem:usim-radius-resolvent. Vậy $\operatorname{Re} \langle x, (I - \zeta B^k)^{-1}x \rangle \ge 0$. Điều này đúng với mọi $|\zeta| < 1$, nên theo bổ đề, áp dụng cho $B^k$, ta có $w(B^k) \le 1$.
:::

Định lý này có một ứng dụng trong giải tích số. Một lược đồ $u_{m+1} = Au_m$ ổn định khi các lũy thừa $A^k$ bị chặn. Nếu $w(A) \le 1$ thì @eq:usim-radius-bounds và bất đẳng thức lũy thừa cho $\lVert A^k \rVert \le 2\,w(A^k) \le 2\,w(A)^k \le 2$ với mọi $k \ge 1$.

::: check chk:usim-numerical-radius
1. Tìm $w(A)$ với $A = \operatorname{diag}(1, -2, i)$.
2. Cho $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$. Tìm $w(A)$ bằng @prop:usim-ellipse và $\lVert A \rVert$ bằng @prop:man-norm-formulas, rồi so sánh chúng với @eq:usim-radius-bounds.
3. Chỉ ra rằng $w(A^*) = w(A)$.
:::
