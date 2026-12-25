---
title: "Bài toán tối ưu"
source: content/C4-optimization/03-optimality-kkt/01-kkt-problems.md
source_hash: "c9159574"
translator: agent
reviewed_by: ""
---

Các bài toán của cuốn sách này có một hàm cần cực tiểu hóa và một danh sách ràng buộc. Cực đại hóa $f$ cũng là cực tiểu hóa $-f$, nên chỉ cực tiểu cần một lý thuyết. Mục này cố định các thuật ngữ, và cho hai sự kiện đứng trước mọi điều kiện: khi nào có điểm cực tiểu, và khi nào một điểm cực tiểu địa phương là toàn cục.

## Dạng chuẩn

::: definition def:kkt-problem (Bài toán tối ưu)
Cho $f, g_1, \dots, g_m, h_1, \dots, h_p$ là các hàm từ $\mathbb{R}^n$ vào $\mathbb{R}$. Bài toán
$$ \text{cực tiểu hóa } f(x) \quad \text{với ràng buộc} \quad g_i(x) \le 0 \ (i = 1, \dots, m) , \quad h_j(x) = 0 \ (j = 1, \dots, p) $$ {#eq:kkt-problem}
có **hàm mục tiêu** $f$, các ràng buộc bất đẳng thức $g_i(x) \le 0$ và các ràng buộc đẳng thức $h_j(x) = 0$. **Tập chấp nhận được** $S$ là tập các điểm thỏa mãn mọi ràng buộc, và các phần tử của nó là các **điểm chấp nhận được**. **Giá trị tối ưu** là
$$ p^* = \inf \{ f(x) : x \in S \} , $$
với $p^* = +\infty$ khi $S$ rỗng và $p^* = -\infty$ khi $f$ không bị chặn dưới trên $S$. Một điểm $x^* \in S$ là một *điểm cực tiểu toàn cục* nếu $f(x^*) \le f(x)$ với mọi $x \in S$, và là một *điểm cực tiểu địa phương* nếu có $r > 0$ sao cho $f(x^*) \le f(x)$ với mọi $x \in S$ thỏa $\lVert x - x^* \rVert < r$. Điểm đó là *ngặt* nếu bất đẳng thức là ngặt với $x \ne x^*$.
:::

::: lean def:kkt-problem
:::

Một ràng buộc $u(x) \ge v(x)$ được viết thành $v(x) - u(x) \le 0$, và một hộp $l \le x \le u$ là $2n$ ràng buộc. Trong bài toán mở đầu $n = 2$, $m = 2$ và $p = 0$, với $g_1(x, y) = x^2 + y^2 - 5$ và $g_2(x, y) = y - 1$. Điểm cực tiểu là $(2, 1)$ và $p^* = -4$. Một điểm cực tiểu thường được gọi là một nghiệm. Giá trị $p^*$ tồn tại trong mọi trường hợp, nhưng một điểm cực tiểu thì có thể không. Với $f(x) = e^x$ trên $\mathbb{R}$, $p^* = 0$ và không điểm nào đạt giá trị đó.

::: proposition prop:kkt-existence (Sự tồn tại của điểm cực tiểu)
Cho $f$, $g_i$ và $h_j$ liên tục và tập chấp nhận được $S$ khác rỗng. Khi đó $S$ đóng, và $f$ có một điểm cực tiểu toàn cục trên $S$ trong mỗi trường hợp sau.

1. $S$ bị chặn.
2. $f$ là bức: $f(x) \to \infty$ khi $\lVert x \rVert \to \infty$.
:::

::: proof
Mỗi tập $\{ g_i \le 0 \}$ và $\{ h_j = 0 \}$ là đóng vì là nghịch ảnh của một tập đóng qua một hàm liên tục, nên giao $S$ của chúng là đóng. Trong trường hợp 1, $S$ là compact, và @thm:extreme-value-rn cho một điểm cực tiểu. Trong trường hợp 2, lấy $x_0 \in S$. Có một số $R$ sao cho $f(x) > f(x_0)$ với $\lVert x \rVert > R$. Tập $K = \{ x \in S : \lVert x \rVert \le R \}$ là compact và chứa $x_0$, nên $f$ có một điểm cực tiểu $x^*$ trên $K$. Với $x \in S \setminus K$, $f(x) > f(x_0) \ge f(x^*)$. Vậy $x^*$ cực tiểu hóa $f$ trên toàn bộ $S$.
:::

::: lean prop:kkt-existence
:::

Trường hợp 2 là @prop:ext-coercive-min của N2 khi có ràng buộc. Trong bài toán mở đầu, $S$ bị chặn, nên trường hợp 1 áp dụng được.

## Bài toán lồi

::: definition def:kkt-convex-problem (Bài toán tối ưu lồi)
Bài toán @eq:kkt-problem là một **bài toán tối ưu lồi**, hay một **quy hoạch lồi**, nếu $f$ và $g_1, \dots, g_m$ là lồi và $h_1, \dots, h_p$ là afin.
:::

::: lean def:kkt-convex-problem
:::

Tập chấp nhận được của một quy hoạch lồi là lồi. Mỗi tập $\{ g_i \le 0 \}$ là một tập mức dưới của một hàm lồi, mỗi tập $\{ h_j = 0 \}$ là một siêu phẳng, hoặc toàn bộ $\mathbb{R}^n$, hoặc rỗng, và giao của các tập lồi là lồi. Các ràng buộc đẳng thức phải là afin: $\{ x^2 + y^2 - 1 = 0 \}$ là một đường tròn, không lồi, mặc dù $x^2 + y^2 - 1$ là một hàm lồi. Bài toán mở đầu là lồi, vì $f$ tuyến tính và cả hai $g_i$ đều lồi.

::: proposition prop:kkt-local-global (Điểm cực tiểu địa phương của bài toán lồi là toàn cục)
Với một bài toán tối ưu lồi, mỗi điểm cực tiểu địa phương là một điểm cực tiểu toàn cục, và tập các điểm cực tiểu là lồi. Nếu $f$ lồi ngặt, có nhiều nhất một điểm cực tiểu.
:::

::: proof
Cho $x^*$ là một điểm cực tiểu địa phương với bán kính $r$, và giả sử $f(y) < f(x^*)$ với một $y \in S$ nào đó. Với $t > 0$ nhỏ, điểm $x_t = (1 - t) x^* + t y$ nằm trong $S$, vì $S$ lồi, và $\lVert x_t - x^* \rVert < r$. Theo tính lồi, $f(x_t) \le (1 - t) f(x^*) + t f(y) < f(x^*)$, mâu thuẫn. Các điểm cực tiểu tạo thành tập $\{ x \in S : f(x) \le p^* \}$, giao của $S$ với một tập mức dưới của $f$, nên tập này lồi. Nếu $x \ne y$ là hai điểm cực tiểu và $f$ lồi ngặt, thì $f(\frac12 (x + y)) < p^*$ tại một điểm chấp nhận được, điều này không thể xảy ra.
:::

::: lean prop:kkt-local-global
:::

Đây là @prop:cvxf-minimizers của Chương 2 với $f + \iota_S$ thay cho $f$. Nếu không có tính lồi, mệnh đề sai: $f(x) = x^4 - 2x^2 + \frac{x}{2}$ có hai điểm cực tiểu địa phương trên $\mathbb{R}$, gần $x = -1.06$ và $x = 0.93$, và chỉ điểm thứ nhất là toàn cục.

## Bài toán danh mục đầu tư

Một nhà đầu tư chia một ngân sách cho $n$ tài sản. Trọng số $w_i$ là phần ngân sách đặt vào tài sản $i$, nên $w_1 + \dots + w_n = 1$. Lợi suất của tài sản $i$ là một số ngẫu nhiên với kỳ vọng $\mu_i$, và các lợi suất có [[sample-covariance|ma trận hiệp phương sai]] $\Sigma$, được ước lượng từ dữ liệu như trong A1, Chương 14. Danh mục $w$ có lợi suất kỳ vọng $\mu^{\mathsf T} w$ và phương sai $w^{\mathsf T} \Sigma w$. H. Markowitz đề xuất chọn $w$ để phương sai, tức rủi ro, nhỏ nhất có thể với một lợi suất kỳ vọng $r$ cho trước [@markowitz1952]:
$$ \text{cực tiểu hóa } w^{\mathsf T} \Sigma w \quad \text{với ràng buộc} \quad \mu^{\mathsf T} w = r , \quad w_1 + \dots + w_n = 1 , \quad w \ge 0 . $$ {#eq:kkt-markowitz}
Các ràng buộc $w \ge 0$ cấm bán khống, và một số phiên bản bỏ chúng đi. Một ma trận hiệp phương sai là nửa xác định dương, nên hàm mục tiêu là lồi, và @eq:kkt-markowitz là một quy hoạch lồi. Tập chấp nhận được là một đa diện lồi, nên theo @prop:kkt-existence có một điểm cực tiểu khi tập này khác rỗng. @sec:kkt-worked giải bài toán cho ba tài sản.

::: check chk:kkt-problems
Viết bài toán "cực đại hóa $xy$ với ràng buộc $x + y \le 4$, $x \ge 0$ và $y \ge 0$" ở dạng @eq:kkt-problem. Có điểm cực tiểu không? Bài toán có là một quy hoạch lồi không? Bài toán "cực đại hóa $\log x + \log y$ với ràng buộc $x + y \le 4$" có là một quy hoạch lồi không, sau khi đổi thành bài toán cực tiểu?
:::
