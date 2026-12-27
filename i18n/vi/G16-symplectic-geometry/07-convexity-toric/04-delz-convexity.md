---
title: "Định lý lồi"
source: content/G16-symplectic-geometry/07-convexity-toric/04-delz-convexity.md
source_hash: "5a6a3949"
translator: agent
reviewed_by: ""
---

Dạng chuẩn của @sec:delz-normal-form và định lý của @sec:delz-local-global cho tính lồi của ảnh. Còn lại việc tìm các đỉnh của nó.

::: theorem thm:delz-convexity (Atiyah, Guillemin và Sternberg) {lean="none: Mathlib has no moment maps"}
Cho một xuyến $T$ tác động lên một đa tạp symplectic compact liên thông $(M, \omega)$ với một ánh xạ mômen $\mu \colon M \to \mathfrak{t}^*$.

1. Mỗi thớ của $\mu$ là liên thông.
2. Tập $M^T$ các điểm bất động khác rỗng, và $\mu$ chỉ lấy hữu hạn giá trị trên nó. Ảnh $\mu(M)$ là bao lồi của các giá trị này.
3. Ở gần $\mu(x)$, ảnh bằng $\mu(x) + C_x$, trong đó $C_x$ là nón địa phương @eq:delz-local-cone.
:::

Đây là **định lý Atiyah-Guillemin-Sternberg** [@atiyah1982; @guilleminsternberg1982]. Tập $\mu(M)$ là **đa diện mômen** của tác động. Một *đa diện lồi* là bao lồi của một tập hữu hạn.

::: proof
Theo @cor:delz-local-cone, ánh xạ $\mu$ có các nón địa phương, và @thm:delz-local-global cho phần 1 và phần 3 cùng với tính lồi của $\Delta = \mu(M)$.

Theo @thm:delz-normal-form, mỗi điểm bất động có một lân cận mà trong đó $\mu$ là hằng trên $M^T$. Vì $M^T$ đóng trong $M$, nó compact, nên $\mu(M^T)$ hữu hạn. Cho $P$ là bao lồi của $\mu(M^T)$. Khi đó $P \subseteq \Delta$.

Giả sử $\Delta$ có một điểm $p$ nằm ngoài $P$. Ta chọn $\xi \in \mathfrak{t}$ với $\langle v, \xi\rangle < \langle p, \xi\rangle$ với mọi $v \in P$. Nếu $P = \emptyset$, thì $\xi$ nào cũng được. Nếu không, cho $v_0$ là một điểm của $P$ có khoảng cách nhỏ nhất đến $p$, và $\xi = p - v_0$ theo tọa độ. Với $v \in P$, đoạn thẳng từ $v_0$ đến $v$ nằm trong $P$ và không đến gần $p$ hơn, nên $\langle v - v_0, \xi\rangle \le 0$. Đây là điều cần chứng minh, vì $\langle p - v_0, \xi\rangle > 0$.

Cho $\Delta'$ là tập các điểm của $\Delta$ mà ở đó $\langle\,\cdot\,, \xi\rangle$ lớn nhất. Nó compact và lồi. Cho $e$ là điểm lớn nhất của nó theo thứ tự từ điển của các tọa độ. Khi đó $e$ không phải là trung điểm của hai điểm khác $e \pm v$ của $\Delta$. Thật vậy, cả hai sẽ nằm trong $\Delta'$, và một trong hai điểm sẽ lớn hơn. Cho $\mu(x) = e$. Theo phần 3, nón $C_x$ không chứa đường thẳng nào. Nhưng nó chứa không gian con $\mathfrak{h}^\circ$. Vậy $\mathfrak{h}^\circ = 0$, và $\mathfrak{h} = \mathfrak{t}$. Nhóm con ổn định của $x$ là $T$, và $e \in P$. Nhưng $\langle e, \xi\rangle \ge \langle p, \xi\rangle$, nên $e \notin P$. Đây là một mâu thuẫn. Vậy $\Delta = P$. Nói riêng, $P$ khác rỗng.
:::

Một điểm của $\Delta$ không phải là trung điểm của hai điểm khác của $\Delta$ được gọi là một *đỉnh*. Chứng minh cho thấy mọi điểm nằm phía trên một đỉnh là điểm bất động. Nhưng giá trị của một điểm bất động không nhất thiết là một đỉnh, như @ex:delz-spheres sẽ cho thấy.

::: corollary cor:delz-local-minimum (Cực tiểu địa phương và cực tiểu toàn cục) {lean="none: Mathlib has no moment maps"}
Trong @thm:delz-convexity, cho $\xi \in \mathfrak{t}$ và $\mu_\xi = \langle\mu, \xi\rangle$. Mỗi cực tiểu địa phương của $\mu_\xi$ là một cực tiểu toàn cục, và mỗi cực đại địa phương là một cực đại toàn cục.
:::

::: proof
Cho $x$ là một điểm cực tiểu địa phương. Vì $\mu \colon M \to \Delta$ là ánh xạ mở theo @thm:delz-local-global, $\langle a - \mu(x), \xi\rangle \ge 0$ với mọi $a \in \Delta$ ở gần $\mu(x)$. Với $a \in \Delta$ bất kỳ và $s > 0$ nhỏ, điểm $\mu(x) + s(a - \mu(x))$ là một điểm như vậy. Vậy $\langle a - \mu(x), \xi\rangle \ge 0$. Với một cực đại, dùng $-\xi$.
:::

Vậy một hàm có hai cực đại địa phương với các độ cao khác nhau không bao giờ là một thành phần của một ánh xạ mômen như vậy.

## Các giả thiết

*Cần có một ánh xạ mômen.* Mặt xuyến $T^2$ với $dq \wedge dp$ có tác động của một đường tròn bởi các phép tịnh tiến theo $q$. Nó không có điểm bất động nào, và nó không có ánh xạ mômen, vì $dp$ không khớp.

*Cần có tính compact.* Hình vành khăn của @fig:delz-components là ảnh của một đa tạp không compact.

::: example ex:delz-spheres (Ba mặt cầu)
Cho một đường tròn tác động lên $S^2 \times S^2 \times S^2$ bởi phép quay mọi nhân tử, và cho các diện tích là $1$, $2$ và $4$. Ánh xạ mômen là $h_1 + h_2 + h_3$ với $h_1 \in [0, 1]$, $h_2 \in [0, 2]$ và $h_3 \in [0, 4]$. Tám điểm bất động có các giá trị $0, 1, \dots, 7$, và ảnh là $[0, 7]$. Chỉ giá trị đầu và giá trị cuối là các đỉnh. Với tác động của $T^3$, ảnh là một hình hộp có tám đỉnh.
:::

Nếu một xuyến con $T' \subseteq T$ tác động, thì ánh xạ mômen của nó là $\mu$ rồi đến phép chiếu $\mathfrak{t}^* \to (\mathfrak{t}')^*$. Vậy đa diện của nó là hình chiếu của $\Delta$. Hình chiếu của các đỉnh có thể là các đỉnh hoặc các điểm trong, như ví dụ cho thấy.

## Các nhóm không giao hoán

Cho một nhóm compact liên thông $G$ tác động lên một $M$ compact liên thông với một ánh xạ mômen đẳng biến. Ảnh trong $\mathfrak{g}^*$ là một hợp của các quỹ đạo đối phụ hợp, và nói chung nó không lồi. Một mặt cầu đối phụ hợp trong $\mathfrak{su}(2)^*$ là một ví dụ. Câu hỏi đúng là những quỹ đạo nào xuất hiện. Ta phát biểu câu trả lời mà không chứng minh. Nếu mỗi quỹ đạo được ghi lại bằng điểm của nó trong một buồng Weyl cố định, thì các điểm được ghi lại lập thành một đa diện lồi. Với các tác động chỉnh hình trên các đa tạp Kähler, Guillemin và Sternberg đã chứng minh điều này năm 1982 và năm 1984 [@guilleminsternberg1982; @guilleminsternberg1984]. Kirwan đã chứng minh trường hợp tổng quát năm 1984 [@kirwan1984]. Với $G = U(n)$, bản ghi của một ma trận Hermite là danh sách có thứ tự các trị riêng của nó.

::: check chk:delz-convexity
1. Một đường tròn tác động lên một $M$ compact liên thông với một ánh xạ mômen không phải là hằng. Vì sao có ít nhất hai điểm bất động?
2. Ảnh và các điểm bất động của tác động của $T^2$ trên $\mathbb{C}P^2$ trong @ex:momt-cpn-simplex là gì?
3. Bước nào của chứng minh phần 2 dùng tính lồi của $\Delta$?
:::
