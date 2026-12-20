---
title: Sự tồn tại của iđêan tối đại
source: content/A4-rings/02-quotient-rings/05-rquo-zorn.md
source_hash: "d92f61a9"
translator: agent
reviewed_by: ""
---

Iđêan tối đại cho các trường, nên ta muốn có nhiều iđêan tối đại. Trong $\mathbb{Z}$, iđêan $n\mathbb{Z}$ với $n \geq 2$ nằm trong $p\mathbb{Z}$ với mỗi số nguyên tố $p$ chia hết $n$. Một vành tổng quát không có sự phân tích như vậy, và ta cần một lập luận khác.

## Leo lên trong các số nguyên

Bắt đầu với một iđêan thực sự $I_1$ của $\mathbb{Z}$. Nếu nó không tối đại, chọn một iđêan thực sự $I_2$ với $I_1 \subsetneq I_2$, và tiếp tục. Với $I_k = n_k\mathbb{Z}$ điều này cho
$$ n_1\mathbb{Z} \subsetneq n_2\mathbb{Z} \subsetneq n_3\mathbb{Z} \subsetneq \cdots , $$
và mỗi $n_{k+1}$ là một ước của $n_k$ nhỏ hơn $n_k$. Các số nguyên dương không thể giảm mãi, nên quá trình leo dừng lại tại một iđêan tối đại. Lập luận này dùng được trong mọi vành mà mỗi xích iđêan tăng ngặt đều hữu hạn. Chương 11 nghiên cứu các vành này.

Các vành khác, như các hàm liên tục trên $[0, 1]$ trong @ex:rquo-continuous, có các xích iđêan vô hạn. Với chúng ta cần [[zorns-lemma|bổ đề Zorn]] (@thm:fld-zorn).

## Định lý của Krull

::: proposition prop:rquo-maximal-exists (Iđêan tối đại tồn tại)
Cho $R$ là một vành giao hoán và $I \neq R$ là một iđêan. Khi đó $I$ nằm trong một iđêan tối đại của $R$.
:::

::: proof
Cho $\mathcal{S}$ là tập các iđêan $J$ của $R$ với $I \subseteq J$ và $J \neq R$, sắp thứ tự theo quan hệ bao hàm. Tập này khác rỗng, vì $I \in \mathcal{S}$. Ta kiểm tra rằng mỗi [[chain-in-order|xích]] trong $\mathcal{S}$ có một chặn trên trong $\mathcal{S}$ (@def:fld-chain). Iđêan $I$ là một chặn trên của xích rỗng.

Cho $\mathcal{C}$ là một xích khác rỗng trong $\mathcal{S}$, và cho $U$ là hợp của các iđêan trong $\mathcal{C}$. Khi đó $U$ là một iđêan:

- Cho $a, b \in U$, chẳng hạn $a \in J_1$ và $b \in J_2$ với $J_1$, $J_2$ thuộc $\mathcal{C}$. Vì $\mathcal{C}$ là một xích, một trong hai iđêan chứa iđêan kia, chẳng hạn $J_1 \subseteq J_2$. Khi đó $a - b \in J_2 \subseteq U$.
- Cho $a \in U$ và $r \in R$, chẳng hạn $a \in J_1$. Khi đó $ra \in J_1 \subseteq U$.

Hơn nữa $I \subseteq U$, và $1 \notin U$, vì $1$ không thuộc iđêan thực sự nào. Vậy $U \in \mathcal{S}$, và $U$ chứa mỗi phần tử của $\mathcal{C}$.

Theo bổ đề Zorn, $\mathcal{S}$ có một [[maximal-element|phần tử tối đại]] $M$. Khi đó $M$ là một iđêan tối đại. Thật vậy, cho $J$ là một iđêan với $M \subseteq J \neq R$. Khi đó $J \in \mathcal{S}$, nên $J = M$ theo cách chọn $M$.
:::

::: lean prop:rquo-maximal-exists
:::

Bước cần cẩn thận là $1 \notin U$. Một iđêan thực sự là một iđêan không chứa $1$, và một hợp các iđêan không chứa $1$ thì không chứa $1$. Đây là chỗ vành cần có phần tử đơn vị.

::: corollary cor:rquo-nonunit-maximal (Mọi phần tử không khả nghịch đều nằm trong một iđêan tối đại)
Cho $R$ là một vành giao hoán với $1 \neq 0$.

1. $R$ có một iđêan tối đại.
2. Một phần tử $a$ của $R$ không phải là [[ring-unit|phần tử khả nghịch]] thì nằm trong một iđêan tối đại.
:::

::: proof
1. Áp dụng @prop:rquo-maximal-exists cho $I = \{0\}$, là iđêan thực sự vì $1 \neq 0$.
2. Iđêan $(a) = \{ra : r \in R\}$ chứa $1$ khi và chỉ khi $ra = 1$ với một $r$ nào đó, tức là khi $a$ khả nghịch. Vậy $(a)$ là iđêan thực sự, và @prop:rquo-maximal-exists áp dụng được cho nó.
:::

::: lean cor:rquo-nonunit-maximal
:::

::: pitfall pit:rquo-no-one (Một vành không có phần tử đơn vị)
Trong sách này một vành có $1$. Không có nó, định lý có thể sai. Trang bị cho nhóm $(\mathbb{Q}, +)$ phép nhân $ab = 0$ với mọi $a$ và $b$. Khi đó mọi nhóm con đều là một iđêan. Giả sử $H$ là một iđêan tối đại. Khi đó $\mathbb{Q}/H$ sẽ là một nhóm không có nhóm con nào ngoài chính nó và $\{0\}$, nên nó là nhóm xyclic cấp một số nguyên tố $p$. Khi đó $pa \in H$ với mọi số hữu tỉ $a$. Nhưng mọi số hữu tỉ đều bằng $p \cdot (a/p)$, nên $H = \mathbb{Q}$, mâu thuẫn. Vậy vành này không có iđêan tối đại.
:::

Bổ đề Zorn chứng minh $M$ tồn tại, nhưng không nói cách tìm nó (@pit:fld-zorn-not-algorithm). Với các vành của sách này, thường có thể tìm trực tiếp một iđêan tối đại. Trong $F[x]$, một iđêan thực sự $(f)$ nằm trong $(g)$ với mỗi nhân tử bất khả quy $g$ của $f$, như @sec:rquo-adjoin chỉ ra. Trong ví dụ tiếp theo, tính compact làm công việc của bổ đề Zorn.

## Các hàm liên tục

::: example ex:rquo-continuous (Các iđêan tối đại của $C[0, 1]$)
Cho $R = C[0, 1]$ là vành các hàm thực liên tục trên $[0, 1]$, với tổng và tích của các giá trị. Với mỗi $c \in [0, 1]$, phép lấy giá trị tại $c$ ánh xạ $R$ lên $\mathbb{R}$, nên hạt nhân của nó
$$ M_c = \{f \in R : f(c) = 0\} $$
là một iđêan tối đại theo @thm:rquo-first-isomorphism và @thm:rquo-prime-maximal.

Ta chứng minh rằng mọi iđêan tối đại $M$ đều là một $M_c$ nào đó. Trước hết giả sử $M$ không nằm trong $M_c$ nào. Khi đó với mỗi $c$ có $f_c \in M$ với $f_c(c) \neq 0$, và theo tính liên tục, $f_c$ không có không điểm trên một khoảng mở $U_c$ quanh $c$. Đoạn $[0, 1]$ compact, nên hữu hạn khoảng trong số này, chẳng hạn $U_{c_1}, \dots, U_{c_k}$, phủ nó. Đặt
$$ g = f_{c_1}^2 + \cdots + f_{c_k}^2 . $$
Khi đó $g \in M$, và $g(t) > 0$ với mọi $t$, vì có một $f_{c_i}$ không có không điểm gần $t$. Vậy $1/g$ liên tục, $g$ khả nghịch, và $M = R$, mâu thuẫn. Vậy $M \subseteq M_c$ với một $c$ nào đó, và vì $M$ tối đại, $M = M_c$.

Vậy các iđêan tối đại của $C[0, 1]$ tương ứng với các điểm của $[0, 1]$. Chương 11 quay lại mối liên hệ này giữa các điểm và các iđêan tối đại.
:::

::: check chk:rquo-zorn
1. Tìm một iđêan tối đại của $\mathbb{Z}$ chứa $(60)$. Có bao nhiêu iđêan như vậy?
2. Trong chứng minh của @prop:rquo-maximal-exists, giả thiết $\mathcal{C}$ là một xích được dùng ở đâu?
3. Iđêan $\{f \in C[0,1] : f(0) = f(1) = 0\}$ có tối đại không? Nêu một iđêan tối đại chứa nó.
:::
