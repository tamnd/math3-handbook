---
title: "Quy hoạch lồi và điều kiện Slater"
source: content/C4-optimization/03-optimality-kkt/06-kkt-convex.md
source_hash: "33b0d007"
translator: agent
reviewed_by: ""
---

Với một quy hoạch lồi, bức tranh gọn hơn so với @sec:kkt-theorem. Các điều kiện KKT là đủ cho một cực tiểu toàn cục, không cần điều kiện chính quy và không cần điều kiện bậc hai. Và một điều kiện chính quy kiểu mới, xét toàn bộ tập chấp nhận được chứ không xét một điểm, làm cho chúng là cần. Trong mục này, bài toán @eq:kkt-problem là lồi: $f$ và các $g_i$ là lồi và các $h_j$ là afin.

## Các điều kiện là đủ

::: theorem thm:kkt-sufficient (Điểm KKT của quy hoạch lồi là điểm cực tiểu)
Cho @eq:kkt-problem là một quy hoạch lồi với $f$ và $g_i$ khả vi. Nếu $x^*$ là một điểm KKT, thì $x^*$ là một điểm cực tiểu toàn cục.
:::

::: proof
Cho $(\lambda, \nu)$ là các nhân tử. Vì $\lambda \ge 0$ và các $h_j$ là afin, hàm $\mathcal{L}(x) = \mathcal{L}(x, \lambda, \nu)$ lồi theo $x$, và $\nabla \mathcal{L}(x^*) = 0$. Theo @thm:cvxf-first-order, $\mathcal{L}(x) \ge \mathcal{L}(x^*)$ với mọi $x$. Với $x$ chấp nhận được,
$$ f(x) \ge f(x) + \sum_i \lambda_i g_i(x) + \sum_j \nu_j h_j(x) = \mathcal{L}(x) \ge \mathcal{L}(x^*) = f(x^*) , $$
trong đó bước đầu dùng $\lambda_i g_i(x) \le 0$ và $h_j(x) = 0$, và bước cuối dùng điều kiện bù.
:::

::: lean thm:kkt-sufficient
:::

Chứng minh cho thấy nhiều hơn: $x^*$ cực tiểu hóa $\mathcal{L}(\cdot, \lambda, \nu)$ trên toàn bộ $\mathbb{R}^n$, không chỉ trên $S$. Các ràng buộc đã được chuyển vào hàm mục tiêu với các giá đúng. Chương 4 xây dựng bài toán đối ngẫu trên ý tưởng này.

## Điều kiện Slater

Chiều ngược lại cần một điều kiện chính quy. Cực tiểu hóa $f(x) = x$ với ràng buộc $g(x) = x^2 \le 0$. Đây là một quy hoạch lồi có tập chấp nhận được là $\{ 0 \}$, nên $x^* = 0$. Nhưng $\nabla g(0) = 0$, và $1 + \lambda \cdot 0 = 0$ vô nghiệm. Tập chấp nhận được quá mỏng: không điểm nào thỏa mãn ràng buộc một cách ngặt.

::: definition def:kkt-slater (Điều kiện Slater)
Một quy hoạch lồi thỏa mãn **điều kiện Slater** nếu nó có một **điểm Slater**: một điểm $\bar x$ với $g_i(\bar x) < 0$ với mọi $i$ và $h_j(\bar x) = 0$ với mọi $j$.
:::

::: lean def:kkt-slater
:::

Điều kiện Slater là một tính chất của bài toán như một tổng thể, và nó dễ kiểm tra: một điểm là đủ. Với bài toán mở đầu, $(0, 0)$ là một điểm Slater. Với bài toán danh mục đầu tư @eq:kkt-markowitz với các bất đẳng thức $-w_i \le 0$, một điểm Slater là một danh mục với mọi $w_i > 0$ và lợi suất kỳ vọng $r$. Có một điểm như vậy khi $r$ nằm thực sự giữa giá trị nhỏ nhất và giá trị lớn nhất của các $\mu_i$.

::: theorem thm:kkt-convex-slater (Định lý KKT cho quy hoạch lồi) {lean="none: Mathlib không có định lý đối ngẫu mạnh cho bài toán quy hoạch lồi"}
Cho $f, g_1, \dots, g_m \colon \mathbb{R}^n \to \mathbb{R}$ lồi, không có ràng buộc đẳng thức, cho điều kiện Slater đúng, và cho $p^*$ hữu hạn. Khi đó có $\lambda^* \ge 0$ với
$$ \inf_{x \in \mathbb{R}^n} \Big( f(x) + \sum_{i=1}^m \lambda^*_i g_i(x) \Big) = p^* . $$ {#eq:kkt-slater-value}
Nếu $x^*$ là một điểm cực tiểu, thì $\lambda^*_i g_i(x^*) = 0$ với mọi $i$ và $x^*$ cực tiểu hóa $\mathcal{L}(\cdot, \lambda^*)$. Nếu thêm nữa $f$ và các $g_i$ khả vi, thì $x^*$ là một điểm KKT với các nhân tử $\lambda^*$.
:::

::: proof
Chứng minh có bốn bước. Viết $g(x) = (g_1(x), \dots, g_m(x))$, và viết $u \le v$ cho các vectơ theo từng thành phần.

1. *Một tập lồi.* Cho $\mathcal{G} = \{ (u, t) \in \mathbb{R}^m \times \mathbb{R} : g(x) \le u \text{ và } f(x) \le t \text{ với ít nhất một } x \}$. Tập này lồi: nếu $x$ ứng với $(u, t)$ và $x'$ ứng với $(u', t')$, thì tính lồi của $f$ và các $g_i$ cho thấy $(1 - s) x + s x'$ ứng với $(1 - s)(u, t) + s (u', t')$. Tập $B = \{ (0, t) : t < p^* \}$ cũng lồi, và nó không giao $\mathcal{G}$. Một điểm $(0, t)$ của $\mathcal{G}$ với $t < p^*$ sẽ đến từ một $x$ chấp nhận được với $f(x) < p^*$.
2. *Một siêu phẳng tách.* Theo @prop:cvxs-disjoint-separation có $(\lambda, \lambda_0) \ne 0$ với $\lambda_0 s \le \langle \lambda, u \rangle + \lambda_0 t$ với mọi $s < p^*$ và $(u, t) \in \mathcal{G}$. Cùng với mỗi điểm, tập $\mathcal{G}$ chứa mọi điểm có $u$ lớn hơn và $t$ lớn hơn. Vậy $\lambda \ge 0$ và $\lambda_0 \ge 0$, vì nếu không thì vế phải sẽ không bị chặn dưới. Cho $s \to p^*$ để được $\langle \lambda, u \rangle + \lambda_0 t \ge \lambda_0 p^*$ trên $\mathcal{G}$.
3. *Siêu phẳng không thẳng đứng.* Nếu $\lambda_0 = 0$, thì $\lambda \ne 0$ và $\langle \lambda, u \rangle \ge 0$ trên $\mathcal{G}$. Điểm Slater $\bar x$ cho $(g(\bar x), f(\bar x)) \in \mathcal{G}$, và $\langle \lambda, g(\bar x) \rangle < 0$ vì $\lambda \ge 0$, $\lambda \ne 0$ và $g(\bar x) < 0$. Đây là một mâu thuẫn, nên $\lambda_0 > 0$.
4. *Các nhân tử.* Đặt $\lambda^* = \lambda / \lambda_0 \ge 0$. Với mỗi $x$, điểm $(g(x), f(x))$ nằm trong $\mathcal{G}$, nên $f(x) + \langle \lambda^*, g(x) \rangle \ge p^*$. Với $x$ chấp nhận được, vế trái không vượt quá $f(x)$, và cận dưới đúng của $f$ trên $S$ là $p^*$. Điều này chứng minh @eq:kkt-slater-value. Với một điểm cực tiểu $x^*$, $p^* \le f(x^*) + \langle \lambda^*, g(x^*) \rangle \le f(x^*) = p^*$. Vậy $\langle \lambda^*, g(x^*) \rangle = 0$, điều này cho $\lambda^*_i g_i(x^*) = 0$ với từng số hạng, và $x^*$ đạt cận dưới đúng @eq:kkt-slater-value. Nếu các hàm khả vi, quy tắc Fermat tại điểm cực tiểu không ràng buộc này của $\mathcal{L}(\cdot, \lambda^*)$ cho dòng đầu của @eq:kkt-conditions.
:::

@fig:kkt-slater-separation vẽ chứng minh cho một biến. Độ dốc của đường thẳng tách là $-\lambda^*$, và điều kiện Slater giữ cho đường thẳng không thẳng đứng. Có thể thêm các ràng buộc đẳng thức afin $Ax = b$, với $\mathcal{G}$ trong $\mathbb{R}^m \times \mathbb{R}^p \times \mathbb{R}$ và một điểm Slater thỏa mãn các phương trình. Khi đó bước 3 cũng cần các hàng của $A$ độc lập. S. Boyd và L. Vandenberghe trình bày chi tiết [@boyd2004, Section 5.3.2].

::: figure fig:kkt-slater-separation {fig=c4-kkt-slater-separation width=0.75}
Bài toán "cực tiểu hóa $x^2 + 1$ với ràng buộc $(x - 2)(x - 4) \le 0$", với $p^* = 5$ tại $x^* = 2$. Đường cong là tập các cặp $(g(x), f(x))$ với $0 \le x \le 3$, và tập $\mathcal{G}$ được tô màu nằm phía trên và bên phải của nó. Đường thẳng $t = 5 - 2u$ qua $(0, 5)$ tựa vào $\mathcal{G}$, và độ dốc của nó cho $\lambda^* = 2$.
:::

So sánh điều này với @thm:kkt-licq. Ở đó các nhân tử đến từ một phép tuyến tính hóa địa phương tại $x^*$. Ở đây chúng đến từ một phép tách toàn cục, và chúng tồn tại cả khi các hàm không khả vi. Định lý là nửa đầu của cột mốc của cuốn sách này. Chương 4 hiểu @eq:kkt-slater-value là đối ngẫu mạnh: cận dưới tốt nhất $\inf_x \mathcal{L}(x, \lambda)$ trên mọi $\lambda \ge 0$ bằng $p^*$.

Thêm một hệ quả: các nhân tử thuộc về bài toán, không thuộc về một điểm cực tiểu.

::: proposition prop:kkt-multipliers-independent (Các nhân tử không phụ thuộc vào điểm cực tiểu)
Cho @eq:kkt-problem là một quy hoạch lồi với các hàm khả vi. Nếu $(\lambda^*, \nu^*)$ là các nhân tử của một điểm KKT $x^*$, thì chúng là các nhân tử của mọi điểm cực tiểu.
:::

::: proof
Theo chứng minh của @thm:kkt-sufficient, $x^*$ cực tiểu hóa $\mathcal{L}(\cdot) = \mathcal{L}(\cdot, \lambda^*, \nu^*)$ trên $\mathbb{R}^n$, với giá trị $\mathcal{L}(x^*) = f(x^*) = p^*$. Cho $x^{**}$ là một điểm cực tiểu khác. Khi đó $p^* \le \mathcal{L}(x^{**}) = p^* + \sum_i \lambda^*_i g_i(x^{**}) \le p^*$, nên mỗi $\lambda^*_i g_i(x^{**}) = 0$ và $x^{**}$ cũng cực tiểu hóa $\mathcal{L}$. Quy tắc Fermat cho $\nabla \mathcal{L}(x^{**}) = 0$.
:::

::: lean prop:kkt-multipliers-independent
:::

::: check chk:kkt-convex
Với bài toán "cực tiểu hóa $x^2 + 1$ với ràng buộc $(x - 2)(x - 4) \le 0$", tìm một điểm Slater và nhân tử tại $x^* = 2$. Kiểm tra rằng $x^2 + 1 + 2 (x - 2)(x - 4)$ có giá trị nhỏ nhất $5$ trên $\mathbb{R}$.
:::
