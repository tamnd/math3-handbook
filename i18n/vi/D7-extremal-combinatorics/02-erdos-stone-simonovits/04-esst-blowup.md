---
title: "Phép thổi phồng không mất gì"
source: content/D7-extremal-combinatorics/02-erdos-stone-simonovits/04-esst-blowup.md
source_hash: "28d8773e"
translator: agent
reviewed_by: ""
---

Trong một đồ thị thổi phồng, mỗi đỉnh được thay bằng $t$ bản sao của nó. D3 đã dùng các đồ thị thổi phồng của hình ngũ giác (@prop:tur-blowup). Sau đây là định nghĩa cho mọi siêu đồ thị.

::: definition def:esst-blowup (Siêu đồ thị thổi phồng)
Cho $\mathcal{H}$ là một siêu đồ thị $k$-đều có các đỉnh $1, \dots, h$, và cho $t \ge 1$. [Siêu đồ thị thổi phồng]{.idx} $\mathcal{H}(t)$ có tập đỉnh $V_1 \cup \dots \cup V_h$, trong đó các $V_i$ là các tập rời nhau có kích thước $t$. Với mỗi cạnh $\{i_1, \dots, i_k\}$ của $\mathcal{H}$, nó có tất cả $t^k$ cạnh $\{x_1, \dots, x_k\}$, trong đó $x_j \in V_{i_j}$ với mỗi $j$, và nó không có cạnh nào khác.
:::

Vậy $\mathcal{H}(t)$ có $ht$ đỉnh và $t^k e(\mathcal{H})$ cạnh, và nó chứa $\mathcal{H} = \mathcal{H}(1)$. Đồ thị thổi phồng của $K_{r+1}$ là đồ thị $K_{r+1}(t)$ ở trên. Siêu đồ thị có $k$ đỉnh và một cạnh có siêu đồ thị thổi phồng là $K^{(k)}(t)$. Không cạnh nào của $\mathcal{H}(t)$ có hai đỉnh trong cùng một lớp.

@cor:esst-partite-zero nói rằng các siêu đồ thị thổi phồng của một cạnh có mật độ Turán 0, giống như chính cạnh đó. Định lý sau đây nói điều tương tự cho mọi siêu đồ thị.

::: theorem thm:esst-blowup (Siêu đồ thị thổi phồng có cùng mật độ Turán)
Cho $k \ge 2$, cho $\mathcal{H}$ là một siêu đồ thị $k$-đều có ít nhất một cạnh, và cho $t \ge 1$. Khi đó $\pi(\mathcal{H}(t)) = \pi(\mathcal{H})$.
:::

Kế hoạch của chứng minh như sau. Khi mật độ vượt quá mật độ Turán của $\mathcal{H}$, có nhiều bản sao của $\mathcal{H}$. Các tập đỉnh của chúng tạo thành một siêu đồ thị dày mà mỗi cạnh có $h$ đỉnh. Siêu đồ thị này chứa $K^{(h)}(t)$. Trên mỗi cạnh của $K^{(h)}(t)$ có một bản sao của $\mathcal{H}$, nhưng các bản sao có thể dùng các lớp theo những thứ tự khác nhau. Một phép tô màu ngẫu nhiên các đỉnh làm cho mọi thứ tự giống nhau trước khi ta bắt đầu.

::: proof
Mọi siêu đồ thị không chứa $\mathcal{H}$ cũng không chứa $\mathcal{H}(t)$, vì $\mathcal{H}(t)$ chứa $\mathcal{H}$. Vậy $\pi(\mathcal{H}) \le \pi(\mathcal{H}(t))$.

Với bất đẳng thức còn lại, cho $\varepsilon > 0$, và cho $\mathcal{G}$ là một siêu đồ thị $k$-đều trên một tập $V$ gồm $n$ đỉnh có ít nhất $(\pi(\mathcal{H}) + \varepsilon) \binom{n}{k}$ cạnh. Ta chỉ ra rằng $\mathcal{G}$ chứa $\mathcal{H}(t)$ khi $n$ đủ lớn theo $\mathcal{H}$, $t$ và $\varepsilon$. Đặt $h = v(\mathcal{H}) \ge k \ge 2$, với các đỉnh $1, \dots, h$. Theo @thm:esst-supersaturation, có một $\delta > 0$, phụ thuộc vào $\mathcal{H}$ và $\varepsilon$, sao cho $\mathcal{G}$ có ít nhất $\delta n^h$ bản sao của $\mathcal{H}$ với $n$ lớn. Với mỗi bản sao, cố định một phép đẳng cấu từ $\mathcal{H}$ đến nó. Đó là một đơn ánh $f \colon \{1, \dots, h\} \to V$ chuyển cạnh thành cạnh.

*Một phép tô màu.* Tô mỗi đỉnh của $V$ bằng một màu ngẫu nhiên trong $\{1, \dots, h\}$, theo phân phối đều và độc lập. Gọi một bản sao là *tốt* nếu đỉnh $f(i)$ của nó có màu $i$ với mỗi $i$. Một bản sao là tốt với xác suất $h^{-h}$. Theo tính tuyến tính của kỳ vọng, có một phép tô màu cho ít nhất $\delta h^{-h} n^h$ bản sao tốt. Cố định phép tô màu đó. Một bản sao tốt được xác định bởi tập đỉnh $X$ của nó: đỉnh $f(i)$ là đỉnh duy nhất có màu $i$ trong $X$. Vậy các bản sao tốt khác nhau có các tập đỉnh khác nhau.

*Một siêu đồ thị dày.* Gọi $\mathcal{X}$ là siêu đồ thị $h$-đều trên $V$ có các cạnh là các tập đỉnh của các bản sao tốt. Nó có ít nhất $\delta h^{-h} n^h$ cạnh. Theo @cor:esst-partite-zero với $h$ thay cho $k$, nó chứa $K^{(h)}(t)$ với $n$ lớn. Gọi $W_1, \dots, W_h$ là các lớp.

*Mỗi lớp có một màu.* Cho $x, y \in W_1$, và chọn $w_i \in W_i$ với $i \ge 2$. Cả $\{x, w_2, \dots, w_h\}$ và $\{y, w_2, \dots, w_h\}$ đều là cạnh của $\mathcal{X}$, nên mỗi tập có đủ $h$ màu. Vậy $x$ và $y$ đều có màu duy nhất mà $w_2, \dots, w_h$ không có. Lập luận này cũng đúng với mỗi lớp khác. Một cạnh có một đỉnh trong mỗi lớp, nên các lớp khác nhau có các màu khác nhau. Đánh số các lớp sao cho $W_i$ có màu $i$.

*Siêu đồ thị thổi phồng.* Cho $\{i_1, \dots, i_k\}$ là một cạnh của $\mathcal{H}$, và cho $x_j \in W_{i_j}$ với mỗi $j$. Chọn một đỉnh trong mỗi lớp còn lại. Tất cả $h$ đỉnh có được như vậy tạo thành một cạnh của $\mathcal{X}$, nên chúng là tập đỉnh của một bản sao tốt với $f(i_j) = x_j$. Vậy $\{x_1, \dots, x_k\}$ là một cạnh của $\mathcal{G}$. Điều này đúng với mọi cách chọn, nên $\mathcal{G}$ chứa $\mathcal{H}(t)$.

Vậy $\operatorname{ex}(n, \mathcal{H}(t)) < (\pi(\mathcal{H}) + \varepsilon) \binom{n}{k}$ với mọi $n$ đủ lớn, và $\pi(\mathcal{H}(t)) \le \pi(\mathcal{H}) + \varepsilon$. Vì $\varepsilon > 0$ là một số bất kỳ, ta có $\pi(\mathcal{H}(t)) \le \pi(\mathcal{H})$.
:::

@fig:esst-blowup cho thấy bước cuối cùng với tam giác. Một tập tam giác dày chứa $K^{(3)}(2)$, và 8 bộ ba của nó phủ mọi cạnh của $K_3(2)$.

::: figure fig:esst-blowup {fig=d7-esst-blowup width=1}
Một bản sao của $K_3(2)$ từ siêu đồ thị các tam giác. (a) Ba lớp với các màu 1, 2, 3 và một tam giác tốt. (b) Nếu cả 8 bộ ba có một đỉnh trong mỗi lớp đều là tam giác của đồ thị, thì cả 12 cặp đỉnh từ hai lớp khác nhau đều là cạnh. Tám tam giác đó cùng nhau tạo thành khối bát diện.
:::

::: pitfall pit:esst-blowup-exact (Không mất gì nghĩa là không mất gì ở số hạng thứ nhất)
Hai mật độ bằng nhau, nhưng hai số cực trị thì không. Ta có $\operatorname{ex}(6, K_3) = 9$ và $\operatorname{ex}(6, K_3(2)) = 13$. Định lý nói rằng hiệu số là $o(n^2)$. @sec:esst-second-term chỉ ra rằng với khối bát diện, hiệu số ít nhất là một hằng số dương nhân với $n^{3/2}$.
:::

## Định lý Erdős-Stone

D3 đã phát biểu định lý sau đây không kèm chứng minh (@thm:tur-erdos-stone). Bây giờ ta suy ra nó từ định lý Turán.

::: theorem thm:esst-erdos-stone (Erdős và Stone)
Cho $r \ge 1$, $t \ge 1$ và $\varepsilon > 0$. Có một $n_0$, phụ thuộc vào $r$, $t$ và $\varepsilon$, sao cho mọi đồ thị trên $n \ge n_0$ đỉnh có ít nhất $\left(1 - \frac{1}{r} + \varepsilon\right) \frac{n^2}{2}$ cạnh đều chứa $K_{r+1}(t)$. Nói cách khác, $\pi(K_{r+1}(t)) = 1 - \frac{1}{r}$.
:::

::: proof
Theo @thm:tur-turan và @prop:tur-edge-count, $\operatorname{ex}(n, K_{r+1}) = t_r(n) \le (1 - \frac{1}{r}) \frac{n^2}{2}$, với đẳng thức khi $r$ chia hết $n$. Ta chia cho $\binom{n}{2}$ và cho $n$ chạy qua các bội của $r$. Điều này cho $\pi(K_{r+1}) = 1 - \frac{1}{r}$. Đồ thị $K_{r+1}(t)$ là đồ thị thổi phồng của $K_{r+1}$, nên $\pi(K_{r+1}(t)) = 1 - \frac{1}{r}$ theo @thm:esst-blowup. Vậy với $n$ lớn ta có
$$ \operatorname{ex}(n, K_{r+1}(t)) \le \left( 1 - \frac{1}{r} + \frac{\varepsilon}{2} \right) \binom{n}{2} < \left( 1 - \frac{1}{r} + \varepsilon \right) \frac{n^2}{2} . $$
Một đồ thị có số cạnh ít nhất bằng vế phải thì chứa $K_{r+1}(t)$.
:::

Đây là **định lý Erdős-Stone**. Chứng minh này không dùng đến bổ đề chính quy: nó đếm các bản sao và áp dụng cận cho $K^{(r+1)}(t)$. Chương 5 cho một chứng minh thứ hai bằng tính chính quy.

Định lý giải quyết số hạng thứ nhất cho mọi đồ thị. Cho $H$ có ít nhất một cạnh và $\chi(H) = r + 1$. Đồ thị Turán $T_r(n)$ có sắc số không quá $r$, nên nó không chứa $H$. Mặt khác, $H$ được chứa trong $K_{r+1}(v(H))$, với các lớp màu nằm bên trong các phần. Vậy
$$ \pi(H) = 1 - \frac{1}{\chi(H) - 1} . $$ {#eq:esst-chromatic}
Đây là @thm:tur-erdos-simonovits, mà D3 đã suy ra từ định lý Erdős-Stone theo cùng cách. Bây giờ chứng minh của nó đã hoàn chỉnh. Nó thường được gọi là định lý Erdős-Stone-Simonovits.

::: example ex:esst-densities (Ba đồ thị)
1. Chu trình 5 đỉnh có sắc số 3, nên $\pi(C_5) = \frac{1}{2}$. Hình ngũ giác cùng một đỉnh mới nối với cả năm đỉnh có sắc số 4 và mật độ Turán $\frac{2}{3}$.
2. Khối bát diện có mật độ Turán $\frac{1}{2}$. Đồ thị $K_3(100)$, có 300 đỉnh và 30 000 cạnh, cũng vậy.
3. Khối hai mươi mặt có 12 đỉnh và 30 cạnh. Nó có một đỉnh mà các đỉnh kề tạo thành một chu trình 5 đỉnh, nên 3 màu là không đủ. Bốn màu là đủ. Tô đỉnh trên cùng bằng màu 4 và chu trình 5 đỉnh phía trên bằng các màu 1, 2, 1, 2, 3. Tô chu trình 5 đỉnh phía dưới bằng các màu 3, 4, 3, 4, 2, và đỉnh dưới cùng bằng màu 1. Ở đây đỉnh phía dưới thứ $i$ kề với các đỉnh phía trên thứ $i$ và $i + 1$, tính theo modulo 5. Vậy sắc số là 4, và mật độ Turán là $\frac{2}{3}$.
:::

Với các siêu đồ thị có $k \ge 3$, không có công thức nào như @eq:esst-chromatic. Định lý về siêu đồ thị thổi phồng vẫn so sánh được các mật độ Turán: nếu một siêu đồ thị thổi phồng của $\mathcal{H}'$ chứa $\mathcal{H}$ thì $\pi(\mathcal{H}) \le \pi(\mathcal{H}')$. Nhưng chưa biết kết quả nào tương tự định lý Turán để cho các mật độ xuất phát. @sec:esst-tetrahedron cho thấy còn bao nhiêu điều chưa được giải quyết.

::: check chk:esst-blowup
1. Siêu đồ thị $\mathcal{H}(3)$ có bao nhiêu đỉnh và bao nhiêu cạnh nếu $\mathcal{H}$ là siêu đồ thị 3-đều có các cạnh $123$ và $124$ trên 4 đỉnh?
2. Chứng minh của @thm:esst-blowup dùng điều cả $h$ lớp có các màu khác nhau ở đâu?
3. Tìm $\pi(H)$ với $H$ là đồ thị gồm các cạnh của một khối lập phương và thêm một cạnh là đường chéo của một mặt.
:::
