---
title: "Các hệ quả"
source: content/A7-commutative-algebra/07-principal-ideal-theorem/06-kpit-consequences.md
source_hash: "581ac362"
translator: agent
reviewed_by: ""
---

## Một tiêu chuẩn phân tích duy nhất

Trong một miền phân tích duy nhất, một iđêan nguyên tố khác không $\mathfrak{p}$ chứa một phần tử bất khả quy $p$, và $(p)$ là một iđêan nguyên tố nằm trong $\mathfrak{p}$. Nếu $\mathfrak{p}$ có độ cao $1$ thì $(p) = \mathfrak{p}$. Định lý iđêan chính cho chiều ngược lại với các miền Noether.

::: proposition prop:kpit-ufd (Phân tích duy nhất qua các iđêan nguyên tố có độ cao một)
Một miền Noether $A$ là miền phân tích duy nhất khi và chỉ khi mọi iđêan nguyên tố có độ cao $1$ trong $A$ đều là iđêan chính.
:::

::: lean prop:kpit-ufd
:::

Chứng minh là @exr:kpit-ufd. Với chiều ngược lại, như bài tập chứng tỏ, mọi phần tử khác không và không khả nghịch của một miền Noether là tích của các phần tử bất khả quy. Vậy cho $a$ là một phần tử bất khả quy và $\mathfrak{p}$ là một iđêan nguyên tố tối tiểu trên $(a)$. Khi đó $\mathfrak{p}$ có độ cao $1$ theo @prop:kpit-principal-prime, nên $\mathfrak{p} = (p)$. Bây giờ $p$ chia hết $a$, và $a$ bất khả quy, nên $(a) = (p)$ là nguyên tố. A4, @prop:ufd-prime-criterion hoàn tất chứng minh.

::: example ex:kpit-cone-not-ufd (Nón không phải miền phân tích duy nhất)
Cho $A = k[x, y, z, w]/(xw - yz)$ là vành của @ex:kpit-quadric-cone, và $\mathfrak{m} = (x, y, z, w)$. Iđêan nguyên tố $\mathfrak{p} = (x, y)$ của $A$ có độ cao $1$. Nó không phải iđêan chính. Quan hệ $xw - yz$ có bậc $2$, nên các dạng bậc $1$ trong $A$ lập thành một không gian với cơ sở $x, y, z, w$. Các dạng nằm trong $\mathfrak{p}$ lập thành mặt phẳng sinh bởi $x$ và $y$, còn $\mathfrak{m}\mathfrak{p}$ không có phần tử khác không nào bậc dưới $2$. Vậy $\mathfrak{p}/\mathfrak{m}\mathfrak{p}$ có chiều ít nhất $2$ trên $k$, và $\mathfrak{p}$ cần hai phần tử sinh. Do tính đối xứng, $(x, z)$ cũng không phải iđêan chính. Theo @prop:kpit-ufd, $A$ không phải miền phân tích duy nhất. Thật vậy $x \cdot w = y \cdot z$.
:::

## Chiều của một vành đa thức

Với một iđêan nguyên tố $\mathfrak{p}$ của một vành $A$, iđêan $\mathfrak{p}[x] = \mathfrak{p} A[x]$ gồm các đa thức có hệ số trong $\mathfrak{p}$ là nguyên tố, vì $A[x]/\mathfrak{p}[x] \cong (A/\mathfrak{p})[x]$ là một miền nguyên. Co của nó về $A$ là $\mathfrak{p}$.

::: theorem thm:kpit-polynomial (Chiều của một vành đa thức)
Với một vành Noether $A$, ta có $\dim A[x] = \dim A + 1$.
:::

::: proof
*Cận dưới.* Một xích $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_r$ các iđêan nguyên tố của $A$ cho xích
$$ \mathfrak{p}_0[x] \subsetneq \dots \subsetneq \mathfrak{p}_r[x] \subsetneq \mathfrak{p}_r[x] + (x) $$
trong $A[x]$. Iđêan cuối là nguyên tố, vì thương là $A/\mathfrak{p}_r$. Vậy $\dim A[x] \ge \dim A + 1$. Phần này đúng với mọi vành.

*Cận trên.* Cho $\mathfrak{Q}$ là một iđêan nguyên tố của $A[x]$ và $\mathfrak{p} = \mathfrak{Q} \cap A$. Ta chứng tỏ $\operatorname{ht}(\mathfrak{Q}) \le \operatorname{ht}(\mathfrak{p}) + 1$, từ đó có cận trên. Cho $S = A \setminus \mathfrak{p}$. Khi đó $S^{-1}(A[x]) = A_{\mathfrak{p}}[x]$, và $\mathfrak{Q}$ không giao với $S$. Theo @thm:lclz-prime-correspondence, địa phương hóa tại $S$ bảo toàn các iđêan nguyên tố nằm trong $\mathfrak{Q}$ và nằm trong $\mathfrak{p}$, nên nó bảo toàn cả hai độ cao. Vậy ta có thể giả sử $A$ là vành địa phương với iđêan tối đại $\mathfrak{p}$. Khi đó $k = A/\mathfrak{p}$ là một trường, và $d = \operatorname{ht}(\mathfrak{p})$ hữu hạn theo @cor:kpit-local-finite.

Theo @thm:kpit-converse, phần 2, có $a_1, \dots, a_d$ sao cho $\mathfrak{p}$ là iđêan nguyên tố duy nhất chứa $J = (a_1, \dots, a_d)$. Cho $\mathfrak{q}$ là một iđêan nguyên tố của $A[x]$ với $J A[x] \subseteq \mathfrak{q} \subseteq \mathfrak{Q}$. Khi đó $J \subseteq \mathfrak{q} \cap A \subseteq \mathfrak{p}$, nên $\mathfrak{q} \cap A = \mathfrak{p}$ và $\mathfrak{q} \supseteq \mathfrak{p}[x]$.

Nếu $\mathfrak{Q} = \mathfrak{p}[x]$, điều này chứng tỏ $\mathfrak{Q}$ là tối tiểu trên $J A[x]$. Vành $A[x]$ là Noether theo A4, @thm:noeth-hilbert-basis, nên $\operatorname{ht}(\mathfrak{Q}) \le d$ theo @thm:kpit-height. Trái lại, $\mathfrak{Q}/\mathfrak{p}[x]$ là một iđêan nguyên tố khác không của $A[x]/\mathfrak{p}[x] \cong k[x]$. Nó được sinh bởi lớp của một $f \in \mathfrak{Q}$ nào đó, nên $\mathfrak{Q} = \mathfrak{p}[x] + (f)$. Một iđêan nguyên tố $\mathfrak{q}$ như trên mà chứa $f$ thì chứa $\mathfrak{p}[x] + (f) = \mathfrak{Q}$. Vậy $\mathfrak{Q}$ là tối tiểu trên $(a_1, \dots, a_d, f)$, và $\operatorname{ht}(\mathfrak{Q}) \le d + 1$ theo @thm:kpit-height.
:::

::: lean thm:kpit-polynomial
:::

Bằng quy nạp, $\dim A[x_1, \dots, x_n] = \dim A + n$. Với một trường, đây lại là khẳng định đầu tiên trong phần 1 của @cor:nlst-polynomial-dimension, giờ không cần đến bậc siêu việt. Với $A = \mathbb{Z}$ ta được $\dim \mathbb{Z}[x_1, \dots, x_n] = n + 1$, mở rộng @prop:prsp-dim-zx.

::: check chk:kpit-consequences
1. Dùng @prop:kpit-ufd để chứng tỏ một miền iđêan chính là một miền phân tích duy nhất.
2. Tìm một xích có độ dài $3$ trong $\mathbb{Z}[x, y]$ theo cách làm ở phần cận dưới của chứng minh.
:::
