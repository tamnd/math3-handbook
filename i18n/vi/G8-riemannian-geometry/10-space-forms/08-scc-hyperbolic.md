---
title: "Dán các đa giác và các khối đa diện"
source: content/G8-riemannian-geometry/10-space-forms/08-scc-hyperbolic.md
source_hash: "14c56936"
translator: agent
reviewed_by: ""
---

## Định lý dán

Một *đa giác lồi* trong $M_k^2$ là một giao của hữu hạn nửa mặt phẳng, compact và có điểm trong. Với $k > 0$, nó còn phải nằm trong một nửa mặt cầu mở. Một khối đa diện lồi trong $M_k^3$ được định nghĩa theo cùng cách đó.

::: theorem thm:scc-gluing (Dán)
1. Lấy hữu hạn đa giác lồi trong $M_k^2$. Ghép các cạnh của chúng thành các cặp gồm hai cạnh khác nhau, có thể thuộc cùng một đa giác, và dán hai cạnh của mỗi cặp bằng một phép đẳng cự. Cho các góc trong mỗi lớp gồm các đỉnh được dán có tổng $2\pi$. Khi đó kết quả $X$ là một mặt đóng với một mêtric có độ cong hằng $k$. Trên mỗi đa giác, nó là mêtric đã cho. Mặt $X$ có thể có nhiều thành phần.
2. Lấy hữu hạn khối đa diện lồi trong $M_k^3$. Ghép các mặt của chúng thành các cặp gồm hai mặt khác nhau. Dán mặt $F$ của $P$ với mặt đi cặp $F'$ của $P'$ bằng một phép đẳng cự của $M_k^3$ bảo toàn định hướng. Nó biến $F$ thành $F'$, và biến $P$ sang phía của $F'$ không chứa $P'$. Cho các góc nhị diện trong mỗi lớp gồm các cạnh được dán có tổng $2\pi$. Khi đó $X$ là một đa tạp đóng, có định hướng, có số chiều $3$, với một mêtric có độ cong hằng $k$. Trên mỗi khối đa diện, nó là mêtric đã cho.

Mỗi thành phần của $X$ là đầy đủ, nên nó là một thương của $M_k^2$ hoặc $M_k^3$.
:::

::: proof
*Số chiều 2.* Một điểm $x \in X$ là một lớp hữu hạn gồm các điểm của các đa giác. Với $r$ nhỏ, gọi $U_r(x)$ là ảnh của mọi điểm cách một điểm của lớp một khoảng nhỏ hơn $r$. Ta dựng một bản đồ $\varphi_x$ từ $U_r(x)$ lên một đĩa bán kính $r$ trong $M_k^2$, là một phép đẳng cự trên mảnh nằm trong mỗi đa giác.

Nếu $x$ là một điểm trong của một đa giác, thì điều này là rõ ràng. Nếu $x$ nằm bên trong một cạnh, thì các mảnh là hai nửa đĩa. Một phép đẳng cự của $M_k^2$ mở rộng ánh xạ dán và đặt hai nửa đĩa ở hai phía khác nhau của đường thẳng. Nếu $x$ là một lớp đỉnh, thì các mảnh là các hình quạt. Bắt đầu với một hình quạt, đi qua một cạnh của nó sang hình quạt tiếp theo, rời hình quạt này qua cạnh kia của nó, và cứ như vậy. Mỗi hình quạt có hai cạnh, và mỗi cạnh có một cạnh đi cặp. Vậy đường đi khép kín sau khi đã gặp mỗi hình quạt của lớp đúng một lần. Đặt các hình quạt theo thứ tự này quanh một điểm $o$ của $M_k^2$. Các ánh xạ dán bảo toàn khoảng cách đến đỉnh, nên các cạnh khớp nhau. Tổng các góc là $2\pi$, nên cạnh cuối cùng trùng với cạnh đầu tiên, và hai cạnh này cũng khớp nhau.

Với $w \in U_r(x)$ và $s$ nhỏ, các mảnh của $U_s(w)$ nằm trong $\varphi_x$ như trong $\varphi_w$, vì các ánh xạ dán là như nhau. Vậy ở đó $\varphi_x$ là $\varphi_w$ rồi đến một phép đẳng cự của $M_k^2$. Do đó các phép đổi bản đồ là các phép đẳng cự của $M_k^2$ theo nghĩa địa phương, và các mêtric của các bản đồ phù hợp với nhau. Hai lớp khác nhau $x$, $y$ là hai tập hữu hạn không có điểm chung, nên $U_r(x)$ và $U_r(y)$ rời nhau với $r$ nhỏ, và $X$ là một không gian Hausdorff. Nó là ảnh của một tập compact, nên nó compact, và theo @thm:hori-hopf-rinow, mỗi thành phần là đầy đủ. Câu cuối cùng là @thm:scc-killing-hopf.

*Số chiều 3, các mặt và các cạnh.* Với các điểm bên trong các khối đa diện hoặc bên trong các mặt, các bản đồ như trước. Với một điểm bên trong một cạnh $e$ của $P$, ta đặt các khối đa diện của lớp của $e$ quanh cạnh, như ta đã làm với các hình quạt. Các góc có tổng $2\pi$, nên mặt cuối cùng nằm trên mặt phẳng của mặt đầu tiên. Hợp thành $h$ của các ánh xạ dán là một phép đẳng cự của $M_k^3$ biến $e$ thành chính nó và biến mặt đầu tiên thành chính nó. Nó cũng bảo toàn phía của mặt này có chứa $P$. Vậy $h$ là $1$, hoặc nó phản xạ qua mặt phẳng trực giao với $e$ tại trung điểm của nó. Ánh xạ thứ hai đổi định hướng. Vậy $h = 1$, phép dán khép kín, và các điểm khác nhau của $e$ không được dán với nhau.

*Các đỉnh.* Cho $x$ là một lớp đỉnh. Với một đỉnh $v$ của $P$ trong lớp, các vectơ đơn vị tại $v$ hướng vào $P$ tạo thành một đa giác lồi trong mặt cầu đơn vị $S^2$ của không gian tiếp xúc. Các cạnh của nó thuộc các mặt tại $v$. Các đỉnh của nó thuộc các cạnh, và các góc của nó là các góc nhị diện. Đạo hàm của các ánh xạ dán ghép các cạnh của các đa giác này thành từng cặp và dán chúng. Theo trường hợp các cạnh, các góc trong mỗi lớp có tổng $2\pi$. Theo phần 1, kết quả $\Sigma$ là một mặt đóng có $K = 1$. Nó có định hướng, vì các ánh xạ dán bảo toàn định hướng. Nó liên thông, vì các điểm của lớp $x$ được nối với nhau bằng các dãy ánh xạ dán. Theo @thm:scc-killing-hopf và @thm:scc-even, $\Sigma$ là $S^2$ hoặc $\mathbb{R}P^2$. Vì nó có định hướng, có một phép đẳng cự $I$ từ $\Sigma$ lên mặt cầu đơn vị của $T_oM_k^3$ với một điểm $o$. Bản đồ biến điểm cách $v$ một khoảng $t < r$ theo hướng $\xi$ thành điểm cách $o$ một khoảng $t$ theo hướng $I(\xi)$. Trên mỗi mảnh, $I$ là thu hẹp của một phép đẳng cự tuyến tính, nên ở đó bản đồ là một phép đẳng cự. Phần còn lại của chứng minh giống như với số chiều 2.
:::

Điều kiện tại các cạnh là đủ: tại các đỉnh không còn gì phải kiểm tra. Nhưng điều này cần đến định hướng.

::: corollary cor:scc-genus (Mọi giống)
Mỗi mặt đóng định hướng được có giống $g \ge 2$ có một mêtric với $K = -1$.
:::

::: proof
Lấy đa giác đều của $\mathbb{H}^2$ có $4g$ cạnh và góc $\frac{\pi}{2g}$. Nó tồn tại theo @ex:scc-regular, vì $\frac{\pi}{2g} < \pi - \frac{\pi}{2g}$, và $\cosh R = \cot^2\frac{\pi}{4g}$. Dán các cạnh của nó theo từ $a_1b_1a_1^{-1}b_1^{-1} \cdots a_gb_ga_g^{-1}b_g^{-1}$ của $M_g$. Chúng có cùng độ dài. Theo @prop:svk-surfaces, mọi đỉnh nằm trong một lớp, và tổng các góc là $4g \cdot \frac{\pi}{2g} = 2\pi$. Bây giờ dùng @thm:scc-gluing.
:::

::: example ex:scc-octagon (Các cạnh đối diện của hình bát giác)
Cho hình bát giác (@fig:scc-octagon) có các đỉnh $v_0, \dots, v_7$ và các cạnh $s_j = v_jv_{j+1}$, với các chỉ số lấy theo môđun $8$. Phép tịnh tiến biến $s_{j+4}$ thành $s_j$ biến $v_{j+4}$ thành $v_{j+1}$. Vậy $v_i$ được dán với $v_{i-3}$, và vì $3$ nguyên tố cùng nhau với $8$, mọi đỉnh nằm trong một lớp. Góc $\frac{\pi}{4}$ cho tổng $2\pi$. Dọc theo biên, từ là $ab^{-1}cd^{-1}a^{-1}bc^{-1}d$. Từ này định hướng được, với $\chi = 1 - 4 + 1 = -2$. Vậy mặt có giống $2$ (@thm:cw-classification), và diện tích của nó là $4\pi$.
:::

::: figure fig:scc-octagon {fig=g8-scc-octagon width=1.0}
(a) Hình bát giác đều có các góc $\frac{\pi}{4}$ trong mô hình đĩa. Các mũi tên cho thấy các cặp cạnh đối diện. Cả tám đỉnh trở thành một điểm. (b) Hình bát giác $P$ và tám ảnh $a_kP$, là các ảnh gặp nó dọc theo một cạnh. Đường đứt nét là trục của $a_0$. Phần của trục nằm trong $P$ trở thành một đường trắc địa đóng có độ dài $3.05714$.
:::

## Không gian của Seifert và Weber

Cho $P$ là một khối mười hai mặt đều trong $M_k^3$ có bán kính nội tiếp $r$ và góc nhị diện $\delta$. Các hướng từ tâm $o$ đến hai mặt kề nhau tạo thành góc $\omega$ với $\cos\omega = \frac{1}{\sqrt{5}}$. Mặt phẳng qua $o$ với các hướng này trực giao với cạnh chung. Trong mặt phẳng đó, $o$, tâm của một mặt và điểm của cạnh tạo thành một tam giác có các góc $\frac{\omega}{2}$, $\frac{\pi}{2}$ và $\frac{\delta}{2}$. Cạnh $r$ đối diện với $\frac{\delta}{2}$. Vậy @eq:scc-angle-law cho
$$ \cos\frac{\delta}{2} = \sin\frac{\omega}{2}\ \mathrm{cs}_k(r) , \qquad \sin\frac{\omega}{2} = 0.525731 . $$ {#eq:scc-dihedral}

::: example ex:scc-seifert-weber (Ba khối mười hai mặt)
Với $k = 0$, ta được $\delta = 116.565°$ với mỗi $r$. Với $k = 1$, góc tăng theo $r$, và $\delta = 120°$ cho $\cos r = 0.951057$, nên $r = 18°$, như trong @prop:scc-poincare. Với $k = -1$, góc giảm, và $\delta = 72°$ cho $\cosh r = 1.53884$ và $r = 0.99638$. Xét phép chiếu của $\mathbb{H}^3$ từ $o$ trong đó các đường thẳng hyperbolic là thẳng. Trong phép chiếu này, một điểm cách $o$ một khoảng $t$ thì cách tâm của hình cầu đơn vị một khoảng $\tanh t$. Ở đó $P$ là một khối mười hai mặt Euclid có bán kính nội tiếp $\tanh r = 0.7601$ và bán kính ngoại tiếp $0.7601/0.794654 = 0.956 < 1$. Vậy các đỉnh của nó là các điểm của $\mathbb{H}^3$, và $P$ compact.

Dán mỗi mặt với mặt đối diện bằng phép tịnh tiến dọc theo trục một đoạn $2r$ và một phép xoay $\frac{3}{10}$ vòng. Ta có $30$ cạnh, tạo thành sáu lớp, mỗi lớp năm cạnh (@exr:scc-seifert-weber), và $5 \cdot 72° = 360°$. Theo @thm:scc-gluing, kết quả là một đa tạp đóng có định hướng với $K = -1$. Đó là **không gian Seifert-Weber** [@weberseifert1933].
:::

::: check chk:scc-hyperbolic
1. Dán các cạnh đối diện của một hình lục giác đều của $\mathbb{R}^2$ bằng các phép tịnh tiến. Có bao nhiêu lớp đỉnh? Điều kiện có được thỏa mãn không?
2. Dán các cạnh của một hình vuông của $\mathbb{R}^2$ theo từ $aabb$. Điều kiện có được thỏa mãn không, và bạn được mặt nào? Một hình lục giác đều phải có góc nào với từ $aabbcc$?
3. Bạn được giống nào từ một đa giác đều có $12$ cạnh và một lớp đỉnh, nếu từ định hướng được? Tìm góc của nó.
:::
