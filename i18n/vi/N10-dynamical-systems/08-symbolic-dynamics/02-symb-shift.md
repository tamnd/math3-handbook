---
title: Phép dịch
source: content/N10-dynamical-systems/08-symbolic-dynamics/02-symb-shift.md
source_hash: "ded901f4"
translator: agent
reviewed_by: ""
---

Xóa ký hiệu đầu tiên của một dãy là một ánh xạ từ $\Sigma_N$ vào chính nó. Ánh xạ này, phép dịch, là mô hình của mọi ánh xạ hỗn loạn trong chương. Các điểm tuần hoàn của nó có thể liệt kê được, và có thể viết ra một quỹ đạo của nó đi tới gần mọi điểm.

## Ánh xạ dịch chuyển

::: definition def:symb-shift (Phép dịch)
**Ánh xạ dịch chuyển** $\sigma \colon \Sigma_N \to \Sigma_N$ xóa ký hiệu đầu tiên của một dãy:
$$ \sigma(s_0 s_1 s_2 \ldots) = s_1 s_2 s_3 \ldots . $$
:::

Vậy $\sigma^n(s)_i = s_{i + n}$: phép lặp $\sigma^n$ xóa $n$ ký hiệu đầu tiên. Dạng nhị phân @eq:orb-doubling-binary của ánh xạ nhân đôi ở Chương 1 chính là phép dịch trên $\Sigma_2$, đọc qua các chữ số nhị phân; @sec:symb-markov làm điều này trở nên chính xác. Qua phép đồng phôi $h$ của @prop:symb-cantor, phép dịch trên $\Sigma_2$ trở thành ánh xạ $g$ của tập Cantor với $g(x) = 3x$ trên $[0, \frac13]$ và $g(x) = 3x - 2$ trên $[\frac23, 1]$, như trong @fig:symb-shift. Thật vậy, $h(\sigma(s)) = 3 h(s) - 2 s_0$.

::: figure fig:symb-shift {fig=n10-symb-shift panels=2 width=1.0}
Phép dịch trên một dãy và trên tập Cantor. (a) Dãy $s = 10110010\ldots$ và ảnh của nó $\sigma(s) = 0110010\ldots$: mỗi ký hiệu dời sang trái một vị trí, và ký hiệu đầu tiên bị mất. (b) Qua $h$ của @prop:symb-cantor, $\sigma$ trở thành $g(x) = 3x \bmod 1$ trên tập Cantor $C$, được vẽ trên $16$ khoảng của bước thứ tư của $C$. Trên $C \cap [0, \frac13]$ nó là $y = 3x$, và trên $C \cap [\frac23, 1]$ nó là $y = 3x - 2$. Mỗi khoảng của bước thứ ba là ảnh của hai khoảng của bước thứ tư, nên $g$ là ánh xạ hai đối một.
:::

::: theorem thm:symb-shift (Phép dịch)
1. Với mọi $s, t \in \Sigma_N$, $d(\sigma(s), \sigma(t)) \le 2\, d(s, t)$. Nói riêng, $\sigma$ liên tục.
2. Phép dịch biến $\Sigma_N$ lên chính nó, và mọi điểm có đúng $N$ nghịch ảnh. Nó biến mỗi tập trụ $[w_0 w_1 \ldots w_{n-1}]$ với $n \ge 2$ lên $[w_1 \ldots w_{n-1}]$, và mỗi tập trụ $[w_0]$ lên $\Sigma_N$.
3. Với mỗi $n \ge 1$ có đúng $N^n$ điểm $s$ với $\sigma^n(s) = s$.
4. Các điểm tuần hoàn của $\sigma$ trù mật trong $\Sigma_N$.
5. Nếu $s \ne t$, thì $d(\sigma^n(s), \sigma^n(t)) \ge 1$ với một $n \ge 0$ nào đó.
:::

::: proof
Với phần 1,
$$ d(\sigma(s), \sigma(t)) = \sum_{i \ge 0} \frac{\delta(s_{i+1}, t_{i+1})}{2^i} = 2 \sum_{i \ge 1} \frac{\delta(s_i, t_i)}{2^i} \le 2\, d(s, t) . $$
Với phần 3, $\sigma^n(s) = s$ nghĩa là $s_{i + n} = s_i$ với mọi $i$. Khi đó $s$ là từ $s_0 \ldots s_{n-1}$ lặp lại mãi mãi, $s = \overline{s_0 \ldots s_{n-1}}$, và mỗi từ trong $N^n$ từ cho một điểm như vậy. Với phần 4, cho $s \in \Sigma_N$ và $n \ge 1$. Điểm $t = \overline{s_0 \ldots s_{n-1}}$ tuần hoàn và nằm trong $[s_0 \ldots s_{n-1}]$, nên $d(s, t) \le 2^{-(n-1)}$ theo @prop:symb-cylinders. Phần 2 và phần 5 là @exr:symb-shift-proof.
:::

Phần 5 nói rằng hai quỹ đạo khác nhau tách xa nhau một khoảng cố định, một tính chất gọi là tính giãn cách. Phần 1 nói rằng trong một bước chúng tách xa nhau nhiều nhất theo thừa số $2$. Các điểm của $[s_0 \ldots s_{n-1}]$ ở cách nhau không quá $2^{-(n-1-k)}$ trong $k < n$ bước, và sau đó chúng có thể ở bất cứ đâu. Đây là sự phụ thuộc nhạy cảm của ánh xạ nhân đôi ở Chương 1, viết bằng ký hiệu.

Theo phần 3 và @eq:orb-divisor-sum, phép dịch đầy đủ trên $\Sigma_2$ có $P_1 = 2$, $P_2 = 2$, $P_3 = 6$ và $P_4 = 12$ điểm có chu kỳ nguyên tố $1, 2, 3, 4$. Hai điểm bất động là $\overline{0}$ và $\overline{1}$, và các điểm có chu kỳ nguyên tố $2$ là $\overline{01}$ và $\overline{10}$, chúng tạo thành một quỹ đạo. Tổng quát, $P_n = \sum_{d \mid n} \mu_M(n/d) N^d$, với hàm Möbius $\mu_M$.

## Một quỹ đạo trù mật

Quỹ đạo của một dãy đi vào tập trụ $[w]$ mỗi lần từ $w$ xuất hiện trong dãy. Vậy một dãy trong đó mọi từ đều xuất hiện có một quỹ đạo trù mật.

::: proposition prop:symb-dense-orbit (Một quỹ đạo trù mật)
Cho $s^*$ là dãy liệt kê mọi từ độ dài $1$, rồi mọi từ độ dài $2$, rồi các từ độ dài $3$ và cứ thế, mỗi độ dài theo thứ tự từ điển. Với $N = 2$,
$$ s^* = 0\, 1\, 00\, 01\, 10\, 11\, 000\, 001\, 010\, \ldots . $$
Quỹ đạo của $s^*$ dưới $\sigma$ trù mật trong $\Sigma_N$.
:::

::: proof
Cho $U$ là một tập mở khác rỗng của $\Sigma_N$. Theo @prop:symb-cylinders nó chứa một tập trụ $[w]$. Từ $w$ xuất hiện trong $s^*$, bắt đầu tại một vị trí $k$ nào đó. Khi đó $\sigma^k(s^*)$ bắt đầu bằng $w$, nên $\sigma^k(s^*) \in U$.
:::

Mọi từ xuất hiện trong $s^*$ vô hạn lần, như một phần của các từ dài hơn. Vậy quỹ đạo của $s^*$ đi vào mỗi tập mở vô hạn lần.

## Phép dịch hai phía

Phép dịch xóa ký hiệu đầu tiên, nên nó quên quá khứ. Các dãy đánh chỉ số bởi toàn bộ $\mathbb{Z}$ giữ lại quá khứ. Gọi $\Sigma_N^{\mathbb{Z}}$ là tập các dãy hai phía $s = \ldots s_{-2} s_{-1} . s_0 s_1 s_2 \ldots$, trong đó dấu chấm đánh dấu vị trí $0$, với khoảng cách
$$ d(s, t) = \sum_{i \in \mathbb{Z}} \frac{\delta(s_i, t_i)}{2^{|i|}} . $$
Bây giờ các tập trụ cố định các ký hiệu tại các vị trí từ $-n$ đến $n$. **Phép dịch hai phía** là ánh xạ $\sigma(s)_i = s_{i+1}$, ánh xạ này dời dấu chấm sang phải một vị trí.

::: proposition prop:symb-two-sided (Phép dịch hai phía)
Không gian $\Sigma_N^{\mathbb{Z}}$ compact, hoàn toàn không liên thông và không có điểm cô lập. Phép dịch hai phía là một phép đồng phôi của nó, nó có đúng $N^n$ điểm với $\sigma^n(s) = s$, các điểm tuần hoàn của nó trù mật, và nó có một quỹ đạo trù mật.
:::

::: proof
Các chứng minh của @prop:symb-cantor và @prop:symb-cylinders vẫn áp dụng được, với các vị trí $|i| \le n$ thay cho $i < n$. Phép dịch hai phía là một song ánh, với nghịch đảo $\sigma^{-1}(s)_i = s_{i-1}$. Như trong phần 1 của @thm:symb-shift, $d(\sigma(s), \sigma(t)) \le 2\, d(s, t)$ và $d(\sigma^{-1}(s), \sigma^{-1}(t)) \le 2\, d(s, t)$, nên cả hai ánh xạ đều liên tục. Một điểm với $\sigma^n(s) = s$ lặp lại một khối $s_0 \ldots s_{n-1}$ theo cả hai chiều. Với tính trù mật, hãy lặp lại khối $s_{-n} \ldots s_{n}$. Với một quỹ đạo trù mật, hãy đặt dãy $s^*$ của @prop:symb-dense-orbit tại các vị trí $i \ge 0$, và $0$ tại các vị trí $i < 0$.
:::

Phép dịch một phía không phải là đơn ánh, nên nó không liên hợp với phép dịch hai phía, mặc dù cả hai có cùng số điểm tuần hoàn. Chương 9 tìm thấy phép dịch hai phía bên trong một ánh xạ của mặt phẳng, móng ngựa của Smale.

::: check chk:symb-shift
1. Liệt kê các điểm $s \in \Sigma_2$ với $\sigma^3(s) = s$, và nhóm chúng thành các quỹ đạo.
2. Tìm ba nghịch ảnh của $s = \overline{0}$ dưới phép dịch của $\Sigma_3$.
3. Tại vị trí $k$ nào thì $\sigma^k(s^*)$ lần đầu đi vào tập trụ $[11]$, với dãy $s^*$ của @prop:symb-dense-orbit khi $N = 2$?
:::
