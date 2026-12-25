---
title: "Nhiều chỗ cùng một lúc"
source: content/T5-local-fields/01-absolute-values/05-labs-approximation.md
source_hash: "f0607ee7"
translator: agent
reviewed_by: ""
---

## Ba điều kiện cho một số

Có số hữu tỉ $x$ nào thỏa mãn ba điều kiện sau không?
$$ \lvert x - 1 \rvert_2 \leq \tfrac18 , \qquad \lvert x - 2 \rvert_3 \leq \tfrac19 , \qquad \lvert x - \tfrac12 \rvert_\infty < \tfrac{1}{100} . $$ {#eq:labs-three-wishes}
Hai điều kiện đầu là các đồng dư thức: $x \equiv 1 \pmod 8$ và $x \equiv 2 \pmod 9$. Định lý phần dư Trung Hoa cho $x \equiv 65 \pmod{72}$. Nhưng không có số nguyên nào gần $\frac12$. Ta cần một phân số, và mẫu số của nó không được làm hỏng các đồng dư thức.

::: example ex:labs-2657 (Số $\frac{2657}{5329}$)
Vì $73 \equiv 1 \pmod{72}$ nên $73^2 = 5329 \equiv 1 \pmod{72}$. Vậy nếu $m \equiv 65 \pmod{72}$ thì $x = \frac{m}{5329}$ thỏa mãn cả hai đồng dư thức. Hai phân số liên tiếp loại này cách nhau $\frac{72}{5329} \approx 0.0135$. Vậy ta lấy $m \equiv 65 \pmod{72}$ gần $\frac{5329}{2} = 2664.5$, và $m = 65 + 36 \cdot 72 = 2657$ là một số như vậy. Ta kiểm tra: $2657 = 8 \cdot 332 + 1 = 9 \cdot 295 + 2$ và $5329 = 8 \cdot 666 + 1 = 9 \cdot 592 + 1$, và $\frac{2657}{5329} = 0.49859\dots$ cách $\frac12$ một khoảng nhỏ hơn $0.0015$. @fig:labs-approximation cho thấy ba điều kiện.
:::

::: figure fig:labs-approximation {fig=t5-labs-approximation width=0.95}
Ba điều kiện cho $x = \frac{2657}{5329}$. Phía trên: các lớp modulo $8$, với lớp của $1$ được tô. Ở giữa: các lớp modulo $9$, với lớp của $2$ được tô. Phía dưới: đường thẳng thực từ $0.47$ đến $0.53$ với các phân số $\frac{m}{5329}$, $m \equiv 65 \pmod{72}$. Khoảng của điều kiện thứ ba được vẽ đậm, và số $x$ là phân số duy nhất trong khoảng đó.
:::

Ta cũng làm được như vậy cho mọi trường, với mỗi tập hữu hạn các chỗ khác nhau, và với mọi độ chính xác.

## Một phần tử tách các chỗ

Trước hết ta tìm một phần tử lớn tại một chỗ và nhỏ tại các chỗ khác. Với $\mathbb{Q}$ và các chỗ $\infty, 2, 3$, các số $6$, $\frac{3}{10}$ và $\frac{4}{15}$ là các phần tử như vậy, theo thứ tự đó. Chẳng hạn, $\frac{3}{10}$ có các độ lớn $\lvert \frac{3}{10} \rvert_2 = 2$, $\lvert \frac{3}{10} \rvert_3 = \frac13$ và $\lvert \frac{3}{10} \rvert_\infty = 0.3$. Trong trường hợp tổng quát, giới hạn sau đây có ích.

Cho $x \in K$ với $\lvert x \rvert \neq 1$. Khi đó $x^m \neq -1$ với mọi $m \geq 1$, và khi $m \to \infty$
$$ \frac{x^m}{1 + x^m} \to \begin{cases} 0 & \text{nếu } \lvert x \rvert < 1 , \\ 1 & \text{nếu } \lvert x \rvert > 1 . \end{cases} $$ {#eq:labs-switch}
Trong trường hợp thứ nhất, độ lớn không vượt quá $\frac{\lvert x \rvert^m}{1 - \lvert x \rvert^m}$, và số này hội tụ tới $0$. Trong trường hợp thứ hai, ta viết thương dưới dạng $1 - \frac{y^m}{1 + y^m}$ với $y = x^{-1}$. Vậy hàm này là một công tắc giữa $0$ và $1$.

::: lemma lem:labs-separate (Một phần tử cho một chỗ)
Cho $\lvert x \rvert_1, \dots, \lvert x \rvert_n$ là các giá trị tuyệt đối không tầm thường, đôi một không tương đương, trên một trường $K$. Khi đó có $a \in K$ với $\lvert a \rvert_1 > 1$ và $\lvert a \rvert_i < 1$ với $i = 2, \dots, n$.
:::

::: proof
Ta chứng minh bằng quy nạp theo $n$. Với $n = 1$, giá trị tuyệt đối không tầm thường, nên có một phần tử với độ lớn lớn hơn $1$.

Xét $n = 2$. Hai giá trị tuyệt đối không tương đương. Vậy phần 3 của @prop:padl-equivalent không đúng, theo cả hai chiều. Có $x, y \in K$ với
$$ \lvert x \rvert_1 < 1 , \quad \lvert x \rvert_2 \geq 1 , \qquad \lvert y \rvert_2 < 1 , \quad \lvert y \rvert_1 \geq 1 . $$
Khi đó $x \neq 0$, và $a = \frac yx$ có $\lvert a \rvert_1 > 1$ và $\lvert a \rvert_2 < 1$.

Xét $n \geq 3$. Theo giả thiết quy nạp, có $a$ với $\lvert a \rvert_1 > 1$ và $\lvert a \rvert_i < 1$ với $2 \leq i \leq n - 1$. Theo trường hợp $n = 2$, có $b$ với $\lvert b \rvert_1 > 1$ và $\lvert b \rvert_n < 1$.

Nếu $\lvert a \rvert_n \leq 1$, ta lấy $a^mb$. Độ lớn của nó tại chỗ đầu tiên lớn hơn $1$, và tại chỗ cuối cùng không vượt quá $\lvert b \rvert_n < 1$. Tại các chỗ $2, \dots, n - 1$, độ lớn này hội tụ tới $0$ khi $m \to \infty$, nên chỉ cần lấy $m$ đủ lớn.

Nếu $\lvert a \rvert_n > 1$, ta lấy $c_m = \frac{a^m}{1 + a^m}\,b$. Theo @eq:labs-switch, nhân tử thứ nhất hội tụ tới $1$ tại các chỗ $1$ và $n$, và tới $0$ tại các chỗ khác. Vậy $\lvert c_m \rvert_1 \to \lvert b \rvert_1 > 1$, $\lvert c_m \rvert_n \to \lvert b \rvert_n < 1$, và $\lvert c_m \rvert_i \to 0$ với $2 \leq i \leq n - 1$. Ta lại chỉ cần lấy $m$ đủ lớn.
:::

::: lean lem:labs-separate
:::

## Định lý

::: theorem thm:labs-weak-approximation (Xấp xỉ yếu)
Cho $K$ là một trường, cho $\lvert x \rvert_1, \dots, \lvert x \rvert_n$ là các giá trị tuyệt đối không tầm thường, đôi một không tương đương, trên $K$, và cho $a_1, \dots, a_n \in K$. Với mỗi $\varepsilon > 0$ có $x \in K$ với
$$ \lvert x - a_i \rvert_i < \varepsilon \quad \text{với } i = 1, \dots, n . $$ {#eq:labs-weak-approximation}
:::

::: lean thm:labs-weak-approximation
:::

Đây là **định lý xấp xỉ yếu**. Giống như trong định lý phần dư Trung Hoa, ta tìm các phần tử $u_i$ gần $1$ tại chỗ $i$ và gần $0$ tại mọi chỗ khác. Khi đó $\sum_i a_iu_i$ là phần tử cần tìm.

::: proof
Với mỗi $i$, bổ đề cho $b_i \in K$ với $\lvert b_i \rvert_i > 1$ và $\lvert b_i \rvert_j < 1$ với mọi $j \neq i$. Với $m \geq 1$, đặt
$$ u_{i, m} = \frac{b_i^m}{1 + b_i^m} , \qquad x_m = a_1u_{1, m} + \dots + a_nu_{n, m} . $$
Các mẫu số khác $0$, vì $\lvert b_i \rvert_i > 1$. Theo @eq:labs-switch, $u_{i, m} \to 1$ tại chỗ $i$ và $u_{i, m} \to 0$ tại mỗi chỗ $j \neq i$. Tại chỗ $i$, ta có
$$ \lvert x_m - a_i \rvert_i \leq \lvert a_i \rvert_i \lvert u_{i, m} - 1 \rvert_i + \sum_{j \neq i} \lvert a_j \rvert_i \lvert u_{j, m} \rvert_i , $$
và vế phải hội tụ tới $0$ khi $m \to \infty$. Chỉ có hữu hạn chỗ, nên một $m$ đủ lớn cho @eq:labs-weak-approximation tại mọi chỗ.
:::

::: corollary cor:labs-dense (Trường trù mật trong tích)
Cho $v_1, \dots, v_n$ là các chỗ khác nhau của $K$, với các bổ sung đầy đủ $K_1, \dots, K_n$. Khi đó ảnh của $K$ qua $x \mapsto (x, \dots, x)$ trù mật trong $K_1 \times \dots \times K_n$.
:::

::: proof
Cho $(y_1, \dots, y_n)$ thuộc tích này và $\varepsilon > 0$. Vì $K$ trù mật trong $K_i$, có $a_i \in K$ với $\lvert y_i - a_i \rvert_i < \frac{\varepsilon}{2}$. Định lý cho $x \in K$ với $\lvert x - a_i \rvert_i < \frac{\varepsilon}{2}$ với mọi $i$, và khi đó $\lvert x - y_i \rvert_i < \varepsilon$.
:::

::: lean cor:labs-dense
:::

Với $\mathbb{Q}$, đây là @exr:padl-density, được chứng minh ở đó bằng các đồng dư thức. Hệ quả này trả lời câu hỏi thứ hai của @sec:labs-opening: hữu hạn chỗ thì độc lập với nhau. Công thức tích không mâu thuẫn với điều này. Nó nói về mọi chỗ, và các độ lớn tại những chỗ mà ta không kiểm soát làm cho tích bằng $1$. Trong ví dụ của ta, $73$ là một chỗ như vậy: $\lvert \frac{2657}{5329} \rvert_{73} = 73^2$.

::: pitfall pit:labs-infinitely-many (Chỉ hữu hạn chỗ, và tất cả khác nhau)
Với vô hạn chỗ, định lý không đúng. Không có số hữu tỉ $x$ nào có $\lvert x - \frac 1p \rvert_p < 1$ với mọi số nguyên tố $p$, vì mẫu số của $x$ chỉ có hữu hạn ước nguyên tố. Định lý cũng không đúng với hai giá trị tuyệt đối tương đương: không có phần tử nào vừa gần $0$ theo $\lvert x \rvert_5$ vừa gần $1$ theo $\lvert x \rvert_5^2$.
:::

## So sánh với định lý phần dư Trung Hoa

Cho $A$ là một miền Dedekind, chẳng hạn $\mathbb{Z}$ hoặc $k[t]$, với trường các thương $K$. Mỗi iđêan nguyên tố khác không $\mathfrak{p}$ của $A$ cho một chỗ của $K$, với định giá $v_{\mathfrak{p}}$. Với các $a_i \in A$ cho trước, @prop:dede-crt cho $x \in A$ với $x \equiv a_i \pmod{\mathfrak{p}_i^{n_i}}$. Vì $x$ nằm trong $A$, nó cũng nguyên tại mọi iđêan nguyên tố không có trong danh sách. Xấp xỉ yếu không bảo đảm điều này. Mặt khác, nó cho phép dùng các chỗ không đến từ $A$, như chỗ thực của $\mathbb{Q}$.

Từ "yếu" chỉ sự khác biệt này. Trong xấp xỉ mạnh, phần tử cần tìm phải nguyên tại mọi chỗ ngoài danh sách, trừ một chỗ mà ta được chọn. Với số $\frac{2657}{73^2}$, chỗ tự do là $73$. Xấp xỉ mạnh thuộc về lý thuyết các adele, mà T6 nghiên cứu.

::: check chk:labs-approximation
1. Tìm $a \in \mathbb{Q}$ với $\lvert a \rvert_3 > 1$, $\lvert a \rvert_2 < 1$, $\lvert a \rvert_5 < 1$ và $\lvert a \rvert_\infty < 1$.
2. Có $x \in \mathbb{Q}$ nào với $\lvert x \rvert_2 = 8$, $\lvert x \rvert_3 = \frac19$ và $\lvert x - 100 \rvert_\infty < 10^{-6}$ không? Dùng định lý, không tính toán.
3. Trong chứng minh của @lem:labs-separate, ta dùng giả thiết rằng các giá trị tuyệt đối không tầm thường ở những bước nào?
:::
