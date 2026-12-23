---
title: Phổ
source: content/N7-functional-analysis/08-spectrum/03-sptr-spectrum.md
source_hash: "bad5ed77"
translator: agent
reviewed_by: ""
---

Mục 8.1 đã tìm ra các số $z$ mà $z - T$ không có nghịch đảo bị chặn, dù $T$ không có trị riêng nào. Mục này gom mọi số như vậy vào một tập, và chứng minh rằng tập đó compact. Trong mục này, $X$ là một không gian Banach phức với $X \ne \{0\}$, và $T \in B(X)$.

## Giải thức và phổ

::: definition def:sptr-spectrum (Tập giải và phổ)
Một số $z \in \mathbb{C}$ thuộc **tập giải** của $T$ nếu $z - T$ là một song ánh từ $X$ lên $X$ có nghịch đảo bị chặn. Khi đó ta viết
$$ R(z) = (z - T)^{-1} . $$
Ánh xạ $z \mapsto R(z)$ trên tập giải là **giải thức của toán tử** $T$. Tập $\sigma(T)$ các số $z$ không thuộc tập giải là **phổ của toán tử** $T$.
:::

::: lean def:sptr-spectrum
:::

Theo định lý toán tử ngược bị chặn (@thm:omap-bounded-inverse), một song ánh bị chặn từ $X$ lên $X$ luôn có nghịch đảo bị chặn. Vậy $z \in \sigma(T)$ khi và chỉ khi $z - T$ không là đơn ánh hoặc không là toàn ánh. Với một ma trận, $z - A$ là toàn ánh khi và chỉ khi nó là đơn ánh, nên $\sigma(A)$ là tập các trị riêng.

::: theorem thm:sptr-closed-bounded (Phổ là tập compact)
1. Nếu $|z| > \lVert T \rVert$, thì $z$ thuộc tập giải, và
$$ R(z) = \sum_{n=0}^{\infty} \frac{T^n}{z^{n+1}} , \qquad \lVert R(z) \rVert \le \frac{1}{|z| - \lVert T \rVert} . $$ {#eq:sptr-neumann}
2. Cho $w$ thuộc tập giải, và cho $|z - w| < 1/\lVert R(w) \rVert$. Khi đó $z$ thuộc tập giải, và
$$ R(z) = \sum_{n=0}^{\infty} (w - z)^n R(w)^{n+1} . $$ {#eq:sptr-local}
3. Phổ $\sigma(T)$ là tập đóng, và nó nằm trong đĩa đóng $|z| \le \lVert T \rVert$. Vậy nó compact. Giải thức liên tục trên tập giải.
:::

::: proof
Với phần 1, viết $z - T = z (I - T/z)$, với $\lVert T/z \rVert < 1$. Theo chuỗi Neumann (@prop:cmap-neumann), vẫn đúng với vô hướng phức với cùng chứng minh, $I - T/z$ có nghịch đảo bị chặn $\sum_n T^n/z^n$, với chuẩn không quá $1/(1 - \lVert T \rVert/|z|)$. Chia cho $z$.

Với phần 2, viết
$$ z - T = (w - T) - (w - z) = (w - T) \big( I - (w - z) R(w) \big) . $$
Chuẩn của $(w - z) R(w)$ nhỏ hơn $1$. Vậy thừa số thứ hai có nghịch đảo $\sum_n (w - z)^n R(w)^n$, lại theo @prop:cmap-neumann, và $z - T$ có nghịch đảo $\sum_n (w - z)^n R(w)^n R(w)$, chính là @eq:sptr-local.

Với phần 3, phần 2 chỉ ra rằng tập giải là tập mở, nên $\sigma(T)$ đóng. Phần 1 chỉ ra rằng nó nằm trong đĩa. Một tập đóng và bị chặn của $\mathbb{C}$ là compact. Với $q = |z - w| \lVert R(w) \rVert < 1$, @eq:sptr-local cho $\lVert R(z) - R(w) \rVert \le \sum_{n \ge 1} q^n \lVert R(w) \rVert = \lVert R(w) \rVert q/(1 - q)$, dần tới $0$ khi $z \to w$.
:::

::: lean thm:sptr-closed-bounded
:::

Phần 2 cũng cho một cận dưới của giải thức. Đĩa tâm $w$ bán kính $1/\lVert R(w) \rVert$ không chứa điểm nào của $\sigma(T)$, nên
$$ \lVert R(w) \rVert \ge \frac{1}{\operatorname{dist}(w, \sigma(T))} . $$ {#eq:sptr-distance}
Chuẩn của giải thức tăng lên ở gần phổ, như @fig:sptr-matrix đã cho thấy với một ma trận.

## Ba phần của phổ

Với một ma trận, mỗi điểm của phổ là một trị riêng. Với một toán tử, $z - T$ có thể không khả nghịch theo ba cách.

::: definition def:sptr-parts (Phổ điểm, phổ liên tục và phổ dư)
1. **Phổ điểm** $\sigma_p(T)$ là tập các $z \in \mathbb{C}$ mà $z - T$ không là đơn ánh. Đây là các trị riêng của $T$.
2. **Phổ liên tục** $\sigma_c(T)$ là tập các $z$ mà $z - T$ là đơn ánh và có ảnh trù mật, nhưng không là toàn ánh.
3. **Phổ dư** $\sigma_r(T)$ là tập các $z$ mà $z - T$ là đơn ánh và ảnh của nó không trù mật.
:::

::: lean def:sptr-parts
:::

Ba tập này rời nhau và nằm trong $\sigma(T)$. Chúng phủ kín phổ: nếu $z - T$ là đơn ánh và toàn ánh, thì nó có nghịch đảo bị chặn theo định lý toán tử ngược bị chặn, và $z \notin \sigma(T)$. Vậy
$$ \sigma(T) = \sigma_p(T) \cup \sigma_c(T) \cup \sigma_r(T) . $$

## Trị riêng xấp xỉ

::: definition def:sptr-approximate (Trị riêng xấp xỉ)
Một số $z \in \mathbb{C}$ là một **trị riêng xấp xỉ** của $T$ nếu có các vectơ $x_n \in X$ với $\lVert x_n \rVert = 1$ và $\lVert (z - T) x_n \rVert \to 0$. Các vectơ $x_n$ là **các vectơ riêng xấp xỉ**.
:::

::: lean def:sptr-approximate
:::

Một trị riêng xấp xỉ $z$ nằm trong $\sigma(T)$. Nếu không, $1 = \lVert R(z) (z - T) x_n \rVert \le \lVert R(z) \rVert \lVert (z - T) x_n \rVert \to 0$. Mỗi trị riêng là một trị riêng xấp xỉ, với $x_n$ là một vectơ riêng cố định có chuẩn $1$. Một điểm $z$ của phổ liên tục cũng là một trị riêng xấp xỉ. Ảnh của $z - T$ trù mật và không phải là toàn bộ $X$, nên nó không đóng. Theo @thm:bop-closed-range, $z - T$ không bị chặn dưới, và điều này cho các $x_n$.

@fig:sptr-approximate minh họa các vectơ riêng xấp xỉ của toán tử nhân $M$ với $z = \frac12$. Cho $f_n = \sqrt{n} \, \mathbb{1}_{I_n}$ với $I_n = [\frac12 - \frac{1}{2n}, \frac12 + \frac{1}{2n}]$. Khi đó $\lVert f_n \rVert = 1$, và $|\frac12 - x| \le \frac{1}{2n}$ trên $I_n$, nên
$$ \Big\lVert \Big( \frac12 - M \Big) f_n \Big\rVert^2 = n \int_{I_n} \Big| \frac12 - x \Big|^2 dx \le \frac{1}{4 n^2} . $$

::: figure fig:sptr-approximate {fig=n7-sptr-approximate width=0.8}
Trái: các hàm $f_n = \sqrt{n} \, \mathbb{1}_{I_n}$ với $n = 2$, $4$ và $8$, trên các khoảng $I_n$ có độ dài $1/n$ và tâm tại $\frac12$. Mỗi hàm có chuẩn $1$ trong $L^2[0, 1]$. Phải: các tích $(\frac12 - x) f_n(x)$, tức các ảnh của $f_n$ qua $\frac12 - M$, co lại khi $n$ tăng.
:::

::: proposition prop:sptr-boundary (Biên của phổ)
Mỗi điểm biên của $\sigma(T)$ là một trị riêng xấp xỉ của $T$.
:::

::: lean prop:sptr-boundary
:::

@exr:sptr-boundary đưa ra chứng minh, với cận dưới @eq:sptr-distance.

## Các phép dịch và toán tử nhân

Phổ của các phép dịch trên $\ell^2$ lấp đầy đĩa đơn vị đóng $\overline{\mathbb{D}} = \{ z : |z| \le 1 \}$, nhưng các phần của chúng khác nhau. @fig:sptr-shift-parts minh họa các phần này. Ta viết $\mathbb{D} = \{ z : |z| < 1 \}$ cho đĩa mở.

::: proposition prop:sptr-shift (Phổ của phép dịch phải)
Với phép dịch phải $S$ trên $\ell^2$, $\sigma(S) = \overline{\mathbb{D}}$. Phổ điểm là rỗng, phổ dư là $\mathbb{D}$, và phổ liên tục là đường tròn đơn vị.
:::

::: proof
Vì $\lVert S \rVert = 1$, $\sigma(S)$ nằm trong $\overline{\mathbb{D}}$ theo @thm:sptr-closed-bounded. Theo @ex:sptr-shift-no-eigenvalue, $S$ không có trị riêng nào. Cho $|z| \le 1$. Theo @prop:sptr-kernel-range và $(z - S)^* = \overline{z} - S^*$, ảnh của $z - S$ trù mật khi và chỉ khi phương trình $S^* y = \overline{z} y$ chỉ có nghiệm $y = 0$. Phương trình này nghĩa là $y_{k+1} = \overline{z} \, y_k$, nên $y = y_1 (1, \overline{z}, \overline{z}^2, \ldots)$.

Nếu $|z| < 1$, thì $y$ này thuộc $\ell^2$, nên ảnh không trù mật và $z \in \sigma_r(S)$. Nếu $|z| = 1$, thì $|y_k| = |y_1|$ với mọi $k$, và điều kiện $y \in \ell^2$ buộc $y = 0$. Vậy ảnh trù mật. Vì $\sigma(S)$ đóng và chứa $\mathbb{D}$, nó chứa đường tròn, và đường tròn là phổ liên tục.
:::

::: lean prop:sptr-shift
:::

::: proposition prop:sptr-left-shift (Phổ của phép dịch trái)
Với phép dịch trái $S^*$ trên $\ell^2$, $\sigma(S^*) = \overline{\mathbb{D}}$. Phổ điểm là $\mathbb{D}$, với các vectơ riêng $(1, z, z^2, \ldots)$, phổ liên tục là đường tròn đơn vị, và phổ dư là rỗng.
:::

::: proof
Phương trình $S^* x = z x$ nghĩa là $x_{k+1} = z x_k$, nên $x = x_1 (1, z, z^2, \ldots)$. Vectơ này thuộc $\ell^2$ và thỏa $x \ne 0$ khi và chỉ khi $|z| < 1$ và $x_1 \ne 0$. Vậy $\sigma_p(S^*) = \mathbb{D}$. Vì $\lVert S^* \rVert \le 1$ và phổ đóng, $\sigma(S^*) = \overline{\mathbb{D}}$. Cho $|z| = 1$. Khi đó $z - S^*$ là đơn ánh, và ảnh của nó trù mật theo @prop:sptr-kernel-range, vì $\overline{z} - S$ là đơn ánh. Vậy đường tròn là phổ liên tục.
:::

::: lean prop:sptr-left-shift
:::

::: figure fig:sptr-shift-parts {fig=n7-sptr-shift-parts width=0.8}
Các phần của phổ của hai phép dịch trên $\ell^2$. Trái, phép dịch phải $S$: đĩa mở là phổ dư và đường tròn là phổ liên tục. Phải, phép dịch trái $S^*$: đĩa mở là phổ điểm, và đường tròn lại là phổ liên tục.
:::

Hai chứng minh trên đã dùng toán tử liên hợp hai lần. Đây là một quy luật chung. Trên một không gian Hilbert $H$, phần 5 của @thm:sptr-adjoint chỉ ra rằng $z - T$ có nghịch đảo bị chặn khi và chỉ khi $(z - T)^* = \overline{z} - T^*$ có nghịch đảo bị chặn, vì $T^{**} = T$. Vậy
$$ \sigma(T^*) = \{ \overline{z} : z \in \sigma(T) \} . $$
Theo @prop:sptr-kernel-range, nếu $z \in \sigma_r(T)$, thì $\overline{z} \in \sigma_p(T^*)$, như với hai phép dịch.

::: proposition prop:sptr-multiplication (Phổ của $M$)
Với toán tử nhân $M$ trên $L^2[0, 1]$, $\sigma(M) = \sigma_c(M) = [0, 1]$.
:::

::: proof
Cho $z \notin [0, 1]$. Hàm $h(x) = 1/(z - x)$ liên tục trên $[0, 1]$, với $|h| \le 1/\operatorname{dist}(z, [0, 1])$, và phép nhân với $h$ là một nghịch đảo bị chặn của $z - M$. Vậy $\sigma(M) \subseteq [0, 1]$. Cho $z \in [0, 1]$. Lấy các khoảng $I_n \subseteq [0, 1]$ có độ dài $1/n$ và chứa $z$. Như với $z = \frac12$ ở trên, $f_n = \sqrt{n} \, \mathbb{1}_{I_n}$ cho $\lVert (z - M) f_n \rVert \le 1/n$. Vậy $z$ là một trị riêng xấp xỉ, và $z \in \sigma(M)$. Theo @ex:sptr-multiplication-no-eigenvalue, $z - M$ là đơn ánh. Vì $M^* = M$, ảnh của nó trù mật theo @prop:sptr-kernel-range. Vậy $z \in \sigma_c(M)$.
:::

::: lean prop:sptr-multiplication
:::

::: check chk:sptr-spectrum
1. Cho $P$ là phép chiếu trực giao của một không gian Hilbert lên một không gian con đóng khác $\{0\}$ và khác toàn bộ không gian. Tìm $\sigma(P)$ và $R(z)$.
2. Tìm phổ của $2 S$ trên $\ell^2$ và ba phần của nó.
3. Chứng minh trực tiếp rằng mỗi trị riêng xấp xỉ $z$ của $T$ thỏa mãn $|z| \le \lVert T \rVert$.
:::
