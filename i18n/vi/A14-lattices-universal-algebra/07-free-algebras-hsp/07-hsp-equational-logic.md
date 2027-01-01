---
title: "Logic đẳng thức"
source: content/A14-lattices-universal-algebra/07-free-algebras-hsp/07-hsp-equational-logic.md
source_hash: "896d7295"
translator: agent
reviewed_by: ""
---

Trong mục này, $X$ là một tập khác rỗng, rời với các ký hiệu của $\mathcal{L}$, và $\Sigma \subseteq T(X)^2$. Một tự đồng cấu $\sigma$ của $T(X)$ được xác định bởi các hạng thức $\sigma(x)$ (@lem:hsp-term-universal). Vậy $\sigma(t)$ là kết quả của việc đặt $\sigma(x)$ vào chỗ của mỗi biến $x$ của $t$.

::: definition def:hsp-derivation (Phép suy dẫn) {lean="none: this book found no equational logic in Mathlib at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Một *phép suy dẫn* từ $\Sigma$ là một danh sách hữu hạn các đồng nhất thức trên $X$. Mỗi đồng nhất thức trong danh sách thuộc $\Sigma$, hoặc được suy ra từ các đồng nhất thức đứng trước bằng một trong năm quy tắc:

1. tính phản xạ: $t \approx t$, với mỗi hạng thức $t$;
2. tính đối xứng: từ $s \approx t$, suy ra $t \approx s$;
3. tính bắc cầu: từ $r \approx s$ và $s \approx t$, suy ra $r \approx t$;
4. phép thay thế: từ $s \approx t$, suy ra $F(u_1, \dots, u_{i - 1}, s, u_{i + 1}, \dots, u_n) \approx F(u_1, \dots, u_{i - 1}, t, u_{i + 1}, \dots, u_n)$, với mỗi ký hiệu $n$-ngôi $F$, mỗi $i \leq n$ và mọi hạng thức $u_j$;
5. phép thế: từ $s \approx t$, suy ra $\sigma(s) \approx \sigma(t)$, với mỗi tự đồng cấu $\sigma$ của $T(X)$.

Ta viết $\Sigma \vdash s \approx t$ khi có một phép suy dẫn từ $\Sigma$ kết thúc bằng $s \approx t$, và viết $\theta^{\vdash}_\Sigma(X)$ cho tập các cặp như vậy.
:::

Burris và Sankappanavar phát biểu phép thay thế cho một lần xuất hiện của một hạng thức con ở độ sâu bất kỳ [@burrissankappanavar1981, Chapter II, Definitions 14.13 to 14.16, pp. 93-94]. Dùng quy tắc 4 nhiều lần, ta được quy tắc của họ.

::: definition def:hsp-fully-invariant (Tương đẳng bất biến hoàn toàn) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Một tương đẳng $\theta$ của một đại số $A$ là **bất biến hoàn toàn** khi $a \mathrel{\theta} b$ kéo theo $\sigma(a) \mathrel{\theta} \sigma(b)$ với mỗi tự đồng cấu $\sigma$ của $A$.
:::

::: lemma lem:hsp-derivable (Các đồng nhất thức suy dẫn được) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
$\theta^{\vdash}_\Sigma(X)$ là tương đẳng bất biến hoàn toàn nhỏ nhất của $T(X)$ chứa $\Sigma$.
:::

::: proof
Hai phép suy dẫn, viết nối tiếp nhau, tạo thành một phép suy dẫn. Vậy các quy tắc 1 đến 3 làm cho $\theta^{\vdash}_\Sigma(X)$ là một quan hệ tương đương. Quy tắc 4 nói rằng các phép tịnh tiến cơ bản tôn trọng quan hệ đó, nên nó là một tương đẳng theo @lem:alc-one-place. Quy tắc 5 làm cho nó bất biến hoàn toàn. Cho $\psi$ là một tương đẳng bất biến hoàn toàn chứa $\Sigma$. Bằng quy nạp dọc theo một phép suy dẫn, mỗi dòng của nó thuộc $\psi$, vì $\psi$ có năm tính chất đóng đó. Vậy $\theta^{\vdash}_\Sigma(X) \subseteq \psi$.
:::

::: theorem thm:hsp-completeness (Định lý đầy đủ của Birkhoff) {lean="none: this book found no equational logic in Mathlib at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Với mọi $s, t \in T(X)$, $\Sigma \vdash s \approx t$ khi và chỉ khi $\operatorname{Mod} \Sigma \models s \approx t$. Nói cách khác, $\theta^{\vdash}_\Sigma(X) = \theta_{\operatorname{Mod} \Sigma}(X)$.
:::

Đây là **tính đầy đủ của logic đẳng thức**.

::: proof
Trước hết, $\theta_{\mathcal{K}}(X)$ là một tương đẳng bất biến hoàn toàn với mỗi lớp $\mathcal{K}$. Cho $(s, t) \in \theta_{\mathcal{K}}(X)$ và cho $\sigma$ là một tự đồng cấu. Với $A \in \mathcal{K}$ và một đồng cấu $h \colon T(X) \to A$, ánh xạ $h \circ \sigma$ là một đồng cấu, nên $h(\sigma(s)) = h(\sigma(t))$. Vậy $(\sigma(s), \sigma(t)) \in \theta_{\mathcal{K}}(X)$. Với $\mathcal{K} = \operatorname{Mod} \Sigma$, tương đẳng này chứa $\Sigma$, nên $\theta^{\vdash}_\Sigma(X) \subseteq \theta_{\operatorname{Mod} \Sigma}(X)$ theo @lem:hsp-derivable.

Ngược lại, cho $B = T(X)/\theta^{\vdash}_\Sigma(X)$ với ánh xạ tự nhiên $\nu$. Ta chứng tỏ $B \in \operatorname{Mod} \Sigma$. Cho $(u, v) \in \Sigma$ và cho $h \colon T(X) \to B$ là một đồng cấu. Cho $Z$ là tập hữu hạn các biến của $u$ và $v$. Với mỗi $z \in Z$, chọn một hạng thức $\sigma(z)$ có $\nu(\sigma(z)) = h(z)$, và đặt $\sigma(x) = x$ với $x \notin Z$. Khi đó $\nu \circ \sigma$ và $h$ trùng nhau trên $Z$, nên bằng quy nạp theo hạng thức, chúng trùng nhau tại $u$ và $v$, kể cả khi $Z = \varnothing$. Quy tắc 5 cho $(\sigma(u), \sigma(v)) \in \theta^{\vdash}_\Sigma(X)$, nên $h(u) = \nu(\sigma(u)) = \nu(\sigma(v)) = h(v)$. Bây giờ cho $\operatorname{Mod} \Sigma \models s \approx t$. Khi đó $B \models s \approx t$, và $\nu$ là một đồng cấu, nên $\nu(s) = \nu(t)$. Nói cách khác, $(s, t) \in \theta^{\vdash}_\Sigma(X)$.
:::

F2 chứng minh tính đầy đủ của logic bậc nhất (@thm:henk-completeness) bằng một mô hình xây dựng từ các hạng thức (@def:henk-term-model). Ở đây đại số $B$ là một mô hình như vậy. Chứng minh ở trên không dùng định lý nào của Chương 7 của F2, và không dùng phép chọn nào ngoài hữu hạn lần chọn. F2 chỉ cần hai quy tắc cho đẳng thức, $t = t$ và quy tắc cho phép thay các thứ bằng nhau cho nhau trong một công thức (@def:fnd-equality-rules), và suy ra tính đối xứng và tính bắc cầu từ hai quy tắc đó. Logic đẳng thức không có công thức nào ngoài các đồng nhất thức, nên nó tự liệt kê các quy tắc 2 đến 4, và quy tắc 5 làm công việc của các quy tắc cho $\forall$.

::: example ex:hsp-group-derivation (Một phép suy dẫn trong lý thuyết nhóm)
Ta suy dẫn $(x^{-1})^{-1} \approx x$ từ $\Sigma_{\mathrm{Grp}}$ của @ex:hsp-identities. Viết $w = (x^{-1})^{-1}$.

1. $x1 \approx x$, thuộc $\Sigma_{\mathrm{Grp}}$; khi đó $w1 \approx w$ theo phép thế, và $w \approx w1$ theo tính đối xứng.
2. $x^{-1}x \approx 1$, thuộc $\Sigma_{\mathrm{Grp}}$; khi đó $1 \approx x^{-1}x$ theo tính đối xứng, và $w1 \approx w(x^{-1}x)$ theo phép thay thế.
3. $(xy)z \approx x(yz)$, thuộc $\Sigma_{\mathrm{Grp}}$; khi đó $(wx^{-1})x \approx w(x^{-1}x)$ theo phép thế, và $w(x^{-1}x) \approx (wx^{-1})x$ theo tính đối xứng.
4. Từ $x^{-1}x \approx 1$, phép thế $x^{-1}$ vào chỗ $x$ cho $wx^{-1} \approx 1$, và phép thay thế cho $(wx^{-1})x \approx 1x$.
5. $1x \approx x$, thuộc $\Sigma_{\mathrm{Grp}}$.

Bốn lần dùng tính bắc cầu nối thành dãy $w \approx w1 \approx w(x^{-1}x) \approx (wx^{-1})x \approx 1x \approx x$. Vậy $\Sigma_{\mathrm{Grp}} \vdash w \approx x$, với $16$ dòng.
:::

@fig:hsp-derivation vẽ phép suy dẫn này thành một dãy các đồng nhất thức.

::: figure fig:hsp-derivation {fig=a14-hsp-derivation width=0.9}
Phép suy dẫn của @ex:hsp-group-derivation dưới dạng một dãy. Trên mỗi mắt xích là tên quy tắc cho mắt xích đó, và hàng dưới cùng nêu tên các tiên đề mà các mắt xích dùng.
:::

::: proposition prop:hsp-theories (Lý thuyết và đa tạp) {lean="none: this book found no varieties of algebras in Mathlib at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
1. Một tập $\Sigma \subseteq T(X_\omega)^2$ là một lý thuyết đẳng thức khi và chỉ khi nó là một tương đẳng bất biến hoàn toàn của $T(X_\omega)$.
2. Các tương đẳng bất biến hoàn toàn của $T(X_\omega)$ lập thành một hệ tập đóng trên $T(X_\omega)^2$, nên chúng lập thành một dàn đầy đủ với quan hệ bao hàm.
3. Các ánh xạ $\mathcal{V} \mapsto \operatorname{Id} \mathcal{V}$ và $\Sigma \mapsto \operatorname{Mod} \Sigma$ là hai song ánh ngược nhau giữa các đa tạp và các tương đẳng bất biến hoàn toàn của $T(X_\omega)$, và cả hai đều đảo ngược quan hệ bao hàm.
:::

::: proof
(1) Đoạn đầu của chứng minh vừa rồi chứng tỏ $\operatorname{Id} \mathcal{K} = \theta_{\mathcal{K}}(X_\omega)$ là một tương đẳng bất biến hoàn toàn. Ngược lại, nếu $\Sigma$ là một tương đẳng như vậy, thì $\Sigma = \theta^{\vdash}_\Sigma(X_\omega)$ theo @lem:hsp-derivable, và $\theta^{\vdash}_\Sigma(X_\omega) = \operatorname{Id} \operatorname{Mod} \Sigma$ theo @thm:hsp-completeness.

(2) Một giao của các tương đẳng bất biến hoàn toàn là một tương đẳng bất biến hoàn toàn, và $T(X_\omega)^2$ cũng vậy. Áp dụng @thm:ltc-closure-correspondence (2) và (4).

(3) Với một đa tạp $\mathcal{V}$, $\operatorname{Mod} \operatorname{Id} \mathcal{V} = \mathcal{V}$ theo @thm:hsp-birkhoff. Với một tương đẳng bất biến hoàn toàn $\Sigma$, $\operatorname{Id} \operatorname{Mod} \Sigma = \Sigma$ theo chứng minh của (1). Cả hai ánh xạ đều đảo ngược quan hệ bao hàm theo @prop:hsp-galois (2).
:::

Vậy các đa tạp của $\mathcal{L}$, sắp thứ tự bởi quan hệ bao hàm, có tính chất như một dàn đầy đủ, đối ngẫu với dàn của (2). Giao của một họ các đa tạp là phần chung của chúng, và phần chung này đóng với $\mathsf{H}$, $\mathsf{S}$ và $\mathsf{P}$. Hội của họ đó là đa tạp sinh bởi hợp của chúng, tức là đa tạp nhỏ nhất chứa mỗi thành viên, theo @thm:hsp-tarski.

::: check chk:hsp-equational-logic

1. Suy dẫn $(xx)y \approx y(xx)$ từ $\{xy \approx yx\}$ trong ngôn ngữ có một ký hiệu hai ngôi.
2. $\theta^{\vdash}_\varnothing(X)$ là gì? Những đồng nhất thức nào đúng trong mọi đại số của $\mathcal{L}$?
:::
