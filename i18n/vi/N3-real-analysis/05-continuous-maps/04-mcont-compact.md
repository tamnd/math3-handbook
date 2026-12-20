---
title: Ánh xạ liên tục trên các không gian compact
source: content/N3-real-analysis/05-continuous-maps/04-mcont-compact.md
source_hash: "6bb14622"
translator: agent
reviewed_by: ""
---

Trên một khoảng đóng bị chặn, N1 đã chứng minh ba định lý cho các hàm liên tục: định lý giá trị lớn nhất nhỏ nhất, định lý Heine và Cantor, và tính liên tục của ánh xạ ngược của một song ánh liên tục. Mỗi chứng minh lấy một dãy con hội tụ. Chương 4 đã chỉ ra rằng các tập compact chính là các tập mà ở đó điều này dùng được, nên cả ba định lý đều đúng trên các không gian mêtric compact. Mục này chứng minh định lý thứ nhất và thứ ba, và @sec:mcont-uniform chứng minh định lý thứ hai.

::: theorem thm:mcont-compact-image (Ảnh liên tục của các tập compact)
Cho $f \colon X \to Y$ liên tục, và cho $K \subseteq X$ compact. Khi đó $f(K)$ compact.
:::

::: proof
Cho $\mathcal{V}$ là một phủ mở của $f(K)$. Với mỗi $V \in \mathcal{V}$, nghịch ảnh $f^{-1}(V)$ là mở theo @thm:mcont-open-preimage, và các nghịch ảnh này phủ $K$. Vì $K$ compact, hữu hạn trong số chúng, $f^{-1}(V_1), \dots, f^{-1}(V_m)$, phủ $K$. Khi đó $V_1, \dots, V_m$ phủ $f(K)$.
:::

::: lean thm:mcont-compact-image
:::

Một chứng minh bằng dãy cũng ngắn như vậy. Một dãy của $f(K)$ có dạng $f(x_n)$ với $x_n \in K$. Một dãy con $x_{n_k}$ nào đó hội tụ tới một điểm $x \in K$, và khi đó $f(x_{n_k}) \to f(x)$ theo @prop:mcont-sequential.

Định lý cho các tập compact mới. Đường tròn $S$ là ảnh của khoảng compact $[0, 2\pi]$ qua $t \mapsto (\cos t, \sin t)$. Đồ thị của một hàm liên tục $g \colon [a, b] \to \mathbb{R}$ là ảnh của $[a, b]$ qua $t \mapsto (t, g(t))$. Cả hai đều compact, không cần đến định lý Heine và Borel. Một ảnh liên tục của $[0, 1]$ cũng có thể lớn: @exr:mcont-hilbert-curve dựng một ánh xạ liên tục từ $[0, 1]$ lên hình vuông $[0, 1]^2$.

## Giá trị lớn nhất và giá trị nhỏ nhất

::: theorem thm:mcont-extreme-value (Định lý giá trị lớn nhất nhỏ nhất)
Cho $K$ là một không gian mêtric compact khác rỗng và cho $f \colon K \to \mathbb{R}$ liên tục. Khi đó $f$ bị chặn, và có các điểm $p, q \in K$ với
$$ f(p) \le f(x) \le f(q) \quad \text{với mọi } x \in K . $$
:::

::: proof
Theo @thm:mcont-compact-image, tập $f(K)$ là một tập con compact của $\mathbb{R}$. Nó bị chặn và đóng theo @prop:cpt-closed-bounded, và nó khác rỗng. Cận trên đúng $M$ của nó là một giới hạn của các điểm của $f(K)$, nên nó nằm trong $f(K)$ theo @thm:mtop-closed-sequential. Vậy $M = f(q)$ với một $q \in K$ nào đó. Cận dưới đúng được xử lý theo cùng cách.
:::

::: lean thm:mcont-extreme-value
:::

Với $K = [a, b]$, đây là định lý giá trị lớn nhất nhỏ nhất của N1 (@thm:extreme-value). @fig:mcont-extreme-value minh họa nó cho một hàm tuyến tính trên một tập compact của mặt phẳng. Giá trị lớn nhất đạt tại nơi đường mức cuối cùng của hàm gặp tập.

::: figure fig:mcont-extreme-value {fig=n3-mcont-extreme-value width=0.55}
Một tập compact $K$ của mặt phẳng, giới hạn bởi đường cong $r = 1 + 0.25 \cos 3\theta$, và hàm $f(x, y) = x + y$. Các đường nét đứt là các đường mức $x + y = c$. Hai đường nét liền là các đường mức cuối cùng gặp $K$, và chúng tiếp xúc với $K$ tại các điểm mà $f$ lớn nhất và nhỏ nhất.
:::

Định lý cần tính compact. Trên $(0, 1]$, hàm $1/x$ không bị chặn, và trên $(0, 1)$, hàm $x$ bị chặn nhưng không có giá trị lớn nhất. Định lý có nhiều ứng dụng, và đây là ba ứng dụng.

::: corollary cor:mcont-nearest-point (Điểm gần nhất và khoảng cách)
1. Cho $K$ là một tập compact khác rỗng của $X$ và cho $p \in X$. Khi đó một điểm $k \in K$ nào đó có $d(p, k) = d(p, K)$.
2. Một tập compact khác rỗng $K$ có hai điểm $x$ và $y$ với $d(x, y) = \operatorname{diam} K$.
3. Cho $K$ compact và $F$ đóng trong $X$, cả hai khác rỗng, với $K \cap F = \emptyset$. Khi đó có một $r > 0$ với $d(x, y) \ge r$ với mọi $x \in K$ và $y \in F$.
:::

::: proof
1. Hàm $x \mapsto d(p, x)$ liên tục trên $K$ theo @ex:mcont-distance, nên nó có một giá trị nhỏ nhất.
2. Tích $K \times K$ là compact theo @prop:cpt-product-two, và khoảng cách $d \colon K \times K \to \mathbb{R}$ là liên tục theo @exr:mcont-distance-continuous. Vậy nó có một giá trị lớn nhất.
3. Hàm $x \mapsto d(x, F)$ liên tục trên $K$, và nó dương trên đó: $d(x, F) = 0$ sẽ đặt $x$ vào bao đóng của $F$, mà bao đóng đó là $F$. Giá trị nhỏ nhất $r$ của nó trên $K$ là dương, và $d(x, y) \ge d(x, F) \ge r$.
:::

::: lean cor:mcont-nearest-point
:::

Phần 3 không còn đúng với hai tập đóng. Trong $\mathbb{R}^2$, trục $x$ và hypebol $xy = 1$ là đóng và rời nhau, và các điểm $(n, 0)$ và $(n, 1/n)$ cách nhau $1/n$.

## Ánh xạ ngược

Ánh xạ của @ex:mcont-circle-bijection là một song ánh liên tục có ánh xạ ngược không liên tục. Miền xác định $[0, 2\pi)$ của nó không compact, và đây chính là chỗ hỏng.

::: theorem thm:mcont-compact-bijection (Song ánh liên tục từ các không gian compact)
Cho $K$ là một không gian mêtric compact và cho $f \colon K \to Y$ là một song ánh liên tục lên một không gian mêtric $Y$. Khi đó $f$ là một phép đồng phôi.
:::

::: proof
Ta chứng minh rằng $g = f^{-1}$ liên tục bằng (3) của @thm:mcont-open-preimage. Cho $F$ đóng trong $K$. Khi đó $F$ compact theo @prop:cpt-closed-subset, nên $f(F)$ compact theo @thm:mcont-compact-image, và nó đóng trong $Y$ theo @prop:cpt-closed-bounded. Nhưng $f(F)$ là nghịch ảnh $g^{-1}(F)$. Vậy nghịch ảnh của mỗi tập đóng qua $g$ là đóng, và $g$ liên tục.
:::

::: lean thm:mcont-compact-bijection
:::

Chứng minh cho thấy nhiều hơn: một ánh xạ liên tục từ một không gian compact biến các tập đóng thành các tập đóng (@exr:mcont-closed-map). Với $K = [a, b]$, định lý cho một chứng minh thứ hai của @thm:continuous-inverse trên các khoảng đóng. Nó cũng cho thấy rằng phép tham số hóa $t \mapsto (\cos t, \sin t)$ của đường tròn trở thành một phép đồng phôi khi ta dán hai đầu mút của $[0, 2\pi]$ lại với nhau. Câu hỏi tự kiểm tra tiếp theo làm điều này chính xác.

::: check chk:mcont-compact
1. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $f(x, y) = x + y$ trên hình tròn đóng đơn vị, và các điểm mà chúng đạt được.
2. Cho $f \colon [0, 1] \to \mathbb{R}$ liên tục với $f(x) > 0$ với mọi $x$. Chứng minh rằng có một $c > 0$ với $f(x) \ge c$ với mọi $x$. Điều này có đúng trên $(0, 1]$ không?
3. Trên $[0, 2\pi)$, đặt mêtric $d(s, t) = \min(|s - t|, 2\pi - |s - t|)$, với mêtric này các điểm gần $2\pi$ gần $0$. Chứng minh rằng không gian này compact, và $t \mapsto (\cos t, \sin t)$ là một phép đồng phôi từ nó lên $S$.
:::
