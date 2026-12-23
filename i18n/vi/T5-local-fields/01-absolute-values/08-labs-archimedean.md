---
title: "Trường đầy đủ với một giá trị tuyệt đối Archimedes"
source: content/T5-local-fields/01-absolute-values/08-labs-archimedean.md
source_hash: "a6fac460"
translator: agent
reviewed_by: ""
---

## Một bất đẳng thức tam giác yếu hơn

Có thể làm yếu bất đẳng thức tam giác đến mức nào? Bổ đề sau trả lời câu hỏi này.

::: lemma lem:labs-factor-two (Hệ số hai) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $K$ là một trường, và cho $x \mapsto \lvert x \rvert$ là một hàm từ $K$ vào các số thực $\geq 0$ sao cho $\lvert x \rvert = 0$ khi và chỉ khi $x = 0$, sao cho $\lvert xy \rvert = \lvert x \rvert \lvert y \rvert$, và
$$ \lvert x + y \rvert \leq 2\max(\lvert x \rvert, \lvert y \rvert) $$ {#eq:labs-factor-two}
với mọi $x, y \in K$. Khi đó $\lvert x + y \rvert \leq \lvert x \rvert + \lvert y \rvert$ với mọi $x, y$. Vậy hàm này là một giá trị tuyệt đối.
:::

::: proof
Ta dùng @eq:labs-factor-two $m$ lần và được $\lvert x_1 + \dots + x_{2^m} \rvert \leq 2^m\max_i \lvert x_i \rvert$. Với $n$ số hạng, ta chọn $m$ sao cho $n \leq 2^m < 2n$ và thêm các số không. Vậy
$$ \lvert x_1 + \dots + x_n \rvert \leq 2n\max_i \lvert x_i \rvert . $$ {#eq:labs-many-terms}
Nói riêng, $\lvert n \cdot 1 \rvert \leq 2n$ với các số nguyên $n \geq 1$. Công thức nhị thức có $n + 1$ số hạng, và giá trị lớn nhất không vượt quá tổng. Vậy
$$ \lvert x + y \rvert^n \leq 2(n + 1)\max_i \Bigl( 2\binom ni \lvert x \rvert^i\lvert y \rvert^{n - i} \Bigr) \leq 4(n + 1)(\lvert x \rvert + \lvert y \rvert)^n . $$
Ta lấy căn bậc $n$ và cho $n \to \infty$.
:::

Ngược lại, mọi giá trị tuyệt đối đều thỏa mãn @eq:labs-factor-two. Vậy một hàm có hai tính chất đầu và có $\lvert x + y \rvert \leq C\max(\lvert x \rvert, \lvert y \rvert)$ với một $C$ nào đó là một lũy thừa của một giá trị tuyệt đối: ta lấy $s > 0$ sao cho $C^s \leq 2$, và khi đó $\lvert x \rvert^s$ là một giá trị tuyệt đối. Với $\lvert z \rvert_\infty^2$ trên $\mathbb{C}$, hằng số tốt nhất là $C = 4$, và $s = \frac12$.

## Định lý thứ hai của Ostrowski

::: theorem thm:labs-archimedean (Định lý Ostrowski về các trường đầy đủ) {lean="none: Mathlib chỉ có định lý Ostrowski cho các trường định chuẩn là đại số trên số thực"}
Cho $K$ là một trường đầy đủ với một giá trị tuyệt đối Archimedes. Khi đó có một đẳng cấu trường $\sigma$ từ $K$ lên $\mathbb{R}$ hoặc lên $\mathbb{C}$ và một số $s$ với $0 < s \leq 1$ sao cho
$$ \lvert x \rvert = \lvert \sigma(x) \rvert_\infty^s \quad \text{với mọi } x \in K . $$ {#eq:labs-archimedean}
:::

Đây là **định lý Ostrowski về các trường đầy đủ**. Phần cốt lõi của chứng minh là Bước 3. Ở đó $\mathbb{R}$ đã nằm trong $K$, và ta chứng tỏ rằng mỗi $\xi \in K$ là một nghiệm của một đa thức thực bậc $2$. Làm thế nào để tìm đa thức này? Trong $\mathbb{C}$, phần tử $\xi$ là nghiệm của $X^2 - (z + \bar z)X + z\bar z$ khi và chỉ khi $z = \xi$ hoặc $z = \bar\xi$. Các đa thức này là thực, nên ta có thể thay một $\xi \in K$ bất kỳ vào chúng, ngay cả khi ta chưa biết $K$ có nằm trong $\mathbb{C}$ hay không. Ta tìm giá trị nhỏ nhất (@fig:labs-archimedean).

::: figure fig:labs-archimedean {fig=t5-labs-archimedean width=0.75}
Hàm $f(z) = \lvert \xi^2 - (z + \bar z)\xi + z\bar z \rvert$ trên mặt phẳng của $z$, với $K = \mathbb{C}$ và $\xi = 1 + i$. Các đường cong là các đường mức $f = \frac14, \frac12, 1, 2, 4, 8$, và đường đậm là $f = 1$. Ở đây $f(z) = \lvert z - \xi \rvert \lvert z - \bar\xi \rvert$, và hai không điểm là $1 + i$ và $1 - i$. Chứng minh cho thấy các không điểm như vậy tồn tại với mọi $K$.
:::

::: proof
*Bước 1: một lũy thừa thích hợp.* Theo @prop:labs-characteristic-p, $\mathbb{Q} \subseteq K$, và $\lvert x \rvert = \lvert x \rvert_\infty^s$ trên $\mathbb{Q}$ với $0 < s \leq 1$. Ta khẳng định rằng $\lvert x \rvert^{1/s}$ là một giá trị tuyệt đối trên $K$. Đặt $M = \max(\lvert x \rvert, \lvert y \rvert)$. Các hệ số nhị thức là các số nguyên dương không vượt quá $2^n$, nên độ lớn của chúng không vượt quá $2^{ns}$, và
$$ \lvert x + y \rvert^n \leq \sum_{i = 0}^n \Bigl\lvert \binom ni \Bigr\rvert \lvert x \rvert^i\lvert y \rvert^{n - i} \leq (n + 1)2^{ns}M^n . $$
Lấy căn bậc $n$ và cho $n \to \infty$, ta được $\lvert x + y \rvert \leq 2^sM$. Vậy $\lvert x + y \rvert^{1/s} \leq 2M^{1/s}$, và @lem:labs-factor-two chứng minh khẳng định này. Hai giá trị tuyệt đối có cùng các dãy Cauchy và cùng các giới hạn. Vậy ta có thể thay $\lvert x \rvert$ bằng $\lvert x \rvert^{1/s}$ và giả sử $\lvert x \rvert = \lvert x \rvert_\infty$ trên $\mathbb{Q}$. Ta phải tìm $\sigma$ với $\lvert x \rvert = \lvert \sigma(x) \rvert_\infty$.

*Bước 2: các số thực.* Bao đóng của $\mathbb{Q}$ trong $K$ là đầy đủ, và $\mathbb{Q}$ trù mật trong đó. Vậy nó là một bổ sung đầy đủ của $\mathbb{Q}$ đối với khoảng cách thông thường. Theo tính duy nhất của [[completion|bổ sung đầy đủ]] (N3, @thm:cmpl-completion-exists), có một song ánh từ bao đóng này tới $\mathbb{R}$ bảo toàn khoảng cách và là ánh xạ đồng nhất trên $\mathbb{Q}$. Nó bảo toàn tổng và tích, vì các phép toán này liên tục. Vậy ta có thể viết $\mathbb{R} \subseteq K$, với giá trị tuyệt đối thông thường trên $\mathbb{R}$.

*Bước 3: một đa thức cho mỗi phần tử.* Cho $\xi \in K$. Với $z \in \mathbb{C}$, đặt
$$ f(z) = \lvert \xi^2 - (z + \bar z)\xi + z\bar z \rvert . $$ {#eq:labs-minimum}
Các số $z + \bar z$ và $z\bar z$ là số thực, nên biểu thức này có nghĩa trong $K$. Ta chứng tỏ rằng $f$ có một không điểm.

Hàm $f$ liên tục trên $\mathbb{C}$, và $f(z) \geq \lvert z \rvert_\infty^2 - 2\lvert z \rvert_\infty\lvert \xi \rvert - \lvert \xi \rvert^2$. Vế phải tiến tới vô cực cùng với $\lvert z \rvert_\infty$. Vậy $f$ có một giá trị nhỏ nhất $m$, và tập $S = \{z \in \mathbb{C} : f(z) = m\}$ khác rỗng, đóng và bị chặn. Ta chọn $z_0 \in S$ với $\lvert z_0 \rvert_\infty$ lớn nhất.

Giả sử $m > 0$. Cho $0 < \varepsilon < m$ và đặt $g(X) = X^2 - (z_0 + \bar z_0)X + z_0\bar z_0 + \varepsilon$. Với $X$ thực, giá trị này là $\lvert X - z_0 \rvert_\infty^2 + \varepsilon > 0$. Vậy $g$ không có nghiệm thực, và các nghiệm của nó là $z_1$ và $\bar z_1$ với $z_1\bar z_1 = z_0\bar z_0 + \varepsilon$. Do đó $\lvert z_1 \rvert_\infty > \lvert z_0 \rvert_\infty$, nên $z_1 \notin S$ và $f(z_1) > m$.

Với $n \geq 1$, đặt $G(X) = (g(X) - \varepsilon)^n - (-\varepsilon)^n$. Đây là một đa thức thực bậc $2n$ có hệ số cao nhất 1, và $G(z_1) = 0$. Gọi $\alpha_1 = z_1, \alpha_2, \dots, \alpha_{2n}$ là các nghiệm của nó trong $\mathbb{C}$. Vì $G$ là thực,
$$ G(X)^2 = \prod_{i = 1}^{2n} (X - \alpha_i)(X - \bar\alpha_i) = \prod_{i = 1}^{2n} \bigl(X^2 - (\alpha_i + \bar\alpha_i)X + \alpha_i\bar\alpha_i\bigr) . $$
Đây là một đồng nhất thức giữa các đa thức thực, nên ta có thể thay $X = \xi$. Ta được
$$ \lvert G(\xi) \rvert^2 = \prod_{i = 1}^{2n} f(\alpha_i) \geq f(z_1)\,m^{2n - 1} . $$
Mặt khác, $\lvert g(\xi) - \varepsilon \rvert = f(z_0) = m$, nên $\lvert G(\xi) \rvert \leq m^n + \varepsilon^n$. Kết hợp lại, ta được
$$ \frac{f(z_1)}{m} \leq \Bigl( 1 + \Bigl(\frac{\varepsilon}{m}\Bigr)^n \Bigr)^2 . $$
Khi $n \to \infty$, vế phải hội tụ tới $1$. Vậy $f(z_1) \leq m$, và đây là một mâu thuẫn. Do đó $m = 0$.

*Bước 4: kết thúc.* Theo Bước 3, mọi phần tử của $K$ đều đại số trên $\mathbb{R}$. Theo @thm:aclo-uniqueness, có một đồng cấu $\sigma \colon K \to \mathbb{C}$ là ánh xạ đồng nhất trên $\mathbb{R}$. Ảnh của nó là một trường nằm giữa $\mathbb{R}$ và $\mathbb{C}$, nên đó là $\mathbb{R}$ hoặc $\mathbb{C}$. Nếu ảnh là $\mathbb{R}$ thì chứng minh kết thúc. Nếu ảnh là $\mathbb{C}$, gọi $i \in K$ là phần tử có $\sigma(i) = i$, và cho $\xi = a + bi$ với $a, b \in \mathbb{R}$. Từ $i^4 = 1$ ta được $\lvert i \rvert = 1$, nên $\lvert \xi \rvert \leq \lvert a \rvert_\infty + \lvert b \rvert_\infty \leq 2\lvert \sigma(\xi) \rvert_\infty$. Ta áp dụng điều này cho $\xi^n$, lấy căn bậc $n$ và cho $n \to \infty$. Kết quả là $\lvert \xi \rvert \leq \lvert \sigma(\xi) \rvert_\infty$. Với $\xi \neq 0$, điều này cũng đúng cho $\xi^{-1}$, nên ta có đẳng thức.
:::

Vậy một trường đầy đủ với giá trị tuyệt đối Archimedes không thể lớn hơn $\mathbb{C}$. Chẳng hạn, không có giá trị tuyệt đối nào trên $\mathbb{C}(t)$ thác triển giá trị tuyệt đối thông thường của $\mathbb{C}$. Nếu có một giá trị như vậy thì theo Bước 3, bổ sung đầy đủ sẽ đại số trên $\mathbb{R}$, nhưng $t$ siêu việt.

::: corollary cor:labs-archimedean-embedding (Các chỗ Archimedes là các phép nhúng) {lean="none: chứng minh cần định lý Ostrowski về các trường đầy đủ, mà Mathlib không có"}
Cho $\lvert x \rvert$ là một giá trị tuyệt đối Archimedes trên một trường $K$. Khi đó có một phép nhúng $\sigma \colon K \to \mathbb{C}$ và một $s$ với $0 < s \leq 1$ sao cho $\lvert x \rvert = \lvert \sigma(x) \rvert_\infty^s$ với mọi $x \in K$.
:::

::: proof
Theo @lem:padl-completion, bổ sung đầy đủ của $K$ là một trường đầy đủ có giá trị tuyệt đối, và nó là Archimedes vì nó chứa $K$. Ta áp dụng @thm:labs-archimedean cho nó và hạn chế $\sigma$ lên $K$.
:::

Với một trường số, hệ quả này cho phần Archimedes của @thm:padl-places. Với $\mathbb{Q}(t)$, nó nói rằng mọi chỗ Archimedes đều đến từ một số phức siêu việt, như trong @ex:labs-first-list.

Các trường $\mathbb{R}$ và $\mathbb{C}$ được gọi là các trường địa phương Archimedes. Các chương tiếp theo nghiên cứu các trường đầy đủ còn lại có giá trị tuyệt đối.

::: check chk:labs-archimedean
1. Với những $s > 0$ nào thì $\lvert z \rvert_\infty^s$ là một giá trị tuyệt đối trên $\mathbb{C}$?
2. Lấy $K = \mathbb{C}$ và $\xi = 3$. Hàm $f$ của @eq:labs-minimum có không điểm ở đâu?
3. Trường $\mathbb{Q}(i)$ có các giá trị tuyệt đối Archimedes. Vì sao điều này không mâu thuẫn với @thm:labs-archimedean?
:::
