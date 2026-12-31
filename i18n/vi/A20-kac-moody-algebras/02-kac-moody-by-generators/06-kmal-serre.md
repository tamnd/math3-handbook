---
title: "Các hệ thức Serre và tính lũy linh địa phương"
source: content/A20-kac-moody-algebras/02-kac-moody-by-generators/06-kmal-serre.md
source_hash: "cc00f0eb"
translator: agent
reviewed_by: ""
---

Từ đây trở đi, $A$ là một ma trận Cartan suy rộng. Khi đó $\mathfrak{r}$ chứa các phần tử Serre, và do đó $\operatorname{ad} e_i$ và $\operatorname{ad} f_i$ lũy linh địa phương.

Với $i \neq j$, đặt $x_k = (\operatorname{ad} e_i)^k e_j$. Các phần tử $f_i, -\alpha_i^\vee, e_i$ thỏa $[-\alpha_i^\vee, f_i] = 2f_i$, $[-\alpha_i^\vee, e_i] = -2e_i$ và $[f_i, e_i] = -\alpha_i^\vee$, nên chúng tạo thành một bộ ba $\mathfrak{sl}_2$ với $f_i$ đóng vai trò của $e$ và $e_i$ đóng vai trò của $f$. Áp dụng @lem:sltw-commutation cho các toán tử $\operatorname{ad}$ trên $\mathfrak{g}(A)$ và cho $e_j$, dùng $[f_i, e_j] = 0$ và $[-\alpha_i^\vee, e_j] = -a_{ij} e_j$:
$$ [f_i, x_k] = -k\,(a_{ij} + k - 1)\, x_{k-1} \qquad (k \ge 1). $$ {#eq:kmal-string-general}
Đây là @eq:kmal-string của @sec:kmal-opening cho mọi ma trận.

::: example ex:kmal-serre-sl3 (Vì sao $[e_1, [e_1, e_2]]$ nằm trong $\mathfrak{r}$ với $\mathfrak{sl}_3$)
Cho $A = \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$ và $x = [e_1, [e_1, e_2]] = x_2$. Theo @eq:kmal-string-general, $[f_1, x] = -2(-1 + 1)x_1 = 0$. Tiếp theo, $\operatorname{ad} f_2$ giao hoán với $\operatorname{ad} e_1$, nên $[f_2, x] = [e_1, [e_1, -\alpha_2^\vee]] = [e_1, a_{21} e_1] = 0$. Trong $\mathfrak{g}(A)$, khi đó @lem:kmal-vacuum cho $x = 0$. Vậy trong $\tilde{\mathfrak{g}}(A)$, phần tử $x$ khác không, vì $\tilde{\mathfrak{n}}_+$ là tự do, nhưng nó nằm trong $\mathfrak{r}$.
:::

::: theorem thm:kmal-serre (Các hệ thức Serre đúng) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
Cho $A$ là một ma trận Cartan suy rộng. Trong $\mathfrak{g}(A)$, với mọi $i \neq j$,
$$ (\operatorname{ad} e_i)^{1 - a_{ij}}\, e_j = 0, \qquad (\operatorname{ad} f_i)^{1 - a_{ij}}\, f_j = 0. $$ {#eq:kmal-serre}
:::

::: proof
Đặt $m = 1 - a_{ij}$, một số nguyên dương, và $x = x_m$. Theo @lem:kmal-vacuum, chỉ cần chỉ ra rằng $[f_k, x] = 0$ với mọi $k$.

*Trường hợp $k \notin \{i, j\}$.* Khi đó $[f_k, e_i] = 0$, nên $\operatorname{ad} f_k$ giao hoán với $\operatorname{ad} e_i$, và $[f_k, x] = (\operatorname{ad} e_i)^m [f_k, e_j] = 0$.

*Trường hợp $k = j$.* Một lần nữa $\operatorname{ad} f_j$ giao hoán với $\operatorname{ad} e_i$, nên $[f_j, x] = -(\operatorname{ad} e_i)^m \alpha_j^\vee$. Ta có $[e_i, \alpha_j^\vee] = -a_{ji} e_i$ và $[e_i, e_i] = 0$. Nếu $m \ge 2$, điều này cho $(\operatorname{ad} e_i)^m \alpha_j^\vee = 0$. Nếu $m = 1$ thì $a_{ij} = 0$, nên $a_{ji} = 0$ theo @def:gcmx-generalized-cartan, và $[e_i, \alpha_j^\vee] = 0$.

*Trường hợp $k = i$.* Theo @eq:kmal-string-general, $[f_i, x_m] = -m(a_{ij} + m - 1)x_{m-1} = 0$, vì $a_{ij} + m - 1 = 0$.

Vậy $x = 0$. Phép đối hợp Chevalley biến $x$ thành $\pm(\operatorname{ad} f_i)^m f_j$, và ta được hệ thức thứ hai.
:::

Với $a_{ij} = 0$, hệ thức nói rằng $[e_i, e_j] = 0$. Định lý này là tốt nhất có thể: nếu $1 \le k \le -a_{ij}$ thì $a_{ij} + k - 1 < 0$, nên @eq:kmal-string-general và quy nạp từ $x_0 = e_j$ cho $x_k \neq 0$. Bậc $\alpha_j + k\alpha_i$ của đại số tự do $\tilde{\mathfrak{n}}_+$ được sinh bởi $x_k$. Thật vậy, lấy một móc của $e_{i_1}, \dots, e_{i_{k+1}}$ lồng về bên phải, với đúng một chữ $e_j$. Hai chữ trong cùng của nó phải là $e_i$ và $e_j$, nếu không thì móc bằng $0$. Vậy
$$ \operatorname{mult}(\alpha_j + k\alpha_i) = 1 \text{ với } 0 \le k \le -a_{ij}, \qquad \alpha_j + k\alpha_i \notin \Delta \text{ với } k > -a_{ij}. $$

Một ánh xạ tuyến tính $T$ trên một không gian vectơ $V$ là một **toán tử lũy linh địa phương** nếu với mỗi $v \in V$ có một $N$ sao cho $T^N v = 0$. Một ánh xạ [[nilpotent-operator|lũy linh]] trên một không gian hữu hạn chiều thì lũy linh địa phương. Trên $\mathbb{C}[t]$, đạo hàm $d/dt$ lũy linh địa phương, nhưng không có lũy thừa nào của nó bằng $0$.

::: proposition prop:kmal-locally-nilpotent (Tính lũy linh địa phương) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
Cho $A$ là một ma trận Cartan suy rộng. Các ánh xạ $\operatorname{ad} e_i$ và $\operatorname{ad} f_i$ lũy linh địa phương trên $\mathfrak{g}(A)$.
:::

::: proof
Vì $\operatorname{ad} e_i$ là một phép suy dẫn (@def:lalg-derivation), quy nạp theo $N$ cho công thức Leibniz
$$ (\operatorname{ad} e_i)^N [y, z] = \sum_{p=0}^{N} \binom{N}{p} \big[(\operatorname{ad} e_i)^p y,\ (\operatorname{ad} e_i)^{N-p} z\big]. $$
Nếu $(\operatorname{ad} e_i)^P y = 0$ và $(\operatorname{ad} e_i)^R z = 0$ thì với $N = P + R$, mọi số hạng đều triệt tiêu. Vậy tập các $y$ bị một lũy thừa nào đó của $\operatorname{ad} e_i$ triệt tiêu là một đại số con. Nó chứa các phần tử sinh: $(\operatorname{ad} e_i)\, e_i = 0$; $e_j$ với $j \neq i$ theo @thm:kmal-serre; $(\operatorname{ad} e_i)^2 h = 0$ với $h \in \mathfrak{h}$; $[e_i, f_j] = 0$ với $j \neq i$; và $(\operatorname{ad} e_i)^3 f_i = [e_i, [e_i, \alpha_i^\vee]] = -2[e_i, e_i] = 0$. Vậy nó là $\mathfrak{g}(A)$. Áp dụng $\omega$ để có kết quả cho $\operatorname{ad} f_i$.
:::

::: pitfall pit:kmal-serre-not-definition
Đừng định nghĩa $\mathfrak{g}(A)$ là thương của $\tilde{\mathfrak{g}}(A)$ cho iđêan sinh bởi các phần tử Serre. Iđêan ấy nằm trong $\mathfrak{r}$ theo @thm:kmal-serre, nhưng định lý không nói rằng nó là toàn bộ $\mathfrak{r}$. Với $A$ đối xứng hóa được, Chương 7 chứng minh rằng hai iđêan này bằng nhau.
:::

::: check chk:kmal-serre
Với $A = \begin{pmatrix} 2 & -3 \\ -3 & 2 \end{pmatrix}$, hãy viết hệ thức của @thm:kmal-serre với $i = 1$, $j = 2$, và liệt kê các $k \ge 0$ sao cho $k\alpha_1 + \alpha_2$ là một nghiệm.
:::
