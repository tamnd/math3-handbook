---
title: "Không mất bản số nào"
source: content/F9-forcing/06-independence-of-ch/03-cnch-cardinals.md
source_hash: "a8a4440f"
translator: agent
reviewed_by: ""
---

Cho $G$ là một bộ lọc generic trên $\operatorname{Fn}(\omega \times \omega, 2)$ đối với $M$, với các hàng $g_0, g_1, \dots$. Với mỗi $n$, đặt $f(n)$ là cột của số $1$ đầu tiên ở hàng $n$. Một người trong $M$ không thể biết hàm $f: \omega \to \omega$. Nhưng người này có thể nói gì về $f(3)$? Nếu điều kiện $p = \{((3, 0), 0), ((3, 1), 0), ((3, 4), 1)\}$ thuộc $G$, thì $f(3)$ là $2$, $3$ hoặc $4$. Đây là các giá trị mà các điều kiện dưới $p$ cho phép. Vậy $M$ có một *tập các giá trị có thể có* cho $f(3)$, và một tập như vậy cho mỗi $n$. Cả danh sách các tập này thuộc $M$, mặc dù $f$ không thuộc $M$.

## Ít giá trị có thể có

Bây giờ cho $f$ là một hàm bất kỳ thuộc $M[G]$ giữa các tập thuộc $M$. Nếu poset có ccc trong $M$, thì mỗi tập các giá trị có thể có là đếm được. Đây là nội dung của bổ đề tiếp theo, và @fig:cnch-approximation cho thấy điều đó.

::: figure fig:cnch-approximation {fig=f9-cnch-approximation width=0.9}
Một hàm mới $f$ và xấp xỉ của nó trong $M$. Trên mỗi điểm $a$ là tập đếm được $F(a)$ gồm các giá trị có thể có. Hàm $F$ thuộc $M$. Đồ thị của $f$ lấy một phần tử từ mỗi tập, và chỉ $M[G]$ biết phần tử nào.
:::

::: lemma lem:cnch-approximation (Xấp xỉ đếm được)
Cho $\mathbb{P} \in M$ có ccc trong $M$, và cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$. Cho $A, B \in M$, và cho $f \in M[G]$ là một hàm từ $A$ vào $B$. Khi đó có một hàm $F \in M$ với miền xác định $A$ sao cho với mỗi $a \in A$, hai điều sau đúng:

1. Ta có $f(a) \in F(a) \subseteq B$, và
2. Tập $F(a)$ đếm được trong $M$.
:::

::: proof
Cho $\dot{f} \in M^{\mathbb{P}}$ là một tên với $\dot{f}_G = f$. Theo @thm:fnam-truth, có một $p \in G$ cưỡng bức “$\dot{f}$ là một hàm từ $\check{A}$ vào $\check{B}$”. Với $a \in A$, đặt
$$ F(a) = \{b \in B : \text{một } q \le p \text{ nào đó cưỡng bức } \dot{f}(\check{a}) = \check{b}\} . $$ {#eq:cnch-possible}
Theo @thm:fnam-definability, đây là một định nghĩa trong $M$. Vậy $F \in M$.

*Giá trị đúng có mặt.* Đặt $b = f(a)$. Có một $r \in G$ cưỡng bức $\dot{f}(\check{a}) = \check{b}$. Cho $q \in G$ là một mở rộng chung của $p$ và $r$. Khi đó $q \le p$, và $q$ cưỡng bức $\dot{f}(\check{a}) = \check{b}$. Vậy $b \in F(a)$.

*Có ít giá trị.* Ta làm việc trong $M$. Cố định $a \in A$, và với mỗi $b \in F(a)$ chọn một điều kiện $q_b \le p$ cưỡng bức $\dot{f}(\check{a}) = \check{b}$. Cho $b \ne b'$. Một mở rộng chung của $q_b$ và $q_{b'}$ sẽ cưỡng bức rằng hàm $\dot{f}$ có hai giá trị khác nhau tại $\check{a}$. Vậy $q_b \perp q_{b'}$. Do đó các $q_b$ đôi một khác nhau, và $\{q_b : b \in F(a)\}$ là một phản xích. Theo ccc, phản xích này đếm được. Vậy $F(a)$ đếm được.
:::

Bộ lọc $G$ chỉ xuất hiện trong việc chọn $p$. Sau đó mọi việc diễn ra trong $M$.

::: example ex:cnch-approximation (Có ccc và không có ccc)
Với hàm $f$ ở đầu mục này, điều kiện rỗng cưỡng bức rằng $\dot{f}$ là một hàm, và khi đó $F(n) = \omega$ với mỗi $n$. Đây là một tập đếm được, như bổ đề nói.

Bây giờ cho $g$ là ánh xạ từ $\omega$ lên $\omega_1^M$ do $\operatorname{Fn}(\omega, \omega_1^M)$ cho. Mỗi điều kiện $p$ là hữu hạn, nên nó để ngỏ $g(n)$ với hầu hết mọi $n$. Với những $n$ này, tập các giá trị có thể có là toàn bộ $\omega_1^M$. Nếu có một $F$ như trong bổ đề, thì $\omega_1^M$ sẽ là hợp của các tập $F(n)$. Trong $M$, đây là hợp của đếm được tập đếm được, và điều đó là không thể. Vậy bổ đề sai với poset này. Poset này không có ccc, theo phần 2 của @prop:cnch-ccc.
:::

## Các bản số và các độ đồng cuối giữ nguyên

Giả sử $M[G]$ có một ánh xạ từ $\omega$ lên $\omega_1^M$. Theo bổ đề, $\omega_1^M$ sẽ là hợp của đếm được tập $F(n)$, mỗi tập đếm được trong $M$, và họ các tập này sẽ thuộc $M$. Điều đó là không thể, vì $M$ biết rằng hợp của đếm được tập đếm được là đếm được. Chứng minh của định lý là lập luận này cho mọi bản số chính quy.

::: theorem thm:cnch-ccc-cardinals (Các poset có ccc bảo toàn các bản số)
Cho $\mathbb{P} \in M$ có ccc trong $M$, và cho $G$ là một bộ lọc generic trên $\mathbb{P}$ đối với $M$.

1. Với mỗi số thứ tự giới hạn $\lambda \in M$, độ đồng cuối của $\lambda$ trong $M$ và trong $M[G]$ là như nhau.
2. Hai mô hình $M$ và $M[G]$ có cùng các bản số, và $\omega_\alpha^{M[G]} = \omega_\alpha^M$ với mỗi số thứ tự $\alpha \in M$.
:::

::: proof
*Bước 1: một bản số chính quy không đếm được $\kappa$ của $M$ là chính quy trong $M[G]$.* Cho $\delta < \kappa$, và cho $f \in M[G]$ là một hàm từ $\delta$ vào $\kappa$. Ta chỉ ra rằng $f$ bị chặn trong $\kappa$. Lấy $F \in M$ như trong @lem:cnch-approximation, với $A = \delta$ và $B = \kappa$. Ta làm việc trong $M$. Với mỗi $a < \delta$, tập $F(a)$ là một tập con đếm được của $\kappa$. Vì $\operatorname{cf} \kappa = \kappa > \omega$, tập này bị chặn, theo @lem:cof-bounded. Cho $h(a) < \kappa$ là số thứ tự nhỏ nhất lớn hơn mọi phần tử của $F(a)$. Tập $\{h(a) : a < \delta\}$ có ít hơn $\kappa$ phần tử, nên nó cũng bị chặn, chẳng hạn bởi $\beta < \kappa$. Khi đó $f(a) \in F(a)$ cho $f(a) < \beta$ với mỗi $a < \delta$.

Vậy trong $M[G]$, không có hàm nào từ một số thứ tự $\delta < \kappa$ vào $\kappa$ là đồng cuối. Do đó $\operatorname{cf} \kappa = \kappa$ trong $M[G]$. Một độ đồng cuối là một bản số (@prop:cof-cof-cof), nên $\kappa$ là một bản số chính quy trong $M[G]$.

*Bước 2: phần 1.* Cho $\lambda \in M$ là một số thứ tự giới hạn, và đặt $\kappa = \operatorname{cf} \lambda$ trong $M$. Có một hàm đồng cuối tăng ngặt $h: \kappa \to \lambda$ thuộc $M$. Trong $M[G]$, hàm $h$ vẫn có các tính chất này. Ta so sánh các độ đồng cuối của $\lambda$ và $\kappa$ trong $M[G]$, bằng @lem:cof-any-map. Nếu $c: \delta \to \kappa$ đồng cuối trong $\kappa$, thì $h \circ c$ đồng cuối trong $\lambda$. Nếu $c: \delta \to \lambda$ đồng cuối trong $\lambda$, thì ánh xạ gửi $a$ đến $\xi$ nhỏ nhất với $h(\xi) \ge c(a)$ đồng cuối trong $\kappa$. Vậy hai độ đồng cuối này bằng nhau trong $M[G]$. Trong $M$, bản số $\kappa$ là $\omega$ hoặc là một bản số chính quy không đếm được. Trong cả hai trường hợp, $\operatorname{cf} \kappa = \kappa$ trong $M[G]$: với $\omega$, vì nó là $\omega$ trong mỗi mô hình bắc cầu, và trong trường hợp còn lại, theo bước 1.

*Bước 3: phần 2.* Nếu $\kappa$ không là một bản số trong $M$, thì một ánh xạ thuộc $M$ cho thấy điều này, và ánh xạ đó thuộc $M[G]$. Vậy mỗi bản số của $M[G]$ là một bản số của $M$. Với chiều ngược lại, cho $\kappa$ là một bản số của $M$. Nếu $\kappa \le \omega$, thì $\kappa$ là một bản số trong mỗi mô hình bắc cầu. Nếu $\kappa$ là một bản số kế tiếp không đếm được trong $M$, thì nó chính quy trong $M$ (@thm:cof-successor-regular). Theo bước 1, nó là một bản số trong $M[G]$. Nếu $\kappa$ là một bản số giới hạn không đếm được trong $M$, thì nó là cận trên nhỏ nhất của các bản số kế tiếp của $M$ nhỏ hơn nó. Các bản số kế tiếp này là các bản số trong $M[G]$, và cận trên nhỏ nhất của các bản số là một bản số.

Vậy các bản số vô hạn của $M$ và của $M[G]$ là cùng các số thứ tự, theo cùng một thứ tự. Số $\alpha$ của một bản số vô hạn $\omega_\alpha$ là vị trí của bản số đó trong thứ tự này. Vậy $\omega_\alpha^{M[G]} = \omega_\alpha^M$.
:::

Với một poset có ccc trong $M$, ta có thể viết $\omega_1$ và $\omega_2$ mà không ghi mô hình, và $\aleph_\alpha$ cũng vậy.

::: example ex:cnch-preserved (Cái gì giữ nguyên và cái gì không)
Cho $M[G]$ là mở rộng bởi $\operatorname{Fn}(\omega_2^M \times \omega, 2)$. Các số thứ tự $\omega_1^M$ và $\omega_2^M$ là hai bản số không đếm được đầu tiên của $M[G]$, và $\omega_\omega^M$ có độ đồng cuối $\omega$ trong cả hai mô hình. Nhưng *lực lượng của các tập lũy thừa* có thể thay đổi. Mô hình $M$ có một song ánh giữa $\mathcal{P}(\omega) \cap M$ và một bản số nào đó, và $M[G]$ vẫn có song ánh này. Chỉ có điều, $\mathcal{P}(\omega) \cap M$ không còn là tập mọi tập con của $\omega$ nữa.
:::

::: pitfall
Định lý chỉ đúng theo một chiều. Một poset không có ccc trong $M$ vẫn có thể bảo toàn mọi bản số. Trong Mục 6.6 ta gặp một poset không có ccc mà bảo toàn $\omega_1$, và trong các chương tiếp theo ta tìm thấy những lý do khác để các bản số giữ nguyên.
:::

::: check chk:cnch-cardinals
1. Với hàm $f$ ở đầu mục này, đặt $p = \{((2, 0), 0), ((2, 1), 1), ((5, 3), 1)\}$. Tìm các tập $F(2)$ và $F(5)$ mà @eq:cnch-possible cho với $p$ này.
2. Trong chứng minh của @lem:cnch-approximation, ta dùng tiên đề chọn trong $M$ ở đâu?
3. Giả sử mỗi phản xích của $\mathbb{P}$ thuộc $M$ có nhiều nhất là $\aleph_1$ phần tử trong $M$. Tập $F(a)$ có thể có những lực lượng nào? Bước 1 của định lý có còn dùng được cho $\kappa = \omega_1^M$ không, và cho $\kappa = \omega_2^M$ thì sao?
4. Cho $\mathbb{P}$ có ccc trong $M$. Mô hình $M[G]$ có thể chứa một tập đếm được $X$ gồm các số thứ tự của $M$ sao cho mọi tập $Y \in M$ nhận $X$ làm tập con đều không đếm được trong $M$ hay không?
:::
