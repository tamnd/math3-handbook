---
title: "Đường thẳng Suslin"
source: content/F9-forcing/03-choice-gch-in-l/07-gchl-suslin.md
source_hash: "5883897a"
translator: agent
reviewed_by: ""
---

Có thể mô tả đường thẳng thực bằng thứ tự của nó. Thứ tự này trù mật, không có đầu mút, đầy đủ, và có một tập con trù mật đếm được. Theo một định lý của Cantor, bốn tính chất này xác định thứ tự đó sai khác một đẳng cấu (@exr:gchl-dense-orders). Năm 1920, Suslin hỏi có thể thay tính chất cuối bằng một tính chất yếu hơn không: *mỗi họ các khoảng mở rời nhau đều đếm được* [@suslin1920]. Một thứ tự như vậy có còn là đường thẳng thực không?

ZFC không quyết định câu trả lời. Mục này chuyển câu hỏi về các đường thẳng thành một câu hỏi về các cây, rồi dựng trong $\mathbf{L}$ một cây cho câu trả lời là không.

Một thứ tự tuyến tính $(K, <)$ là *trù mật* nếu giữa hai điểm bất kỳ có một điểm thứ ba. Một *khoảng mở* là một tập $(a, b) = \{x : a < x < b\}$ với $a < b$. Một tập $D \subseteq K$ là *trù mật trong $K$* nếu nó có giao khác rỗng với mỗi khoảng mở khác rỗng. Thứ tự này là *khả li* nếu nó có một tập con trù mật đếm được. Thứ tự này thỏa *điều kiện xích đếm được* (ccc) nếu mỗi họ các khoảng mở khác rỗng đôi một rời nhau đều đếm được. Một thứ tự khả li thỏa ccc: mỗi khoảng của họ chứa một điểm của tập trù mật đếm được, và các khoảng khác nhau chứa các điểm khác nhau.

::: definition def:gchl-suslin-line (Đường thẳng Suslin)
Một **đường thẳng Suslin** là một thứ tự tuyến tính trù mật không có đầu mút, thỏa ccc và không khả li. **Giả thuyết Suslin** (SH) nói rằng không có đường thẳng Suslin nào.
:::

Ta không đòi hỏi thứ tự này đầy đủ. Điều đó không làm thay đổi gì. Cho $K$ là một đường thẳng Suslin, và cho $\bar{K}$ là bổ sung đầy đủ của $K$ bằng các lát cắt. Mỗi khoảng mở khác rỗng của $\bar{K}$ chứa các điểm của $K$, nên $\bar{K}$ cũng thỏa ccc. Nếu $\bar{K}$ có một tập trù mật đếm được $\bar{D}$ thì với mỗi cặp điểm khác nhau của $\bar{D}$, ta có thể chọn một điểm của $K$ nằm giữa hai điểm đó. Các điểm này tạo thành một tập trù mật đếm được của $K$. Vậy $\bar{K}$ là một đường thẳng Suslin đầy đủ. Giả thuyết SH đúng khi và chỉ khi câu trả lời cho câu hỏi của Suslin là có.

## Các cây có chiều cao không đếm được

::: definition def:gchl-tree (Cây)
Một **cây trong lý thuyết tập hợp** là một tập $(T, <_T)$ có thứ tự bộ phận sao cho với mỗi $x \in T$, tập $\{y \in T : y <_T x\}$ được $<_T$ sắp thứ tự tốt. Các phần tử của cây được gọi là các *đỉnh*.

1. *Chiều cao* của $x$ là kiểu thứ tự của $\{y : y <_T x\}$. *Tầng* $T_\alpha$ là tập các đỉnh có chiều cao $\alpha$. *Chiều cao của cây* là $\alpha$ nhỏ nhất với $T_\alpha = \emptyset$. Ta viết $T \restriction \alpha$ cho tập mọi đỉnh có chiều cao nhỏ hơn $\alpha$.
2. Một *xích* là một tập con mà trong đó hai đỉnh bất kỳ đều so sánh được. Một *nhánh* là một xích tối đại. Một nhánh là *đồng cuối* nếu nó có đỉnh trên mỗi tầng $T_\alpha$ với $\alpha$ nhỏ hơn chiều cao của $T$.
3. Một *phản xích* là một tập các đỉnh mà trong đó không có hai đỉnh nào so sánh được. (Hai đỉnh so sánh được nếu chúng bằng nhau hoặc một đỉnh nằm dưới đỉnh kia.)
4. Một **cây Aronszajn** là một cây có chiều cao $\omega_1$, có các tầng đếm được và không có xích không đếm được.
5. Một **cây Suslin** là một cây có chiều cao $\omega_1$, không có xích không đếm được và không có phản xích không đếm được.
:::

@fig:gchl-tree minh họa các từ này. Các cây mọc lên trên.

::: figure fig:gchl-tree {fig=f9-gchl-tree width=0.9}
Một phần của một cây. Các đỉnh của tầng $T_2$ nằm trên một hàng. Đường đậm là một phần của một nhánh. Ba đỉnh được đánh dấu tạo thành một phản xích: không đỉnh nào trong số đó nằm trên một đỉnh khác. Chúng thuộc các tầng khác nhau.
:::

Một cây trong lý thuyết đồ thị không có thứ tự như vậy, và trong chương này, từ “cây” luôn có nghĩa như trong định nghĩa trên. Mỗi tầng là một phản xích, vì các đỉnh khác nhau so sánh được có chiều cao khác nhau. Vậy các tầng của một cây Suslin đếm được, và mỗi cây Suslin là một cây Aronszajn (@exr:gchl-suslin-is-aronszajn).

Với chiều cao $\omega$, không có gì tương tự. [[konig-lemma|Bổ đề König]] nói rằng một cây có chiều cao $\omega$ với các tầng hữu hạn có một nhánh đồng cuối (@exr:gchl-konig). Người ta có thể chờ đợi điều tương tự cho chiều cao $\omega_1$ với các tầng đếm được. Điều đó sai trong ZFC.

::: theorem thm:gchl-aronszajn (Aronszajn)
Có một cây Aronszajn.
:::

Ý tưởng như sau. Các đỉnh là các dãy tăng các số hữu tỉ, và một đỉnh $t$ nằm trên $s$ nếu $t$ mở rộng $s$. Một xích không đếm được sẽ cho một dãy tăng gồm $\omega_1$ số hữu tỉ, và không có dãy nào như vậy. Ta phải bảo đảm rằng các tầng vẫn đếm được và cây không dừng lại ở một tầng giới hạn. Ở lần đọc đầu, bạn hãy ghi nhớ các điều kiện từ (a) đến (c) và bỏ qua phần kiểm tra của bước giới hạn.

::: proof
Với một hàm $s : \alpha \to \mathbb{Q}$, cho $\sup s$ là cận trên nhỏ nhất của các giá trị của nó trong $\mathbb{R} \cup \{\infty\}$, và đặt $\sup \emptyset = -\infty$. Ta dựng các tập $T_\alpha$ với $\alpha < \omega_1$ bằng đệ quy, với các điều kiện sau.

- (a) Tập $T_\alpha$ là một tập đếm được các hàm tăng ngặt $s : \alpha \to \mathbb{Q}$. Với $\alpha > 0$, số $\sup s$ là số hữu tỉ.
- (b) Nếu $s \in T_\alpha$ và $\beta < \alpha$ thì $s \restriction \beta \in T_\beta$.
- (c) Nếu $\beta < \alpha$, $s \in T_\beta$, và $q > \sup s$ là số hữu tỉ thì có một $t \in T_\alpha$ với $s \subseteq t$ và $\sup t = q$.

*Bước đầu.* Đặt $T_0 = \{\emptyset\}$.

*Bước kế tiếp.* Cho $T_{\alpha + 1}$ là tập mọi $s^\frown r$ với $s \in T_\alpha$ và $r \in \mathbb{Q}$, $r > \sup s$. Ở đây $s^\frown r$ là $s$ với giá trị cuối mới $r$. Các điều kiện (a) và (b) đúng, và $\sup s^\frown r = r$. Với (c), cho $s \in T_\beta$ và $q > \sup s$. Nếu $\beta = \alpha$, lấy $t = s^\frown q$. Nếu $\beta < \alpha$, lấy một số hữu tỉ $q'$ với $\sup s < q' < q$. Theo (c) cho $\alpha$, có một $t' \in T_\alpha$ với $s \subseteq t'$ và $\sup t' = q'$. Lấy $t = t'^\frown q$.

*Bước giới hạn.* Cho $\alpha$ là một số thứ tự giới hạn đếm được. Với mỗi $\beta < \alpha$, mỗi $s \in T_\beta$ và mỗi số hữu tỉ $q > \sup s$, ta dựng một hàm $t = t(s, q)$. Chọn các số thứ tự $\beta = \alpha_0 < \alpha_1 < \alpha_2 < \dots$ có cận trên nhỏ nhất là $\alpha$, và các số hữu tỉ $\sup s < q_1 < q_2 < \dots$ có cận trên nhỏ nhất là $q$. Đặt $s_0 = s$. Nếu đã biết $s_n \in T_{\alpha_n}$ và $\sup s_n < q_{n+1}$ thì theo (c), có một $s_{n+1} \in T_{\alpha_{n+1}}$ với $s_n \subseteq s_{n+1}$ và $\sup s_{n+1} = q_{n+1}$. Đặt $t = \bigcup_n s_n$. Đây là một hàm tăng ngặt từ $\alpha$ vào $\mathbb{Q}$ với $\sup t = q$. Cho $T_\alpha$ là tập mọi hàm $t(s, q)$ này. Có đếm được cặp $(s, q)$, nên $T_\alpha$ đếm được. Điều kiện (c) đúng theo cách dựng. Với (b), cho $\gamma < \alpha$. Khi đó $\gamma < \alpha_n$ với một $n$ nào đó, và $t \restriction \gamma = s_n \restriction \gamma \in T_\gamma$.

*Cây.* Cho $T = \bigcup_{\alpha < \omega_1} T_\alpha$ với thứ tự “$s \subset t$”. Theo (b), các đỉnh nằm dưới $t \in T_\alpha$ là các hàm $t \restriction \beta$ với $\beta < \alpha$. Vậy $t$ có chiều cao $\alpha$, và $T_\alpha$ là tầng thứ $\alpha$. Theo (c), không tầng nào rỗng. Vậy $T$ là một cây có chiều cao $\omega_1$ với các tầng đếm được.

*Không có xích không đếm được.* Cho $B$ là một xích không đếm được. Các tầng đếm được, và mỗi tầng chứa nhiều nhất là một phần tử của $B$. Vậy $B$ chứa các hàm có tập xác định không bị chặn trong $\omega_1$, và $\bigcup B$ là một hàm tăng ngặt từ $\omega_1$ vào $\mathbb{Q}$. Hàm này là đơn ánh, mà $\mathbb{Q}$ đếm được. Đây là một mâu thuẫn.
:::

Tại một tầng giới hạn, phép dựng phải bỏ đi hầu hết các nhánh. Có $2^{\aleph_0}$ nhánh đi qua $T \restriction \omega$, và chỉ đếm được nhánh trong số đó có một đỉnh ở phía trên. Vì vậy cây có thể loại bỏ các xích không đếm được mà vẫn tiếp tục mọc.

::: example ex:gchl-aronszajn-levels (Các tầng đầu tiên)
Bốn tầng đầu tiên của cây này là:

| Tầng | Các đỉnh | Một trong số đó |
| --- | --- | --- |
| $T_0$ | dãy rỗng | $\emptyset$ |
| $T_1$ | mọi $(r_0)$ với $r_0 \in \mathbb{Q}$ | $(0)$ |
| $T_2$ | mọi $(r_0, r_1)$ với $r_0 < r_1$ | $(0, \tfrac{1}{2})$ |
| $T_3$ | mọi $(r_0, r_1, r_2)$ với $r_0 < r_1 < r_2$ | $(0, \tfrac{1}{2}, \tfrac{2}{3})$ |

Trên một tầng hữu hạn có đủ mọi dãy tăng. Tầng $T_\omega$ là chỗ đầu tiên phải chọn. Với $s = (0)$ và $q = 1$, lấy $\alpha_n = n + 1$ và $q_n = n/(n+1)$. Ta có thể chọn
$$ t = \left(0, \tfrac{1}{2}, \tfrac{2}{3}, \tfrac{3}{4}, \dots\right), \qquad \sup t = 1 . $$
Đây là một đỉnh của tầng $\omega$. Tầng sau chứa $t^\frown r$ với mỗi số hữu tỉ $r > 1$. Dãy $(1, 1 + \tfrac{1}{2}, 1 + \tfrac{1}{2} + \tfrac{1}{6}, \dots)$ các tổng riêng của $\sum 1/n!$ cũng cho một nhánh đi qua mọi tầng hữu hạn. Cận trên nhỏ nhất $e - 1$ của nó không phải là số hữu tỉ, nên không có đỉnh nào nằm trên nhánh này.
:::

Cây này có một phản xích không đếm được (@exr:gchl-special và @exr:gchl-union-antichains). Vậy nó không phải là một cây Suslin. Để tránh các phản xích không đếm được, ta cần một phép dựng tinh tế hơn nhiều.

## Từ đường thẳng đến cây và ngược lại

::: theorem thm:gchl-suslin-line (Đường thẳng và cây)
Có một đường thẳng Suslin khi và chỉ khi có một cây Suslin.
:::

Chứng minh có ba phần. Từ một đường thẳng, ta được một cây các đoạn. Sau đó ta chỉ ra rằng có thể thay một cây Suslin bằng một cây Suslin có hình dạng đều đặn. Cuối cùng, các nhánh của cây đều đặn này tạo thành một đường thẳng. Phần đầu ngắn. Ở lần đọc đầu bạn có thể dừng lại sau phần đó. @fig:gchl-line-tree cho thấy phần đầu và phần cuối.

::: figure fig:gchl-line-tree {fig=f9-gchl-line-tree width=0.95}
Bên trái: các đoạn của một đường thẳng tạo thành một cây. Một đoạn sau không chứa đầu mút nào của một đoạn trước, nên hai đoạn lồng nhau hoặc rời nhau. Bên phải: các nhánh của một cây tạo thành một đường thẳng. Hai nhánh $b$ và $b'$ tách nhau phía trên đỉnh $x$, và thứ tự của hai đỉnh kế tiếp của $x$ quyết định nhánh nào ở bên trái.
:::

::: proof
*Phần đầu: từ một đường thẳng đến một cây.* Cho $K$ là một đường thẳng Suslin. Bằng đệ quy theo $\alpha < \omega_1$, ta chọn các đoạn $I_\alpha = [a_\alpha, b_\alpha]$ với $a_\alpha < b_\alpha$. Giả sử đã chọn $I_\gamma$ với mọi $\gamma < \alpha$. Tập $E_\alpha = \{a_\gamma, b_\gamma : \gamma < \alpha\}$ đếm được. Vì $K$ không khả li, $E_\alpha$ không trù mật. Vậy có một khoảng mở khác rỗng không chứa điểm nào của $E_\alpha$. Vì $K$ trù mật, ta chọn được $a_\alpha < b_\alpha$ trong khoảng này. Vậy $I_\alpha$ không chứa đầu mút nào của một đoạn trước.

Cho $\gamma < \alpha$. Cả $a_\gamma$ lẫn $b_\gamma$ đều không thuộc $I_\alpha$. Vậy $I_\alpha$ nằm hẳn về một phía của $I_\gamma$, hoặc $a_\gamma < a_\alpha < b_\alpha < b_\gamma$. Nói bằng lời: *một đoạn sau rời với một đoạn trước, hoặc nằm trong phần trong của đoạn đó.* Cho $T = \{I_\alpha : \alpha < \omega_1\}$, và đặt $I <_T J$ nếu $J \subset I$.

*Tập $T$ là một cây.* Nếu $I_\gamma <_T I_\alpha$ thì $\gamma < \alpha$, vì một đoạn trước không nằm trong một đoạn sau. Hai đoạn ở dưới $I_\alpha$ có chung các điểm của $I_\alpha$, nên chúng so sánh được. Các đỉnh nằm dưới $I_\alpha$ tạo thành một xích, và thứ tự của chúng là thứ tự của các chỉ số. Vậy chúng được sắp thứ tự tốt.

*Không có phản xích không đếm được.* Hai đoạn không so sánh được thì rời nhau. Phần trong của chúng là các khoảng mở khác rỗng rời nhau. Vậy mỗi phản xích đếm được theo ccc.

*Không có xích không đếm được.* Giả sử có một xích không đếm được. Xích này được sắp thứ tự tốt, nên nó có một đoạn đầu $J_0 \supset J_1 \supset \dots \supset J_\xi \supset \dots$ với $\xi < \omega_1$. Cho $c_\xi$ là đầu mút trái của $J_\xi$. Khi đó $c_\xi < c_{\xi + 1}$, vì $J_{\xi + 1}$ nằm trong phần trong của $J_\xi$. Các khoảng mở $(c_\xi, c_{\xi+1})$ khác rỗng và đôi một rời nhau, và có $\aleph_1$ khoảng như vậy. Điều này trái với ccc.

*Chiều cao.* Phía dưới một đỉnh có chiều cao $\omega_1$ sẽ có một xích không đếm được. Vậy chiều cao không vượt quá $\omega_1$. Các tầng là các phản xích, nên chúng đếm được, mà $T$ không đếm được. Vậy chiều cao là $\omega_1$.
:::

Để đi theo chiều ngược lại, ta cần một cây có hình dạng tốt.

::: definition def:gchl-normal-tree (Cây chuẩn tắc)
Một cây $T$ có chiều cao $\omega_1$ là *chuẩn tắc* nếu

1. cây có đúng một đỉnh có chiều cao $0$, gọi là *gốc*, và các tầng của cây đếm được;
2. mỗi đỉnh có vô hạn đỉnh kế tiếp trực tiếp;
3. với mỗi đỉnh $x$ và mỗi tầng $T_\alpha$, $\alpha < \omega_1$, cao hơn tầng của $x$, có một đỉnh của $T_\alpha$ nằm trên $x$;
4. nếu $x$ và $y$ có cùng một chiều cao giới hạn và có cùng các đỉnh nằm dưới thì $x = y$.
:::

::: lemma lem:gchl-normal-tree (Có thể lấy cây Suslin chuẩn tắc)
Nếu có một cây Suslin thì có một cây Suslin chuẩn tắc.
:::

::: proof
Cho $T$ là một cây Suslin. Các tầng của cây đếm được.

*Bước 1: bỏ những gì không mọc tiếp.* Cho $T'$ là tập các đỉnh $x \in T$ có không đếm được đỉnh nằm trên $x$. Nếu $x \in T'$ và $y <_T x$ thì $y \in T'$. Vậy mỗi đỉnh của $T'$ có cùng chiều cao như trong $T$. Cho $x \in T'$, và cho $\alpha < \omega_1$ lớn hơn chiều cao của $x$. Tập $T \restriction (\alpha + 1)$ đếm được. Vậy có không đếm được đỉnh nằm trên $x$ có chiều cao lớn hơn $\alpha$. Tầng $T_\alpha$ chỉ có đếm được đỉnh, và mỗi đỉnh vừa nói nằm trên một đỉnh $z \in T_\alpha$ với $x <_T z$. Vậy một trong các đỉnh $z$ này có không đếm được đỉnh nằm trên nó. Ta đã tìm được $z \in T'$ nằm trên $x$ ở tầng $\alpha$. Theo cùng cách đó, $T_0$ chứa một đỉnh $x_0 \in T'$, vì $T$ không đếm được. Đặt $T^1 = \{x \in T' : x_0 \le_T x\}$. Cây này thỏa các điều kiện 1 và 3. Nó là một phần của $T$, nên nó không có xích không đếm được và không có phản xích không đếm được.

*Bước 2: giữ lại một số tầng.* Cho $x \in T^1$. Các đỉnh nằm trên $x$ trong $T^1$ không tạo thành một xích, vì một xích như vậy sẽ không đếm được. Vậy có hai đỉnh $y_0$ và $z_0$ không so sánh được nằm trên $x$. Theo cùng cách đó, có hai đỉnh $y_1$ và $z_1$ không so sánh được nằm trên $y_0$, rồi hai đỉnh $y_2$ và $z_2$ nằm trên $y_1$, và cứ thế tiếp tục. Các đỉnh $z_0, z_1, z_2, \dots$ đôi một không so sánh được. Cho $\alpha$ là một số thứ tự đếm được lớn hơn mọi chiều cao của chúng. Mỗi $z_n$ có một đỉnh nằm trên nó ở tầng $\alpha$, và các đỉnh này khác nhau. Vậy $x$ có vô hạn đỉnh nằm trên nó ở tầng $\alpha$, và do đó ở mỗi tầng sau $\alpha$. Vì $T^1 \restriction (\xi + 1)$ đếm được, có một số thứ tự $g(\xi) > \xi$ dùng chung được cho mọi đỉnh $x$ có chiều cao không vượt quá $\xi$. Đặt
$$ c_0 = 0, \qquad c_{\xi + 1} = g(c_\xi), \qquad c_\lambda = \sup_{\xi < \lambda} c_\xi \ \text{ với các số thứ tự giới hạn } \lambda < \omega_1 . $$
Cho $T^2$ là tập các đỉnh của $T^1$ có chiều cao là một $c_\xi$ nào đó. Trong $T^2$, một đỉnh như vậy có chiều cao $\xi$. Bây giờ các điều kiện 1, 2 và 3 đúng, và $T^2$ vẫn là một phần của $T$.

*Bước 3: các tầng giới hạn.* Với một số thứ tự giới hạn $\lambda$ và một đỉnh $x \in T^2$ có chiều cao $\lambda$, cho $b_x$ là tập các đỉnh nằm dưới $x$. Ta bỏ mọi đỉnh có chiều cao giới hạn, và với mỗi tập $b_x$, ta đặt một đỉnh mới $n(b_x)$ vào chỗ của mọi $x'$ có $b_{x'} = b_x$. Đỉnh mới nằm trên các đỉnh của $b_x$ còn được giữ lại, và nằm dưới mọi đỉnh trước đó nằm trên một $x'$ nào đó có $b_{x'} = b_x$. Thứ tự của hai đỉnh mới suy ra từ tính bắc cầu. Cho $T^3$ là cây mới. Một đỉnh của $T^2$ có chiều cao không phải là số thứ tự giới hạn vẫn có chiều cao cũ trong $T^3$. Vậy các điều kiện 1, 3 và 4 đúng. Điều kiện 2 đúng với $n(b_x)$, vì các đỉnh kế tiếp trực tiếp của $x$ là các đỉnh kế tiếp trực tiếp của $n(b_x)$.

*Cây $T^3$ là một cây Suslin.* Chiều cao của cây là $\omega_1$. Cho $A$ là một phản xích trong $T^3$. Ta thay mỗi đỉnh mới trong $A$ bằng một trong các đỉnh kế tiếp trực tiếp của nó. Kết quả là một phản xích có cùng lực lượng, và là một tập con của $T^2$. Vậy $A$ đếm được. Cho $B$ là một xích không đếm được trong $T^3$. Tập mọi đỉnh nằm dưới các đỉnh của $B$ cũng là một xích, và nó chứa một đỉnh ở mỗi chiều cao kế tiếp. Vậy nó cho một xích không đếm được trong $T^2$. Điều này không thể xảy ra.
:::

Chứng minh sau đây là phần cuối của chứng minh @thm:gchl-suslin-line.

::: proof
*Phần cuối: từ một cây đến một đường thẳng.* Theo @lem:gchl-normal-tree, ta có thể bắt đầu với một cây chuẩn tắc. Cho $T$ là một cây Suslin chuẩn tắc. Với mỗi đỉnh $x$, chọn một thứ tự $<_x$ đẳng cấu với $\mathbb{Q}$ trên tập các đỉnh kế tiếp trực tiếp của $x$. Tập này đếm được và vô hạn, nên chọn được như vậy. Cho $K$ là tập mọi nhánh của $T$. Mỗi nhánh đếm được, và nó không có đỉnh cuối, vì mỗi đỉnh có các đỉnh kế tiếp.

*Thứ tự.* Cho $b \ne b'$ là hai nhánh. Một nhánh là một xích tối đại, nên không nhánh nào trong hai nhánh là một tập con của nhánh kia. Vậy có một chiều cao nhỏ nhất mà tại đó chúng có hai đỉnh khác nhau. Chiều cao này không phải là $0$, vì chỉ có một gốc. Nó không phải là một số thứ tự giới hạn, vì theo điều kiện 4, các đỉnh nằm dưới xác định đỉnh đó. Vậy nó là $\zeta + 1$ với một $\zeta$ nào đó, và $b$ và $b'$ có cùng một đỉnh $x$ ở chiều cao $\zeta$. Cho $y \in b$ và $y' \in b'$ là các đỉnh tiếp theo. Đặt $b < b'$ nếu $y <_x y'$. Đây là một thứ tự từ điển, và do đó là một thứ tự tuyến tính của $K$.

*Trù mật, không có đầu mút.* Cho $b < b'$ với $x$, $y$, $y'$ như trên. Có một đỉnh kế tiếp trực tiếp $z$ của $x$ với $y <_x z <_x y'$. Tập $\{x' : x' \le_T z\}$ là một xích, và theo bổ đề Zorn, nó nằm trong một nhánh. Với mỗi đỉnh $z$, cho $K_z$ là tập các nhánh đi qua $z$. Ta đã chỉ ra rằng
$$ \emptyset \ne K_z \subseteq (b, b') . $$ {#eq:gchl-cone}
Vậy $K$ trù mật. Theo cùng cách đó, một đỉnh kế tiếp của gốc ở bên trái đỉnh kế tiếp thuộc $b$ cho một nhánh nhỏ hơn $b$, và một đỉnh ở bên phải cho một nhánh lớn hơn.

*Điều kiện ccc.* Xét một họ các khoảng mở khác rỗng rời nhau. Theo @eq:gchl-cone, với mỗi khoảng ta tìm được một đỉnh $z$ sao cho $K_z$ là một tập con khác rỗng của khoảng đó. Nếu hai trong số các đỉnh này so sánh được thì một trong hai tập $K_z$ sẽ nằm trong tập kia, và hai khoảng sẽ không rời nhau. Vậy các đỉnh này tạo thành một phản xích, và họ này đếm được.

*Không khả li.* Cho $D \subseteq K$ đếm được. Mỗi nhánh trong $D$ đếm được. Vậy có một $\alpha < \omega_1$ sao cho không nhánh nào trong $D$ có một đỉnh ở chiều cao $\alpha$. Cho $x$ là một đỉnh có chiều cao $\alpha$. Khi đó $K_x \cap D = \emptyset$. Lấy hai đỉnh kế tiếp trực tiếp $y <_x y'$ của $x$ và các nhánh $b \in K_y$, $b' \in K_{y'}$. Một nhánh ở giữa $b$ và $b'$ đi qua $x$. Vậy $(b, b')$ là một khoảng mở khác rỗng nằm trong $K_x$, và nó không chứa điểm nào của $D$. Vậy $D$ không trù mật, và $K$ là một đường thẳng Suslin.
:::

## Nguyên lý kim cương cho một cây Suslin

Ta dựng một cây trong $\omega_1$ bước. Các tầng của cây phải đếm được, và mỗi phản xích phải mãi mãi đếm được. Có $2^{\aleph_1}$ phản xích có thể xuất hiện. Nếu ở một bước giới hạn $\alpha$, ta gặp một phản xích là tối đại cho đến lúc đó, ta có thể *niêm phong* nó. Để làm điều này, ta chọn các đỉnh của tầng $\alpha$ sao cho mỗi đỉnh nằm trên một phần tử của phản xích. Khi đó mọi đỉnh sau này cũng nằm trên một phần tử của phản xích, và không thể thêm gì vào phản xích này nữa. Nguyên lý $\Diamond$ cho ta biết ở mỗi bước nên niêm phong phản xích nào. @fig:gchl-seal cho thấy một bước như vậy.

::: figure fig:gchl-seal {fig=f9-gchl-seal width=0.95}
Bước giới hạn $\alpha$. Phỏng đoán $A_\alpha$ là một phản xích tối đại của phần cây ở dưới $\alpha$ (các vòng tròn). Với mỗi đỉnh $x$, ta chọn một nhánh đi qua $x$ và chứa một vòng tròn, rồi đặt một đỉnh mới lên trên nhánh đó. Mọi đỉnh sau này nằm trên tầng $\alpha$, nên chúng nằm trên một vòng tròn.
:::

::: lemma lem:gchl-chain-antichain (Các xích cho các phản xích)
Cho $T$ là một cây có chiều cao $\omega_1$ mà trong đó mỗi đỉnh có ít nhất là hai đỉnh kế tiếp trực tiếp. Nếu $T$ không có phản xích không đếm được thì $T$ không có xích không đếm được.
:::

::: proof
Cho $B$ là một xích không đếm được. Nếu ta thêm mọi đỉnh nằm dưới các đỉnh của $B$ thì $B$ vẫn là một xích. Vậy ta có thể giả sử rằng $B$ có một đỉnh trên mỗi tầng. Với mỗi $x \in B$, cho $z_x$ là một đỉnh kế tiếp trực tiếp của $x$ không thuộc $B$. Cho $x <_T x'$ thuộc $B$. Nếu $z_x$ và $z_{x'}$ so sánh được thì $z_x <_T z_{x'}$, vì chiều cao của $z_x$ nhỏ hơn. Các đỉnh nằm dưới $z_{x'}$ là $x'$ và các đỉnh nằm dưới $x'$. Vậy $z_x \le_T x'$, và khi đó $z_x \in B$. Điều này sai. Vậy $\{z_x : x \in B\}$ là một phản xích không đếm được.
:::

::: theorem thm:gchl-suslin-tree (Jensen)
Nếu $\Diamond$ đúng thì có một cây Suslin.
:::

::: proof
Cho $(A_\alpha : \alpha < \omega_1)$ là một dãy kim cương. Các đỉnh của cây là các số thứ tự đếm được. Tầng $T_\alpha$ là tập $\{\omega \cdot \alpha + n : n \in \omega\}$. Vậy $T \restriction \alpha = \omega \cdot \alpha$ nếu xem như các tập, và ta phải định nghĩa thứ tự. Ta làm điều này lần lượt từng tầng, và giữ điều kiện sau.

- (E) Nếu $x \in T_\beta$ và $\beta < \alpha$ thì có một đỉnh nằm trên $x$ ở tầng $T_\alpha$.

*Bước kế tiếp.* Chia tập vô hạn $T_{\alpha + 1}$ thành vô hạn phần vô hạn, mỗi phần ứng với một đỉnh $x \in T_\alpha$. Đặt các đỉnh của phần ứng với $x$ nằm trên $x$ và trên mọi đỉnh nằm dưới $x$. Điều kiện (E) đúng với $\alpha + 1$.

*Bước giới hạn.* Cho $\alpha$ là một số thứ tự giới hạn đếm được. Thứ tự trên $T \restriction \alpha$ đã biết. Ta nói rằng ta ở trong *trường hợp niêm phong* nếu $A_\alpha \subseteq T \restriction \alpha$ và $A_\alpha$ là một phản xích tối đại trong cây $T \restriction \alpha$. Với mỗi $x \in T \restriction \alpha$, ta chọn một nhánh đồng cuối $b_x$ của $T \restriction \alpha$ với $x \in b_x$, như sau. Trong trường hợp niêm phong, có một $a \in A_\alpha$ so sánh được với $x$, vì $A_\alpha$ tối đại. Cho $y_0$ là đỉnh lớn hơn trong hai đỉnh $x$ và $a$. Trong trường hợp còn lại, đặt $y_0 = x$. Chọn các số thứ tự $\alpha_1 < \alpha_2 < \dots$ có cận trên nhỏ nhất là $\alpha$, tất cả đều lớn hơn chiều cao của $y_0$. Theo (E), có các đỉnh $y_0 <_T y_1 <_T y_2 <_T \dots$ với $y_n \in T_{\alpha_n}$ khi $n \ge 1$. Cho $b_x$ là tập mọi đỉnh $z \le_T y_n$ với một $n$ nào đó. Đây là một xích có đỉnh trên mỗi tầng ở dưới $\alpha$.

Tập $T \restriction \alpha = \omega \cdot \alpha$ đếm được. Viết các phần tử của tập này thành một danh sách không lặp lại $x_0, x_1, x_2, \dots$, và đặt đỉnh $\omega \cdot \alpha + n$ nằm trên mọi đỉnh của $b_{x_n}$. Điều này cho (E) với $\alpha$.

*Sau một bước niêm phong.* Trong trường hợp niêm phong, mỗi đỉnh của $T_\alpha$ nằm trên một phần tử của $A_\alpha$. Mỗi đỉnh có chiều cao lớn hơn $\alpha$ nằm trên một đỉnh của $T_\alpha$. Vậy *mỗi đỉnh có chiều cao ít nhất là $\alpha$ nằm trên một phần tử của $A_\alpha$*, dù sau này ta làm gì đi nữa.

*Không có phản xích không đếm được.* Cây có chiều cao $\omega_1$. Cho $A$ là một phản xích trong $T$. Theo bổ đề Zorn, nó nằm trong một phản xích tối đại, nên ta có thể giả sử $A$ tối đại. Với $x \in \omega_1$, cho $h(x)$ là $a \in A$ nhỏ nhất so sánh được với $x$. Cho $C$ là tập các số thứ tự giới hạn $\alpha < \omega_1$ với $\omega \cdot \alpha = \alpha$ và $h(x) < \alpha$ với mỗi $x < \alpha$.

*Tập $C$ là một tập club.* Tập này đóng, vì cả hai điều kiện đều giữ được khi lấy giới hạn. Cho $\gamma_0 < \omega_1$. Chọn $\gamma_{n + 1} < \omega_1$ lớn hơn $\omega \cdot \gamma_n$ và lớn hơn $h(x)$ với mỗi $x < \gamma_n$, và $\gamma_{n+1} > \gamma_n$. Chọn được như vậy, vì một tập đếm được các số thứ tự đếm được có một cận trên đếm được. Khi đó $\sup_n \gamma_n$ thuộc $C$. Vậy $C$ không bị chặn.

Cho $\alpha \in C$. Khi đó $T \restriction \alpha = \omega \cdot \alpha = \alpha$. Tập $A \cap \alpha$ là một phản xích trong $T \restriction \alpha$, và mỗi $x \in T \restriction \alpha$ so sánh được với $h(x) \in A \cap \alpha$. Vậy $A \cap \alpha$ là một phản xích *tối đại* trong $T \restriction \alpha$.

Vì các chỗ mà $A$ bị bắt tạo thành một tập dừng, có một $\alpha \in C$ với $A \cap \alpha = A_\alpha$. Ở bước này, ta đã ở trong trường hợp niêm phong. Vậy mỗi đỉnh có chiều cao ít nhất là $\alpha$ nằm trên một phần tử của $A \cap \alpha$. Nếu $A$ có một phần tử $a \ge \alpha$ thì $a$ có chiều cao ít nhất là $\alpha$, và nó nằm trên một phần tử khác của $A$. Nhưng $A$ là một phản xích. Vậy $A = A \cap \alpha$ đếm được.

*Không có xích không đếm được.* Đây là @lem:gchl-chain-antichain.
:::

::: corollary cor:gchl-suslin-in-l (Giả thuyết Suslin sai trong L)
Nếu $\mathbf{V} = \mathbf{L}$ thì có một đường thẳng Suslin. Vậy nếu ZF phi mâu thuẫn thì ZFC không chứng minh SH.
:::

::: proof
Phát biểu thứ nhất suy ra từ @thm:gchl-diamond, @thm:gchl-suslin-tree và @thm:gchl-suslin-line. Phát biểu thứ hai suy ra từ phát biểu thứ nhất và @thm:gchl-consistency.
:::

Còn SH thì có phi mâu thuẫn không? Có, và điều này cần đến phương pháp forcing. S. Tennenbaum, và độc lập với ông là T. Jech, lần đầu dùng phương pháp forcing để có một cây Suslin [@tennenbaum1968; @jech1967]. Sau đó R. Solovay và Tennenbaum tìm được một mô hình mà trong đó không có cây Suslin nào [@solovaytennenbaum1971]. Mục 7.6 xem một cây Suslin như một poset, và Chương 9 dựng một mô hình không có cây Suslin.

::: check chk:gchl-suslin
1. Cho $T$ là cây các dãy hữu hạn gồm các số không và số một. Tìm chiều cao của cây. Tìm một phản xích vô hạn và một nhánh đồng cuối.
2. Vì sao một cây Suslin không thể có $\aleph_1$ đỉnh trên một tầng?
3. Chứng minh của @thm:gchl-suslin-tree dùng ở đâu việc $\Diamond$ phỏng đoán đúng trên một tập dừng, chứ không chỉ tại một chỗ?
4. Trong chứng minh đi từ một đường thẳng đến một cây, vì sao ta lấy các đoạn tránh mọi đầu mút trước đó?
:::
