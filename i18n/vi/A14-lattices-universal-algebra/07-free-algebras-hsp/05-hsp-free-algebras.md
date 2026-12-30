---
title: "Đại số tự do của một lớp"
source: content/A14-lattices-universal-algebra/07-free-algebras-hsp/05-hsp-free-algebras.md
source_hash: "8daa25c7"
translator: agent
reviewed_by: ""
---

::: definition def:hsp-free-algebra (Đại số tự do của một lớp) {lean="none: Mathlib has FreeGroup and FreeAbelianGroup at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Cho $\mathcal{K}$ là một lớp và $X$ là một tập khác rỗng, rời với các ký hiệu của $\mathcal{L}$. Đặt
$$ \theta_{\mathcal{K}}(X) = \{ (s, t) \in T(X)^2 : \mathcal{K} \models s \approx t \} . $$
Đại số $F_{\mathcal{K}}(X) = T(X)/\theta_{\mathcal{K}}(X)$ là **đại số tự do của lớp** $\mathcal{K}$ trên $X$. Ta viết $\bar{t}$ cho lớp $t/\theta_{\mathcal{K}}(X)$, và viết $F_A(X)$ và $\theta_A(X)$ khi $\mathcal{K} = \{A\}$.
:::

Quan hệ $\theta_{\mathcal{K}}(X)$ là một tập con của $T(X)^2$ theo sơ đồ tiên đề tách, nên nó là một tập, dù $\mathcal{K}$ có thể là một lớp thực sự. Nó là giao của các hạt nhân của mọi đồng cấu $h \colon T(X) \to A$ với $A \in \mathcal{K}$. Vậy nó là một tương đẳng, và với $\mathcal{K} = \varnothing$ nó là $T(X)^2$. Theo định nghĩa, $\theta_{\mathcal{K}}(X_\omega) = \operatorname{Id} \mathcal{K}$. Theo @lem:hsp-identities-preserved, $\theta_{\mathsf{V}(\mathcal{K})}(X) = \theta_{\mathcal{K}}(X)$, nên $F_{\mathsf{V}(\mathcal{K})}(X) = F_{\mathcal{K}}(X)$.

::: theorem thm:hsp-free-universal (Đại số tự do của một lớp) {lean="none: Mathlib has FreeGroup.lift for groups at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Cho $\mathcal{K}$ là một lớp và $X$ là một tập khác rỗng như trên.

1. $F_{\mathcal{K}}(X) \in \mathsf{SP}(\mathcal{K})$.
2. Cho $A \in \mathsf{V}(\mathcal{K})$ và cho $f \colon X \to A$ là một ánh xạ. Chỉ có đúng một đồng cấu $g \colon F_{\mathcal{K}}(X) \to A$ có $g(\bar{x}) = f(x)$ với mọi $x \in X$.
3. Nếu ít nhất một thành viên của $\mathcal{K}$ có ít nhất hai phần tử, thì ánh xạ $x \mapsto \bar{x}$ là đơn ánh trên $X$.
:::

::: proof
(1) Cho $N = T(X)^2 \setminus \theta_{\mathcal{K}}(X)$. Với mỗi $p = (s, t) \in N$, có $A \in \mathcal{K}$ và một đồng cấu $h \colon T(X) \to A$ với $h(s) \ne h(t)$. Như trong @rem:hsp-witnesses, chọn một cặp $(A_p, h_p)$ như vậy cho mỗi $p$. Theo @prop:alc-product-universal, có một đồng cấu $h \colon T(X) \to \prod_{p \in N} A_p$ có hạt nhân $\bigcap_{p \in N} \ker h_p$. Giao này chứa $\theta_{\mathcal{K}}(X)$, theo định nghĩa của $\theta_{\mathcal{K}}(X)$. Nó không chứa $p \in N$ nào, vì $h_p$ tách hai hạng thức của $p$. Vậy $\ker h = \theta_{\mathcal{K}}(X)$, và theo @thm:alc-isomorphism (1), $F_{\mathcal{K}}(X)$ đẳng cấu với đại số con $h(T(X))$ của tích. Khi $N = \varnothing$, tích có một phần tử.

(2) Cho $k \colon T(X) \to A$ là đồng cấu mở rộng $f$ (@lem:hsp-term-universal). Nếu $(s, t) \in \theta_{\mathcal{K}}(X)$, thì $A \models s \approx t$ theo @lem:hsp-identities-preserved, nên $k(s) = k(t)$. Do đó $\theta_{\mathcal{K}}(X) \subseteq \ker k$. Theo @lem:alc-factor-through, có một đồng cấu $g$ với $g \circ \nu = k$, trong đó $\nu$ là ánh xạ tự nhiên. Khi đó $g(\bar{x}) = k(x) = f(x)$. Nếu $g'$ là một đồng cấu khác như vậy, thì $g \circ \nu$ và $g' \circ \nu$ trùng nhau trên $X$. Vậy chúng bằng nhau theo @lem:hsp-term-universal, và $g = g'$ vì $\nu$ là toàn ánh.

(3) Cho $x \ne y$ trong $X$, và cho $A \in \mathcal{K}$ có các phần tử $a \ne b$. Cho $h \colon T(X) \to A$ là đồng cấu có $h(x) = a$ và $h(z) = b$ với mọi $z \ne x$. Khi đó $h(x) \ne h(y)$, nên $(x, y) \notin \theta_{\mathcal{K}}(X)$.
:::

Nếu mỗi thành viên của $\mathcal{K}$ có một phần tử, thì $F_{\mathcal{K}}(X)$ cũng vậy, và các phần tử $\bar{x}$ trùng nhau. Phần (2) là lý do của tên gọi: $F_{\mathcal{K}}(X)$ là tự do trên $X$ đối với lớp $\mathsf{V}(\mathcal{K})$, qua ánh xạ $x \mapsto \bar{x}$. @fig:hsp-free cho thấy tính chất phổ dụng này.

::: figure fig:hsp-free {fig=a14-hsp-free width=0.6}
Tính chất phổ dụng của @thm:hsp-free-universal. Ánh xạ $f$ mở rộng thành $k$ trên đại số hạng thức. Vì $A$ thỏa mãn các đồng nhất thức của $\mathcal{K}$, ánh xạ $k$ phân tích qua ánh xạ tự nhiên $\nu$ vào $F_{\mathcal{K}}(X)$.
:::

::: proposition prop:hsp-free-identities (Đại số tự do thỏa mãn các đồng nhất thức) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Cho $\mathcal{K}$ là một lớp, $X$ là một tập khác rỗng như trên, và $s, t \in T(X)$. Các điều sau là tương đương:

(a) $\mathcal{K} \models s \approx t$;

(b) $\bar{s} = \bar{t}$ trong $F_{\mathcal{K}}(X)$;

(c) $F_{\mathcal{K}}(X) \models s \approx t$.

Nếu $X$ là vô hạn, thì $\operatorname{Id} F_{\mathcal{K}}(X) = \operatorname{Id} \mathcal{K}$.
:::

::: proof
(a) và (b) tương đương theo định nghĩa của $\theta_{\mathcal{K}}(X)$. (a) kéo theo (c) theo @thm:hsp-free-universal (1) và @lem:hsp-identities-preserved. (c) kéo theo (b): áp dụng ánh xạ tự nhiên $\nu \colon T(X) \to F_{\mathcal{K}}(X)$, là một đồng cấu.

Cho $X$ là vô hạn. Theo @thm:hsp-free-universal (1) và @lem:hsp-identities-preserved, $\operatorname{Id} \mathcal{K} \subseteq \operatorname{Id} F_{\mathcal{K}}(X)$. Cho $F_{\mathcal{K}}(X) \models s \approx t$ với $s, t \in T(X_n)$. Chọn một đơn ánh $\rho \colon X_n \to X$, bằng hữu hạn lần chọn. Theo @lem:hsp-renaming, $F_{\mathcal{K}}(X) \models \bar\rho(s) \approx \bar\rho(t)$. Vậy $\mathcal{K} \models \bar\rho(s) \approx \bar\rho(t)$ theo (c) và (a), và $\mathcal{K} \models s \approx t$, lại theo @lem:hsp-renaming.
:::

::: example ex:hsp-free-groups (Nhóm tự do)
Cho $\mathrm{Grp} = \operatorname{Mod} \Sigma_{\mathrm{Grp}}$ là đa tạp các nhóm. Khi đó $F_{\mathrm{Grp}}(X)$ đẳng cấu với nhóm tự do trên $X$ của @def:pres-free-group. Thật vậy, $F_{\mathrm{Grp}}(X)$ là một nhóm theo @thm:hsp-free-universal (1). Phần (2) cho một đồng cấu $g$ từ $F_{\mathrm{Grp}}(X)$ vào nhóm tự do với $g(\bar{x}) = x$. @thm:pres-universal cho một đồng cấu $\varphi$ theo chiều ngược lại với $\varphi(x) = \bar{x}$. Hợp $g \circ \varphi$ giữ cố định mỗi $x$, nên nó là ánh xạ đồng nhất theo tính duy nhất trong @thm:pres-universal. Hợp $\varphi \circ g$ giữ cố định mỗi $\bar{x}$, nên nó là ánh xạ đồng nhất theo tính duy nhất trong phần (2).

Khẳng định cuối của @prop:hsp-free-identities cần một $X$ vô hạn. Các từ rút gọn trên một chữ $x$ là các lũy thừa $x^n$ với $n \in \mathbb{Z}$, nên nhóm tự do trên $\{x\}$ là abel. Theo đẳng cấu ở trên, $F_{\mathrm{Grp}}(\{x\})$ cũng là abel, nên nó thỏa mãn $xy \approx yx$. Các hoán vị $(1\,2)$ và $(2\,3)$ của $\{1, 2, 3\}$ không giao hoán với nhau, nên $\mathrm{Grp}$ không thỏa mãn $xy \approx yx$.
:::

::: check chk:hsp-free-algebras

1. Cho $\mathcal{K} = \{\mathbb{Z}/2\}$, xem như một nhóm, và $X = \{x\}$. $F_{\mathcal{K}}(X)$ có bao nhiêu phần tử?
2. Cho $\mathcal{K} = \{\mathbf{2}\}$, xem như một dàn, và $X = \{x, y\}$. Liệt kê các phần tử của $F_{\mathcal{K}}(X)$.
:::
