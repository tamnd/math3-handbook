---
title: "Chọn các hạng"
source: content/D13-posets-lattices-matroids/07-order-complexes/09-ocx-ranks.md
source_hash: "cdf3637c"
translator: agent
reviewed_by: ""
---

Một cách gán nhãn EL đếm được nhiều hơn giá trị $\mu(\hat{0}, \hat{1})$. Nếu ta chỉ giữ các phần tử thuộc một số hạng, thì các xích giảm được thay bởi các xích có một tập điểm giảm cho trước. Mục này kết thúc bằng những điều mà cùng các thứ tự bóc vỏ đó nói về đồng điều, được phát biểu bằng lời và không chứng minh.

Trong mục này $P$ là một tập sắp thứ tự phân bậc bị chặn có hạng $n \ge 1$ với hàm hạng $\rho$. Với $S \subseteq [n-1]$, *tập sắp thứ tự chọn hạng* là
$$ P_S = \{ x \in P : \rho(x) \in S \} \cup \{ \hat{0}, \hat{1} \} . $$
Cho $\alpha(S)$ là số xích tối đại của $P_S$. Một xích như vậy có một phần tử ở mỗi hạng thuộc $S$, nên $\alpha(S)$ đếm các xích của $\overline{P}$ có tập các hạng đúng bằng $S$. Đặt
$$ \beta(S) = \sum_{T \subseteq S} (-1)^{|S \setminus T|} \alpha(T) . $$
Vậy $\alpha(\varnothing) = \beta(\varnothing) = 1$, và $\alpha(S) = \sum_{T \subseteq S} \beta(T)$ theo nghịch đảo Möbius trên dàn Boole các tập con của $S$ (@thm:mob-boolean). Với một xích tối đại $c$ của $P$, cho $\operatorname{Des}(c)$ là tập các điểm giảm không ngặt của từ của nó, tức là các vị trí $r \in [n-1]$ với $\lambda_r \ge \lambda_{r+1}$. Mục 3.3 của D2 dùng cùng thuật ngữ này cho các hoán vị (@def:pst-descent).

::: proposition prop:ocx-rank-selection (Phép chọn hạng) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự phân bậc bị chặn có hạng $n \ge 1$, và cho $S \subseteq [n-1]$.

1. $\beta(S) = (-1)^{|S| - 1} \mu_{P_S}(\hat{0}, \hat{1})$.
2. Nếu $P$ có một cách gán nhãn EL thì $\beta(S)$ là số xích tối đại $c$ của $P$ với $\operatorname{Des}(c) = S$. Nói riêng $\beta(S) \ge 0$.
:::

::: proof
Phần 1. Phần thực sự của $P_S$ gồm các phần tử của $\overline{P}$ có hạng thuộc $S$. Các xích của nó có tập các hạng $T$ là $\alpha(T)$ mặt có $|T|$ phần tử, với số chiều $|T| - 1$; với $T = \varnothing$ đây là mặt rỗng. Theo @thm:ocx-hall,
$$ \mu_{P_S}(\hat{0}, \hat{1}) = \sum_{T \subseteq S} (-1)^{|T| - 1} \alpha(T) . $$
Nhân với $(-1)^{|S| - 1}$, và để ý rằng $(-1)^{|S| + |T|} = (-1)^{|S \setminus T|}$.

Phần 2. Cố định $T \subseteq [n-1]$. Ta chỉ ra rằng $\alpha(T)$ là số xích tối đại $c$ của $P$ với $\operatorname{Des}(c) \subseteq T$. Cho $\hat{0} = y_0 < y_1 < \dots < y_k = \hat{1}$ là một xích sao cho các phần tử nằm giữa $\hat{0}$ và $\hat{1}$ có tập các hạng là $T$. Lấp đầy mỗi đoạn $[y_{i-1}, y_i]$ bằng xích tối đại tăng của nó. Kết quả là một xích tối đại của $P$, và từ của nó tăng ngặt bên trong mỗi phần, nên các điểm giảm không ngặt của nó nằm tại các hạng của $y_1, \dots, y_{k-1}$, tức là nằm trong $T$. Ngược lại, cho $c$ là một xích tối đại với $\operatorname{Des}(c) \subseteq T$, và giữ lại các phần tử của nó có hạng thuộc $T$, cùng với $\hat{0}$ và $\hat{1}$. Giữa hai phần tử được giữ lại, từ của $c$ không có điểm giảm không ngặt nào, nên phần này của $c$ là tăng. Theo @def:ocx-el-labelling, phần này là xích tăng của đoạn của nó. Vậy hai ánh xạ này là ngược của nhau. Bây giờ $\alpha(T) = \sum_{U \subseteq T} \#\{ c : \operatorname{Des}(c) = U \}$, và nghịch đảo Möbius như trên cho Phần 2.
:::

Chứng minh của Phần 2 chỉ dùng điều kiện mỗi đoạn có đúng một xích tối đại tăng. Với $S = \varnothing$, Phần 1 trở thành $1 = (-1)^{-1} \cdot (-1)$, vì $P_\varnothing$ là một xích có hai phần tử. Với $S = [n-1]$ ta có $P_S = P$, và Phần 2 đếm các xích giảm, như trong @thm:ocx-labelling. Với $n = 1$, chỉ có thể lấy $S = \varnothing$. Stanley đưa ra $\alpha$ và $\beta$, và chứng minh Phần 1 ở [@stanley2012, Equation 3.54]; Phần 2 có trong [@stanley2012, Section 3.14] cho các cách gán nhãn R của ông, và trong [@wachs2007, Section 3.4] cho các cách gán nhãn EL, ở đó kết quả này được ghi công cho Björner và Wachs [@bjornerwachs1983].

::: example ex:ocx-ranks (Các dàn Boole)
Trong $B_3$, với các nhãn của @ex:ocx-boolean-labels, các từ là sáu cách sắp xếp của $123$, và các điểm giảm không ngặt chính là các điểm giảm thông thường. Các tập $\operatorname{Des}$ của $123$, $132$, $213$, $231$, $312$, $321$ lần lượt là $\varnothing$, $\{2\}$, $\{1\}$, $\{2\}$, $\{1\}$, $\{1, 2\}$. Vậy
$$ \beta(\varnothing) = 1, \quad \beta(\{1\}) = 2, \quad \beta(\{2\}) = 2, \quad \beta(\{1, 2\}) = 1 . $$
Tính trực tiếp, $\alpha(\{1\}) = 3$, và $\beta(\{1\}) = 3 - 1 = 2$. Trong $B_4$, lấy $S = \{1, 3\}$. Khi đó $P_S$ có bốn tập một phần tử và bốn tập ba phần tử, và $\alpha(S) = 4 \cdot 3 = 12$. Vậy
$$ \beta(\{1, 3\}) = 12 - 4 - 4 + 1 = 5 , $$
và năm cách sắp xếp của $1234$ có tập điểm giảm $\{1, 3\}$ là $2143$, $3142$, $3241$, $4132$, $4231$. Phần 1 cho $\mu_{P_S}(\hat{0}, \hat{1}) = -5$. Trong @fig:ocx-ranks, phức thứ tự của phần thực sự của $P_S$ là một đồ thị có $8$ đỉnh và $12$ cạnh, và $-1 + 8 - 12 = -5$.
:::

::: figure fig:ocx-ranks {fig=d13-ocx-ranks width=0.55}
Tập sắp thứ tự chọn hạng $P_S$ của $B_4$ với $S = \{1, 3\}$. Một tập một phần tử nằm dưới một tập ba phần tử khi nó nằm trong tập đó. Mười hai đường nối ở giữa chính là $12$ xích mà $\alpha(S)$ đếm.
:::

## Đồng điều, nói bằng lời

Tôpô đại số gắn với một phức $\Delta$ các *nhóm đồng điều rút gọn* của nó, mỗi số chiều $i \ge -1$ ứng với một nhóm. Chúng là các nhóm abel không đổi qua một phép đồng phôi. Các hạng của chúng, tức là các số Betti rút gọn, có tổng đan dấu bằng $\tilde{\chi}(\Delta)$; đây là công thức Euler-Poincaré [@wachs2007, Theorem 1.2.8]. Cùng với định lý Hall, công thức này cho thấy $\mu(x, y)$ chỉ phụ thuộc vào tôpô của đoạn mở $(x, y)$ [@wachs2007, Section 1.2]. Chương này không định nghĩa đồng điều; ta phát biểu ba sự kiện lấy từ [@wachs2007] và không dùng sự kiện nào trong số đó.

- Một phức bóc vỏ được có kiểu đồng luân của một tổng nêm của các mặt cầu, với một mặt cầu số chiều $i$ cho mỗi mặt tối đa khép kín có số chiều $i$ [@wachs2007, Theorem 3.1.3]. Với một phức thuần túy có số chiều $d$, mọi mặt cầu này có số chiều $d$, và theo @prop:ocx-shelling-euler số mặt cầu là $|\tilde{\chi}|$.
- Nếu $P$ có một cách gán nhãn EL thì $\Delta(\overline{P})$ có kiểu đồng luân của một tổng nêm của các mặt cầu, mỗi mặt cầu ứng với một xích giảm [@wachs2007, Theorem 3.2.4].
- Định lý Folkman: cho $L$ là một dàn hình học có hạng $n$, tức là một dàn nửa môđula trong đó mỗi phần tử là hội của các nguyên tử. Khi đó đồng điều rút gọn của $\Delta(\overline{L})$ bằng không ở mọi số chiều trừ $n - 2$ [@wachs2007, Section 1.3]. J. Folkman chứng minh định lý này năm 1966.

Với $\Pi_4$, các sự kiện này nói rằng phần thực sự có kiểu đồng luân của một tổng nêm của sáu đường tròn, mỗi đường tròn ứng với một xích trong @fig:ocx-labels.

::: check chk:ocx-ranks

1. Với $B_3$, tính $\alpha(\{1, 2\})$ và kiểm tra rằng $\beta(\{1, 2\}) = 6 - 3 - 3 + 1$.
2. Với một xích $P = \{0 < 1 < \dots < n\}$, tìm $\alpha(S)$ và $\beta(S)$ với mọi $S \subseteq [n-1]$.
3. Kiểm tra rằng $\sum_S \beta(S) = 18$ với $\Pi_4$. Vì sao tổng này phải bằng số xích tối đại?
:::
