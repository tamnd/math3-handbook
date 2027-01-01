---
title: "H-không gian"
source: content/G10-homotopy-theory/01-higher-homotopy-groups/07-hhgp-h-spaces.md
source_hash: "6ce1e047"
translator: agent
reviewed_by: ""
---

Đường tròn là một nhóm: hai điểm của $S^1$ nhân với nhau như các số phức. Bạn có thể nhân hai ánh xạ $f, g \colon I^n \to S^1$ theo từng điểm, và điều này cho một tổng thứ hai trên $\pi_n(S^1)$. Mục này chỉ ra rằng một tổng thứ hai như vậy luôn trùng với tổng thứ nhất, và rằng nó buộc $\pi_1$ tác động như ánh xạ đồng nhất.

## H-không gian

::: definition def:hhgp-h-space (H-không gian) {lean="none: math3-lean chưa gắn với nhãn này"}
Một **H-không gian** là một không gian $X$ cùng với một điểm $x_0$ và một ánh xạ $\mu \colon X \times X \to X$ với $\mu(x_0, x_0) = x_0$, sao cho các ánh xạ $x \mapsto \mu(x, x_0)$ và $x \mapsto \mu(x_0, x)$ đồng luân với ánh xạ đồng nhất tương đối với $x_0$.
:::

Một nhóm tôpô với phần tử đơn vị làm $x_0$ là một H-không gian, và hai ánh xạ của nó bằng ánh xạ đồng nhất. Vậy $S^1$, $S^3$ xem như các quaternion đơn vị, và $SO(n)$ là các H-không gian.

Không gian vòng là ví dụ thứ hai. Với các vòng $\gamma$ và $\delta$ tại $x_0$, đặt $\mu(\gamma, \delta) = \gamma \cdot \delta$, tích các đường của G5. Ánh xạ $(\gamma, \delta, t) \mapsto (\gamma \cdot \delta)(t)$ là $\gamma(2t)$ với $t \le \frac12$ và $\delta(2t - 1)$ với $t \ge \frac12$. Mỗi mảnh liên tục trên $\Omega X \times \Omega X \times [0, \frac12]$ hoặc trên $\Omega X \times \Omega X \times [\frac12, 1]$, theo @thm:fsp-evaluation. Vậy toàn bộ ánh xạ liên tục theo @thm:tmap-pasting, và $\mu \colon \Omega X \times \Omega X \to \Omega X$ liên tục theo phần 1 của @thm:fsp-exponential-law. Vòng hằng $c$ thỏa mãn $\mu(c, c) = c$. Công thức
$$ R(\gamma, u)(t) = \gamma \bigl( \min \bigl( \tfrac{2t}{1 + u}, 1 \bigr) \bigr) $$
định nghĩa một ánh xạ $R \colon \Omega X \times I \to \Omega X$ nhờ cùng hai định lý đó. Ta có $R(\gamma, 0) = \gamma \cdot c$, $R(\gamma, 1) = \gamma$ và $R(c, u) = c$. Vậy $\gamma \mapsto \gamma \cdot c$ đồng luân với ánh xạ đồng nhất tương đối với $c$. Ánh xạ $\gamma(\max(\frac{2t - 1 + u}{1 + u}, 0))$ làm điều tương tự cho $\gamma \mapsto c \cdot \gamma$. Do đó $\Omega X$ là một H-không gian.

## Tác động của nhóm cơ bản

::: proposition prop:hhgp-h-space-action (Các H-không gian là không gian abel) {lean="none: phát biểu dùng tác động của nhóm cơ bản lên các lớp bảo toàn điểm gốc, mà math3-lean chưa phát biểu"}
Cho $(X, x_0, \mu)$ là một H-không gian liên thông đường, và cho $Z$ là một phức CW với một ô $0$ chiều $z_0$ làm điểm gốc. Khi đó $\pi_1(X, x_0)$ tác động như ánh xạ đồng nhất lên $[Z, X]_*$. Đặc biệt, $X$ là một không gian abel.
:::

::: proof
Cho $f \colon (Z, z_0) \to (X, x_0)$ là một ánh xạ bảo toàn điểm gốc và $\gamma$ là một vòng tại $x_0$. Đặt $F(z, t) = \mu(f(z), \gamma(1 - t))$. Khi đó $F_0 = F_1 = \mu(f(\cdot), x_0)$, và ánh xạ này đồng luân với $f$ tương đối với $z_0$. Vết của $F$ là $t \mapsto \lambda(\gamma(1 - t))$ với $\lambda(x) = \mu(x_0, x)$. Vậy theo phần 1 của @prop:hhgp-free-classes, $[\lambda \circ \gamma] \cdot [F_0] = [F_1]$. Vì $[F_0] = [F_1] = [f]$, điều này nói rằng $[\lambda \circ \gamma] \cdot [f] = [f]$. Cho $L$ là một đồng luân tương đối với $x_0$ từ $\lambda$ đến ánh xạ đồng nhất. Khi đó $(t, u) \mapsto L(\gamma(t), u)$ là một đồng luân tương đối với hai đầu mút từ $\lambda \circ \gamma$ đến $\gamma$. Vậy $[\gamma] \cdot [f] = [f]$. Với $Z = S^n$, phần 3 của @prop:hhgp-free-classes nói rằng tác động này là tác động của @prop:hhgp-change-basepoint. Vậy $\pi_1$ tác động như ánh xạ đồng nhất lên mỗi $\pi_n$.
:::

Chẳng hạn, $\mathbb{R}P^2$ không phải là một H-không gian, vì nó không phải là không gian abel (@ex:hhgp-rp2-action). Mệnh đề này theo [@hatcher2002, Example 4A.3].

## Lập luận Eckmann-Hilton

::: lemma lem:hhgp-eckmann-hilton (Lập luận Eckmann-Hilton) {lean="none: math3-lean chưa gắn với nhãn này"}
Cho $M$ là một tập với hai phép toán $\circ$ và $\bullet$. Cho $e_\circ$ là một phần tử đơn vị hai phía của $\circ$ và $e_\bullet$ là một phần tử đơn vị hai phía của $\bullet$. Giả sử
$$ (a \bullet b) \circ (c \bullet d) = (a \circ c) \bullet (b \circ d) $$ {#eq:hhgp-eh-interchange}
với mọi $a, b, c, d \in M$. Khi đó $e_\circ = e_\bullet$, hai phép toán bằng nhau, và phép toán này giao hoán và kết hợp.
:::

::: proof
Với $a = d = e_\bullet$ và $b = c = e_\circ$, @eq:hhgp-eh-interchange cho
$$ e_\circ = e_\circ \circ e_\circ = (e_\bullet \bullet e_\circ) \circ (e_\circ \bullet e_\bullet) = (e_\bullet \circ e_\circ) \bullet (e_\circ \circ e_\bullet) = e_\bullet \bullet e_\bullet = e_\bullet . $$
Gọi phần tử đơn vị này là $e$. Khi đó $a \circ b = (a \bullet e) \circ (e \bullet b) = (a \circ e) \bullet (e \circ b) = a \bullet b$, nên hai phép toán bằng nhau. Ngoài ra $a \circ b = (e \bullet a) \circ (b \bullet e) = (e \circ b) \bullet (a \circ e) = b \bullet a = b \circ a$. Về tính kết hợp, @eq:hhgp-eh-interchange với hai phép toán bằng nhau cho $(a \circ b) \circ (e \circ c) = (a \circ e) \circ (b \circ c)$, tức là $(a \circ b) \circ c = a \circ (b \circ c)$.
:::

Cùng lập luận đó cho lại phần 2 của @prop:hhgp-abelian: các tổng $+_1$ và $+_2$ trên $\pi_n$ thỏa mãn @eq:hhgp-eh-interchange theo @eq:hhgp-interchange.

Cho $(X, x_0, \mu)$ là một H-không gian và $n \ge 1$. Với các ánh xạ $f, g \colon (I^n, \partial I^n) \to (X, x_0)$, đặt $(f \odot g)(s) = \mu(f(s), g(s))$. Nó là một ánh xạ giữa các cặp, vì $\mu(x_0, x_0) = x_0$. Một đồng luân của $f$ và một đồng luân của $g$ cho một đồng luân của $f \odot g$, nên $[f] \odot [g] = [f \odot g]$ được định nghĩa tốt. Lớp $[c]$ là một phần tử đơn vị: $f \odot c = \mu(\cdot, x_0) \circ f$ đồng luân với $f$ theo @prop:hhgp-induced, và tương tự $c \odot f \simeq f$. Cả hai dòng của @eq:hhgp-sum cho
$$ (f + g) \odot (f' + g') = (f \odot f') + (g \odot g') , $$
nên @eq:hhgp-eh-interchange đúng với $\bullet = +$ và $\circ = \odot$. Bây giờ bổ đề cho kết quả sau.

::: corollary cor:hhgp-h-space-sum (Tổng trong một H-không gian) {lean="none: math3-lean chưa gắn với nhãn này"}
Cho $(X, x_0, \mu)$ là một H-không gian và $n \ge 1$. Khi đó $[f] + [g] = [\mu \circ (f, g)]$ trong $\pi_n(X, x_0)$. Đặc biệt, $\pi_1(X, x_0)$ là nhóm abel.
:::

Với $X = S^1$ và $n = 1$, hệ quả nói rằng vòng $t \mapsto e^{2 \pi i (k + l) t}$, tích từng điểm của $t \mapsto e^{2 \pi i k t}$ và $t \mapsto e^{2 \pi i l t}$, có lớp $k + l$. Với $X = \Omega Y$, nó nói rằng $\pi_1(\Omega Y) \cong \pi_2(Y)$ là nhóm abel, phù hợp với @prop:hhgp-abelian.

::: check chk:hhgp-h-spaces
1. Trong $S^1$ với phép nhân số phức, cho $f(t) = e^{2 \pi i t}$ và $g(t) = e^{-2 \pi i t}$. $f \odot g$ là gì, và @cor:hhgp-h-space-sum nói gì về nó?
2. Cho $M = \mathbb{Z}$ với $a \circ b = a + b$ và $a \bullet b = \max(a, b)$. Những giả thiết nào của @lem:hhgp-eckmann-hilton không thỏa mãn?
3. Tại sao $\mathbb{R}P^2$ không phải là một H-không gian, mặc dù $S^2 \to \mathbb{R}P^2$ là một phép phủ và $\pi_n(\mathbb{R}P^2) \cong \pi_n(S^2)$ với $n \ge 2$?
:::
