---
title: Định lý cơ sở Hilbert
source: content/A4-rings/11-noetherian-rings/03-noeth-hilbert.md
source_hash: "674a8e98"
translator: agent
reviewed_by: ""
---

## Các iđêan hệ số cao nhất

Cho $R$ là một vành và $I$ là một iđêan của $R[x]$. Một đa thức khác không $f = a_d x^d + \dots + a_0$ với $a_d \neq 0$ có bậc $d$ và *hệ số cao nhất* $a_d$. Với mỗi $d \geq 0$, đặt
$$ L_d(I) = \{ 0 \} \cup \{ \text{hệ số cao nhất của các đa thức trong } I \text{ có bậc } d \} . $$

::: lemma lem:noeth-leading (Các iđêan hệ số cao nhất)
Mỗi $L_d(I)$ là một iđêan của $R$, và $L_0(I) \subseteq L_1(I) \subseteq L_2(I) \subseteq \cdots$.
:::

::: proof
Cho $a, b \in L_d(I)$ và $r \in R$. Nếu $a$ và $b$ khác $0$, chọn $f, g \in I$ bậc $d$ có hệ số cao nhất là $a$ và $b$. Đa thức $f - g$ nằm trong $I$, và hệ số của $x^d$ trong nó là $a - b$. Nếu $a - b \neq 0$, thì $f - g$ có bậc $d$ và hệ số cao nhất $a - b$, nên $a - b \in L_d(I)$. Nếu $a - b = 0$, thì cũng có $a - b \in L_d(I)$. Các trường hợp $a = 0$ hoặc $b = 0$ cũng vậy, với $0$ thay cho $f$ hoặc $g$. Tương tự, $rf \in I$ có hệ số của $x^d$ là $ra$, nên $ra \in L_d(I)$. Vậy $L_d(I)$ là một iđêan. Nếu $f \in I$ có bậc $d$ và hệ số cao nhất $a$, thì $xf \in I$ có bậc $d + 1$ và cùng hệ số cao nhất. Vậy $L_d(I) \subseteq L_{d+1}(I)$.
:::

::: lean lem:noeth-leading
:::

::: example ex:noeth-leading (Hệ số cao nhất trong các số nguyên)
Cho $I = (4, 2x + 2, x^2 + 3)$ trong $\mathbb{Z}[x]$. Ta tìm các iđêan $L_d(I)$ đầu tiên. Đồng cấu $\mathbb{Z}[x] \to \mathbb{Z}/4$ với $x \mapsto 1$ triệt tiêu ba phần tử sinh, nên nó triệt tiêu $I$. Do đó một hằng số $c$ trong $I$ thỏa $c \equiv 0$ modulo $4$, và $L_0(I) = (4)$. Đa thức $2x + 2$ cho $2 \in L_1(I)$. Nếu $x + c$ nằm trong $I$, thì ảnh $x + c$ của nó trong $\mathbb{F}_2[x]$ sẽ nằm trong ảnh của $I$, là iđêan $(x^2 + 1) = ((x + 1)^2)$ của $\mathbb{F}_2[x]$. Một đa thức bậc $1$ không phải là bội của $(x + 1)^2$. Vậy $L_1(I) = (2)$. Cuối cùng, $x^2 + 3$ cho $1 \in L_2(I)$, và $L_d(I) = (1)$ với $d \geq 2$. Dây chuyền là
$$ (4) \subsetneq (2) \subsetneq (1) = (1) = \cdots , $$
như @fig:noeth-leading cho thấy.
:::

::: figure fig:noeth-leading {fig=a4-noeth-leading width=0.85}
Các iđêan hệ số cao nhất $L_d(I)$ của $I = (4, 2x + 2, x^2 + 3)$ trong $\mathbb{Z}[x]$. Hàng $d$ đánh dấu các số nguyên từ $-8$ đến $8$ nằm trong $L_d(I)$, và bên phải hàng là một đa thức của $I$ bậc $d$ có hệ số cao nhất dương nhỏ nhất. Dây chuyền tăng từ $(4)$ lên $(2)$ rồi lên $(1)$, và sau đó dừng ở $(1)$.
:::

## Định lý

Định lý tiếp theo là **định lý cơ sở Hilbert**. Nó nói rằng điều kiện dây chuyền truyền từ $R$ sang $R[x]$.

::: theorem thm:noeth-hilbert-basis (Định lý cơ sở Hilbert)
Nếu $R$ là một vành Noether, thì $R[x]$ là một vành Noether.
:::

::: proof
Cho $I$ là một iđêan của $R[x]$. Ta chứng minh $I$ hữu hạn sinh. Theo @lem:noeth-leading, các iđêan $L_d = L_d(I)$ tạo thành một dây chuyền tăng trong $R$. Nó dừng, vì $R$ là vành Noether: có một $N$ với $L_d = L_N$ với mọi $d \geq N$. Mỗi iđêan $L_0, \dots, L_N$ đều hữu hạn sinh. Với mỗi $d \leq N$, chọn các đa thức $f_{d,1}, \dots, f_{d,k_d}$ trong $I$ bậc $d$ có các hệ số cao nhất sinh ra $L_d$. Cho $J$ là iđêan sinh bởi tất cả các $f_{d,j}$, gồm hữu hạn đa thức. Khi đó $J \subseteq I$.

Ta chứng minh mọi $f \in I$ nằm trong $J$, bằng quy nạp theo bậc của $f$. Nếu $f = 0$, thì $f \in J$. Cho $f \neq 0$ có bậc $e$ và hệ số cao nhất $a$, và giả sử mọi đa thức của $I$ có bậc nhỏ hơn $e$ đều nằm trong $J$. Đặt $d = \min(e, N)$. Khi đó $a \in L_e = L_d$, nên $a = r_1 c_1 + \dots + r_k c_k$ với $r_j \in R$, trong đó $c_j$ là hệ số cao nhất của $f_{d,j}$ và $k = k_d$. Đa thức
$$ g = f - x^{e - d} (r_1 f_{d,1} + \dots + r_k f_{d,k}) $$
nằm trong $I$. Đa thức bị trừ có bậc không quá $e$, và hệ số của $x^e$ trong nó là $r_1 c_1 + \dots + r_k c_k = a$. Vậy hạng tử $a x^e$ triệt tiêu, và $g$ bằng $0$ hoặc có bậc nhỏ hơn $e$. Theo giả thiết quy nạp, $g \in J$. Vậy $f = g + x^{e - d}(\dots)$ nằm trong $J$. Do đó $I = J$ hữu hạn sinh.
:::

::: lean thm:noeth-hilbert-basis
:::

Trong @ex:noeth-leading, ta có thể lấy $N = 2$, và chứng minh trả lại các phần tử sinh $4$, $2x + 2$ và $x^2 + 3$. Chứng minh cho thấy nhiều hơn phát biểu. Nếu mọi iđêan của $R$ có không quá $s$ phần tử sinh, chứng minh không chặn được số phần tử sinh của một iđêan của $R[x]$: ta được $k_0 + \dots + k_N$ phần tử sinh, và $N$ phụ thuộc vào $I$.

Chứng minh không phải là một phép dựng. Nó không cho biết cách tìm $N$ hay các đa thức $f_{d,j}$ từ một mô tả vô hạn cho trước của $I$. Trên một trường, cơ sở Gröbner và thuật toán Buchberger làm cho nó trở nên kiến thiết. Kệ tính toán trình bày chúng, và @sec:noeth-dickson đi bước đầu tiên.

## Đa thức nhiều biến

::: corollary cor:noeth-polynomials (Vành đa thức là vành Noether)
Nếu $R$ là vành Noether, thì $R[x_1, \dots, x_n]$ cũng vậy. Đặc biệt, $F[x_1, \dots, x_n]$ với một trường $F$ và $\mathbb{Z}[x_1, \dots, x_n]$ là vành Noether, và mọi thương của các vành này cũng vậy.
:::

::: proof
Vành $R[x_1, \dots, x_n]$ là $R[x_1, \dots, x_{n-1}][x_n]$, một vành đa thức một biến trên một vành đa thức $n - 1$ biến. Dùng @thm:noeth-hilbert-basis và quy nạp theo $n$. Các trường và $\mathbb{Z}$ là vành Noether theo @prop:noeth-pid, và các thương là vành Noether theo @prop:noeth-quotient.
:::

::: lean cor:noeth-polynomials
:::

Các vành thu được từ một vành Noether $R$ bằng cách ghép thêm hữu hạn phần tử thuộc loại này. Cho $S$ là một vành có một đồng cấu $R \to S$, và cho $s_1, \dots, s_n \in S$ sao cho mọi phần tử của $S$ là một đa thức theo $s_1, \dots, s_n$ với hệ số trong ảnh của $R$. Ta nói $S$ là một *đại số hữu hạn sinh* trên $R$. Đồng cấu $R[x_1, \dots, x_n] \to S$ gửi $x_i$ tới $s_i$ là toàn ánh, nên $S$ là một thương của $R[x_1, \dots, x_n]$, và $S$ là vành Noether.

::: example ex:noeth-algebras (Đại số hữu hạn sinh)
1. $\mathbb{Z}[i] \cong \mathbb{Z}[x]/(x^2 + 1)$ và $\mathbb{Z}[\sqrt{-5}] \cong \mathbb{Z}[x]/(x^2 + 5)$ là vành Noether.
2. $\mathbb{Z}[\tfrac12]$ được sinh trên $\mathbb{Z}$ bởi $\tfrac12$, và $\mathbb{Z}[\tfrac12] \cong \mathbb{Z}[x]/(2x - 1)$. Nó là vành Noether, dù nó không hữu hạn sinh như một $\mathbb{Z}$-môđun.
3. Vành $\mathbb{C}[x, y]/(y^2 - x^3)$ các hàm đa thức trên đường cong $y^2 = x^3$ là vành Noether.
4. $\mathbb{Q}$ không phải là một đại số hữu hạn sinh trên $\mathbb{Z}$: hữu hạn phân số chỉ có hữu hạn số nguyên tố ở mẫu số, và các đa thức theo chúng không có số nguyên tố nào khác ở đó. Nhưng $\mathbb{Q}$ là một trường, nên nó là vành Noether. Hệ quả cho một điều kiện đủ, không phải điều kiện cần.
:::

Hilbert chứng minh định lý năm 1890, cho các dạng, tức các đa thức thuần nhất nhiều biến [@hilbert1890]. Mục đích của ông là lý thuyết bất biến, như phần ghi chú cuối chương kể lại.

::: check chk:noeth-hilbert
1. Với $I = (2x, x^2)$ trong $\mathbb{Z}[x]$, tìm $L_0(I)$, $L_1(I)$ và $L_2(I)$.
2. Vì sao $\mathbb{Z}[x, y]/(x^2 - y^3, xy - 1)$ là một vành Noether?
3. Trong chứng minh của @thm:noeth-hilbert-basis, vì sao ta cần các phần tử sinh của $L_d$ với mọi $d \leq N$, chứ không chỉ với $d = N$?
:::
