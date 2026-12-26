---
title: "Hình chiếu của một hình cầu"
source: content/G16-symplectic-geometry/01-linear-algebra/01-slin-opening.md
source_hash: "63d0a990"
translator: agent
reviewed_by: ""
---

Các phương trình Hamilton làm các điểm của không gian pha chuyển động. C8 đã chỉ ra rằng dòng này giữ nguyên dạng $\omega_0 = \sum_i dq_i \wedge dp_i$, nên nó cũng giữ nguyên thể tích. Với một bậc tự do, hai phát biểu này là một, vì $\omega_0$ là dạng diện tích của mặt phẳng. Với hai bậc tự do, dạng này là một đối tượng tinh tế hơn. Mục này hỏi một ánh xạ tuyến tính có thể làm gì và không thể làm gì khi nó giữ nguyên dạng.

## Một dạng cộng các diện tích

Với hai vectơ $v$ và $w$ của $\mathbb{R}^{2n}$, giá trị của dạng chính tắc là
$$ \omega_0(v, w) = \sum_{i=1}^n \bigl( q_i(v)\,p_i(w) - p_i(v)\,q_i(w) \bigr) . $$ {#eq:slin-standard-form}
Lấy hình bình hành mà $v$ và $w$ sinh ra, rồi chiếu nó lên mặt phẳng của $q_i$ và $p_i$. Số hạng có chỉ số $i$ là diện tích có hướng của hình chiếu này. Vậy $\omega_0(v, w)$ là tổng của $n$ diện tích có hướng, mỗi diện tích ứng với một cặp tọa độ đi với nhau.

::: example ex:slin-three-maps (Ba ánh xạ chéo)
Dùng thứ tự $(q_1, p_1, q_2, p_2)$ trong $\mathbb{R}^4$. Ánh xạ $\operatorname{diag}(\frac13, 3, \frac13, 3)$ nhân mỗi diện tích có hướng trong hai diện tích với $\frac13 \cdot 3 = 1$, nên nó giữ nguyên $\omega_0$. Ánh xạ $\operatorname{diag}(\frac13, \frac13, 3, 3)$ nhân diện tích thứ nhất với $\frac19$ và diện tích thứ hai với $9$. Nó không giữ nguyên $\omega_0$, nhưng định thức của nó là $1$, nên nó giữ nguyên thể tích. Nó đặt hình cầu đơn vị vào trong hình trụ bán kính $\frac13$ quanh mặt phẳng $q_1 = p_1 = 0$.
:::

Hình chiếu của hình cầu đơn vị qua ánh xạ thứ nhất là một hình elip có các bán trục $\frac13$ và $3$, nên diện tích của nó là $\pi$. Ánh xạ thứ hai cho một đĩa có diện tích $\pi/9$.

::: example ex:slin-shear (Một ánh xạ trộn các cặp)
Cho $q_1' = q_1 + p_2$ và $q_2' = q_2 + p_1$, và giữ nguyên $p_1$ và $p_2$. Khi đó
$$ dq_1' \wedge dp_1' + dq_2' \wedge dp_2' = \omega_0 + dp_2 \wedge dp_1 + dp_1 \wedge dp_2 = \omega_0 , $$
nên ánh xạ giữ nguyên dạng. Hình chiếu của ảnh của hình cầu lên mặt phẳng của $q_1$ và $p_1$ là tập các điểm $(q_1 + p_2, p_1)$ với $|z| < 1$. Với $p_1$ cố định, giá trị lớn nhất của $q_1 + p_2$ là $\sqrt2\sqrt{1 - p_1^2}$. Vậy hình chiếu là một hình elip có các bán trục $\sqrt2$ và $1$, và diện tích của nó là $\pi\sqrt2 = 4.443$.
:::

Trong các ví dụ này, một ánh xạ giữ nguyên dạng cho một hình chiếu có diện tích từ $\pi$ trở lên. @sec:slin-nonsqueezing chứng minh điều này cho mọi ánh xạ tuyến tính giữ nguyên dạng. Khi đó không ánh xạ nào như vậy có thể đặt hình cầu đơn vị vào trong một hình trụ $Z(R)$ với $R < 1$, vì hình chiếu của một tập con của $Z(R)$ có diện tích nhiều nhất là $\pi R^2$.

Việc chọn mặt phẳng là quan trọng. Ánh xạ thứ nhất có hình chiếu là một đĩa bán kính $\frac13$ lên mặt phẳng của $q_1$ và $q_2$, hai tọa độ không đi với nhau. Mục tiếp theo chỉ ra dạng phân biệt hai loại mặt phẳng này như thế nào.

## Không gian vectơ symplectic

Ta muốn có các phát biểu không phụ thuộc vào tọa độ. Một không gian vectơ symplectic là một cặp $(V, \omega)$ gồm một không gian vectơ thực $V$ hữu hạn chiều và một dạng thay phiên $\omega$ trên $V$ không suy biến: nếu $\omega(v, w) = 0$ với mọi $w$, thì $v = 0$. Nói cách khác, ánh xạ $v \mapsto \omega(v, \cdot)$ là một đẳng cấu từ $V$ lên không gian đối ngẫu $V^*$.

Theo @thm:form-symplectic-basis, một dạng như vậy có một [[symplectic-basis|cơ sở symplectic]] $e_1, \dots, e_n, f_1, \dots, f_n$ với $\omega(e_i, f_i) = 1$, và mọi cặp khác có giá trị $0$. Vậy số chiều là một số chẵn $2n$. Một ánh xạ tuyến tính $P \colon V \to V'$ giữa hai không gian như vậy là symplectic nếu $\omega'(Pv, Pw) = \omega(v, w)$ với mọi $v$ và $w$. Ánh xạ $\mathbb{R}^{2n} \to V$ đưa vectơ có các tọa độ $(q, p)$ đến $\sum_i (q_ie_i + p_if_i)$ là một đẳng cấu symplectic. Vậy, sai khác một đẳng cấu symplectic, có đúng một không gian vectơ symplectic ở mỗi số chiều chẵn.

Một tích trong đo được một vectơ. Một dạng symplectic cho $\omega(v, v) = 0$ với mỗi $v$, nên nó không có độ dài và không có góc.

::: check chk:slin-opening
1. Tính $\omega_0(v, w)$ trong $\mathbb{R}^4$ với $v = (1, 2, 0, 1)$ và $w = (0, 1, 3, -1)$ theo thứ tự $(q_1, q_2, p_1, p_2)$.
2. Với các số $a, b, c, d$ nào thì $\operatorname{diag}(a, b, c, d)$ theo thứ tự $(q_1, q_2, p_1, p_2)$ giữ nguyên $\omega_0$?
3. Tìm một ánh xạ tuyến tính giữ nguyên $\omega_0$ trên $\mathbb{R}^4$ và có hình chiếu của hình cầu đơn vị lên mặt phẳng của $q_1$ và $p_1$ với diện tích $1000\pi$.
:::
