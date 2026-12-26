---
title: "Đối ngẫu yếu"
source: content/C4-optimization/04-lagrange-duality/02-ldual-weak.md
source_hash: "cc950a4c"
translator: agent
reviewed_by: ""
---

Mỗi giá trị của hàm đối ngẫu là một cận dưới của $p^*$. Cận tốt nhất là giá trị của một bài toán mới.

::: definition def:ldual-dual-problem (Bài toán đối ngẫu)
**Bài toán đối ngẫu** của bài toán gốc là
$$ \text{cực đại hóa } q(\lambda, \nu) \quad \text{với ràng buộc} \quad \lambda \ge 0 . $$ {#eq:ldual-dual-problem}
Một cặp $(\lambda, \nu)$ là chấp nhận được đối ngẫu nếu $\lambda \ge 0$ và $q(\lambda, \nu) > -\infty$. Giá trị tối ưu của bài toán đối ngẫu là $d^* = \sup \{ q(\lambda, \nu) : \lambda \ge 0 \}$, và một cặp đạt giá trị đó là tối ưu đối ngẫu.
:::

::: lean def:ldual-dual-problem
:::

Bài toán đối ngẫu là một bài toán lồi theo nghĩa của Chương 3: nó cực đại hóa một hàm lõm trên một tập lồi, tức là cực tiểu hóa hàm lồi $-q$. Điều này đúng dù bài toán gốc có lồi hay không. Bài toán đối ngẫu có $m + p$ biến, mỗi biến cho một ràng buộc, và chỉ có các ràng buộc dấu $\lambda \ge 0$. Điều kiện $q > -\infty$ thường cho thêm ràng buộc, như trong @prop:ldual-lp-dual. Ở đó bài toán đối ngẫu của quy hoạch tuyến tính trở thành "cực đại hóa $-\langle b, \nu \rangle$ với ràng buộc $A^{\mathsf T} \nu + c \ge 0$", vì $\lambda = c + A^{\mathsf T} \nu$ phải $\ge 0$. Với $y = -\nu$, đây là quy hoạch tuyến tính
$$ \text{cực đại hóa } \langle b, y \rangle \quad \text{với ràng buộc} \quad A^{\mathsf T} y \le c , $$ {#eq:ldual-lp-dual}
bài toán đối ngẫu của Chương 5.

::: theorem thm:ldual-weak (Đối ngẫu yếu)
$d^* \le p^*$.
:::

::: proof
Cho $x$ chấp nhận được và $\lambda \ge 0$. Khi đó $\lambda_i g_i(x) \le 0$ và $h_j(x) = 0$, nên
$$ q(\lambda, \nu) \le \mathcal{L}(x, \lambda, \nu) = f(x) + \sum_i \lambda_i g_i(x) + \sum_j \nu_j h_j(x) \le f(x) . $$
Lấy infimum trên các $x$ chấp nhận được và supremum trên $\lambda \ge 0$ và $\nu$.
:::

::: lean thm:ldual-weak
:::

Bất đẳng thức này được gọi là **đối ngẫu yếu**. Nó đúng với mọi bài toán, lồi hay không, và không cần giả thiết nào cả. Nếu $p^* = -\infty$, nó cho $d^* = -\infty$, nên bài toán đối ngẫu không có cặp chấp nhận được nào. Nếu bài toán đối ngẫu không bị chặn trên, bài toán gốc không có điểm chấp nhận được.

::: definition def:ldual-gap (Khe đối ngẫu)
**Khe đối ngẫu** của bài toán là $p^* - d^*$, khi cả hai hữu hạn. Với một $x$ chấp nhận được và một cặp chấp nhận được đối ngẫu $(\lambda, \nu)$, số $f(x) - q(\lambda, \nu) \ge 0$ là khe của cặp đó.
:::

::: lean def:ldual-gap
:::

Khe của một cặp là một số mà chương trình có thể tính, và nó chặn khoảng cách tới giá trị tối ưu từ cả hai phía.

::: corollary cor:ldual-certificate (Các điểm đối ngẫu làm chứng chỉ)
Cho $x$ chấp nhận được và $(\lambda, \nu)$ chấp nhận được đối ngẫu. Khi đó
$$ q(\lambda, \nu) \le d^* \le p^* \le f(x) , $$
nên giá trị tại $x$ cách giá trị tối ưu không quá $f(x) - q(\lambda, \nu)$. Nếu khe của cặp bằng $0$, thì $x$ là tối ưu gốc, $(\lambda, \nu)$ là tối ưu đối ngẫu, và $p^* = d^*$.
:::

::: lean cor:ldual-certificate
:::

Một chương trình khẳng định đã tìm được một điểm cực tiểu xấp xỉ có thể đính kèm một cặp chấp nhận được đối ngẫu làm chứng chỉ. Bất kỳ ai cũng có thể kiểm tra khẳng định đó bằng cách tính hai số. Chương trình của @sec:ldual-function tính các cận dưới $q(\lambda)$ như vậy cho một quy hoạch toàn phương, và các phương pháp của Chương 9 dừng khi khe của một cặp nhỏ hơn một dung sai.

## Một cận cho một bài toán khó

Đối ngẫu yếu có ích nhất khi bài toán gốc khó. Với bài toán phân hoạch, @prop:ldual-partition-bound cho cận $n \lambda_{\min}$ từ một trị riêng. Lấy $n = 10$ và ma trận có các phần tử
$$ W_{ij} = (ij \bmod 7) - 3 \quad (i \ne j) , \qquad W_{ii} = 0 , $$
trong đó $ij \bmod 7$ là số dư khi chia $ij$ cho $7$. Một chương trình thử tất cả $2^{10} = 1024$ vectơ dấu tìm được $p^* = -94$. Trị riêng nhỏ nhất của $W$ xấp xỉ $-10.04$, cho cận $-100.4$. Cận đối ngẫu tốt nhất tốt hơn: cực đại hóa bằng số $q$ trên các $\nu$ có $W + \operatorname{diag} \nu$ nửa xác định dương cho $d^*$ gần $-95.45$. Vậy khe xấp xỉ $1.45$, và nó dương. Với $n = 40$, việc tìm kiếm sẽ mất $2^{40} \approx 10^{12}$ bước, nhưng cận trị riêng chỉ tốn một phép tính trị riêng, và $d^*$ tốn một bài toán lồi với $40$ biến.

Bài toán đối ngẫu của bài toán phân hoạch là một quy hoạch nửa xác định, và Chương 9 tính các bài toán đối ngẫu như vậy bằng phương pháp điểm trong. M. Goemans và D. Williamson đã làm tròn nghiệm của một quy hoạch nửa xác định có liên quan chặt chẽ để được một phân hoạch tốt.

::: check chk:ldual-weak
Với "cực tiểu hóa $x^2 + 1$ với ràng buộc $(x - 2)(x - 4) \le 0$", điểm $x = 2.1$ chấp nhận được. Dùng $\lambda = 1.8$ để chặn khoảng cách từ $f(2.1)$ tới $p^*$, mà không cần biết $p^*$.
:::
