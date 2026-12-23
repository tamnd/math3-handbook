---
title: "Phép nhúng chính tắc"
source: content/T2-algebraic-number-theory/05-geometry-of-numbers/05-geon-embedding.md
source_hash: "d09d9873"
translator: agent
reviewed_by: ""
---

Bây giờ cho $K$ là một trường số có bậc $n$ và ký số $(r_1, r_2)$ (@def:nfld-signature). Ta dùng mọi phép nhúng của $K$ cùng một lúc. Cho $\sigma_1, \dots, \sigma_{r_1}$ là các phép nhúng thực. Từ mỗi cặp phép nhúng phức, chọn một phép nhúng, và gọi các phép nhúng được chọn là $\sigma_{r_1+1}, \dots, \sigma_{r_1+r_2}$. Khi đó mọi phép nhúng là $\sigma_1, \dots, \sigma_{r_1+r_2}$ và các liên hợp $\bar\sigma_{r_1+1}, \dots, \bar\sigma_{r_1+r_2}$.

::: definition def:geon-embedding (Phép nhúng chính tắc)
Ta gọi **phép nhúng chính tắc của một trường số** $K$ là ánh xạ $j_K \colon K \to \mathbb{R}^n$ với
$$ j_K(\alpha) = \bigl( \sigma_1(\alpha), \dots, \sigma_{r_1}(\alpha), \operatorname{Re}\sigma_{r_1+1}(\alpha), \operatorname{Im}\sigma_{r_1+1}(\alpha), \dots, \operatorname{Re}\sigma_{r_1+r_2}(\alpha), \operatorname{Im}\sigma_{r_1+r_2}(\alpha) \bigr) . $$
:::

::: lean def:geon-embedding
:::

Số tọa độ là $r_1 + 2r_2 = n$. Ánh xạ này cộng tính và đơn ánh. Một thứ tự khác của các phép nhúng hoán vị các tọa độ, và một lựa chọn khác trong một cặp đổi dấu một phần ảo. Không điều nào trong đó làm đổi thể tích.

Ta viết một điểm của $\mathbb{R}^n$ là $(x_1, \dots, x_{r_1}, z_1, \dots, z_{r_2})$ với $x_i$ thực và $z_k$ phức, trong đó $z_k$ thay cho hai tọa độ thực. Theo @eq:nfld-trace-norm, chuẩn của $\alpha$ là một hàm của điểm $j_K(\alpha) = (x_1, \dots, z_{r_2})$. Hai phép nhúng của một cặp cho thừa số $z_k\bar z_k$, nên
$$ \operatorname{N}(\alpha) = x_1 \cdots x_{r_1} \, \lvert z_1 \rvert^2 \cdots \lvert z_{r_2} \rvert^2 . $$ {#eq:geon-norm}

::: theorem thm:geon-covolume (Các iđêan là các dàn)
Cho $\mathfrak{a}$ là một iđêan khác không của $\mathcal{O}_K$. Khi đó $j_K(\mathfrak{a})$ là một dàn trong $\mathbb{R}^n$, và
$$ \operatorname{covol}(j_K(\mathfrak{a})) = 2^{-r_2}\sqrt{\lvert d_K \rvert} \cdot \operatorname{N}\mathfrak{a} . $$
Nói riêng $\operatorname{covol}(j_K(\mathcal{O}_K)) = 2^{-r_2}\sqrt{\lvert d_K \rvert}$.
:::

::: proof
Với tư cách nhóm abel, $\mathfrak{a}$ là tự do với một cơ sở $\alpha_1, \dots, \alpha_n$ (@cor:nfld-ideal-rank). Cho $A$ là ma trận thực có các cột $j_K(\alpha_1), \dots, j_K(\alpha_n)$. Nhóm $j_K(\mathfrak{a})$ được sinh bởi các cột này. Vậy ta phải chứng tỏ $\lvert\det A\rvert$ là số trong định lý. Số này khác $0$, và khi đó các cột là một cơ sở của $\mathbb{R}^n$.

Cho $M$ là ma trận phức có một hàng $(\sigma(\alpha_1), \dots, \sigma(\alpha_n))$ ứng với mỗi phép nhúng trong số $n$ phép nhúng $\sigma$ của $K$. Một phép nhúng thực cho cùng một hàng trong $M$ và trong $A$. Một cặp cho hai hàng $z$ và $\bar z$ của $M$, và hai hàng $x$ và $y$ của $A$ với $z = x + iy$. Cộng hàng $\bar z$ vào hàng $z$. Ta được các hàng $2x$ và $\bar z = x - iy$. Trừ một nửa hàng thứ nhất khỏi hàng thứ hai, ta được $2x$ và $-iy$. Các bước này không làm đổi định thức. Vậy mỗi cặp cho một nhân tử $-2i$, và
$$ \det M = \pm(-2i)^{r_2}\det A, \qquad \lvert\det A\rvert = 2^{-r_2}\lvert\det M\rvert . $$ {#eq:geon-det}

Theo @prop:nrmd-square, $(\det M)^2$ là biệt thức của $\alpha_1, \dots, \alpha_n$. Cho $\omega_1, \dots, \omega_n$ là một cơ sở nguyên, và $\alpha_k = \sum_l c_{kl}\omega_l$. Khi đó biệt thức là $\det(c_{kl})^2d_K$ theo @prop:nrmd-change, và $\lvert\det(c_{kl})\rvert = \operatorname{N}\mathfrak{a}$ theo @prop:idfn-norm-determinant. Vậy $\lvert\det M\rvert = \sqrt{\lvert d_K\rvert} \cdot \operatorname{N}\mathfrak{a}$.
:::

::: lean thm:geon-covolume
:::

Vậy căn bậc hai của biệt thức, mà Chương 2 đã định nghĩa bằng các vết, là một thể tích, sai khác một lũy thừa của $2$. Bình phương của @eq:geon-det cho $\mathcal{O}_K$ là $d_K = (-4)^{r_2}(\det A)^2$. Nó lại cho thấy dấu của $d_K$ là $(-1)^{r_2}$.

::: example ex:geon-covolumes (Ba vành các số nguyên)
1. Với $K = \mathbb{Q}(\sqrt2)$, các vectơ $j_K(1) = (1, 1)$ và $j_K(\sqrt2) = (\sqrt2, -\sqrt2)$ là một cơ sở của $j_K(\mathcal{O}_K)$. Định thức là $-2\sqrt2$, và đối thể tích là $\sqrt8 = \sqrt{d_K}$. Đây là phần dưới của @fig:nfld-real-dense.
2. Với $K = \mathbb{Q}(\sqrt{-5})$, cơ sở là $(1, 0)$, $(0, \sqrt5)$. Đối thể tích $\sqrt5$ là $\frac12\sqrt{20}$, đúng như định lý nói với $r_2 = 1$.
3. Với $K = \mathbb{Q}(\theta)$ trong đó $\theta = \sqrt[3]2$, ta có $\mathcal{O}_K = \mathbb{Z}[\theta]$ và $d_K = -108$ (@sec:nrmd-finding). Dàn nằm trong $\mathbb{R} \times \mathbb{C} = \mathbb{R}^3$, và đối thể tích của nó là $\frac12\sqrt{108} = 3\sqrt3 = 5.19\ldots$.
:::

::: pitfall pit:geon-normalization (Nhân tử $2^{-r_2}$)
Một số sách đồng nhất $\mathbb{C}$ với $\mathbb{R}^2$ theo cách khác, hoặc nhân diện tích trong mỗi tọa độ phức với $2$. Trong [@neukirch1999, Chapter I], thể tích bằng $2^{r_2}$ lần thể tích của chúng ta, nên đối thể tích của $\mathcal{O}_K$ ở đó là $\sqrt{\lvert d_K \rvert}$. Thể tích của các tập lồi cũng nhận nhân tử đó. Vậy định lý Minkowski cho cùng các phần tử trong cả hai trường hợp, nhưng không được trộn thể tích của hai cuốn sách.
:::

@fig:geon-real-field cho thấy dàn của $\mathbb{Q}(\sqrt2)$ với một hình vuông quanh $0$. Trên hình vuông, tổng $\lvert x \rvert + \lvert y \rvert$ bị chặn, nên tích $\lvert xy \rvert$ cũng bị chặn. Đây là ý tưởng của mục tiếp theo.

::: figure fig:geon-real-field {fig=t2-geon-real-field width=0.68}
Các số nguyên của $\mathbb{Q}(\sqrt2)$ dưới dạng các điểm $(\alpha, \alpha')$ của mặt phẳng, trong đó $\alpha'$ là liên hợp của $\alpha$. Hình vuông $\lvert x \rvert + \lvert y \rvert \leq t$ có diện tích $2t^2 = 4\sqrt8$, nên nó phải chứa một điểm của dàn ngoài $0$. Nó chứa $\pm(1, 1)$. Hình vuông nằm giữa các đường cong $xy = \pm t^2/4$, nên các điểm của nó có chuẩn với giá trị tuyệt đối nhiều nhất là $\sqrt2$.
:::

::: check chk:geon-embedding
1. Viết $j_K$ cho $K = \mathbb{Q}(i)$, và tìm đối thể tích của iđêan $(2 + i)$.
2. Tìm đối thể tích của $j_K(\mathcal{O}_K)$ với $K = \mathbb{Q}(\sqrt{-3})$ và $K = \mathbb{Q}(\sqrt5)$.
3. Trường $K = \mathbb{Q}(\zeta_5)$ có biệt thức $125$. Tìm $r_1$, $r_2$ và đối thể tích của $j_K(\mathcal{O}_K)$.
:::
