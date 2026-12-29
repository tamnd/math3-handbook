---
title: "Bổ đề Sperner và bổ đề KKM"
source: content/G27-dimension-and-continua/01-peano-curves/06-pean-sperner.md
source_hash: "851b0e8f"
translator: agent
reviewed_by: ""
---

Đường cong Hilbert đặt ra câu hỏi chiều là gì. Công cụ đầu tiên để trả lời là một bổ đề đếm về các nhãn trên một đơn hình đã được tam giác phân, của Sperner [@sperner1928a]. Nó cho bổ đề KKM của Knaster, Kuratowski và Mazurkiewicz [@knaster1929], và định lý điểm bất động Brouwer, mà không cần đồng điều. Chương 6 dùng bổ đề KKM để chỉ ra rằng $I^n$ có chiều phủ $n$.

## Các phép tam giác phân

Đơn hình chuẩn $n$ chiều là $\Delta^n = \{ x \in \mathbb{R}^{n+1} : x_i \ge 0, \ x_0 + \dots + x_n = 1 \}$, với các đỉnh $e_0, \dots, e_n$. Giá của $x \in \Delta^n$ là $\chi(x) = \{ i : x_i > 0 \}$, và mặt tối đa $F_i$ là tập các $x \in \Delta^n$ với $x_i = 0$. Đơn hình và mặt được hiểu như trong @def:exc-subdivision.

::: definition def:pean-triangulation (Phép tam giác phân) {lean="none: Mathlib has geometric simplicial complexes as Geometry.SimplicialComplex; the tie waits for Math3/G27/Ch01Peano.lean"}
Một phép tam giác phân của $\Delta^n$ là một tập hữu hạn $T$ các đơn hình trong $\Delta^n$ có ba tính chất. Mỗi mặt của một phần tử là một phần tử. Hai phần tử bất kỳ giao nhau theo một mặt chung hoặc không giao nhau. Các đơn hình $n$ chiều của $T$ phủ $\Delta^n$. Các đỉnh của $T$ là các đơn hình $0$ chiều của nó.
:::

Theo @def:exc-subdivision và Mục 12.3 của G5, phép chia trọng tâm của một phép tam giác phân là một phép tam giác phân. Theo @lem:exc-diameter, lần lặp thứ $k$ của nó có các đơn hình với đường kính không quá $(n / (n+1))^k \sqrt{2}$. Vậy $\Delta^n$ có những phép tam giác phân với các đơn hình nhỏ tùy ý.

Ta dùng tọa độ trọng tâm. Nếu $\tau = [u_0, \dots, u_n]$ là một đơn hình $n$ chiều trong siêu phẳng $x_0 + \dots + x_n = 1$, thì mỗi điểm $x$ của siêu phẳng này là $x = \sum_j t_j u_j$ với các số $t_j$ duy nhất có tổng bằng $1$. Các số này là các hàm afin của $x$. Điểm $x$ nằm trong $\tau$ khi và chỉ khi mọi $t_j \ge 0$. Một điểm của một đơn hình $\sigma$ nằm trong phần trong tương đối của $\sigma$ khi mọi tọa độ của nó đối với $\sigma$ đều dương. Nếu một hàm afin $\ge 0$ trên $\sigma$ và triệt tiêu tại một điểm của phần trong tương đối của $\sigma$, thì nó triệt tiêu trên $\sigma$.

::: lemma lem:pean-pseudomanifold (Hai láng giềng qua mỗi mặt) {lean="none: this library has not stated it yet"}
Cho $T$ là một phép tam giác phân của $\Delta^n$, với $n \ge 1$, và cho $\sigma$ là một đơn hình $(n-1)$ chiều của $T$. Nếu $\sigma$ nằm trong $\partial \Delta^n$, thì nó nằm trong một mặt tối đa và nằm trong đúng một đơn hình $n$ chiều của $T$. Nếu không, nó nằm trong đúng hai đơn hình như vậy.
:::

::: proof
Cho $p$ là trọng tâm của $\sigma$. Bao afin $A$ của $\sigma$ cắt siêu phẳng $x_0 + \dots + x_n = 1$ thành hai phía mở. Một đơn hình $n$ chiều của $T$ chứa $\sigma$ có thêm một đỉnh $u \notin A$, và các điểm $p + s(u - p)$ của nó cho thấy $\Delta^n$ gặp phía của $u$ ở gần $p$.

*Mỗi phía có nhiều nhất một đơn hình.* Cho $\tau \ne \tau'$ là các đơn hình $n$ chiều của $T$ chứa $\sigma$, với các đỉnh thêm $u$ và $u'$ ở cùng một phía. Tọa độ trọng tâm ứng với $u'$ đối với $\tau'$ là một hàm afin triệt tiêu trên $A$ và dương tại $u'$. Vậy nó dương trên phía của $u'$. Các tọa độ ứng với các đỉnh của $\sigma$ đối với $\tau'$ dương tại $p$, nên chúng dương ở gần $p$. Vậy $\tau'$ chứa các điểm $p + s (u - p)$ với $s > 0$ nhỏ. Các điểm này nằm trong $\tau$, và không nằm trong $A$. Nhưng $\tau \cap \tau'$ là một mặt chung chứa $\sigma$ và không phải là $\tau$ hay $\tau'$, nên nó là $\sigma \subseteq A$. Đây là một mâu thuẫn.

*Mỗi phía gặp $\Delta^n$ ở gần $p$ có một đơn hình.* Cho $q_k \to p$ là các điểm của $\Delta^n$ ở cùng một phía. Hữu hạn đơn hình $n$ chiều phủ $\Delta^n$, nên một trong số chúng, $\tau$, chứa vô hạn điểm $q_k$, và $p \in \tau$. Mặt $\tau \cap \sigma$ của $\sigma$ chứa $p$, nên nó là $\sigma$, và $\sigma \subseteq \tau$. Đỉnh thêm của $\tau$ nằm ở phía của các $q_k$.

Nếu có $p_i = 0$, thì $x_i$ triệt tiêu trên $\sigma$, nên $\sigma \subseteq F_i$ và $A$ là bao afin của $F_i$. Khi đó $\Delta^n$ nằm ở phía $x_i \ge 0$, và các điểm $p + s(e_i - p)$ cho thấy nó gặp phía này ở gần $p$: đúng một đơn hình $n$ chiều. Nếu mọi $p_i > 0$, thì $\sigma \not\subseteq \partial \Delta^n$, một quả cầu quanh $p$ trong siêu phẳng nằm trong $\Delta^n$, và cả hai phía đều gặp $\Delta^n$ ở gần $p$: đúng hai đơn hình.
:::

Các đơn hình $(n-1)$ chiều của $T$ nằm trong một mặt tối đa $F_i$ phủ $F_i$. Thật vậy, một điểm của $F_i$ nằm trong một đơn hình $n$ chiều $\tau$, và $\tau \cap F_i$ là một mặt của $\tau$, vì $x_i \ge 0$ trên $\tau$. Vậy các đơn hình của $T$ nằm trong $F_i$ phủ $F_i$, và chúng tạo thành một phép tam giác phân của $F_i$ khi ta biết rằng các đơn hình $(n-1)$ chiều trong số chúng phủ $F_i$. Các đơn hình còn lại là hữu hạn tập đóng có phần trong rỗng trong $F_i$. Hợp của các đơn hình $(n-1)$ chiều là tập đóng, nên phần bù của nó trong $F_i$ là tập mở, và một tập mở khác rỗng không bị phủ bởi hữu hạn tập đóng có phần trong rỗng.

## Bổ đề Sperner

Một cách gán nhãn Sperner của một phép tam giác phân $T$ của $\Delta^n$ gán cho mỗi đỉnh $v$ của $T$ một nhãn $\ell(v) \in \chi(v)$. Vậy $e_i$ nhận nhãn $i$, và một đỉnh trong $F_i$ không bao giờ nhận nhãn $i$. Một đơn hình $n$ chiều của $T$ là đủ nhãn khi các đỉnh của nó mang đủ các nhãn $0, \dots, n$. **Bổ đề Sperner** nói rằng có một đơn hình đủ nhãn.

::: theorem thm:pean-sperner (Bổ đề Sperner) {lean="none: this library has not stated it yet"}
Mọi cách gán nhãn Sperner của một phép tam giác phân của $\Delta^n$ có một số lẻ đơn hình $n$ chiều đủ nhãn. Đặc biệt, nó có một đơn hình như vậy.
:::

::: proof
Kế hoạch: ta đếm các cặp gồm một đơn hình $n$ chiều và một mặt cửa của nó theo hai cách. Cách đếm theo các đơn hình có cùng tính chẵn lẻ với số đơn hình đủ nhãn. Cách đếm theo các cửa có cùng tính chẵn lẻ với số cửa nằm trên biên, và phép quy nạp theo $n$ chỉ ra rằng số này lẻ.

Ta quy nạp theo $n$. Với $n = 0$, đơn hình duy nhất là điểm $e_0$, với nhãn $0$. Cho $n \ge 1$. Một cửa là một đơn hình $(n-1)$ chiều của $T$ có các nhãn là $0, \dots, n-1$. Một đơn hình $n$ chiều có một mặt cửa nếu nó đủ nhãn, có hai mặt cửa nếu các nhãn của nó là các số $0, \dots, n-1$, và chỉ các số ấy (một nhãn xuất hiện hai lần), và không có mặt cửa nào trong các trường hợp khác. Ta đếm theo hai cách các cặp $(\tau, \sigma)$ gồm một đơn hình $n$ chiều $\tau$ và một mặt cửa $\sigma$ của $\tau$. Đếm theo các đơn hình $n$ chiều, số đếm lẻ khi và chỉ khi số đơn hình $n$ chiều đủ nhãn là lẻ. Đếm theo các cửa và dùng @lem:pean-pseudomanifold, số đếm bằng hai lần số cửa bên trong cộng với số cửa nằm trong $\partial \Delta^n$.

Một cửa nằm trong $\partial \Delta^n$ thì nằm trong một mặt tối đa $F_i$, và các nhãn của nó thiếu $i$, nên $i = n$. Các đơn hình của $T$ nằm trong $F_n$ tạo thành một phép tam giác phân của $F_n$, một bản sao của $\Delta^{n-1}$, và các nhãn trên $F_n$ tạo thành một cách gán nhãn Sperner của nó. Các cửa nằm trong $F_n$ là các đơn hình $(n-1)$ chiều đủ nhãn của nó, nên theo giả thiết quy nạp, số cửa này lẻ. Vậy số đếm lẻ, và số đơn hình $n$ chiều đủ nhãn cũng lẻ.
:::

Chứng minh cũng là một thuật toán. Đi vào $\Delta^n$ qua một cửa trên $F_n$, và rời mỗi đơn hình $n$ chiều qua cửa còn lại của nó. Không đơn hình nào được đi vào hai lần, nên cuộc đi kết thúc, và nó kết thúc tại một đơn hình đủ nhãn hoặc tại một cửa khác trên $F_n$.

::: example ex:pean-sperner-walk (Một cuộc đi qua sáu tam giác)
Chia tam giác $\Delta^2$ theo trọng tâm, với các trung điểm $m_{01}, m_{12}, m_{02}$ của các cạnh và tâm $c$. Gán nhãn $0, 1, 2$ cho $e_0, e_1, e_2$, và nhãn $0, 2, 0, 1$ cho $m_{01}, m_{12}, m_{02}, c$. Các cửa là các cạnh có nhãn $0$ và $1$. Các tam giác $e_0 m_{01} c$, $e_1 m_{01} c$, $e_1 m_{12} c$, $e_2 m_{12} c$, $e_2 m_{02} c$, $e_0 m_{02} c$ có lần lượt $2, 2, 0, 0, 1, 2$ mặt cửa. Trên $F_2$, tức là cạnh $e_0 e_1$, cửa duy nhất là $m_{01} e_1$. Cuộc đi từ cửa này qua $e_1 m_{01} c$, $e_0 m_{01} c$, $e_0 m_{02} c$ và dừng tại $e_2 m_{02} c$, tam giác đủ nhãn duy nhất. @fig:pean-sperner vẽ cuộc đi này, và chương trình `curves` kiểm tra bổ đề trên $1000$ cách gán nhãn ngẫu nhiên.
:::

::: figure fig:pean-sperner {fig=g27-pean-sperner width=0.8}
Cuộc đi của @ex:pean-sperner-walk. Các nhãn $0$, $1$, $2$ được viết tại các đỉnh, và các cửa (các cạnh có nhãn $0$ và $1$) được vẽ đậm. Các mũi tên đi từ cửa trên cạnh đáy qua ba tam giác vào tam giác đủ nhãn (tô màu).
:::

## Bổ đề KKM và định lý Brouwer

Bổ đề tiếp theo là **bổ đề KKM**, theo các chữ cái đầu của tên ba tác giả. Nó biến phép đếm của Sperner thành một khẳng định về các tập đóng.

::: lemma lem:pean-kkm (Knaster, Kuratowski và Mazurkiewicz) {lean="none: this library has not stated it yet"}
Cho $C_0, \dots, C_n$ là các tập con đóng của $\Delta^n$ sao cho mỗi $x \in \Delta^n$ nằm trong $C_i$ với một $i \in \chi(x)$ nào đó. Khi đó $C_0 \cap \dots \cap C_n \ne \varnothing$.
:::

::: proof
Với mỗi $k$, lấy một phép tam giác phân $T_k$ của $\Delta^n$ bởi các đơn hình có đường kính nhỏ hơn $1/k$. Gán cho mỗi đỉnh $v$ của $T_k$ một nhãn $i \in \chi(v)$ với $v \in C_i$. Đây là một cách gán nhãn Sperner, nên theo @thm:pean-sperner, có một đơn hình $n$ chiều của $T_k$ với các đỉnh $v^0_k, \dots, v^n_k$ thỏa $v^i_k \in C_i$. Chuyển sang một dãy con với $v^0_k \to x$. Vì các đường kính dần tới $0$, ta có $v^i_k \to x$ với mỗi $i$, và $x \in C_i$ vì $C_i$ đóng.
:::

Điều kiện nói rằng mỗi mặt căng bởi $\{ e_i : i \in S \}$ nằm trong hợp của các $C_i$ với $i \in S$. @fig:pean-kkm vẽ các tập $C_i = \{ x : x_i \ge \tfrac13 \}$ trong $\Delta^2$. Chúng thỏa điều kiện, vì một điểm có giá $S$ có một tọa độ $x_i \ge 1/\lvert S \rvert \ge \tfrac13$, và giao của chúng là một điểm duy nhất $(\tfrac13, \tfrac13, \tfrac13)$.

::: figure fig:pean-kkm {fig=g27-pean-kkm width=0.75}
Các tập KKM $C_i = \{ x_i \ge \tfrac13 \}$ trong tam giác $\Delta^2$. Phần của $C_i$ không nằm trong tập nào khác có màu riêng, và các phần nằm trong hai tập có màu xám. Mỗi cạnh được phủ bởi hai tập ứng với hai đầu mút của nó, và ba tập có một điểm chung, là tâm.
:::

::: corollary cor:pean-brouwer (Định lý điểm bất động Brouwer) {lean="none: this library has not stated it yet"}
Mọi ánh xạ $f \colon \Delta^n \to \Delta^n$ đều có một điểm bất động, và mọi ánh xạ $g \colon D^n \to D^n$ cũng vậy.
:::

::: proof
Cho $C_i = \{ x \in \Delta^n : f(x)_i \le x_i \}$, một tập đóng. Nếu $x$ có giá $S$, thì $\sum_{i \in S} f(x)_i \le 1 = \sum_{i \in S} x_i$, nên $x \in C_i$ với một $i \in S$ nào đó. Theo @lem:pean-kkm, có một $x$ với $f(x)_i \le x_i$ với mọi $i$. Cả hai tổng đều bằng $1$, nên $f(x) = x$.

Tập $\Delta' = \{ y \in \mathbb{R}^n : y_i \ge -1, \ y_1 + \dots + y_n \le n \}$ là một đơn hình $n$ chiều, ảnh của $\Delta^n$ qua một song ánh afin, và nó chứa $D^n$, vì $\lvert y \rvert \le 1$ cho $y_i \ge -1$ và $\sum y_i \le \sqrt{n}$. Ánh xạ $\rho(y) = y / \max \{ 1, \lvert y \rvert \}$ co rút $\Delta'$ lên $D^n$. Theo phần đầu, ánh xạ $g \circ \rho$ từ $\Delta'$ vào $D^n \subseteq \Delta'$ có một điểm bất động $y$. Khi đó $y \in D^n$, $\rho(y) = y$, và $g(y) = y$.
:::

G5 chứng minh cùng định lý này bằng đồng điều (@cor:exc-brouwer), và N3 phát biểu nó (@thm:cmap-brouwer). Chứng minh ở đây chỉ dùng tính compact và một phép đếm chẵn lẻ, và Mục 1.7 xây dựng tiếp trên nó.

::: check chk:pean-sperner
1. Trong @ex:pean-sperner-walk, đổi nhãn của $c$ thành $2$. Bây giờ những tam giác nào đủ nhãn, và có bao nhiêu tam giác như vậy?
2. Vì sao cuộc đi sau chứng minh của @thm:pean-sperner không thể đi vào một đơn hình hai lần?
3. Ánh xạ $x \mapsto -x$ của $D^n$ có điểm bất động không? Một phép quay của đường tròn $S^1$ thì sao?
:::
