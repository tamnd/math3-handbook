---
title: Giới hạn có trọng
source: content/F14-monoidal-categories/07-enriched-categories/07-enrc-weighted.md
source_hash: "422f0bac"
translator: agent
reviewed_by: ""
---

Trên đường thẳng một chiều, đối tensor $r \pitchfork b$ là điểm $b - r$ (@ex:enrc-cotensors). Nó có một tính chất phổ dụng, nên hẳn nó là một giới hạn. Nhưng là giới hạn của biểu đồ nào? Điểm duy nhất trước mắt ta là $b$, và một giới hạn của các bản sao của $b$ lại là $b$. Một nón cần số $r$ làm *trọng*.

## Định nghĩa

Một nón thông thường trên $G$ với đỉnh $b$ là một cấu xạ $b \to G(i)$ cho mỗi $i$. Đó là một phép biến đổi tự nhiên từ hàm tử hằng $1$ đến $\operatorname{Hom}(b, G(-))$. Ta thay hàm tử hằng bằng một hàm tử bất kỳ đến $\mathcal{V}$.

*Trong mục này, $\mathcal{V}$ đóng, đối xứng và có mọi giới hạn nhỏ.* Cho $\mathcal{D}$ là một $\mathcal{V}$-phạm trù nhỏ và $\mathcal{B}$ là một phạm trù làm giàu bất kỳ trên cùng cơ sở. Với một $\mathcal{V}$-hàm tử $G \colon \mathcal{D} \to \mathcal{B}$ và một vật $b$, các cấu xạ $G_{i, j} \cdot 1 \colon \mathcal{D}(i, j) \otimes \mathcal{B}(b, G(i)) \to \mathcal{B}(b, G(j))$ biến $\mathcal{B}(b, G(-))$ thành một $\mathcal{V}$-hàm tử $\mathcal{D} \to \mathcal{V}$.

::: definition def:enrc-weighted (Giới hạn có trọng)
Cho $\phi \colon \mathcal{D} \to \mathcal{V}$ và $G \colon \mathcal{D} \to \mathcal{B}$ là các $\mathcal{V}$-hàm tử. Một *$\phi$-nón* với đỉnh $L$ là một họ $\gamma_i \colon \phi(i) \to \mathcal{B}(L, G(i))$ thỏa
$$ \gamma_j \circ (1_{\mathcal{D}(i, j)} \cdot 1_{\phi(i)}) = G_{i, j} \cdot \gamma_i \colon \mathcal{D}(i, j) \otimes \phi(i) \to \mathcal{B}(L, G(j)) . $$ {#eq:enrc-cone}
Với mỗi $b$, các cấu xạ $(\gamma_i \cdot 1_{\mathcal{B}(b, L)}) \circ \sigma \colon \mathcal{B}(b, L) \otimes \phi(i) \to \mathcal{B}(b, G(i))$ cho
$$ \mathcal{B}(b, L) \to [\mathcal{D}, \mathcal{V}] \bigl( \phi, \mathcal{B}(b, G(-)) \bigr) . $$ {#eq:enrc-weighted}
Vật $L$ cùng với $\gamma$ là một **giới hạn có trọng** của $G$ với *trọng* $\phi$, viết là $\{\phi, G\}$, nếu @eq:enrc-weighted là một đẳng cấu của $\mathcal{V}$ với mỗi $b$.
:::

Họ này là một phép biến đổi có hình dạng $X = \mathcal{B}(b, L)$: trong @eq:enrc-equivariant-shape, với $\phi$ thay cho $\mathcal{A}(a, -)$, hai vế là $G_{i, j} \cdot \gamma_i \cdot 1_X$ sau $\sigma_{X, \mathcal{D}(i, j) \otimes \phi(i)}$ và sau $(1 \otimes \sigma_{X, \phi(i)}) \circ (\sigma_{X, \mathcal{D}(i, j)} \otimes 1)$, và chúng bằng nhau theo lục giác thứ nhất. Theo @cor:yon-iso, áp dụng cho các điểm của @eq:enrc-weighted, hai giới hạn có trọng đẳng cấu với nhau trong $\mathcal{B}_0$.

Nếu $\mathcal{D}$ có một vật $\ast$ với $\mathcal{D}(\ast, \ast) = I$, thì $\phi$ là một vật $X$, $G$ là một vật $b$, và $\{\phi, G\} = X \pitchfork b$. Vậy các đối tensor là các giới hạn có trọng.

## Giới hạn theo nón

Một biểu đồ thông thường nhận trọng hằng $I$. Đây là một trường hợp riêng nếu $\mathcal{V}$ có các đối tích nhỏ [@kelly1982, Section 3.8]. Ta định nghĩa giới hạn này một cách trực tiếp. Cho $J$ là một phạm trù nhỏ, $G \colon J \to \mathcal{B}_0$ là một hàm tử và $\pi_i \colon I \to \mathcal{B}(L, G(i))$ là một nón trong $\mathcal{B}_0$. Ta gọi $L$ là một *giới hạn theo nón* (conical limit) của $G$ nếu với mỗi $b$, cấu xạ với các thành phần $\pi_i \cdot 1$,
$$ \mathcal{B}(b, L) \to \lim_{i \in J} \mathcal{B}(b, G(i)) , $$ {#eq:enrc-conical}
là một đẳng cấu của $\mathcal{V}$. Các tích theo nón và các bộ cân bằng theo nón được định nghĩa theo cách này. Các điểm của @eq:enrc-conical cho tính chất phổ dụng thông thường, nên một giới hạn theo nón là một giới hạn trong $\mathcal{B}_0$. Nhưng ta đòi hỏi nhiều hơn. Với các khoảng cách, các điểm cho biết khi nào một khoảng cách là $0$, còn đẳng cấu nói rằng $d(b, L) = \sup_i d(b, G(i))$ với mọi $b$.

::: theorem thm:enrc-weighted (Dựng các giới hạn có trọng)
Cho $\mathcal{V}$ là một phạm trù monoidal đối xứng đóng có mọi giới hạn nhỏ, và cho $\phi \colon \mathcal{D} \to \mathcal{V}$ và $G \colon \mathcal{D} \to \mathcal{B}$ là các $\mathcal{V}$-hàm tử, trong đó $\mathcal{D}$ nhỏ. Nếu $\mathcal{B}$ có các đối tensor, các tích nhỏ theo nón và các bộ cân bằng theo nón, thì $\{\phi, G\}$ tồn tại. Nó là một bộ cân bằng theo nón
$$ \{\phi, G\} \to \prod_i \phi(i) \pitchfork G(i) \rightrightarrows \prod_{i, j} \bigl( \mathcal{D}(i, j) \otimes \phi(i) \bigr) \pitchfork G(j) . $$ {#eq:enrc-weighted-equalizer}
:::

::: proof
Gọi $P$ và $Q$ là hai tích đó. Phép chiếu từ $P$ đến $\phi(i) \pitchfork G(i)$ và cấu xạ $\varepsilon$ của đối tensor này cho $p_i \colon \phi(i) \to \mathcal{B}(P, G(i))$, và theo cùng cách đó $Q$ có $q_{i, j} \colon \mathcal{D}(i, j) \otimes \phi(i) \to \mathcal{B}(Q, G(j))$. Theo @eq:enrc-conical và @eq:enrc-cotensor, với mọi $b$ và $X$, ánh xạ $x \mapsto ((p_i \cdot x) \circ \sigma_{X, \phi(i)})_i$ là một song ánh từ các cấu xạ $x \colon X \to \mathcal{B}(b, P)$ đến các họ cấu xạ $X \otimes \phi(i) \to \mathcal{B}(b, G(i))$. Điều tương tự đúng cho $Q$ và các $q_{i, j}$. Ở đây ta dùng việc các tích là các tích theo nón. Một tích trong $\mathcal{B}_0$ chỉ cho song ánh này khi $X = I$, và như vậy không đủ cho phần dưới đây.

Với $b = P$ và $X = I$, khẳng định về $Q$ cho ta hai cấu xạ $s, t \colon P \to Q$ của $\mathcal{B}_0$ thỏa $q_{i, j} \cdot s = p_j \circ (1 \cdot 1)$, như trong @eq:enrc-cone, và $q_{i, j} \cdot t = G_{i, j} \cdot p_i$. Gọi $e \colon I \to \mathcal{B}(L, P)$ là bộ cân bằng theo nón của chúng và đặt $\gamma_i = p_i \cdot e$. Từ $s \cdot e = t \cdot e$ suy ra @eq:enrc-cone, nên $\gamma$ là một $\phi$-nón.

Cho $b$ và $X$ là các vật bất kỳ. Theo @eq:enrc-conical cho bộ cân bằng, $y \mapsto e \cdot y$ là một song ánh từ các cấu xạ $X \to \mathcal{B}(b, L)$ đến các cấu xạ $x \colon X \to \mathcal{B}(b, P)$ thỏa $s \cdot x = t \cdot x$. Đặt $\theta_i^\flat = (p_i \cdot x) \circ \sigma_{X, \phi(i)}$. Theo khẳng định về $Q$, đẳng thức $s \cdot x = t \cdot x$ đúng khi và chỉ khi với mọi $i$ và $j$, ta có
$$ \bigl( p_j \circ (1 \cdot 1) \bigr) \cdot x = G_{i, j} \cdot p_i \cdot x \colon \mathcal{D}(i, j) \otimes \phi(i) \otimes X \to \mathcal{B}(b, G(j)) . $$
Hợp thành cả hai vế với đẳng cấu $\sigma_{X, \mathcal{D}(i, j) \otimes \phi(i)}$. Theo tính tự nhiên của nó, vế trái trở thành $\theta_j^\flat \circ (1_X \otimes (1 \cdot 1))$. Theo lục giác thứ nhất, vế phải trở thành $(G_{i, j} \cdot \theta_i^\flat) \circ (\sigma_{X, \mathcal{D}(i, j)} \otimes 1)$. Vậy đẳng thức này là @eq:enrc-equivariant-shape cho $\phi$ và $\mathcal{B}(b, G(-))$. Nó nói rằng $\theta$ là một phép biến đổi có hình dạng $X$.

Do đó $y \mapsto ((\gamma_i \cdot y) \circ \sigma)_i$ là một song ánh từ các cấu xạ $X \to \mathcal{B}(b, L)$ đến các phép biến đổi có hình dạng $X$, tự nhiên theo $X$. Theo phần 1 của @prop:enrc-functor-category, các phép biến đổi này là các cấu xạ từ $X$ đến vế phải của @eq:enrc-weighted. Song ánh này là phép hợp thành với cấu xạ của @eq:enrc-weighted. Theo @cor:yon-iso, cấu xạ này là một đẳng cấu.
:::

Với $\mathcal{V} = \mathsf{Set}$, đối tensor $S \pitchfork b$ là một tích của các bản sao của $b$, nên một phạm trù có các tích và các bộ cân bằng thì có mọi giới hạn có trọng, và điều này bao hàm @thm:lim-products-equalizers.

## Trọng là các phần miễn phí

::: example ex:enrc-weighted-metric (Trọng trong một không gian mêtric Lawvere)
Cho $\phi \colon D \to [0, \infty]$ và $G \colon D \to X$ là các ánh xạ không giãn, trong đó $\phi(j) \le \phi(i) + d(i, j)$. Vế phải của @eq:enrc-weighted là một cận trên đúng theo @eq:enrc-sup. Vậy một điểm $L$ là một giới hạn có trọng khi và chỉ khi
$$ d(x, L) = \sup_i \bigl( d(x, G(i)) - \phi(i) \bigr)^+ \quad \text{với mọi } x \in X . $$ {#eq:enrc-weighted-metric}
Hãy coi $\phi(i)$ là một phần miễn phí, tức là phần không tốn gì của chuyến đi đến $G(i)$. Với $\phi = 0$, ta có giới hạn theo nón: khoảng cách đến $L$ là khoảng cách lớn nhất trong các khoảng cách đến các điểm $G(i)$.

Trên đường thẳng một chiều, cho $\phi$ hữu hạn và $D$ khác rỗng. Vế phải là $(\sup_i (G(i) - \phi(i)) - x)^+$, nên $\{\phi, G\} = \sup_i (G(i) - \phi(i))$ nếu số này hữu hạn. Cho $D$ có ba điểm, với khoảng cách $\infty$ giữa hai điểm khác nhau, và cho $G$ có các độ cao $2$, $5$, $3$. Giới hạn theo nón là độ cao lớn nhất $5$. Với các trọng $1$, $4$, $0$, giới hạn là $\max(1, 1, 3) = 3$ (@fig:enrc-weights).
:::

::: figure fig:enrc-weights {fig=f14-enrc-weights width=0.95}
Một giới hạn theo nón và một giới hạn có trọng trên đường thẳng một chiều. Các đường mảnh là chi phí của một chuyến đi từ $x$ lên ba điểm, bên trái là khi không có phần miễn phí, bên phải là khi có các phần miễn phí $1$, $4$, $0$. Đường đậm là giá trị lớn nhất của chúng, tức là chi phí của một chuyến đi đến giới hạn. Ở bên phải, hai trong số các đường mảnh trùng nhau.
:::

Ta có thể bỏ các trọng bằng cách dùng một biểu đồ lớn hơn không? Với $\mathcal{V} = \mathsf{Set}$, cách này làm được, với một bản sao của $G(i)$ cho mỗi phần tử của $\phi(i)$. Nói chung thì không.

::: proposition prop:enrc-graded-weight (Một trọng không phải là hằng)
Cho $G$ là một nhóm abel, $a \neq 1$ là một phần tử của $G$, và cho $\mathcal{V} = \mathsf{Vect}_K(G)$ (@def:mnct-graded) với phép đổi chỗ làm phép đối xứng. Khi đó $K_a \pitchfork I \cong K_{a^{-1}}$ trong $\mathcal{V}$. Với một hàm tử $J \to \mathcal{V}$ có giá trị $I$ trên mọi vật, không giới hạn theo nón nào của nó đẳng cấu với $K_{a^{-1}}$.
:::

::: proof
Phép đổi chỗ bảo toàn bậc vì $G$ là abel. Một cấu xạ $U \otimes V \to W$ là một họ các ánh xạ tuyến tính $U_g \otimes V_b \to W_{g b}$, nên $\mathcal{V}$ đóng với $[V, W]_g = \prod_b \operatorname{Hom}(V_b, W_{g b})$. Khi $V = K_a$ và $W = I$, chỉ $b = a$ và $g = a^{-1}$ cho một không gian khác $0$. Vậy $K_a \pitchfork I = [K_a, I] \cong K_{a^{-1}}$.

Cho $L$ là một giới hạn theo nón của một hàm tử có mọi giá trị là $I$. Ta so sánh bậc $1$ của hai vế của @eq:enrc-conical với $b = K_g$. Ở vế trái, nó là $[K_g, L]_1 = \operatorname{Hom}(K, L_g) \cong L_g$. Ở vế phải, nó là giới hạn của các không gian $[K_g, I]_1 \cong I_g$, vì hàm tử $V \mapsto V_1 \cong \operatorname{Hom}(I, V)$ bảo toàn các giới hạn (@thm:lim-hom-preserves). Với $g \neq 1$, ta có $I_g = 0$, nên $L_g = 0$. Nhưng $K_{a^{-1}}$ khác $0$ ở bậc $a^{-1} \neq 1$.
:::

::: check chk:enrc-weighted
1. Ba điểm của đường thẳng một chiều ở các độ cao $2$, $5$, $3$ có các trọng $0$, $2$, $4$. Tìm giới hạn có trọng.
2. Trong một không gian mêtric, cho $L$ là tích theo nón của $x$ và $y$. Chứng minh rằng $x = y$.
:::
