---
title: "Dấu"
source: content/D13-posets-lattices-matroids/06-mobius-functions-of-lattices/04-mfl-signs.md
source_hash: "abfc2498"
translator: agent
reviewed_by: ""
---

Trong $\Pi_4$, các giá trị $\mu(\hat{0}, x)$ là $1$ ở hạng $0$, $-1$ ở hạng $1$, $2$ hoặc $1$ ở hạng $2$, và $-6$ ở hạng $3$. Vậy dấu đổi sau mỗi bước của hạng, và không giá trị nào bằng $0$. Trong dàn ước $D_{12}$, dấu đổi theo cùng cách đó, nhưng có hai giá trị bằng $0$. @fig:mfl-signs cho thấy cả hai dàn. Mục này chứng minh rằng trong một dàn nửa môđula, dấu luôn thay đổi như vậy, và tìm các phần tử mà tại đó giá trị bằng $0$.

::: figure fig:mfl-signs {fig=d13-mfl-signs width=1.0}
Các giá trị $\mu(\hat{0}, x)$ tại mỗi phần tử $x$. Bên trái: dàn phân hoạch $\Pi_4$, với các hạng từ $0$ đến $3$ tính từ dưới lên. Bên phải: dàn ước $D_{12}$, trong đó nhãn $d{:}\,v$ tại ước $d$ cho giá trị $v = \mu(1, d)$. Hai chấm rỗng có giá trị $0$. Trong cả hai dàn, dấu ở hạng $k$ là $(-1)^k$, hoặc giá trị bằng $0$.
:::

## Định lý về dấu

Nửa môđula được hiểu như trong Chương 4: $x \wedge y \lessdot x$ kéo theo $y \lessdot x \vee y$ (@def:dml-semimodular). Theo @thm:dml-semimodular, một dàn nửa môđula hữu hạn là phân bậc. Vậy nó có hàm hạng $\rho$ của @def:mob-graded, và mỗi xích tối đại của một đoạn $[x, y]$ có độ dài $\rho(y) - \rho(x)$. Một đoạn $[x, y]$ của một dàn nửa môđula lại là một dàn nửa môđula, vì nó có cùng các phép hội, phép giao và quan hệ phủ, và hàm hạng của nó là $z \mapsto \rho(z) - \rho(x)$.

::: theorem thm:mfl-sign (Định lý về dấu) {lean="none: Mathlib has `IsUpperModularLattice` and `IncidenceAlgebra.mu`, but not this theorem; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Cho $L$ là một dàn nửa môđula hữu hạn với hàm hạng $\rho$.

1. Với mọi $x \le y$ trong $L$, $(-1)^{\rho(y) - \rho(x)} \mu(x, y) \ge 0$.
2. Nếu $x \in L$ là một hội của các nguyên tử, thì $(-1)^{\rho(x)} \mu(\hat{0}, x) > 0$.
3. Nếu $L$ là một dàn nguyên tử, thì $(-1)^{\rho(y) - \rho(x)} \mu(x, y) > 0$ với mọi $x \le y$ trong $L$.
:::

Ở đây $\hat{0}$ là hội của tập rỗng các nguyên tử, nên phần 2 bao gồm cả $\mu(\hat{0}, \hat{0}) = 1$. Dàn có một phần tử được bao gồm trong cả ba phần. Trong phần 3 ta dùng thuật ngữ của @def:dml-complement: $L$ là một dàn nguyên tử khi mỗi phần tử là một hội của các nguyên tử.

::: proof
Kế hoạch: định lý Weisner với một nguyên tử $a$ viết $\mu(\hat{0}, \hat{1})$ thành số đối của một tổng trên các phần tử $x$ có $x \vee a = \hat{1}$. Tính nửa môđula đặt mọi phần tử $x$ như vậy ở hạng ngay dưới $\hat{1}$, nên mọi hạng tử có cùng dấu. Với phần 2, ta tìm một hạng tử khác $0$.

Phần 1. Chỉ cần chứng minh $(-1)^{\rho(\hat{1})} \mu(\hat{0}, \hat{1}) \ge 0$ cho mỗi dàn nửa môđula hữu hạn. Sau đó ta áp dụng điều này cho đoạn $[x, y]$, là một dàn nửa môđula có hạng $\rho(y) - \rho(x)$ tại phần tử trên cùng của nó. Ta quy nạp theo $\lvert L \rvert$. Nếu $\lvert L \rvert = 1$, thì $\mu(\hat{0}, \hat{1}) = 1$ và $\rho(\hat{1}) = 0$.

Cho $\lvert L \rvert \ge 2$, và chọn một nguyên tử $a$. Theo @eq:mfl-weisner-recursion với $z = \hat{1}$,

$$ \mu(\hat{0}, \hat{1}) = - \sum_{x < \hat{1} \,:\, x \vee a = \hat{1}} \mu(\hat{0}, x) . $$ {#eq:mfl-sign-sum}

Cho $x$ là một hạng tử của tổng này. Khi đó $a \not\le x$, vì nếu không thì $x \vee a = x < \hat{1}$. Vậy $x \wedge a$ nằm dưới $a$ và khác $a$, nên $x \wedge a = \hat{0} \lessdot a$. Điều kiện về quan hệ phủ, dùng cho $a$ và $x$, cho $x \lessdot x \vee a = \hat{1}$. Vậy $\rho(x) = \rho(\hat{1}) - 1$. Đoạn $[\hat{0}, x]$ là một dàn nửa môđula có ít phần tử hơn $L$. Theo giả thiết quy nạp, $(-1)^{\rho(x)} \mu(\hat{0}, x) \ge 0$. Nhân @eq:mfl-sign-sum với $(-1)^{\rho(\hat{1})} = -(-1)^{\rho(x)}$:

$$ (-1)^{\rho(\hat{1})} \mu(\hat{0}, \hat{1}) = \sum_{x < \hat{1} \,:\, x \vee a = \hat{1}} (-1)^{\rho(x)} \mu(\hat{0}, x) \ge 0 . $$ {#eq:mfl-sign-positive}

Phần 2. Các nguyên tử của đoạn $[\hat{0}, x]$ là các nguyên tử của $L$ nằm dưới $x$. Vậy chỉ cần chứng minh: nếu $\hat{1}$ là một hội của các nguyên tử, thì $(-1)^{\rho(\hat{1})} \mu(\hat{0}, \hat{1}) > 0$. Ta lại quy nạp theo $\lvert L \rvert$, và trường hợp $\lvert L \rvert = 1$ như ở trên. Cho $\lvert L \rvert \ge 2$, và chọn một nguyên tử $a$. Theo phần 1, mọi hạng tử của @eq:mfl-sign-positive đều $\ge 0$. Ta tìm một hạng tử $y$ là một hội của các nguyên tử. Theo giả thiết quy nạp trên $[\hat{0}, y]$, hạng tử này $> 0$, và khi đó tổng $> 0$.

Xét các phần tử là hội của các nguyên tử và không nằm trên $a$. Phần tử $\hat{0}$ là một trong số đó. Trong số các phần tử đó, chọn một phần tử tối đại $y$. Khi đó $a \not\le y$. Ta chỉ ra rằng $y \vee a = \hat{1}$. Giả sử $y \vee a < \hat{1}$. Vì $\hat{1}$ là một hội của các nguyên tử, có một nguyên tử $b$ không nằm dưới $y \vee a$. Khi đó $b \not\le y$, nên $y < y \vee b$, và $y \vee b$ là một hội của các nguyên tử. Theo cách chọn $y$, phần tử $y \vee b$ nằm trên $a$. Điều kiện về quan hệ phủ, dùng cho $b$ và $y$, cho $y \lessdot y \vee b$, vì $y \wedge b = \hat{0} \lessdot b$. Bây giờ $y < y \vee a \le y \vee b$, vì $a \le y \vee b$. Vì $y \vee b$ phủ $y$, điều này buộc $y \vee a = y \vee b$. Khi đó $b \le y \vee a$, mâu thuẫn với cách chọn $b$. Vậy $y \vee a = \hat{1}$, và $y < \hat{1}$, vì $a \not\le y$. Vậy $y$ là một hạng tử của @eq:mfl-sign-positive.

Phần 3. Cho $x \le y$. Ta chỉ ra rằng $y$ là một hội của các nguyên tử của đoạn $[x, y]$. Khi đó phần 2, áp dụng cho dàn nửa môđula $[x, y]$, cho khẳng định. Viết $y$ thành một hội của các nguyên tử $p_1, \dots, p_k$ của $L$, điều này làm được vì $L$ là một dàn nguyên tử. Khi đó $y = x \vee p_1 \vee \dots \vee p_k$, vì $x \le y$. Nếu $p_i \le x$, ta có thể bỏ hạng tử $p_i$. Nếu $p_i \not\le x$, thì $x \wedge p_i = \hat{0} \lessdot p_i$, và điều kiện về quan hệ phủ cho $x \lessdot x \vee p_i$. Vậy $x \vee p_i$ là một nguyên tử của $[x, y]$. Do đó $y$ là hội của các nguyên tử $x \vee p_i$ của $[x, y]$ với $p_i \not\le x$. Nếu không có nguyên tử nào như vậy, thì $y = x$ là hội của tập rỗng trong $[x, y]$.
:::

Chiều ngược lại của phần 2 cũng đúng: nếu $x$ không phải là một hội của các nguyên tử, thì $\mu(\hat{0}, x) = 0$. Điều này đúng trong mọi dàn hữu hạn, và @cor:mfl-atoms ở mục sau chứng minh nó. Vậy trong một dàn nửa môđula hữu hạn, $\mu(\hat{0}, x) \ne 0$ khi và chỉ khi $x$ là một hội của các nguyên tử. Trong $D_{12}$ các nguyên tử là $2$ và $3$. Các hội của chúng là $1$, $2$, $3$ và $6$, và đó là bốn phần tử có giá trị khác $0$ trong @fig:mfl-signs.

Dàn phân hoạch là dàn nửa môđula (@prop:dml-partitions) và là dàn nguyên tử, nên phần 3 áp dụng được. Chứng minh cũng cho một cách tính. Theo @eq:mfl-sign-positive và @eq:mfl-weisner-recursion với một nguyên tử $a$, $\lvert \mu(\hat{0}, \hat{1}) \rvert$ là tổng của $\lvert \mu(\hat{0}, x) \rvert$ trên các phần tử $x \lessdot \hat{1}$ với $a \not\le x$. Trong $\Pi_4$ với $a = 12$, đó là bốn phân hoạch của @sec:mfl-opening, và $6 = 2 + 2 + 1 + 1$. Các phép thử của `examples/D13/mobiuslat` kiểm tra cả ba phần trên 34 dàn nửa môđula có nhiều nhất 7 phần tử và trên $\Pi_n$ với $n \le 5$. Chúng cũng kiểm tra rằng $\mu(\hat{0}, x) \ne 0$ khi và chỉ khi $x$ là một hội của các nguyên tử.

Tính nửa môđula là cần thiết cho phần 1, và @exr:mfl-small đưa ra một dàn phân bậc mà ở đó dấu sai.

::: check chk:mfl-signs

1. Dùng phần 3 của @thm:mfl-sign để tìm dấu của $\mu(12, \hat{1})$ trong $\Pi_4$. Sau đó tính giá trị đó.
2. Trong dàn ước $D_{36}$, những phần tử $x$ nào có $\mu(1, x) \ne 0$?
3. Chứng minh của phần 1 dùng ở đâu việc $a$ là một nguyên tử, chứ không phải một phần tử bất kỳ nằm trên $\hat{0}$?
:::
