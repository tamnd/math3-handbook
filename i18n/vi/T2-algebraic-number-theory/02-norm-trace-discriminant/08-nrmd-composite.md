---
title: "Trường hợp thành"
source: content/T2-algebraic-number-theory/02-norm-trace-discriminant/08-nrmd-composite.md
source_hash: "9913cdc0"
translator: agent
reviewed_by: ""
---

Cho $K$ và $L$ là các trường số trong $\mathbb{C}$ mà ta đã biết các số nguyên. Mục này tìm các số nguyên của [[compositum|trường hợp thành]] $KL$ trong trường hợp hai biệt thức không có nhân tử chung.

## Định lý

Nếu $x_1, \dots, x_k$ và $w_1, \dots, w_l$ là các cơ sở nguyên của $K$ và $L$, thì các tích $x_iw_j$ sinh ra $KL$ trên $\mathbb{Q}$. Chúng là một cơ sở khi và chỉ khi $[KL : \mathbb{Q}] = kl$. Chúng là các số nguyên, nhưng không nhất thiết sinh ra toàn bộ $\mathcal{O}_{KL}$.

::: theorem thm:nrmd-composite (Các số nguyên của một trường hợp thành) {lean="none: thư viện này chỉ có công thức biệt thức sai khác dấu, và không có cơ sở nguyên gồm các tích"}
Cho $K$ và $L$ là các trường số có bậc $k$ và $l$ với $[KL : \mathbb{Q}] = kl$ và $\gcd(d_K, d_L) = 1$. Cho $x_1, \dots, x_k$ là một cơ sở nguyên của $K$ và $w_1, \dots, w_l$ là một cơ sở nguyên của $L$. Khi đó $kl$ tích $x_iw_j$ là một cơ sở nguyên của $KL$, và
$$ d_{KL} = d_K^{\,l}\, d_L^{\,k} . $$ {#eq:nrmd-composite}
:::

::: proof
Cho $z \in \mathcal{O}_{KL}$. Các tích là một cơ sở của $KL$ trên $\mathbb{Q}$, nên
$$ z = \sum_{i,j} \frac{c_{ij}}{r}\, x_iw_j $$
với các số nguyên $c_{ij}$ và $r \ge 1$. Ta có thể giả sử $r$ và mọi $c_{ij}$ không có nhân tử chung nào lớn hơn $1$. Ta phải chứng tỏ rằng $r = 1$, và muốn vậy ta chứng tỏ rằng $r$ chia hết $d_K$ và $d_L$.

*Các phép nhúng.* Một phép nhúng của $KL$ vào $\mathbb{C}$ được xác định bởi các hạn chế của nó trên $K$ và trên $L$. Có $kl$ phép nhúng của $KL$, và có $kl$ cặp gồm một phép nhúng của $K$ và một phép nhúng của $L$ (@prop:nfld-embeddings). Vậy mỗi cặp đến từ đúng một phép nhúng của $KL$. Nói riêng, cho $\sigma_1, \dots, \sigma_k$ là các phép nhúng của $K$, và cho $\tau_h$ là phép nhúng của $KL$ bằng $\sigma_h$ trên $K$ và cố định mọi phần tử của $L$.

*Một hệ tuyến tính.* Đặt $y_i = \sum_j \frac{c_{ij}}{r}w_j \in L$, nên $z = \sum_i y_ix_i$. Ta áp dụng $\tau_1, \dots, \tau_k$ và được $k$ phương trình
$$ \tau_h(z) = \sum_{i=1}^{k} \tau_h(x_i)\, y_i , \qquad h = 1, \dots, k . $$
Cho $D = \det(\tau_h(x_i)) = \det(\sigma_h(x_i))$. Theo @prop:nrmd-square, $D^2 = \operatorname{disc}(x_1, \dots, x_k) = d_K \ne 0$. Theo quy tắc Cramer $D y_i = D_i$, trong đó $D_i$ là định thức của ma trận mà các số $\tau_h(z)$ thay cho cột $i$. Mọi phần tử $\tau_h(x_i)$ và $\tau_h(z)$ là các số nguyên đại số, nên $D$ và $D_i$ cũng là các số nguyên đại số. Do đó
$$ d_K\, y_i = D^2y_i = D\,D_i $$
là một số nguyên đại số, và nó nằm trong $L$. Vậy $d_Ky_i = \sum_j \frac{d_Kc_{ij}}{r}w_j$ nằm trong $\mathcal{O}_L$. Vì $w_1, \dots, w_l$ là một cơ sở nguyên, mọi số $d_Kc_{ij}/r$ là số nguyên.

*Kết thúc.* Vậy $r$ chia hết $d_Kc_{ij}$ với mọi $i$ và $j$, và $r$ cũng chia hết $d_Kr$. Ước chung của $r$ và mọi $c_{ij}$ là $1$, nên $r$ chia hết $d_K$. Các giả thiết vẫn như vậy khi đổi vai trò của $K$ và $L$, nên $r$ cũng chia hết $d_L$. Do đó $r = 1$, và các tích là một cơ sở nguyên.

*Biệt thức.* Cho $\rho_1, \dots, \rho_l$ là các phép nhúng của $L$. Với $x, x' \in K$ và $w, w' \in L$, tổng trên mọi cặp cho
$$ \operatorname{Tr}_{KL/\mathbb{Q}}(xw \cdot x'w') = \sum_{h,g} \sigma_h(xx')\,\rho_g(ww') = \operatorname{Tr}_{K/\mathbb{Q}}(xx')\operatorname{Tr}_{L/\mathbb{Q}}(ww') . $$
Vậy ma trận vết của các tích là [[kronecker-product|tích Kronecker]] $A \otimes B$ của hai ma trận vết $A$ và $B$, có cỡ $k$ và $l$. Ta có $A \otimes B = (A \otimes I_l)(I_k \otimes B)$. Nhân tử thứ hai là ma trận đường chéo khối với $k$ khối $B$. Nhân tử thứ nhất là ma trận đường chéo khối với $l$ khối $A$ sau cùng một phép đổi thứ tự của các hàng và của các cột. Vậy định thức là $\det(A)^l\det(B)^k = d_K^{\,l}d_L^{\,k}$. Đây là @eq:nrmd-composite.
:::

Phần cuối của chứng minh không dùng $\gcd(d_K, d_L) = 1$. Vậy khi $[KL : \mathbb{Q}] = kl$, các tích luôn có biệt thức $d_K^{\,l}d_L^{\,k}$, và $d_{KL}$ là thương của nó cho một số chính phương. Phần giữa cũng cho nhiều hơn: số $r$ luôn chia hết $\gcd(d_K, d_L)$.

::: example ex:nrmd-i-sqrt5 (Trường của i và căn bậc hai của 5)
Cho $K = \mathbb{Q}(i)$ và $L = \mathbb{Q}(\sqrt5)$, với $d_K = -4$ và $d_L = 5$. Bậc của $KL$ là $4$, vì $i$ không nằm trong trường thực $L$. Vậy $1, i, \omega, i\omega$ với $\omega = \frac{1 + \sqrt5}{2}$ là một cơ sở nguyên của $\mathbb{Q}(i, \sqrt5)$, và
$$ d_{KL} = (-4)^2 \cdot 5^2 = 400 . $$
Trường này có một trường con bậc hai thứ ba, $\mathbb{Q}(\sqrt{-5})$, với biệt thức $-20$. Tích của ba biệt thức của các trường bậc hai lại là $(-4) \cdot 5 \cdot (-20) = 400$. Sơ đồ ở trong @fig:nrmd-composite.
:::

::: figure fig:nrmd-composite {fig=t2-nrmd-composite width=0.62}
Trường $\mathbb{Q}(i, \sqrt5)$, ba trường con bậc hai của nó và các biệt thức của chúng. Các biệt thức $-4$ và $5$ không có nhân tử chung, và định lý dùng hai trường này.
:::

## Khi các biệt thức có nhân tử chung

Ta gọi một trường số $\mathbb{Q}(\sqrt d, \sqrt e)$ có bậc $4$, với $d, e \in \mathbb{Z}$, là một **trường song bậc hai**. Nó có đúng ba trường con bậc hai, $\mathbb{Q}(\sqrt d)$, $\mathbb{Q}(\sqrt e)$ và $\mathbb{Q}(\sqrt{de})$. Chứng minh giống như chứng minh cho $\mathbb{Q}(\sqrt2, \sqrt3)$ trong A5, @prop:ftgt-v4.

::: example ex:nrmd-sqrt2-sqrt3 (Trường của các căn bậc hai của 2 và 3)
Cho $M = \mathbb{Q}(\sqrt2, \sqrt3)$. Các biệt thức của $\mathbb{Q}(\sqrt2)$ và $\mathbb{Q}(\sqrt3)$ là $8$ và $12$, có nhân tử chung $4$. Định lý không áp dụng được, và các tích $1, \sqrt2, \sqrt3, \sqrt6$ không phải là một cơ sở nguyên. Số
$$ \beta = \frac{\sqrt2 + \sqrt6}{2} , \qquad \beta^2 = \frac{8 + 4\sqrt3}{4} = 2 + \sqrt3 , $$
là một nghiệm của $(x^2 - 2)^2 - 3 = x^4 - 4x^2 + 1$, nên nó là một số nguyên. Các tích có biệt thức $8^2 \cdot 12^2 = 9216$. Khi $\beta$ thay cho $\sqrt6$, biệt thức là $9216/4 = 2304$. @exr:nrmd-biquadratic chứng tỏ rằng $1, \sqrt2, \sqrt3, \beta$ là một cơ sở nguyên, nên $d_M = 2304$.

Trường con thứ ba là $\mathbb{Q}(\sqrt6)$ với biệt thức $24$, và $8 \cdot 12 \cdot 24 = 2304$. Vậy ở đây $d_M$ cũng là tích của ba biệt thức của các trường bậc hai.
:::

::: pitfall pit:nrmd-linearly-disjoint (Phải kiểm tra bậc)
Điều kiện $[KL : \mathbb{Q}] = kl$ là một phần của giả thiết. Với $K = L = \mathbb{Q}(\sqrt5)$ bốn tích của $1$ và $\omega$ phụ thuộc tuyến tính, và không có biệt thức nào. Khi một trong các trường $K$, $L$ là một mở rộng Galois của $\mathbb{Q}$, điều kiện này tương đương với $K \cap L = \mathbb{Q}$ (A5, @prop:ftgt-compositum).
:::

Với một tháp $F \subseteq K$ có một công thức tổng quát hơn, trong đó $d_K$ chia hết cho $d_F^{[K : F]}$. Công thức đó cần chuẩn của một iđêan, và Chương 4 chứng minh nó. Ta có thể thấy nó trong ví dụ: $400 = (-4)^2 \cdot 25$, $400 = 5^2 \cdot 16$ và $400 = (-20)^2 \cdot 1$.

::: check chk:nrmd-composite
1. Tìm một cơ sở nguyên và biệt thức của $\mathbb{Q}(\sqrt5, \sqrt{13})$.
2. Tìm biệt thức của $\mathbb{Q}(\sqrt[3]{2}, \sqrt5)$.
3. Vì sao định lý không cho các số nguyên của $\mathbb{Q}(i, \sqrt3)$ từ $\mathbb{Q}(i)$ và $\mathbb{Q}(\sqrt3)$? Hai trường con nào cho điều đó?
:::
