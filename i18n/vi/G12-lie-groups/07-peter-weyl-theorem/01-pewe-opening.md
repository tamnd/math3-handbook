---
title: "Một bước ngẫu nhiên của các phép quay"
source: content/G12-lie-groups/07-peter-weyl-theorem/01-pewe-opening.md
source_hash: "29b40529"
translator: agent
reviewed_by: ""
---

Lấy một quả bóng và đánh dấu cực bắc của nó. Chọn ngẫu nhiên một điểm của mặt cầu làm trục, và xoay quả bóng quanh trục này một góc $90^\circ$. Sau đó chọn một trục mới và làm lại. Mỗi lần xoay là một phần tử ngẫu nhiên của $SO(3)$, và sau $n$ lần xoay, vị trí của quả bóng là tích $g_n \cdots g_2g_1$.

Sau một lần xoay, ta biết nhiều về vị trí. Đó là một phép xoay góc $90^\circ$ quanh một trục nào đó, và điểm được đánh dấu không thể nằm ở nửa dưới của mặt cầu. Thật vậy, nếu $\mathbf{n}$ là trục thì cực đã xoay $R(\mathbf{n}, 90^\circ)\mathbf{e}_3$ có độ cao
$$ \langle \mathbf{e}_3, R(\mathbf{n}, 90^\circ)\mathbf{e}_3 \rangle = n_3^2 \ge 0 . $$ {#eq:pewe-first-height}
Đây là công thức $R(\mathbf{n}, \theta)v = (\cos\theta)v + (1 - \cos\theta)\langle \mathbf{n}, v \rangle\mathbf{n} + (\sin\theta)\,\mathbf{n} \times v$ với $\theta = 90^\circ$ và $v = \mathbf{e}_3$.

Sau hai lần xoay, nửa dưới không còn trống, và sau bốn lần xoay, đám mây điểm trông như nhau ở mọi nơi (@fig:pewe-opening). Vậy bước ngẫu nhiên quên nơi nó bắt đầu. Nhanh đến mức nào?

::: example ex:pewe-two-turns (Hai lần xoay)
Cho $q_i = \cos 45^\circ + \sin 45^\circ \, \mathbf{n}_i$ là các quaternion đơn vị của hai phép xoay (@thm:lgp-su2-so3). Phần thực của $q_2q_1$ là $\frac12(1 - \langle \mathbf{n}_1, \mathbf{n}_2 \rangle)$. Các trục độc lập, nên $s = \langle \mathbf{n}_1, \mathbf{n}_2 \rangle$ phân phối đều trên $[-1, 1]$, theo định lý Archimedes về diện tích của một đới cầu. Do đó $\cos\frac\theta2 = \frac12(1 - s)$ phân phối đều trên $[0, 1]$ với góc $\theta \in [0, \pi]$ của tích. Vậy
$$ \text{mật độ của } \theta \text{ sau hai lần xoay là } \tfrac12\sin\tfrac\theta2 , \qquad 0 \le \theta \le \pi . $$ {#eq:pewe-two-turns}
Trung bình của nó là $\int_0^\pi \frac\theta2\sin\frac\theta2 \, d\theta = 2$ radian, khoảng $114.59^\circ$. Với độ đo Haar, mật độ là $(1 - \cos\theta)/\pi$, với trung bình $126.48^\circ$ (@eq:lhaa-angle). Vậy hai lần xoay là chưa đủ.
:::

Với nhiều lần xoay hơn, tính trực tiếp thì khó. Phân phối sau $n$ lần xoay là một tích chập $n$ lần trên nhóm $SO(3)$. Trên đường tròn, ta biết phải làm gì. Cho $\mu$ là phân phối của một góc ngẫu nhiên $\varphi$, và cho $c_m$ là trung bình của $e^{im\varphi}$. Với tổng của $n$ góc độc lập có phân phối này, trung bình của $e^{im\varphi}$ là $c_m^n$. Vậy một chuỗi Fourier biến tích chập thành một tích, và các số $c_m^n$ với $m \ne 0$ cho biết phân phối ấy cách phân phối đều bao xa.

Với đường tròn, các hàm $e^{im\varphi}$ làm hai việc. Mỗi hàm là một đồng cấu, $e^{im(\varphi + \psi)} = e^{im\varphi}e^{im\psi}$, và cùng nhau chúng là một cơ sở trực chuẩn của $L^2$. Nhưng $SO(3)$ chỉ có đồng cấu hằng vào đường tròn, vì mỗi phép quay là một giao hoán tử: nó là tích của hai phép xoay nửa vòng $A$ và $PAP^{-1}$. Lối thoát là cho các số $e^{im\varphi}$ trở thành các ma trận. Các đồng cấu $SO(3) \to U(d)$ với mọi $d$ làm cùng hai việc đó. Đây là định lý Peter-Weyl cho $SO(3)$.

Trong Mục 7.9, ta trở lại với quả bóng. Ở đó ta chứng minh rằng không phép thử nào trên vị trí cuối sau bốn lần xoay có thể phân biệt bước ngẫu nhiên với độ đo Haar với lợi thế lớn hơn $0.0191$ về xác suất.

::: check chk:pewe-opening
1. Điểm được đánh dấu có thể ở đâu sau một lần xoay góc $90^\circ$ nếu trục nằm ngang?
2. Tìm độ cao trung bình của điểm được đánh dấu sau một lần xoay góc $90^\circ$ quanh một trục ngẫu nhiên.
3. Sau hai lần xoay, xác suất để góc tổng cộng nhiều nhất là $90^\circ$ là bao nhiêu? So sánh với độ đo Haar.
:::
