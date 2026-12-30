---
title: "Định lý minimax"
source: content/C21-game-theory/02-zero-sum-games/03-zsum-minimax.md
source_hash: "af7005f2"
translator: agent
reviewed_by: ""
---

Trong trò chơi hỗn hợp của một ma trận $A$, chiến lược $x$ bảo đảm cho người chơi 1 lượng
$$ \min_{y \in \Delta_n} x^{\mathsf T} A y = \min_j \, (x^{\mathsf T} A)_j , $$ {#eq:zsum-pure-reply}
vì $x^{\mathsf T} A y = \sum_j y_j (x^{\mathsf T} A)_j$ là một trung bình của các số $(x^{\mathsf T} A)_j$. Vậy khi chống lại một chiến lược hỗn hợp đã biết, một phản ứng thuần tốt như mọi phản ứng khác. Tương tự, $\max_x x^{\mathsf T} A y = \max_i (A y)_i$.

::: theorem thm:zsum-minimax (Định lý minimax) {lean="none: không dự định nối với Lean"}
Cho $A$ là một ma trận cỡ $m \times n$. Khi đó
$$ \max_{x \in \Delta_m} \min_{y \in \Delta_n} x^{\mathsf T} A y = \min_{y \in \Delta_n} \max_{x \in \Delta_m} x^{\mathsf T} A y . $$ {#eq:zsum-minimax}
Vậy trò chơi hỗn hợp của $A$ có một giá trị, ký hiệu $\mathrm{val}(A)$, cả hai người chơi đều có chiến lược tối ưu, và các điểm yên ngựa là các cặp trong $X^* \times Y^*$.
:::

Chứng minh dựa trên một bước hình học. Hoặc người chơi 2 có một chiến lược hỗn hợp giữ mọi hàng không vượt quá $0$, hoặc người chơi 1 có một chiến lược hỗn hợp làm mọi cột dương. Để thấy điều này, ta gom các vectơ mà người chơi 2 có thể ép buộc cùng mọi thứ nằm trên chúng, rồi tách tập này khỏi gốc tọa độ.

::: proof
*Các giá trị lớn nhất và nhỏ nhất tồn tại.* Hàm $g(x) = \min_j (x^{\mathsf T} A)_j$ là giá trị nhỏ nhất của $n$ hàm tuyến tính, nên nó liên tục. Đơn hình $\Delta_m$ đóng và bị chặn, nên nó compact theo @thm:heine-borel, và $g$ đạt giá trị lớn nhất trên nó theo @thm:extreme-value-rn. Theo @eq:zsum-pure-reply, đây là vế trái của @eq:zsum-minimax. Điều tương tự đúng với $h(y) = \max_i (A y)_i$ trên $\Delta_n$.

*Mệnh đề hai khả năng.* Cho $B$ là một ma trận cỡ $m \times n$. Ta chứng minh rằng có $y \in \Delta_n$ với $B y \le 0$, hoặc có $x \in \Delta_m$ với $(x^{\mathsf T} B)_j > 0$ với mọi $j$. Đặt
$$ K = \{ B y + w : y \in \Delta_n , \ w \in \mathbb{R}^m , \ w \ge 0 \} . $$
Tập $K$ lồi, vì một tổ hợp lồi của $B y + w$ và $B y' + w'$ là $B y'' + w''$, với $y''$ và $w''$ là các tổ hợp lồi với cùng các hệ số. Nó đóng: cho $B y_k + w_k \to z$. Theo @thm:bolzano-weierstrass-rn, một dãy con của $(y_k)$ hội tụ đến một $y$ nào đó, và điểm này nằm trong tập đóng $\Delta_n$. Dọc theo dãy con đó, $w_k \to z - B y$, và giới hạn của các vectơ $w_k \ge 0$ là $\ge 0$. Vậy $z \in K$.

Nếu $0 \in K$, thì $B y = -w \le 0$ với một $y$ và một $w$ nào đó, và ta đã xong. Nếu không, áp dụng @thm:cvxs-separation cho $C = K$ và điểm $0$. Với $p$ là điểm của $K$ gần $0$ nhất và $a = -p$, @eq:cvxs-separation cho $\langle -p, k \rangle \le \langle -p, p \rangle < 0$ với mọi $k \in K$, tức là
$$ \langle p, k \rangle \ge \lVert p \rVert^2 > 0 \qquad \text{với mọi } k \in K . $$
@fig:zsum-separation minh họa điều này với $m = 2$. Với $k = B y + t e_i$ và $t \ge 0$, điều này cho $\langle p, B y \rangle + t p_i > 0$ với mọi $t$, nên $p_i \ge 0$. Vì $p \ne 0$, tổng $s = p_1 + \dots + p_m$ dương, và $x = p / s$ nằm trong $\Delta_m$. Với $k = B e_j$, ta có $(x^{\mathsf T} B)_j = \langle p, B e_j \rangle / s \ge \lVert p \rVert^2 / s > 0$.

*Hai giá trị bằng nhau.* Cho $\overline{v}$ là vế phải của @eq:zsum-minimax, và cho $c < \overline{v}$. Áp dụng mệnh đề hai khả năng cho $B = A - c J$, với $J$ là ma trận toàn số một. Một $y \in \Delta_n$ với $B y \le 0$ sẽ cho $(A y)_i \le c$ với mọi $i$, nên $h(y) \le c < \overline{v}$, điều này sai. Vậy có $x \in \Delta_m$ với $(x^{\mathsf T} A)_j - c > 0$ với mọi $j$, vì $x^{\mathsf T} J = \mathbf 1^{\mathsf T}$. Khi đó $g(x) > c$. Vì $c < \overline{v}$ là tùy ý, vế trái của @eq:zsum-minimax ít nhất bằng $\overline{v}$. Cùng với @eq:zsum-lower-upper, hai vế bằng nhau.

Vậy trò chơi có giá trị. Các điểm cực đại của $g$ là tối ưu cho người chơi 1 và các điểm cực tiểu của $h$ là tối ưu cho người chơi 2, và chúng tồn tại theo bước thứ nhất. @prop:zsum-saddle cho các điểm yên ngựa.
:::

::: figure fig:zsum-separation {fig=c21-zsum-separation width=0.7}
Tập $K$ của chứng minh cho một ma trận $B$ có hai hàng và bốn cột $b_1, \dots, b_4$ (các chấm): bao của các cột, được dịch lên trên và sang phải theo mọi $w \ge 0$. Nó không chứa $0$. Điểm $p$ của $K$ gần $0$ nhất là một pháp tuyến của một đường thẳng tách $0$ khỏi $K$, và $p$ không có thành phần âm.
:::

Định lý minimax nói rằng trong một trò chơi hỗn hợp, đi trước không gây thiệt, ngay cả khi người chơi kia thấy chiến lược hỗn hợp: một chiến lược tối ưu bảo đảm $\mathrm{val}(A)$ trước mọi phản ứng. Trong trò trốn tìm của @sec:zsum-opening, $\mathrm{val}(A) = \frac16$.

::: remark rem:zsum-two-proofs (Hai chứng minh)
C4 chứng minh cùng định lý này ở @thm:lpsx-minimax, với các chữ riêng của nó: $P$ cho ma trận, $y^*$ cho người chơi hàng và $x^*$ cho người chơi cột. Ở đó, chứng minh dùng đối ngẫu quy hoạch tuyến tính (@thm:lpsx-duality), và @alg:lpsx-game tính giá trị và các chiến lược tối ưu bằng một quy hoạch tuyến tính. Chứng minh trên chỉ dùng phép tách một điểm khỏi một tập lồi đóng. Mệnh đề hai khả năng trong đó là một dạng của bổ đề Farkas, và cùng lập luận tách đó cũng chứng minh định lý đối ngẫu, nên hai chứng minh gần nhau. Chứng minh định lý Sion ở @sec:zsum-sion không dùng phép tách: nó chỉ cần tính compact và tính liên thông.
:::

Định lý minimax có một ứng dụng ngoài trò chơi. Trong thống kê, một quy tắc quyết định được chọn trước một trạng thái tự nhiên chưa biết, và rủi ro của quy tắc phụ thuộc vào cả hai. Quy tắc minimax của P7 cực tiểu hóa rủi ro lớn nhất. Giả sử tự nhiên là một người chơi chọn trạng thái để làm rủi ro lớn. Khi đó quy tắc minimax là một chiến lược tối ưu của nhà thống kê trong một trò chơi tổng bằng không với tự nhiên, và một phân phối tiên nghiệm trên các trạng thái đóng vai một chiến lược hỗn hợp của tự nhiên. @exr:zsum-statistics giải một trường hợp nhỏ.

::: check chk:zsum-minimax
1. Vì sao $\min_y x^{\mathsf T} A y$ đạt được tại một chiến lược thuần $y = e_j$?
2. Trong chứng minh, vì sao mọi thành phần của $p$ thỏa $p_i \ge 0$?
3. Mệnh đề hai khả năng cho gì với $B = \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$?
:::
