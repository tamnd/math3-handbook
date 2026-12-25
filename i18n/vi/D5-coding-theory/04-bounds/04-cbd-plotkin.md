---
title: "Cận Plotkin"
source: content/D5-coding-theory/04-bounds/04-cbd-plotkin.md
source_hash: "e92f529c"
translator: agent
reviewed_by: ""
---

Các khoảng cách của một mã không thể đều lớn hơn khoảng cách trung bình. Khi khoảng cách tối thiểu lớn, điều này cho một cận mạnh. Đặt
$$ \theta = 1 - \frac{1}{q} . $$ {#eq:cbd-theta}
Hai chữ cái ngẫu nhiên khác nhau với xác suất $\theta$, nên hai từ ngẫu nhiên độ dài $n$ có khoảng cách trung bình $\theta n$. Với các mã nhị phân, $\theta n = n/2$.

::: theorem thm:cbd-plotkin (Cận Plotkin)
Cho $C$ là một tập gồm $M \ge 1$ từ độ dài $n$ trên một bảng chữ cái có $q$ chữ cái. Giả sử hai từ khác nhau bất kỳ của $C$ có khoảng cách ít nhất là $d$, và $d > \theta n$. Khi đó
$$ M \le \left\lfloor \frac{d}{d - \theta n} \right\rfloor . $$ {#eq:cbd-plotkin}
Đây là **cận Plotkin**.
:::

::: proof
Gọi $S$ là tổng các $d(x, y)$ trên mọi cặp có thứ tự gồm các từ của $C$. Có $M(M - 1)$ cặp với $x \ne y$, nên $S \ge M(M - 1) d$.

Bây giờ ta đếm $S$ theo các tọa độ (@fig:cbd-plotkin). Cố định một tọa độ, và gọi $m_a$ là số từ mã có chữ cái $a$ tại đó. Khi đó $\sum_a m_a = M$, và số cặp có thứ tự khác nhau ở tọa độ này là $M^2 - \sum_a m_a^2$. Từ
$$ 0 \le \sum_a \Bigl( m_a - \frac{M}{q} \Bigr)^2 = \sum_a m_a^2 - \frac{M^2}{q} $$
ta thấy số này nhiều nhất là $M^2 - M^2/q = \theta M^2$. Lấy tổng trên $n$ tọa độ, ta được $S \le \theta n M^2$.

Vậy $M(M - 1) d \le \theta n M^2$. Chia cho $M$, ta được $M(d - \theta n) \le d$. Vì $d - \theta n > 0$ nên $M \le d/(d - \theta n)$. Do $M$ là số nguyên, ta có thể làm tròn xuống vế phải.
:::

::: lean thm:cbd-plotkin
:::

::: figure fig:cbd-plotkin {fig=d5-cbd-plotkin width=0.85}
Bốn từ độ dài 6 với mọi khoảng cách bằng 4. Mỗi cột có hai số không và hai số một, nên nó tách $2 \cdot 2 = 4$ cặp hàng. Tổng trên 6 cột là 24, và tổng của 6 khoảng cách cũng vậy.
:::

Với mã trong hình, $n/2 = 3$ và cận là $4/(4 - 3) = 4$. Vậy mã này lớn nhất có thể. Ta chỉ được dùng phần nguyên ở bước cuối, khi mọi số đã có mặt. Đó cũng là lý do vì sao một phép đổi độ dài có thể có ích.

::: example ex:cbd-plotkin-ten (Tốt hơn nhờ một bit chẵn lẻ)
Với $n = 9$ và $d = 5$, định lý cho $5/(5 - 4.5) = 10$. Theo @lem:cbd-change-length, ta có $A_2(9, 5) = A_2(10, 6)$, và bây giờ định lý cho $6/(6 - 5) = 6$. Đây là giá trị đúng. Với $n = 10$ và $d = 5$, định lý không áp dụng được vì $d = n/2$. Mệnh đề tiếp theo xử lý trường hợp này, và nó cho $A_2(10, 5) \le 12$, chính là giá trị đúng, thay cho 18.
:::

::: proposition prop:cbd-plotkin-2d (Khoảng cách bằng nửa độ dài) {lean="none: dựa trên lem:cbd-change-length"}
Với mọi $d \ge 1$, ta có $A_2(2d, d) \le 4d$. Nếu $d$ lẻ thì $A_2(2d, d) \le 2d + 2$.
:::

::: proof
Nếu $d = 1$ thì $A_2(2, 1) = 4$, và cả hai cận đều đúng. Cho $d \ge 2$. Theo phần thứ hai của @lem:cbd-change-length, $A_2(2d, d) \le 2 A_2(2d - 1, d)$. Với độ dài $2d - 1$, ta có $d - \theta n = d - (2d - 1)/2 = 1/2$, nên $A_2(2d - 1, d) \le 2d$. Điều này chứng minh khẳng định thứ nhất với mọi $d$, lẻ cũng như chẵn.

Cho $d$ lẻ. Phần thứ ba của bổ đề cho $A_2(2d, d) = A_2(2d + 1, d + 1)$. Ở đây $(d + 1) - (2d + 1)/2 = 1/2$, nên định lý cho nhiều nhất $2(d + 1)$ từ.
:::

Với $d = 3$, cận thứ hai là 8, và $A_2(6, 3) = 8$. Với $d = 4$, cận thứ nhất là 16, và $A_2(8, 4) = 16$. Với $d \ge 3$ lẻ, không mã nào đạt $4d$, vì $2d + 2 < 4d$.

::: example ex:cbd-plotkin-equality (Các mã có dấu bằng, từ Chương 3 và Chương 9)
Mã đơn hình của Chương 3 có độ dài $n = (q^r - 1)/(q - 1)$ và có $q^r$ từ, và hai từ khác nhau bất kỳ có khoảng cách $d = q^{r-1}$. Ở đây $\theta n = (q^r - 1)/q = d - 1/q$, nên cận Plotkin là $d q = q^r$. Với $q = 2$ và $r = 3$, đây là mã $[7, 3, 4]$. Trong Chương 9, các ma trận Hadamard cho những mã nhị phân với $A_2(2d, d) = 4d$ cho nhiều giá trị chẵn của $d$.
:::

## Khoảng cách nhỏ hơn

Khi $d \le \theta n$, định lý không nói gì về toàn bộ mã. Nhưng ta có thể cố định một số tọa độ và áp dụng nó cho một mã ngắn hơn.

::: proposition prop:cbd-plotkin-asymptotic (Cận Plotkin cho các mã dài) {lean="none: dựa trên lem:cbd-change-length"}
Cho $1 \le d \le n$ với $(d - 1)/\theta \le n$, và đặt $m = \lfloor (d - 1)/\theta \rfloor$. Khi đó
$$ A_q(n, d) \le d \, q^{n - m} . $$ {#eq:cbd-plotkin-short}
Vậy một mã độ dài $n$ có khoảng cách tương đối $\delta \le \theta$ thì có tốc độ
$$ R \le 1 - \frac{\delta}{\theta} + \frac{\log_q n + 3}{n} . $$ {#eq:cbd-plotkin-rate}
:::

::: proof
Cho $C$ là một mã có $A_q(n, d)$ từ. Có $q^{n - m}$ phần đuôi độ dài $n - m$ có thể có, nên ít nhất $|C|/q^{n - m}$ từ mã có cùng một phần đuôi. Xóa phần đuôi này. Ta được một tập các từ độ dài $m$ với mọi khoảng cách ít nhất là $d$. Vì $\theta m \le d - 1 < d$ nên @thm:cbd-plotkin áp dụng được, và tập này có nhiều nhất $d/(d - \theta m) \le d$ từ. Với $m = 0$, chỉ có từ rỗng, và cận $1 \le d$ cũng đúng. Điều này chứng minh @eq:cbd-plotkin-short.

Cho $d = \delta n$ với $\delta \le \theta$. Khi đó $(d - 1)/\theta \le n$. Ta có $m > (d - 1)/\theta - 1$, $1/\theta \le 2$ và $d \le n$. Vậy
$$ \log_q A_q(n, d) \le n - \frac{\delta n}{\theta} + \frac{1}{\theta} + 1 + \log_q d \le n - \frac{\delta n}{\theta} + 3 + \log_q n . $$
Chia cho $n$.
:::

Khi $\delta > \theta$, định lý cho $M \le \delta/(\delta - \theta)$, một cận không phụ thuộc vào $n$. Vậy tốc độ của các mã dài với một $\delta > \theta$ cố định dần tới 0. Đó là lý do vì sao mặt phẳng tốc độ và khoảng cách chỉ đáng quan tâm khi $\delta < \theta$.

::: check chk:cbd-plotkin
1. Tính cận Plotkin cho $A_3(4, 3)$. Mã nào đạt cận này?
2. Một mã nhị phân độ dài 20 với khoảng cách tối thiểu 12 có thể có 7 từ không?
3. Chứng minh của @thm:cbd-plotkin dùng giả thiết $d > \theta n$ ở đâu?
:::
