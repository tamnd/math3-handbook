---
title: "Polytabloid và môđun Specht"
source: content/A8-representations-of-finite-groups/09-young-tableaux/02-ytab-specht.md
source_hash: "361b5cf4"
translator: agent
reviewed_by: ""
---

Các tabloid có hình dạng $\lambda$ sinh ra $M^\lambda$. Một tổng có dấu của các tabloid theo nhóm cột của một bảng cho ta một vectơ đổi dấu dưới nhóm cột. Các vectơ này sinh ra môđun mà ta cần.

## Polytabloid

Với một bảng $t$, đặt
$$ \kappa_t = \sum_{q \in C_t} \varepsilon(q)\, q , $$
một phần tử của đại số nhóm $\mathbb{C}[S_n]$. Nó tác động lên mọi biểu diễn của $S_n$.

::: definition def:ytab-polytabloid (Polytabloid)
Cho $t$ là một bảng Young có hình dạng $\lambda$. Ta gọi **polytabloid** của $t$ là vectơ
$$ e_t = \kappa_t\{t\} = \sum_{q \in C_t} \varepsilon(q)\, \{qt\} $$
của $M^\lambda$.
:::

::: lean def:ytab-polytabloid
:::

Các tabloid $\{qt\}$ trong tổng này đôi một khác nhau. Thật vậy, $\{qt\} = \{q't\}$ nghĩa là $q^{-1}q' \in R_t$, và $q^{-1}q' \in C_t$, nên $q = q'$ vì $R_t \cap C_t = 1$. Vậy $e_t \ne 0$, và hệ số của $\{t\}$ trong $e_t$ bằng $1$. @fig:ytab-polytabloid vẽ trường hợp $t = 12|3$. Các cột của nó là $\{1, 3\}$ và $\{2\}$, nên $C_t = \{1, (1\ 3)\}$ và
$$ e_{12|3} = \{12|3\} - \{23|1\} , $$
trong đó $\{ab|c\}$ là tabloid có các hàng $\{a, b\}$ và $\{c\}$.

::: figure fig:ytab-polytabloid {fig=a8-ytab-polytabloid width=0.95}
Bảng $t = 12|3$ có hình dạng $(2, 1)$, nhóm cột $C_t = \{1, (1\ 3)\}$ của nó, và polytabloid $e_t$ của nó viết thành một tổng có dấu của hai tabloid. Phép chuyển vị $(1\ 3)$ đổi chỗ các số ở cột đầu và cho tabloid mang dấu $-1$.
:::

::: lemma lem:ytab-polytabloid-action (Tác động lên các polytabloid) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $t$ là một bảng Young và $\sigma \in S_n$.

1. $\sigma e_t = e_{\sigma t}$.
2. Nếu $q \in C_t$ thì $\kappa_t q = \varepsilon(q)\kappa_t$ và $e_{qt} = \varepsilon(q)e_t$.
:::

::: proof
1. Theo sự kiện thứ nhất của @sec:ytab-opening, $q \mapsto \sigma q\sigma^{-1}$ là một song ánh từ $C_t$ lên $C_{\sigma t}$, và $\varepsilon(\sigma q\sigma^{-1}) = \varepsilon(q)$. Vậy $\sigma\kappa_t\sigma^{-1} = \kappa_{\sigma t}$, và $\sigma e_t = \sigma\kappa_t\sigma^{-1}\{\sigma t\} = \kappa_{\sigma t}\{\sigma t\} = e_{\sigma t}$.
2. Khi $p$ chạy khắp $C_t$ thì $pq$ cũng vậy, và $\varepsilon(p) = \varepsilon(pq)\varepsilon(q)$. Vậy $\kappa_t q = \sum_p \varepsilon(p)\,pq = \varepsilon(q)\kappa_t$. Tương tự, với $qp$ thay cho $pq$, $q\kappa_t = \varepsilon(q)\kappa_t$. Theo phần 1, $e_{qt} = q\kappa_t\{t\} = \varepsilon(q)\kappa_t\{t\} = \varepsilon(q)e_t$.
:::

## Môđun Specht

::: definition def:ytab-specht (Môđun Specht)
Ta gọi **môđun Specht** $S^\lambda$ là không gian con của $M^\lambda$ sinh bởi các polytabloid $e_t$ của mọi bảng Young $t$ có hình dạng $\lambda$.
:::

::: lean def:ytab-specht
:::

Theo phần 1 của @lem:ytab-polytabloid-action, $S^\lambda$ là một môđun con của $M^\lambda$. Vì $S_n$ tác động bắc cầu lên các bảng có hình dạng $\lambda$, một polytabloid bất kỳ cũng sinh ra nó: $S^\lambda$ được sinh bởi các $\sigma e_t = e_{\sigma t}$ với một $t$ cố định. Vậy $S^\lambda$ là một môđun cyclic. Mỗi $e_t$ có tọa độ nguyên trong cơ sở các tabloid.

Ba hình dạng là quen thuộc.

- Với $\lambda = (n)$, nhóm cột là $1$, nên $e_t = \{t\}$, và $S^{(n)} = M^{(n)}$ là môđun tầm thường.
- Với $\lambda = (1^n)$, một tabloid là một bảng, và $C_t = S_n$. Với mọi $\sigma$, $\sigma \in C_t$, nên $\sigma e_t = e_{\sigma t} = \varepsilon(\sigma)e_t$ theo @lem:ytab-polytabloid-action. Vậy $S^{(1^n)}$ là đường thẳng của $e_t$, với đặc trưng dấu.
- Với $\lambda = (n - 1, 1)$, ta đồng nhất tabloid có $k$ ở hàng thứ hai với vectơ cơ sở $v_k$ của $\mathbb{C}^n$. Nếu cột đầu của $t$ là $a, b$ thì $C_t = \{1, (a\ b)\}$ và $e_t = v_b - v_a$. Các vectơ này sinh ra các vectơ có tổng tọa độ bằng $0$, nên $S^{(n - 1, 1)}$ là biểu diễn chuẩn của @prop:rgal-sign-standard.

Trong ba trường hợp này, đặc trưng của $S^\lambda$ là $\chi^\lambda$ theo @prop:symr-conjugate. Với $(2, 2)$, môđun của @exr:symr-column-sums là $S^{(2, 2)}$, và đặc trưng của nó là $\chi^{(2, 2)}$. Mục tiếp theo chứng minh rằng điều này xảy ra với mọi $\lambda$.

::: check chk:ytab-specht
1. Hãy viết $e_t$ với $t = 13|2$ thành một tổng có dấu của các tabloid.
2. Có bao nhiêu tabloid xuất hiện trong $e_t$ với một bảng $t$ có hình dạng $(3, 2)$? Với hình dạng $(2, 2, 1)$ thì sao?
3. Hãy chứng tỏ rằng $e_{12|3} + e_{23|1} + e_{31|2} = 0$.
:::
