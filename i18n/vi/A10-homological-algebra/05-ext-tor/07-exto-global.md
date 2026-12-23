---
title: "Chiều toàn cục"
source: content/A10-homological-algebra/05-ext-tor/07-exto-global.md
source_hash: "0edcdf44"
translator: agent
reviewed_by: ""
---

## Một con số cho một vành

Các giải thức mà một vành cần dài đến đâu? Theo @prop:exto-dimension hai điều kiện “$\operatorname{pd} M \leq n$ với mọi $M$” và “$\operatorname{id} N \leq n$ với mọi $N$” đều nói rằng $\operatorname{Ext}_R^{n+1}$ là $0$ trên mọi cặp môđun. Vậy hai cận trên đúng trong định nghĩa tiếp theo bằng nhau.

::: definition def:exto-global-dimension (Chiều toàn cục) {lean="none: Mathlib không có chiều toàn cục của một vành"}
**Chiều toàn cục** của một vành $R \neq 0$ là
$$ \operatorname{gl.dim} R = \sup_M \operatorname{pd} M = \sup_N \operatorname{id} N \in \{0, 1, 2, \dots, \infty\} , $$ {#eq:exto-global-dimension}
trong đó $M$ và $N$ chạy qua các $R$-môđun trái.
:::

Ta dùng các môđun trái trong toàn bộ mục này.

::: example ex:exto-global (Các giá trị nhỏ)
1. $\operatorname{gl.dim} R = 0$ đúng khi mọi môđun là xạ ảnh, tức là khi $R$ nửa đơn (@thm:ssm-ring-modules).
2. Một miền iđêan chính không là một trường có chiều toàn cục $1$. Theo @cor:exto-pid nó không quá $1$. Với $a \neq 0$ không khả nghịch, môđun $R/(a)$ có xoắn, nên nó không là xạ ảnh.
3. $\operatorname{gl.dim} \mathbb{Z}/4 = \infty$ theo @ex:exto-tor-z4, và $\operatorname{gl.dim} k[x]/(x^2) = \infty$ theo @ex:exto-algebras.
:::

Auslander đã chứng minh rằng các môđun cyclic là đủ.

::: theorem thm:exto-cyclic-test (Bài kiểm tra của Auslander) {lean="none: phát biểu dùng chiều toàn cục của một vành, mà Mathlib không có"}
$\operatorname{gl.dim} R = \sup_I \operatorname{pd}(R/I)$, trong đó $I$ chạy qua các iđêan trái của $R$.
:::

::: proof
Vế phải không quá vế trái. Cho nó là $n < \infty$, và cho $N$ là một môđun. Lấy một dãy khớp
$$ 0 \to N \to I^0 \to \cdots \to I^{n-1} \to C \to 0 $$
với các $I^j$ nội xạ, và $C = N$ nếu $n = 0$. Phép dịch chuyển số chiều cho $\operatorname{Ext}_R^1(R/I, C) \cong \operatorname{Ext}_R^{n+1}(R/I, N) = 0$ với mỗi iđêan trái $I$. Theo @eq:exto-ext-long-first phép hạn chế $\operatorname{Hom}_R(R, C) \to \operatorname{Hom}_R(I, C)$ là toàn ánh. Vậy $C$ là nội xạ theo tiêu chuẩn Baer (@thm:injf-baer), và $\operatorname{id} N \leq n$.
:::

## Các vành đa thức

::: theorem thm:exto-polynomial-ring (Chiều toàn cục của một vành đa thức) {lean="none: phát biểu dùng chiều toàn cục của một vành, mà Mathlib không có"}
Cho $R \neq 0$ là một vành. Khi đó $\operatorname{gl.dim} R[x] = \operatorname{gl.dim} R + 1$, trong đó $\infty + 1 = \infty$.
:::

::: proof
*Một giải thức ngắn.* Với một $R$-môđun $L$ các phần tử của $R[x] \otimes_R L$ là các tổng $\sum_j x^j \otimes m_j$. Vành $R[x]$ là tự do khi xem là một $R$-môđun phải. Vậy một giải thức xạ ảnh của $L$ trên $R$ cho một giải thức xạ ảnh của $R[x] \otimes_R L$ trên $R[x]$, và theo @thm:chcx-adjunction
$$ \operatorname{Ext}_{R[x]}^i(R[x] \otimes_R L, X) \cong \operatorname{Ext}_R^i(L, X) $$ {#eq:exto-induced}
với mọi $R[x]$-môđun $X$. Bây giờ cho $M$ là một $R[x]$-môđun. Dãy
$$ 0 \to R[x] \otimes_R M \xrightarrow{\ \varphi\ } R[x] \otimes_R M \to M \to 0, \qquad \varphi(f \otimes m) = fx \otimes m - f \otimes xm , $$ {#eq:exto-characteristic}
với $f \otimes m \mapsto fm$ ở bên phải, là khớp. Thật vậy $\varphi(\sum_j x^j \otimes m_j) = \sum_j x^j \otimes (m_{j-1} - xm_j)$ với $m_{-1} = 0$. Nếu tổng này là $0$ và $m_r$ là số hạng khác $0$ cuối cùng, thì hệ số $m_r$ của $x^{r+1}$ là $0$, một mâu thuẫn. Vậy $\varphi$ là đơn ánh. Modulo ảnh của $\varphi$ ta có $x^j \otimes m \equiv 1 \otimes x^jm$. Vậy một phần tử $\sum_j x^j \otimes m_j$ đồng dư với $1 \otimes \sum_j x^jm_j$, và nó nằm trong ảnh nếu $\sum_j x^jm_j = 0$.

*Không quá $n + 1$.* Cho $\operatorname{gl.dim} R = n$. Theo @eq:exto-induced $\operatorname{Ext}_{R[x]}^i(R[x] \otimes_R M, X) = 0$ với $i > n$. Dãy khớp dài của @eq:exto-characteristic cho $\operatorname{Ext}_{R[x]}^{n+2}(M, X) = 0$ với mọi $M$ và $X$.

*Ít nhất $n + 1$.* Cho $L$ và $X$ là các $R$-môđun với $\operatorname{Ext}_R^n(L, X) \neq 0$. Cho $x$ tác động như $0$ lên cả hai. Với $M = L$ ánh xạ $\varphi$ là phép nhân với $x$. Phần tử $x$ nằm trong tâm của $R[x]$, nên $\varphi$ tác động lên $\operatorname{Ext}_{R[x]}^i(R[x] \otimes_R L, X)$ theo cùng cách như phép nhân với $x$ trên $X$, và phép nhân này là $0$. Vậy dãy khớp dài tách thành các dãy khớp ngắn
$$ 0 \to \operatorname{Ext}_R^{i}(L, X) \to \operatorname{Ext}_{R[x]}^{i+1}(L, X) \to \operatorname{Ext}_R^{i+1}(L, X) \to 0 . $$
Với $i = n$ ta được $\operatorname{Ext}_{R[x]}^{n+1}(L, X) \neq 0$. Nếu $\operatorname{gl.dim} R = n$ hữu hạn, các $L$ và $X$ như vậy tồn tại. Nếu nó là $\infty$, chúng tồn tại với $n$ lớn tùy ý.
:::

Vậy $\operatorname{gl.dim} k[x_1, \dots, x_n] = n$ với một trường $k$, và $\operatorname{gl.dim} \mathbb{Z}[x_1, \dots, x_n] = n + 1$.

::: proposition prop:exto-morita (Tính bất biến Morita) {lean="none: phát biểu dùng tương đương Morita của các vành, mà Mathlib không có"}
Các vành có các phạm trù môđun tương đương có cùng chiều toàn cục. Nói riêng, $\operatorname{gl.dim} M_r(R) = \operatorname{gl.dim} R$ với $r \geq 1$.
:::

::: proof
Một tương đương của các phạm trù giữ các dãy khớp và các vật xạ ảnh (@thm:mrt-keeps). Vậy nó giữ các giải thức xạ ảnh và độ dài của chúng. Các vành $R$ và $M_r(R)$ tương đương theo @thm:mrt-matrix.
:::

::: check chk:exto-global
1. Tìm chiều toàn cục của $\mathbb{Z}[x]$, của $\mathbb{Q} \times \mathbb{Q}$ và của $M_3(\mathbb{Z})$.
2. Nêu một môđun trên $k[x, y]$ có chiều xạ ảnh $1$.
3. Vì sao $\operatorname{gl.dim} k[x]/(x^2) = \infty$ không mâu thuẫn với $\operatorname{gl.dim} k[x] = 1$?
:::
