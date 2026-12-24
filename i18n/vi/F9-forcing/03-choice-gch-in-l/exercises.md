---
title: "Bài tập"
source: content/F9-forcing/03-choice-gch-in-l/exercises.md
source_hash: "221b1037"
translator: agent
reviewed_by: ""
---

::: exercise exr:gchl-order-v3 {level=1}
Sắp thứ tự bốn phần tử $0, 1, \{1\}, 2$ của $V_3 = L_3$ theo $<_{\mathbf{L}}$. Hai phần tử đầu thì dễ. Với $\{1\}$ và $2$, bạn cần các mã đầu tiên. Dùng cách mã hóa của @sec:absm-recursion: $(0, i, j)$ cho $x_i \in x_j$ và $(1, i, j)$ cho $x_i = x_j$, với $(a, b, c) = ((a, b), c)$. Tính $\#(1, 1, 0)$ và $\#(1, 1, 1)$, rồi xét mọi mã có số nhỏ hơn.
:::

::: exercise exr:gchl-contains-omega-one {level=1}
Giả sử $\mathbf{V} = \mathbf{L}$. Cho $X \preccurlyeq L_{\omega_2}$ với $\omega_1 \subseteq X$ và $|X| = \aleph_1$. Ảnh của $X$ qua phép co là gì? Phép co làm gì với $\omega_1$ và với một tập con $A \in X$ của $\omega_1$? Chỉ ra rằng $X$ bắc cầu.
:::

::: exercise exr:gchl-subsets-omega-one {level=1}
Chỉ ra rằng trong $\mathbf{L}$ có đúng $\omega_2$ tập con của $\omega_1$. Có bao nhiêu hàm từ $\omega_1$ vào $\omega_1$ trong $\mathbf{L}$? Ở đây $\omega_1$ và $\omega_2$ được hiểu theo nghĩa của $\mathbf{L}$.
:::

::: exercise exr:gchl-konig {level=1}
Cho $T$ là một cây có chiều cao $\omega$ với các tầng hữu hạn khác rỗng. Chứng minh rằng $T$ có một nhánh đồng cuối. Chứng minh của bạn hỏng ở chỗ nào với một cây có chiều cao $\omega_1$ và các tầng đếm được?
:::

::: exercise exr:gchl-l-omega-one {level=2}
Giả sử $\mathbf{V} = \mathbf{L}$. Chỉ ra rằng mọi tiên đề của ZFC, trừ tiên đề tập lũy thừa, đúng trong $L_{\omega_1}$, và tiên đề tập lũy thừa sai trong đó. Câu “mỗi tập đều đếm được” có đúng trong $L_{\omega_1}$ không?
:::

::: exercise exr:gchl-reals-order-type {level=2}
Giả sử $\mathbf{V} = \mathbf{L}$. Chỉ ra rằng kiểu thứ tự của $<_{\mathbf{L}}$ trên $\mathcal{P}(\omega)$ là $\omega_1$. Kiểu thứ tự của $<_{\mathbf{L}}$ trên $L_{\omega_1}$ là gì, và trên $\mathcal{P}(\omega_1)$ là gì?
:::

::: exercise exr:gchl-diamond-functions {level=2}
Giả sử $\Diamond$ đúng. Chỉ ra rằng có các hàm $f_\alpha : \alpha \to \alpha$ với $\alpha < \omega_1$ sao cho với mỗi hàm $f : \omega_1 \to \omega_1$, tập $\{\alpha : f \restriction \alpha = f_\alpha\}$ là một tập dừng. Dùng một song ánh từ $\omega_1 \times \omega_1$ lên $\omega_1$ và tập club các điểm đóng của song ánh này.
:::

::: exercise exr:gchl-diamond-injection {level=2}
Cho $(A_\alpha : \alpha < \omega_1)$ là một dãy kim cương. Định nghĩa một đơn ánh từ $\mathcal{P}(\omega)$ vào $\omega_1$ bằng một công thức chỉ dùng dãy này. Sau đó chỉ ra rằng với mỗi $x \subseteq \omega$, tập các $\alpha$ với $A_\alpha = x$ là một tập dừng. Vậy một dãy kim cương cho $\aleph_1$ tập dừng đôi một rời nhau.
:::

::: exercise exr:gchl-suslin-is-aronszajn {level=2}
Chứng minh rằng mỗi cây Suslin là một cây Aronszajn. Sau đó chỉ ra rằng một cây có chiều cao $\omega_1$ với các tầng đếm được có một xích không đếm được khi và chỉ khi nó có một nhánh đồng cuối.
:::

::: exercise exr:gchl-dense-orders {level=2}
Cho $K$ là một thứ tự tuyến tính trù mật khác rỗng, không có đầu mút, và có một tập con trù mật đếm được.

1. Chỉ ra rằng $K$ đẳng cấu với $\mathbb{Q}$ nếu $K$ đếm được.
2. Chỉ ra rằng $K$ đẳng cấu với $\mathbb{R}$ nếu $K$ đầy đủ, tức là mỗi tập con khác rỗng có một cận trên thì có một cận trên nhỏ nhất.
3. Cho một ví dụ về một thứ tự $K$ như vậy mà không đẳng cấu với thứ tự nào trong hai thứ tự trên.
:::

::: exercise exr:gchl-special {level=2}
Cho $T$ là cây Aronszajn trong chứng minh của @thm:gchl-aronszajn. Chỉ ra rằng $T$ là hợp của đếm được phản xích. Hãy xét số $\sup s$.
:::

::: exercise exr:gchl-union-antichains {level=2}
Cho $T$ là một cây có chiều cao $\omega_1$ và là hợp của đếm được phản xích. Chỉ ra rằng $T$ không có xích không đếm được, và $T$ không phải là một cây Suslin.
:::

::: exercise exr:gchl-first-sixteen {level=2 compute=true}
Tính 16 tập đầu tiên theo thứ tự của @alg:gchl-order với danh sách ngắn, bằng tay với tám tập đầu và bằng gói `examples/F9/diamond` với tất cả. Sau đó đặt công thức $x_1 \in x_0$ vào trước danh sách ngắn. Bây giờ tập nào là tập mới đầu tiên trong $L_3$, và tập nào là tập mới đầu tiên trong $L_4$?
:::

::: exercise exr:gchl-guesses-lean {level=2 lean=true}
Chứng minh trong Lean: nếu một danh sách có $\aleph_1$ mục chứa mỗi tập số tự nhiên thì bản số của continuum là $\aleph_1$. Đây là bước cuối của @prop:gchl-diamond-ch. Phát biểu điều này với một kiểu chỉ số `I` có `#I = ℵ₁` và một hàm `A : I → Set ℕ` sao cho mỗi `x : Set ℕ` là một `A i` nào đó.
:::

::: exercise exr:gchl-omega-one-inaccessible {level=3}
Giả sử với một số thực $a$, số $\omega_1$ không phải là một bản số không đạt tới được trong $\mathbf{L}[a]$. Chứng minh rằng có một số thực $b$ với $\omega_1^{\mathbf{L}[b]} = \omega_1$. Trước hết, dùng GCH trong $\mathbf{L}[a]$ để chỉ ra rằng trong $\mathbf{L}[a]$, số $\omega_1$ là bản số kế tiếp của một bản số $\mu$ nào đó của $\mathbf{L}[a]$. Sau đó mã hóa một hàm từ $\omega$ lên $\mu$ vào $b$.
:::

::: exercise exr:gchl-diamond-stationary {level=3}
Cho $S \subseteq \omega_1$ là một tập dừng. Nguyên lý $\Diamond_S$ nói rằng có các tập $A_\alpha \subseteq \alpha$ với $\alpha \in S$ sao cho $\{\alpha \in S : A \cap \alpha = A_\alpha\}$ là một tập dừng với mỗi $A \subseteq \omega_1$. Chứng minh $\Diamond_S$ với giả thiết $\mathbf{V} = \mathbf{L}$. Chỉ một mô hình con đếm được $X$ là không đủ, vì ta cần $X \cap \omega_1 \in S$.
:::

::: exercise exr:gchl-rigid-suslin {level=3}
Một cây là *cứng* nếu ánh xạ đồng nhất là tự đẳng cấu duy nhất của nó. Sửa chứng minh của @thm:gchl-suslin-tree và dựng từ $\Diamond$ một cây Suslin cứng. Cho dãy phỏng đoán cả các hàm lẫn các phản xích. Ở một bước giới hạn, phỏng đoán có thể là một tự đẳng cấu $f$ của $T \restriction \alpha$ khác ánh xạ đồng nhất. Khi đó chọn các nhánh sao cho một nhánh $b$ nào đó có một đỉnh ở trên, còn ảnh $f[b]$ của nó thì không.
:::

::: exercise exr:gchl-kurepa {level=4 source=jech2003}
Một *cây Kurepa* là một cây có chiều cao $\omega_1$ với các tầng đếm được và có ít nhất là $\aleph_2$ nhánh đồng cuối. Giả sử $\mathbf{V} = \mathbf{L}$. Bài tập này chứng minh định lý của Solovay rằng có một cây Kurepa.

1. Với $\alpha < \omega_1$, cho $f(\alpha)$ là $\gamma > \alpha$ nhỏ nhất với $L_\gamma \preccurlyeq L_{\omega_1}$. Chỉ ra rằng $f(\alpha)$ tồn tại.
2. Cho $\mathcal{F}$ là tập mọi $B \subseteq \omega_1$ với $B \cap \alpha \in L_{f(\alpha)}$ cho mỗi $\alpha < \omega_1$. Cho $T$ là tập mọi cặp $(\alpha, B \cap \alpha)$ với $B \in \mathcal{F}$ và $\alpha < \omega_1$, có thứ tự $(\alpha, y) \le (\alpha', y')$ nếu $\alpha \le \alpha'$ và $y = y' \cap \alpha$. Chỉ ra rằng $T$ là một cây có chiều cao $\omega_1$ với các tầng đếm được, và các $B \in \mathcal{F}$ khác nhau cho các nhánh đồng cuối khác nhau.
3. Giả sử $|\mathcal{F}| \le \aleph_1$. Cho $(B_\xi : \xi < \omega_1)$ là danh sách đầu tiên liệt kê mọi phần tử của $\mathcal{F}$ theo thứ tự $<_{\mathbf{L}}$. Chỉ ra rằng danh sách này là một phần tử của mỗi $X \preccurlyeq L_{\omega_2}$.
4. Cho $X_0$ là mô hình con sơ cấp nhỏ nhất của $L_{\omega_2}$, và đặt $\alpha_\nu = X_\nu \cap \omega_1$. Cho $X_{\nu + 1}$ là mô hình con sơ cấp nhỏ nhất với $X_\nu \cup \{\alpha_\nu\} \subseteq X_{\nu + 1}$, và lấy hợp tại các số thứ tự giới hạn. Đặt $B = \{\alpha_\nu : \nu < \omega_1, \ \alpha_\nu \notin B_\nu\}$. Chỉ ra rằng $B$ không có trong danh sách.
5. Cho $L_\beta$ là ảnh của $X_\nu$ qua phép co. Chỉ ra rằng $\beta < f(\alpha_\nu)$: so sánh những gì $L_\beta$ và $L_{f(\alpha_\nu)}$ nói về lực lượng của $\alpha_\nu$. Sau đó chỉ ra rằng $B \cap \alpha_\nu \in L_{f(\alpha_\nu)}$.
6. Chỉ ra rằng $B \in \mathcal{F}$, và kết thúc chứng minh.
:::

## Cùng trao đổi

- *Giải thích cho một người bạn.* Một số thực có thể được định nghĩa nhờ dùng $\omega_5$. Dùng @fig:gchl-real để giải thích vì sao số thực đó vẫn thuộc một tầng đếm được của $\mathbf{L}$. Đừng dùng từ “sơ cấp”.
- Câu $\mathbf{V} = \mathbf{L}$ đúng, sai, hay không đúng cũng không sai? Điều gì có thể được xem là một lý do?
- *Dạy lại.* Hai bạn cùng lớp chơi trò chơi phỏng đoán của Mục 3.9 với $n = 4$. Một bạn viết bốn phỏng đoán, và bạn kia tìm một tập thoát được. Sau đó hãy hỏi: điều gì thay đổi nếu trò chơi tiếp tục đến chỗ $\omega$?
- Dự án: viết một chương trình vẽ bốn tầng đầu tiên của một cây các dãy tăng gồm những số hữu tỉ có mẫu số không vượt quá 6. Chương trình chọn các đỉnh của tầng tiếp theo như thế nào?
