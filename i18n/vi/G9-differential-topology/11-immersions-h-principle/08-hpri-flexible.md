---
title: "Những gì khác cũng mềm dẻo"
source: content/G9-differential-topology/11-immersions-h-principle/08-hpri-flexible.md
source_hash: "b5a68963"
translator: agent
reviewed_by: ""
---

Tích phân lồi cần một quan hệ dồi dào. Mục này nêu các định lý khác cùng loại. Các định lý lớn chỉ được phát biểu, kèm theo nguồn, nhưng ta cho thấy chúng nói gì trong các ví dụ.

## Các đa tạp mở

Một đa tạp là *mở* nếu nó không có biên và không có thành phần compact nào. Trên một đa tạp mở có chỗ để đẩy một khó khăn ra vô cực, và điều này thay cho tính dồi dào.

Ta gọi một quan hệ $\mathcal{R} \subseteq J^1(M, N)$ là *bất biến* nếu nó không phụ thuộc vào các tọa độ của $M$: với mỗi vi phôi $\varphi$ giữa các tập con mở của $M$ và mỗi $(x, y, L) \in \mathcal{R}$ có $x$ thuộc miền xác định của vi phôi, ta có $(\varphi(x), y, L \circ d\varphi_x^{-1}) \in \mathcal{R}$. Một điều kiện về hạng của $L$ là bất biến.

::: theorem thm:hpri-open-manifolds (Gromov, chỉ phát biểu) {lean="none: Mathlib không có quan hệ dưới dạng tập các jet và không có không gian các nghiệm hình thức"}
Cho $M$ là một đa tạp mở, $N$ là một đa tạp không có biên, và $\mathcal{R} \subseteq J^1(M, N)$ là một quan hệ mở và bất biến. Khi đó mỗi nghiệm hình thức của $\mathcal{R}$ đồng luân qua các nghiệm hình thức với một nghiệm hình thức holonomic. Hơn nữa, ánh xạ từ không gian các nghiệm đến không gian các nghiệm hình thức là một tương đương đồng luân yếu.
:::

Ta không chứng minh định lý này [@gromov1986; @eliashberg2002]. Có hai trường hợp cũ hơn. Hirsch và Poénaru chứng minh rằng một đa tạp mở có số chiều $n$ với phân thớ tiếp xúc tầm thường có một phép dìm vào $\mathbb{R}^n$ [@hirsch1961; @poenaru1962]. Với quan hệ “$L$ là toàn ánh”, trong đó $m \geq n$, đây là định lý của Phillips: trên một đa tạp mở, mỗi đồng cấu phân thớ toàn ánh $TM \to TN$ đồng luân với vi phân của một [[submersion|phép ngập]] [@phillips1967]. Một đa tạp đóng cho thấy tính mở là cần thiết. Mặt xuyến $T^2$ khả song, nên có một phép ngập hình thức từ $T^2$ đến $\mathbb{R}$. Nhưng một hàm trên $T^2$ có một điểm cực đại, và tại đó hàm này không phải là một phép ngập.

Trường hợp $m = n$ không phải là một trường hợp của @thm:hpri-ample. Nếu $L$ khả nghịch trên $\mathbb{R}^n$ thì các giá trị của $L'(v)$ giữ cho ánh xạ khả nghịch lấp đầy hai nửa không gian mở, và mỗi nửa không gian đều lồi. Đây là lát cắt thứ ba của @fig:hpri-ample.

::: example ex:hpri-torus-point (Mặt xuyến bỏ đi một điểm, trong mặt phẳng)
Cho $T = \mathbb{R}^2 / \mathbb{Z}^2$ và cho $q$ là lớp của $(\frac{1}{2}, \frac{1}{2})$. Phân thớ tiếp xúc của $T$ là tầm thường, nên $T \setminus \{q\}$ có một phép dìm hình thức vào $\mathbb{R}^2$. Theo @thm:hpri-open-manifolds, nó có một phép dìm. Ta có thể tìm một phép dìm như thế bằng tay.

*Làm cho lỗ lớn hơn.* Cho $\overline{D}$ là đĩa đóng quanh $q$ với bán kính $0.4$. Lấy một vi phôi $(0, 0.5) \to (0.4, 0.5)$ là ánh xạ đồng nhất ở gần $0.5$, và áp dụng nó cho khoảng cách đến $q$. Ta được một vi phôi từ $T \setminus \{q\}$ đến $T \setminus \overline{D}$. Lấy các tọa độ $x, y \in [-\frac{1}{2}, \frac{1}{2}]$. Các điểm có $|x| \geq \frac{1}{4}$ và $|y| \geq \frac{1}{4}$ cách $q$ không quá $\sqrt{2}/4 < 0.4$. Vậy $T \setminus \overline{D}$ nằm trong hợp $W$ của hai dải $|y| < \frac{1}{4}$ và $|x| < \frac{1}{4}$.

*Đặt hai dải vào mặt phẳng.* Cho $c_1 \colon \mathbb{R}/\mathbb{Z} \to \mathbb{R}^2$ là một đường cong đóng chính quy với $c_1(x) = (x, 0)$ khi $|x| \leq \frac{1}{4}$ và có độ cong với giá trị tuyệt đối nhỏ hơn $4$: một hình chữ nhật lớn có các góc tròn. Cho $c_2$ là một đường cong như thế với $c_2(y) = (0, y)$ khi $|y| \leq \frac{1}{4}$. Với các vectơ pháp tuyến đơn vị $n_1$ và $n_2$ ở bên trái, đặt
$$ g(x, y) = c_1(x) + y \, n_1(x) \ \text{trên dải } |y| < \tfrac{1}{4}, \qquad g(x, y) = c_2(y) - x \, n_2(y) \ \text{trên dải } |x| < \tfrac{1}{4} . $$
Trên hình vuông nơi hai dải cắt nhau, cả hai công thức đều cho $g(x, y) = (x, y)$. Đạo hàm của $c_1(x) + y n_1(x)$ theo $x$ là $(1 - y \kappa_1(x)) c_1'(x)$, trong đó $\kappa_1$ là độ cong. Đạo hàm này là một bội dương của $c_1'(x)$, và đạo hàm theo $y$ trực giao với nó. Vậy $g$ là một phép dìm của $W$, và ta hạn chế nó lên $T \setminus \overline{D}$.

Hai dải còn cắt nhau ở một nơi khác của mặt phẳng. Ở đó $g$ không đơn ánh, nhưng nó vẫn là một phép dìm. Mặt xuyến đóng không có phép dìm nào vào mặt phẳng, vì ảnh của nó sẽ vừa mở vừa compact.
:::

## Các ánh xạ giữ nguyên độ dài

Cho $M$ là một đa tạp với một [[riemannian-metric|mêtric Riemann]]. Một ánh xạ $f \colon M \to \mathbb{R}^q$ thuộc lớp $C^1$ là *đẳng cự* nếu $|df_x(v)| = |v|$ với mọi vectơ tiếp xúc $v$. Nó là *rút ngắn ngặt* nếu $|df_x(v)| < |v|$ với mọi $v \neq 0$.

::: theorem thm:hpri-nash-kuiper (Nash và Kuiper, chỉ phát biểu) {lean="none: Mathlib không có định lý của Nash và Kuiper"}
Cho $M$ là một đa tạp Riemann compact không có biên, và cho $f \colon M \to \mathbb{R}^q$ là một phép nhúng trơn rút ngắn ngặt với $q \geq m + 1$. Khi đó với mỗi $\varepsilon > 0$ có một phép nhúng đẳng cự $g \colon M \to \mathbb{R}^q$ thuộc lớp $C^1$ sao cho $|g(x) - f(x)| < \varepsilon$ với mọi $x$.
:::

Nash chứng minh định lý này cho $q \geq m + 2$ [@nash1954], và Kuiper cho $q = m + 1$ [@kuiper1955]. Vậy một mặt cầu tròn bán kính $1$ có một phép nhúng đẳng cự thuộc lớp $C^1$ vào một quả cầu nhỏ tùy ý: hãy bắt đầu với $f(x) = \varepsilon x$. Với các ánh xạ thuộc lớp $C^2$, điều này sai. Một mặt compact thuộc lớp $C^2$ trong $\mathbb{R}^3$ tiếp xúc từ bên trong với mặt cầu nhỏ nhất bao quanh nó, có bán kính $r$. Tại điểm tiếp xúc, độ cong của mặt ít nhất là $1/r^2$, và một ánh xạ đẳng cự thuộc lớp $C^2$ giữ nguyên độ cong. Với các ánh xạ trơn, đây là một định lý của Gauss, và nó vẫn đúng với lớp $C^2$.

Quan hệ của các ánh xạ đẳng cự không mở. Các lát cắt là các mặt cầu hoặc các đường tròn, và bao lồi của chúng là các quả cầu chứ không phải toàn bộ không gian. Vậy @thm:hpri-ample không áp dụng được, nhưng các phép tạo nếp gợn thì áp dụng được. Nếu $f$ rút ngắn thì vectơ $\partial_jf$ nằm *bên trong* mặt cầu gồm các giá trị được phép, nên nó là trung bình của một vòng trên mặt cầu này. Một phép tạo nếp gợn làm cho các độ dài theo một hướng gần đúng. Sai số không bằng $0$, nên người ta bắt đầu với các độ dài hơi quá nhỏ và lặp lại quá trình này. Các ánh xạ hội tụ trong $C^1$, còn các đạo hàm cấp hai không bị chặn.

::: example ex:hpri-flat-torus (Một mặt xuyến phẳng trong không gian)
Mặt xuyến $T = \mathbb{R}^2 / \mathbb{Z}^2$ có mêtric $dx^2 + dy^2$ với độ cong $0$. Theo lập luận ở trên, nó không có phép nhúng đẳng cự nào thuộc lớp $C^2$ vào $\mathbb{R}^3$. Mặt xuyến tròn xoay
$$ f(x, y) = \bigl( (R + r \cos 2\pi y) \cos 2\pi x, \ (R + r \cos 2\pi y) \sin 2\pi x, \ r \sin 2\pi y \bigr) $$
với $R = 0.1$ và $r = 0.045$ là rút ngắn ngặt: ta có $|\partial_yf| = 2\pi r \approx 0.283$ và $|\partial_xf| \leq 2\pi (R + r) \approx 0.911$, và hai vectơ này trực giao.

Bước thứ nhất tạo nếp gợn cho $f$ theo hướng $y$ với các vòng của @eq:hpri-bessel-loop, trong đó $\ell = 1$, $T$ là hướng của $\partial_yf$ và $n$ là vectơ pháp tuyến đơn vị của mặt. Kết quả $f_1$ là một mặt tròn xoay có các kinh tuyến là các đường sóng. Với $20$ sóng, ta có $|\partial_xf_1| < 0.98$, nên $f_1$ vẫn rút ngắn theo hướng $x$. Bước thứ hai tạo nếp gợn cho $f_1$ theo hướng này, và kết quả là $f_2$. @fig:hpri-torus cho thấy cả hai mặt. Một chương trình tính các đạo hàm của $f_2$ với $2000$ sóng trong bước thứ hai. Nó tìm thấy $|\partial_xf_2|$ nằm giữa $0.999$ và $1.001$, còn $|\partial_yf_2|$ nằm giữa $0.91$ và $1.09$. Cosin của góc giữa hai vectơ nhỏ hơn $0.0003$. Vậy $f_2$ gần như đẳng cự.

Năm 2012, Borrelli, Jabrane, Lazarus và Thibert đã tính một mặt xuyến phẳng theo cách này, với một dãy các phép tạo nếp gợn theo ba hướng [@borrelli2012]. Giới hạn là một mặt thuộc lớp $C^1$ trông giống một fractal, nhưng nó có một mặt phẳng tiếp xúc tại mỗi điểm.
:::

::: figure fig:hpri-torus {fig=g9-hpri-torus width=1.0}
(a) Mặt xuyến tròn xoay sau một bước: các sóng theo hướng của kinh tuyến. (b) Một phần của mặt xuyến sau hai bước: các sóng nhỏ hơn theo hướng kia chạy trên các sóng đầu tiên. Để thấy được các sóng nhỏ này, ở đây bước thứ hai chỉ có $120$ sóng.
:::

## Các mặt cầu có số chiều khác

Với những $n$ nào thì có thể lộn mặt trong của $S^n \subset \mathbb{R}^{n+1}$ ra ngoài? Theo @pit:hpri-antipodal, câu hỏi là liệu $\iota$ và $r \circ \iota$ có đồng luân chính quy với nhau hay không, trong đó $r$ là phép phản xạ qua một siêu phẳng.

::: theorem thm:hpri-which-spheres (Những mặt cầu nào lộn được mặt trong ra ngoài) {lean="none: Mathlib không có đồng luân chính quy và không có định lý nào về các mặt cầu khả song"}
Phép bao hàm $\iota \colon S^n \to \mathbb{R}^{n + 1}$ đồng luân chính quy với $r \circ \iota$ khi và chỉ khi $n = 0$, $n = 2$ hoặc $n = 6$.
:::

::: proof
*Kế hoạch.* Ta chứng tỏ rằng với $n \geq 1$, có thể lộn mặt trong của mặt cầu $S^n$ ra ngoài khi và chỉ khi $S^{n+1}$ khả song. Sau đó ta dùng một định lý mà ta không chứng minh: Bott và Milnor [@bottmilnor1958] và Kervaire [@kervaire1958] chỉ ra rằng $S^1$, $S^3$ và $S^7$ là các mặt cầu khả song duy nhất có số chiều dương.

*Trường hợp $n = 0$.* Mặt cầu $S^0$ gồm hai điểm $1$ và $-1$ của đường thẳng. Trong số chiều $0$, mỗi ánh xạ đều là một phép dìm, nên hai điểm này có thể đi xuyên qua nhau.

*Từ các phép dìm đến các ma trận.* Cho $n \geq 1$. Với $x \in S^n$, cho $r_x$ là phép phản xạ của $\mathbb{R}^{n+1}$ với $r_x(x) = -x$ và $r_x(v) = v$ khi $v$ trực giao với $x$. Như trong chứng minh của @cor:hpri-smale-sphere, ta mở rộng mỗi phép dìm hình thức $A$ bằng một vectơ pháp tuyến thành một ánh xạ $B \colon S^n \to GL_{n+1}^+$, và các đồng luân ứng với các đồng luân. Với $d\iota$, ta được $B_x = I$. Với $d(r \circ \iota)$, vectơ pháp tuyến phải là $-r(x)$, vì $r$ có định thức $-1$. Vậy $B'_x = r \circ r_x$. Theo @thm:hpri-smale-hirsch, có thể lộn mặt trong của mặt cầu ra ngoài khi và chỉ khi $x \mapsto r \circ r_x$ đồng luân với ánh xạ hằng $I$ trong $GL_{n+1}^+$. Điều này đúng khi và chỉ khi $x \mapsto r_x$ đồng luân với một ánh xạ hằng trong $GL_{n+1}(\mathbb{R})$.

*Từ các ma trận đến phân thớ tiếp xúc.* Viết $\mathbb{R}^{n+2} = \mathbb{R} e_0 \oplus \mathbb{R}^{n+1}$. Với một điểm $y \neq -e_0$ của $S^{n+1}$, cho $P_y$ là phép quay dọc theo đường tròn lớn từ $e_0$ đến $y$, là ánh xạ đồng nhất trên các vectơ trực giao với $e_0$ và $y$. Phép quay này đưa $\mathbb{R}^{n+1} = T_{e_0}S^{n+1}$ đến $T_yS^{n+1}$. Định nghĩa $Q_y$ với $y \neq e_0$ theo cùng cách đó với điểm bắt đầu $-e_0$. Tại một điểm $x \in S^n$ của xích đạo, ta có $P_x(x) = -e_0$ và $Q_x(x) = e_0$, và cả hai là ánh xạ đồng nhất trên các vectơ của $\mathbb{R}^{n+1}$ trực giao với $x$. Vậy $Q_x^{-1} P_x = r_x$.

Một tầm thường hóa của $TS^{n+1}$ gồm các ánh xạ liên tục $a, b$ từ hai nửa mặt cầu đóng đến $GL_{n+1}(\mathbb{R})$ với $P_x a(x) = Q_x b(x)$ trên xích đạo, tức là $r_x = b(x) a(x)^{-1}$. Các nửa mặt cầu co được về một điểm, nên trong trường hợp này $x \mapsto r_x$ đồng luân với một ánh xạ hằng. Ngược lại, một đồng luân từ một ánh xạ hằng đến $x \mapsto r_x$ là một mở rộng $b$ lên nửa mặt cầu dưới, và với $a = I$ ta được một tầm thường hóa. Tầm thường hóa này liên tục. Các trường vectơ trơn ở gần $n + 1$ trường của nó vẫn độc lập tuyến tính tại mỗi điểm, nên cũng có một tầm thường hóa trơn.

Vậy với $n \geq 1$, có thể lộn mặt trong của mặt cầu $S^n$ ra ngoài khi và chỉ khi $n + 1$ bằng $3$ hoặc $7$, hoặc $n + 1 = 1$, và trường hợp cuối này bị loại ở đây.
:::

Với $n = 1$, một lần nữa ta thấy rằng không thể lộn mặt trong của đường tròn ra ngoài, và bây giờ lý do là $S^2$ không khả song (@thm:vbd-ts2-nontrivial).

::: check chk:hpri-flexible
1. Cho $f \colon M \to N$ là một phép ngập, trong đó $M$ compact, khác rỗng và không có biên, và cho $N$ liên thông. Hãy chứng tỏ rằng $f$ là toàn ánh và $N$ compact. Tại sao điều này cho nhiều phép ngập hình thức không đồng luân với một phép ngập hình thức holonomic nào?
2. Tại sao $f(x) = \varepsilon x$ trên $S^2$ với $\varepsilon < 1$ là rút ngắn ngặt, còn $f(x) = -x$ thì không?
3. Trong @ex:hpri-torus-point, ta dùng ở đâu điều kiện độ cong của $c_1$ nhỏ hơn $4$?
:::
