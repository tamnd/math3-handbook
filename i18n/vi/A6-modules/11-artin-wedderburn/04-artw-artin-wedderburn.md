---
title: Định lý Artin-Wedderburn
source: content/A6-modules/11-artin-wedderburn/04-artw-artin-wedderburn.md
source_hash: "a9b76889"
translator: agent
reviewed_by: ""
---

## Các vành nửa đơn là tích của các vành ma trận

Một vành nửa đơn có hữu hạn môđun đơn (@cor:ssm-ring-finite). Mỗi môđun đơn cho một vành ma trận, và vành là tích của chúng.

::: theorem thm:artw-artin-wedderburn (Định lý Artin-Wedderburn)
Cho $R$ là một vành nửa đơn. Khi đó
$$ R \cong M_{n_1}(D_1) \times \dots \times M_{n_r}(D_r) $$ {#eq:artw-product}
với các vành chia $D_1, \dots, D_r$ và các số nguyên $n_i \geq 1$. Ở đây $r$ là số các $R$-môđun trái đơn sai khác một đẳng cấu, và các cặp $(n_i, D_i)$ là duy nhất sai khác thứ tự và đẳng cấu của các $D_i$. Ngược lại, mỗi tích như vậy là một vành nửa đơn.
:::

::: lean thm:artw-artin-wedderburn
:::

Đây là **định lý Artin-Wedderburn**. Trong hình ảnh của @fig:artw-blocks, một phần tử của $R$ là một ma trận chéo khối, và khối thứ $i$ có các phần tử trong $D_i$.

::: figure fig:artw-blocks {fig=a6-artw-blocks width=0.75}
Vành $M_2(D_1) \times D_2 \times M_3(D_3)$ dưới dạng các ma trận chéo khối $6 \times 6$. Các ô nằm ngoài các khối bằng $0$. Phần tử đơn vị của khối $i$ là lũy đẳng tâm $e_i$, và $e_1 + e_2 + e_3 = 1$.
:::

::: proof
Cho $S_1, \dots, S_r$ là các $R$-môđun trái đơn sai khác một đẳng cấu. Theo @cor:ssm-ring-finite, ${}_R R$ là một tổng trực tiếp hữu hạn của các iđêan trái đơn, và mỗi $S_i$ đều xuất hiện. Nhóm các hạng tử theo loại: ${}_R R \cong S_1^{n_1} \oplus \dots \oplus S_r^{n_r}$ với mọi $n_i \geq 1$. Đặt $E_i = \operatorname{End}_R(S_i)$, một vành chia theo @thm:ssm-schur. Theo @thm:lmod-end-of-r và @thm:ssm-end-isotypic,
$$ R^{\mathrm{op}} \cong \operatorname{End}_R({}_R R) \cong M_{n_1}(E_1) \times \dots \times M_{n_r}(E_r) . $$
Lấy vành đối, và dùng phép chuyển vị trong mỗi nhân tử như trong chứng minh của @thm:artw-wedderburn. Ta được @eq:artw-product với $D_i = E_i^{\mathrm{op}}$. Điều ngược lại là @prop:ssm-matrix-ring.

Tính duy nhất. Cho $R = R_1 \times \dots \times R_s$ với $R_j = M_{m_j}(D'_j)$, và cho $e_j$ là phần tử đơn vị của $R_j$. Các $e_j$ là các lũy đẳng tâm với $e_1 + \dots + e_s = 1$. Cho $S$ là một $R$-môđun đơn. Khi đó $S = e_1 S \oplus \dots \oplus e_s S$, và mỗi $e_j S$ là một môđun con, vì $e_j$ nằm trong tâm. Vậy đúng một $e_j S$ khác không, và $R$ tác động lên $S$ thông qua $R_j$. Theo @thm:artw-matrix-simple, $S \cong D_j'^{m_j}$ với $R_j$ tác động lên các cột. Các môđun ứng với các $j$ khác nhau không đẳng cấu, vì $e_j$ tác động lên chúng như $1$ và như $0$. Vậy $s = r$, và sau khi đổi thứ tự, $S_j \cong D_j'^{m_j}$. Khi đó $\operatorname{End}_R(S_j) \cong D_j'^{\mathrm{op}}$, nên $D'_j \cong D_j$. Nhân tử $R_j$ là tổng của $m_j$ cột của nó, mỗi cột đẳng cấu với $S_j$, và các nhân tử khác không chứa bản sao nào của $S_j$. Vậy $m_j$ là bội $n_j$ của $S_j$ trong ${}_R R$, và bội này là duy nhất theo @prop:ssm-multiplicity.
:::

Chứng minh cho thấy cách đọc tích. Số nhân tử $r$ là số môđun đơn. Cỡ $n_i$ là số bản sao của $S_i$ trong ${}_R R$, và $D_i$ là vành đối của $\operatorname{End}_R(S_i)$. Theo chiều ngược lại, các môđun đơn của $M_{n_1}(D_1) \times \dots \times M_{n_r}(D_r)$ là các không gian cột $D_i^{n_i}$, trên đó nhân tử $i$ tác động và các nhân tử khác tác động như $0$.

Chẳng hạn, $\mathbb{Q} \times M_2(\mathbb{Q})$ có hai môđun đơn, $\mathbb{Q}$ và $\mathbb{Q}^2$. Vành $\mathbb{Q}(i) \times \mathbb{Q}(i)$ cũng có hai môđun đơn. Cả hai đều là $\mathbb{Q}(i)$ khi xét như nhóm abel, và chúng không đẳng cấu như môđun, vì $(1, 0)$ tác động như $1$ trên môđun này và như $0$ trên môđun kia.

Các vành hữu hạn cho thấy định lý xác định được bao nhiêu. Cho $R$ là một vành nửa đơn hữu hạn. Mỗi $D_i$ là một vành chia hữu hạn, nên nó là một trường $\mathbb{F}_{q_i}$ theo định lý Wedderburn năm 1905 (@exr:rng-wedderburn). Khi đó $R \cong \prod M_{n_i}(\mathbb{F}_{q_i})$ và $|R| = \prod q_i^{n_i^2}$. Với $|R| = 16$, viết $q_i = 2^{f_i}$, sao cho $\sum f_i n_i^2 = 4$. Một nhân tử với $n_i = 2$ đòi hỏi $f_i = 1$ và dùng hết tổng. Vậy có đúng sáu vành nửa đơn có $16$ phần tử:
$$ M_2(\mathbb{F}_2) , \quad \mathbb{F}_{16} , \quad \mathbb{F}_8 \times \mathbb{F}_2 , \quad \mathbb{F}_4 \times \mathbb{F}_4 , \quad \mathbb{F}_4 \times \mathbb{F}_2^2 , \quad \mathbb{F}_2^4 . $$
Chỉ vành đầu tiên là không giao hoán. Các vành như $\mathbb{Z}/16$ hay $\mathbb{F}_2[C_4]$ cũng có $16$ phần tử, và chúng không có trong danh sách. Chúng giao hoán và có phần tử lũy linh khác không ($4$ và $1 + x$), trong khi mỗi vành giao hoán trong danh sách là một tích các trường.

Một vành nửa đơn là Artin trái và Artin phải, vì mỗi nhân tử $M_{n_i}(D_i)$ là như vậy. Một vành đơn là nửa đơn đúng khi nó là Artin trái: một chiều là @lem:artw-minimal-semisimple, và chiều kia là câu đầu tiên của đoạn này. Khi đó $r = 1$ và @thm:artw-artin-wedderburn chính là @thm:artw-wedderburn.

## Các đại số nửa đơn

Cho $k$ là một trường. Một $k$-đại số $R$ hữu hạn chiều trên $k$ mà là một vành nửa đơn được gọi là một **đại số nửa đơn**. Trong @thm:artw-artin-wedderburn, vành $E_i = \operatorname{End}_R(S_i)$ chứa $k$ thông qua tác động của $k \subseteq R$. Ngoài ra $E_i \subseteq \operatorname{End}_k(S_i)$, và $S_i$ hữu hạn chiều trên $k$, nên mỗi $D_i$ là một đại số chia hữu hạn chiều trên $k$. Đẳng cấu @eq:artw-product là $k$-tuyến tính, và đếm số chiều ta được
$$ \dim_k R = \sum_{i=1}^{r} n_i^2 \dim_k D_i . $$ {#eq:artw-dimension}

::: corollary cor:artw-closed (Các đại số nửa đơn trên một trường đóng đại số)
Cho $k$ là trường đóng đại số, và cho $R$ là một $k$-đại số nửa đơn. Khi đó $R \cong M_{n_1}(k) \times \dots \times M_{n_r}(k)$, và $\dim_k R = n_1^2 + \dots + n_r^2$.
:::

::: proof
Cho $D$ là một đại số chia hữu hạn chiều trên $k$, với $k$ nằm trong tâm của $D$. Với $d \in D$, vành $k[d]$ giao hoán, không có ước của không, và hữu hạn chiều trên $k$. Vậy nó là một trường có bậc hữu hạn trên $k$, và nó bằng $k$. Do đó $d \in k$ và $D = k$. Áp dụng điều này cho mỗi $D_i$ và dùng @eq:artw-dimension.
:::

::: lean cor:artw-closed
:::

Trên $\mathbb{R}$ có nhiều khả năng hơn. Các đại số chia hữu hạn chiều trên $\mathbb{R}$ là $\mathbb{R}$, $\mathbb{C}$ và $\mathbb{H}$, theo một định lý của Frobenius [@frobenius1878]. Vậy một $\mathbb{R}$-đại số nửa đơn là một tích của các vành $M_n(\mathbb{R})$, $M_n(\mathbb{C})$ và $M_n(\mathbb{H})$. @sec:artw-group-algebras chỉ ra rằng cả ba loại đều xuất hiện trong các đại số nhóm.

::: check chk:artw-artin-wedderburn
1. Liệt kê các môđun đơn của $\mathbb{C} \times M_3(\mathbb{C}) \times M_3(\mathbb{C})$, cùng với số chiều của chúng trên $\mathbb{C}$.
2. Một $\mathbb{C}$-đại số nửa đơn có số chiều $5$. Nó có thể là gì?
3. Những vành nửa đơn nào có đúng một môđun đơn sai khác một đẳng cấu?
:::
