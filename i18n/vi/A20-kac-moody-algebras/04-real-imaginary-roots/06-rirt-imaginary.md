---
title: "Nghiệm ảo"
source: content/A20-kac-moody-algebras/04-real-imaginary-roots/06-rirt-imaginary.md
source_hash: "745beb45"
translator: agent
reviewed_by: ""
---

Một nghiệm ảo dương vẫn dương dưới tác động của $W$. Trong mỗi quỹ đạo, một phần tử có chiều cao nhỏ nhất thỏa các bất đẳng thức tuyến tính lấy từ $A$, và mọi phần tử khác không của $Q_+$ có giá liên thông và thỏa các bất đẳng thức này đều là nghiệm.

## Giá

::: lemma lem:rirt-support (Nghiệm có giá liên thông) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Giá của mỗi nghiệm liên thông trong sơ đồ của $A$ (@def:gcmx-diagram).
:::

::: proof
Vì $\Delta = -\Delta$, cho $\alpha \in \Delta_+$; ta dùng quy nạp theo chiều cao. Với $\operatorname{ht}\alpha = 1$, giá là một đỉnh. Cho $\operatorname{ht}\alpha \ge 2$. Theo @lem:kmal-vacuum, có $f_i$ không triệt tiêu $\mathfrak{g}_\alpha$, nên $\beta = \alpha - \alpha_i$ là một nghiệm, và nó dương. Giá $S$ của nó liên thông theo giả thiết quy nạp, và giá của $\alpha$ là $S \cup \{i\}$. Giả sử $i \notin S$ và $i$ không được nối với $S$. Khi đó $\langle \beta, \alpha_i^\vee \rangle = \sum_{j \in S} a_{ij}\beta_j = 0$. Trong dây $\alpha_i$ qua $\beta$ (@prop:rirt-string), $p = 0$, vì $\beta - \alpha_i$ có các hệ số mang cả hai dấu. Vậy $q = p - \langle \beta, \alpha_i^\vee \rangle = 0$. Nhưng $\beta + \alpha_i = \alpha$ là một nghiệm, nên $q \ge 1$. Đây là một mâu thuẫn.
:::

Cho $\mathcal{K}$ là tập các $\alpha \in Q_+$, $\alpha \neq 0$, có giá liên thông và có $\langle \alpha, \alpha_i^\vee \rangle \le 0$ với mọi $i$. Với $A_1^{(1)}$ và $\alpha = x\alpha_0 + y\alpha_1$, hai bất đẳng thức là $2x - 2y \le 0$ và $2y - 2x \le 0$. Vậy $\mathcal{K}$ là tập các $n\delta$ với $n \ge 1$. Với $(2, -3; -3, 2)$, các bất đẳng thức là $2x \le 3y$ và $2y \le 3x$, và $\mathcal{K}$ là tập các điểm dàn trong một nón (@fig:rirt-imaginary).

## Định lý

::: theorem thm:rirt-imaginary (Các nghiệm ảo dương) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Với mọi ma trận Cartan suy rộng, $\Delta^{\mathrm{im}}_+ = \bigcup_{w \in W} w(\mathcal{K})$. Nói riêng, $\mathcal{K} \subseteq \Delta^{\mathrm{im}}_+$ và $w(\mathcal{K}) \subseteq Q_+$ với mỗi $w \in W$.
:::

Kế hoạch chứng minh có bốn ý.

1. $W$ đưa $\Delta^{\mathrm{im}}_+$ lên chính nó (Mục 4.3).
2. Trong mỗi quỹ đạo, một phần tử có chiều cao nhỏ nhất nằm trong $\mathcal{K}$.
3. Mỗi phần tử của $\mathcal{K}$ là một nghiệm: một nghiệm lớn nhất nằm dưới nó phải bằng nó, theo sự phân loại thành ba kiểu áp dụng cho một ma trận con.
4. Cùng với $\alpha$, cả $2\alpha$ cũng nằm trong $\mathcal{K}$, nên $\alpha$ không phải là nghiệm thực.

::: proof
*Bước 2.* Cho $\alpha \in \Delta^{\mathrm{im}}_+$, và cho $\beta$ có chiều cao nhỏ nhất trong $W\alpha$. Theo bước 1, $W\alpha \subseteq \Delta^{\mathrm{im}}_+$. Với mỗi $i$, nghiệm $r_i\beta$ nằm trong quỹ đạo này và có chiều cao $\operatorname{ht}\beta - \langle \beta, \alpha_i^\vee \rangle \ge \operatorname{ht}\beta$, nên $\langle \beta, \alpha_i^\vee \rangle \le 0$. Theo @lem:rirt-support, $\beta \in \mathcal{K}$, và $\alpha \in W\beta$.

*Bước 3.* Cho $\alpha \in \mathcal{K}$ có giá $S$. Xét các nghiệm dương $\beta$ có $\alpha - \beta \in Q_+$, trong đó có các $\alpha_j$ với $j \in S$, và chọn một nghiệm có chiều cao lớn nhất. Giả sử $\beta \neq \alpha$, và cho $J'$ là giá của $c = \alpha - \beta$. Với $i \in J'$, $\beta + \alpha_i$ không phải là nghiệm, nên $q = 0$ trong @prop:rirt-string và $\langle \beta, \alpha_i^\vee \rangle = p \ge 0$. (Nếu $\beta = \alpha_i$, thì $\langle \beta, \alpha_i^\vee \rangle = 2$.) Do đó $\langle c, \alpha_i^\vee \rangle \le 0$ với $i \in J'$.

Cho $T$ là một thành phần liên thông của $J'$. Với $i \in T$, các $j \in J'$ có $a_{ij} \neq 0$ đều nằm trong $T$, nên $A_Tc_T \le 0$, trong đó $c_T > 0$ là vectơ các $c_j$ với $j \in T$. Theo @def:gcmx-types, $A_T$ không thuộc kiểu hữu hạn, vì $A_T(-c_T) \ge 0$. Với $i \in T$,
$$ (A_T\beta_T)_i = \langle \beta, \alpha_i^\vee \rangle - \sum_{j \notin T} a_{ij}\beta_j \ge -\sum_{j \notin T} a_{ij}\beta_j \ge 0 . $$ {#eq:rirt-beta-t}
Nếu $A_T$ thuộc kiểu bất định, thì $\beta_T = 0$. Nếu $A_T$ thuộc kiểu afin, thì $A_T\beta_T = 0$. Trong cả hai trường hợp $(A_T\beta_T)_i = 0$, nên @eq:rirt-beta-t buộc $a_{ij}\beta_j = 0$ với $i \in T$ và $j \notin T$. Không chỉ số nào của giá của $\beta$ nằm ngoài $T$ mà được nối với $T$.

Cho $J$ là tập các $j \in S$ mà tại đó $\alpha$ và $\beta$ có cùng hệ số; tập này nằm trong giá của $\beta$. Nếu $J \neq \emptyset$, một đường đi trong tập liên thông $S$ từ $T$ đến $J$ rời khỏi $T$ tại một đỉnh nào đó. Đỉnh này không nằm trong $J' \setminus T$, vì $T$ là một thành phần của $J'$, nên nó nằm trong $J$, và nó được nối với $T$. Điều này sai, nên $J = \emptyset$, $J' = S$ và $T = S$. Nếu $A_S$ thuộc kiểu bất định, thì $\beta = \beta_S = 0$, điều này sai.

*Trường hợp afin.* Cho $A_S$ thuộc kiểu afin. Khi đó $A_S\beta_S = 0$, nên $\langle \beta, \alpha_i^\vee \rangle = 0$ với $i \in S$, và $\beta$ không phải là nghiệm đơn. Với $i \in S$, ta đã có $q = 0$, nên $p = 0$. Với $i \notin S$, $p = 0$ vì $\beta - \alpha_i$ có các hệ số mang cả hai dấu. Vậy $[f_i, \mathfrak{g}_\beta] = 0$ với mọi $i$, và @lem:kmal-vacuum cho $\mathfrak{g}_\beta = 0$, điều này sai. Vậy $\beta = \alpha$, và $\alpha$ là một nghiệm.

*Bước 4.* Nếu $\alpha \in \mathcal{K}$, thì $2\alpha \in \mathcal{K}$, nên $2\alpha$ là một nghiệm theo bước 3, và $\alpha$ không phải là nghiệm thực theo @prop:rirt-real. Vậy $\mathcal{K} \subseteq \Delta^{\mathrm{im}}_+$, và $w(\mathcal{K}) \subseteq \Delta^{\mathrm{im}}_+ \subseteq Q_+$ theo bước 1. Cùng với bước 2, điều này chứng minh định lý.
:::

::: figure fig:rirt-imaginary {fig=a20-rirt-imaginary width=0.8}
Tập $\mathcal{K}$ của $(2, -3; -3, 2)$ (các điểm đặc), nằm giữa hai tia qua $(3, 2)$ và $(2, 3)$, và các ảnh của nó qua $r_1$, $r_2$, $r_1r_2$ và $r_2r_1$ (các điểm rỗng), cho tới chiều cao $16$. Mọi điểm nằm giữa hai đường thẳng $x^2 - 3xy + y^2 = 0$ (nét đứt).
:::

## Ba hệ quả

::: corollary cor:rirt-finite-dimensional (Kiểu hữu hạn) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Nếu $A$ thuộc kiểu hữu hạn, thì $\Delta^{\mathrm{im}} = \emptyset$, $\Delta = W\Pi$ hữu hạn, và $\mathfrak{g}(A)$ có chiều hữu hạn. Ngược lại, nếu $\mathfrak{g}(A)$ có chiều hữu hạn, thì $A$ thuộc kiểu hữu hạn.
:::

::: proof
Giả sử có $\alpha \in \mathcal{K}$ với giá $S$. Ma trận $A_S$ không phân tích được và nằm trong một khối của $A$, nên nó thuộc kiểu hữu hạn theo phần 3 của @cor:gcmx-contains. Với $i \in S$, $(A_S\alpha_S)_i = \langle \alpha, \alpha_i^\vee \rangle \le 0$. Vậy $A_S(-\alpha_S) \ge 0$, và @def:gcmx-types cho $-\alpha_S > 0$ hoặc $\alpha_S = 0$, cả hai đều sai. Vậy $\mathcal{K} = \emptyset$, và $\Delta^{\mathrm{im}}_+ = \emptyset$ theo @thm:rirt-imaginary. Vì $\Delta^{\mathrm{im}} = -\Delta^{\mathrm{im}}$, mọi nghiệm đều là nghiệm thực. Theo @cor:rirt-finite-weyl, $W$ hữu hạn, nên $\Delta = W\Pi$ hữu hạn. Mỗi nghiệm có bội $1$ theo @prop:rirt-real, nên $\dim \mathfrak{g}(A) = \dim \mathfrak{h} + |\Delta|$. Ngược lại, nếu $\dim \mathfrak{g}(A)$ hữu hạn, thì $\Delta^{\mathrm{re}}$ hữu hạn, $X = \mathfrak{h}_{\mathbb{R}}$ theo @prop:rirt-tits, và $A$ thuộc kiểu hữu hạn theo @cor:rirt-finite-weyl.
:::

Cùng với @thm:kmal-finite, các ma trận kiểu hữu hạn cho các đại số Lie đơn và nửa đơn của A9, và chỉ các đại số ấy, một kết quả mà Chương 2 đã báo trước.

::: corollary cor:rirt-affine-imaginary (Kiểu afin) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Cho $A$ là một ma trận afin không phân tích được, với nghiệm ảo cơ sở $\delta$. Khi đó $\mathcal{K} = \{n\delta : n \ge 1\}$ và $\Delta^{\mathrm{im}} = \{n\delta : n \in \mathbb{Z}, n \neq 0\}$.
:::

::: proof
Cho $\alpha \in \mathcal{K}$ có giá $S$. Nếu $S$ là một tập con thực sự, thì $A_S$ thuộc kiểu hữu hạn theo @prop:gcmx-affine-submatrix, và chứng minh ở trên cho một mâu thuẫn. Vậy $S$ là tập mọi chỉ số, và $A(-\alpha) \ge 0$. Theo @def:gcmx-types, $A\alpha = 0$. Hạt nhân của $A$ là một đường thẳng, vì $A$ có hạng $n - 1$, và $\delta$ sinh ra nó. Các nhãn có ước chung lớn nhất là $1$ (@def:gcmx-marks), nên $\alpha = n\delta$ với $n$ là một số nguyên dương. Ngược lại, mỗi $n\delta$ nằm trong $\mathcal{K}$. Vì $W$ cố định $\delta$, @thm:rirt-imaginary cho $\Delta^{\mathrm{im}}_+ = \{n\delta : n \ge 1\}$.
:::

Hệ quả này không nói gì về $\operatorname{mult} n\delta$. Chương trình của Chương 2 cho $\operatorname{mult} n\delta = 1$ với $n \le 4$ trong $A_1^{(1)}$, và $\operatorname{mult}\delta = \operatorname{mult} 2\delta = \operatorname{mult} 3\delta = 1$ trong $A_2^{(2)}$. Chương 5 tìm mọi bội ấy.

::: corollary cor:rirt-imaginary-length (Nghiệm ảo và bình phương độ dài) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Cho $A$ đối xứng hóa được, với một dạng bất biến chuẩn. Một nghiệm $\alpha$ là nghiệm ảo khi và chỉ khi $(\alpha \mid \alpha) \le 0$.
:::

::: proof
Một nghiệm thực có $(\alpha \mid \alpha) > 0$ theo @prop:rirt-real. Cho $\alpha$ là một nghiệm ảo dương. Theo @thm:rirt-imaginary, $\alpha = w\beta$ với $\beta \in \mathcal{K}$, và dạng bất biến dưới $W$. Theo @eq:ivbf-coroot,
$$ (\alpha \mid \alpha) = (\beta \mid \beta) = \sum_i \beta_i(\beta \mid \alpha_i) = \sum_i \beta_i\,\frac{(\alpha_i \mid \alpha_i)}{2}\,\langle \beta, \alpha_i^\vee \rangle \le 0 . $$
Với một nghiệm ảo âm, dùng $-\alpha$.
:::

Với một ma trận afin không phân tích được, điều này phù hợp với @prop:ivbf-normalized: $(n\delta \mid n\delta) = 0$.

::: check chk:rirt-imaginary
Với $(2, -3; -3, 2)$, cho biết $(3, 2)$, $(4, 1)$ và $(5, 3)$ có nằm trong $\mathcal{K}$ hay không. Với mỗi điểm trong hai điểm còn lại, áp dụng $r_1$ và cho biết nó có phải là nghiệm hay không.
:::
