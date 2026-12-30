---
title: "Các định lý đẳng cấu"
source: content/A14-lattices-universal-algebra/06-algebras-and-congruences/05-alc-isomorphism-theorems.md
source_hash: "36716520"
translator: agent
reviewed_by: ""
---

Trong mục này, $A$ và $B$ là các đại số của cùng một ngôn ngữ. Cả ba định lý đều dựa trên một bổ đề.

::: lemma lem:alc-factor-through (Phân tích một đồng cấu) {lean="none: Mathlib has Con.lift for monoids at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Cho $h \colon A \to B$ là một đồng cấu và $\theta \in \operatorname{Con} A$ với $\theta \subseteq \ker h$. Khi đó có đúng một đồng cấu $g \colon A/\theta \to B$ thỏa mãn $g \circ \nu_\theta = h$. Nó là đơn ánh khi và chỉ khi $\theta = \ker h$.
:::

::: proof
Điều kiện này nói rằng $g(a/\theta) = h(a)$, nên $g$ là duy nhất. Nó được định nghĩa tốt: $a \mathrel{\theta} a'$ cho $h(a) = h(a')$, vì $\theta \subseteq \ker h$. Nó là một đồng cấu:
$$ g(F(a_1/\theta, \dots, a_n/\theta)) = h(F(a_1, \dots, a_n)) = F(g(a_1/\theta), \dots, g(a_n/\theta)) . $$
Cuối cùng, $g(a/\theta) = g(a'/\theta)$ khi và chỉ khi $(a, a') \in \ker h$. Vậy $g$ là đơn ánh khi và chỉ khi $\ker h \subseteq \theta$, tức là $\ker h = \theta$.
:::

Với một đại số con $B$ của $A$ và $\theta \in \operatorname{Con} A$, đặt
$$ B^\theta = \{ a \in A : a \mathrel{\theta} b \text{ với ít nhất một } b \in B \} . $$
Thu hẹp $\theta \cap B^2$ là một tương đẳng của $B$, vì @eq:alc-compatible cho $A$ đúng nói riêng với các phần tử của $B$.

::: theorem thm:alc-isomorphism (Các định lý đẳng cấu) {lean="none: Mathlib has Con.quotientKerEquivRange for monoids and FirstOrder.Language.quotientStructure at commit fc4f59e577f, and this book found no isomorphism theorem for general structures there; the tie waits for Math3/A14/Ch06Congruences.lean"}
1. (Định lý thứ nhất) Cho $h \colon A \to B$ là một đồng cấu. Khi đó $a/\ker h \mapsto h(a)$ là một đẳng cấu từ $A/\ker h$ lên đại số con $h(A)$.
2. (Định lý thứ hai) Cho $B$ là một đại số con của $A$ và $\theta \in \operatorname{Con} A$. Khi đó $B^\theta$ là một đại số con của $A$, và $b/(\theta \cap B^2) \mapsto b/(\theta \cap (B^\theta)^2)$ là một đẳng cấu
$$ B/(\theta \cap B^2) \cong B^\theta / (\theta \cap (B^\theta)^2) . $$ {#eq:alc-second}
3. (Định lý thứ ba) Cho $\theta, \varphi \in \operatorname{Con} A$ với $\theta \subseteq \varphi$. Khi đó $\varphi/\theta = \{ (a/\theta, b/\theta) : (a, b) \in \varphi \}$ là một tương đẳng của $A/\theta$, và $(a/\theta)/(\varphi/\theta) \mapsto a/\varphi$ là một đẳng cấu
$$ (A/\theta)/(\varphi/\theta) \cong A/\varphi . $$ {#eq:alc-third}
:::

::: proof
(1) Áp dụng @lem:alc-factor-through với $\theta = \ker h$. Ánh xạ $g$ là đơn ánh, và ảnh của nó là $h(A)$.

(2) Tập $B^\theta$ chứa $B$. Cho $a_i \in B^\theta$, với $a_i \mathrel{\theta} b_i$ và $b_i \in B$. Khi đó $F(a_1, \dots, a_n) \mathrel{\theta} F(b_1, \dots, b_n) \in B$, nên $B^\theta$ là một tập con đóng. Đặt $\theta' = \theta \cap (B^\theta)^2$, và cho $h \colon B \to B^\theta/\theta'$ biến $b$ thành $b/\theta'$. Nó là một đồng cấu, vì nó là hợp thành của ánh xạ bao hàm $B \to B^\theta$ với $\nu_{\theta'}$. Nó là toàn ánh: với $a \in B^\theta$, lấy $b \in B$ thỏa mãn $a \mathrel{\theta} b$, khi đó $a/\theta' = h(b)$. Hạt nhân của nó là $\theta \cap B^2$. Áp dụng (1).

(3) Áp dụng @lem:alc-factor-through cho $h = \nu_\varphi$, có hạt nhân $\varphi$ chứa $\theta$. Ta được $g \colon A/\theta \to A/\varphi$ với $g(a/\theta) = a/\varphi$, và $g$ là toàn ánh. Hạt nhân của nó là tập các cặp $(a/\theta, b/\theta)$ với $(a, b) \in \varphi$, tức là $\varphi/\theta$. Vậy $\varphi/\theta$ là một tương đẳng, và (1) cho @eq:alc-third.
:::

Sách này đánh số định lý thứ hai và thứ ba giống như A3 (@thm:hom-second-isomorphism, @thm:hom-third-isomorphism). Burris và Sankappanavar gọi @eq:alc-third là Định lý đẳng cấu thứ hai và @eq:alc-second là Định lý thứ ba [@burrissankappanavar1981, Chapter II, Theorems 6.15 and 6.18, pp. 47-49].

::: proposition prop:alc-correspondence (Định lý tương ứng) {lean="none: Mathlib has Con.correspondence for types with a multiplication at commit fc4f59e577f; the tie waits for Math3/A14/Ch06Congruences.lean"}
Cho $\theta \in \operatorname{Con} A$. Ánh xạ $\varphi \mapsto \varphi/\theta$ là một đẳng cấu dàn từ khoảng $\{ \varphi \in \operatorname{Con} A : \theta \subseteq \varphi \}$ lên $\operatorname{Con}(A/\theta)$. Ánh xạ ngược của nó biến $\psi$ thành $\{ (a, b) : (a/\theta, b/\theta) \in \psi \}$.
:::

::: proof
Theo @thm:alc-isomorphism (3), $\varphi/\theta$ nằm trong $\operatorname{Con}(A/\theta)$. Với $\psi \in \operatorname{Con}(A/\theta)$, tập $\psi^* = \{ (a, b) : (a/\theta, b/\theta) \in \psi \}$ là hạt nhân của $\nu_\psi \circ \nu_\theta$. Vậy nó là một tương đẳng, và nó chứa $\ker \nu_\theta = \theta$.

Vì $\nu_\theta$ là toàn ánh, $\psi^*/\theta = \psi$. Tiếp theo, $\varphi \subseteq (\varphi/\theta)^*$ là hiển nhiên. Cho $(a/\theta, b/\theta) \in \varphi/\theta$, tức là $a \mathrel{\theta} a' \mathrel{\varphi} b' \mathrel{\theta} b$ với ít nhất một $(a', b') \in \varphi$. Khi đó $a \mathrel{\varphi} b$, vì $\theta \subseteq \varphi$. Vậy $(\varphi/\theta)^* = \varphi$, và hai ánh xạ là các song ánh ngược của nhau. Cả hai đều bảo toàn quan hệ bao hàm, nên chúng là các đẳng cấu dàn theo @prop:ltc-order-iso.
:::

::: example ex:alc-iso-groups (Các định lý của A3 và A4)
Cho $G$ là một nhóm, $H$ là một nhóm con và $N$ là một nhóm con chuẩn tắc, với tương đẳng $\theta$ có các lớp là các lớp kề $gN$. Khi đó $H^\theta = HN$, và lớp chứa $1$ của $\theta \cap H^2$ là $H \cap N$. Vậy @eq:alc-second là đẳng cấu $H/(H \cap N) \cong HN/N$ của @thm:hom-second-isomorphism. Với các nhóm con chuẩn tắc $K \subseteq N$, @eq:alc-third là $(G/K)/(N/K) \cong G/N$. Kết hợp với @prop:alc-rings-ideals, những lập luận đó cũng cho @thm:rquo-first-isomorphism và @thm:rquo-correspondence với các vành.
:::

::: check chk:alc-isomorphism-theorems

1. Cho $h \colon \mathbb{Z} \to \mathbb{Z}/4 \times \mathbb{Z}/6$ biến $n$ thành cặp các lớp của nó. Hãy tìm $\ker h$ và số phần tử của $h(\mathbb{Z})$.
2. Những tương đẳng nào của $N_5$ chứa $\beta$? Khi đó @prop:alc-correspondence cho ta biết gì về $N_5/\beta$?
:::
