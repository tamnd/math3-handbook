---
title: Số beth và lực lượng trong giải tích
source: content/F3-set-theory/06-cardinals/07-crd-beth.md
source_hash: "f16dc0db"
translator: agent
reviewed_by: ""
---

Các aleph liệt kê các bản số vô hạn theo thứ tự, cái này nối tiếp cái kia. Tập lũy thừa cho một danh sách khác, leo lên theo các bước $\kappa \mapsto 2^\kappa$. Mục này định nghĩa danh sách đó, các số beth, và tìm lực lượng của các tập trong giải tích trên những bậc đầu tiên của nó.

## Các số beth

::: definition def:crd-beth (Số beth)
Bằng đệ quy trên số thứ tự $\alpha$, đặt

1. $\beth_0 = \aleph_0$;
2. $\beth_{\alpha + 1} = 2^{\beth_\alpha}$;
3. $\beth_\lambda = \sup \{\beth_\alpha : \alpha < \lambda\}$ với một số thứ tự giới hạn $\lambda$.

Bản số $\beth_\alpha$ là **số beth** với chỉ số $\alpha$.
:::

::: lean def:crd-beth
:::

Vậy $\beth_1 = 2^{\aleph_0} = \mathfrak{c}$, và $\beth_2 = 2^{\mathfrak{c}}$. Chữ $\beth$ là chữ cái thứ hai của bảng chữ cái Hebrew, sau $\aleph$. Theo định lý Cantor, $\beth_\alpha < \beth_{\alpha + 1}$, và ánh xạ $\alpha \mapsto \beth_\alpha$ là một hàm chuẩn tắc, như với các aleph.

Bằng quy nạp trên $\alpha$, $\aleph_\alpha \le \beth_\alpha$. Trường hợp $\alpha = 0$ là một đẳng thức. Nếu $\aleph_\alpha \le \beth_\alpha$, thì $\aleph_{\alpha + 1}$ là bản số nhỏ nhất lớn hơn $\aleph_\alpha$, và $\beth_{\alpha + 1} > \beth_\alpha \ge \aleph_\alpha$. Vậy $\aleph_{\alpha + 1} \le \beth_{\alpha + 1}$. Tại các giới hạn ta lấy cận trên nhỏ nhất ở cả hai vế.

*Giả thuyết continuum suy rộng* nói rằng $\aleph_\alpha = \beth_\alpha$ với mỗi $\alpha$, tức là $2^{\aleph_\alpha} = \aleph_{\alpha + 1}$. ZFC không chứng minh được phát biểu này lẫn phủ định của nó. Chương 8 nói ZFC chứng minh được gì về các lũy thừa $2^\kappa$.

## Lực lượng trong giải tích

Các tập của giải tích nằm trên ba bậc đầu tiên của thang beth, như @fig:crd-beth-ladder cho thấy. Ta có $|\mathbb{N}| = |\mathbb{Q}| = \beth_0$, và $|\mathbb{R}| = |\mathbb{R}^n| = \beth_1$, theo @prop:crd-continuum. Các tập của bậc tiếp theo là tập mọi hàm và tập mọi tập con.

::: figure fig:crd-beth-ladder {fig=f3-crd-beth-ladder width=1}
Các số beth $\beth_0$, $\beth_1$ và $\beth_2$, mỗi số cùng với các tập của giải tích có lực lượng đó. Mỗi bậc là tập lũy thừa của bậc bên dưới nó.
:::

::: proposition prop:crd-continuous-functions (Các hàm liên tục)
Tập $C(\mathbb{R})$ các hàm liên tục từ $\mathbb{R}$ vào $\mathbb{R}$ có lực lượng $\mathfrak{c}$. Tập $\mathbb{R}^{\mathbb{R}}$ mọi hàm từ $\mathbb{R}$ vào $\mathbb{R}$ có lực lượng $2^{\mathfrak{c}}$.
:::

::: proof
Hai hàm liên tục trùng nhau trên $\mathbb{Q}$ thì trùng nhau khắp nơi. Mỗi số thực $x$ là giới hạn của một dãy số hữu tỉ $q_n$, và $f(x) = \lim f(q_n) = \lim g(q_n) = g(x)$. Vậy ánh xạ $f \mapsto f \restriction \mathbb{Q}$ là một đơn ánh từ $C(\mathbb{R})$ vào ${}^{\mathbb{Q}}\mathbb{R}$, và

$$
|C(\mathbb{R})| \le \mathfrak{c}^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0 \cdot \aleph_0} = \mathfrak{c}.
$$

Các hàm hằng cho $\mathfrak{c}$ hàm liên tục, nên $|C(\mathbb{R})| = \mathfrak{c}$. Với mọi hàm, $|\mathbb{R}^{\mathbb{R}}| = \mathfrak{c}^{\mathfrak{c}}$, và

$$
2^{\mathfrak{c}} \le \mathfrak{c}^{\mathfrak{c}} \le (2^{\mathfrak{c}})^{\mathfrak{c}} = 2^{\mathfrak{c} \cdot \mathfrak{c}} = 2^{\mathfrak{c}},
$$

theo @prop:crd-power-laws và @thm:crd-hessenberg.
:::

::: lean prop:crd-continuous-functions
:::

Vậy $C(\mathbb{R})$ nằm trên bậc $\beth_1$ và $\mathbb{R}^{\mathbb{R}}$ trên bậc $\beth_2$. Phần lớn các hàm từ $\mathbb{R}$ vào $\mathbb{R}$ không liên tục, theo nghĩa lực lượng: các hàm liên tục tạo thành một tập có bản số nhỏ hơn $\mathfrak{c} < 2^{\mathfrak{c}}$.

::: example ex:crd-open-sets (Các tập mở của $\mathbb{R}$)
Mỗi tập mở $U$ của $\mathbb{R}$ là hợp của các khoảng mở $(p, q)$ có đầu mút hữu tỉ nằm trong $U$. Vậy $U$ được xác định bởi tập $\{(p, q) \in \mathbb{Q}^2 : (p, q) \subseteq U\}$. Điều này cho một đơn ánh từ các tập mở vào $\mathcal{P}(\mathbb{Q}^2)$, một tập có lực lượng $2^{\aleph_0} = \mathfrak{c}$. Các tập mở $(x, \infty)$ với $x \in \mathbb{R}$ đều khác nhau, nên có đúng $\mathfrak{c}$ tập mở. Phần bù của chúng chứng tỏ rằng có $\mathfrak{c}$ tập đóng.
:::

Có $2^{\mathfrak{c}}$ tập con của $\mathbb{R}$, nên phần lớn các tập con của $\mathbb{R}$ không mở, và không đóng. Cùng phép đếm đó chứng tỏ rằng chỉ có $\mathfrak{c}$ tập con đếm được của $\mathbb{R}$: mỗi tập như vậy là tập giá trị của một dãy, và có $\mathfrak{c}^{\aleph_0} = \mathfrak{c}$ dãy.

::: check chk:crd-beth
1. Số beth nào là lực lượng của $\mathcal{P}(\mathcal{P}(\mathbb{N}))$?
2. $|C([0, 1])|$ nhỏ hơn, bằng hay lớn hơn $\mathfrak{c}$?
3. Dưới giả thuyết continuum suy rộng, $\beth_3$ là aleph nào?
:::
