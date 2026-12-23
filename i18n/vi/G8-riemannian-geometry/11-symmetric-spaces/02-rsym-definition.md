---
title: "Các không gian đối xứng"
source: content/G8-riemannian-geometry/11-symmetric-spaces/02-rsym-definition.md
source_hash: "4a2f0721"
translator: agent
reviewed_by: ""
---

::: definition def:rsym-symmetric-space (Không gian đối xứng)
Cho $M$ là một đa tạp Riemann liên thông và $p \in M$. Một *phép đối xứng tại $p$* là một phép đẳng cự $s_p \colon M \to M$ với $s_p(p) = p$ và $d(s_p)_p = -1$. Một **không gian đối xứng** là một đa tạp Riemann liên thông có phép đối xứng tại mỗi điểm của nó.
:::

Một phép đẳng cự được xác định bởi giá trị và đạo hàm của nó tại một điểm (@thm:rgeo-isometry-rigidity). Vậy có không quá một phép đối xứng tại $p$, và $s_p \circ s_p = \mathrm{id}$. Với mỗi phép đẳng cự $\varphi$ của $M$, ta có
$$ \varphi \circ s_p \circ \varphi^{-1} = s_{\varphi(p)} , $$ {#eq:rsym-conjugate}
vì vế trái có điểm bất động $\varphi(p)$ và có đạo hàm $-1$ tại đó. Một phép đẳng cự biến đường trắc địa thành đường trắc địa, nên
$$ s_p(\exp_p v) = \exp_p(-v) $$ {#eq:rsym-exp}
mỗi khi $\exp_p$ xác định tại $v$.

::: theorem thm:rsym-homogeneous (Các không gian đối xứng là thuần nhất)
Một không gian đối xứng $M$ là đầy đủ, và với mọi $x, y \in M$ có một phép đẳng cự $\varphi$ với $\varphi(x) = y$.
:::

::: proof
Cho $\gamma \colon [0, b) \to M$ là một đường trắc địa với $b < \infty$. Chọn $t_0$ với $\frac{b}{2} < t_0 < b$, và gọi $s$ là phép đối xứng tại $\gamma(t_0)$. Đường cong $c(t) = s(\gamma(2t_0 - t))$ là một đường trắc địa trên $(2t_0 - b, 2t_0]$. Nó có $c(t_0) = \gamma(t_0)$ và $c'(t_0) = ds(-\gamma'(t_0)) = \gamma'(t_0)$. Vậy $c$ kéo dài $\gamma$ đến thời điểm $2t_0 > b$. Do đó mỗi đường trắc địa xác định với mọi thời gian, và $M$ đầy đủ theo @thm:hori-hopf-rinow.

Cho $x \ne y$. Theo cùng định lý đó, có một đường trắc địa ngắn nhất từ $x$ đến $y$. Gọi $m$ là trung điểm của nó. Theo @eq:rsym-exp, phép đối xứng tại $m$ đưa $x$ đến $y$.
:::

Vậy một không gian đối xứng là một đa tạp [[homogeneous-riemannian-manifold|thuần nhất]]. Mệnh đề đảo là sai: @ex:rsym-lens cho một không gian thuần nhất không đối xứng.

## Di chuyển dọc theo một đường trắc địa

Trong $\mathbb{R}^n$, hai phép đối xứng qua điểm cho một phép tịnh tiến: $2q - (2p - x) = x + 2(q - p)$. Ta làm như vậy dọc theo một đường trắc địa.

::: definition def:rsym-transvection (Phép tịnh tiến trắc địa)
Cho $M$ là một không gian đối xứng và $\gamma \colon \mathbb{R} \to M$ là một đường trắc địa khác hằng. Với $t \in \mathbb{R}$, phép đẳng cự $\tau_t = s_{\gamma(t/2)} \circ s_{\gamma(0)}$ là một **phép tịnh tiến trắc địa của một không gian đối xứng**, dọc theo $\gamma$.
:::

Trong @fig:rsym-transvection, bạn thấy hai bước này và chuyển động.

::: figure fig:rsym-transvection {fig=g8-rsym-transvection width=1.0}
Một phép tịnh tiến trắc địa của mặt phẳng hyperbolic dọc theo đường trắc địa $\gamma$. (a) Lá cờ tại $\gamma(0)$, ảnh của nó qua $s_{\gamma(0)}$ (màu nhạt), rồi ảnh qua $s_{\gamma(t/2)}$, với $t = 1.6$. (b) Các ảnh của lá cờ qua $\tau_t$ với $t = -1.6, 0, 1.6$, và các quỹ đạo của ba điểm. Chỉ quỹ đạo $\gamma$ là đường trắc địa.
:::

::: proposition prop:rsym-transvection (Các phép tịnh tiến trắc địa)
Cho $\tau_t$ là các phép tịnh tiến trắc địa dọc theo $\gamma$.

1. Ta có $\tau_t(\gamma(s)) = \gamma(s + t)$, và đạo hàm của $\tau_t$ tại $\gamma(s)$ là phép vận chuyển song song dọc theo $\gamma$ từ $\gamma(s)$ đến $\gamma(s + t)$.
2. Ta có $\tau_s \circ \tau_t = \tau_{s + t}$, và $(t, x) \mapsto \tau_t(x)$ trơn. Vận tốc $X$ của dòng này là một trường Killing với $X = \gamma'$ và $\nabla X = 0$ dọc theo $\gamma$.
:::

::: proof
*Phần 1.* Theo @eq:rsym-exp, $s_{\gamma(a)}(\gamma(s)) = \gamma(2a - s)$. Vậy $\tau_t(\gamma(s)) = s_{\gamma(t/2)}(\gamma(-s)) = \gamma(s + t)$. Cho $E$ là một trường song song dọc theo $\gamma$. Một phép đẳng cự biến trường song song thành trường song song. Vậy $s \mapsto d(s_{\gamma(a)}) E(s)$ song song dọc theo $s \mapsto \gamma(2a - s)$, và tại $s = a$ nó bằng $-E(a)$. Do đó $d(s_{\gamma(a)}) E(s) = -E(2a - s)$. Hai bước như vậy cho $d\tau_t E(s) = E(s + t)$.

*Phần 2, luật nhóm.* Theo phần 1, các phép đẳng cự $\tau_s \circ \tau_t$ và $\tau_{s + t}$ có cùng giá trị và cùng đạo hàm tại $\gamma(0)$. Vậy chúng bằng nhau.

*Tính trơn.* Gọi $x \in M$ là tốt nếu $\tau_t(x)$ và $d(\tau_t)_x$ phụ thuộc trơn vào $t$. Theo phần 1, điểm $\gamma(0)$ là tốt. Nếu $x$ tốt và $B$ là một hình cầu chuẩn tắc quanh $x$, thì $\tau_t(\exp_x w) = \exp_{\tau_t(x)}(d(\tau_t)_x w)$ trơn theo $(t, w)$, nên $\tau$ trơn trên $\mathbb{R} \times B$ và mọi điểm của $B$ đều tốt. Do tính thuần nhất, có các hình cầu chuẩn tắc cùng một bán kính quanh mọi điểm. Vậy tập các điểm tốt vừa mở vừa đóng, và nó là $M$.

*Trường vectơ.* Dòng $\tau$ gồm các phép đẳng cự, nên $X$ là một trường Killing, và $X_{\gamma(s)} = \gamma'(s)$ theo phần 1. Cho $v \in T_{\gamma(s)}M$, và cho $c$ là một đường cong với $c'(0) = v$. Theo @eq:lcc-symmetry, $\nabla_v X = D_u \partial_t \tau_t(c(u)) = D_t \partial_u \tau_t(c(u)) = D_t \, d\tau_t(v)$ tại $t = u = 0$. Đại lượng này bằng $0$, vì $t \mapsto d\tau_t(v)$ song song.
:::

Vậy phép vận chuyển song song dọc theo một đường trắc địa là đạo hàm của một chuyển động của cả không gian.

## Hai họ ví dụ

::: example ex:rsym-group (Các nhóm compact)
Cho $G$ là một nhóm Lie liên thông với một mêtric song bất biến. Mỗi nhóm Lie compact liên thông đều có một mêtric như vậy (@prop:rmet-biinvariant). Phép nghịch đảo $s_e(x) = x^{-1}$ có đạo hàm $-1$ tại $e$. Với $h \in G$, ta có $x^{-1} = h^{-1} (x h^{-1})^{-1}$. Vậy đạo hàm của $s_e$ tại $h$ là đạo hàm của một phép tịnh tiến phải, rồi $-1$ trên $T_eG$, rồi đạo hàm của một phép tịnh tiến trái. Do đó $s_e$ là một phép đẳng cự. Phép đối xứng tại $g$ là $s_g(x) = g \, x^{-1} g$. Đường cong $\gamma(t) = \exp(tX)$ là một đường trắc địa, vì $\nabla_X X = \frac{1}{2}[X, X] = 0$ (@prop:lcc-biinvariant). Các phép tịnh tiến trắc địa dọc theo nó là $\tau_t(x) = \exp(\frac{t}{2}X) \, x \exp(\frac{t}{2}X)$.
:::

::: example ex:rsym-cpn (Không gian xạ ảnh phức)
Nhóm $\mathrm{U}(n + 1)$ tác động lên $\mathbb{C}P^n$ bằng các phép đẳng cự, và nó đưa mỗi điểm đến mọi điểm khác. Đặt $p = [1 : 0 : \dots : 0]$. Ma trận đường chéo $\operatorname{diag}(1, -1, \dots, -1)$ cho ánh xạ $[1 : z] \mapsto [1 : -z]$ với $z \in \mathbb{C}^n$. Vậy nó là phép đối xứng tại $p$, và $\mathbb{C}P^n$ là một không gian đối xứng. Các điểm bất động của nó là $p$ và mọi điểm $[0 : z]$; các điểm sau tạo thành một $\mathbb{C}P^{n-1}$.
:::

Một phép đối xứng có thể có các điểm bất động khác ngoài $p$, nhưng $p$ luôn là điểm cô lập trong số đó, theo @eq:rsym-exp.

::: check chk:rsym-definition
1. Chứng minh của @thm:rsym-homogeneous dùng $t_0 > \frac{b}{2}$ ở đâu?
2. Một hình tròn mở của $\mathbb{R}^2$ có phải là một không gian đối xứng không?
3. Trên $S^2$, với $\gamma$ là đường xích đạo, $\tau_t$ là ánh xạ nào? Với những $t$ nào thì $\tau_t = \mathrm{id}$?
:::
