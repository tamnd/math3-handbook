---
title: "Đồng nhất thức"
source: content/A14-lattices-universal-algebra/07-free-algebras-hsp/04-hsp-identities.md
source_hash: "cddb0b1d"
translator: agent
reviewed_by: ""
---

::: definition def:hsp-identity (Đồng nhất thức) {lean="none: Mathlib has FirstOrder.Language.Theory.Model at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Một **đồng nhất thức** trên $X$ là một cặp $(s, t)$ các hạng thức trong $T(X)$, viết là $s \approx t$. Một đại số $A$ *thỏa mãn* nó, viết là $A \models s \approx t$, khi $h(s) = h(t)$ với mọi đồng cấu $h \colon T(X) \to A$. Một lớp thỏa mãn $s \approx t$ khi mỗi thành viên của lớp thỏa mãn nó.
:::

Theo @lem:hsp-term-universal, với $s, t \in T(X_n)$, điều kiện này nói rằng $s^A = t^A$. Bổ đề tiếp theo cho phép ta chuyển các đồng nhất thức giữa các tập biến.

::: lemma lem:hsp-renaming (Đổi tên biến) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Cho $\rho \colon Z \to X$ là đơn ánh, cho $\bar\rho \colon T(Z) \to T(X)$ là đồng cấu mở rộng nó, và cho $s, t \in T(Z)$. Khi đó $A \models s \approx t$ khi và chỉ khi $A \models \bar\rho(s) \approx \bar\rho(t)$.
:::

::: proof
Giả sử $A \models s \approx t$, và cho $h \colon T(X) \to A$ là một đồng cấu. Khi đó $h \circ \bar\rho$ là một đồng cấu trên $T(Z)$, nên $h(\bar\rho(s)) = h(\bar\rho(t))$. Ngược lại, cho $g \colon T(Z) \to A$ là một đồng cấu. Cố định $a \in A$. Đặt $f(\rho(z)) = g(z)$ với $z \in Z$ và $f(x) = a$ với $x \notin \rho(Z)$, và cho $h$ mở rộng $f$. Khi đó $h \circ \bar\rho$ trùng với $g$ trên $Z$, nên $g(s) = h(\bar\rho(s)) = h(\bar\rho(t)) = g(t)$.
:::

Mỗi cặp hạng thức trên $X$ nằm trong $T(Z)$ với ít nhất một $Z \subseteq X$ hữu hạn khác rỗng. Áp dụng bổ đề cho phép bao hàm của $Z$ và cho một đơn ánh từ $Z$ vào $X_\omega$, ta thấy mỗi đồng nhất thức tương đương với một đồng nhất thức trên $X_\omega$. Vì vậy ta gom các đồng nhất thức trên $X_\omega$. Với một lớp $\mathcal{K}$, và một tập $\Sigma \subseteq T(X)^2$ các đồng nhất thức trên một tập biến $X$ bất kỳ, đặt
$$ \operatorname{Id} \mathcal{K} = \{ (s, t) \in T(X_\omega)^2 : \mathcal{K} \models s \approx t \}, \qquad \operatorname{Mod} \Sigma = \{ A : A \models s \approx t \text{ với mọi } (s, t) \in \Sigma \} . $$

::: definition def:hsp-equational-theory (Lý thuyết đẳng thức) {lean="none: Mathlib has FirstOrder.Language.Theory.Model at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Một tập các đồng nhất thức có dạng $\operatorname{Id} \mathcal{K}$ là một **lý thuyết đẳng thức**. Một lớp có dạng $\operatorname{Mod} \Sigma$ là một *lớp đẳng thức*.
:::

::: example ex:hsp-identities (Nhóm, dàn và bình phương của một phần tử)
Trong ngôn ngữ $(\cdot, {}^{-1}, 1)$, cho $\Sigma_{\mathrm{Grp}}$ là tập các đồng nhất thức
$$ (xy)z \approx x(yz), \quad x1 \approx x, \quad 1x \approx x, \quad xx^{-1} \approx 1, \quad x^{-1}x \approx 1 . $$
Khi đó $\operatorname{Mod} \Sigma_{\mathrm{Grp}}$ là lớp các nhóm. Trong ngôn ngữ $(\wedge, \vee)$, cho $\Sigma_{\mathrm{Lat}}$ là các luật @eq:ltc-laws. Theo @thm:ltc-two-definitions, $\operatorname{Mod} \Sigma_{\mathrm{Lat}}$ là lớp các dàn. Các tiên đề vành của @def:rng-ring là các đồng nhất thức trong ngôn ngữ $(+, \cdot, -, 0, 1)$.

Thêm $xx \approx 1$ vào $\Sigma_{\mathrm{Grp}}$. Trong một mô hình $G$, mỗi phần tử là nghịch đảo của chính nó. Vậy với $a, b \in G$, ta có $ab = (ab)^{-1} = b^{-1}a^{-1} = ba$, và $G \models xy \approx yx$. Nhóm $\mathbb{Z}/3$, viết theo lối cộng, không thỏa mãn $xx \approx 1$, ở đó đồng nhất thức này đọc là $x + x \approx 0$, vì $1 + 1 = 2 \ne 0$.
:::

::: lemma lem:hsp-identities-preserved (Đồng nhất thức được bảo toàn qua H, S và P) {lean="none: Mathlib has FirstOrder.Language.Theory.Model at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Các lớp $\mathsf{H}(\mathcal{K})$, $\mathsf{S}(\mathcal{K})$ và $\mathsf{P}(\mathcal{K})$ thỏa mãn mọi đồng nhất thức mà $\mathcal{K}$ thỏa mãn. Do đó $\operatorname{Id} \mathcal{K} = \operatorname{Id} \mathsf{V}(\mathcal{K})$, và $\operatorname{Mod} \Sigma$ là một đa tạp với mỗi $\Sigma$.
:::

::: proof
Cho $\mathcal{K} \models s \approx t$ với $s, t \in T(X)$. Cho $s, t \in T(Z)$ với $Z \subseteq X$ hữu hạn và khác rỗng. Cố định $z_0 \in Z$.

Cho $g \colon A \to B$ là toàn ánh với $A \in \mathcal{K}$, và $h \colon T(X) \to B$ là một đồng cấu. Với mỗi $z \in Z$, chọn $a_z$ có $g(a_z) = h(z)$, và đây chỉ là hữu hạn lần chọn. Đặt $a_x = a_{z_0}$ với $x \notin Z$. Cho $k$ mở rộng $x \mapsto a_x$. Khi đó $g \circ k$ và $h$ trùng nhau trên $Z$, nên chúng trùng nhau trên đại số con $T(Z)$ mà $Z$ sinh ra. Vậy $h(s) = g(k(s)) = g(k(t)) = h(t)$.

Cho $e \colon B \to A$ là một phép nhúng với $A \in \mathcal{K}$. Với mỗi đồng cấu $h \colon T(X) \to B$, ánh xạ $e \circ h$ là một đồng cấu vào $A$. Vậy $e(h(s)) = e(h(t))$, và $h(s) = h(t)$ vì $e$ là đơn ánh.

Cho $\varphi \colon B \to \prod_{i \in I} A_i$ là một đẳng cấu, trong đó mỗi $A_i \in \mathcal{K}$. Với mỗi $h$ và $i$, ánh xạ $\pi_i \circ \varphi \circ h$ là một đồng cấu vào $A_i$, nên $\pi_i(\varphi(h(s))) = \pi_i(\varphi(h(t)))$. Vậy $\varphi(h(s)) = \varphi(h(t))$, và $h(s) = h(t)$.

Vậy $\operatorname{Id} \mathcal{K} \subseteq \operatorname{Id} \mathsf{HSP}(\mathcal{K})$. Bao hàm kia đúng vì $\mathcal{K} \subseteq \mathsf{HSP}(\mathcal{K})$. Một lớp $\operatorname{Mod} \Sigma$ thỏa mãn $\Sigma$, nên ba toán tử giữ lớp đó không đổi.
:::

Hữu hạn lần chọn trong chứng minh không cần tiên đề chọn. Tiếp theo, $\models$ là một quan hệ giữa các đại số và các đồng nhất thức. Nó cho một phép đối cực theo nghĩa của @def:ltc-polarity, chỉ khác ở chỗ một phía là một lớp. Vì vậy ta chứng minh trực tiếp các phần của @thm:ltc-polarity mà ta cần.

::: proposition prop:hsp-galois (Lớp và đồng nhất thức) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Với các lớp $\mathcal{K}, \mathcal{K}'$ và các tập $\Sigma, \Sigma' \subseteq T(X_\omega)^2$:

1. $\mathcal{K} \subseteq \operatorname{Mod} \Sigma$ khi và chỉ khi $\Sigma \subseteq \operatorname{Id} \mathcal{K}$;
2. nếu $\mathcal{K} \subseteq \mathcal{K}'$, thì $\operatorname{Id} \mathcal{K}' \subseteq \operatorname{Id} \mathcal{K}$; nếu $\Sigma \subseteq \Sigma'$, thì $\operatorname{Mod} \Sigma' \subseteq \operatorname{Mod} \Sigma$;
3. $\mathcal{K} \subseteq \operatorname{Mod} \operatorname{Id} \mathcal{K}$ và $\Sigma \subseteq \operatorname{Id} \operatorname{Mod} \Sigma$;
4. $\operatorname{Id} \operatorname{Mod} \operatorname{Id} \mathcal{K} = \operatorname{Id} \mathcal{K}$ và $\operatorname{Mod} \operatorname{Id} \operatorname{Mod} \Sigma = \operatorname{Mod} \Sigma$;
5. một tập $\Sigma$ là một lý thuyết đẳng thức khi và chỉ khi $\operatorname{Id} \operatorname{Mod} \Sigma = \Sigma$, và một lớp $\mathcal{K}$ là một lớp đẳng thức khi và chỉ khi $\operatorname{Mod} \operatorname{Id} \mathcal{K} = \mathcal{K}$.
:::

::: proof
Cả hai vế của (1) đều nói rằng mỗi $A \in \mathcal{K}$ thỏa mãn mỗi đồng nhất thức trong $\Sigma$. Phần (2) suy ra từ các định nghĩa. Phần (3) là (1) với $\Sigma = \operatorname{Id} \mathcal{K}$, và (1) với $\mathcal{K} = \operatorname{Mod} \Sigma$. Với (4), áp dụng (3) cho tập $\operatorname{Id} \mathcal{K}$ ta được chiều $\subseteq$, còn (3) cùng với (2) cho $\operatorname{Id} \operatorname{Mod} \operatorname{Id} \mathcal{K} \subseteq \operatorname{Id} \mathcal{K}$. Đẳng thức thứ hai có cùng chứng minh. Trong (5), nếu $\Sigma = \operatorname{Id} \mathcal{K}$ thì (4) cho $\operatorname{Id} \operatorname{Mod} \Sigma = \Sigma$. Ngược lại, $\Sigma = \operatorname{Id}(\operatorname{Mod} \Sigma)$ có dạng $\operatorname{Id} \mathcal{K}$. Chứng minh cho các lớp cũng vậy.
:::

Cho $\mathrm{Ab}$ là lớp các nhóm abel, và $\mathcal{E} = \operatorname{Mod}(\Sigma_{\mathrm{Grp}} \cup \{xx \approx 1\})$. @fig:hsp-polarity cho thấy các lớp nhóm $\mathrm{Grp}$, $\mathrm{Ab}$ và $\mathcal{E}$ và các lý thuyết đẳng thức của chúng.

::: figure fig:hsp-polarity {fig=a14-hsp-polarity width=0.8}
Ba lớp trong ngôn ngữ của nhóm và các lý thuyết đẳng thức của chúng. Ánh xạ $\operatorname{Id}$ đảo ngược quan hệ bao hàm, và $\operatorname{Mod}$ đưa mỗi lý thuyết trở về lớp của nó.
:::

::: check chk:hsp-identities

1. Nhóm $\mathbb{Z}/2$ có thỏa mãn $xx \approx 1$ không? Còn $\mathbb{Z}/4$ thì sao?
2. Dàn $\mathbf{2}$ có thỏa mãn $x \wedge (y \vee z) \approx (x \wedge y) \vee (x \wedge z)$ không? Còn $N_5$ thì sao?
:::
