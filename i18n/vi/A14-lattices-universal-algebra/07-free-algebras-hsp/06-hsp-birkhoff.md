---
title: "Định lý của Birkhoff"
source: content/A14-lattices-universal-algebra/07-free-algebras-hsp/06-hsp-birkhoff.md
source_hash: "6540f250"
translator: agent
reviewed_by: ""
---

Định lý tiếp theo là **định lý HSP của Birkhoff**. Phần 2 trả lời câu hỏi của @sec:hsp-opening.

::: theorem thm:hsp-birkhoff (Birkhoff) {lean="none: this book found no varieties of algebras in Mathlib at commit fc4f59e577f; the tie waits for Math3/A14/Ch07HSP.lean"}
Cho $\mathcal{K}$ là một lớp đại số.

1. $\mathsf{HSP}(\mathcal{K}) = \operatorname{Mod} \operatorname{Id} \mathcal{K}$.
2. Một lớp đại số là một đa tạp khi và chỉ khi nó là $\operatorname{Mod} \Sigma$ với ít nhất một tập $\Sigma \subseteq T(X_\omega)^2$.
:::

::: proof
(1) Theo @lem:hsp-identities-preserved, $\mathsf{HSP}(\mathcal{K})$ thỏa mãn $\operatorname{Id} \mathcal{K}$. Ngược lại, cho $A \models \operatorname{Id} \mathcal{K}$. Cho $\Lambda$ là tập các ký hiệu của $\mathcal{L}$, và cho $Y = A \times \{\Lambda\}$. Nếu $y \in Y$, thì $\Lambda \in \{a, \Lambda\} \in y$ với ít nhất một $a$, nên $\operatorname{rank}(y) > \operatorname{rank}(\Lambda)$. Mỗi ký hiệu trong $\Lambda$ có hạng nhỏ hơn hạng của $\Lambda$ (@prop:cum-rank-properties), nên $Y$ rời với $\Lambda$. Cho $f \colon Y \to A$ biến $(a, \Lambda)$ thành $a$, và cho $k \colon T(Y) \to A$ mở rộng $f$. Khi đó $k$ là toàn ánh, vì $f$ là toàn ánh.

Ta chứng tỏ $\theta_{\mathcal{K}}(Y) \subseteq \ker k$. Cho $\mathcal{K} \models s \approx t$ với $s, t \in T(Y)$. Chọn một $Z \subseteq Y$ hữu hạn khác rỗng với $s, t \in T(Z)$ và một đơn ánh $\rho \colon Z \to X_\omega$. Theo @lem:hsp-renaming, dùng cho phép bao hàm từ $Z$ vào $Y$ và cho $\rho$, cặp $(\bar\rho(s), \bar\rho(t))$ thuộc $\operatorname{Id} \mathcal{K}$. Vậy $A \models \bar\rho(s) \approx \bar\rho(t)$, và lại theo @lem:hsp-renaming, $A \models s \approx t$. Do đó $k(s) = k(t)$.

Theo @lem:alc-factor-through, $k = g \circ \nu$ với một đồng cấu $g \colon F_{\mathcal{K}}(Y) \to A$, và $g$ là toàn ánh vì $k$ là toàn ánh. Theo @thm:hsp-free-universal (1), $F_{\mathcal{K}}(Y) \in \mathsf{SP}(\mathcal{K})$. Vậy $A \in \mathsf{HSP}(\mathcal{K})$.

(2) Nếu $\mathcal{V}$ là một đa tạp, thì $\mathcal{V} = \mathsf{HSP}(\mathcal{V}) = \operatorname{Mod} \operatorname{Id} \mathcal{V}$ theo (1). Mỗi lớp $\operatorname{Mod} \Sigma$ là một đa tạp theo @lem:hsp-identities-preserved.
:::

$Y$ là một tập, nên $T(Y)$ và $F_{\mathcal{K}}(Y)$ là các tập, kể cả khi $\mathcal{K}$ là một lớp thực sự. Chứng minh đi đến $A$ từ một đại số duy nhất này. Nó dùng tiên đề chọn một lần, trong @thm:hsp-free-universal (1). Chứng minh chỉ cần một tập $Y$ có một toàn ánh lên một tập sinh của $A$, và $|Y| = |A|$ luôn dùng được. @fig:hsp-proof cho thấy các ánh xạ của chứng minh.

::: figure fig:hsp-proof {fig=a14-hsp-proof width=0.85}
Chứng minh của @thm:hsp-birkhoff (1). Đại số tự do $F_{\mathcal{K}}(Y)$ là một đại số con của một tích các thành viên của $\mathcal{K}$, và $A$ là ảnh đồng cấu của nó. Ánh xạ $k$ tồn tại với mỗi đại số $A$, và nó phân tích qua $\nu$ vì $A$ thỏa mãn $\operatorname{Id} \mathcal{K}$.
:::

Vậy $\mathsf{V}(\mathcal{K}) = \mathsf{HSP}(\mathcal{K}) = \operatorname{Mod} \operatorname{Id} \mathcal{K}$. Để chứng tỏ một lớp không phải là đa tạp, chỉ cần tìm một toán tử đưa ra khỏi lớp đó.

::: example ex:hsp-not-varieties (Trường và miền nguyên)
Làm việc trong ngôn ngữ vành $(+, \cdot, -, 0, 1)$. Các trường không đóng với $\mathsf{P}$, vì $\mathbb{Q} \times \mathbb{Q}$ có $(1, 0)(0, 1) = 0$, nên $(1, 0)$ không có nghịch đảo. Các miền nguyên không đóng với $\mathsf{H}$, vì $\mathbb{Z}/4$ là một ảnh của $\mathbb{Z}$ và $2 \cdot 2 = 0$ trong đó. @exr:hsp-fields hỏi những toán tử nào khác đưa ra khỏi lớp các trường. Trong ngôn ngữ của nhóm, @exr:hsp-torsion-free chứng tỏ các nhóm không xoắn không đóng với $\mathsf{H}$.

Chúng sinh ra đa tạp nào? Cho $\mathrm{CRing}$ là đa tạp các vành giao hoán, tức là các mô hình của các tiên đề vành và $xy \approx yx$. Đa tạp này chứa mọi miền nguyên, nên
$$ \mathsf{V}(\mathbb{Q}) \subseteq \mathsf{V}(\text{các trường}) \subseteq \mathsf{V}(\text{các miền nguyên}) \subseteq \mathrm{CRing} . $$
Ta chứng tỏ $\mathrm{CRing} \subseteq \mathsf{V}(\mathbb{Q}) = \operatorname{Mod} \operatorname{Id} \mathbb{Q}$. Bằng quy nạp theo hạng thức, mỗi $t \in T(X_n)$ có một đa thức $p_t \in \mathbb{Z}[x_1, \dots, x_n]$ sao cho $t^R(a) = p_t(a)$ với mỗi vành giao hoán $R$ và mọi $a \in R^n$. Cho $\mathbb{Q} \models s \approx t$. Khi đó $p_s - p_t$ triệt tiêu trên $\mathbb{Q}^n$. Một đa thức khác không một biến có hữu hạn nghiệm, và $\mathbb{Q}$ là vô hạn. Vậy bằng quy nạp theo $n$, $p_s - p_t = 0$. Do đó mỗi vành giao hoán thỏa mãn $s \approx t$, và cả bốn lớp ở trên bằng nhau.
:::

::: check chk:hsp-birkhoff

1. Cho một tập $\Sigma$ sao cho $\operatorname{Mod} \Sigma$ là lớp các vành giao hoán.
2. Lớp các nhóm hữu hạn có phải là một đa tạp không? Nếu không, toán tử nào đưa ra khỏi lớp đó?
:::
