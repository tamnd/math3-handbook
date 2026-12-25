---
title: Thành phần đẳng hình và đế
source: content/A6-modules/10-semisimple-modules/06-ssm-isotypic.md
source_hash: "ab78c59a"
translator: agent
reviewed_by: ""
---

## Nhóm các hạng tử đơn

Một môđun nửa đơn có thể là tổng trực tiếp của các môđun đơn theo nhiều cách. Trong $k^2$ trên một trường $k$, mỗi cặp đường thẳng phân biệt cho một cách như vậy. Điều không phụ thuộc vào cách chọn là số hạng tử thuộc mỗi loại. Ta nhóm các hạng tử theo lớp đẳng cấu của chúng.

::: definition def:ssm-isotypic (Thành phần đẳng hình)
Cho $M$ là một $R$-môđun trái và $S$ là một $R$-môđun trái đơn. **Thành phần đẳng hình** $M_S$ của $M$ thuộc loại $S$ là tổng của mọi môđun con của $M$ đẳng cấu với $S$.
:::

::: lean def:ssm-isotypic
:::

::: proposition prop:ssm-isotypic (Phân tích đẳng hình)
Cho $M = \bigoplus_{i \in I} S_i$ với các môđun con đơn $S_i$, và cho $S$ là môđun đơn. Khi đó
$$ M_S = \bigoplus_{i \,:\, S_i \cong S} S_i , $$ {#eq:ssm-isotypic}
và $M = \bigoplus_S M_S$, với một $S$ lấy từ mỗi lớp đẳng cấu.
:::

::: proof
Cho $T \subseteq M$ là một môđun con với $T \cong S$, và cho $\pi_i : M \to S_i$ là các phép chiếu của tổng trực tiếp. Theo @thm:ssm-schur, thu hẹp của $\pi_i$ lên $T$ bằng $0$ trừ khi $S_i \cong T \cong S$. Mỗi $t \in T$ là tổng các thành phần $\pi_i(t)$ của nó, nên $T \subseteq \bigoplus_{S_i \cong S} S_i$. Điều này cho một chiều bao hàm của @eq:ssm-isotypic, và chiều còn lại là hiển nhiên. Mỗi $S_i$ nằm trong đúng một $M_S$, nên $M = \bigoplus_S M_S$.
:::

::: lean prop:ssm-isotypic
:::

Vậy các thành phần đẳng hình không phụ thuộc vào cách phân tích. Khi $M$ là một tổng trực tiếp hữu hạn, số $n_S$ các chỉ số $i$ với $S_i \cong S$ cũng không phụ thuộc vào cách phân tích. Một tổng trực tiếp $S_1 \oplus \dots \oplus S_r$ của các môđun đơn có dãy hợp thành $S_1 \oplus \dots \oplus S_r \supset S_2 \oplus \dots \oplus S_r \supset \dots \supset 0$, với các thương $S_1, \dots, S_r$. Theo định lý Jordan-Hölder (@thm:flen-jordan-holder), $n_S$ là số nhân tử hợp thành của $M$ đẳng cấu với $S$. Đó là *bội* của $S$ trong $M$, và $M_S \cong S^{n_S}$.

Bội có thể tìm được mà không cần một cách phân tích. Đặt $D = \operatorname{End}_R(S)$. Các ánh xạ $S \to M$ tạo thành một không gian vectơ phải $\operatorname{Hom}_R(S, M)$ trên $D$, với $\varphi \cdot d = \varphi \circ d$.

::: proposition prop:ssm-multiplicity (Bội như một số chiều) {lean="none: chứng minh cần Hom từ một tổng trực tiếp và bổ đề Schur trên một vành chia, một lập luận dài mà Lean chưa có"}
Cho $M = S_1 \oplus \dots \oplus S_r$ với các $S_i$ đơn, và $S$ đơn với $D = \operatorname{End}_R(S)$. Khi đó $n_S = \dim_D \operatorname{Hom}_R(S, M)$.
:::

::: proof
Một ánh xạ vào một tổng trực tiếp hữu hạn là họ các thành phần của nó, nên $\operatorname{Hom}_R(S, M) \cong \bigoplus_i \operatorname{Hom}_R(S, S_i)$ như các $D$-không gian phải. Theo @thm:ssm-schur, $\operatorname{Hom}_R(S, S_i) = 0$ khi $S_i \not\cong S$. Khi $\alpha : S \to S_i$ là một đẳng cấu, mỗi ánh xạ $S \to S_i$ có dạng $\alpha \circ d$ với đúng một $d \in D$. Vậy hạng tử đó có số chiều $1$, và tổng các số chiều bằng $n_S$.
:::

Với một toán tử $A$ trên $V$ và $S = k[x]/(x - \lambda)$, một ánh xạ $S \to V_A$ được xác định bởi ảnh $v$ của $1$, và $v$ có thể là bất kỳ vectơ nào với $Av = \lambda v$. Vậy $\operatorname{Hom}(S, V_A)$ là không gian riêng của $\lambda$, và với $A$ chéo hóa được, bội là số chiều của không gian riêng đó. Với $M = \mathbb{Z}/2 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/3$ và $S = \mathbb{Z}/2$, các ánh xạ $S \to M$ được cho bởi các phần tử $v$ với $2v = 0$. Chúng tạo thành $(\mathbb{Z}/2)^2$, nên $n_S = 2$.

Với một toán tử chéo hóa được $A$ trên $\mathbb{C}^n$, các hạng tử đơn của $V_A$ là các đường thẳng $\mathbb{C}[x]/(x - \lambda)$, mỗi trị riêng $\lambda$ cho một loại. Các thành phần đẳng hình là các không gian riêng, và các bội là số chiều của chúng. Với $\mathbb{Q}[C_6]$ xem như môđun trên chính nó, bốn hạng tử của @eq:ssm-x6 thuộc bốn loại khác nhau, nên mỗi thành phần đẳng hình là một hạng tử, với bội $1$.

## Các tự đồng cấu

::: theorem thm:ssm-end-isotypic (Các tự đồng cấu của một môđun nửa đơn)
Cho $S_1, \dots, S_r$ là các $R$-môđun trái đơn, đôi một không đẳng cấu, với $D_i = \operatorname{End}_R(S_i)$, và cho $M = S_1^{n_1} \oplus \dots \oplus S_r^{n_r}$. Khi đó
$$ \operatorname{End}_R(M) \cong M_{n_1}(D_1) \times \dots \times M_{n_r}(D_r) . $$ {#eq:ssm-end-isotypic}
:::

::: proof
Viết $M = T_1 \oplus \dots \oplus T_N$ với $N = n_1 + \dots + n_r$, trong đó mỗi $T_a$ là một bản sao của một $S_i$ nào đó. Cho $\iota_a : T_a \to M$ và $\pi_a : M \to T_a$ là các phép nhúng và các phép chiếu, sao cho $\sum_a \iota_a \pi_a = \mathrm{id}_M$. Một tự đồng cấu $f$ cho ma trận các ánh xạ $f_{ab} = \pi_a f \iota_b : T_b \to T_a$, và $f = \sum_{a, b} \iota_a f_{ab} \pi_b$. Khi đó
$$ (fg)_{ac} = \pi_a f \Bigl(\sum_b \iota_b \pi_b\Bigr) g \iota_c = \sum_b f_{ab} \, g_{bc} , $$
nên phép hợp thành chính là tích ma trận. Vậy $f \mapsto (f_{ab})$ là một đẳng cấu vành từ $\operatorname{End}_R(M)$ lên các ma trận với $f_{ab} \in \operatorname{Hom}_R(T_b, T_a)$.

Theo @thm:ssm-schur, $f_{ab} = 0$ khi $T_a$ và $T_b$ là bản sao của các $S_i$ khác nhau. Vậy ma trận có các khối chéo, mỗi $i$ một khối, như trong @fig:ssm-isotypic. Khối của $S_i$ là một ma trận $n_i \times n_i$ với các phần tử trong $\operatorname{Hom}_R(S_i, S_i) = D_i$, và tích các khối là tích ma trận trên $D_i$. Điều này cho @eq:ssm-end-isotypic.
:::

::: lean thm:ssm-end-isotypic
:::

::: figure fig:ssm-isotypic {fig=a6-ssm-isotypic width=0.85}
Môđun $M = S_1^2 \oplus S_2$, với $S_1 \not\cong S_2$, và ma trận của một tự đồng cấu. Các phần tử giữa hai bản sao của $S_1$ nằm trong $D_1 = \operatorname{End}(S_1)$, phần tử của $S_2$ nằm trong $D_2$, và các phần tử giữa $S_1$ và $S_2$ bằng $0$ theo bổ đề Schur. Vậy $\operatorname{End}(M) \cong M_2(D_1) \times D_2$.
:::

@fig:ssm-isotypic cho thấy hình dạng của các ma trận. Chẳng hạn, cho $A = \operatorname{diag}(2, 2, 3)$ trên $\mathbb{Q}$. Khi đó $V_A \cong S_1^2 \oplus S_2$ với $S_1 = \mathbb{Q}[x]/(x - 2)$ và $S_2 = \mathbb{Q}[x]/(x - 3)$, và $D_1 = D_2 = \mathbb{Q}$. Định lý nói rằng các ma trận giao hoán với $A$ tạo thành $M_2(\mathbb{Q}) \times \mathbb{Q}$, có số chiều $5$. Đó là các ma trận chéo khối với một khối $2 \times 2$ tùy ý và một khối $1 \times 1$, như một phép tính trực tiếp xác nhận.

## Đế

Một môđun không nửa đơn vẫn có một môđun con nửa đơn lớn nhất.

::: definition def:ssm-socle (Đế)
**Đế** $\operatorname{soc}(M)$ của một $R$-môđun trái $M$ là tổng của mọi môđun con đơn của $M$, và bằng $0$ khi không có môđun con đơn nào.
:::

::: lean def:ssm-socle
:::

Đế là nửa đơn theo chính định nghĩa của nó, và mọi môđun con nửa đơn đều nằm trong nó. Vậy $M$ nửa đơn khi và chỉ khi $\operatorname{soc}(M) = M$. Một ánh xạ $R$-tuyến tính $f : M \to N$ biến mỗi môđun con đơn thành $0$ hoặc thành một môđun con đơn, nên $f(\operatorname{soc} M) \subseteq \operatorname{soc} N$.

::: proposition prop:ssm-socle-zn (Đế của một nhóm cyclic) {lean="none: chứng minh cần các nhóm con đơn của một nhóm cyclic hữu hạn, một lập luận dài mà Lean chưa có"}
Cho $n \geq 2$, và cho $r$ là tích các số nguyên tố phân biệt chia hết $n$. Khi đó $\operatorname{soc}(\mathbb{Z}/n)$ là nhóm con sinh bởi $n/r$, và nó là nhóm cyclic cấp $r$. Vậy $\mathbb{Z}/n$ nửa đơn khi và chỉ khi $n$ không có ước chính phương. Tương tự, với một trường $k$ và $f \in k[x]$ khác hằng, $\operatorname{soc}(k[x]/(f)) = (f/r)/(f)$, trong đó $r$ là tích các nhân tử bất khả quy monic phân biệt của $f$.
:::

::: proof
Một môđun con đơn của $\mathbb{Z}/n$ là một nhóm con có cấp nguyên tố $p$, với $p \mid n$. Nhóm cyclic $\mathbb{Z}/n$ có đúng một nhóm con với mỗi cấp chia hết $n$, và nhóm con cấp $p$ được sinh bởi $n/p$. Vậy đế là nhóm con sinh bởi các $n/p$ với $p \mid n$, và nhóm con này được sinh bởi ƯCLN của chúng. Nếu $q^e$ là lũy thừa đúng của số nguyên tố $q$ trong $n$, thì $q^{e-1}$ là lũy thừa nhỏ nhất của $q$ xuất hiện trong các $n/p$. Vậy ƯCLN là $n/r$, và nhóm con nó sinh ra có cấp $r$. Nhóm con đó là toàn bộ $\mathbb{Z}/n$ khi và chỉ khi $r = n$. Chứng minh cho $k[x]/(f)$ cũng như vậy, với các môđun con $(g)/(f)$ cho các ước monic $g$ của $f$, và $\dim k[x]/(h) = \deg h$ với một đa thức monic bất khả quy $h$ thay cho cấp.
:::

Với $n = 72 = 2^3 \cdot 3^2$, ta được $r = 6$, và $\operatorname{soc}(\mathbb{Z}/72)$ là nhóm con sinh bởi $12$, có cấp $6$ (@fig:ssm-socle). Hai môđun con đơn của nó được sinh bởi $36$ và bởi $24$, có cấp $2$ và $3$. Với $f = x^n$, ta được $r = x$, và đế của $k[x]/(x^n)$ là đường thẳng sinh bởi $x^{n-1}$. Theo ngôn ngữ toán tử, đó là hạt nhân của khối Jordan lũy linh, một đường thẳng, trong khi môđun có số chiều $n$.

::: figure fig:ssm-socle {fig=a6-ssm-socle width=0.9}
Mười hai nhóm con của $\mathbb{Z}/72$, với $(d)$ là nhóm con sinh bởi $d$, được sắp thứ tự theo quan hệ bao hàm. Hai nhóm con đơn $(36)$ và $(24)$, có cấp $2$ và $3$, được tô màu nhấn, cùng với tổng của chúng là đế $(12)$ có cấp $6$.
:::

::: check chk:ssm-isotypic
1. Tìm các thành phần đẳng hình của $\mathbb{Z}/2 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/3$ và vành tự đồng cấu của nó.
2. Tìm $\operatorname{soc}(\mathbb{Z}/100)$ và $\operatorname{soc}(\mathbb{Z}/4 \oplus \mathbb{Z}/2)$.
3. Các ma trận giao hoán với $\operatorname{diag}(1, 1, 1, 2)$ tạo thành một không gian có số chiều bằng bao nhiêu?
:::
