---
title: "Dựng không gian từ các ô"
source: content/G5-algebraic-topology/05-cw-complexes-surfaces/01-cw-examples.md
source_hash: "895aded4"
translator: agent
reviewed_by: ""
---

Chương 3 đã dựng mặt xuyến từ một điểm, hai đường tròn và một đĩa, và đọc nhóm của nó từ những mảnh này. Mục này làm cho phương pháp đó trở nên tổng quát. Ta dán các đĩa thuộc mỗi số chiều dọc theo các mặt cầu biên của chúng, hết số chiều này đến số chiều khác.

## Mặt xuyến từ các ô của nó

Hãy bắt đầu với một điểm $v$. Dán hai bản sao của đoạn $I$, và dán cả hai đầu mút của mỗi bản sao vào $v$. Kết quả là hình số tám, với hai vòng $a$ và $b$. Sau đó dán một hình vuông dọc theo vòng của từ $a b a^{-1} b^{-1}$. Theo @ex:svk-torus-cell, kết quả là mặt xuyến $T^2$. @fig:cw-opening cho thấy ba giai đoạn này.

Vậy mặt xuyến có một mảnh số chiều $0$, hai mảnh số chiều $1$ và một mảnh số chiều $2$. Mỗi mảnh, trừ điểm, là một đĩa mở: một khoảng mở hoặc phần trong của hình vuông. Biên của nó được dán vào các mảnh có số chiều thấp hơn. Các số đếm $1$, $2$ và $1$ cho $1 - 2 + 1 = 0$. Các mục sau chỉ ra rằng tổng đan dấu này chỉ phụ thuộc vào mặt.

## Các ô và việc dán chúng

Ký hiệu $D^n$ là quả cầu đơn vị đóng của $\mathbb{R}^n$, $S^{n-1}$ là mặt cầu biên của nó, và $\operatorname{int} D^n = D^n \setminus S^{n-1}$ là quả cầu mở. Quả cầu $D^0$ là một điểm, và $S^{-1}$ là rỗng. Một *ô mở $n$ chiều* là một không gian đồng phôi với $\operatorname{int} D^n$, nên một ô mở $0$ chiều là một điểm.

Cho $X$ là một không gian, cho $J$ là một tập, và cho $\varphi_\alpha \colon S^{n-1} \to X$ là một ánh xạ với mỗi $\alpha \in J$. Lấy một bản sao $D^n_\alpha$ của quả cầu cho mỗi $\alpha$, và cho $\varphi$ là ánh xạ từ hợp rời của các biên $S^{n-1}_\alpha$ vào $X$ mà bằng $\varphi_\alpha$ trên bản sao $\alpha$. Hợp của các biên là đóng trong hợp của các quả cầu, nên không gian dán của @def:spq-adjunction
$$ Y = X \cup_\varphi \bigsqcup_{\alpha \in J} D^n_\alpha $$
được xác định. Ta nói $Y$ đến từ $X$ bằng cách dán các ô $n$ chiều $D^n_\alpha$ dọc theo các ánh xạ $\varphi_\alpha$. Dán các ô $0$ chiều là thêm một tập điểm, vì $S^{-1}$ là rỗng. Dán một ô $1$ chiều là dán hai đầu mút của một đoạn vào hai điểm của $X$, hai điểm này có thể trùng nhau. Dán một ô $2$ chiều là [[cell-attachment|dán một ô]] theo nghĩa của @sec:svk-cells.

::: lemma lem:cw-attach (Không gian sau khi dán các ô) {lean="none: Mathlib không có không gian thu được bằng cách dán các ô"}
Cho $Y$ đến từ $X$ bằng cách dán các ô $n$ chiều $D^n_\alpha$, và cho $q$ là ánh xạ thương từ $X \sqcup \bigsqcup_\alpha D^n_\alpha$ lên $Y$.

1. Hạn chế của $q$ trên $X$ là một phép đồng phôi lên một tập con đóng của $Y$.
2. Với mỗi $\alpha$, ánh xạ $q$ gửi $\operatorname{int} D^n_\alpha$ một cách đồng phôi lên một tập con mở $e_\alpha$ của $Y$. Các tập $e_\alpha$ rời nhau, và hợp của chúng là $Y \setminus q(X)$.
3. Một tập $F \subseteq Y$ là đóng khi và chỉ khi $q^{-1}(F) \cap X$ đóng trong $X$ và $q^{-1}(F) \cap D^n_\alpha$ đóng trong $D^n_\alpha$ với mỗi $\alpha$.
:::

::: proof
Phần 3 là định nghĩa của tôpô thương, vì một tập là đóng trong một hợp rời khi và chỉ khi nó gặp mỗi mảnh theo một tập đóng. Với phần 1, cho $C \subseteq X$ là đóng. Các điểm của hợp mà $q$ gửi vào $q(C)$ tạo thành tập $C \sqcup \bigsqcup_\alpha \varphi_\alpha^{-1}(C)$. Tập này đóng, vì mỗi $\varphi_\alpha$ liên tục. Vậy $q(C)$ đóng theo phần 3. Do đó $q$ hạn chế trên $X$ là liên tục, đơn ánh và đóng, nên nó là một phép đồng phôi lên tập đóng $q(X)$. Với phần 2, ánh xạ $q$ không dán điểm nào của $\operatorname{int} D^n_\alpha$ với một điểm khác. Vậy với một tập mở $U \subseteq \operatorname{int} D^n_\alpha$, nghịch ảnh của $q(U)$ là $U$, một tập mở. Do đó $q(U)$ mở, và $q$ hạn chế trên $\operatorname{int} D^n_\alpha$ là liên tục, đơn ánh và mở. Một điểm của $Y$ nằm ngoài $q(X)$ là ảnh của một điểm nằm trong một quả cầu nào đó.
:::

Từ đây trở đi ta đồng nhất $X$ với ảnh $q(X)$ của nó, để $X$ là một không gian con đóng của $Y$. Bổ đề tiếp theo nhận ra một không gian dán bên trong một không gian đã biết.

::: lemma lem:cw-recognize (Nhận ra một không gian dán) {lean="none: Mathlib không có không gian thu được bằng cách dán các ô"}
Cho $X$ compact, cho $J$ hữu hạn, và cho $Z$ là một không gian Hausdorff. Cho $g \colon X \sqcup \bigsqcup_{\alpha \in J} D^n_\alpha \to Z$ liên tục và toàn ánh, và giả sử $g(x) = g(y)$ khi và chỉ khi $x$ và $y$ được dán với nhau trong $Y = X \cup_\varphi \bigsqcup_\alpha D^n_\alpha$. Khi đó $g$ cảm sinh một phép đồng phôi từ $Y$ lên $Z$.
:::

::: proof
Ánh xạ $g$ là hằng trên các lớp của phép dán, nên nó cảm sinh một ánh xạ liên tục $\bar{g} \colon Y \to Z$ với $\bar{g} q = g$ (@thm:spq-quotient-universal). Theo giả thiết, $\bar{g}$ là một song ánh. Không gian $Y$ là ảnh của một không gian compact, nên nó compact (@thm:tcpt-image). Một song ánh liên tục từ một không gian compact lên một không gian Hausdorff là một phép đồng phôi (@thm:tcpt-homeomorphism).
:::

## Các mặt cầu

::: example ex:cw-sphere-one-cell (Một mặt cầu từ một điểm và một ô)
Cho $n \ge 1$. Dán một ô $n$ chiều vào một điểm $v$, bằng ánh xạ hằng $S^{n-1} \to \{ v \}$. Kết quả là thương $D^n / S^{n-1}$, như G1 đã ghi chú cho một không gian dán mà không gian thứ hai là một điểm duy nhất. Định nghĩa $h \colon D^n \to S^n \subseteq \mathbb{R}^n \times \mathbb{R}$ bởi
$$ h(x) = \Bigl( \frac{\sin(\pi |x|)}{|x|} \, x , \ \cos(\pi |x|) \Bigr) \quad (x \neq 0) , \qquad h(0) = (0, 1) . $$
Phần đầu có độ dài $\sin(\pi |x|)$, tiến về $0$ khi $x \to 0$, nên $h$ liên tục. Hai phần cho $\sin^2 + \cos^2 = 1$, nên $h$ ánh xạ vào $S^n$.

Ánh xạ này gửi mặt cầu $|x| = r$ tới các điểm của $S^n$ có tọa độ cuối bằng $\cos(\pi r)$. Với $0 < r < 1$ nó gửi mặt cầu đó một cách song ánh lên các điểm này, và nó gửi toàn bộ $S^{n-1}$ tới cực nam $(0, -1)$. Vậy $h$, cùng với ánh xạ gửi $v$ tới $(0, -1)$, thỏa mãn @lem:cw-recognize. Do đó $S^n \cong D^n / S^{n-1}$: mặt cầu có một cấu trúc với một ô $0$ chiều và một ô $n$ chiều.
:::

Mặt cầu cũng có một cấu trúc với hai ô ở mỗi số chiều. Bắt đầu với $S^0 = \{ -1, 1 \}$, hai điểm. Mặt cầu $S^k \subseteq \mathbb{R}^{k+1}$ chứa $S^{k-1}$ dưới dạng tập nơi tọa độ cuối bằng $0$. Bán cầu trên đóng, nơi tọa độ cuối ít nhất là $0$, đồng phôi với $D^k$ qua phép chiếu bỏ đi tọa độ cuối. Nghịch đảo của nó là $x \mapsto (x, \sqrt{1 - |x|^2})$, và biên của bán cầu là $S^{k-1}$. Điều tương tự đúng cho bán cầu dưới, với $-\sqrt{1 - |x|^2}$. Ánh xạ $S^{k-1} \sqcup D^k_+ \sqcup D^k_-$ vào $S^k$ bằng phép bao hàm trên $S^{k-1}$ và bằng hai nghịch đảo trên hai quả cầu. Ánh xạ này liên tục và toàn ánh, và nó dán đúng những điểm mà phép dán dọc theo ánh xạ đồng nhất của $S^{k-1}$ dán. Theo @lem:cw-recognize,
$$ S^k \cong S^{k-1} \cup_{\mathrm{id}} (D^k_+ \sqcup D^k_-) . $$
Vậy $S^n$ được dựng từ hai ô $0$ chiều, hai ô $1$ chiều, và cứ thế cho tới hai ô $n$ chiều. @fig:cw-sphere-cells cho thấy cả hai cấu trúc trên $S^2$.

::: figure fig:cw-sphere-cells {fig=g5-cw-sphere-cells width=0.95}
Hai cấu trúc ô trên mặt cầu $S^2$. (a) Đĩa $D^2$, với đường tròn biên được kéo lại thành một điểm $v$. (b) Mặt cầu với một ô $0$ chiều $v$ tại cực nam, và một ô $2$ chiều là toàn bộ phần còn lại. (c) Mặt cầu với hai ô $0$ chiều và hai ô $1$ chiều trên đường xích đạo, và hai bán cầu là các ô $2$ chiều.
:::

Các số đếm đan dấu khớp nhau. Một điểm và một ô $2$ chiều cho $1 + 1 = 2$. Hai ô ở mỗi số chiều $0$, $1$ và $2$ cho $2 - 2 + 2 = 2$. Mặt xuyến cho $0$. Các số này là đặc trưng Euler của mặt cầu và của mặt xuyến, được định nghĩa trong @sec:cw-surfaces.

## Các đồ thị và thứ tự dán

Một đồ thị tôpô (@def:svk-graph) là một tập đỉnh với các ô $1$ chiều được dán vào. Đoạn $D^1 = [-1, 1]$ là một bản sao của $I$, và biên $S^0 = \{ -1, 1 \}$ của nó đi tới điểm đầu và điểm cuối của cạnh. Vậy các đồ thị của Chương 3 chính là các không gian được dựng từ các ô $0$ chiều và các ô $1$ chiều.

Trong mặt xuyến, ô $2$ chiều được dán dọc theo một vòng chạy qua các ô $1$ chiều, những ô đã được dán trước. Thứ tự này là quy tắc chung. Các ô số chiều $n$ được dán vào không gian tạo bởi các ô có số chiều nhỏ hơn $n$. Một đĩa không thể được dán dọc theo biên của nó vào một đĩa đến sau, vì đĩa đó chưa có mặt. Quy tắc này cho phép chứng minh các sự kiện từng số chiều một, bằng quy nạp.

Các tích cho thêm ví dụ. Đường tròn có một ô $0$ chiều và một ô $1$ chiều, và tích của hai đường tròn có bốn tích của các ô này. Đó là một điểm, hai khoảng mở và một hình vuông mở: cấu trúc của mặt xuyến ở trên. @exr:cw-product-cells đếm các ô của những cấu trúc tích khác trên $S^1 \times S^1$.

::: check chk:cw-examples
1. Hãy mô tả một cấu trúc trên đường tròn $S^1$ với ba ô $0$ chiều. Nó cần bao nhiêu ô $1$ chiều, và số đếm đan dấu là bao nhiêu?
2. Trong @ex:cw-sphere-one-cell với $n = 1$, điểm nào của $S^1$ là $h(\frac12)$? Những điểm nào của $D^1$ đi tới cực bắc và tới cực nam?
3. Hãy dán một ô $1$ chiều vào một không gian có hai điểm, với các đầu mút tại hai điểm đó. Bạn nhận được không gian nào? Nếu cả hai đầu mút đi tới cùng một điểm thì sao?
:::
