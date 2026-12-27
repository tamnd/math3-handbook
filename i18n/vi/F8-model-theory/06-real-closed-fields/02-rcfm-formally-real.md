---
title: "Các trường có thứ tự"
source: content/F8-model-theory/06-real-closed-fields/02-rcfm-formally-real.md
source_hash: "b1fe3568"
translator: agent
reviewed_by: ""
---

Trường các số thực có một thứ tự. Các trường khác có thể không có thứ tự nào, có một thứ tự hoặc có nhiều thứ tự. Mục này tìm một tiêu chuẩn không nhắc tới thứ tự: một trường có thứ tự khi và chỉ khi $-1$ không phải là một tổng bình phương. Chứng minh còn cho biết những phần tử nào là dương trong mỗi thứ tự.

## Thứ tự và nón

Một *thứ tự* của một trường $K$ là một thứ tự tuyến tính $<$ trên $K$ thỏa mãn các tiên đề của một [[ordered-field|trường sắp thứ tự]] ở N1 (@def:reals-ordered-field): từ $x < y$ suy ra $x + z < y + z$, và từ $0 < x$ và $0 < y$ suy ra $0 < xy$. Các quy tắc của @prop:reals-order-rules chỉ dùng các tiên đề này, nên chúng đúng trong mỗi trường sắp thứ tự. Nói riêng, $x^2 \geq 0$ với mỗi $x$, và do đó một tổng bình phương luôn $\geq 0$. Vì $-1 < 0$, phần tử $-1$ không phải là một tổng bình phương. Ta cũng có $1 + 1 + \dots + 1 > 0$, nên một trường sắp thứ tự có đặc số $0$.

::: definition def:rcfm-formally-real (Trường thực hình thức)
Một trường $K$ là một **trường thực hình thức** nếu $-1$ không phải là một tổng bình phương trong $K$.
:::

Vậy một trường có thứ tự là thực hình thức. Các trường $\mathbb{Q}$ và $\mathbb{R}$ là thực hình thức. Trường $\mathbb{C}$ thì không, vì $-1 = i^2$. Một trường hữu hạn cũng không, vì đặc số của trường ấy là một số nguyên tố và $-1 = 1 + \dots + 1$ là một tổng của các bình phương $1^2$.

Để chứng minh chiều ngược lại, ta phải dựng một thứ tự khi chưa có gì trong tay. Trước hết ta dựng từng bước tập các phần tử $\geq 0$. Một *nón* của một trường $K$ là một tập con $P \subseteq K$ có các tính chất sau.

1. Ta có $P + P \subseteq P$ và $P P \subseteq P$.
2. Ta có $x^2 \in P$ với mỗi $x \in K$.
3. Ta có $-1 \notin P$.

Nếu $K$ là thực hình thức thì tập mọi tổng bình phương là một nón, và nón này là tập con của mọi nón. Nếu $<$ là một thứ tự của $K$ thì tập $\{x : x \geq 0\}$ là một nón.

::: lemma lem:rcfm-cone-step (Thêm một phần tử)
Cho $P$ là một nón của một trường $K$, và cho $a \in K$ với $a \notin P$. Khi đó $P - aP = \{x - ay : x, y \in P\}$ là một nón. Nón này chứa $P$ và $-a$.
:::

::: proof
Lấy $y = 0$ để thấy $P \subseteq P - aP$, và lấy $x = 0$, $y = 1$ để thấy $-a \in P - aP$. Ở đây $1 = 1^2 \in P$. Các bình phương thuộc $P$, nên chúng thuộc $P - aP$. Tổng của $x - ay$ và $x' - ay'$ là $(x + x') - a(y + y')$. Tích là
$$ (x - ay)(x' - ay') = (x x' + a^2 y y') - a (x y' + x' y) , $$
và $a^2 y y' \in P$, vì $a^2 \in P$. Vậy $P - aP$ đóng đối với phép cộng và phép nhân.

Còn phải chỉ ra $-1 \notin P - aP$. Giả sử $-1 = x - ay$ với $x, y \in P$. Nếu $y = 0$ thì $-1 = x \in P$, điều này sai. Nếu $y \neq 0$ thì $ay = x + 1$, và do đó
$$ a = (x + 1) \, y \, \left(\frac{1}{y}\right)^2 . $$
Mỗi thừa số thuộc $P$, nên $a \in P$, trái với giả thiết. Bước này chia cho $y$, nên nó dùng giả thiết $K$ là một trường.
:::

::: lemma lem:rcfm-maximal-cone (Các nón tối đại là các thứ tự)
Cho $P_0$ là một nón của một trường $K$. Khi đó có một thứ tự $<$ của $K$ sao cho $x \geq 0$ với mỗi $x \in P_0$.
:::

::: proof
Gọi $\mathcal{C}$ là tập các nón chứa $P_0$, được sắp thứ tự theo quan hệ bao hàm. Hợp của một xích khác rỗng trong $\mathcal{C}$ lại là một nón, vì mỗi tính chất trong ba tính chất chỉ liên quan tới nhiều nhất hai phần tử cùng một lúc. Vậy mỗi xích có một cận trên, và theo bổ đề Zorn (@thm:cho-zorn), có một $P \in \mathcal{C}$ tối đại.

Cho $a \in K$. Nếu $a \notin P$ thì $P - aP$ là một nón trong $\mathcal{C}$, theo @lem:rcfm-cone-step, nên nón này bằng $P$ do tính tối đại, và $-a \in P$. Vậy $a \in P$ hoặc $-a \in P$. Nếu cả hai đúng và $a \neq 0$ thì $-1 = (-a) \cdot a \cdot (1/a)^2 \in P$, điều này sai. Vậy $P \cap (-P) = \{0\}$.

Đặt $x < y$ nếu $y - x \in P$ và $y \neq x$. Theo đoạn trên, đây là một thứ tự tuyến tính, và thứ tự này thỏa mãn $x < y \Rightarrow x + z < y + z$. Nếu $0 < x$ và $0 < y$ thì $xy \in P$, và $xy \neq 0$ trong một trường. Vậy $<$ là một thứ tự, và các phần tử $\geq 0$ của thứ tự này tạo thành tập $P \supseteq P_0$.
:::

## Định lý Artin và Schreier

::: theorem thm:rcfm-orderable (Artin và Schreier)
Một trường có thứ tự khi và chỉ khi trường ấy là thực hình thức.
:::

::: proof
Một trường sắp thứ tự là thực hình thức, như đã chỉ ra ở đầu mục. Ngược lại, nếu $K$ là thực hình thức thì các tổng bình phương tạo thành một nón, và @lem:rcfm-maximal-cone cho ta một thứ tự.
:::

Cũng các bổ đề ấy cho biết những phần tử nào là $\geq 0$ trong mọi thứ tự, tức là dương toàn phần (totally positive).

::: corollary cor:rcfm-positive (Các tổng bình phương là các phần tử dương toàn phần)
Cho $K$ là một trường có đặc số khác $2$, và cho $a \in K$. Khi đó $a$ là một tổng bình phương trong $K$ khi và chỉ khi $a \geq 0$ trong mỗi thứ tự của $K$.
:::

::: proof
Một tổng bình phương là $\geq 0$ trong mỗi thứ tự. Để chứng minh chiều ngược lại, ta xét hai trường hợp.

Trước hết giả sử $K$ không phải là thực hình thức. Khi đó $K$ không có thứ tự nào, và ta phải chỉ ra rằng $a$ là một tổng bình phương. Viết $-1 = s_1^2 + \dots + s_k^2$. Vì $2 \neq 0$ trong $K$, ta có
$$ a = \left(\frac{a + 1}{2}\right)^2 - \left(\frac{a - 1}{2}\right)^2 = \left(\frac{a + 1}{2}\right)^2 + \sum_{j=1}^{k} \left(\frac{s_j (a - 1)}{2}\right)^2 . $$

Bây giờ giả sử $K$ là thực hình thức, và $a$ không phải là một tổng bình phương. Gọi $S$ là nón các tổng bình phương. Khi đó $a \notin S$, nên $S - aS$ là một nón chứa $-a$, theo @lem:rcfm-cone-step. Theo @lem:rcfm-maximal-cone, có một thứ tự trong đó $-a \geq 0$. Vì $0 = 0^2$ là một tổng bình phương, ta có $a \neq 0$, và do đó $a < 0$ trong thứ tự này.
:::

Không thể bỏ giả thiết về đặc số. Trong trường $\mathbb{F}_2(t)$ các hàm hữu tỉ trên trường có hai phần tử, ta có $-1 = 1 = 1^2$, nên không có thứ tự nào, và điều kiện về $a$ đúng với mọi $a$. Nhưng ở đây một tổng bình phương là một bình phương, vì $u^2 + v^2 = (u + v)^2$ ở đặc số $2$. Phần tử $t$ không phải là một bình phương, nên $t$ không phải là một tổng bình phương.

## Hai ví dụ

::: example ex:rcfm-two-orders (Hai thứ tự của trường chứa căn bậc hai của 2)
Cho $K = \mathbb{Q}(\sqrt{2}) = \{u + v \sqrt{2} : u, v \in \mathbb{Q}\}$. Trường $\mathbb{Q}$ có đúng một thứ tự (@exr:rcfm-orders-q), nên mỗi thứ tự của $K$ là một thứ tự mở rộng thứ tự thông thường của $\mathbb{Q}$.

Trường $K$ nằm trong $\mathbb{R}$, và thứ tự của $\mathbb{R}$ cho ta một thứ tự $<_1$ với $\sqrt{2} >_1 0$. Ánh xạ $\sigma(u + v \sqrt{2}) = u - v \sqrt{2}$ là một tự đẳng cấu của $K$. Vậy nếu ta đặt $x <_2 y$ khi $\sigma(x) < \sigma(y)$ trong $\mathbb{R}$, ta được một thứ tự thứ hai, và trong thứ tự này $\sqrt{2} <_2 0$.

Không có thứ tự nào khác. Thật vậy, giả sử $<$ là một thứ tự của $K$ với $\sqrt{2} > 0$. Với một số hữu tỉ $r \geq 0$, ta có $r < \sqrt{2}$ khi và chỉ khi $r^2 < 2$, vì $x \mapsto x^2$ tăng trên các phần tử $\geq 0$. Vậy các số hữu tỉ nhỏ hơn $\sqrt{2}$ là như nhau đối với $<$ và đối với $<_1$. Bây giờ giả sử $v > 0$. Khi đó $u + v \sqrt{2} > 0$ khi và chỉ khi $\sqrt{2} > -u / v$, và điều này chỉ phụ thuộc vào các số hữu tỉ nhỏ hơn $\sqrt{2}$. Trường hợp $v < 0$ cũng như vậy, với $-\sqrt{2}$. Vậy $<$ và $<_1$ có cùng các phần tử dương. Tương tự, mỗi thứ tự với $\sqrt{2} < 0$ là $<_2$.
:::

@fig:rcfm-orders cho thấy hai thứ tự dưới dạng hai đường thẳng.

::: figure fig:rcfm-orders {fig=f8-rcfm-orders width=0.9}
Sáu phần tử của $\mathbb{Q}(\sqrt{2})$ trên hai đường thẳng. Trên đường phía trên, mỗi phần tử $u + v \sqrt{2}$ đứng tại số thực $u + 1.414 v$, còn trên đường phía dưới, phần tử ấy đứng tại $u - 1.414 v$. Phần tử $1 - \sqrt{2}$ là âm trong thứ tự thứ nhất và dương trong thứ tự thứ hai. Hình vẽ chỉ cho thấy một phần bị chặn của mỗi đường thẳng.
:::

Ví dụ thứ hai là một thứ tự trong đó một số phần tử lớn hơn mọi số thực.

::: example ex:rcfm-infinite (Một phần tử vô cùng lớn)
Cho $K = \mathbb{R}(t)$, trường các hàm hữu tỉ một biến. Ta gọi một đa thức $f \neq 0$ là *dương* nếu hệ số cao nhất của $f$ là $> 0$. Tích của hai đa thức dương là dương. Tổng của chúng cũng vậy: nếu các bậc khác nhau thì hệ số cao nhất của tổng là hệ số cao nhất của đa thức có bậc lớn hơn, còn nếu các bậc bằng nhau thì đó là tổng của hai hệ số cao nhất.

Ta gọi một hàm hữu tỉ $f / g$ là dương nếu $fg$ dương. Điều này không phụ thuộc vào cách chọn $f$ và $g$. Nếu $f/g = f_1/g_1$ thì $f_1 g = f g_1$, và do đó $f_1 g_1 \cdot g^2 = f g \cdot g_1^2$. Các bình phương $g^2$ và $g_1^2$ là dương, và hệ số cao nhất của một tích là tích của các hệ số cao nhất. Vậy $f_1 g_1$ dương khi và chỉ khi $f g$ dương. Với tổng, $(f/g + h/k) \cdot (gk)^2 = fg \, k^2 + hk \, g^2$ là dương nếu $fg$ và $hk$ dương. Với tích, $fh \cdot gk = fg \cdot hk$. Mỗi phần tử $\neq 0$ hoặc là dương hoặc có phần tử đối dương, và không thể cả hai. Vậy các phần tử dương xác định một thứ tự.

Với mỗi số thực $r$, đa thức $t - r$ có hệ số cao nhất $1$, nên $t > r$. Vậy $t$ lớn hơn mọi số thực, và $1/t$ là dương nhưng nhỏ hơn mọi số thực dương.
:::

@fig:rcfm-infinite cho thấy thứ tự này trên một đường thẳng.

::: figure fig:rcfm-infinite {fig=f8-rcfm-infinite width=0.9}
Thứ tự của $\mathbb{R}(t)$ trong @ex:rcfm-infinite. Các số thực tạo thành phần bên trái của đường thẳng, trong đó $1/t$ lớn hơn $0$ và nhỏ hơn mọi số thực dương. Các phần tử $t$, $t + 1$, $2t$ và $t^2$ nằm bên phải mọi số thực. Khe giữa hai phần không chứa số thực nào, và trong hình, khe này được vẽ ngắn hơn thực tế.
:::

Vậy $\mathbb{R}(t)$ là một trường sắp thứ tự chứa $\mathbb{R}$ và không có tính chất Archimedes: các số nguyên bị chặn trên bởi $t$. Tiên đề đầy đủ của N1 không đúng trong trường này. Tập $\mathbb{N}$ bị chặn trên bởi $t$, nhưng nếu $s$ là một cận trên thì $s - 1$ cũng vậy, vì $n + 1 \leq s$ với mỗi $n$. Vậy không có cận trên nhỏ nhất. Bao đóng thực của trường này (Mục 6.5) là một trường mà định lý Tarski áp dụng được.

::: check chk:rcfm-formally-real

1. Chỉ ra rằng một trường có thứ tự có đặc số $0$, và $\mathbb{Q}(i)$ không có thứ tự nào.
2. Viết $-1$ thành một tổng bình phương trong $\mathbb{F}_7$, và $3$ thành một tổng bình phương trong $\mathbb{Q}$.
3. Trong $\mathbb{R}(t)$ với thứ tự của @ex:rcfm-infinite, so sánh $t^2$ với $1000 t$, và $t - 1/t$ với $t$. Tìm một phần tử lớn hơn mọi số thực và nhỏ hơn $t$.
:::
