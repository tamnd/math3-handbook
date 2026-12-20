---
title: Cực trị toàn cục trên tập compact
source: content/N2-multivariable-calculus/07-extrema/05-ext-compact.md
source_hash: "3e90a3ac"
translator: agent
reviewed_by: ""
---

Một tiêu chuẩn địa phương không thể tìm ra cực trị toàn cục, và cực trị toàn cục không nhất thiết tồn tại: hàm $x^3 - 3x + y^3 - 3y$ của @ex:ext-four-critical không có cực trị toàn cục nào. Trên một tập compact, định lý giá trị lớn nhất nhỏ nhất (@thm:extreme-value-rn) cho mỗi hàm liên tục một giá trị lớn nhất và một giá trị nhỏ nhất. Khi đó quy tắc Fermat cho biết phải tìm chúng ở đâu.

## Phần trong và biên

::: proposition prop:ext-candidates (Nơi các cực trị của một hàm trên tập compact nằm)
Cho $K \subseteq \mathbb{R}^n$ là tập compact khác rỗng, và cho $f \colon K \to \mathbb{R}$ liên tục, và khả vi tại mỗi điểm trong của $K$. Khi đó $f$ đạt một giá trị lớn nhất và một giá trị nhỏ nhất trên $K$. Mỗi điểm tại đó hàm đạt một trong hai giá trị này là một điểm tới hạn của $f$ nằm trong phần trong của $K$, hoặc là một điểm của biên $\partial K$.
:::

::: proof
Các giá trị đó tồn tại theo @thm:extreme-value-rn. Giả sử $f(\mathbf{q})$ là giá trị lớn nhất. Nếu $\mathbf{q}$ là một điểm trong của $K$ (@def:interior), có một quả cầu $B(\mathbf{q}, r) \subseteq K$. Trên quả cầu mở này, $f$ có cực đại địa phương tại $\mathbf{q}$, nên $\nabla f(\mathbf{q}) = \mathbf{0}$ theo @thm:fermat-rn. Nếu $\mathbf{q}$ không phải là điểm trong, mỗi quả cầu quanh $\mathbf{q}$ đều giao với phần bù của $K$, và nó chứa $\mathbf{q}$, một điểm của $K$. Vậy $\mathbf{q} \in \partial K$ (@def:boundary). Lập luận tương tự áp dụng cho giá trị nhỏ nhất.
:::

::: lean prop:ext-candidates
:::

Điều này cho một phương pháp gồm ba bước.

1. Tìm các điểm tới hạn của $f$ trong phần trong của $K$, và các giá trị của $f$ tại đó.
2. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $f$ trên biên $\partial K$. Thường thì bạn có thể tham số hóa biên, và dùng giải tích một biến.
3. So sánh tất cả các giá trị này. Giá trị lớn nhất trong số đó là giá trị lớn nhất của $f$ trên $K$, và giá trị nhỏ nhất trong số đó là giá trị nhỏ nhất.

Bạn không cần phân loại các điểm tới hạn ở bước 1: việc so sánh ở bước 3 làm thay công việc đó.

::: example ex:ext-disc (Một hàm trên hình tròn đóng)
Cho $f(x, y) = x^2 + 2y^2 - x$ trên hình tròn đơn vị đóng $K = \{x^2 + y^2 \le 1\}$.

*Phần trong.* Gradient $(2x - 1, \ 4y)$ chỉ bằng không tại $(\tfrac12, 0)$, điểm này nằm trong hình tròn mở. Tại đó $f = \tfrac14 - \tfrac12 = -\tfrac14$.

*Biên.* Trên đường tròn, $x = \cos\theta$ và $y = \sin\theta$, nên
$$ f = \cos^2\theta + 2\sin^2\theta - \cos\theta = 2 - \cos^2\theta - \cos\theta . $$
Với $c = \cos\theta \in [-1, 1]$, biểu thức này là $p(c) = 2 - c^2 - c$. Đạo hàm $-2c - 1$ của nó bằng không tại $c = -\tfrac12$, tại đó $p = \tfrac94$. Tại hai đầu mút, $p(1) = 0$ và $p(-1) = 2$. Vậy trên đường tròn giá trị lớn nhất là $\tfrac94$, đạt tại hai điểm $(-\tfrac12, \pm\tfrac{\sqrt3}{2})$, và giá trị nhỏ nhất là 0, đạt tại $(1, 0)$.

*So sánh.* Các giá trị là $-\tfrac14$, $\tfrac94$ và $0$. Vậy giá trị nhỏ nhất của $f$ trên $K$ là $-\tfrac14$, đạt tại điểm trong $(\tfrac12, 0)$, và giá trị lớn nhất là $\tfrac94$, đạt tại hai điểm của biên. @fig:ext-compact-extrema cho thấy đồ thị và các đường mức. Tại hai điểm đạt giá trị lớn nhất, đường mức $f = \tfrac94$ tiếp xúc với đường tròn từ phía ngoài.
:::

::: figure fig:ext-compact-extrema {fig=n2-compact-extrema width=0.95}
Hàm $x^2 + 2y^2 - x$ trên hình tròn đơn vị đóng. (a) Đồ thị, co theo chiều cao với tỉ lệ $1/2$, cùng đường cong biên. Giá trị nhỏ nhất $-\tfrac14$ đạt tại một điểm trong, và giá trị lớn nhất $\tfrac94$ đạt tại hai điểm của biên. (b) Các đường mức là các elip bao quanh $(\tfrac12, 0)$. Elip nét đứt $f = \tfrac94$ tiếp xúc với đường tròn tại hai điểm đạt giá trị lớn nhất.
:::

Gradient tại một điểm đạt giá trị lớn nhất không bằng không: tại $(-\tfrac12, \tfrac{\sqrt3}{2})$ nó bằng $(-2, 2\sqrt3)$, hướng ra ngoài hình tròn, dọc theo bán kính. Hàm số sẽ còn tăng nữa ở bên ngoài, nhưng hình tròn chặn nó lại. Chương 9 biến nhận xét này thành phương pháp nhân tử Lagrange.

## Hàm bức

Trên một tập không bị chặn, có thể không có giá trị nhỏ nhất: $e^x$ không có giá trị nhỏ nhất trên $\mathbb{R}$. Một điều kiện tăng trưởng tại vô cùng khôi phục lại nó.

::: definition def:coercive (Hàm bức)
Một hàm $f \colon \mathbb{R}^n \to \mathbb{R}$ là **bức** khi $f(\mathbf{x}) \to \infty$ khi $\lVert \mathbf{x} \rVert \to \infty$. Nghĩa là, với mỗi $M$ có một $R$ sao cho $f(\mathbf{x}) > M$ với mọi $\mathbf{x}$ thỏa mãn $\lVert \mathbf{x} \rVert > R$.
:::

::: proposition prop:ext-coercive-min (Một hàm bức có giá trị nhỏ nhất)
Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ liên tục và bức. Khi đó $f$ có cực tiểu toàn cục. Nếu $f$ khả vi, mỗi điểm đạt cực tiểu là một điểm tới hạn.
:::

::: proof
Lấy một điểm $\mathbf{p}$ bất kỳ, và đặt $M = f(\mathbf{p})$. Chọn $R$ sao cho $f(\mathbf{x}) > M$ với $\lVert \mathbf{x} \rVert > R$. Khi đó $\lVert \mathbf{p} \rVert \le R$. Quả cầu đóng $\overline{B}(\mathbf{0}, R)$ là compact, nên $f$ đạt một giá trị nhỏ nhất trên đó tại một điểm $\mathbf{q}$ nào đó (@thm:extreme-value-rn). Khi đó $f(\mathbf{q}) \le f(\mathbf{p}) = M$, và bên ngoài quả cầu $f > M \ge f(\mathbf{q})$. Vậy $f(\mathbf{q})$ là giá trị nhỏ nhất của $f$ trên $\mathbb{R}^n$. Một cực tiểu toàn cục là một cực tiểu địa phương trên tập mở $\mathbb{R}^n$, nên nó là một điểm tới hạn theo @thm:fermat-rn.
:::

Vậy với một hàm khả vi bức, cực tiểu toàn cục là điểm tới hạn có giá trị nhỏ nhất. Bạn tìm mọi điểm tới hạn và so sánh các giá trị của chúng, không cần kiểm tra biên nào.

::: example ex:ext-coercive (Một hàm bức có hai cực tiểu)
Cho $f(x, y) = x^4 + y^4 - 4xy$. Đặt $r = \lVert (x, y) \rVert$. Vì $(a + b)^2 \le 2(a^2 + b^2)$, ta được $r^4 = (x^2 + y^2)^2 \le 2(x^4 + y^4)$. Ngoài ra $|4xy| \le 2(x^2 + y^2) = 2r^2$. Vậy $f \ge \tfrac12 r^4 - 2r^2$, biểu thức này dần tới $\infty$, và $f$ là bức.

Các điểm tới hạn là nghiệm của $4x^3 - 4y = 0$ và $4y^3 - 4x = 0$. Vậy $y = x^3$ và $x = y^3 = x^9$, cho $x = 0$ hoặc $x^8 = 1$, tức là $x \in \{0, 1, -1\}$. Các điểm tới hạn là $(0, 0)$, $(1, 1)$ và $(-1, -1)$, với các giá trị $0$, $-2$ và $-2$. Theo @prop:ext-coercive-min, cực tiểu toàn cục là $-2$, đạt tại $(1, 1)$ và tại $(-1, -1)$. Tại gốc tọa độ, ma trận Hesse là $\begin{bmatrix} 0 & -4 \\ -4 & 0 \end{bmatrix}$, với $D = -16 < 0$, nên gốc tọa độ là một điểm yên ngựa nằm giữa hai cực tiểu.
:::

Cùng ý tưởng này dùng được trên một tập mở khi $f$ tăng lên gần biên của tập đó.

::: example ex:ext-box-global (Lại chiếc hộp)
Diện tích bề mặt $S(x, y) = xy + 64/x + 64/y$ của @ex:ext-box xác định trên góc phần tư mở $x, y > 0$. Cho $K = [1, 48]^2$. Bên ngoài $K$, $S > 48$. Thật vậy, nếu $x < 1$ thì $64/x > 64$, và điều tương tự đúng với $y$. Nếu $x, y \ge 1$ và $x > 48$, thì $xy > 48$, và điều tương tự đúng với $y$. Trên biên của $K$, nơi $x$ hoặc $y$ bằng 1 hoặc 48, các ước lượng tương tự cũng cho $S > 48$. Hình vuông $K$ là compact, nên $S$ đạt một giá trị nhỏ nhất trên $K$, và giá trị này không lớn hơn $S(4, 4) = 48$. Vậy giá trị nhỏ nhất không nằm trên $\partial K$, và theo @prop:ext-candidates nó đạt tại một điểm tới hạn. Điểm tới hạn duy nhất là $(4, 4)$. Vậy $S(4, 4) = 48$ là giá trị nhỏ nhất trên $K$, và vì $S > 48$ bên ngoài $K$, đó là cực tiểu toàn cục.
:::

::: check chk:ext-compact
1. Tìm giá trị lớn nhất và giá trị nhỏ nhất của $f(x, y) = x + y$ trên hình tròn đơn vị đóng.
2. Hàm $f(x, y) = x^2 - y^2$ có bức không? Hàm $x^2 + y^2 - 10x$ thì sao?
:::
