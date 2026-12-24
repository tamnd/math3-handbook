---
title: "Định lý môđun con"
source: content/A8-representations-of-finite-groups/09-young-tableaux/03-ytab-submodule.md
source_hash: "d1d7f9f0"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng $S^\lambda$ bất khả quy với đặc trưng $\chi^\lambda$. Chứng minh của James dùng một tích trong trên $M^\lambda$ và bổ đề về hàng và cột của Chương 8. Nó không cần đến giá trị nào của đặc trưng.

## Một tích trong trên môđun hoán vị

Ta trang bị cho $M^\lambda$ tích trong mà với nó các tabloid là một cơ sở trực chuẩn:
$$ \Big\langle \sum_{\{s\}} a_{\{s\}}\{s\}, \sum_{\{s\}} b_{\{s\}}\{s\} \Big\rangle = \sum_{\{s\}} a_{\{s\}}\overline{b_{\{s\}}} . $$
Mỗi $\sigma \in S_n$ hoán vị các tabloid, nên $\langle \sigma u, \sigma v \rangle = \langle u, v \rangle$, và $\langle \sigma u, v \rangle = \langle u, \sigma^{-1}v \rangle$. Khi $q$ chạy khắp $C_t$ thì $q^{-1}$ cũng vậy, và $\varepsilon(q^{-1}) = \varepsilon(q)$. Vậy
$$ \langle \kappa_t u, v \rangle = \langle u, \kappa_t v \rangle \qquad (u, v \in M^\lambda) . $$ {#eq:ytab-self-adjoint}
Với một môđun con $U$, phần bù trực giao $U^\perp$ là một môđun con, và $M^\lambda = U \oplus U^\perp$ (@cor:msk-unitary-complement).

## Định lý môđun con của James

::: lemma lem:ytab-submodule (Định lý môđun con) {lean="none: chứng minh cần lý thuyết các module Specht, mà Mathlib chưa có, và được để lại cho một lượt sau"}
Cho $t$ là một bảng Young có hình dạng $\lambda$.

1. Cho $s$ là một bảng Young có hình dạng $\mu$, một phân hoạch của $n$. Nếu hai số trong một hàng của $s$ nằm trong cùng một cột của $t$ thì $\kappa_t\{s\} = 0$. Nếu $\mu = \lambda$ và không có hai số nào trong một hàng của $s$ nằm trong cùng một cột của $t$ thì $\kappa_t\{s\} = \pm e_t$.
2. Với mọi $u \in M^\lambda$, $\kappa_t u$ là một bội của $e_t$.
3. Mọi môđun con $U$ của $M^\lambda$ hoặc chứa $S^\lambda$, hoặc nằm trong $(S^\lambda)^\perp$.
:::

::: proof
1. Cho $a$ và $b$ nằm trong một hàng của $s$ và trong một cột của $t$. Khi đó $\tau = (a\ b)$ thuộc $C_t$, và $\tau\{s\} = \{s\}$. Cho $p_1, \dots, p_m$ là các đại diện của các lớp kề trái của $\{1, \tau\}$ trong $C_t$. Vì $\varepsilon(p_i\tau) = -\varepsilon(p_i)$,
$$ \kappa_t = \sum_i \varepsilon(p_i)\,p_i(1 - \tau), \qquad \kappa_t\{s\} = \sum_i \varepsilon(p_i)\,p_i(\{s\} - \tau\{s\}) = 0 . $$
Bây giờ cho $\mu = \lambda$, và không có hai số nào trong một hàng của $s$ nằm trong cùng một cột của $t$. Theo phần 2 của @lem:symr-row-column, với mỗi $i$, các số ở hàng $i$ của $s$ nằm trong các cột $1, \dots, \lambda_i$ của $t$, mỗi cột một số. Vậy cột $c$ của $t$ chứa đúng một số từ mỗi hàng $1, \dots, \lambda'_c$ của $s$. Cho $q \in C_t$ là phép, trong mỗi cột, chuyển số đến từ hàng $i$ của $s$ vào hàng $i$. Khi đó $qt$ và $s$ có cùng các hàng, nên $\{s\} = q\{t\}$. Theo @lem:ytab-polytabloid-action, $\kappa_t\{s\} = \kappa_t q\{t\} = \varepsilon(q)e_t$.
2. Ta viết $u$ thành một tổ hợp của các tabloid và áp dụng phần 1 cho từng tabloid.
3. Trước hết giả sử $\kappa_t u \ne 0$ với một $u \in U$ và một bảng $t$ nào đó. Theo phần 2, $\kappa_t u = ce_t$ với $c \ne 0$. Vì $U$ là một môđun con nên $\kappa_t u \in U$, do đó $e_t \in U$. Khi đó $U$ chứa mọi $\sigma e_t = e_{\sigma t}$, nên $S^\lambda \subseteq U$. Trong trường hợp còn lại, $\kappa_t u = 0$ với mọi $u \in U$ và mọi $t$. Theo @eq:ytab-self-adjoint, $\langle u, e_t \rangle = \langle u, \kappa_t\{t\} \rangle = \langle \kappa_t u, \{t\} \rangle = 0$. Vậy $U \subseteq (S^\lambda)^\perp$.
:::

## Các môđun Specht là các môđun bất khả quy

::: theorem thm:ytab-irreducible (Các môđun Specht bất khả quy) {lean="none: chứng minh cần lý thuyết các module Specht, mà Mathlib chưa có, và được để lại cho một lượt sau"}
Cho $\lambda$ và $\mu$ là các phân hoạch của $n$.

1. $S^\lambda$ bất khả quy.
2. Nếu có một đồng cấu khác không $S^\lambda \to M^\mu$ thì $\lambda \trianglerighteq \mu$.
3. Đặc trưng của $S^\lambda$ là $\chi^\lambda$. Vậy các $S^\lambda$ đôi một không tương đương, và mọi biểu diễn bất khả quy của $S_n$ tương đương với đúng một trong số chúng.
:::

::: proof
1. Cho $U$ là một môđun con của $S^\lambda$. Theo phần 3 của @lem:ytab-submodule, $U = S^\lambda$, hoặc $U \subseteq S^\lambda \cap (S^\lambda)^\perp = 0$.
2. Cho $\theta: S^\lambda \to M^\mu$ là một đồng cấu khác không. Ta mở rộng nó lên $M^\lambda = S^\lambda \oplus (S^\lambda)^\perp$ bằng $0$ trên hạng tử thứ hai. Các $e_t$ sinh ra $S^\lambda$, nên $\theta(e_t) \ne 0$ với một $t$ nào đó, và $\theta(e_t) = \theta(\kappa_t\{t\}) = \kappa_t\theta(\{t\})$. Ta viết $\theta(\{t\})$ thành một tổ hợp của các tabloid có hình dạng $\mu$. Khi đó $\kappa_t\{s\} \ne 0$ với một tabloid $\{s\}$ trong số đó. Theo phần 1 của @lem:ytab-submodule, không có hai số nào trong một hàng của $s$ nằm trong cùng một cột của $t$. Theo phần 1 của @lem:symr-row-column, với $s$ ở vị trí của cách điền $t$ trong bổ đề đó, ta được $\lambda \trianglerighteq \mu$.
3. Cho $\psi^\lambda$ là đặc trưng của $S^\lambda$. Nếu $\psi^\lambda$ là một thành phần của $\xi^\mu$ thì theo định lý Maschke, $M^\mu$ có một môđun con đẳng cấu với $S^\lambda$, và phần 2 cho $\lambda \trianglerighteq \mu$. Vậy nếu $\psi^\lambda = \psi^\nu$ thì $S^\nu \subseteq M^\nu$ cho $\lambda \trianglerighteq \nu$, tương tự $\nu \trianglerighteq \lambda$, và $\lambda = \nu$. Bây giờ ta xếp các phân hoạch theo thứ tự từ điển giảm dần, thứ tự này đặt $\nu$ trước $\lambda$ mỗi khi $\nu \triangleright \lambda$ (@sec:symr-dominance). Giả sử $\psi^\nu = \chi^\nu$ với mọi $\nu$ đứng trước $\lambda$. Vì $S^\lambda \subseteq M^\lambda$, $\psi^\lambda$ là một thành phần của $\xi^\lambda$. Theo @prop:symr-triangular, nó là $\chi^\lambda$ hoặc một $\chi^\nu$ với $\nu \triangleright \lambda$. Trong trường hợp thứ hai, $\psi^\lambda = \chi^\nu = \psi^\nu$ với $\nu \ne \lambda$, điều này không thể xảy ra. Vậy $\psi^\lambda = \chi^\lambda$ với mọi $\lambda$. Khẳng định cuối suy ra từ @thm:symr-irreducibles.
:::

Vậy $M^\lambda = S^\lambda \oplus (S^\lambda)^\perp$, trong đó $S^\lambda$ mang $\chi^\lambda$ và $(S^\lambda)^\perp$ mang $\xi^\lambda - \chi^\lambda$. Với $\lambda = (2, 1)$, $M^{(2, 1)} = \mathbb{C}^3$ và $S^{(2, 1)}$ là mặt phẳng có tổng tọa độ bằng $0$, với đường thẳng của $(1, 1, 1)$ là phần bù của nó.

## Ma trận hữu tỉ

::: corollary cor:ytab-rational (Biểu diễn hữu tỉ) {lean="none: chứng minh cần lý thuyết các module Specht, mà Mathlib chưa có, và được để lại cho một lượt sau"}
Mọi biểu diễn bất khả quy của $S_n$ trên $\mathbb{C}$ đều tương đương với một biểu diễn bằng các ma trận số hữu tỉ.
:::

::: proof
Theo @thm:ytab-irreducible, ta chỉ cần xét $S^\lambda$. Các polytabloid sinh ra $S^\lambda$, nên một số trong chúng, $e_{t_1}, \dots, e_{t_d}$, lập thành một cơ sở. Cho $A$ là ma trận có các cột là tọa độ của chúng trong cơ sở các tabloid; nó có các phần tử nguyên và hạng $d$. Ta chọn $d$ hàng của $A$ tạo thành một ma trận khả nghịch $A_0$. Với $\sigma \in S_n$, vectơ $\sigma e_{t_k} = e_{\sigma t_k}$ có tọa độ nguyên $b$, và $b = Ac$ với $c$ là tọa độ của nó trong cơ sở. Khi đó $c = A_0^{-1}b_0$, trong đó $b_0$ giữ lại các hàng đã chọn của $b$. Theo quy tắc Cramer, $c$ hữu tỉ.
:::

Các chứng minh trong mục này đúng nguyên văn trên $\mathbb{Q}$, với cùng tích trong. Trên một trường có đặc số $p$, tích trong có thể triệt tiêu trên $S^\lambda$, phần 1 của định lý có thể sai, và Chương 11 nghiên cứu các trường như vậy (@exr:ytab-submodule-field).

::: check chk:ytab-submodule
1. Cho $t = 12|3$ và $s = 13|2$. Hãy tính $\kappa_t\{s\}$ và kiểm tra phần 1 của @lem:ytab-submodule.
2. Hãy dùng phần 2 của @thm:ytab-irreducible để chứng tỏ rằng $M^{(2, 2)}$ không có môđun con nào đẳng cấu với $S^{(2, 1, 1)}$.
3. Hãy tìm $(S^\lambda)^\perp$ với $\lambda = (n - 1, 1)$.
:::
