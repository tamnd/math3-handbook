---
title: Tích hữu hạn
source: content/G1-topology/05-compact-spaces/03-tcpt-finite-products.md
source_hash: "4d9b0889"
translator: agent
reviewed_by: ""
---

N3 đã chứng minh bằng dãy rằng tích của hai không gian mêtric compact là compact (@prop:cpt-product-two). Trong một không gian tôpô ta dùng các phủ, và công cụ là bổ đề ống. Trong một tích $X \times Y$, một ống quanh một lát cắt $\{ x \} \times Y$ là một tập $W \times Y$ với $W$ mở trong $X$ và $x \in W$.

::: theorem thm:tcpt-tube (Bổ đề ống)
Cho $X$ là một không gian tôpô, cho $Y$ là compact, và cho $x \in X$. Khi đó mỗi tập mở $N$ của $X \times Y$ chứa lát cắt $\{ x \} \times Y$ đều chứa một ống $W \times Y$ quanh lát cắt đó.
:::

::: lean thm:tcpt-tube
:::

Ý tưởng chứng minh nằm trong @fig:tcpt-tube: phủ lát cắt bằng hữu hạn tập mở cơ sở nằm trong $N$, và lấy $W$ là giao của các nhân tử thứ nhất của chúng. @exr:tcpt-tube-proof yêu cầu bạn viết chi tiết.

::: figure fig:tcpt-tube {fig=g1-tcpt-tube width=0.85}
Trái: một tập mở $N$ của $X \times Y$ chứa lát cắt $\{ x \} \times Y$, với hữu hạn hình hộp $U_i \times V_i$ nằm trong $N$ phủ lát cắt. Giao $W$ của các tập $U_i$ cho ống $W \times Y$. Phải: tập mở $\{ (x, y) : |x y| < 1 \}$ của $\mathbb{R} \times \mathbb{R}$ chứa lát cắt $\{ 0 \} \times \mathbb{R}$ nhưng không chứa ống nào quanh nó.
:::

Phần bên phải của hình cho thấy bổ đề cần $Y$ compact. Mỗi ống $(-\varepsilon, \varepsilon) \times \mathbb{R}$ chứa điểm $(\varepsilon/2, 2/\varepsilon)$, tại đó $|x y| = 1$.

::: theorem thm:tcpt-finite-product (Tích hữu hạn)
Tích của hữu hạn không gian compact là compact.
:::

::: proof
Bằng quy nạp, chỉ cần xét hai không gian $X$ và $Y$. Cho $\mathcal{U}$ là một phủ mở của $X \times Y$. Với mỗi $x \in X$, lát cắt $\{ x \} \times Y$ đồng phôi với $Y$, nên nó compact, và hữu hạn tập của $\mathcal{U}$ phủ nó. Cho $N_x$ là hợp của các tập đó. Theo @thm:tcpt-tube, $N_x$ chứa một ống $W_x \times Y$. Các tập mở $W_x$ phủ $X$, nên hữu hạn tập trong số đó, $W_{x_1}, \dots, W_{x_m}$, phủ $X$. Khi đó các ống $W_{x_j} \times Y$ phủ $X \times Y$. Mỗi ống được phủ bởi hữu hạn tập của $\mathcal{U}$, nên hữu hạn tập của $\mathcal{U}$ phủ $X \times Y$.
:::

::: lean thm:tcpt-finite-product
:::

Với định lý này ta lại có định lý Heine-Borel. Một hình hộp $[a_1, b_1] \times \dots \times [a_n, b_n]$ là compact vì là tích của các khoảng compact. Một tập con đóng và bị chặn của $\mathbb{R}^n$ nằm trong một hình hộp như vậy, nên nó compact theo @thm:tcpt-closed-subset. Ngược lại, một tập con compact của $\mathbb{R}^n$ là đóng theo @thm:tcpt-compact-closed, và nó bị chặn, vì các hình cầu mở bán kính $k$ tâm $0$ phủ nó.

Định lý cũng có một chiều đảo. Nếu $X \times Y$ compact và khác rỗng thì $X$ và $Y$ compact, vì là ảnh của các phép chiếu (@thm:tcpt-image). Chương 9 chứng minh rằng mỗi tích các không gian compact là compact, với số nhân tử bất kỳ. Bổ đề ống không cho kết quả này, vì nó thêm từng nhân tử một.

::: check chk:tcpt-products
1. Chứng minh rằng mặt xuyến $S^1 \times S^1$ và mặt trụ $S^1 \times [0, 1]$ là compact.
2. Tập $[0, 1] \times \mathbb{R}$ có compact không? Tập $\{ (x, y) : x^2 + y^4 \le 1 \}$ của mặt phẳng có compact không?
3. Cho $X$ là compact. Chứng minh rằng phép chiếu $X \times Y \to Y$ là một ánh xạ đóng. (Dùng bổ đề ống cho phần bù của một tập đóng.)
:::
