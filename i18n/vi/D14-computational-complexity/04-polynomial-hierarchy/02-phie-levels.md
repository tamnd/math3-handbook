---
title: "Các lượng từ có cận độ dài"
source: content/D14-computational-complexity/04-polynomial-hierarchy/02-phie-levels.md
source_hash: "2d8c4196"
translator: agent
reviewed_by: ""
---

Mức $k$ cho phép $k$ lượng từ luân phiên. Với các từ có độ dài đã biết, ta viết một bộ thành một từ: $\langle x, y_1 y_2 \cdots y_k \rangle$ là cặp gồm $x$ và từ $y_1 y_2 \cdots y_k$ (@sec:tihi-machines). Mọi từ đều là từ trên $\{0, 1\}$.

::: definition def:phie-hierarchy (Hệ phân cấp đa thức) {lean="none: Mathlib chưa có các lớp thời gian"}
Cho $k \geq 1$. Một tập $A$ thuộc $\Sigma_k^p$ nếu có một đa thức $q$ và một tập $D \in \mathrm{P}$ sao cho với mọi từ $x$
$$ x \in A \iff \exists y_1 \, \forall y_2 \, \exists y_3 \cdots \mathsf{Q} y_k \; \langle x, y_1 y_2 \cdots y_k \rangle \in D . $$ {#eq:phie-sigma}
Ở đây mỗi $y_i$ chạy qua các từ có độ dài $q(|x|)$, còn $k$ lượng từ luân phiên nhau, và $\mathsf{Q}$ là $\exists$ với $k$ lẻ và là $\forall$ với $k$ chẵn. Tập $D$ là *phần lõi*. Một tập thuộc $\Pi_k^p$ nếu tập đó có cùng dạng, nhưng các lượng từ bắt đầu bằng $\forall$. Ta đặt $\Sigma_0^p = \Pi_0^p = \mathrm{P}$. [[polynomial-hierarchy|**Hệ phân cấp đa thức**]] là lớp $\mathrm{PH} = \bigcup_{k \geq 0} \Sigma_k^p$.
:::

Theo @def:npc-verifier, $\Sigma_1^p = \mathrm{NP}$ (@exr:phie-sigma-one). Vì $\neg \exists$ là $\forall \neg$, một tập thuộc $\Pi_k^p$ khi và chỉ khi phần bù của tập đó thuộc $\Sigma_k^p$. Vậy $\Pi_1^p = \mathrm{coNP}$. Câu hỏi 4 của @sec:phie-opening thuộc $\Pi_2^p$: từ $y_1$ là mạch $D$, được chèn thêm ký hiệu cho tới một độ dài chỉ phụ thuộc vào $|x|$, và $y_2$ là đầu vào $a$.

## Các quy tắc cho lượng từ

Các độ dài có thể khác nhau nếu phần lõi tính được chúng. Vì vậy hai lượng từ cùng loại đứng liền nhau nhập thành một.

::: proposition prop:phie-rules (Các quy tắc cho lượng từ) {lean="none: Mathlib chưa có các lớp thời gian"}
Cho $k \geq 1$.

1. Cho $p$ là một đa thức, và cho $\ell_1, \dots, \ell_k$ là các hàm từ tập các từ tới tập các số với $\ell_i(x) \leq p(|x|)$, sao cho một máy Turing tính được $1^{\ell_i(x)}$ từ $x$ trong thời gian đa thức. Nếu $D \in \mathrm{P}$, và $x \in A$ tương đương với @eq:phie-sigma trong đó $y_i$ chạy qua các từ có độ dài $\ell_i(x)$, thì $A \in \Sigma_k^p$. Điều tương tự đúng cho $\Pi_k^p$.
2. Ta có $\Sigma_k^p \cup \Pi_k^p \subseteq \Sigma_{k+1}^p \cap \Pi_{k+1}^p$.
3. Cho $B \in \Pi_k^p$ và cho $p$ là một đa thức. Khi đó tập các từ $x$ thỏa mãn $\exists y \in \{0, 1\}^{p(|x|)} \; \langle x, y \rangle \in B$ thuộc $\Sigma_{k+1}^p$. Nếu $B \in \Sigma_k^p$, thì tập ấy thuộc $\Sigma_k^p$.
4. Nếu $A \leq_p B$ và $B \in \Sigma_k^p$, thì $A \in \Sigma_k^p$. Điều tương tự đúng cho $\Pi_k^p$.
:::

::: proof
1. Cho mỗi $y_i$ chạy qua các từ có độ dài $p(|x|)$. Phần lõi mới $D'$ cắt mỗi $y_i$, chỉ giữ $\ell_i(x)$ chữ cái đầu tiên, rồi hỏi $D$. Một phát biểu về $\ell$ chữ cái đầu tiên của $y$ đúng với một từ $y$ nào đó có độ dài $p(|x|)$ khi và chỉ khi phát biểu ấy đúng với một từ nào đó có độ dài $\ell$, và với “mọi” cũng như vậy. Vì thế không lượng từ nào thay đổi giá trị. Phần lõi $D'$ thuộc $\mathrm{P}$, vì nó tính $1^{\ell_i(x)}$ trong thời gian đa thức.
2. Thêm một lượng từ cho một từ mà phần lõi bỏ qua, ở cuối phát biểu hoặc ở đầu phát biểu.
3. Cho $B$ có đa thức $q$ và phần lõi $E$. Với $|y| = p(|x|)$, cặp $\langle x, y \rangle$ có độ dài $r = 2|x| + 2 + p(|x|)$. Vậy $x$ thuộc tập đang xét khi và chỉ khi $\exists y \, \forall z_1 \, \exists z_2 \cdots \; \langle \langle x, y \rangle, z_1 \cdots z_k \rangle \in E$, trong đó $k$ từ $z_i$ có độ dài $q(r)$. Theo Phần 1, tập này thuộc $\Sigma_{k+1}^p$. Nếu $B \in \Sigma_k^p$, thì phát biểu bắt đầu bằng $\exists y \, \exists z_1 \, \forall z_2$, và $\exists y \, \exists z_1$ là một lượng từ trên từ $y z_1$. Vậy tập này thuộc $\Sigma_k^p$.
4. Cho $f$ là phép quy dẫn, tính được trong thời gian $r(n)$, và cho $B$ có đa thức $q$. Ta có thể lấy $q$ không giảm. Khi đó $x \in A$ tương đương với @eq:phie-sigma viết cho $f(x)$ với phần lõi của $B$, và các từ có độ dài $q(|f(x)|) \leq q(r(|x|))$. Ta áp dụng Phần 1.
:::

@fig:phie-levels cho thấy các quan hệ bao hàm của Phần 2, nên $\mathrm{PH}$ cũng là hợp của các lớp $\Pi_k^p$. Một máy kiểm tra lần lượt mọi giá trị của các từ đứng sau lượng từ trong không gian đa thức, và do đó $\mathrm{PH} \subseteq \mathrm{PSPACE}$ (@exr:phie-ph-pspace).

::: figure fig:phie-levels {fig=d14-phie-levels width=0.85}
Các mức của hệ phân cấp đa thức. Một đường nối từ một lớp lên một lớp khác là một quan hệ bao hàm. Lớp $\Delta_{k+1}^p$ của @sec:phie-oracles nằm giữa mức $k$ và mức $k + 1$.
:::

## Khi hệ phân cấp dừng lại

::: theorem thm:phie-collapse (Hệ phân cấp dừng ở một mức) {lean="none: Mathlib chưa có các lớp thời gian; @exr:phie-lean chứng minh bước trừu tượng"}
Cho $k \geq 1$, và giả sử $\Sigma_k^p \subseteq \Pi_k^p$ hoặc $\Pi_k^p \subseteq \Sigma_k^p$. Khi đó $\Sigma_k^p = \Pi_k^p = \mathrm{PH}$.
:::

::: proof
*Quan hệ bao hàm còn lại.* Giả sử $\Sigma_k^p \subseteq \Pi_k^p$ và $A \in \Pi_k^p$. Khi đó $\overline{A} \in \Sigma_k^p \subseteq \Pi_k^p$, nên $A \in \Sigma_k^p$. Trường hợp $\Pi_k^p \subseteq \Sigma_k^p$ cũng như vậy, với hai lớp đổi chỗ cho nhau. Do đó $\Sigma_k^p = \Pi_k^p$.

*Lên một mức.* Cho $A \in \Sigma_{k+1}^p$, với đa thức $q$ và phần lõi $D$. Gọi $B$ là tập các cặp $\langle x, y \rangle$ với $|y| = q(|x|)$ và
$$ \forall y_2 \, \exists y_3 \cdots \mathsf{Q} y_{k+1} \; \langle x, y \, y_2 \cdots y_{k+1} \rangle \in D , $$
trong đó các từ $y_i$ có độ dài $q(|x|)$. Khi đó $B \in \Pi_k^p$ theo Phần 1 của @prop:phie-rules, và $x \in A$ khi và chỉ khi $\langle x, y \rangle \in B$ với một từ $y$ nào đó có độ dài $q(|x|)$. Vì $B \in \Pi_k^p = \Sigma_k^p$, Phần 3 cho $A \in \Sigma_k^p$. Vậy $\Sigma_{k+1}^p = \Sigma_k^p$, và khi lấy phần bù ta được $\Pi_{k+1}^p = \Pi_k^p = \Sigma_k^p$.

*Mọi mức.* Bây giờ $\Sigma_{k+1}^p \subseteq \Pi_{k+1}^p$, nên lập luận trên áp dụng được cho $k + 1$. Bằng quy nạp, $\Sigma_j^p = \Sigma_k^p$ với mọi $j \geq k$, và $\mathrm{PH} = \Sigma_k^p$.
:::

Ta nói rằng hệ phân cấp *dừng* ở mức $k$, hoặc *sụp đổ* xuống mức $k$ (@fig:phie-collapse). Với $k = 1$, định lý nói: nếu $\mathrm{NP} = \mathrm{coNP}$, thì $\mathrm{PH} = \mathrm{NP}$. Với $k = 0$, giả thiết luôn đúng. Nhưng từ $\mathrm{P} = \mathrm{NP}$ suy ra $\mathrm{PH} = \mathrm{P}$ (@exr:phie-p-np).

::: figure fig:phie-collapse {fig=d14-phie-collapse width=0.85}
Các mức sau khi hệ phân cấp sụp đổ xuống mức $2$. Phần tô màu là toàn bộ hệ phân cấp, và các lớp phía trên phần này đều bằng $\Sigma_2^p$. Các mức dưới mức $2$ vẫn có thể khác nhau.
:::

::: check chk:phie-levels
1. Viết tập các cặp $\langle G, k \rangle$ với $\alpha(G) = k$ ở dạng @eq:phie-sigma. Dạng này cho mức nào?
2. Vì sao Phần 1 của @prop:phie-rules cần điều kiện tính được $1^{\ell_i(x)}$? Nêu một hàm $\ell$ mà với hàm đó các từ bị cắt không dùng được.
3. Giả sử $\Pi_3^p \subseteq \Sigma_3^p$. Khi đó những lớp nào bằng nhau?
:::
