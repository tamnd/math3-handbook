---
title: "Các điểm"
source: content/G13-schemes/03-schemes-and-gluing/03-schm-points.md
source_hash: "24e6605c"
translator: agent
reviewed_by: ""
---

## Một điểm như một ánh xạ

Trong G7, một điểm là nơi một hàm nhận một giá trị trong $k$. Trong một lược đồ, giá trị $f(x)$ nằm trong trường thặng dư $\kappa(x)$, và trường này phụ thuộc vào $x$. Ta biến điều này thành một cấu xạ từ lược đồ một điểm $\operatorname{Spec}\kappa(x)$. Vành địa phương $\mathcal{O}_{X,x}$ cho một lược đồ thử thứ hai, lớn hơn.

::: proposition prop:schm-points (Hai ánh xạ chính tắc của một điểm) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X$ là một lược đồ và $x \in X$. Cho $U = \operatorname{Spec} A$ là một tập mở afin chứa $x$, và cho $\mathfrak{p} \subseteq A$ là iđêan nguyên tố của $x$.

1. Đồng cấu $A \to A_{\mathfrak{p}} = \mathcal{O}_{X,x}$ cho một cấu xạ $j_x : \operatorname{Spec}\mathcal{O}_{X,x} \to X$. Nó không phụ thuộc vào $U$. Nó là một phép đồng phôi lên tập các điểm $y \in X$ với $x \in \overline{\{y\}}$, với tôpô con, và nó là một đẳng cấu trên các thớ của bó.
2. Hợp thành của $j_x$ với $\operatorname{Spec}\kappa(x) \to \operatorname{Spec}\mathcal{O}_{X,x}$ là một cấu xạ $i_x : \operatorname{Spec}\kappa(x) \to X$ có ảnh là $x$. Kéo lùi của một hàm $f$ dọc theo $i_x$ là giá trị $f(x)$ của nó.
3. Cho $K$ là một trường. Các cấu xạ $\operatorname{Spec} K \to X$ là các cặp $(x, \sigma)$ gồm một điểm $x \in X$ và một đồng cấu trường $\sigma : \kappa(x) \to K$. Cấu xạ của $(x, \sigma)$ là hợp thành của $\operatorname{Spec} K \to \operatorname{Spec}\kappa(x)$ với $i_x$.
:::

::: proof
1. *Không phụ thuộc vào cách chọn.* Cho $V$ là một tập mở afin thứ hai chứa $x$. Theo @prop:schm-basis có một tập mở cơ bản $W = U_f = V_g$ với $x \in W$. Các đồng cấu từ $\mathcal{O}_X(U)$ và từ $\mathcal{O}_X(V)$ đến thớ của bó phân tích qua $\mathcal{O}_X(W)$. Vậy cả hai cấu xạ đến $X$ đều bằng cấu xạ mà $W$ cho.

   *Ảnh.* Các iđêan nguyên tố của $A_{\mathfrak{p}}$ là các iđêan nguyên tố $\mathfrak{q} \subseteq \mathfrak{p}$ của $A$ (@thm:lclz-prime-correspondence), và đây là các điểm $y \in U$ với $x \in \overline{\{y\}}$. Một điểm $y \in X$ với $x \in \overline{\{y\}}$ nằm trong mỗi tập mở chứa $x$, nên nó nằm trong $U$. Với $a \in A$ và $s \notin \mathfrak{p}$, tập $D(a/s)$ là nghịch ảnh của $D(a)$. Vậy $\operatorname{Spec} A_{\mathfrak{p}}$ có tôpô của một tập con của $U$. Trên các thớ của bó tại $\mathfrak{q}$, đồng cấu là $A_{\mathfrak{q}} \to (A_{\mathfrak{p}})_{\mathfrak{q}A_{\mathfrak{p}}}$. Cả hai vành đều gồm các phân thức của $A$ với mẫu số nằm ngoài $\mathfrak{q}$, nên đó là một đẳng cấu.
2. Hạt nhân của $A \to \kappa(x)$ là $\mathfrak{p}$, nên ảnh là điểm $x$. Phần còn lại là định nghĩa của giá trị.
3. Cho $h : \operatorname{Spec} K \to X$ là một cấu xạ, gọi $x$ là ảnh của nó, và lấy $U = \operatorname{Spec} A$ như trên. Khi đó $h$ là một cấu xạ đến $U$, nên nó được cho bởi một đồng cấu $A \to K$. Hạt nhân của đồng cấu này là $\mathfrak{p}$. Nó mở rộng lên các phân thức với mẫu số nằm ngoài $\mathfrak{p}$, và nó phân tích theo một cách duy nhất qua $A_{\mathfrak{p}}/\mathfrak{p}A_{\mathfrak{p}} = \kappa(x)$. Ngược lại, mỗi $\sigma$ cho một đồng cấu như vậy.
:::

Một điểm $y$ với $x \in \overline{\{y\}}$ được gọi là một *điểm tổng quát hóa* của $x$, và $x$ là một *điểm đặc biệt hóa* của $y$. Với một điểm đóng của một đường cong bất khả quy, $\operatorname{Spec}\mathcal{O}_{X,x}$ có hai điểm: điểm $x$ và điểm tổng quát của đường cong. Nếu vành địa phương này là một vành định giá rời rạc thì phổ của nó được gọi là một *trait*. Đó là mảnh nhỏ nhất của một đường cong mà trên đó một điểm có thể chuyển động (@fig:schm-point-maps).

::: figure fig:schm-point-maps {fig=g13-schm-point-maps width=0.95}
Ba lược đồ thử với các ánh xạ đến một mặt $X$. Điểm $\operatorname{Spec}\kappa(x)$ được gửi đến $x$. Lược đồ địa phương $\operatorname{Spec}\mathcal{O}_{X,x}$ phủ $x$, các điểm tổng quát của mọi đường cong qua $x$, và điểm tổng quát của $X$. Một trait $\operatorname{Spec} R$ có một điểm đóng $s$ và một điểm tổng quát $\eta$.
:::

## Các ánh xạ từ một lược đồ địa phương

Cho $R$ là một vành địa phương, $s \in \operatorname{Spec} R$ là điểm đóng của nó, và $h : \operatorname{Spec} R \to X$ là một cấu xạ. Tập mở duy nhất của $\operatorname{Spec} R$ chứa $s$ là cả không gian, vì mọi tập đóng khác rỗng đều chứa $s$. Vậy nếu $U \subseteq X$ là một tập mở với $h(s) \in U$ thì $h^{-1}(U)$ là cả không gian, và
$$ h(\operatorname{Spec} R) \subseteq U . $$ {#eq:schm-local-in-affine}
Vậy một ánh xạ từ một lược đồ địa phương rơi vào một mảnh afin, và nó được mô tả bởi một đồng cấu vành. Trong @exr:schm-local-maps bạn tìm mọi ánh xạ như vậy: chúng là các cặp gồm một điểm $x$ và một đồng cấu địa phương $\mathcal{O}_{X,x} \to R$.

## Các điểm tổng quát

::: proposition prop:schm-generic (Mỗi tập đóng bất khả quy có đúng một điểm tổng quát)
Cho $X$ là một lược đồ và $Z \subseteq X$ là một tập con đóng bất khả quy. Có đúng một điểm $\eta \in Z$ với $\overline{\{\eta\}} = Z$. Nếu $U$ là một tập mở afin có giao khác rỗng với $Z$ thì $\eta \in U$, và $\eta$ là điểm tổng quát của $Z \cap U$.
:::

::: proof
Cho $U$ là một tập mở afin có giao khác rỗng với $Z$. Tập $Z \cap U$ là một tập con mở khác rỗng của $Z$, nên nó trù mật trong $Z$, và nó bất khả quy. Theo @thm:prsp-irreducible, nó có đúng một điểm tổng quát $\eta$ trong $U$. Bao đóng của $\{\eta\}$ trong $X$ chứa $Z \cap U$, nên nó là $Z$. Bây giờ cho $\eta'$ là một điểm bất kỳ với $\overline{\{\eta'\}} = Z$. Nếu $\eta' \notin U$ thì $\{\eta'\}$ nằm trong tập đóng $Z \setminus U$, một tập nhỏ hơn $Z$. Điều này không thể xảy ra. Vậy $\eta' \in U$, nó là một điểm tổng quát của $Z \cap U$, và $\eta' = \eta$.
:::

::: lean prop:schm-generic
:::

Vậy $x \mapsto \overline{\{x\}}$ là một song ánh từ các điểm của một lược đồ đến các tập con đóng bất khả quy của nó. Nói riêng, hai điểm khác nhau có các bao đóng khác nhau. Trên mặt $\operatorname{Spec}\mathbb{Z}[t]$, các tập con đóng bất khả quy là cả mặt, các đường cong bất khả quy và các điểm đóng.

## Các điểm với giá trị trong một vành

Một phương trình như $x^2 + y^2 = 1$ có các nghiệm trong mọi vành. Định nghĩa sau đây gom chúng lại.

::: definition def:schm-valued-point (Các điểm với giá trị trong một vành)
Cho $X$ là một lược đồ và $A$ là một vành. Một **điểm với giá trị trong A** của $X$ là một cấu xạ $\operatorname{Spec} A \to X$. Ta viết $X(A)$ cho tập tất cả các điểm đó. Tổng quát hơn, $X(T)$ là tập các cấu xạ $T \to X$ với một lược đồ $T$.
:::

::: lean def:schm-valued-point
:::

Cho $k$ là một trường. Một *$k$-lược đồ* là một lược đồ $Y$ cùng với một cấu xạ $Y \to \operatorname{Spec} k$, và một *$k$-cấu xạ* là một cấu xạ tương thích với các cấu xạ đến $\operatorname{Spec} k$ này. Với một $k$-lược đồ $Y$, ta dùng $Y(k)$ để chỉ riêng tập các $k$-cấu xạ $\operatorname{Spec} k \to Y$.

Một đồng cấu $A \to B$ cho một ánh xạ $X(A) \to X(B)$ bằng phép hợp thành với $\operatorname{Spec} B \to \operatorname{Spec} A$. Một cấu xạ $X \to Y$ cho một ánh xạ $X(A) \to Y(A)$.

::: example ex:schm-solutions (Nghiệm của các phương trình)
1. Cho $X = \operatorname{Spec}\mathbb{Z}[x_1, \dots, x_n]/(F_1, \dots, F_m)$. Một đồng cấu từ vành này đến $A$ được cho bởi các ảnh $a_i$ của các $x_i$, nên
$$ X(A) = \{ a \in A^n : F_1(a) = \dots = F_m(a) = 0 \} . $$
Nói riêng, *không gian afin* $\mathbb{A}^n_{\mathbb{Z}} = \operatorname{Spec}\mathbb{Z}[x_1, \dots, x_n]$ có $\mathbb{A}^n_{\mathbb{Z}}(A) = A^n$. Với một vành $B$ bất kỳ, ta viết $\mathbb{A}^n_B = \operatorname{Spec} B[x_1, \dots, x_n]$.
2. Đường thẳng afin $\mathbb{A}^1_{\mathbb{Z}}$ có các điểm với giá trị trong $\mathbb{C}$ là các số $c \in \mathbb{C}$. Theo @prop:schm-points, mỗi $c$ là một điểm $x$ cùng với một đồng cấu $\kappa(x) \to \mathbb{C}$. Các số $\sqrt{2}$ và $-\sqrt{2}$ cho cùng một điểm $(t^2 - 2)$ với hai đồng cấu. Mỗi số siêu việt cho điểm tổng quát $(0)$ với trường thặng dư $\mathbb{Q}(t)$.
3. Phương trình $x^2 + y^2 = -1$ không có nghiệm trong $\mathbb{R}$, nhưng lược đồ của nó trên $\mathbb{R}$ vẫn có vô hạn điểm. Trong một lược đồ, các điểm và các nghiệm trong một vành là hai điều khác nhau.
:::

::: check chk:schm-points
1. Tìm trường thặng dư và bao đóng của điểm $(3)$ của $\mathbb{A}^1_{\mathbb{Z}}$. Những điểm $y$ nào có $(3, t) \in \overline{\{y\}}$?
2. Lược đồ $\operatorname{Spec}\mathbb{F}_2[t]/(t^2 + t + 1)$ có bao nhiêu điểm với giá trị trong $\mathbb{F}_4$, và có bao nhiêu điểm?
3. Cho $R$ là một vành định giá rời rạc. Mô tả ảnh của một cấu xạ $\operatorname{Spec} R \to X$ bằng hai điểm của $X$.
4. Vì sao một lược đồ có ít nhất hai điểm không phải là một không gian với tôpô thô nhất, trong đó chỉ $\varnothing$ và cả không gian là mở?
:::
