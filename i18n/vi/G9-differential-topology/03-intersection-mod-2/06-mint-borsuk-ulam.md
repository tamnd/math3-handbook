---
title: "Các ánh xạ lẻ"
source: content/G9-differential-topology/03-intersection-mod-2/06-mint-borsuk-ulam.md
source_hash: "2497d57b"
translator: agent
reviewed_by: ""
---

Một ánh xạ $f$ giữa các mặt cầu là lẻ nếu $f(-\mathbf{x}) = -f(\mathbf{x})$. Có thể biến dạng một ánh xạ lẻ $S^n \to S^n$ thành một ánh xạ hằng không? Bậc của nó luôn là số lẻ, nên câu trả lời là không. Sự kiện này là định lý Borsuk-Ulam [@borsuk1933], và nó chia đôi $n$ tập cùng một lúc.

## Bậc của một ánh xạ lẻ

::: lemma lem:mint-odd-smooth (Có thể làm trơn các ánh xạ lẻ) {lean="none: một bước trong chứng minh của định lý về bậc của các ánh xạ lẻ"}
Mọi ánh xạ lẻ liên tục $f \colon S^m \to S^k$ đều đồng luân với một ánh xạ lẻ trơn.
:::

::: proof
Theo @lem:trnv-euclidean, có một ánh xạ trơn $g_0 \colon S^m \to \mathbb{R}^{k+1}$ với $|g_0 - f| < 1$. Đặt $g_1(\mathbf{x}) = \frac12 (g_0(\mathbf{x}) - g_0(-\mathbf{x}))$. Ánh xạ này trơn và lẻ. Vì $f$ lẻ, ta có $|g_1 - f| < 1$, nên đoạn thẳng từ $f(\mathbf{x})$ đến $g_1(\mathbf{x})$ không chứa $\mathbf{0}$. Chia mỗi điểm của các đoạn này cho độ dài của nó. Ta được một đồng luân từ $f$ đến $g_1/|g_1|$.
:::

::: theorem thm:mint-odd-map (Các ánh xạ lẻ có bậc 1) {lean="none: Mathlib không có bậc của ánh xạ trơn"}
Cho $n \geq 1$ và cho $f \colon S^n \to S^n$ là một ánh xạ liên tục và lẻ. Khi đó $\deg_2 f = 1$.
:::

Chứng minh chỉ đếm trên một nửa mặt cầu và so sánh với biên của nó, tức là một mặt cầu có số chiều ít hơn một.

::: proof
Theo @lem:mint-odd-smooth, ta có thể giả sử $f$ trơn. Đặt $H = \{\mathbf{x} \in S^n : x_0 \geq 0\}$, với biên $E = \{x_0 = 0\} \cong S^{n-1}$. Ảnh $f(E)$ có độ đo không. Vậy theo định lý Sard, có một giá trị chính quy $\mathbf{a}$ của $f$ với $\mathbf{a} \notin f(E)$. Vì $f$ lẻ, $-\mathbf{a}$ cũng là một giá trị chính quy, và $-\mathbf{a} \notin f(E)$.

Nếu $f(\mathbf{x}) = \mathbf{a}$ với $\mathbf{x} \notin H$ thì $-\mathbf{x} \in H$ và $f(-\mathbf{x}) = -\mathbf{a}$. Do đó
$$ \# f^{-1}(\mathbf{a}) = \# \{\mathbf{x} \in H : f(\mathbf{x}) = \mathbf{a} \text{ hoặc } f(\mathbf{x}) = -\mathbf{a}\} . $$ {#eq:mint-half-count}
Cho $\varphi \colon H \to \mathbf{a}^\perp \cong \mathbb{R}^n$ là ánh xạ $\varphi(\mathbf{x}) = f(\mathbf{x}) - (f(\mathbf{x}) \cdot \mathbf{a})\mathbf{a}$. Các không điểm của nó là các điểm trong @eq:mint-half-count, và không điểm nào trong số đó nằm trên $E$. Không gian tiếp xúc của $S^n$ tại $\pm\mathbf{a}$ là $\mathbf{a}^\perp$, nên $d\varphi$ là $df$ tại các điểm đó, và $\mathbf{0}$ là một giá trị chính quy của $\varphi$. Ta chứng minh bằng quy nạp theo $n$ rằng số các không điểm là số lẻ.

*$n = 1$.* Nửa đường tròn $H$ là một đoạn, và $\varphi$ là một hàm thực trên đó. Tại hai đầu, nó có các giá trị đối nhau và khác $0$, vì $\varphi$ lẻ trên $E$. Tại mỗi không điểm, nó đổi dấu, vì đạo hàm khác $0$. Vậy số các không điểm là số lẻ.

*$n \geq 2$.* Theo phần 3 của @prop:mint-winding, số các không điểm đồng dư với $W_2(\varphi|_E, \mathbf{0})$. Đây là bậc của $\varphi/|\varphi| \colon E \to S^{n-1}$, một ánh xạ lẻ giữa các mặt cầu có số chiều $n - 1$. Theo giả thiết quy nạp, bậc này là $1$.
:::

::: example ex:mint-odd-cube (Lũy thừa bậc ba trên đường tròn)
Cho $f(z) = z^3$ trên $S^1$ và $\mathbf{a} = i$, và cho $H$ là nửa trên. Đó là $\{x_0 \geq 0\}$ nếu $x_0$ là phần ảo. Trên $H$, các giá trị $\pm i$ xuất hiện tại các góc $30^\circ$, $90^\circ$ và $150^\circ$, lần lượt với $f = i, -i, i$. Điểm tại $90^\circ$ đại diện cho điểm xuyên tâm đối của nó tại $270^\circ$. Vậy $f^{-1}(i)$ gồm các điểm tại $30^\circ$, $150^\circ$ và $270^\circ$. @fig:mint-odd-map cho thấy điều này, cùng với hàm $\varphi$, là phần thực của $z^3$, tức là $\cos 3\theta$. Hàm này đi từ $1$ đến $-1$ với ba không điểm.
:::

::: figure fig:mint-odd-map {fig=g9-mint-odd-map width=0.9}
(a) Ba điểm của nửa trên đường tròn mà tại đó $z^3 = \pm i$. Điểm rỗng là điểm xuyên tâm đối của điểm tại $90^\circ$, và ở đó $z^3 = i$. (b) Hàm $\varphi(\theta) = \cos 3\theta$ trên nửa đường tròn. Các giá trị của nó ở hai đầu đối nhau, nên số các không điểm đơn của nó là số lẻ.
:::

## Các không điểm chung

::: corollary cor:mint-common-zero (Định lý Borsuk-Ulam) {lean="none: Mathlib không có định lý Borsuk-Ulam"}
Cho $n \geq 1$.

1. Không có ánh xạ lẻ liên tục nào $S^n \to S^{n-1}$.
2. Mọi bộ $n$ hàm lẻ liên tục $S^n \to \mathbb{R}$ đều có một không điểm chung.
3. Với mỗi ánh xạ liên tục $f \colon S^n \to \mathbb{R}^n$, có một $\mathbf{x}$ với $f(\mathbf{x}) = f(-\mathbf{x})$.
:::

::: proof
1. Hợp thành một ánh xạ như vậy với phép bao hàm của $S^{n-1}$ làm xích đạo của $S^n$. Kết quả là một ánh xạ lẻ $S^n \to S^n$ không phải là toàn ánh, nên bậc của nó là $0$, mâu thuẫn với @thm:mint-odd-map.
2. Nếu $f = (f_1, \dots, f_n)$ không có không điểm thì $f/|f|$ sẽ là một ánh xạ như trong phần 1.
3. Áp dụng phần 2 cho các thành phần của $f(\mathbf{x}) - f(-\mathbf{x})$.
:::

G5 chứng minh phần 3 bằng vành đối đồng điều của $\mathbb{R}P^n$ (@thm:cup-borsuk-ulam). Ở đây chỉ cần hai định lý về tính chẵn lẻ là đủ.

::: corollary cor:mint-ham-sandwich (Một siêu phẳng chia đôi $n$ tập) {lean="none: Mathlib không có định lý Borsuk-Ulam"}
Cho $A_1, \dots, A_n \subset \mathbb{R}^n$ là các tập bị chặn và đo được, với $n \geq 1$. Khi đó có một siêu phẳng sao cho với mỗi $i$, mỗi phía của siêu phẳng chứa một nửa thể tích của $A_i$.
:::

::: proof
Với $\mathbf{x} = (x_0, \mathbf{x}') \in S^n$, trong đó $\mathbf{x}' \in \mathbb{R}^n$, đặt $D_{\mathbf{x}} = \{\mathbf{y} \in \mathbb{R}^n : \mathbf{x}' \cdot \mathbf{y} + x_0 > 0\}$, và
$$ f_i(\mathbf{x}) = \operatorname{vol}(A_i \cap D_{\mathbf{x}}) - \operatorname{vol}(A_i \cap D_{-\mathbf{x}}) . $$
Mỗi $f_i$ là hàm lẻ. Nó liên tục tại các điểm có $\mathbf{x}' \neq \mathbf{0}$ theo định lý hội tụ bị trội, vì siêu phẳng $\mathbf{x}' \cdot \mathbf{y} + x_0 = 0$ có thể tích $0$. Ở gần hai điểm có $\mathbf{x}' = \mathbf{0}$, nó là hằng, vì các tập bị chặn và nằm về một phía. Theo @cor:mint-common-zero, có một không điểm chung $\mathbf{x}$. Nếu $\mathbf{x}' \neq \mathbf{0}$, siêu phẳng ứng với $\mathbf{x}$ chia đôi mọi tập. Nếu $\mathbf{x}' = \mathbf{0}$ thì $f_i(\mathbf{x}) = \pm \operatorname{vol}(A_i) = 0$ với mọi $i$, và siêu phẳng nào cũng dùng được.
:::

Với $n = 2$, hệ quả này chia đôi hai tập bị chặn trong mặt phẳng bằng một đường thẳng, và với $n = 3$, nó chia đôi ba vật thể bằng một mặt phẳng. Với ba tập trong mặt phẳng, điều này không còn đúng: ba đĩa có các tâm không thẳng hàng không có đường thẳng nào chia đôi cả ba.

::: check chk:mint-borsuk-ulam
1. Có ánh xạ lẻ $S^2 \to S^2$ nào có bậc $0$ modulo 2 không? Có ánh xạ lẻ $S^1 \to S^2$ nào không?
2. Vào lúc này có hai điểm xuyên tâm đối trên trái đất có cùng nhiệt độ và cùng áp suất không khí. Bạn giả sử những gì?
3. Trong chứng minh của @thm:mint-odd-map với $n = 1$, ta dùng việc $\mathbf{a}$ là một giá trị chính quy ở đâu?
:::
