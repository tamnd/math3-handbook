---
title: "Bài tập"
source: content/G13-schemes/01-locally-ringed-spaces/exercises.md
source_hash: "68362dce"
translator: agent
reviewed_by: ""
---

Mọi vành đều giao hoán và có $1$, và $k$ là một trường.

::: exercise exr:lrs-skyscraper {level=1}
Cho $X = \{s, \eta\}$ là không gian của @ex:lrs-two-point, và cho $A \ne 0$ là một nhóm abel. Tìm mọi lát cắt, ánh xạ thu hẹp và thớ của các bó chọc trời $s_\ast A$ và $\eta_\ast A$. Bó nào trong hai bó này là một bó hằng?
:::

::: exercise exr:lrs-double-point {level=1}
Cho $n \ge 1$. Chứng minh rằng $k[x]/(x^n)$ có đúng một iđêan nguyên tố và đúng $n + 1$ iđêan. Những phần tử nào của vành là khả nghịch?
:::

::: exercise exr:lrs-support {level=1}
Cho $X = \{s_1, s_2, \eta\}$ là không gian với các tập mở nhỏ nhất $U_{s_i} = \{s_i, \eta\}$ và $\{\eta\}$. Theo @prop:shv-finite, một bó các $k$-không gian vectơ trên $X$ được cho bởi các giá trị của nó trên ba tập này và hai ánh xạ tuyến tính.

1. Cho các giá trị là $k$, $k$ và $0$. Tìm $\Gamma(X, \mathcal{F})$ và giá của lát cắt $(1, 0)$.
2. Cho $\mathcal{F}$ là bó hằng $\underline{k}$. Những tập con nào của $X$ là giá của các lát cắt toàn cục?
:::

::: exercise exr:lrs-one-point {level=1}
Mô tả mọi không gian vành có một điểm và mọi cấu xạ giữa chúng. Những không gian nào là không gian vành địa phương, và những cấu xạ nào là cấu xạ giữa các không gian vành địa phương? Hãy nêu một cấu xạ không gian vành giữa hai không gian vành địa phương có một điểm mà không phải là cấu xạ giữa các không gian vành địa phương.
:::

::: exercise exr:lrs-basis-morphisms {level=2}
Cho $\mathcal{B}$ là một cơ sở của tôpô của $X$, không nhất thiết đóng đối với phép giao. Cho $\mathcal{F}$ và $\mathcal{G}$ là các bó nhóm abel trên $X$. Cho $\varphi_U : \mathcal{F}(U) \to \mathcal{G}(U)$ với $U \in \mathcal{B}$ là các đồng cấu giao hoán với các ánh xạ thu hẹp giữa các phần tử của $\mathcal{B}$.

1. Chứng minh rằng có đúng một cấu xạ $\varphi : \mathcal{F} \to \mathcal{G}$ có các ánh xạ này trên các phần tử của $\mathcal{B}$.
2. Chứng minh rằng $\varphi$ là một đẳng cấu nếu mọi $\varphi_U$ với $U \in \mathcal{B}$ là song ánh.
3. Trên không gian $X$ của @exr:lrs-support, cho $\mathcal{G} = \underline{\mathbb{Z}}$. Cho $\mathcal{F}$ có các giá trị $\mathbb{Z}$ trên $U_{s_1}$ và $U_{s_2}$ và giá trị $\mathbb{Z}^2$ trên $\{\eta\}$, với các ánh xạ thu hẹp $m \mapsto (m, 0)$ và $m \mapsto (0, m)$. Tìm một cấu xạ $\varphi : \mathcal{F} \to \mathcal{G}$ là toàn ánh trên mỗi phần tử của cơ sở $\{U_{s_1}, U_{s_2}, \{\eta\}\}$, nhưng không phải là toàn ánh trên $X$.
:::

::: exercise exr:lrs-basis-stalks {level=2}
Cho $\mathcal{B}$ là một cơ sở đóng đối với các giao hữu hạn. Cho $P$ là một tiền bó nhóm abel trên $X$ mà các giá trị trên $\mathcal{B}$ lập thành một bó trên $\mathcal{B}$, và cho $\mathcal{F}'$ là bó mở rộng các giá trị này (@thm:lrs-basis).

1. Dựng một cấu xạ giữa các tiền bó $\theta : P \to \mathcal{F}'$ là song ánh trên mỗi $U \in \mathcal{B}$ và trên mỗi thớ.
2. Chứng minh rằng $\mathcal{F}'$ cùng với $\theta$ là bó hóa của $P$ (@def:shv-sheafification).
3. Áp dụng điều này cho tiền bó trên $\mathbb{R}$ với $P(\varnothing) = 0$ và $P(U) = A$ với mọi $U$ khác, với ánh xạ đồng nhất làm ánh xạ thu hẹp.
:::

::: exercise exr:lrs-direct-products {level=2}
Với các bó nhóm abel $\mathcal{F}_i$ trên $X$, cho $\prod_i \mathcal{F}_i$ là tiền bó có các lát cắt $\prod_i \mathcal{F}_i(U)$.

1. Chứng minh rằng nó là một bó, và rằng $f_\ast \prod_i \mathcal{F}_i = \prod_i f_\ast \mathcal{F}_i$ với mỗi ánh xạ liên tục $f : X \to Y$.
2. Chứng minh rằng với hữu hạn bó, thớ của tích là tích của các thớ.
3. Cho $X = \mathbb{R}$, và cho mọi $\mathcal{F}_i$ với $i = 1, 2, 3, \dots$ là bó các hàm liên tục. Tìm một lát cắt của tích có mầm khác không tại $0$, mặc dù mỗi thành phần của nó có mầm $0$ tại $0$.
:::

::: exercise exr:lrs-smooth {level=2}
Cho $C^\infty$ là bó các hàm thực trên $\mathbb{R}$ có đạo hàm mọi cấp.

1. Chứng minh rằng $(\mathbb{R}, C^\infty)$ là một không gian vành địa phương, và tìm các trường thặng dư của nó.
2. Chứng minh rằng ánh xạ đồng nhất của $\mathbb{R}$ cùng với các bao hàm $C^\infty(V) \to \mathcal{C}(V)$ là một cấu xạ giữa các không gian vành địa phương $(\mathbb{R}, \mathcal{C}) \to (\mathbb{R}, C^\infty)$.
3. Chứng minh rằng $(\mathbb{R}, \mathcal{C})$ và $(\mathbb{R}, C^\infty)$ không đẳng cấu qua bất kỳ ánh xạ nào. Những mầm nào là lập phương?
:::

::: exercise exr:lrs-local-compose {level=2}
Cho $\varphi : A \to B$ và $\psi : B \to C$ là các đồng cấu giữa các vành địa phương.

1. Chứng minh rằng $\psi \circ \varphi$ là địa phương nếu $\varphi$ và $\psi$ là địa phương.
2. Chứng minh rằng $\varphi$ là địa phương nếu $\psi \circ \varphi$ là địa phương. Hãy cho một ví dụ trong đó $\psi \circ \varphi$ là địa phương mà $\psi$ thì không.
3. Chứng minh rằng $\varphi$ là địa phương nếu nó là toàn ánh.
:::

::: exercise exr:lrs-functions {level=3}
Chứng minh @prop:lrs-functions. Với một cấu xạ $k$-tuyến tính $(f, f^\flat)$, lấy $h \in \mathcal{O}_Y(V)$ và $x \in f^{-1}(V)$, rồi chứng tỏ rằng $f^\flat(h)(x) = h(f(x))$. Bạn dùng ở đâu việc $f^\flat$ là tuyến tính trên $k$, và dùng ở đâu điều kiện thứ ba của @def:vspc-space?
:::

::: exercise exr:lrs-monodromy {level=3}
Cho $S^1$ là đường tròn mà ta được từ $[0, 1]$ khi dán $0$ và $1$ thành một điểm $o$, với ánh xạ $p : [0, 1] \to S^1$. Cho $\mathcal{F}$ là một bó các $k$-không gian vectơ trên $S^1$, hằng địa phương với các thớ hữu hạn chiều.

1. Chứng minh rằng mỗi bó không gian vectơ hằng địa phương $\mathcal{G}$ trên $[0, 1]$ đẳng cấu với một bó hằng, nên $\Gamma([0, 1], \mathcal{G}) \to \mathcal{G}_t$ là song ánh với mỗi $t$.
2. Cho $V = \mathcal{F}_o$ và $\mathcal{G} = p^{-1}\mathcal{F}$. Khi đó $\mathcal{G}_0 = \mathcal{G}_1 = V$. Cho $T : V \to V$ gửi mầm tại $0$ của một lát cắt toàn cục của $\mathcal{G}$ đến mầm của nó tại $1$. Chứng minh rằng $\mathcal{F}$ đẳng cấu với bó $\mathcal{F}_T$ sau đây. Các lát cắt của bó này trên $W$ là các ánh xạ hằng địa phương $v : p^{-1}(W) \to V$ với $v(0) = T v(1)$ nếu $o \in W$.
3. Chứng minh rằng với các ma trận khả nghịch $T$ và $T'$, hai bó $\mathcal{F}_T$ và $\mathcal{F}_{T'}$ đẳng cấu khi và chỉ khi $T' = A T A^{-1}$ với một ma trận khả nghịch $A$.
4. Tìm $\Gamma(S^1, \mathcal{F}_T)$, và so sánh với @ex:lrs-twisted.
:::

::: exercise exr:lrs-germs-square {level=3}
Cho $\mathfrak{m}$ là iđêan tối đại của vành $\mathcal{C}_{\mathbb{R}, 0}$ gồm các mầm của các hàm liên tục tại $0$.

1. Chứng minh rằng $\mathfrak{m} = \mathfrak{m}^2$.
2. Chứng minh rằng $\mathfrak{m}$ không hữu hạn sinh.
3. Cho $\mathfrak{n}$ là iđêan tối đại của vành các mầm tại $0$ của các hàm có đạo hàm mọi cấp. Chứng minh rằng $\mathfrak{n} = (x)$ và $\mathfrak{n}^2 \ne \mathfrak{n}$. Số chiều của $\mathfrak{n}/\mathfrak{n}^2$ trên $\mathbb{R}$ là bao nhiêu?
:::

::: exercise exr:lrs-flasque {level=3}
Ta gọi một bó nhóm abel $\mathcal{F}$ trên $X$ là *nhão* (tiếng Anh: flasque) nếu $\mathcal{F}(U) \to \mathcal{F}(V)$ là toàn ánh với mọi tập mở $V \subseteq U \subseteq X$.

1. Chứng minh rằng $f_\ast\mathcal{F}$ là nhão nếu $\mathcal{F}$ là nhão.
2. Cho $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ là khớp với $\mathcal{F}'$ nhão. Chứng minh rằng $0 \to \mathcal{F}'(X) \to \mathcal{F}(X) \to \mathcal{F}''(X) \to 0$ là khớp. Hãy dùng bổ đề Zorn cho các cặp $(U, s)$ trong đó $s \in \mathcal{F}(U)$ nâng một lát cắt cho trước của $\mathcal{F}''(X)$ trên $U$.
3. Chứng minh rằng $\mathcal{F}''$ là nhão nếu $\mathcal{F}'$ và $\mathcal{F}$ là nhão.
4. Phần 2 nói gì về bó $\underline{2 \pi i \mathbb{Z}}$ của @ex:lrs-not-exact? Hãy cho một lát cắt không mở rộng được.
:::

::: exercise exr:lrs-inverse-presheaf {level=3}
Với một ánh xạ liên tục $f : X \to Y$ và một bó nhóm abel $\mathcal{G}$ trên $Y$, đặt $P(U) = \operatorname{colim}_{V \supseteq f(U)} \mathcal{G}(V)$. Bó hóa của tiền bó $P$ là $f^{-1}\mathcal{G}$.

1. Cho $X$ gồm hai điểm mở và $Y$ gồm một điểm, và cho $\mathcal{G} = \underline{\mathbb{Z}}$. Chứng minh rằng $P$ không phải là một bó.
2. Cho $Y = \{a, b, \eta\}$ với các tập mở nhỏ nhất $\{a, \eta\}$, $\{b, \eta\}$ và $\{\eta\}$, cho $X = \{a, b\}$ với ánh xạ bao hàm, và cho $\mathcal{G} = \underline{\mathbb{Z}}$. Chứng minh rằng $P$ không phải là một bó, mặc dù $f$ là đơn ánh và là một phép đồng phôi lên một tập đóng.
3. Chứng minh rằng $P$ là một bó nếu $f$ là đơn ánh và gửi các tập mở đến các tập mở.
4. Chứng minh rằng $P(U) \to f^{-1}\mathcal{G}(U)$ luôn là đơn ánh.
:::

::: exercise exr:lrs-tensor {level=3}
Cho $\mathcal{A} \to \mathcal{B}$ và $\mathcal{A} \to \mathcal{C}$ là các cấu xạ giữa các bó vành trên $Y$. Cho $\mathcal{B} \otimes_{\mathcal{A}} \mathcal{C}$ là bó hóa của tiền bó vành $V \mapsto \mathcal{B}(V) \otimes_{\mathcal{A}(V)} \mathcal{C}(V)$.

1. Chứng minh rằng $(\mathcal{B} \otimes_{\mathcal{A}} \mathcal{C})_y \cong \mathcal{B}_y \otimes_{\mathcal{A}_y} \mathcal{C}_y$ với mỗi $y \in Y$. Hãy so sánh các đồng cấu từ cả hai vành đến một vành $D$.
2. Cho ánh xạ liên tục $f : X \to Y$. Dựng một đẳng cấu bó vành từ $f^{-1}\mathcal{B} \otimes_{f^{-1}\mathcal{A}} f^{-1}\mathcal{C}$ đến $f^{-1}(\mathcal{B} \otimes_{\mathcal{A}} \mathcal{C})$.
:::

::: exercise exr:lrs-gelfand {level=4 source=gelfandkolmogorov1939}
Cho $C(X) = \Gamma(X, \mathcal{C}_X)$, và với $x \in X$ cho $\mathfrak{n}_x$ là iđêan gồm các $h \in C(X)$ có $h(x) = 0$. Cho $X$ và $Y$ là các không gian compact Hausdorff.

1. Chứng minh rằng $x \mapsto \mathfrak{n}_x$ là một song ánh từ $X$ đến tập các iđêan tối đại của $C(X)$.
2. Chứng minh rằng các tập $X_h$ với $h \in C(X)$ tạo thành một cơ sở của tôpô của $X$.
3. Chứng minh rằng mỗi đồng cấu vành $C(Y) \to C(X)$ có dạng $h \mapsto h \circ f$ với đúng một ánh xạ liên tục $f : X \to Y$. Hãy kết luận rằng $X$ và $Y$ đồng phôi nếu các vành $C(X)$ và $C(Y)$ đẳng cấu.
4. Chứng minh rằng $C(\mathbb{R})$ có một iđêan tối đại không phải là một trong các $\mathfrak{n}_x$.
:::

::: exercise exr:lrs-five-points {level=2 compute=true}
Cho $X = \{a_1, a_2, a_3, d, e\}$ với các tập mở nhỏ nhất $U_{a_i} = \{a_i, d, e\}$, $\{d\}$ và $\{e\}$. Cho $\mathcal{F}$ là bó không gian vectơ trên $\mathbb{F}_5$ có giá trị $\mathbb{F}_5$ trên mỗi tập trong năm tập này. Các ánh xạ thu hẹp từ $a_i$ đến $d$ là $1$, còn các ánh xạ từ $a_1$, $a_2$ và $a_3$ đến $e$ là $1$, $2$ và $2$. Dùng @alg:lrs-sections để tìm số chiều của $\mathcal{F}(W)$ với mọi tập mở $W$. Giải thích kết quả bằng tay với ba nhân tử bất kỳ $q_1, q_2, q_3 \in \mathbb{F}_5^\times$ thay cho $1$, $2$ và $2$. Với những nhân tử nào thì $\mathcal{F}$ đẳng cấu với một bó hằng?
:::

::: exercise exr:lrs-lean-field {level=2 lean=true}
Chứng minh rằng mỗi đồng cấu vành từ một trường đến một vành địa phương là địa phương. Điều này nói gì về các cấu xạ giữa các không gian vành từ một không gian vành địa phương đến điểm $(\{\ast\}, K)$ với một trường $K$? Sau đó hãy chứng minh khẳng định thứ nhất trong Lean.

```lean
import Mathlib.RingTheory.LocalRing.RingHom.Basic

example {K R : Type*} [Field K] [CommRing R] [IsLocalRing R] (f : K →+* R) : IsLocalHom f := by
  sorry
```
:::

::: lean exr:lrs-lean-field
:::

## Cùng trao đổi

- Giải thích cho một người bạn hàm $\varepsilon$ trên điểm kép nhớ gì về một đường cong.
- Thảo luận với nhóm của bạn: những bó nào là hằng trên mỗi mảnh của một phủ, nhưng không phải là bó hằng? Hãy xét các lát cắt của một dải Möbius.
- Dạy ý chính bằng lời của bạn: giá trị của một hàm trên một không gian vành địa phương là gì, và vì sao một cấu xạ phải tôn trọng giá trị $0$?
- Dự án: vẽ một không gian hữu hạn có sáu điểm bắt chước một mặt cầu, với hai điểm cho mỗi số chiều $0$, $1$ và $2$. Đặt một không gian một chiều tại mỗi điểm và một dấu trên mỗi mũi tên. Những cách chọn dấu nào cho một bó, và những bó nào trong số đó là bó hằng? Hãy dùng chương trình của @sec:lrs-computing.
