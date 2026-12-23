---
title: Ước sơ cấp và dạng Jordan một lần nữa
source: content/A2-advanced-linear-algebra/07-rational-form/06-rcf-elementary-divisors.md
source_hash: "6cdcc347"
translator: agent
reviewed_by: ""
---

Một khối đồng hành $C(d)$ có thể tách tiếp khi $d$ có các nhân tử nguyên tố cùng nhau. Cách tách này dùng sự phân tích $d$ thành các đa thức bất khả quy (@prop:minp-unique-factorization). Nó cho một dạng chính tắc thứ hai, và khi $\chi_A$ tách thành các nhân tử bậc nhất, nó cho dạng Jordan.

::: proposition prop:rcf-companion-split (Một ma trận đồng hành tách theo các nhân tử nguyên tố cùng nhau) {lean="none: Mathlib không có ma trận đồng hành của một đa thức"}
Cho $p = q_1^{e_1} \cdots q_r^{e_r}$, với $q_1, \dots, q_r$ là các đa thức chuẩn hóa bất khả quy phân biệt. Khi đó
$$ C(p) \sim C(q_1^{e_1}) \oplus \dots \oplus C(q_r^{e_r}). $$
:::

::: proof
Cho $R$ là vế phải. Theo @lem:rcf-companion-smith, $xI - R$ tương đương với một ma trận chéo có các phần tử $q_1^{e_1}, \dots, q_r^{e_r}$ và các số một. Một định thức con cấp $n - 1$ khác không của một ma trận chéo là tích của mọi phần tử trên đường chéo trừ một. Bỏ đi $q_j^{e_j}$ cho một tích mà $q_j$ không chia hết. Vậy không có đa thức bất khả quy nào chia hết mọi định thức con này, và $D_{n-1} = 1$. Khi đó $D_j = 1$ với $j < n$, và $D_n = p$. Vậy $R$ có một nhân tử bất biến là $p$, giống $C(p)$, và @thm:rcf-similarity cho $C(p) \sim R$.
:::

Áp dụng điều này cho mỗi khối của dạng chính tắc hữu tỉ.

::: definition def:rcf-elementary-divisors (Ước sơ cấp)
Cho $A$ có các nhân tử bất biến $d_1, \dots, d_s$. Viết mỗi $d_i$ thành tích các lũy thừa $q^e$ của các đa thức chuẩn hóa bất khả quy phân biệt $q$, với $e \geq 1$. Danh sách mọi lũy thừa này, mỗi cặp $(i, q)$ một mục, là danh sách **các ước sơ cấp** của $A$.
:::

::: lean def:rcf-elementary-divisors
:::

::: theorem thm:rcf-elementary-form (Dạng ước sơ cấp) {lean="none: Mathlib không có ma trận đồng hành của một đa thức, cũng không có các ước sơ cấp của một ma trận"}
Mọi $A$ đồng dạng với tổng trực tiếp các ma trận đồng hành $C(q^e)$ của các ước sơ cấp của nó. Hai ma trận đồng dạng khi và chỉ khi chúng có cùng danh sách ước sơ cấp.
:::

::: proof
Khẳng định thứ nhất là @thm:rcf-rational-form cùng với @prop:rcf-companion-split áp dụng cho mỗi khối. Với khẳng định thứ hai, các nhân tử bất biến cho các ước sơ cấp theo định nghĩa. Ngược lại, danh sách ước sơ cấp cho các nhân tử bất biến. Với mỗi $q$, xếp các lũy thừa của nó theo thứ tự, $e_1 \geq e_2 \geq \dots$. Khi đó $d_s$ là tích các $q^{e_1}$, $d_{s-1}$ là tích các $q^{e_2}$, và cứ thế, với $q^0 = 1$ khi danh sách của $q$ hết. Điều này đúng vì $d_{s-1} \mid d_s$ buộc mỗi số mũ trong $d_{s-1}$ không vượt quá số mũ tương ứng trong $d_s$. Vậy hai ma trận có cùng các ước sơ cấp thì có cùng các nhân tử bất biến, và @thm:rcf-similarity áp dụng được.
:::

@fig:rcf-elementary-grid cho thấy cách đi theo cả hai chiều cho bậc thang của @fig:rcf-divisibility-ladder. Các hàng là các nhân tử bất biến, các cột là các đa thức bất khả quy, và mỗi ô chứa một số mũ.

::: figure fig:rcf-elementary-grid {fig=a2-rcf-elementary-grid width=0.8}
Số mũ của $x - 1$ và $x^2 + 1$ trong các nhân tử bất biến $d_1, d_2, d_3$ của @fig:rcf-divisibility-ladder. Mỗi ô khác không là một ước sơ cấp: $x - 1$, $x - 1$, $(x - 1)^2$, $x^2 + 1$ và $x^2 + 1$. Mỗi cột tăng dần từ trên xuống dưới. Đọc lại các hàng cho các $d_i$.
:::

## Dạng Jordan một lần nữa

Khi $q = x - \lambda$, khối $C((x - \lambda)^k)$ đồng dạng với khối Jordan của Chương 6.

::: lemma lem:rcf-jordan-block (Một khối Jordan là một ma trận đồng hành) {lean="none: Mathlib không có ma trận đồng hành của một đa thức"}
$J_k(\lambda) \sim C\big((x - \lambda)^k\big)$.
:::

::: proof
Trong $xI - J_k(\lambda)$, xóa cột đầu và hàng cuối. Phần còn lại có $-1$ trên đường chéo và các số không bên trên, nên định thức con này là $(-1)^{k-1}$, và $D_{k-1} = 1$. Định thức là $(x - \lambda)^k$. Vậy $J_k(\lambda)$ có một nhân tử bất biến là $(x - \lambda)^k$, giống ma trận đồng hành (@lem:rcf-companion-smith), và @thm:rcf-similarity áp dụng được.
:::

::: corollary cor:rcf-jordan-again (Dạng Jordan từ các ước sơ cấp) {lean="none: chứng minh cần dạng ước sơ cấp, mà Mathlib không có"}
Nếu $\chi_A$ tách thành các nhân tử bậc nhất trên $F$, thì mỗi ước sơ cấp của $A$ là $(x - \lambda)^k$ với một trị riêng $\lambda$, và
$$ A \sim \bigoplus J_k(\lambda), $$
với một khối cho mỗi ước sơ cấp $(x - \lambda)^k$. Dạng Jordan là duy nhất nếu không kể thứ tự các khối.
:::

::: proof
Nếu $\chi_A$ tách thành các nhân tử bậc nhất thì các nhân tử chuẩn hóa bất khả quy duy nhất của $\chi_A = d_1 \cdots d_s$ là các $x - \lambda$. Thay mỗi khối $C((x - \lambda)^k)$ của @thm:rcf-elementary-form bằng $J_k(\lambda)$, nhờ @lem:rcf-jordan-block. Các khối cho lại các ước sơ cấp, và đây là các bất biến của sự đồng dạng, nên dạng này là duy nhất.
:::

Đây là định lý của Chương 6, với một chứng minh mới. Chương 6 xây dựng các xích vectơ bên trong mỗi không gian riêng suy rộng. Chương này tính dạng Smith trên $F[x]$ rồi phân tích thành nhân tử. @fig:rcf-two-paths vẽ hai con đường. Con đường thứ hai cũng cho từ điển giữa hai bộ bất biến. Số khối $J_\cdot(\lambda)$ là số nhân tử bất biến mà $x - \lambda$ chia hết. Khối lớn nhất ứng với $\lambda$ có cỡ bằng số mũ của $x - \lambda$ trong $d_s = m_A$.

::: figure fig:rcf-two-paths {fig=a2-rcf-two-paths width=0.9}
Hai con đường từ một ma trận $A$ có $\chi_A$ tách thành các nhân tử bậc nhất tới dạng Jordan của nó. Con đường của Chương 6 (bên trái) đi qua các không gian riêng suy rộng và hạng của $(A - \lambda I)^k$. Con đường của chương này (bên phải) đi qua dạng Smith của $xI - A$, các nhân tử bất biến và các ước sơ cấp.
:::

::: example ex:rcf-elementary-jordan (Từ nhân tử bất biến tới dạng Jordan)
Cho $A$ có các nhân tử bất biến $x - 1$, $(x - 1)(x + 2)$ và $(x - 1)^2 (x + 2)^2$. Các ước sơ cấp của nó là $x - 1$, $x - 1$, $(x - 1)^2$, $x + 2$ và $(x + 2)^2$. Vậy
$$ A \sim J_1(1) \oplus J_1(1) \oplus J_2(1) \oplus J_1(-2) \oplus J_2(-2). $$
Trên $\mathbb{Q}$, dạng chính tắc hữu tỉ có ba khối $C(x - 1)$, $C(x^2 + x - 2)$ và $C\big((x - 1)^2 (x + 2)^2\big)$, có cỡ $1$, $2$ và $4$.
:::

::: pitfall pit:rcf-elementary-field (Ước sơ cấp phụ thuộc vào trường)
Các nhân tử bất biến không phụ thuộc vào trường (Mục 7.7), nhưng các ước sơ cấp thì có. Phép quay $C(x^2 + 1)$ có ước sơ cấp $x^2 + 1$ trên $\mathbb{R}$, và hai ước sơ cấp $x - i$ và $x + i$ trên $\mathbb{C}$.
:::

::: check chk:rcf-elementary-divisors
Một ma trận trên $\mathbb{Q}$ có các ước sơ cấp $x$, $x^2$, $x^2$, $x - 1$ và $x^2 - 2$. Tìm các nhân tử bất biến và cỡ của nó. Dạng Jordan của nó trên $\mathbb{R}$ là gì?
:::
