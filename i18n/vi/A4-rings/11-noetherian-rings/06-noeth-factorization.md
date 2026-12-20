---
title: Phân tích trong miền Noether
source: content/A4-rings/11-noetherian-rings/06-noeth-factorization.md
source_hash: "9baef84a"
translator: agent
reviewed_by: ""
---

## Phân tích tồn tại

Chương 4 chứng minh mọi PID là một UFD qua hai bước. Bước đầu cho thấy phân tích thành các phần tử bất khả quy tồn tại, từ điều kiện dây chuyền của @lem:ufd-ascending-principal. Chỉ bước đó dùng điều kiện dây chuyền, nên nó dùng được trong mọi miền Noether.

::: proposition prop:noeth-factorization-exists (Phân tích tồn tại)
Cho $R$ là một miền Noether. Mọi phần tử khác không và không khả nghịch của $R$ là một tích các phần tử bất khả quy.
:::

::: proof
Cho $\mathcal{S}$ là tập các iđêan chính $(a)$ sao cho $a$ khác không, không khả nghịch và không phải là tích các phần tử bất khả quy. Giả sử $\mathcal{S}$ khác rỗng. Theo @thm:noeth-equivalent, nó có một phần tử tối đại $(a)$. Khi đó $a$ không bất khả quy, nên $a = bc$ với $b$ và $c$ không khả nghịch. Cả hai đều khác không, và $(a) \subseteq (b)$. Bao hàm này là thực sự: nếu $(a) = (b)$, thì $a$ và $b$ liên kết theo @prop:ufd-associates-ideal, và $c$ sẽ khả nghịch. Tương tự, $(a) \subsetneq (c)$. Theo tính tối đại của $(a)$, các iđêan $(b)$ và $(c)$ không nằm trong $\mathcal{S}$. Vậy $b$ và $c$ là tích các phần tử bất khả quy, và $a = bc$ cũng vậy. Điều này mâu thuẫn với $(a) \in \mathcal{S}$.
:::

::: lean prop:noeth-factorization-exists
:::

Chứng minh này là chứng minh của Chương 4 bằng ngôn ngữ của phần tử tối đại. Nó chỉ dùng các iđêan chính, nên nó dùng được trong mọi miền mà trong đó các dây chuyền tăng các iđêan chính đều dừng.

## Noether và UFD là hai điều kiện khác nhau

Mệnh đề cho sự tồn tại, và không gì hơn. Vành $\mathbb{Z}[\sqrt{-5}] \cong \mathbb{Z}[x]/(x^2 + 5)$ là vành Noether theo @ex:noeth-algebras. Vậy mọi phần tử khác không và không khả nghịch của nó là một tích các phần tử bất khả quy, mà không cần lập luận về chuẩn của Chương 4. Nhưng $6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5})$ có hai phân tích khác nhau theo @prop:ufd-sqrt-minus-five, nên $\mathbb{Z}[\sqrt{-5}]$ không phải là một UFD.

Theo chiều ngược lại, cho $R = F[x_1, x_2, \dots]$ với vô hạn biến trên một trường $F$. Nó không phải là vành Noether, theo @ex:noeth-infinitely-many. Nhưng nó là một UFD. Mỗi đa thức $f$ chỉ chứa hữu hạn biến, nên nó nằm trong một $F[x_1, \dots, x_n]$ nào đó, là một UFD theo @cor:pring-z-ufd. Nếu $f = gh$ trong $R$ và $x_k$ với $k > n$ xuất hiện trong $g$ hoặc $h$, xem $g$ và $h$ là các đa thức theo $x_k$ trên miền các đa thức theo các biến còn lại. Bậc theo $x_k$ của chúng cộng lại theo @prop:pring-degree, nên $f$ sẽ chứa $x_k$. Vậy mọi phân tích của $f$ trong $R$ đều diễn ra trong $F[x_1, \dots, x_n]$. Các phần tử khả nghịch của cả hai vành là các hằng số khác không. Vậy các phân tích của $f$ trong $R$ chính là các phân tích của nó trong UFD $F[x_1, \dots, x_n]$, và chúng là duy nhất.

Trong một UFD, các dây chuyền tăng các iđêan chính đều dừng: một bước thực sự $(a) \subsetneq (b)$ làm giảm số nhân tử bất khả quy. Nhưng các iđêan khác có thể tạo thành các dây chuyền không dừng, chẳng hạn $(x_1) \subsetneq (x_1, x_2) \subsetneq \cdots$ trong $R$. Bảng sau so sánh một số vành.

| vành | Noether | UFD | PID |
|---|---|---|---|
| $\mathbb{Z}$, $F[x]$, $\mathbb{Z}[i]$ | có | có | có |
| $\mathbb{Z}[x]$, $F[x, y]$ | có | có | không |
| $\mathbb{Z}[\sqrt{-5}]$ | có | không | không |
| $F[x_1, x_2, \dots]$ | không | có | không |

## Iđêan tối đại không cần bổ đề Zorn

@prop:rquo-maximal-exists đặt mọi iđêan thực sự vào trong một iđêan tối đại, nhờ bổ đề Zorn. Trong một vành Noether, điều kiện dây chuyền làm việc đó.

::: proposition prop:noeth-maximal-ideal (Iđêan tối đại trong một vành Noether)
Cho $R$ là một vành Noether và $I \neq R$ là một iđêan. Khi đó $I$ nằm trong một iđêan tối đại của $R$.
:::

::: proof
Tập các iđêan thực sự chứa $I$ khác rỗng, vì nó chứa $I$. Theo @thm:noeth-equivalent, nó có một phần tử tối đại $M$. Một iđêan $J$ với $M \subsetneq J \subsetneq R$ sẽ là một phần tử lớn hơn của tập đó. Vậy $M$ là một iđêan tối đại.
:::

::: lean prop:noeth-maximal-ideal
:::

Chứng minh của @thm:noeth-equivalent đã thực hiện một dãy các lựa chọn, nhờ tiên đề chọn phụ thuộc. Tiên đề này yếu hơn tiên đề chọn, mà bổ đề Zorn cần đến.

::: check chk:noeth-factorization
1. Vành $\mathbb{Z}[x]/(x^2)$ là vành Noether. @prop:noeth-factorization-exists có áp dụng cho nó không?
2. Trong $F[x_1, x_2, \dots]$, dây chuyền $(x_1) \subsetneq (x_1, x_2) \subsetneq \cdots$ không bao giờ dừng. Vì sao điều đó không mâu thuẫn với sự tồn tại của các phân tích?
3. Tìm một iđêan tối đại của $\mathbb{Z}[x]$ chứa $(6, x)$.
:::
