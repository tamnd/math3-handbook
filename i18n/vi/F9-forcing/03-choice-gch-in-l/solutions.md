---
title: "Lời giải"
source: content/F9-forcing/03-choice-gch-in-l/solutions.md
source_hash: "b5a80c08"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gchl-opening
1. Không. Một tầng $L_\alpha$ như vậy đếm được. Với giả thiết $\mathbf{V} = \mathbf{L}$, mọi số thực đều thuộc $\mathbf{L}$, nên có không đếm được số thực trong $\mathbf{L}$.
2. Nhiều nhất là $\aleph_1$, vì $|L_{\omega_1}| = \aleph_1$. Theo @sec:gchl-gch, tầng này chứa đúng $\aleph_1$ số thực nếu $\mathbf{V} = \mathbf{L}$.
3. Phải đếm cả các tham số. Chúng là các phần tử của tập đếm được $L_\omega$, nên chỉ có đếm được dãy hữu hạn các tham số. Tổng cộng có đếm được cặp gồm một công thức và một dãy.
:::

::: answer chk:gchl-order
1. Phần tử đầu tiên là $0$, phần tử duy nhất của $L_1$. Phần tử thứ hai là $1 = \{0\}$, phần tử mới duy nhất của $L_2$. Phần tử thứ ba là $\{1\}$, như @exr:gchl-order-v3 chỉ ra.
2. Trong trường hợp 4, và khi chọn $a_x$. Các tham số là các phần tử của $L_\alpha$, và các dãy tham số được so sánh theo $<_\alpha$.
3. Tập này là một tập con, vì mọi $z <_{\mathbf{L}} x$ đều thuộc $L_{\alpha + 1}$. Nó không phải lúc nào cũng là một phần tử. Nếu $x$ không phải là tập mới đầu tiên của tầng của nó thì $\{z : z <_{\mathbf{L}} x\}$ chứa một tập không thuộc $L_\alpha$. Mà một phần tử của $L_{\alpha + 1}$ là một tập con của $L_\alpha$.
4. Không. Số của một mã tăng theo số của các phần của mã một cách phức tạp. Các chứng minh chỉ cần thứ tự của các mã là một thứ tự tốt và tuyệt đối.
:::

::: answer chk:gchl-condensation
1. Các số thứ tự của $X$ nhỏ hơn $\omega_1 + 5$ là các số thứ tự nhỏ hơn $\alpha$, cùng với $\omega_1, \dots, \omega_1 + 4$. Vậy $\pi(\omega_1 + 5) = \alpha + 5$. Các số thứ tự của $X$ từ $\omega_1$ đến trước $\omega_1 \cdot 2$ là các số $\omega_1 + \gamma$ với $\gamma \in X \cap \omega_1$. Vậy $\pi(\omega_1 \cdot 2) = \alpha + \alpha = \alpha \cdot 2$.
2. Không, vì $\omega_1 \not\subseteq \{\omega_1\}$. Phần 2 không nói gì về $\omega_1$. Thật ra $\pi$ dời nó.
3. Mỗi phần tử của $L_{\omega_1}$ đếm được, nên nếu nó thuộc $X$ thì nó là một tập con của $X$. Vậy $X$ bắc cầu, phép co là ánh xạ đồng nhất, và $X = L_\beta$ với một $\beta$ đếm được.
4. Không. Ảnh qua phép co đếm được, còn $V_\beta$ không đếm được với mỗi $\beta > \omega$. Ảnh này chứa $\omega + 1$, nên nó cũng không phải là $V_\beta$ với $\beta \le \omega$.
:::

::: answer chk:gchl-gch
1. Ở cuối: $|\beta| = \kappa$ cho $\beta < \kappa^+$ với một bản số $\kappa$. Với $\omega + \omega$, lập luận dùng được với $X$ có lực lượng $\aleph_0$, và nó cho tầng $\omega_1 = |\omega + \omega|^+$.
2. Khi đó $\pi(A)$ không được định nghĩa, và ta không biết thêm gì về $A$. Ảnh qua phép co vẫn là một tầng, nhưng $A$ không nhất thiết thuộc tầng đó.
3. Một hàm từ $\omega$ vào $\omega$ là một tập con của $\omega \times \omega$, và tập này trở thành một tập bắc cầu đếm được sau khi ta thêm các phần của các cặp. Theo lập luận sau @ex:gchl-powers, mọi hàm như vậy thuộc $L_{\omega_1}$.
4. Ta chỉ biết rằng $\sigma$ đúng trong $L_\delta$. Số thứ tự $\delta$ đến từ sự phản chiếu, và nó có thể có cỡ bất kỳ. Ta cần một tầng với $A \in L_\delta$, và trước khi có chứng minh, ta không có một cận nào cho tầng này.
:::

::: answer chk:gchl-consistency
1. Khi đó ZF mâu thuẫn, theo @thm:gchl-consistency. Chứng minh của định lý còn biến mâu thuẫn này thành một mâu thuẫn trong ZF.
2. Chứng minh làm việc với các chứng minh, không phải với các mô hình. Nó dùng việc ZF chứng minh sự tương đối hóa của mỗi tiên đề về lớp $\mathbf{L}$.
3. Không. Một bản số của $\mathbf{L}$ có thể đếm được trong $\mathbf{V}$. Nếu ta dùng phương pháp forcing làm sụp $\kappa$ thì $\kappa$ vẫn không đạt tới được trong $\mathbf{L}$, vì $\mathbf{L}$ không thay đổi.
4. Phần “giới hạn”. Bản số $\omega$ nhỏ hơn $\omega_1$, và không có bản số nào ở giữa chúng. Trong $\mathbf{L}$, bản số $\omega_1$ của $\mathbf{V}$ có thể là một bản số giới hạn, nhưng không nhất thiết như vậy.
:::

::: answer chk:gchl-diamond
1. Có. Một tập dừng vẫn là một tập dừng nếu ta bỏ đi hữu hạn điểm, vì nó có giao khác rỗng với tập club mọi số thứ tự lớn hơn. Các số thứ tự kế tiếp cũng có thể thay đổi: các số thứ tự giới hạn tạo thành một tập club, nên các chỗ giới hạn mà tại đó $A$ bị bắt vẫn tạo thành một tập dừng.
2. Mô hình đếm được nói về *cặp* $(A, C)$ đầu tiên. Phỏng đoán $A_\alpha$ phải là ảnh của $A$, và $A$ đã được chọn cùng với một tập club. Các tập $C_\alpha$ không phải là phỏng đoán, và cuối cùng ta quên chúng.
3. Có. Chứng minh của @prop:gchl-diamond-ch chỉ dùng một chỗ $\alpha \ge \omega$ cho mỗi số thực.
4. Trong định nghĩa của dãy, ta chỉ lấy cặp đầu tiên tại các số thứ tự giới hạn. Tập club trong $\alpha$ cũng chỉ được định nghĩa với các số thứ tự giới hạn. Số thứ tự $X \cap \omega_1$ luôn là một số thứ tự giới hạn.
:::

::: answer chk:gchl-suslin
1. Chiều cao là $\omega$, vì các độ dài là các số tự nhiên. Các dãy $1, 01, 001, 0001, \dots$ tạo thành một phản xích vô hạn. Các đoạn đầu của $000\dots$ tạo thành một nhánh đồng cuối.
2. Tầng đó sẽ là một phản xích không đếm được.
3. Phỏng đoán tại $\alpha$ chỉ có ích nếu $A \cap \alpha$ là một phản xích tối đại ở phía dưới $\alpha$ và $T \restriction \alpha = \alpha$. Điều này đúng với $\alpha$ thuộc tập club $C$. Một tập dừng các chỗ có giao khác rỗng với $C$, còn một chỗ duy nhất thì không nhất thiết thuộc $C$.
4. Nếu $I_\alpha$ chứa một đầu mút của $I_\gamma$ thì hai đoạn có thể gối lên nhau mà không đoạn nào nằm trong đoạn kia. Khi đó thứ tự theo quan hệ bao hàm sẽ không cho một cây. Vì ta tránh các đầu mút, đoạn sau nằm trong đoạn trước hoặc rời với đoạn trước.
:::

::: answer chk:gchl-relative
1. Tập $X \cap \omega_1 = \alpha$ là một số thứ tự, nên $\pi(A) = A \cap \alpha$ chỉ phụ thuộc vào $A$ và $\alpha$. Với $A \subseteq \omega_2$, ảnh $\pi(A)$ phụ thuộc vào toàn bộ $X \cap \omega_2$, và có quá nhiều khả năng cho tập này.
2. Với $\alpha \ge \omega$, ta có $a \cap \alpha = a$. Vậy các số thực của $\mathbf{L}[a]$ thuộc $\bigcup_\beta L_\beta[a] = L_\gamma[a]$ với $\gamma = \omega_1^{\mathbf{L}[a]}$.
3. Không. Đó là số thứ tự không đếm được đầu tiên của $\mathbf{L}[a]$. Nếu nó nhỏ hơn $\omega_1$ thì nó đếm được trong $\mathbf{V}$, và không phải là một bản số.
4. Ta có $\mathbf{L}[b] \subseteq \mathbf{L}[a]$, nên mỗi số thứ tự đếm được trong $\mathbf{L}[b]$ cũng đếm được trong $\mathbf{L}[a]$. Vậy $\omega_1^{\mathbf{L}[b]} \le \omega_1^{\mathbf{L}[a]}$.
:::

::: answer chk:gchl-computing
1. Đó là tập mới đầu tiên của $L_5$ có một phần tử. Các phần tử của $L_4 \setminus L_3$ bắt đầu với mã 4, nên đó là tập có phần tử duy nhất mang mã 4. Mã của nó là $2^4 = 16$.
2. Công thức này định nghĩa $\{1\}$, một tập có một phần tử. Công thức $E_1$ đã định nghĩa tập này với tham số $1$, nên dãy đó không cho gì mới.
3. Ta có $k - 1 \in A_k$ với mỗi $k$. Vậy $A = \emptyset$.
4. Với mỗi $n \ge 1$. Tại chỗ $k = 1$ chỉ có hai tập con, $\emptyset$ và $\{0\}$. Nếu ta phỏng đoán cả hai thì mỗi tập đều bị bắt tại đó.
:::

## Bài tập

::: solution exr:gchl-order-v3
Ta có $L_1 = \{0\}$ và $L_2 = \{0, 1\}$, nên $0$ đứng thứ nhất và $1$ đứng thứ hai. Hai tập $\{1\}$ và $2$ mới trong $L_3$, nên ta cần các mã đầu tiên trên $L_2$.

Các số của $0$, $1$, $2$ là $0$, $1$, $3$. Ta có $(1, 1) = \{\{1\}\}$. Số của $\{1\}$ là $2^1 = 2$, nên $\#(1, 1) = 2^2 = 4$. Khi đó $(1, 1, 0) = \{\{(1,1)\}, \{(1,1), 0\}\}$ có số $2^{16} + 2^{17}$, vì $\#\{(1,1)\} = 2^4 = 16$ và $\#\{(1,1), 0\} = 16 + 1 = 17$. Theo cùng cách đó, $\#(1, 1, 1) = 2^{16} + 2^{18}$.

*Các mã nhỏ hơn.* Một mã là một cặp $(u, v)$ có số $2^{2^{\#u}} + 2^{2^{\#u} + 2^{\#v}}$ với $u \ne v$. Với các mã $(0, 0, j)$, ta có $u = (0, 0) = \{\{0\}\}$ và $\#u = 2$. Các cặp khác $(k, i)$ với $k \le 1$ có các số $\#(0, 1) = 10$, $\#(1, 0) = 12$, $\#(1, 1) = 4$, và các số lớn hơn khi $i \ge 2$. Các mã $(2, \varphi)$, $(3, \varphi, \psi)$ và $(4, i, \varphi)$ chứa $\varphi$ trong một bộ. Vì $\#\varphi \ge 48$ với mỗi mã, số của các mã này ít nhất là $2^{2^{48}}$. Vậy các mã có số nhỏ hơn $\#(1, 1, 0)$ là một số mã trong các mã $(0, 0, j)$. Chúng nói rằng $x_0 \in x_j$. Với $j = 0$, chúng định nghĩa $\emptyset$. Với $j \ge 1$, chúng định nghĩa một tập con của $L_2$, và tập con này chính là giá trị của $x_j$. Không tập nào trong số này là mới.

*Hai tập còn lại.* Mã $(1, 1, 0)$ nói rằng $x_1 = x_0$. Với $a_1 = 1$, nó định nghĩa $\{1\}$. Mã này chỉ định nghĩa các tập có một phần tử, nên nó không định nghĩa $2$. Mã của $\{1\}$ là $(1, 1, 0)$, và mã đầu tiên của $2$ lớn hơn. (Đó là $(1, 1, 1)$, mã này nói rằng $x_1 = x_1$.) Vậy thứ tự là $0, 1, \{1\}, 2$.
:::

::: solution exr:gchl-contains-omega-one
Cho $y \in X$ khác rỗng. Trong $L_{\omega_2} = H(\omega_2)$ có một hàm từ $\omega_1$ lên $y$, vì $|y| \le \aleph_1$. Vậy có một hàm $f$ như thế thuộc $X$, vì $\omega_1$ định nghĩa được. Với mỗi $\gamma < \omega_1$, ta có $\gamma \in X$, nên $f(\gamma) \in X$. Vậy $y \subseteq X$, và $X$ bắc cầu.

Phép co của một tập bắc cầu là ánh xạ đồng nhất. Theo @thm:gchl-condensation, $X = L_\beta$. Ở đây $\beta$ là một số thứ tự giới hạn với $\omega_1 < \beta < \omega_2$, vì $|X| = \aleph_1$. Phép co không dời $\omega_1$ và cũng không dời một tập con $A \in X$ của $\omega_1$.
:::

::: solution exr:gchl-subsets-omega-one
Trong $\mathbf{L}$ ta có GCH (@thm:gchl-gch). Vậy $2^{\aleph_1} = \aleph_2$, và trong $\mathbf{L}$ có một song ánh từ $\omega_2$ lên tập các tập con của $\omega_1$. Số các hàm là $\aleph_1^{\aleph_1} = 2^{\aleph_1} = \aleph_2$: mỗi hàm là một tập con của $\omega_1 \times \omega_1$, và mỗi tập con của $\omega_1$ có một hàm đặc trưng.
:::

::: solution exr:gchl-konig
Ta gọi một đỉnh là *tốt* nếu nó có các đỉnh nằm trên nó ở vô hạn tầng. Tầng $T_0$ hữu hạn, và mỗi đỉnh bằng một đỉnh của $T_0$ hoặc nằm trên một đỉnh của $T_0$. Vậy có một đỉnh $x_0 \in T_0$ tốt. Nếu $x_n \in T_n$ tốt thì nó có hữu hạn đỉnh kế tiếp ở tầng $n + 1$, và mỗi đỉnh nằm trên $x_n$ bằng một trong các đỉnh kế tiếp này hoặc nằm trên một đỉnh trong số đó. Vậy một trong các đỉnh kế tiếp này tốt. Cho $x_{n + 1}$ là đỉnh đó. Tập $\{x_0, x_1, \dots\}$ là một xích có đỉnh trên mỗi tầng.

Với chiều cao $\omega_1$, bước từ $x_n$ đến $x_{n+1}$ vẫn dùng được: trong số đếm được đỉnh, có một đỉnh mà phía trên nó có không đếm được đỉnh. Nhưng ở tầng $\omega$, ta có một xích $x_0 <_T x_1 <_T \dots$, và không nhất thiết có một đỉnh nằm trên tất cả các đỉnh này. Chứng minh hỏng ở các bước giới hạn.
:::

::: solution exr:gchl-l-omega-one
Bản số $\omega_1$ chính quy và không đếm được, nên trong $L_{\omega_1}$, mọi tiên đề của ZF, trừ tiên đề tập lũy thừa, đều đúng, và $\mathbf{V} = \mathbf{L}$ cũng đúng (@prop:cstr-l-kappa). Tiên đề chọn: với một tập $F \in L_{\omega_1}$ các tập khác rỗng, hàm lấy phần tử đầu tiên theo $<_{\mathbf{L}}$ định nghĩa được trong $L_{\omega_1}$, vì $\vartheta$ định nghĩa thứ tự này ở đó. Theo tiên đề thay thế trong $L_{\omega_1}$, hàm này là một phần tử của $L_{\omega_1}$.

Tiên đề tập lũy thừa sai. Theo @lem:gchl-subsets, mọi tập con của $\omega$ đều thuộc $L_{\omega_1}$. Một tập $p \in L_{\omega_1}$ chứa tất cả các tập con này sẽ không đếm được. Nhưng $p$ là một tập con của một tầng đếm được.

Mỗi $x \in L_{\omega_1}$ đếm được. Một hàm từ $\omega$ lên $x \ne \emptyset$ thuộc $H(\omega_1) = L_{\omega_1}$. Vậy câu “mỗi tập đều đếm được” đúng trong $L_{\omega_1}$.
:::

::: solution exr:gchl-reals-order-type
Cho $x$ là một số thực. Khi đó $x$ thuộc $L_\alpha$ với một $\alpha$ đếm được (@lem:gchl-subsets). Mọi $z <_{\mathbf{L}} x$ đều thuộc $L_\alpha$, nên chỉ có đếm được $z$ như vậy. Vậy mỗi đoạn đầu thực sự của $(\mathcal{P}(\omega), <_{\mathbf{L}})$ đếm được, và kiểu của thứ tự này không vượt quá $\omega_1$. Vì $\mathcal{P}(\omega)$ không đếm được, kiểu này là $\omega_1$. Cùng lập luận đó cho kiểu $\omega_1$ với $L_{\omega_1}$. Với $\mathcal{P}(\omega_1) \subseteq L_{\omega_2}$, mỗi đoạn đầu thực sự có nhiều nhất là $\aleph_1$ phần tử, và cả tập có $\aleph_2$ phần tử. Vậy kiểu là $\omega_2$.
:::

::: solution exr:gchl-diamond-functions
Cho $h$ là một song ánh từ $\omega_1 \times \omega_1$ lên $\omega_1$, và cho $(A_\alpha)$ là một dãy kim cương. Cho $E$ là tập các số thứ tự giới hạn $\alpha < \omega_1$ với $h[\alpha \times \alpha] = \alpha$. Đây là một tập club: tập này đóng, và phía trên mỗi $\gamma_0$, ta tìm được một phần tử là cận trên nhỏ nhất của một dãy $\gamma_0 < \gamma_1 < \dots$ với $h[\gamma_n \times \gamma_n] \subseteq \gamma_{n+1}$ và $h^{-1}[\gamma_n] \subseteq \gamma_{n+1} \times \gamma_{n+1}$.

Nếu $h^{-1}[A_\alpha]$ là một hàm từ $\alpha$ vào $\alpha$ thì cho $f_\alpha$ là hàm này. Nếu không, cho $f_\alpha$ là hàm hằng $0$ (là hàm rỗng khi $\alpha = 0$).

Cho $f : \omega_1 \to \omega_1$, và đặt $A = h[f]$, trong đó $f$ được xem như một tập các cặp. Tập $E'$ mọi $\alpha \in E$ với $f[\alpha] \subseteq \alpha$ là một tập club, theo cùng phương pháp đó. Với $\alpha \in E'$, ta có $f \cap (\alpha \times \alpha) = f \restriction \alpha$ và $A \cap \alpha = h[f \restriction \alpha]$. Tập các $\alpha \in E'$ với $A \cap \alpha = A_\alpha$ là một tập dừng, vì đây là giao của một tập dừng với một tập club. Với các $\alpha$ này, ta có $h^{-1}[A_\alpha] = f \restriction \alpha$, nên $f_\alpha = f \restriction \alpha$.
:::

::: solution exr:gchl-diamond-injection
Cho $i(x)$ là $\alpha \ge \omega$ nhỏ nhất với $A_\alpha = x$. Số thứ tự này tồn tại theo chứng minh của @prop:gchl-diamond-ch. Nếu $i(x) = i(y) = \alpha$ thì $x = A_\alpha = y$. Vậy $i$ là một đơn ánh.

Cho $x \subseteq \omega$. Tập $\{\alpha : x \cap \alpha = A_\alpha\}$ là một tập dừng, và giao của nó với tập club $\{\alpha : \alpha \ge \omega\}$ cũng vậy. Với $\alpha \ge \omega$, ta có $x \cap \alpha = x$. Vậy $S_x = \{\alpha \ge \omega : A_\alpha = x\}$ là một tập dừng. Với $x \ne y$, hai tập $S_x$ và $S_y$ rời nhau. Có $2^{\aleph_0} = \aleph_1$ tập như vậy.
:::

::: solution exr:gchl-suslin-is-aronszajn
Một tầng là một phản xích: nếu $x <_T y$ thì các đỉnh nằm dưới $x$ là một đoạn đầu thực sự của các đỉnh nằm dưới $y$, nên hai chiều cao khác nhau. Trong một cây Suslin, mỗi phản xích đếm được, nên các tầng đếm được. Các điều kiện khác của một cây Aronszajn là một phần của định nghĩa cây Suslin.

Cho $T$ có chiều cao $\omega_1$ và các tầng đếm được. Một nhánh đồng cuối có một đỉnh trên mỗi tầng trong số $\aleph_1$ tầng, nên nó không đếm được. Ngược lại, cho $B$ là một xích không đếm được. Thêm mọi đỉnh nằm dưới các đỉnh của $B$. Kết quả $B'$ là một xích: cho $u \le_T x$ và $v \le_T y$ với $x, y \in B$ và $x \le_T y$. Khi đó mỗi đỉnh trong hai đỉnh $u$ và $v$ bằng $y$ hoặc nằm dưới $y$, nên chúng so sánh được. Mỗi tầng chứa nhiều nhất là một đỉnh của $B$, nên các chiều cao của các đỉnh của $B$ không bị chặn trong $\omega_1$. Vậy $B'$ có đỉnh trên mỗi tầng. Một xích chứa mọi đỉnh của $B'$ không có thêm đỉnh nào, vì một tầng chỉ có một đỉnh của một xích. Vậy $B'$ là một nhánh đồng cuối.
:::

::: solution exr:gchl-dense-orders
1. Đây là định lý của Cantor (@thm:dfn-cantor, hoặc @exr:wo-embed-in-q).
2. Cho $D$ là một tập con trù mật đếm được. Trước hết, ta chỉ ra rằng $D$ với thứ tự của nó trù mật và không có đầu mút. Nếu $d < d'$ thuộc $D$ thì $(d, d')$ là một khoảng mở khác rỗng của $K$, nên nó chứa một điểm của $D$. Nếu $d \in D$ thì có $x < d$ trong $K$ và $w < x$ trong $K$, và $(w, d)$ chứa một điểm của $D$. Phía trên $d$ cũng vậy. Vậy theo phần 1, có một đẳng cấu $f : D \to \mathbb{Q}$. Với $x \in K$, đặt $F(x) = \sup \{f(d) : d \in D, \ d < x\}$. Đây là một số thực, vì $D$ chứa các điểm nhỏ hơn $x$ và các điểm lớn hơn $x$. Nếu $x < y$ thì có $d < d'$ trong $D \cap (x, y)$, và $F(x) \le f(d) < f(d') \le F(y)$. Vậy $F$ là hàm tăng. Cho $r \in \mathbb{R}$. Tập $\{d \in D : f(d) < r\}$ khác rỗng và bị chặn trong $K$. Vì $K$ đầy đủ, tập này có một cận trên nhỏ nhất $x$, và $F(x) = r$. Vậy $F$ là một đẳng cấu.
3. Tập $\mathbb{R} \setminus \{0\}$ trù mật và không có đầu mút, và các số hữu tỉ khác $0$ là một tập con trù mật đếm được. Tập này không đếm được, nên nó không đẳng cấu với $\mathbb{Q}$. Các số âm có một cận trên nhưng không có cận trên nhỏ nhất, nên nó không đẳng cấu với $\mathbb{R}$.
:::

::: solution exr:gchl-special
Cho $s \subset t$ là hai đỉnh, $s \in T_\alpha$, và $\alpha > 0$. Khi đó $t$ có giá trị $t(\alpha)$. Ta chỉ ra rằng $\sup s < \sup t$. Các hàm $s$ và $s^\frown t(\alpha) = t \restriction (\alpha + 1)$ thuộc $T$ theo điều kiện (b). Theo định nghĩa của bước kế tiếp, $t(\alpha) > \sup s$. Vậy $\sup s < t(\alpha) \le \sup t$.

Với mỗi số hữu tỉ $q$, đặt $A_q = \{s \in T : s \ne \emptyset, \ \sup s = q\}$. Hai đỉnh khác nhau so sánh được có các cận trên nhỏ nhất khác nhau, nên $A_q$ là một phản xích. Theo điều kiện (a), mỗi đỉnh $s \ne \emptyset$ thuộc một $A_q$ nào đó. Vậy $T$ là hợp của các tập $A_q$ và phản xích $\{\emptyset\}$.
:::

::: solution exr:gchl-union-antichains
Cho $T = \bigcup_n A_n$ với các phản xích $A_n$. Một xích có nhiều nhất là một đỉnh trong mỗi $A_n$, nên nó đếm được. Cây $T$ không đếm được, vì mỗi tầng trong số $\aleph_1$ tầng ở phía dưới $\omega_1$ khác rỗng. Vậy trong số đếm được tập $A_n$ này, có một tập không đếm được. Đây là một phản xích không đếm được, và $T$ không phải là một cây Suslin.
:::

::: solution exr:gchl-first-sixteen
Các mã là $0, 1, 2, 3, 4, 8, 5, 9, 6, 10, 12, 7, 11, 13, 14, 15$. Bằng tay: tập $L_2$ có thứ tự $0, 1$. Trên $L_2$, công thức $E_1$ cho $\{0\} = 1$ (cũ) và $\{1\}$ với mã 2, và $E_2$ cho $\{0, 1\}$ với mã 3. Trên $L_3 = \{0, 1, \{1\}, 2\}$, công thức $E_1$ cho các tập mới với các mã $2^2 = 4$ và $2^3 = 8$. Sau đó $E_2$ với các tham số $(0, 1)$ cho một tập cũ, với $(0, \{1\})$ cho mã $1 + 4 = 5$, và với $(0, 2)$ cho mã $1 + 8 = 9$.

Bây giờ cho $x_1 \in x_0$ là công thức đầu tiên. Trên $L_2$, tham số $0$ cho $\{b \in L_2 : 0 \in b\} = \{1\}$. Vậy $\{1\}$ là tập mới đầu tiên của $L_3$, và thứ tự của $L_3$ không thay đổi. Trên $L_3$, tham số $0$ cho $\{b \in L_3 : 0 \in b\} = \{1, 2\}$ với mã $2 + 8 = 10$. Vậy tập có mã 10 là tập mới đầu tiên của $L_4$.
:::

::: solution exr:gchl-guesses-lean
```lean
import Mathlib

open Cardinal

example (I : Type) (hI : #I = ℵ₁) (A : I → Set ℕ) (h : ∀ x : Set ℕ, ∃ i, A i = x) :
    (𝔠 : Cardinal.{0}) = ℵ₁ := by
  apply le_antisymm
  · have h1 : #(Set ℕ) ≤ #I := mk_le_of_surjective h
    rwa [mk_set, mk_nat, two_power_aleph0, hI] at h1
  · rw [← succ_aleph0]
    exact Order.succ_le_of_lt aleph0_lt_continuum
```
Nửa đầu dùng việc một toàn ánh từ `I` cho $2^{\aleph_0} \le |I|$. Nửa sau là định lý Cantor: $\aleph_0 < \mathfrak{c}$, nên bản số kế tiếp của $\aleph_0$ không vượt quá $\mathfrak{c}$.
:::

::: solution exr:gchl-omega-one-inaccessible
Ta làm việc với mô hình $\mathbf{L}[a]$. Vì $\omega_1$ chính quy và không đếm được trong $\mathbf{V}$, nó là một bản số chính quy không đếm được trong $\mathbf{L}[a]$, theo chứng minh của @prop:gchl-inaccessible.

*Trong $\mathbf{L}[a]$, số thứ tự $\omega_1$ là một bản số kế tiếp.* Giả sử $\omega_1$ là một bản số giới hạn trong $\mathbf{L}[a]$. Tập $a$ là một tập con của $\omega_1$, nên GCH đúng trong $\mathbf{L}[a]$ (@thm:gchl-l-of-a). Khi đó với mỗi bản số vô hạn $\mu < \omega_1$ của $\mathbf{L}[a]$, mô hình này nói rằng $2^\mu = \mu^+ < \omega_1$. Vậy $\omega_1$ là giới hạn mạnh và không đạt tới được trong $\mathbf{L}[a]$. Điều này trái với giả thiết. Vậy $\omega_1 = (\mu^+)^{\mathbf{L}[a]}$ với một bản số vô hạn $\mu$ nào đó của $\mathbf{L}[a]$.

*Số thực $b$.* Số thứ tự $\mu$ nhỏ hơn $\omega_1$, nên nó đếm được trong $\mathbf{V}$. Như trong @ex:gchl-omega-one-la, có một số thực $c$ sao cho $\mu$ đếm được trong mỗi mô hình trong chứa $c$. Đặt $b = \{2n : n \in a\} \cup \{2n + 1 : n \in c\}$. Khi đó $a, c \in \mathbf{L}[b]$, và $\mathbf{L}[a] \subseteq \mathbf{L}[b]$ theo @thm:cstr-l-of-a.

*Kết thúc.* Cho $\gamma < \omega_1$ là một số thứ tự vô hạn. Trong $\mathbf{L}[a]$ có một hàm từ $\mu$ lên $\gamma$, vì ở đó $\omega_1$ là bản số ngay sau $\mu$. Hàm này cũng thuộc $\mathbf{L}[b]$. Hơn nữa, $\mathbf{L}[b]$ có một hàm từ $\omega$ lên $\mu$. Hàm hợp chỉ ra rằng $\gamma$ đếm được trong $\mathbf{L}[b]$. Vậy $\omega_1^{\mathbf{L}[b]} \ge \omega_1$. Bất đẳng thức kia luôn đúng.
:::

::: solution exr:gchl-diamond-stationary
Định nghĩa $s(\alpha) = (A_\alpha, C_\alpha)$ bằng phép đệ quy của @thm:gchl-diamond, với một thay đổi trong tính chất $P$: tập $A$ thoát được trên $C$ nếu $A \cap \gamma \ne A_\gamma$ với mỗi $\gamma \in C \cap S$. Ta dùng phép đệ quy cho mọi $\alpha < \omega_1$ và giữ lại các phỏng đoán với $\alpha \in S$. Bây giờ tính chất $P$ và phép đệ quy có tham số $S$. Tại một $\alpha$ đếm được, chỉ $S \cap \alpha$ được dùng đến.

Giả sử có một $A \subseteq \omega_1$ chỉ bị bắt trên một tập các $\alpha \in S$ không phải là tập dừng. Khi đó có một cặp $(A, C)$ với $C$ là một tập club sao cho $A \cap \gamma \ne A_\gamma$ với mỗi $\gamma \in C \cap S$. Lấy cặp đầu tiên như vậy. Như trước, $s$, $A$ và $C$ định nghĩa được trong $L_{\omega_2}$ từ $S$.

*Một mô hình con tại một chỗ trong $S$.* Vì $\mathbf{V} = \mathbf{L}$, ta có $L_{\omega_2} = H(\omega_2)$. Theo phần 3 của @prop:absm-submodels, tập các số thứ tự $X \cap \omega_1$, với $X \preccurlyeq L_{\omega_2}$ đếm được và $S \in X$, có một tập con là tập club. Tập $S$ là một tập dừng, nên có một $X$ như vậy với $\alpha = X \cap \omega_1 \in S$.

*Kết thúc.* Cho $\pi : X \to L_\beta$ là phép co. Khi đó $\pi(S) = S \cap \alpha$, $\pi(A) = A \cap \alpha$, $\pi(C) = C \cap \alpha$ và $\pi(s) = s \restriction \alpha$. Như trong chứng minh của @thm:gchl-diamond, $(A \cap \alpha, C \cap \alpha)$ là cặp đầu tiên thoát được ở phía dưới $\alpha$, với tính chất $P$ ứng với $S \cap \alpha$. Vậy $A_\alpha = A \cap \alpha$. Hơn nữa $\alpha \in C$, vì $C$ đóng và không bị chặn trong $\alpha$. Vậy $\alpha \in C \cap S$, và $A \cap \alpha \ne A_\alpha$. Đây là một mâu thuẫn.
:::

::: solution exr:gchl-rigid-suslin
Cho $(A_\alpha)$ là một dãy kim cương, và cho $(f_\alpha)$ là dãy các hàm của @exr:gchl-diamond-functions. Ta lặp lại phép dựng của @thm:gchl-suslin-tree, với một thay đổi tại các số thứ tự giới hạn $\alpha$ có $\omega \cdot \alpha = \alpha$ mà $f_\alpha$ là một tự đẳng cấu của $T \restriction \alpha$ và không phải là ánh xạ đồng nhất. Với các $\alpha$ khác, không có gì thay đổi.

*Bước giới hạn được thay đổi.* Cho $x$ là một đỉnh với $f_\alpha(x) \ne x$. Chọn một nhánh đồng cuối $b$ của $T \restriction \alpha$ đi qua $x$ như trong chứng minh cũ. Trong trường hợp niêm phong, nhánh này chứa một phần tử của $A_\alpha$. Tập $b' = f_\alpha[b]$ cũng là một nhánh đồng cuối. Một tự đẳng cấu giữ nguyên các chiều cao, nên $x$ và $f_\alpha(x)$ là hai đỉnh khác nhau có cùng chiều cao. Vậy $b' \ne b$.

Bây giờ với mỗi đỉnh $y$, ta chọn một nhánh đồng cuối $b_y$ đi qua $y$, có một phần tử của $A_\alpha$ trong trường hợp niêm phong, và thỏa $b_y \ne b'$. Có thể chọn như vậy. Trong chứng minh cũ, ta bắt đầu từ một đỉnh $y_0$ bằng $y$ hoặc nằm trên $y$. Đỉnh này có hai đỉnh kế tiếp trực tiếp khác nhau, và nhiều nhất là một trong hai đỉnh đó thuộc $b'$. Ta đi tiếp từ đỉnh còn lại. Cho các đỉnh của $T_\alpha$ nằm trên các nhánh $b_y$ và trên $b$. Khi đó có một đỉnh nằm trên $b$, và không có đỉnh nào nằm trên $b'$. Điều kiện (E) và việc niêm phong vẫn đúng như trước. Vậy $T$ là một cây Suslin.

*Cây $T$ là cây cứng.* Cho $F$ là một tự đẳng cấu của $T$ với $F(x) \ne x$ tại một $x$ nào đó. Các đỉnh là các số thứ tự đếm được, nên $F$ là một hàm từ $\omega_1$ vào $\omega_1$. Tập các $\alpha > x$ với $\omega \cdot \alpha = \alpha$ là một tập club. Vậy có một $\alpha$ như thế với $f_\alpha = F \restriction \alpha$. Vì $T \restriction \alpha = \alpha$ và $F$ giữ nguyên các chiều cao, $f_\alpha$ là một tự đẳng cấu của $T \restriction \alpha$, và nó không phải là ánh xạ đồng nhất. Ở bước này, một đỉnh $z \in T_\alpha$ đã được đặt lên trên nhánh $b$. Các đỉnh nằm dưới $F(z)$ là các phần tử của $F[b] = b'$, và $F(z)$ có chiều cao $\alpha$. Nhưng không có đỉnh nào có chiều cao $\alpha$ nằm trên $b'$. Đây là một mâu thuẫn.
:::

::: solution exr:gchl-kurepa
1. Như trong lời giải của @exr:gchl-l-omega-one, mọi phần tử của $L_{\omega_1}$ đều đếm được. Lấy một $X \preccurlyeq L_{\omega_1}$ đếm được với $\alpha + 1 \subseteq X$. Theo câu 3 của phần tự kiểm tra trong Mục 3.3, $X = L_\gamma$ với một $\gamma$ đếm được, và $\gamma > \alpha$. Vậy có một $\gamma$ như thế, và có một $\gamma$ nhỏ nhất. Ta lưu ý rằng $f(\alpha) \le f(\alpha')$ với $\alpha \le \alpha'$.

2. Cho $(\alpha, y) \in T$ với $y = B \cap \alpha$. Phần tử $(\alpha, y)$ và các phần tử nằm dưới nó là các cặp $(\xi, B \cap \xi)$ với $\xi \le \alpha$. Chúng được sắp thứ tự tốt giống như các số thứ tự $\xi$. Vậy $T$ là một cây, và $(\alpha, y)$ có chiều cao $\alpha$. Vì $\emptyset \in \mathcal{F}$, không tầng nào ở phía dưới $\omega_1$ rỗng. Tầng $\alpha$ là một tập con của $\{\alpha\} \times L_{f(\alpha)}$, nên nó đếm được. Với $B \in \mathcal{F}$, tập $\{(\alpha, B \cap \alpha) : \alpha < \omega_1\}$ là một xích có đỉnh trên mỗi tầng. Nếu $B \ne B'$ thì $B \cap \alpha \ne B' \cap \alpha$ với một $\alpha$ nào đó, nên hai nhánh khác nhau.

3. Tập $L_{\omega_1}$ là một phần tử của $L_{\omega_2}$ và định nghĩa được trong đó, và hàm $f$ cũng vậy. Mọi tập con của $\omega_1$ đều thuộc $L_{\omega_2}$. Vậy $\mathcal{F}$ định nghĩa được trong $L_{\omega_2}$. Một danh sách $(B_\xi : \xi < \omega_1)$ các tập con của $\omega_1$ là một tập mà bao đóng bắc cầu có nhiều nhất là $\aleph_1$ phần tử. Vậy danh sách này thuộc $H(\omega_2) = L_{\omega_2}$. Danh sách đầu tiên liệt kê mọi phần tử của $\mathcal{F}$ định nghĩa được trong $L_{\omega_2}$ không có tham số, vì thứ tự định nghĩa được ở đó. Vậy nó thuộc mỗi $X \preccurlyeq L_{\omega_2}$.

4. Mô hình con sơ cấp nhỏ nhất nhận một tập $Y$ làm tập con là tập mọi phần tử định nghĩa được trong $L_{\omega_2}$ với tham số trong $Y$. Theo tiêu chuẩn Tarski-Vaught, đây là một mô hình con sơ cấp: một câu đúng $\exists y\, \varphi$ có một nhân chứng đầu tiên, và nhân chứng này định nghĩa được. Nếu $Y$ đếm được thì mô hình con này đếm được. Vậy các $X_\nu$ tồn tại và đếm được, và dãy $(\alpha_\nu)$ tăng ngặt và liên tục. Ta có $\alpha_\nu \in B$ khi và chỉ khi $\alpha_\nu \notin B_\nu$. Vậy $B \ne B_\nu$ với mỗi $\nu < \omega_1$.

5. Đặt $\alpha = \alpha_\nu$ và $\gamma = f(\alpha)$. Cho $\pi : X_\nu \to L_\beta$ là phép co. Theo @ex:gchl-collapse-omega-two, $\pi(\omega_1) = \alpha$, và $L_\beta$ thỏa câu “số thứ tự $\alpha$ không đếm được”. Trong $L_{\omega_1}$ mỗi tập đều đếm được, và $L_\gamma \preccurlyeq L_{\omega_1}$ với $\alpha \in L_\gamma$. Vậy $L_\gamma$ chứa một hàm từ $\omega$ lên $\alpha$. Nếu $\gamma \le \beta$ thì hàm này sẽ thuộc $L_\beta$. Vậy $\beta < \gamma$, và $L_\beta \in L_\gamma$.

   Với $\eta < \nu$, ta có $X_\eta \preccurlyeq X_\nu$. Vậy có thể mô tả $X_\eta$ bên trong $X_\nu$: tập $X_0$ là mô hình con sơ cấp nhỏ nhất của $X_\nu$, tập $X_{\eta + 1}$ là mô hình con sơ cấp nhỏ nhất nhận $X_\eta \cup \{\alpha_\eta\}$ làm tập con, và tại các số thứ tự giới hạn ta lấy hợp. Vì $\pi$ là một đẳng cấu, các tập $\pi[X_\eta]$ được mô tả theo cùng cách đó trong $L_\beta$. Với các số thứ tự nhỏ hơn $\alpha$, ánh xạ $\pi$ là ánh xạ đồng nhất, nên $\pi[X_\eta] \cap \alpha = \alpha_\eta$. Vậy dãy $(\alpha_\eta : \eta < \nu)$ được cho bằng một phép đệ quy từ tập $L_\beta$ và số thứ tự $\nu$, và phép đệ quy này dùng quan hệ thỏa mãn trong $L_\beta$. Ta thực hiện được phép đệ quy này trong $L_{\omega_1}$, vì ở đó các tiên đề của ZF, trừ tiên đề tập lũy thừa, đều đúng. Vậy dãy này định nghĩa được trong $L_{\omega_1}$ từ $L_\beta$ và $\nu$. Vì $L_\beta, \nu \in L_\gamma$ và $L_\gamma \preccurlyeq L_{\omega_1}$, dãy này thuộc $L_\gamma$. (Ở đây $\nu \le \alpha_\nu = \alpha$.)

   Theo phần 3, danh sách thuộc $X_\nu$. Như trong @eq:gchl-restrict, ảnh của danh sách là $(B_\xi \cap \alpha : \xi < \alpha)$, và ảnh này thuộc $L_\beta \subseteq L_\gamma$. Với $\eta < \nu$, ta có $\eta \le \alpha_\eta < \alpha$. Vậy $B \cap \alpha = \{\alpha_\eta : \eta < \nu, \ \alpha_\eta \notin B_\eta \cap \alpha\}$ định nghĩa được trong $L_\gamma$ từ hai phần tử của $L_\gamma$. Vì tiên đề tách đúng trong $L_\gamma$, ta được $B \cap \alpha \in L_\gamma$.

6. Cho $\alpha < \omega_1$. Nếu $\alpha \le \alpha_0$ thì $B \cap \alpha = \emptyset$. Nếu $\alpha = \alpha_\nu$ với một $\nu$ nào đó, ta dùng phần 5. Trong mọi trường hợp khác, có một $\nu$ với $\alpha_\nu < \alpha < \alpha_{\nu + 1}$, vì dãy này liên tục và không bị chặn. Khi đó $B \cap \alpha$ là $B \cap \alpha_\nu$ hoặc $(B \cap \alpha_\nu) \cup \{\alpha_\nu\}$. Theo phần 5, cả hai tập này thuộc $L_{f(\alpha_\nu)} \subseteq L_{f(\alpha)}$. Vậy $B \in \mathcal{F}$. Nhưng theo phần 4, $B$ không có trong danh sách liệt kê mọi phần tử của $\mathcal{F}$. Đây là một mâu thuẫn. Vậy $\mathcal{F}$ có ít nhất là $\aleph_2$ phần tử, và $T$ là một cây Kurepa.
:::
