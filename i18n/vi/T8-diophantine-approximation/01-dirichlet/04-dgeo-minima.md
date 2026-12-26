---
title: "Các cực tiểu liên tiếp"
source: content/T8-diophantine-approximation/01-dirichlet/04-dgeo-minima.md
source_hash: "dc955459"
translator: agent
reviewed_by: ""
---

Định lý Minkowski tìm ra một vectơ ngắn của một [[euclidean-lattice|dàn]]. Bây giờ ta muốn $n$ vectơ ngắn độc lập. Hãy phóng to một vật lồi cho đến khi nó chứa một vectơ của dàn, rồi hai vectơ độc lập, và cứ thế. Các cỡ mà tại đó điều này xảy ra là các cực tiểu liên tiếp (successive minima).

## Chuẩn của một vật lồi

Cho $K$ là một vật lồi trong $\mathbb{R}^n$. Với $x \in \mathbb{R}^n$, đặt $|x|_K = \min\{ t \geq 0 : x \in tK \}$. Với hình lập phương $|x_i| \leq 1$, đây là $|x|_\infty$, và với hình cầu đơn vị, đây là $|x|_2$.

::: proposition prop:dgeo-gauge (Chuẩn của một vật lồi) {lean="none: Mathlib has the gauge of a convex set, but not this statement"}
Giá trị nhỏ nhất này tồn tại, và với $t \geq 0$, ta có $x \in tK$ khi và chỉ khi $|x|_K \leq t$. Hàm $x \mapsto |x|_K$ là một chuẩn trên $\mathbb{R}^n$, và có $0 < r \leq R$ sao cho $\frac1R|x|_2 \leq |x|_K \leq \frac1r|x|_2$ với mọi $x$.
:::

::: proof
Giả sử $K$ chứa hình cầu bán kính $r > 0$ với tâm $y$. Do tính đối xứng và tính lồi, nó chứa các hình cầu bán kính $r$ với tâm $-y$ và với tâm $0$. Vì $K$ bị chặn, nó nằm trong một hình cầu có bán kính $R$ nào đó với tâm $0$. Điều này cho hai cận. Vì $0 \in K$ và $K$ lồi, ta có $tK \subseteq t'K$ với $t \leq t'$. Cho $x \neq 0$. Các số $t$ với $x/t \in K$ ít nhất là $|x|_2/R$, và chúng tạo thành một tập đóng. Vậy giá trị nhỏ nhất tồn tại, và mọi $t$ lớn hơn cũng thuộc tập này.

Tính đối xứng cho $|sx|_K = |s|\,|x|_K$. Nếu $x \in sK$ và $y \in tK$, thì $x + y \in (s + t)K$ do tính lồi. Đây là bất đẳng thức tam giác.
:::

## Các cực tiểu

::: definition def:dgeo-successive-minima (Các cực tiểu liên tiếp) {lean="none: Mathlib has no successive minima of a lattice"}
Cho $K$ là một vật lồi và $\Lambda$ là một dàn trong $\mathbb{R}^n$. Với $i = 1, \dots, n$, cho $\lambda_i(K, \Lambda)$ là số $t > 0$ nhỏ nhất sao cho $tK$ chứa $i$ vectơ độc lập tuyến tính của $\Lambda$. Các số $\lambda_1(K, \Lambda) \leq \dots \leq \lambda_n(K, \Lambda)$ là **các cực tiểu liên tiếp** của $K$ đối với $\Lambda$.
:::

Khi vật lồi và dàn đã cố định, ta viết $\lambda_i$. Số mũ $\lambda(\alpha)$ thì không có chỉ số.

::: proposition prop:dgeo-minima-attained (Các vectơ đạt các cực tiểu) {lean="none: Mathlib has no successive minima of a lattice"}
Các cực tiểu tồn tại, và có các vectơ độc lập tuyến tính $v_1, \dots, v_n \in \Lambda$ sao cho $|v_i|_K = \lambda_i$ với mọi $i$. Có thể chọn chúng sao cho mọi $x \in \Lambda$ có $|x|_K < \lambda_i$ là một tổ hợp tuyến tính của $v_1, \dots, v_{i-1}$.
:::

::: proof
Mỗi $tK$ bị chặn, nên nó chứa hữu hạn điểm của $\Lambda$. Lần lượt chọn $v_1, v_2, \dots$ như sau: $v_i$ là một vectơ của $\Lambda$ nằm ngoài không gian $U_{i-1}$ sinh bởi $v_1, \dots, v_{i-1}$ và có chuẩn $|v_i|_K$ nhỏ nhất có thể. Một vectơ như vậy tồn tại với $i \leq n$, vì $\Lambda$ sinh ra $\mathbb{R}^n$. Vì $v_{i+1}$ cũng nằm ngoài $U_{i-1}$, ta có $|v_i|_K \leq |v_{i+1}|_K$. Vậy vật $tK$ với $t = |v_i|_K$ chứa $i$ vectơ độc lập. Với $t < |v_i|_K$, mọi vectơ của $\Lambda$ trong $tK$ đều nằm trong $U_{i-1}$ theo cách chọn $v_i$, nên không có $i$ vectơ nào trong số đó là độc lập. Điều này chứng minh $\lambda_i = |v_i|_K$ và khẳng định cuối.
:::

::: example ex:dgeo-minima-plane (Hai cực tiểu trong mặt phẳng)
Cho $\Lambda = \mathbb{Z}(2, -1) + \mathbb{Z}(3, 1)$, với đối thể tích $5$, và cho $K$ là hình elip $\frac{x^2}4 + y^2 \leq 1$. Vậy $|(x, y)|_K^2 = \frac{x^2}4 + y^2$. Các giá trị nhỏ nhất của nó tại các điểm khác không của $\Lambda$ là $2$ tại $\pm(2, -1)$ và $3.25$ tại $\pm(3, 1)$. Vậy $\lambda_1 = \sqrt2 = 1.41\ldots$ và $\lambda_2 = \sqrt{3.25} = 1.80\ldots$.
:::

@fig:dgeo-minima vẽ hai hình elip. Ở đây hai vectơ là một cơ sở của $\Lambda$, và điều này đúng với mỗi dàn và mỗi hình elip trong mặt phẳng (@exr:dgeo-plane-basis). Nó không còn đúng khi số chiều từ $4$ trở lên (@exr:dgeo-four).

::: figure fig:dgeo-minima {fig=t8-dgeo-minima width=0.8}
Dàn và hình elip $K$ của @ex:dgeo-minima-plane. Hình elip $\lambda_1K$ gặp một cặp điểm dàn, và $\lambda_2K$ gặp một cặp thứ hai theo một hướng mới.
:::

::: example ex:dgeo-not-a-basis (Các vectơ đạt cực tiểu không là cơ sở)
Cho $\Lambda = \mathbb{Z}^5 + \mathbb{Z}h$ với $h = (\frac12, \dots, \frac12)$, và cho $K$ là hình cầu đơn vị. Một vectơ trong $\mathbb{Z}^5 + h$ có năm tọa độ với giá trị tuyệt đối ít nhất là $\frac12$, nên độ dài của nó ít nhất là $\frac{\sqrt5}2 > 1$. Vậy cả năm cực tiểu đều là $1$, và chỉ các vectơ $\pm e_i$ đạt chúng. Các vectơ này sinh ra $\mathbb{Z}^5$, một nhóm con có chỉ số $2$. Không có cơ sở nào của $\Lambda$ đạt các cực tiểu.
:::

## Các cực tiểu thay đổi thế nào

::: proposition prop:dgeo-minima-rules (Các quy tắc cho các cực tiểu) {lean="none: Mathlib has no successive minima of a lattice"}
Cho $K$ và $K'$ là các vật lồi và $\Lambda$ là một dàn trong $\mathbb{R}^n$.

1. Ta có $\lambda_i(sK, \Lambda) = \lambda_i(K, \Lambda)/s$ với $s > 0$. Nếu $K \subseteq K'$, thì $\lambda_i(K', \Lambda) \leq \lambda_i(K, \Lambda)$.
2. Ta có $\lambda_i(SK, S\Lambda) = \lambda_i(K, \Lambda)$ với mọi ánh xạ tuyến tính khả nghịch $S$ của $\mathbb{R}^n$.
3. Giả sử cùng với mỗi $x$, $K$ cũng chứa mọi $(t_1x_1, \dots, t_nx_n)$ với $0 \leq t_i \leq 1$, như một hộp hoặc một hình cầu. Cho $S$ là ánh xạ nhân một tọa độ với $s \geq 1$. Khi đó $\frac1s\lambda_i(K, \Lambda) \leq \lambda_i(SK, \Lambda) \leq \lambda_i(K, \Lambda)$.
4. Ta có $\lambda_1(K, \Lambda)^n\operatorname{vol} K \leq 2^n\operatorname{covol}(\Lambda)$.
:::

::: proof
1. Điều này suy ra từ $t(sK) = (ts)K$ và $tK \subseteq tK'$.
2. Ánh xạ $S$ đưa các vectơ độc lập của $\Lambda$ trong $tK$ đến các vectơ độc lập của $S\Lambda$ trong $tSK$, và ngược lại.
3. Các ánh xạ $S^{-1}$ và $\frac1sS$ nhân mỗi tọa độ với $1$ hoặc $\frac1s$, nên chúng đưa $K$ vào chính nó. Điều này nói rằng $K \subseteq SK \subseteq sK$. Bây giờ dùng quy tắc 1.
4. Với $0 < t < \lambda_1$, vật $tK$ không chứa điểm nào của $\Lambda$ ngoài $0$. Theo định lý Minkowski cho các vật compact (T2, @cor:geon-compact), ta có $t^n\operatorname{vol} K < 2^n\operatorname{covol}(\Lambda)$. Cho $t \to \lambda_1$.
:::

Các hệ của @sec:dgeo-systems cũng thuộc khung này. Với một ma trận thực $A$ cỡ $n \times m$, đặt
$$ \Lambda_A = \{ (q, Aq - p) : q \in \mathbb{Z}^m, \ p \in \mathbb{Z}^n \} \subset \mathbb{R}^{m+n} . $$ {#eq:dgeo-lattice-of-system}
Đây là một dàn có đối thể tích $1$. Hộp $|x|_\infty \leq Q$, $|y|_\infty \leq Q^{-m/n}$ trong $\mathbb{R}^m \times \mathbb{R}^n$ có thể tích $2^{m+n}$. Vậy quy tắc 4 cho $\lambda_1 \leq 1$, và đó là @thm:dgeo-dirichlet với hai bất đẳng thức không ngặt.

::: check chk:dgeo-minima
1. Tìm $\lambda_1$ và $\lambda_2$ của hình vuông $|x|_\infty \leq 1$ đối với $\mathbb{Z}(3, 0) + \mathbb{Z}(1, 1)$.
2. Có thể xảy ra $\lambda_1 = \lambda_2$ với một dàn trong mặt phẳng và đĩa đơn vị không? Cho một ví dụ không phải là dàn vuông.
3. Trong @ex:dgeo-not-a-basis, thay $5$ bằng $3$. Tìm ba cực tiểu.
:::
