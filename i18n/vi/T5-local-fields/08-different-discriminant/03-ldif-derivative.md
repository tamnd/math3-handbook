---
title: "Đạo hàm"
source: content/T5-local-fields/08-different-discriminant/03-ldif-derivative.md
source_hash: "a3a8c7c8"
translator: agent
reviewed_by: ""
---

Trong tiếng Anh, iđêan sai phân có tên là *different*, và tên này đến từ hiệu của các nghiệm. Khi $\mathcal{O}_K = \mathbb{Z}[a]$ trong một trường số $K$, iđêan sai phân sinh bởi $f'(a)$, trong đó $f$ là đa thức tối tiểu của $a$ (@prop:ramk-different-derivative). Trong trường hợp địa phương, tình hình còn tốt hơn, vì hầu như luôn luôn chỉ cần một phần tử sinh.

::: proposition prop:ldif-derivative (Iđêan sai phân và đạo hàm)
Cho $x \in \mathcal{O}_L$ với $L = K(x)$, và gọi $g(X)$ là đa thức tối tiểu của $x$ trên $K$.

1. Ta luôn có $g'(x) \in \mathfrak{D}_{L/K}$.
2. Ta có $\mathfrak{D}_{L/K} = g'(x)\mathcal{O}_L$ khi và chỉ khi $\mathcal{O}_L = \mathcal{O}_K[x]$.
:::

::: proof
Đặt $R = \mathcal{O}_K[x]$, với cơ sở $1, x, \dots, x^{n - 1}$ trên $\mathcal{O}_K$, và $v_j = \frac{x^j}{g'(x)}$ với $0 \leq j < n$. Các nghiệm của $g(X)$ đôi một khác nhau, vì $L/K$ tách được. Do đó phép tính bằng phân thức đơn giản trong @eq:ramk-euler vẫn đúng ở đây: $\operatorname{Tr}_{L/K}(x^iv_j)$ bằng $0$ khi $i + j < n - 1$, bằng $1$ khi $i + j = n - 1$, và thuộc $\mathcal{O}_K$ khi $i + j \geq n$. Ma trận của các vết này có các phần tử thuộc $\mathcal{O}_K$ và có định thức $\pm1$. Gọi $R^\vee$ là tập các $y \in L$ sao cho $\operatorname{Tr}_{L/K}(yR) \subseteq \mathcal{O}_K$. Như trong chứng minh của @prop:ramk-different-derivative, ta suy ra rằng các $v_j$ là một cơ sở của $R^\vee$. Do đó
$$ R^\vee = g'(x)^{-1}R . $$ {#eq:ldif-dual-order}

*Phần 1.* Từ $R \subseteq \mathcal{O}_L$, ta được $\mathcal{O}_L^\vee \subseteq R^\vee = g'(x)^{-1}R \subseteq g'(x)^{-1}\mathcal{O}_L$. Do đó $g'(x)\mathcal{O}_L^\vee \subseteq \mathcal{O}_L$, và điều này có nghĩa là $g'(x) \in \mathfrak{D}_{L/K}$.

*Phần 2.* Nếu $R = \mathcal{O}_L$ thì @eq:ldif-dual-order trở thành $\mathcal{O}_L^\vee = g'(x)^{-1}\mathcal{O}_L$. Ngược lại, giả sử $\mathfrak{D}_{L/K} = g'(x)\mathcal{O}_L$. Khi đó $g'(x)^{-1}\mathcal{O}_L = \mathcal{O}_L^\vee \subseteq g'(x)^{-1}R$, nên $\mathcal{O}_L \subseteq R$.
:::

::: lean prop:ldif-derivative
:::

Nếu $\ell/k$ tách được thì có một $x$ sao cho $\mathcal{O}_L = \mathcal{O}_K[x]$, theo @thm:lrmg-monogenic. Vậy một đạo hàm là đủ để tính iđêan sai phân. Với một trường địa phương, điều này luôn làm được. Gọi $x = x_1, x_2, \dots, x_n$ là các nghiệm của $g(X)$ trong $\bar K$. Khi đó $g'(x) = \prod_{i \geq 2}(x - x_i)$, và
$$ d(L/K) = v_L(g'(x)) = \sum_{i = 2}^n v_L(x - x_i) . $$ {#eq:ldif-distances}
Số mũ $d(L/K)$ lớn khi các phần tử liên hợp của phần tử sinh nằm gần nó.

::: example ex:ldif-zeta-nine (Các căn bậc chín của đơn vị)
Xét $L = \mathbb{Q}_3(\zeta)$ với $\zeta$ có cấp $9$. Theo @thm:lunr-cyclotomic, $\mathcal{O}_L = \mathbb{Z}_3[\zeta]$. Đa thức tối tiểu là $g(X) = X^6 + X^3 + 1$. Do đó
$$ g'(\zeta) = 6\zeta^5 + 3\zeta^2 = 3\zeta^2(2\zeta^3 + 1) . $$
Ở đây $(2\zeta^3 + 1)^2 = 4\zeta^6 + 4\zeta^3 + 1 = -3$. Vì $v_L(3) = 6$, ta được $d(L/\mathbb{Q}_3) = 6 + 3 = 9$, và $\mathfrak{d}_{L/\mathbb{Q}_3} = 3^9\mathbb{Z}_3$.

Tính theo các khoảng cách, ta cũng được số này. Khi $a = 2, 5, 8$, hiệu $\zeta - \zeta^a$ có định giá $1$, và khi $a = 4, 7$, nó có định giá $3$ (@ex:lrmg-zeta-nine, @fig:ldif-derivative). Tổng là $1 + 1 + 1 + 3 + 3 = 9$.
:::

::: figure fig:ldif-derivative {fig=t5-ldif-derivative width=0.95}
Các khoảng cách từ $\zeta$ đến các phần tử liên hợp của nó, với $\zeta$ có cấp $9$ trên $\mathbb{Q}_3$ và với $\zeta$ có cấp $8$ trên $\mathbb{Q}_2$. Một phần tử liên hợp trong đĩa nhỏ hơn thì gần $\zeta$ hơn. Các số ghi trong hình là định giá của các hiệu. Tổng của chúng, $9$ và $8$, là số mũ của iđêan sai phân.
:::

::: example ex:ldif-seven-quadratic (Các mở rộng bậc hai của $\mathbb{Q}_2$)
Các phần tử sinh và các đa thức của chúng nằm trong bảng của @sec:lunr-opening. Với $x^2 - x - 1$, đạo hàm tại nghiệm $\omega$ là $2\omega - 1 = \sqrt5$, một phần tử khả nghịch. Vậy $\mathbb{Q}_2(\sqrt5)$ có số mũ $0$. Khi $c = 3$ và $c = 7$, đạo hàm của $x^2 - c$ là $2\sqrt c$, với định giá $2$. Khi $c = 2, 6, 10, 14$, đạo hàm cũng là $2\sqrt c$, nhưng bây giờ $\sqrt c$ là một phần tử đơn trị hóa, và định giá bằng $3$. Vậy bảy trường này có các số mũ
$$ 0, \quad 2, 2, \quad 3, 3, 3, 3 . $$
Trong mọi trường hợp, $f \cdot d$ là số mũ của biệt thức của đa thức.

Đa thức $x^2 - 5$ có đạo hàm $2\sqrt5$ tại nghiệm $\sqrt5$, với định giá $1$ trong trường không phân nhánh. Vậy đạo hàm này là một phần tử của $\mathfrak{D} = \mathcal{O}_L$ nhưng không sinh ra iđêan này. Theo phần 2 của mệnh đề, $\mathbb{Z}_2[\sqrt5]$ không phải là toàn bộ vành $\mathcal{O}_L$.
:::

## Khi nào iđêan sai phân là tầm thường?

Định lý sau đây là dạng địa phương của định lý Dedekind: một số nguyên tố phân nhánh khi và chỉ khi nó là ước của biệt thức (@thm:ramk-discriminant). Định lý này không cần giả thiết nào về $\ell/k$, vì *không phân nhánh* có nghĩa là $e = 1$ và $\ell/k$ tách được.

::: theorem thm:ldif-unramified (Mở rộng không phân nhánh)
Với một mở rộng hữu hạn tách được $L/K$, các phát biểu sau tương đương: $L/K$ không phân nhánh; $d(L/K) = 0$; $\mathfrak{d}_{L/K} = \mathcal{O}_K$.
:::

::: proof
Hai phát biểu cuối tương đương theo phần 1 của @prop:ldif-rules.

Đặt $V = \mathcal{O}_L/\pi\mathcal{O}_L$. Đây là một không gian vectơ $n$ chiều trên $k$ và cũng là một vành. Với $x \in \mathcal{O}_L$, xét ma trận của phép nhân với $x$ trong một cơ sở của $\mathcal{O}_L$ trên $\mathcal{O}_K$. Modulo $\pi$, nó trở thành ma trận của phép nhân với lớp $\bar x$ trên $V$. Do đó lớp của $\operatorname{Tr}_{L/K}(x)$ là vết $\operatorname{Tr}_V(\bar x)$ của phép nhân này. Vậy $\mathfrak{d}_{L/K} = \mathcal{O}_K$ khi và chỉ khi dạng $\operatorname{Tr}_V(yz)$ trên $V$ không suy biến.

*Giả sử $e > 1$.* Lớp $y$ của $\Pi$ khác $0$ trong $V$, và $y^e = 0$. Do đó phép nhân với $yz$ là lũy linh với mọi $z \in V$, và vết của nó bằng $0$. Vậy dạng này suy biến.

*Giả sử $e = 1$.* Khi đó $V = \ell$. Nếu $\ell/k$ tách được thì dạng này không suy biến theo A7, @lem:intx-trace-form. Bây giờ giả sử $\ell/k$ không tách được, và gọi $p$ là đặc số của các trường này. Ta chứng tỏ rằng vết của mọi $y \in \ell$ bằng $0$. Vết này bằng $[\ell : k(y)]$ nhân với vết của $y$ đối với $k(y)/k$. Nếu $y$ tách được trên $k$ thì $\ell/k(y)$ không tách được, và $p$ là ước của bậc của mở rộng đó. Nếu $y$ không tách được trên $k$ thì đa thức tối tiểu của nó là một đa thức theo $X^p$. Do đó hệ số thứ hai của đa thức này bằng $0$, và vết là số đối của hệ số đó. Vậy dạng này bằng $0$.
:::

::: lean thm:ldif-unramified
:::

::: check chk:ldif-derivative
1. Tìm $d(L/\mathbb{Q}_5)$ khi $L = \mathbb{Q}_5(\sqrt[3]5)$ từ một đạo hàm.
2. Gọi $\zeta$ là một căn của đơn vị có cấp $p$. Dùng @eq:ldif-distances, chứng tỏ rằng $d(\mathbb{Q}_p(\zeta)/\mathbb{Q}_p) = p - 2$.
3. Đa thức $x^2 + x + 1$ và đa thức $x^2 + 3$ có cùng trường phân rã trên $\mathbb{Q}_2$. Với đa thức nào thì đạo hàm sinh ra iđêan sai phân?
:::
