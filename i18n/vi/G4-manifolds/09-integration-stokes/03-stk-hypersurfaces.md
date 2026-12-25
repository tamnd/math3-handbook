---
title: Các siêu mặt định hướng được
source: content/G4-manifolds/09-integration-stokes/03-stk-hypersurfaces.md
source_hash: "cbe748e0"
translator: agent
reviewed_by: ""
---

Mặt cầu và mặt xuyến trong $\mathbb{R}^3$ có một pháp tuyến đơn vị hướng ra ngoài, và mỗi mặt đóng mà ta có thể dựng trong không gian dường như đều có một pháp tuyến như vậy. Dải Möbius của N2 không có pháp tuyến liên tục, nhưng nó có một cạnh. Mục này chứng minh rằng mỗi siêu mặt compact không biên của $\mathbb{R}^n$ là định hướng được, và rằng nó cắt $\mathbb{R}^n$ thành một phía trong và một phía ngoài. Công cụ là phép đếm modulo $2$ của Chương 4.

## Các trường pháp tuyến

Một siêu mặt của $\mathbb{R}^n$ là một đa tạp con nhúng $M$ có số chiều $n - 1$ (@def:sie-embedded-submanifold). Tại mỗi $p \in M$, đường pháp tuyến $(T_pM)^\perp$ có hai vectơ đơn vị. Một vectơ đơn vị $\nu$ vuông góc với $T_pM$ định hướng $T_pM$: một cơ sở $(v_1, \dots, v_{n-1})$ là dương nếu $(\nu, v_1, \dots, v_{n-1})$ là một cơ sở dương của $\mathbb{R}^n$. Hai pháp tuyến đơn vị cho hai định hướng của $T_pM$.

::: proposition prop:stk-level-set-orientable (Trường pháp tuyến và tập mức) {lean="none: thư viện này có định hướng và dạng thể tích, nhưng không có kết quả này"}
1. Một siêu mặt $M \subseteq \mathbb{R}^n$ có một trường pháp tuyến đơn vị liên tục $N$ thì định hướng được, và $\mu = (i_N \, dx^1 \wedge \dots \wedge dx^n)|_M$ là một dạng thể tích dương nếu $N$ trơn.
2. Nếu $c$ là một giá trị chính quy của một hàm trơn $f \colon U \to \mathbb{R}$ trên một tập mở $U \subseteq \mathbb{R}^n$, thì tập mức $f^{-1}(c)$ định hướng được, với pháp tuyến $N = \nabla f / |\nabla f|$.
:::

::: proof
1. Gần mỗi điểm, một bản đồ lát cắt (@thm:sie-slice-chart) cho một bản đồ của $M$ có miền xác định liên thông. Trên miền đó, $\det(N, \partial_1, \dots, \partial_{n-1})$ liên tục và không bao giờ bằng $0$, nên nó có một dấu duy nhất, và bản đồ là dương hoặc âm. Vậy định hướng theo từng điểm do $N$ cho là liên tục. Dạng $\mu$ nhận giá trị $\det(N, v_1, \dots, v_{n-1})$ trên một cơ sở của $T_pM$, và giá trị này dương trên các cơ sở dương.
2. Tập mức là một siêu mặt (@thm:sie-regular-level-set) với các không gian tiếp xúc $\ker df_p = (\nabla f(p))^\perp$. Vậy $N$ là một trường pháp tuyến đơn vị trơn, và phần 1 áp dụng được.
:::

Mặt cầu $S^{n-1} = f^{-1}(1)$ với $f(x) = |x|^2$ nhận $N(p) = p$, định hướng hướng ra ngoài. Mặt xuyến tròn xoay là tập mức $(\sqrt{x^2 + y^2} - R)^2 + z^2 = r^2$, một tập mức chính quy khi $0 < r < R$ trên tập mở nằm ngoài trục $z$, nên nó định hướng được.

## Phép đếm modulo 2

Với một siêu mặt compact $M \subseteq \mathbb{R}^n$, $n \ge 2$, và một điểm $x \notin M$, đặt
$$ u_x \colon M \to S^{n-1}, \qquad u_x(q) = \frac{q - x}{|q - x|} , \qquad W(x) = \deg_2 u_x \in \{0, 1\} . $$ {#eq:stk-winding}
Giá trị $W(x)$ là bậc modulo $2$ của @def:pou-mod2-degree, xác định được vì $M$ compact và $S^{n-1}$ liên thông, cùng số chiều. Một điểm $q$ nằm trong $u_x^{-1}(y)$ khi nó nằm trên tia xuất phát từ $x$ theo hướng $y$. Ánh xạ $du_x$ là toàn ánh tại $q$ khi và chỉ khi $y \notin T_qM$, tức là khi tia cắt hoành $M$ tại $q$. Vậy với một giá trị chính quy $y$, $W(x)$ là tính chẵn lẻ của số điểm mà tia từ $x$ theo hướng $y$ gặp $M$. @fig:stk-hypersurface vẽ một tia cắt một mặt ba lần.

::: figure fig:stk-hypersurface {fig=g4-stk-hypersurface width=1.0}
Phép đếm modulo $2$. (a) Một mặt compact trong $\mathbb{R}^3$, có hình hạt đậu, với một điểm $x$ ở bên trong và một tia từ $x$ cắt mặt ba lần, nên $W(x) = 1$. (b) Một lát cắt phẳng: một tia từ một điểm bên ngoài cắt đường cong hai lần, và một tia từ một điểm bên trong cắt nó một lần hoặc ba lần.
:::

::: lemma lem:stk-crossing (Phép đếm thay đổi khi đi qua $M$) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $M \subseteq \mathbb{R}^n$ là một siêu mặt compact, $n \ge 2$.

1. $W$ là hằng số trên mỗi thành phần liên thông của $\mathbb{R}^n \setminus M$, và $W(x) = 0$ khi $|x|$ lớn.
2. Có $s_0 > 0$ sao cho, với mỗi $p \in M$, mỗi pháp tuyến đơn vị $\nu$ tại $p$ và $0 < |t| \le s_0$, điểm $p + t\nu$ không nằm trên $M$.
3. Với mỗi $p \in M$ và mỗi pháp tuyến đơn vị $\nu$ tại $p$, ta có $W(p + s\nu) \ne W(p - s\nu)$ với $0 < s \le s_0$.
:::

::: proof
1. Nếu $x$ và $x'$ nằm trong một quả cầu không gặp $M$, thì $H(q, t) = u_{(1 - t)x + tx'}(q)$ là một đồng luân trơn từ $u_x$ tới $u_{x'}$, nên $W(x) = W(x')$ theo @thm:pou-mod2-degree. Vậy $W$ hằng số địa phương, và do đó hằng số trên các thành phần liên thông. Nếu $M$ nằm trong quả cầu bán kính $R$ và $|x| > R$, thì $u_x$ không nhận giá trị $x/|x|$, vì tia từ $x$ theo hướng này nằm ngoài quả cầu. Giá trị này là chính quy và không có nghịch ảnh, nên $W(x) = 0$.

Gần một điểm $p \in M$, ta quay và tịnh tiến để $p = 0$ và $T_pM = \mathbb{R}^{n-1} \times \{0\}$. Theo @thm:sie-slice-chart và [[implicit-function|định lý hàm ẩn]] (@thm:implicit-function), có $\delta > 0$ sao cho, trong hình trụ $C = \{|x'| < \delta, |x_n| < \delta\}$, $M$ là đồ thị của một hàm trơn $h$ với $h(0) = 0$, $|h| < \delta/4$ và $|\nabla h| < 1/4$.

2. Giả sử điều ngược lại. Khi đó có các điểm $q_k \ne q_k'$ của $M$ với $q_k' - q_k = t_k \nu_k$, trong đó $\nu_k$ là một pháp tuyến đơn vị tại $q_k$ và $t_k \to 0$. Nhờ tính compact, ta có thể giả sử $q_k \to p$ và $\nu_k \to \nu$, một pháp tuyến đơn vị tại $p$. Trong hình trụ tại $p$, một dây cung nối hai điểm của đồ thị có $|\Delta x_n| \le |\Delta x'|/4$, nên hướng của nó tránh xa $\pm\nu = \pm e_n$. Điều này mâu thuẫn với $(q_k' - q_k)/|t_k| = \pm\nu_k \to \pm\nu$.

3. Lấy hình trụ tại $p$ với $\nu = e_n$, và $x_\pm = \pm(\delta/2) e_n$. Theo @thm:pou-sard, có một giá trị chính quy $y$ của $u_{x_+}$ với $|y - e_n| < 1/8$. Đặt $x_-' = x_+ - \delta y$ và $\sigma(t) = x_-' + ty$ với $0 \le t \le \delta$. Ký hiệu $\sigma_{x'}(t)$ và $y'$ là $n - 1$ tọa độ đầu của $\sigma(t)$ và $y$. Hàm $g(t) = \sigma_n(t) - h(\sigma_{x'}(t))$ có $g(0) < 0 < g(\delta)$ và $g' = y_n - \nabla h \cdot y' > 0$. Vậy $\sigma$ gặp $M$ tại đúng một điểm $q$, và cắt hoành tại đó. Tia từ $x_-'$ theo hướng $y$ là đoạn thẳng này nối tiếp bởi tia từ $x_+$. Vậy $u_{x_-'}^{-1}(y) = u_{x_+}^{-1}(y) \cup \{q\}$, $y$ là một giá trị chính quy của $u_{x_-'}$, và $W(x_-') \ne W(x_+)$. Các đoạn thẳng từ $x_+$ tới $s e_n$ và từ $x_-'$ qua $x_-$ tới $-s e_n$ nằm phía trên và phía dưới đồ thị trong $C$, với $s \le \min(s_0, \delta/2)$. Vậy $W(se_n) \ne W(-se_n)$ theo phần 1, và các điểm $p \pm s\nu$ với $s \le s_0$ lớn hơn được nối với các điểm này bằng các đoạn thẳng không gặp $M$, theo phần 2.
:::

## Các siêu mặt compact là định hướng được

::: theorem thm:stk-compact-hypersurface (Các siêu mặt compact là định hướng được) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Mỗi siêu mặt compact không biên $M$ của $\mathbb{R}^n$ là định hướng được.
:::

::: proof
Chỉ cần định hướng từng thành phần liên thông, nên cho $M$ liên thông và giả sử nó không định hướng được. Cố định $p \in M$ và một pháp tuyến đơn vị $\nu_0$ tại $p$. Dọc theo một đường đi $c \colon [0, 1] \to M$ xuất phát từ $p$, một pháp tuyến đơn vị có thể được thác triển theo đúng một cách. Chia $[0, 1]$ thành các đoạn ngắn có ảnh nằm trong các tập liên thông có một trường pháp tuyến đơn vị liên tục. Trên mỗi đoạn, chọn trường trùng với trường của đoạn trước tại đầu mút chung. Nếu pháp tuyến thác triển tại $c(1)$ không phụ thuộc vào đường đi, thì nó sẽ là một trường pháp tuyến đơn vị liên tục trên $M$, và khi đó đa tạp này định hướng được theo @prop:stk-level-set-orientable. Vậy có một vòng $c$ tại $p$ mang $\nu_0$ tới $\nu(1) = -\nu_0$.

Đặt $\sigma(t) = c(t) + s_0 \nu(t)$, với $s_0$ lấy từ @lem:stk-crossing. Đây là một đường đi từ $p + s_0 \nu_0$ tới $p - s_0 \nu_0$, và nó không gặp $M$ theo phần 2 của bổ đề. Vậy $W(p + s_0 \nu_0) = W(p - s_0 \nu_0)$ theo phần 1, mâu thuẫn với phần 3.
:::

Ý tưởng của chứng minh, một đường đi rời siêu mặt ở một phía và quay lại ở phía kia, là của Samelson [@samelson1969]. Samelson chứng minh kết quả cho mỗi siêu mặt là một tập con đóng của $\mathbb{R}^n$; chương này chứng minh trường hợp compact bằng ý tưởng của ông. Chứng minh không dùng tích phân và không dùng tôpô nào ngoài bậc modulo $2$. Vì $\mathbb{R}P^2$ compact và không định hướng được (@prop:stk-projective), nó không phải là một siêu mặt của $\mathbb{R}^3$, như Chương 4 đã báo trước sau định lý nhúng Whitney. Chai Klein, thương của mặt phẳng theo các ánh xạ $(t, v) \mapsto (t + 2\pi, -v)$ và $(t, v) \mapsto (t, v + 2\pi)$, chứa ảnh của dải $|v| < \pi/2$, một dải Möbius mở. Vậy nó không định hướng được, và nó cũng không phải là một siêu mặt của $\mathbb{R}^3$. Dải Möbius mở của N2 là một siêu mặt của $\mathbb{R}^3$, nhưng nó không compact.

## Định lý tách Jordan-Brouwer

Phép đếm $W$ cũng phân biệt phía trong của $M$ với phía ngoài. Đây là **định lý tách Jordan-Brouwer**.

::: theorem thm:stk-jordan-brouwer (Định lý tách Jordan-Brouwer) {lean="none: Mathlib không có định lý tách Jordan-Brouwer"}
Cho $M$ là một siêu mặt compact liên thông không biên của $\mathbb{R}^n$, $n \ge 2$. Khi đó $\mathbb{R}^n \setminus M$ có đúng hai thành phần liên thông: một thành phần bị chặn, phía trong, nơi $W = 1$, và một thành phần không bị chặn, phía ngoài, nơi $W = 0$. Tập $M$ là biên của mỗi thành phần đó.
:::

::: proof
Theo @thm:stk-compact-hypersurface, $M$ có một trường pháp tuyến đơn vị liên tục $N$. Hai tập $M_\pm = \{p \pm tN(p) : p \in M, \ 0 < t \le s_0\}$ liên thông, vì là ảnh của $M \times (0, s_0]$, và chúng không gặp $M$. Vậy mỗi tập nằm trong một thành phần liên thông, và hai thành phần này khác nhau, vì $W$ nhận giá trị khác nhau trên chúng theo @lem:stk-crossing.

Cho $U$ là một thành phần liên thông bất kỳ. Biên của nó nằm trong $M$, và biên này khác rỗng, vì $U \ne \mathbb{R}^n$. Cho $p$ là một điểm biên của $U$. Trong hình trụ $C$ tại $p$ của chứng minh @lem:stk-crossing, các điểm phía trên đồ thị và các điểm phía dưới đồ thị tạo thành hai tập liên thông, chứa các điểm của $M_+$ và của $M_-$. Một trong hai tập gặp $U$, nên $U$ chứa $M_+$ hoặc $M_-$. Vậy có đúng hai thành phần liên thông. Mỗi điểm của $M$ là giới hạn của các điểm của $M_+$ và của $M_-$, nên $M$ là biên của mỗi thành phần. Bên ngoài một quả cầu lớn, $\mathbb{R}^n$ bỏ đi quả cầu là liên thông và $W = 0$, nên nó nằm trong thành phần có $W = 0$, và thành phần này không bị chặn. Thành phần còn lại nằm trong quả cầu.
:::

Jordan phát biểu và chứng minh trường hợp $n = 2$ năm 1887 [@jordan1887], và Brouwer chứng minh nó cho các mặt cầu tôpô trong $\mathbb{R}^n$ năm 1911 [@brouwer1911c]. Với các siêu mặt trơn, chứng minh ở trên là đủ. Giá trị $W(x)$ là tính chẵn lẻ của một số giao điểm, như trong phép thử của một chương trình máy tính quyết định một điểm có nằm trong một đa giác đóng hay không.

::: check chk:stk-hypersurfaces
1. Tìm một trường pháp tuyến đơn vị của hyperboloid $x^2 + y^2 - z^2 = 1$.
2. Cho $M$ là đường tròn đơn vị trong $\mathbb{R}^2$ và $x = (0.5, 0)$. Đếm số điểm mà tia từ $x$ theo hướng $(0, 1)$ gặp $M$, và tìm $W(x)$.
3. Vì sao chứng minh của @thm:stk-compact-hypersurface không áp dụng được cho dải Möbius đóng trong $\mathbb{R}^3$?
:::
