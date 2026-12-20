---
title: Tích của các vành
source: content/A4-rings/07-chinese-remainder-rings/03-rcrt-products.md
source_hash: "6cce171b"
translator: agent
reviewed_by: ""
---

Định lý biến một vành thương thành một tích các vành. Mục này nghiên cứu tích vì chính nó. Một tích được dựng từ các nhân tử của nó theo một cách đơn giản, và các phần tử khả nghịch, các iđêan và các phần tử lũy đẳng của nó đến từ các nhân tử. Ngược lại, một phần tử lũy đẳng khác $0$ và $1$ tách một vành thành một tích.

## Vành tích

::: definition def:rcrt-product-ring (Tích của các vành)
Cho $R_1, \dots, R_k$ là các vành. **Tích của các vành** $R_1 \times \dots \times R_k$ là tập các bộ $(r_1, \dots, r_k)$ với $r_i \in R_i$, với các phép toán tại từng vị trí:
$$ (r_i) + (s_i) = (r_i + s_i), \qquad (r_i)(s_i) = (r_i s_i) . $$
Phần tử không của nó là $(0, \dots, 0)$ và phần tử đơn vị của nó là $(1, \dots, 1)$.
:::

::: lean def:rcrt-product-ring
:::

Các tiên đề vành đúng tại từng vị trí, nên chúng đúng với các bộ. Tích là giao hoán khi mọi nhân tử đều giao hoán. Phép chiếu $\pi_i \colon (r_1, \dots, r_k) \mapsto r_i$ là một đồng cấu toàn ánh, với hạt nhân là các bộ có $0$ ở vị trí $i$.

Một tích có một tính chất phổ dụng, như ở A3 với nhóm. Các đồng cấu $f_i \colon S \to R_i$ cho một đồng cấu
$$ f \colon S \to R_1 \times \dots \times R_k, \qquad f(s) = (f_1(s), \dots, f_k(s)) , $$
và mọi đồng cấu vào tích đều có dạng này, với $f_i = \pi_i \circ f$. Ánh xạ $\varphi$ của @eq:rcrt-map là trường hợp các $f_i$ là các ánh xạ thương.

Một tích của hai vành khác không không bao giờ là một miền nguyên. Trong $R \times S$,
$$ (1, 0) \cdot (0, 1) = (0, 0) , $$
và không nhân tử nào bằng không. Vậy $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$ có ước của không, và $\mathbb{Q} \times \mathbb{Q}$ không phải một trường, dù hai nhân tử của nó là trường.

## Phần tử khả nghịch, iđêan và phần tử lũy đẳng

::: proposition prop:rcrt-units-product (Phần tử khả nghịch, iđêan và phần tử lũy đẳng của một tích)
Cho $R_1, \dots, R_k$ là các vành giao hoán, và cho $P = R_1 \times \dots \times R_k$.

1. Một phần tử $(r_1, \dots, r_k)$ là phần tử khả nghịch của $P$ khi và chỉ khi mỗi $r_i$ là phần tử khả nghịch của $R_i$. Vậy $P^\times = R_1^\times \times \dots \times R_k^\times$ như các nhóm.
2. Mọi iđêan của $P$ đều có dạng $I_1 \times \dots \times I_k$, với $I_i$ là một iđêan của $R_i$.
3. Một phần tử $(e_1, \dots, e_k)$ lũy đẳng khi và chỉ khi mỗi $e_i$ lũy đẳng trong $R_i$.
:::

::: proof
1. Nếu $(r_i)(s_i) = (1, \dots, 1)$, thì $r_i s_i = 1$ tại mỗi vị trí, và ngược lại. Phép toán nhóm trên $P^\times$ là phép nhân tại từng vị trí, chính là tích của các nhóm.
2. Một tích $I_1 \times \dots \times I_k$ của các iđêan là một iđêan của $P$. Ngược lại, cho $K$ là một iđêan của $P$, và cho $I_i = \pi_i(K)$. Mỗi $I_i$ là một iđêan của $R_i$, vì $\pi_i$ là toàn ánh. Khi đó $K \subseteq I_1 \times \dots \times I_k$, vì mỗi vị trí của một phần tử của $K$ nằm trong $I_i$. Cho $\epsilon_i$ là bộ có $1$ ở vị trí $i$ và $0$ ở những vị trí khác. Với $(r_1, \dots, r_k)$ trong $K$, tích $\epsilon_i (r_1, \dots, r_k)$ có $r_i$ ở vị trí $i$ và $0$ ở những vị trí khác, và nó nằm trong $K$. Bây giờ cho $(s_1, \dots, s_k)$ nằm trong $I_1 \times \dots \times I_k$. Với mỗi $i$ có một phần tử của $K$ có $s_i$ ở vị trí $i$, nên bộ có $s_i$ ở vị trí $i$ và $0$ ở những vị trí khác nằm trong $K$. Tổng của $k$ bộ này là $(s_1, \dots, s_k)$, nên nó nằm trong $K$.
3. $(e_i)^2 = (e_i^2)$, bằng $(e_i)$ khi và chỉ khi $e_i^2 = e_i$ tại mỗi vị trí.
:::

::: lean prop:rcrt-units-product
:::

Phần 2 cho các vành thương và các iđêan tối đại. Thương của $P$ theo $I_1 \times \dots \times I_k$ là $R_1/I_1 \times \dots \times R_k/I_k$, theo định lý đẳng cấu thứ nhất áp dụng cho ánh xạ rút gọn tại từng vị trí. Thương này là một trường khi và chỉ khi một nhân tử $R_i/I_i$ là một trường và mọi nhân tử khác bằng không. Vậy các iđêan tối đại của $R \times S$ là $M \times S$ và $R \times N$, với $M$ tối đại trong $R$ và $N$ tối đại trong $S$.

Phần 3 đếm các phần tử lũy đẳng. Một miền nguyên $D$ chỉ có các phần tử lũy đẳng $0$ và $1$: nếu $e^2 = e$, thì $e(1 - e) = 0$, nên $e = 0$ hoặc $e = 1$. Vậy một tích của $k$ miền nguyên có đúng $2^k$ phần tử lũy đẳng, các bộ gồm các số không và số một. @fig:rcrt-idempotents cho thấy chúng với $\mathbb{Z}/30 \cong \mathbb{Z}/2 \times \mathbb{Z}/3 \times \mathbb{Z}/5$.

::: figure fig:rcrt-idempotents {fig=a4-rcrt-idempotents width=0.8}
Tám phần tử lũy đẳng của $\mathbb{Z}/30$ tại các đỉnh của một hình lập phương. Nhãn $abc$ của một đỉnh cho các số dư của phần tử lũy đẳng modulo $2$, $3$ và $5$, mỗi số dư là $0$ hoặc $1$. Đỉnh $000$ là $0$ và đỉnh $111$ là $1$. Các đỉnh $100$, $010$ và $001$ là $15$, $10$ và $6$, các phần tử $e_i$ của định lý.
:::

Mỗi phần tử lũy đẳng của $\mathbb{Z}/30$ là tổng của một số trong các số $15$, $10$ và $6$. Chẳng hạn $25 = 15 + 10$ nằm ở $110$, và $25^2 = 625 = 20 \cdot 30 + 25$.

## Tách một vành

Các phần tử lũy đẳng $(1, 0)$ và $(0, 1)$ của $R \times S$ mang hai nhân tử. Điều ngược lại cũng đúng: một phần tử lũy đẳng tách một vành thành hai nhân tử.

::: proposition prop:rcrt-idempotent-split (Một phần tử lũy đẳng tách một vành)
Cho $R$ là một vành giao hoán, và cho $e$ là một phần tử lũy đẳng của $R$. Khi đó $1 - e$ lũy đẳng, $e(1 - e) = 0$, và
$$ R \cong R/(1 - e) \times R/(e) . $$
Tập $Re$ là một vành với phần tử đơn vị $e$, đẳng cấu với $R/(1 - e)$. Nếu $e \neq 0, 1$, cả hai nhân tử đều khác không. Vậy $R$ là tích của hai vành khác không khi và chỉ khi nó có một phần tử lũy đẳng khác $0$ và $1$.
:::

::: proof
Ta có $(1 - e)^2 = 1 - 2e + e^2 = 1 - e$ và $e(1 - e) = e - e^2 = 0$. Các iđêan $(e)$ và $(1 - e)$ nguyên tố cùng nhau, vì $e + (1 - e) = 1$. Tích của chúng là $(e(1 - e)) = (0)$. Vậy @thm:rcrt-crt cho $R \cong R/(1 - e) \times R/(e)$.

Ánh xạ $R \to Re$, $r \mapsto re$, có tính cộng tính và bảo toàn tích, vì $(rs)e = (re)(se)$ khi $e^2 = e$. Nó biến $1$ thành $e$, và $e$ là phần tử đơn vị của $Re$. Nó là toàn ánh, và hạt nhân của nó là tập các $r$ với $re = 0$. Mọi phần tử của $(1 - e)$ có $r(1 - e)e = 0$, và nếu $re = 0$ thì $r = r(1 - e)$. Vậy hạt nhân là $(1 - e)$, và $Re \cong R/(1 - e)$.

Cho $e \neq 0, 1$. Nếu $1 = r(1 - e)$, nhân với $e$ để được $e = r(1 - e)e = 0$, điều này sai. Vậy $(1 - e) \neq R$, và $R/(1 - e)$ khác không. Tương tự $R/(e) \neq 0$, khi đổi vai trò của $e$ và $1 - e$. Với câu cuối, dùng $(1, 0)$ cho một chiều và đẳng cấu cho chiều kia.
:::

::: lean prop:rcrt-idempotent-split
:::

Vậy $R$ tách thành $Re \times R(1 - e)$. Tập $Re$ không phải một vành con của $R$ theo nghĩa của Chương 1, vì phần tử đơn vị $e$ của nó không phải phần tử đơn vị $1$ của $R$. Nhưng tự nó là một vành.

::: example ex:rcrt-split-z6 (Tách vành số nguyên modulo 6)
Các phần tử lũy đẳng của $\mathbb{Z}/6$ là $0$, $1$, $3$ và $4$. Lấy $e = 3$. Khi đó $Re = \{0, 3\}$, với phần tử đơn vị $3$, vì $3 \cdot 3 = 9 = 3$. Vành này là $\mathbb{Z}/2$. Và $R(1 - e) = 4R = \{0, 2, 4\}$, với phần tử đơn vị $4$, vì $4 \cdot 2 = 2$ và $4 \cdot 4 = 4$. Vành này là $\mathbb{Z}/3$. Mỗi $r$ bằng $3r + 4r$, chẳng hạn $5 = 3 + 2$, và điều này viết $\mathbb{Z}/6$ thành $\mathbb{Z}/2 \times \mathbb{Z}/3$.
:::

::: check chk:rcrt-products
1. Liệt kê các phần tử khả nghịch và các phần tử lũy đẳng của $\mathbb{Z} \times \mathbb{Z}/4$.
2. Tìm mọi iđêan của $\mathbb{Q} \times \mathbb{Q}$. Iđêan nào là tối đại?
3. Tìm một phần tử lũy đẳng của $\mathbb{Z}/10$ khác $0$ và $1$, và dùng nó để tách $\mathbb{Z}/10$.
:::
