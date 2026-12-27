---
title: "Mặt sóng và tia"
source: content/C8-classical-mechanics/09-hamilton-jacobi/07-hjac-fronts.md
source_hash: "70717faf"
translator: agent
reviewed_by: ""
---

Quang học mô tả ánh sáng bằng các tia hoặc bằng các mặt sóng. Phương trình Hamilton-Jacobi cho cơ học cùng hai bức tranh đó [@arnold1989, §46].

## Các chuyển động như các tia

Cho $H = \frac12\lvert p \rvert^2 + U(q)$ là hàm Hamilton của một hệ tự nhiên. Ở đây $\langle v, w \rangle$ là [[riemannian-metric|mêtric Riemann]] mà với nó $\frac12\langle v, v \rangle$ là động năng, được gọi là $g$ trong Chương 3, và $\lvert p \rvert$ là độ dài của một đối vectơ trong mêtric đó. Cho $\operatorname{grad}$ là gradient của nó (@def:tlie-gradient). Khi đó vận tốc ứng với $p = dS$ là $\operatorname{grad}S$.

::: proposition prop:hjac-fronts (Mặt sóng và tia) {lean="none: math3-lean chứng minh điều này cho một tập mở của một không gian vectơ, chưa cho tập mở của mọi đa tạp"}
Cho $S$ là một nghiệm trơn của $\frac12\lvert dS \rvert^2 + U = E$ trên một tập mở $V$ với $U < E$.

1. Mỗi nghiệm của $q' = \operatorname{grad}S(q)$ là một chuyển động có năng lượng $E$, và động lượng của nó là $dS$. Ta gọi các chuyển động này là các tia của $S$.
2. Các tập mức của $S$, gọi là các mặt sóng, là các siêu mặt. Các tia cắt chúng theo góc vuông trong mêtric $\langle\cdot, \cdot\rangle$.
3. Cho $g_E$ là mêtric Jacobi (@def:varp-jacobi-metric). Mọi đường cong trong $V$ từ $q_0$ đến $q_1$ có $g_E$-độ dài ít nhất là $S(q_1) - S(q_0)$. Một đường cong chính quy có đúng độ dài này khi và chỉ khi nó là một tia, sai khác tham số của nó.
:::

::: proof
1. Trong tọa độ $p_i(t) = \partial_iS(q(t))$ và $q'^j = \partial H/\partial p_j$. Lấy đạo hàm của $H(q, dS(q)) = E$ theo $q^i$:
$$ \frac{\partial H}{\partial q^i} + \sum_j\frac{\partial H}{\partial p_j}\,\partial_i\partial_jS = 0 , \qquad \text{nên} \qquad p_i' = \sum_j\partial_i\partial_jS\;q'^j = -\frac{\partial H}{\partial q^i} . $$
2. Ta có $\lvert\operatorname{grad}S\rvert^2 = 2(E - U) > 0$, nên $dS \ne 0$, và các tập mức là các siêu mặt. Nếu $v$ tiếp xúc với một tập mức, thì $\langle\operatorname{grad}S, v\rangle = dS(v) = 0$.
3. Với mỗi vectơ tiếp xúc $v$ bất đẳng thức Cauchy-Schwarz cho
$$ dS(v) = \langle\operatorname{grad}S, v\rangle \le \sqrt{2(E - U)}\,\lvert v \rvert = \lvert v \rvert_{g_E} . $$ {#eq:hjac-calibration}
Lấy tích phân dọc theo đường cong. Với $v \ne 0$ đẳng thức xảy ra khi và chỉ khi $v$ là một bội dương của $\operatorname{grad}S$.
:::

Phần 3 là mối liên hệ với Maupertuis. Theo @thm:varp-jacobi-metric các chuyển động có năng lượng $E$ là dừng đối với $g_E$-độ dài, tức là tác dụng rút gọn. Ở đây một tia thậm chí là đường cong ngắn nhất trong $V$ giữa hai đầu của nó. Điều này cần một hàm $S$ trơn trên toàn bộ $V$. Ở nơi các tia cắt nhau, không có hàm $S$ như vậy, và một chuyển động không nhất thiết là ngắn nhất.

::: pitfall pit:hjac-normal (Vuông góc trong mêtric nào?)
Động lượng $dS$ là một đối vectơ, còn vận tốc là một vectơ. Với một điểm trong không gian có một khối lượng, chúng có cùng hướng, và các tia vuông góc với các mặt sóng theo nghĩa thông thường. Với $H = \frac12(p_1^2 + \frac14p_2^2)$, hai vật trên một đường thẳng có các khối lượng $1$ và $4$, lấy $S = q^1 + 2q^2$. Các mặt sóng là các đường thẳng $q^1 + 2q^2 = \text{const}$, với pháp tuyến $(1, 2)$ trong mặt phẳng của $q^1$, $q^2$. Nhưng vận tốc là $(1, \frac12)$.
:::

## Nguyên lý Huygens

Làm thế nào tìm được mặt sóng $S = s + \delta$ từ mặt sóng $S = s$? Lấy một điểm $q_0$ của mặt sóng thứ nhất. Theo phần 3, mọi điểm có $g_E$-khoảng cách nhỏ hơn $\delta$ đến $q_0$, dọc theo các đường cong trong $V$, có $S < s + \delta$. Tia từ $q_0$ đến mặt sóng mới ở đúng khoảng cách $\delta$. Vậy mặt cầu nhỏ bán kính $\delta$ quanh $q_0$ chạm mặt sóng mới tại điểm cuối của tia này và không cắt qua nó.

Đây là nguyên lý Huygens cho một chuyển động có năng lượng cố định: mặt sóng mới là hình bao của các mặt cầu quanh các điểm của mặt sóng cũ. Điều này cần một $\delta$ nhỏ và một mảnh compact của mặt sóng cũ, để tất cả ở lại bên trong $V$. Trong mêtric $\langle\cdot, \cdot\rangle$ bán kính của các mặt cầu vào khoảng $\delta/\sqrt{2(E - U)}$ và thay đổi từ nơi này sang nơi khác. @fig:hjac-fronts cho thấy chúng trong một trường đều.

::: figure fig:hjac-fronts {fig=c8-hjac-fronts width=0.8}
Phép dựng của Huygens cho một khối lượng đơn vị trong $U = y$ với $E = 1$. Từ các điểm của mặt sóng $S = 0$ (đường cong đen phía dưới) ta vẽ các đường cong có $g_E$-khoảng cách $0.3$. Chúng chạm mặt sóng $S = 0.3$ (màu nhấn). Ở cao hơn vật chậm hơn, và các đường cong lớn hơn.
:::

Hàm $S - Et$ là nghiệm của phương trình có thời gian, và các tập mức của nó di chuyển. Một tập mức đi từ một mặt sóng đến mặt sóng tiếp theo trong thời gian $\delta/E$ nếu $E > 0$. Vậy các tập mức di chuyển với tốc độ $E/\sqrt{2(E - U)}$, nhanh ở nơi vật chậm.

::: check chk:hjac-fronts
1. Tìm các mặt sóng và các tia của $S = \sqrt{2E}\,\lvert q \rvert$ cho một khối lượng đơn vị tự do trong mặt phẳng bỏ đi $0$.
2. Cho $E = 1$ và $U = y$ với một khối lượng đơn vị trong mặt phẳng. Bán kính thông thường của một $g_E$-đường tròn nhỏ có $g_E$-bán kính $0.1$ quanh $(0, 0)$ và quanh $(0, \frac12)$ là bao nhiêu, đến bậc nhất?
3. Các đường tròn lớn trên một mặt cầu xuất phát từ cực bắc là các tia của $S =$ khoảng cách đến cực. Trên tập $V$ nào thì $S$ trơn, và phần 3 của @prop:hjac-fronts nói gì ở đó?
:::
