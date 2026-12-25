---
title: "Cưỡng bức CH"
source: content/F9-forcing/06-independence-of-ch/06-cnch-force-ch.md
source_hash: "4a662273"
translator: agent
reviewed_by: ""
---

Bây giờ ta đi từ phía ngược lại. Cho $M$ là một mô hình mà trong đó CH sai, chẳng hạn với $2^{\aleph_0} = \aleph_7$. Một mở rộng của $M$ có thể thỏa mãn CH không? Ta cần một danh sách có $\omega_1$ mục, gồm mọi số thực. Mô hình $M$ có quá nhiều số thực cho một danh sách như vậy, nhưng một bộ lọc generic có thể viết ra một danh sách như thế. Mối nguy hiểm vẫn là bộ lọc làm nhiều hơn những gì ta muốn. Nếu bộ lọc thêm các số thực mới trong khi nó liệt kê các số thực cũ, thì danh sách không đầy đủ.

## Các điều kiện đếm được

Lấy một bảng có $\omega_1$ hàng và $\omega$ cột. Ta điền vào bảng các số không và số một, nhưng bây giờ một điều kiện có thể quyết định *đếm được* ô. Một điều kiện có thể điền đầy cả một hàng. Cho $x$ là một số thực bất kỳ của $M$, và cho $p$ là một điều kiện. Điều kiện này đếm được, nên có một hàng còn trống trong $p$, và ta có thể viết $x$ vào hàng này. Vậy tập các điều kiện mà trong đó $x$ xuất hiện dưới dạng một hàng là trù mật. Các hàng sẽ là danh sách cần tìm. Bổ đề tiếp theo cho biết vì sao không có số thực mới nào xuất hiện.

Để có ít chỉ số hơn, ta đặt các hàng nối tiếp nhau thành một hàng dài có độ dài $\omega_1$. Mỗi số thứ tự nhỏ hơn $\omega_1$ bằng $\omega \cdot \alpha + n$ với đúng một $\alpha < \omega_1$ và đúng một $n \in \omega$. Poset là
$$ \mathbb{P} = \operatorname{Fn}(\omega_1, 2, \omega_1)^M , $$
tức là tập mọi $p \in M$ là hàm từ một tập đếm được các số thứ tự nhỏ hơn $\omega_1^M$ đến $2$, trong đó từ “đếm được” được đọc trong $M$.

::: lemma lem:cnch-union-condition (Đếm được bước)
Cho $(p_n)_{n \in \omega}$ là một dãy các điều kiện của $\mathbb{P}$, dãy này thuộc $M$, với $p_0 \ge p_1 \ge p_2 \ge \dots$. Khi đó $q = \bigcup_n p_n$ là một điều kiện, và $q \le p_n$ với mỗi $n$.
:::

::: proof
Mỗi $p_{n + 1}$ là một hàm mở rộng $p_n$. Vậy $q$ là một hàm. Hàm $q$ thuộc $M$, vì dãy đã cho thuộc $M$. Trong $M$, miền xác định của $q$ là hợp của đếm được tập đếm được, nên nó đếm được.
:::

Với các điều kiện hữu hạn, khẳng định này sai. Các điều kiện $\{(0, 0)\}$, $\{(0, 0), (1, 0)\}, \dots$ của $\operatorname{Fn}(\omega, 2)$ không có mở rộng chung. Ta dùng bổ đề như trong @fig:cnch-countable-conditions: một điều kiện $q$ quyết định vô hạn giá trị.

::: figure fig:cnch-countable-conditions {fig=f9-cnch-countable-conditions width=0.92}
Một dãy giảm các điều kiện đếm được, vẽ thành các mẩu ngày càng dài của một hàng trong bảng. Mỗi $p_{n + 1}$ quyết định thêm một giá trị của hàm $f$. Hợp $q$ lại là một điều kiện, và nó quyết định mọi giá trị. Vậy cả hàm $f$ đã có sẵn trong $M$.
:::

## CH trong mở rộng

::: theorem thm:cnch-force-ch (Cưỡng bức CH)
Cho $M$ là một mô hình bắc cầu đếm được của ZFC, đặt $\mathbb{P} = \operatorname{Fn}(\omega_1, 2, \omega_1)^M$, và cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$.

1. Nếu $A \in M$ và $f \in M[G]$ là một hàm từ $\omega$ vào $A$, thì $f \in M$. Nói riêng, $M$ và $M[G]$ có cùng các số thực, và $\omega_1^{M[G]} = \omega_1^M$.
2. CH đúng trong $M[G]$.
:::

::: proof
*Phần 1.* Cho $\dot{f}$ là một tên có giá trị $f$. Theo @thm:fnam-truth, có một $p \in G$ cưỡng bức “$\dot{f}$ là một hàm từ $\check{\omega}$ vào $\check{A}$”. Cho $D$ là tập các điều kiện $q \le p$ có tính chất sau: có một hàm $h: \omega \to A$ thuộc $M$ sao cho $q \Vdash \dot{f} = \check{h}$. Theo @thm:fnam-definability, tập này thuộc $M$. Ta chỉ ra rằng nó trù mật dưới $p$.

Cho $r \le p$. Ta làm việc trong $M$. Đặt $p_0 = r$. Nếu $p_n \le p$ đã được chọn, thì $p_n$ cưỡng bức rằng $\dot{f}(\check{n})$ là một phần tử của $\check{A}$. Nguyên lý cực đại (@lem:fnam-maximum) cho một tên của phần tử này. Theo @lem:fnam-decide, có một điều kiện $p_{n + 1} \le p_n$ và một $a_n \in A$ sao cho $p_{n + 1} \Vdash \dot{f}(\check{n}) = \check{a}_n$. Dùng tiên đề chọn trong $M$, ta được hai dãy $(p_n)$ và $(a_n)$ thuộc $M$, như trong @fig:cnch-countable-conditions. Đặt $q = \bigcup_n p_n$. Theo @lem:cnch-union-condition, $q$ là một điều kiện dưới mọi $p_n$. Đặt $h(n) = a_n$. Khi đó $h \in M$, và $q$ cưỡng bức $\dot{f}(\check{n}) = \check{h}(\check{n})$ với mỗi $n \in \omega$. Vậy $q \Vdash \dot{f} = \check{h}$: trong mỗi mở rộng mà bộ lọc chứa $q$, hai hàm có miền xác định $\omega$ và trùng nhau tại mỗi $n$. Do đó $q \in D$ và $q \le r$.

Theo @prop:fpos-dense-below, bộ lọc $G$ gặp $D$. Vậy $f = h \in M$.

Với $A = 2$, ta thấy rằng mỗi số thực của $M[G]$ thuộc $M$. Với $A = \omega_1^M$, ta thấy rằng một ánh xạ thuộc $M[G]$ từ $\omega$ vào $\omega_1^M$ thuộc $M$, nên nó không là toàn ánh. Do đó $\omega_1^M$ không đếm được trong $M[G]$. Mọi số thứ tự nhỏ hơn đều đếm được trong $M$, và do đó đếm được trong $M[G]$. Vậy $\omega_1^{M[G]} = \omega_1^M$. Ta viết $\omega_1$ cho số thứ tự này.

*Phần 2.* Đặt $g = \bigcup G$. Theo @prop:fpos-generic-function, $g$ là một hàm từ $\omega_1$ đến $2$, và nó thuộc $M[G]$. Với $\alpha < \omega_1$, đặt $g_\alpha(n) = g(\omega \cdot \alpha + n)$. Ta chỉ ra rằng ánh xạ $\alpha \mapsto g_\alpha$ là toàn ánh từ $\omega_1$ lên tập mọi số thực của $M[G]$.

Cho $x \in 2^\omega$ thuộc $M[G]$. Theo phần 1, $x \in M$. Cho $D_x$ là tập các điều kiện $p$ có tính chất sau: có một $\alpha < \omega_1$ sao cho $p(\omega \cdot \alpha + n) = x(n)$ với mọi $n \in \omega$. Tập này thuộc $M$. Tập này trù mật: miền xác định của một điều kiện $r$ đếm được trong $M$, nên mọi phần tử của nó đều nhỏ hơn $\omega \cdot \alpha$ với một $\alpha < \omega_1$ nào đó. Khi đó $r$ không quyết định gì tại các vị trí $\omega \cdot \alpha + n$, và hàm $r \cup \{(\omega \cdot \alpha + n, x(n)) : n \in \omega\}$ là một điều kiện thuộc $D_x$. Vậy $G$ gặp $D_x$, và $x = g_\alpha$ với một $\alpha$ nào đó.

Vậy $M[G]$ có một ánh xạ từ $\omega_1$ lên $2^\omega$. Do đó $2^{\aleph_0} \le \aleph_1$ trong $M[G]$, và CH đúng trong $M[G]$.
:::

Định lý không có giả thiết nào về CH trong $M$. Nếu CH đúng trong $M$, thì CH vẫn đúng. Nếu CH sai trong $M$, thì một thứ khác phải mất đi.

::: example ex:cnch-collapse-continuum (Cái giá phải trả)
Cho $2^{\aleph_0} = \aleph_7$ trong $M$. Trong $M$ có một song ánh giữa $\omega_7^M$ và $2^\omega \cap M$, và nó vẫn là một song ánh trong $M[G]$. Nhưng $M[G]$ có một ánh xạ từ $\omega_1$ lên $2^\omega \cap M$, nên $M[G]$ có một ánh xạ từ $\omega_1$ lên $\omega_7^M$. Các số thứ tự $\omega_2^M, \dots, \omega_7^M$ đều có lực lượng $\aleph_1$ trong $M[G]$. Chúng là các bản số của $M$, và chúng không là các bản số của $M[G]$.

Vậy $\mathbb{P}$ không có ccc trong $M$. Ta có thể thấy trực tiếp điều này. Với mỗi $x \in 2^\omega \cap M$, cho $p_x$ là điều kiện có miền xác định $\omega$ và $p_x(n) = x(n)$. Hai điều kiện khác nhau trong số đó không tương thích, và có $2^{\aleph_0}$ điều kiện như vậy.
:::

Bảng sau so sánh hai poset của chương này.

| | $\operatorname{Fn}(\omega_2 \times \omega, 2)$ | $\operatorname{Fn}(\omega_1, 2, \omega_1)$ |
|---|---|---|
| lực lượng của một điều kiện | hữu hạn | đếm được |
| các phản xích | đếm được | có phản xích có lực lượng $2^{\aleph_0}$ |
| hợp của một dãy giảm $(p_n)$ | không phải luôn là một điều kiện | luôn là một điều kiện |
| số thực mới | $\aleph_2$ hoặc nhiều hơn | không có |
| $\omega_1$ vẫn là một bản số, vì | các phản xích nhỏ | các dãy có chặn dưới |
| CH trong $M[G]$ | sai | đúng |

Đây là hai cách chính để bảo vệ $\omega_1$. Cách thứ nhất kiểm soát số câu trả lời của một câu hỏi. Cách thứ hai cho phép một điều kiện trả lời đếm được câu hỏi. Mục 7.4 nghiên cứu cách thứ hai cho mọi bản số.

## Hai chứng minh rằng CH phi mâu thuẫn

Cùng với @thm:fnam-consistency, định lý cho kết quả sau: *nếu ZFC phi mâu thuẫn, thì ZFC cùng với CH phi mâu thuẫn.* Chứng minh này không dùng $\mathbf{L}$. Chứng minh của Chương 3 mạnh hơn ở một điểm: nó bắt đầu từ ZF, và nó còn cho cả tiên đề chọn. Chứng minh của mục này cho thấy một điều khác. *Mỗi* mô hình bắc cầu đếm được của ZFC, với giá trị bất kỳ của continuum, có một mở rộng với cùng các số thực mà trong đó CH đúng. Vậy các số thực của $M$ không quyết định CH. Điều quyết định CH là có một danh sách các số thực này hay không.

Bây giờ ta có thể đi qua đi lại. Bắt đầu với một $M$ mà trong đó CH sai, cưỡng bức CH bằng các điều kiện đếm được, rồi thêm $\aleph_2$ hàng bằng các điều kiện hữu hạn, rồi lại cưỡng bức CH, và cứ thế tiếp tục. Mỗi bước cho một mô hình bắc cầu đếm được của ZFC, và giá trị chân lý của CH thay đổi ở mỗi bước.

::: pitfall
“Không có số thực mới” không có nghĩa là “không có tập mới”. Hàm $g: \omega_1 \to 2$ không thuộc $M$, và do đó $M[G]$ có các tập con mới của $\omega_1$. Phần $g \restriction \beta$ thuộc $M$ với mỗi $\beta < \omega_1$. Cái mới chỉ nằm ở toàn thể.
:::

::: check chk:cnch-force-ch
1. Trong chứng minh của phần 2, vì sao $g_\alpha \in M$ với mỗi $\alpha$? Dùng phần 1, hoặc đưa ra một tập trù mật.
2. Tìm một dãy giảm các điều kiện của $\operatorname{Fn}(\omega_1, 2, \omega_1)^M$, có độ dài $\omega_1$, mà không có mở rộng chung.
3. Giả sử CH đúng trong $M$. Trong $M$, poset $\mathbb{P}$ có bao nhiêu điều kiện?
4. Chứng minh của phần 1 hỏng ở chỗ nào với $\operatorname{Fn}(\omega, 2)$?
:::
