---
title: "Điểm yên ngựa và minimax"
source: content/C4-optimization/04-lagrange-duality/03-ldual-saddle.md
source_hash: "3b9ac268"
translator: agent
reviewed_by: ""
---

Cả bài toán gốc và bài toán đối ngẫu đều có thể viết bằng hàm Lagrange. Các ràng buộc của bài toán gốc biến mất vào một supremum trên các giá.

::: proposition prop:ldual-sup-lagrange (Bài toán gốc như một supremum)
Với $x \in D$,
$$ \sup_{\lambda \ge 0, \, \nu} \mathcal{L}(x, \lambda, \nu) = \begin{cases} f(x) & \text{nếu } x \text{ chấp nhận được,} \\ +\infty & \text{trong trường hợp khác.} \end{cases} $$
Vậy $p^* = \inf_{x \in D} \sup_{\lambda \ge 0, \nu} \mathcal{L}(x, \lambda, \nu)$ và $d^* = \sup_{\lambda \ge 0, \nu} \inf_{x \in D} \mathcal{L}(x, \lambda, \nu)$.
:::

::: proof
Nếu $g_i(x) > 0$ với một $i$ nào đó, cho $\lambda_i \to \infty$ và các giá khác bằng $0$. Nếu $h_j(x) \ne 0$, cho $\nu_j \to \pm\infty$ cùng dấu với $h_j(x)$. Trong cả hai trường hợp $\mathcal{L} \to +\infty$. Nếu $x$ chấp nhận được, thì mỗi $\lambda_i g_i(x) \le 0$ và mỗi $h_j(x) = 0$, nên $\mathcal{L}(x, \lambda, \nu) \le f(x)$, với dấu bằng tại $\lambda = 0$. Công thức cho $d^*$ chính là định nghĩa của $q$.
:::

::: lean prop:ldual-sup-lagrange
:::

Vậy bài toán gốc yêu cầu người cực tiểu hóa đi trước, đối đầu với một đối thủ chọn các giá sau đó. Bài toán đối ngẫu cho các giá đi trước. Đối ngẫu yếu nói rằng đi sau không bao giờ thiệt hơn, và điều này đúng với mọi hàm hai biến.

::: proposition prop:ldual-minimax-inequality (Bất đẳng thức minimax)
Cho $X$ và $Y$ là hai tập bất kỳ và $F \colon X \times Y \to \mathbb{R}$. Khi đó
$$ \sup_{y \in Y} \inf_{x \in X} F(x, y) \le \inf_{x \in X} \sup_{y \in Y} F(x, y) . $$
:::

::: proof
Với mọi $x' \in X$ và $y' \in Y$, $\inf_x F(x, y') \le F(x', y') \le \sup_y F(x', y)$. Vế trái không phụ thuộc vào $x'$, và vế phải không phụ thuộc vào $y'$. Lấy supremum theo $y'$ ở vế trái và infimum theo $x'$ ở vế phải.
:::

::: lean prop:ldual-minimax-inequality
:::

## Điểm yên ngựa

Dấu bằng trong bất đẳng thức minimax, với cả hai giá trị đều đạt được, nghĩa là có một cặp điểm mà không bên nào muốn dịch chuyển.

::: definition def:ldual-saddle-point (Điểm yên ngựa của hàm Lagrange)
Một **điểm yên ngựa của hàm Lagrange** là một bộ ba $(x^*, \lambda^*, \nu^*)$ với $x^* \in D$ và $\lambda^* \ge 0$ sao cho
$$ \mathcal{L}(x^*, \lambda, \nu) \le \mathcal{L}(x^*, \lambda^*, \nu^*) \le \mathcal{L}(x, \lambda^*, \nu^*) \quad \text{với mọi } x \in D , \ \lambda \ge 0 , \ \nu . $$ {#eq:ldual-saddle}
:::

::: lean def:ldual-saddle-point
:::

Điểm $x^*$ cực tiểu hóa $\mathcal{L}(\cdot, \lambda^*, \nu^*)$, và các giá $(\lambda^*, \nu^*)$ cực đại hóa $\mathcal{L}(x^*, \cdot, \cdot)$. Một [[saddle-point|điểm yên ngựa]] trong N2 có cùng hình dạng, cực tiểu theo một số hướng và cực đại theo các hướng khác, nhưng ở đó nó là một điểm tới hạn của một hàm trơn. Ở đây hai nhóm biến có vai trò cố định, và không cần đạo hàm.

::: theorem thm:ldual-saddle (Điểm yên ngựa và khe bằng không)
Một bộ ba $(x^*, \lambda^*, \nu^*)$ là điểm yên ngựa của hàm Lagrange khi và chỉ khi $x^*$ là tối ưu gốc, $(\lambda^*, \nu^*)$ là tối ưu đối ngẫu, và $p^* = d^*$.
:::

::: proof
Cho $(x^*, \lambda^*, \nu^*)$ là một điểm yên ngựa. Theo bất đẳng thức thứ nhất của @eq:ldual-saddle, supremum của $\mathcal{L}(x^*, \cdot, \cdot)$ trên các giá là số hữu hạn $\mathcal{L}(x^*, \lambda^*, \nu^*)$. Theo @prop:ldual-sup-lagrange, $x^*$ chấp nhận được và số này bằng $f(x^*)$. Theo bất đẳng thức thứ hai, $q(\lambda^*, \nu^*) = \mathcal{L}(x^*, \lambda^*, \nu^*)$. Vậy $q(\lambda^*, \nu^*) = f(x^*)$, và @cor:ldual-certificate cho ba khẳng định. Chiều ngược lại là @exr:ldual-saddle-proof.
:::

::: lean thm:ldual-saddle
:::

@fig:ldual-saddle vẽ điểm yên ngựa của ví dụ xuyên suốt @eq:ldual-running như chỗ giao nhau của các đường mức. Điểm $(x^*, \lambda^*) = (2, 2)$ cũng là một điểm yên ngựa theo nghĩa của N2, một điểm tới hạn của $\mathcal{L}$ không phải là cực trị địa phương. Nhưng cực đại theo $\lambda$ không ngặt. Ràng buộc tích cực, nên $g(2) = 0$, và trên đường thẳng $x = 2$ hàm $\mathcal{L}(2, \lambda) = 5 + \lambda g(2) = 5$ là hằng.

::: figure fig:ldual-saddle {fig=c4-ldual-saddle width=0.75}
Các đường mức của $\mathcal{L}(x, \lambda) = x^2 + 1 + \lambda (x - 2)(x - 4)$ ứng với các mức $3, 4, 5, 6$ và $7$. Đường mức $\mathcal{L} = 5$, màu nhấn, gồm đường thẳng $x = 2$ và đường cong $\lambda = (x + 2)/(4 - x)$, và hai đường cắt nhau tại điểm yên ngựa $(2, 2)$. Dọc theo đường thẳng $\lambda = 2$, hàm $3(x - 2)^2 + 5$ đạt cực tiểu tại $x = 2$.
:::

## Trò chơi

Bất đẳng thức minimax lúc đầu là một phát biểu về trò chơi. Hai người chơi chọn cùng lúc. Người chơi hàng chọn một hàng $i$ của một ma trận $A$ cỡ $m \times n$, người chơi cột chọn một cột $j$, và người chơi cột trả $A_{ij}$ cho người chơi hàng. Người chơi hàng muốn khoản trả lớn, còn người chơi cột muốn nó nhỏ. Một chiến lược hỗn hợp là một vectơ xác suất, $y \in \Delta_m$ cho người chơi hàng và $x \in \Delta_n$ cho người chơi cột, và khoản trả kỳ vọng là $\langle y, Ax \rangle$.

Nếu người chơi hàng công bố $y$ trước, người chơi cột đáp lại bằng $x$ tốt nhất, và người chơi hàng có thể bảo đảm được $\max_y \min_x \langle y, Ax \rangle$. Nếu người chơi cột công bố trước, khoản trả là $\min_x \max_y \langle y, Ax \rangle$. Theo @prop:ldual-minimax-inequality, số thứ nhất không lớn hơn số thứ hai.

::: theorem thm:ldual-von-neumann (Định lý minimax của von Neumann)
Với mọi ma trận thực $A$ cỡ $m \times n$,
$$ \max_{y \in \Delta_m} \min_{x \in \Delta_n} \langle y, Ax \rangle = \min_{x \in \Delta_n} \max_{y \in \Delta_m} \langle y, Ax \rangle . $$
:::

::: lean thm:ldual-von-neumann
:::

Các max và min tồn tại, vì các đơn hình compact và các hàm liên tục. J. von Neumann chứng minh định lý này năm 1928 [@vonneumann1928a]. Chương 5 chứng minh lại nó như đối ngẫu của hai quy hoạch tuyến tính, và @exr:ldual-von-neumann chứng minh nó bằng một siêu phẳng tách. Giá trị chung là giá trị của trò chơi. Mỗi người chơi có một chiến lược bảo đảm được giá trị đó, và không lời công bố nào giúp được đối thủ.

*Đồng xu khớp mặt.* Mỗi người chơi đưa ra một đồng xu. Nếu hai đồng xu cùng mặt, người chơi cột trả $1$, còn không thì người chơi hàng trả $1$. Vậy $A$ có các hàng $(1, -1)$ và $(-1, 1)$. Với các chiến lược thuần, $\max_i \min_j A_{ij} = -1$ và $\min_j \max_i A_{ij} = 1$, một khe bằng $2$: người chơi công bố trước sẽ thua. Với các chiến lược hỗn hợp, cho người chơi hàng đưa mặt ngửa với xác suất $s$ và người chơi cột với xác suất $r$. Khoản trả kỳ vọng là
$$ F(s, r) = sr + (1 - s)(1 - r) - s(1 - r) - (1 - s) r = (2s - 1)(2r - 1) . $$
Với $s$ cố định, người chơi cột có thể làm nó bằng $-\lvert 2s - 1 \rvert$, nên người chơi hàng bảo đảm được nhiều nhất là $0$, với $s = \frac12$. Tương tự, người chơi cột bảo đảm được $0$ với $r = \frac12$. Giá trị là $0$, và $(\frac12, \frac12)$ là một điểm yên ngựa của $F$, được vẽ trong @fig:ldual-pennies.

::: figure fig:ldual-pennies {fig=c4-ldual-pennies width=0.6}
Khoản trả kỳ vọng $F(s, r) = (2s - 1)(2r - 1)$ của trò đồng xu khớp mặt trên hình vuông $[0, 1]^2$. Nó dương trên hai hình vuông tô màu, nơi người chơi hàng được lợi. Các đường mức $F = \pm \frac14$ và $F = \pm \frac12$ là các hypebol, và đường mức $F = 0$ là chữ thập đi qua điểm yên ngựa $(\frac12, \frac12)$.
:::

::: check chk:ldual-saddle
Cho $F(x, y) = \sin(x + y)$ trên $\mathbb{R} \times \mathbb{R}$. Tính cả hai vế của bất đẳng thức minimax.
:::
