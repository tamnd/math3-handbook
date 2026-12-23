---
title: "Các điểm đóng"
source: content/G13-schemes/05-properties-of-morphisms/05-mph-closed-points.md
source_hash: "3cb23593"
translator: agent
reviewed_by: ""
---

## Các điểm của một đường thẳng trên một trường nhỏ

Các điểm đóng của $\mathbb{A}^1_{\mathbb{F}_2} = \operatorname{Spec}\mathbb{F}_2[x]$ là các iđêan tối đại của $\mathbb{F}_2[x]$. Mỗi iđêan như vậy được sinh bởi một đa thức monic bất khả quy $g$, và trường thặng dư $\mathbb{F}_2[x]/(g)$ của nó có $2^d$ phần tử với $d = \deg g$. Các đa thức $x$ và $x + 1$ cho hai điểm với tọa độ trong $\mathbb{F}_2$. Điểm $(x^2 + x + 1)$ không nhìn thấy được trên $\mathbb{F}_2$. Nó ứng với hai phần tử của $\mathbb{F}_4$ nằm ngoài $\mathbb{F}_2$, và hai phần tử này liên hợp với nhau. Trong @fig:mph-closed-points ta thấy các điểm có bậc đến $5$.

::: figure fig:mph-closed-points {fig=g13-mph-closed-points width=0.95}
Các điểm đóng của $\mathbb{A}^1$ trên $\mathbb{F}_2$, sắp xếp theo bậc của trường thặng dư. Một điểm bậc $d$ được vẽ dưới dạng $d$ phần tử liên hợp của $\mathbb{F}_{2^d}$ trong một khung.
:::

Trong một lược đồ tổng quát, các điểm đóng có thể hiếm. Lược đồ $\operatorname{Spec}\mathbb{Z}_{(p)}$ có hai điểm và một điểm đóng. Tập mở $\{(0)\}$ không chứa điểm đóng nào của lược đồ. Thậm chí có những lược đồ không rỗng mà không có điểm đóng (@exr:schm-no-closed-point). Với các lược đồ kiểu hữu hạn trên một trường hoặc trên $\mathbb{Z}$, điều này không xảy ra.

## Nhận ra các điểm đóng qua trường thặng dư

::: proposition prop:mph-closed-points (Điểm đóng và trường thặng dư) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $S$ là $\operatorname{Spec} k$ với một trường $k$, hoặc là $\operatorname{Spec}\mathbb{Z}$. Cho $X$ là một lược đồ có kiểu hữu hạn địa phương trên $S$.

1. Với $S = \operatorname{Spec} k$, một điểm $x \in X$ là đóng khi và chỉ khi $\kappa(x)$ là một mở rộng hữu hạn của $k$. Với $S = \operatorname{Spec}\mathbb{Z}$, một điểm $x$ là đóng khi và chỉ khi $\kappa(x)$ là một trường hữu hạn.
2. Nếu $U \subseteq X$ là mở thì một điểm của $U$ đóng trong $U$ cũng đóng trong $X$.
3. Các điểm đóng của $X$ trù mật trong mỗi tập con đóng của $X$: nếu $Z$ là đóng, $U$ là mở và $Z \cap U \ne \varnothing$ thì $Z \cap U$ chứa một điểm đóng của $X$.
4. Cho $Y$ cũng có kiểu hữu hạn địa phương trên $S$. Khi đó mỗi $S$-cấu xạ $X \to Y$ gửi các điểm đóng đến các điểm đóng.
:::

::: proof
Ta nói rằng trường $\kappa(x)$ là *nhỏ* nếu nó hữu hạn trên $k$, hoặc nếu nó là một trường hữu hạn, tương ứng với hai trường hợp của $S$.

*Một điểm đóng của một tập mở afin có trường thặng dư nhỏ.* Cho $U = \operatorname{Spec} A$ là một tập mở afin. Khi đó $A$ là một đại số hữu hạn sinh trên $k$ hoặc trên $\mathbb{Z}$. Một điểm đóng của $U$ là một iđêan tối đại $\mathfrak{m}$ của $A$. Trường $A/\mathfrak{m}$ hữu hạn trên $k$ theo @prop:nlst-residue-fields, hoặc là một trường hữu hạn theo @prop:nlst-z-residue.

*Một điểm có trường thặng dư nhỏ là đóng trong $X$.* Cho $\kappa(x)$ là nhỏ, và cho $U = \operatorname{Spec} A$ là một tập mở afin bất kỳ chứa $x$. Gọi $\mathfrak{p}$ là iđêan nguyên tố của $A$ ứng với $x$. Nếu $S = \operatorname{Spec} k$ thì $k \subseteq A/\mathfrak{p} \subseteq \kappa(x)$. Miền nguyên $A/\mathfrak{p}$ là nguyên trên trường $k$, nên nó là một trường (@prop:intx-field). Nếu $S = \operatorname{Spec}\mathbb{Z}$ thì $A/\mathfrak{p}$ là một miền nguyên hữu hạn, nên nó là một trường. Trong cả hai trường hợp $\mathfrak{p}$ là tối đại, và $x$ đóng trong $U$. Một tập mở afin không chứa $x$ thì không giao với tập $\{x\}$. Vậy $\{x\}$ đóng trong mỗi phần tử của một phủ mở, và $x$ đóng trong $X$.

Bây giờ ta suy ra phần 1 và phần 2. Nếu $x$ đóng trong một tập mở $U$ thì nó đóng trong mỗi tập mở afin $U' \subseteq U$ với $x \in U'$. Vậy $\kappa(x)$ là nhỏ và $x$ đóng trong $X$.

Với phần 3, lấy một tập mở afin $U' \subseteq U$ có giao với $Z$. Tập $Z \cap U'$ là một tập con đóng khác rỗng của một lược đồ afin, nên nó chứa một iđêan tối đại của vành tương ứng, tức là một điểm đóng của $U'$. Theo phần 2 điểm này đóng trong $X$.

Với phần 4, cho $x$ là đóng và $y$ là ảnh của nó. Khi đó $\kappa(y)$ là một trường con của $\kappa(x)$, và nó chứa $k$ nếu $S = \operatorname{Spec} k$. Vậy $\kappa(y)$ là nhỏ.
:::

Với một trường đóng đại số $k$, phần 1 cho $\kappa(x) = k$, và ta có lại @lem:schm-closed-points. Phần 4 là lý do vì sao một cấu xạ giữa các đa tạp có thể được mô tả bằng tác động của nó trên các điểm đóng. Nó không còn đúng nếu thiếu kiểu hữu hạn: cấu xạ $\operatorname{Spec}\mathbb{Q} \to \operatorname{Spec}\mathbb{Z}$ gửi một điểm đóng đến điểm tổng quát.

## Đếm các điểm đóng

Cho $k$ là một trường và $X$ có kiểu hữu hạn địa phương trên $k$. *Bậc* của một điểm đóng $x$ là $[\kappa(x) : k]$. Với $k = \mathbb{F}_q$, gọi $N_d$ là số các điểm đóng bậc $d$ của $X$.

::: proposition prop:mph-count (Điểm có giá trị và điểm đóng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X$ là một lược đồ kiểu hữu hạn trên $\mathbb{F}_q$. Khi đó mỗi $N_d$ là hữu hạn, và với số các điểm có giá trị trong $\mathbb{F}_{q^n}$ ta có
$$ |X(\mathbb{F}_{q^n})| = \sum_{d \mid n} d\,N_d . $$ {#eq:mph-count}
Ở đây $X(\mathbb{F}_{q^n})$ là tập các $\mathbb{F}_q$-cấu xạ $\operatorname{Spec}\mathbb{F}_{q^n} \to X$.
:::

::: proof
Theo @prop:schm-points, một phần tử của $X(\mathbb{F}_{q^n})$ là một điểm $x \in X$ cùng với một đồng cấu $\kappa(x) \to \mathbb{F}_{q^n}$ trên $\mathbb{F}_q$. Vậy $\kappa(x)$ là một trường hữu hạn, và $x$ là đóng theo @prop:mph-closed-points. Gọi $d$ là bậc của nó. Trường $\mathbb{F}_{q^n}$ chứa $\mathbb{F}_{q^d}$ khi và chỉ khi $d$ là ước của $n$. Trong trường hợp này có $d$ đồng cấu, vì các lũy thừa của ánh xạ $a \mapsto a^q$ cho tất cả $d$ tự đẳng cấu của $\mathbb{F}_{q^d}$ trên $\mathbb{F}_q$. Điều này chứng minh công thức.

Tập $X(\mathbb{F}_{q^n})$ là hữu hạn. Thật vậy, $X$ là một hợp hữu hạn của các tập mở afin, và với $U = \operatorname{Spec} A$ mà $A$ có $m$ phần tử sinh thì có nhiều nhất $q^{nm}$ đồng cấu $A \to \mathbb{F}_{q^n}$. Vậy $N_d$ là hữu hạn, theo công thức với $n = d$.
:::

::: example ex:mph-count-line (Đường thẳng và mặt phẳng)
1. Với đường thẳng, $|X(\mathbb{F}_{2^n})| = 2^n$. Vậy
$$ 2 = N_1 , \quad 4 = N_1 + 2N_2 , \quad 8 = N_1 + 3N_3 , \quad 16 = N_1 + 2N_2 + 4N_4 , \quad 32 = N_1 + 5N_5 . $$ {#eq:mph-count-line}
Điều này cho $N_1, \dots, N_5 = 2, 1, 2, 3, 6$.
2. Với mặt phẳng, $|X(\mathbb{F}_{2^n})| = 4^n$. Vậy $N_1 = 4$, $N_2 = (16 - 4)/2 = 6$ và $N_3 = (64 - 4)/3 = 20$. Một điểm như vậy không được cho bởi một đa thức duy nhất. Điểm bậc $2$ với $x = y = \omega$, trong đó $\omega^2 + \omega + 1 = 0$, là iđêan $(x^2 + x + 1, y - x)$.
:::

::: example ex:mph-count-circle (Đường tròn trên một trường có bảy phần tử)
Cho $X$ là đường tròn $x^2 + y^2 = 1$ trên $\mathbb{F}_7$. Theo phép đếm trong @sec:fpr-opening có $8$ nghiệm trong $\mathbb{F}_7$, vì $-1$ không phải là một bình phương ở đó. Trong $\mathbb{F}_{49}$ có một phần tử $i$ với $i^2 = -1$. Cũng phép đếm đó, với các đường thẳng đi qua $(-1, 0)$, cho $49 + 1 - 2 = 48$ nghiệm. Vậy $N_1 = 8$ và $N_2 = (48 - 8)/2 = 20$.
:::

Trên $\mathbb{Z}$, các điểm đóng của $\mathbb{A}^1_{\mathbb{Z}}$ là các iđêan $(p, g)$ với $g$ bất khả quy modulo $p$. Mọi trường thặng dư đều hữu hạn. Với một số $q$, chỉ có hữu hạn điểm đóng có trường thặng dư gồm $q$ phần tử (@exr:mph-finitely-many-points). Vậy ta có thể lập một tích trên mọi điểm đóng, một nhân tử cho mỗi điểm. Với $\operatorname{Spec}\mathbb{Z}$, điều này dẫn đến hàm zeta của Riemann.

::: check chk:mph-closed-points
1. Tìm $N_1$, $N_2$ và $N_3$ cho đường thẳng trên $\mathbb{F}_3$.
2. Những điểm nào của $\operatorname{Spec}\mathbb{R}[x, y]/(x^2 + y^2 + 1)$ là đóng? Lược đồ này có điểm nào với trường thặng dư $\mathbb{R}$ không?
3. Điểm $(2x - 1)$ của $\mathbb{A}^1_{\mathbb{Z}}$ có trường thặng dư $\mathbb{Q}$. Chứng tỏ trực tiếp rằng nó không đóng.
4. Cho $X = \operatorname{Spec}\mathbb{Z}_{(p)}[x]$. Tìm một điểm đóng của $X$ mà ảnh của nó trong $\operatorname{Spec}\mathbb{Z}_{(p)}$ là điểm tổng quát. Vì sao điều này không mâu thuẫn với phần 4 của @prop:mph-closed-points?
:::
