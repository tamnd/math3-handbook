---
title: "Chân lý và phân cấp"
source: content/F5-computability/10-arithmetical-hierarchy/07-ahier-truth.md
source_hash: "ad8b921e"
translator: agent
reviewed_by: ""
---

F2 đã chứng minh rằng tập $\mathrm{Tr}$ gồm mã của các câu đúng không định nghĩa được trong $\mathfrak{N}$ (@thm:inc-tarski). Phân cấp cho một chứng minh thứ hai.

Cho $n \ge 1$. Một câu $\Sigma_n$ là một câu có $n$ khối lượng từ không bị chặn luân phiên nhau, khối đầu là $\exists$, đứng trước một công thức bị chặn. Đặt
$$ \mathrm{Tr}_{\Sigma_n} = \{ \ulcorner \sigma \urcorner : \sigma \text{ is a } \Sigma_n \text{ sentence and } \mathfrak{N} \models \sigma \} $$
với phép đánh số Gödel của @def:inc-godel-number.

::: proposition prop:ahier-truth (Chân lý theo từng mức) {lean="none: phát biểu dùng một cách đánh số các câu của số học, mà Mathlib không có"}
1. Với mọi $n \ge 1$, $\mathrm{Tr}_{\Sigma_n}$ là $\Sigma_n$-đầy đủ.
2. Một tập là tập số học khi và chỉ khi nó định nghĩa được trong $\mathfrak{N}$ (@def:dfn-definable).
3. $\mathrm{Tr}$ không phải là tập số học.
:::

::: proof
1. Việc $x$ có là mã của một câu $\Sigma_n$ hay không là quyết định được. Cho $\mathrm{Sat}(\sigma, a_1, \dots, a_n)$ nói rằng phần bị chặn của $\sigma$ đúng khi các biến của khối $i$ nhận các phần tử của dãy được mã hóa bởi $a_i$ (@thm:rgm-sequence-coding). Nó quyết định được theo @alg:pa-delta-zero, và
$$ x \in \mathrm{Tr}_{\Sigma_n} \iff x \text{ codes a } \Sigma_n \text{ sentence } \sigma \wedge \exists a_1 \, \forall a_2 \cdots \mathsf{Q} a_n \, \mathrm{Sat}(\sigma, a_1, \dots, a_n), $$
là $\Sigma_n$ theo @thm:ahier-closure. Bây giờ cho $B$ là $\Sigma_n$, được định nghĩa bởi một công thức $\beta(x)$ như trong phần 2 của @prop:ahier-contraction. Khi đó $x \in B \iff \ulcorner \beta(\bar{x}) \urcorner \in \mathrm{Tr}_{\Sigma_n}$, và $x \mapsto \ulcorner \beta(\bar{x}) \urcorner$ tính được.
2. Theo phần 2 của @prop:ahier-contraction, một tập $\Sigma_n$ định nghĩa được. Ngược lại, một công thức định nghĩa tương đương logic với một công thức dạng tiền tố (@thm:fol-prenex) có phần thân không có lượng từ và có $m$ khối với một $m$ nào đó. Theo phần 2 của @prop:ahier-contraction, nó định nghĩa một tập $\Sigma_m$ hoặc $\Pi_m$, do đó một tập $\Sigma_{m + 1}$.
3. Theo phần 2, đây chính là @thm:inc-tarski. Một chứng minh không dùng bổ đề đường chéo: giả sử $\mathrm{Tr}$ là $\Sigma_n$. Ánh xạ gửi mã của một câu $\Sigma_{n + 1}$ vào chính nó và gửi mọi số khác vào $\ulcorner 0 = S(0) \urcorner$ quy dẫn $\mathrm{Tr}_{\Sigma_{n + 1}}$ về $\mathrm{Tr}$. Vậy $\mathrm{Tr}_{\Sigma_{n + 1}}$ là $\Sigma_n$ theo @thm:ahier-closure. Theo phần 1, $\emptyset^{(n + 1)}$ cũng vậy, và khi đó nó là $\Pi_{n + 1}$, trái với @thm:ahier-proper.
:::

@fig:ahier-truth phân loại một số câu đúng.

::: figure fig:ahier-truth {fig=f5-ahier-truth width=1.0}
Các câu đúng được xếp theo mức bởi @alg:ahier-classify. Mỗi $\mathrm{Tr}_{\Sigma_n}$ là một tập số học. Tập $\mathrm{Tr}$ gặp mọi mức và không nằm trong mức nào.
:::

## Lý thuyết và các mức

Mọi lý thuyết $T \supseteq \mathsf{Q}$ đều chứng minh các câu $\Sigma_1$ đúng (@thm:ginc-sigma-one-complete); các lý thuyết khác nhau ở các câu $\Pi_1$ và $\Pi_2$. $\mathsf{PA}$ chứng minh câu $\Pi_1$ đúng $\forall x \, (\bar{0} + x = x)$, còn $\mathsf{Q}$ thì không (@exr:ginc-pi-one). Tính toàn phần của hàm Ackermann (@def:prec-ackermann) tương đương với một câu $\Pi_2$ đúng, qua một công thức $\Sigma_1$ cho đồ thị của nó (@thm:ginc-ce-sigma-one). Với một công thức tự nhiên như vậy, $\mathsf{PA}$ chứng minh nó bằng một phép quy nạp lồng nhau.

::: check chk:ahier-truth
1. $\mathrm{Tr}_{\Sigma_1}$ có là c.e. không? Phần bù của nó có là c.e. không?
2. Vì sao ánh xạ $x \mapsto \ulcorner \beta(\bar{x}) \urcorner$ trong chứng minh là đơn ánh?
3. $\{ \ulcorner \sigma \urcorner : \sigma \text{ a true } \Pi_2 \text{ sentence} \}$ có phải là tập số học không?
:::
