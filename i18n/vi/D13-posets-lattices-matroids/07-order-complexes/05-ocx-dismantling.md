---
title: "Tháo rời một tập sắp thứ tự"
source: content/D13-posets-lattices-matroids/07-order-complexes/05-ocx-dismantling.md
source_hash: "cb8e3c15"
translator: agent
reviewed_by: ""
---

Ta có thể bỏ một số phần tử của một tập sắp thứ tự mà không làm đổi số đếm $\tilde{\chi}$ của phức thứ tự của nó. Mục này tìm các phần tử đó, bỏ chúng từng phần tử một, và nghiên cứu các tập sắp thứ tự co lại thành một phần tử theo cách này. Các tập sắp thứ tự đó cũng có một tính chất điểm bất động đối với các ánh xạ bảo toàn thứ tự.

Cho $x$ là một phần tử của một tập sắp thứ tự $P$. Một *phần tử phủ trên* của $x$ là một phần tử $u$ với $x \lessdot u$, và một *phần tử phủ dưới* là một phần tử $v$ với $v \lessdot x$. Ta gọi $x$ là *gỡ được* khi nó có đúng một phần tử phủ trên hoặc đúng một phần tử phủ dưới. Nhiều tác giả gọi các phần tử này là bất khả quy [@gargantiniottina2020]. Ta tránh từ đó, vì một phần tử bất khả quy đối với hội của một dàn (@def:dml-join-irreducible) có đúng một phần tử phủ dưới, và hai khái niệm này khác nhau ngoài các dàn.

Vì $P$ hữu hạn nên điều kiện này đơn giản. Mỗi $z > x$ nằm trên một phần tử phủ trên của $x$: lấy một xích tối đại của đoạn $[x, z]$, và lấy phần tử thứ hai của xích đó. Vậy $x$ có đúng một phần tử phủ trên $u$ khi và chỉ khi tập $\{z \in P : z > x\}$ có phần tử nhỏ nhất $u$. Khi đó mọi $z > x$ thỏa mãn $z \ge u$.

::: proposition prop:ocx-irreducible (Bỏ một phần tử) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Cho $x$ là một phần tử gỡ được của một tập sắp thứ tự hữu hạn $P$. Khi đó
$$ \tilde{\chi}\bigl( \Delta(P) \bigr) = \tilde{\chi}\bigl( \Delta(P \setminus \{x\}) \bigr) . $$
:::

::: proof
Trước hết cho $x$ có đúng một phần tử phủ trên $u$. Các mặt của $\Delta(P)$ không chứa $x$ chính là các mặt của $\Delta(P \setminus \{x\})$. Ta chỉ ra rằng các mặt chứa $x$ góp $0$ vào $\tilde{\chi}$. Cho $C$ là một xích với $x \in C$ và $u \notin C$. Mỗi phần tử của $C$ nằm dưới $x$ thì nằm dưới $u$. Mỗi phần tử của $C$ nằm trên $x$ thì nằm trên $u$, như đã chỉ ra trước mệnh đề. Vậy $C \cup \{u\}$ là một xích. Ánh xạ $C \mapsto C \cup \{u\}$ là một song ánh từ các xích chứa $x$ mà không chứa $u$ lên các xích chứa cả $x$ và $u$, với ánh xạ ngược $D \mapsto D \setminus \{u\}$. Hai xích của một cặp có số chiều chênh nhau $1$, nên các hạng tử của chúng triệt tiêu nhau.

Nếu $x$ có đúng một phần tử phủ dưới, ta áp dụng trường hợp thứ nhất cho tập sắp thứ tự đối ngẫu. Tập này có cùng các xích, nên có cùng phức thứ tự.
:::

::: definition def:ocx-dismantlable (Tập sắp thứ tự tháo dỡ được) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Một tập sắp thứ tự hữu hạn khác rỗng $P$ có $n$ phần tử là một **tập sắp thứ tự tháo dỡ được** (dismantlable poset) nếu ta có thể liệt kê các phần tử của nó thành $x_1, \dots, x_n$ như sau. Với mỗi $i < n$, phần tử $x_i$ gỡ được trong tập sắp thứ tự con $P \setminus \{x_1, \dots, x_{i-1}\}$.
:::

Vậy ta có thể tháo rời một tập sắp thứ tự tháo dỡ được cho tới khi chỉ còn một phần tử $x_n$, và ở mỗi bước ta bỏ một phần tử gỡ được. Một tập sắp thứ tự có một phần tử là tháo dỡ được. Một tập sắp thứ tự có phần tử lớn nhất $\hat{1}$ là tháo dỡ được: trước hết bỏ một phần tử tối đại của $P \setminus \{\hat{1}\}$; phần tử này có phần tử phủ trên duy nhất là $\hat{1}$. Sau đó ta lặp lại. *Vương miện* có bốn phần tử $a, b < c, d$ và không có quan hệ nào khác thì không tháo dỡ được, vì mỗi phần tử của nó có hai phần tử phủ trên hoặc hai phần tử phủ dưới.

::: corollary cor:ocx-dismantlable-euler (Một tập sắp thứ tự tháo dỡ được có số đếm bằng không) {lean="none: planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Nếu $P$ tháo dỡ được thì $\tilde{\chi}(\Delta(P)) = 0$.
:::

::: proof
Theo @prop:ocx-irreducible, mỗi bước của danh sách giữ nguyên $\tilde{\chi}$. Cuối cùng còn lại một phần tử, và một điểm có $\tilde{\chi} = 0$.
:::

Vậy nếu đoạn mở $(s, t)$ của một tập sắp thứ tự là tháo dỡ được thì $\mu(s, t) = 0$ theo @thm:ocx-hall. Phức thứ tự của vương miện bốn phần tử là một chu trình có bốn đoạn thẳng, với $\tilde{\chi} = -1 + 4 - 4 = -1$. Số này khác $0$, nên hệ quả cho một chứng minh thứ hai rằng vương miện không tháo dỡ được.

::: example ex:ocx-dismantle (Tháo rời một tập sắp thứ tự có sáu phần tử)
Cho $P$ có các phần tử $a$, $b$, $c$, $d$, $e$, $f$, với các quan hệ phủ $a, b \lessdot c$, $a, b \lessdot d$, $c, d \lessdot e$ và $d \lessdot f$. Bốn phần tử dưới của nó tạo thành một vương miện, và $e$ nằm trên cả bốn phần tử đó. Tập $P$ không có phần tử nhỏ nhất, không có phần tử lớn nhất, và không có phần tử nào so sánh được với mọi phần tử khác.

1. Phần tử $f$ có một phần tử phủ dưới duy nhất là $d$. Bỏ $f$.
2. Bây giờ $c$ có một phần tử phủ trên duy nhất là $e$. Bỏ $c$.
3. Bây giờ $a$ có một phần tử phủ trên duy nhất là $d$. Bỏ $a$, rồi bỏ $b$ vì cùng lý do.
4. Còn lại xích $d < e$. Bỏ $e$, và còn lại $d$.

Vậy $P$ tháo dỡ được, với danh sách $f, c, a, b, e, d$, và $\tilde{\chi}(\Delta(P)) = 0$. Phép đếm trực tiếp cho cùng kết quả: $\Delta(P)$ có $6$ đỉnh, $11$ đoạn thẳng và $6$ tam giác, và $-1 + 6 - 11 + 6 = 0$. @fig:ocx-dismantle cho thấy các bước đầu. Vương miện trong $P$ không bị bỏ đi cả khối: phần tử $e$ nằm trên nó làm cho $c$ gỡ được.
:::

::: figure fig:ocx-dismantle {fig=d13-ocx-dismantle width=0.95}
Tập sắp thứ tự của @ex:ocx-dismantle và ba bước đầu của quá trình tháo dỡ nó, từ trái sang phải. Trong mỗi hình, phần tử được đánh dấu là gỡ được, và đó là phần tử sẽ bị bỏ tiếp theo.
:::

## Điểm bất động

Một ánh xạ $f : P \to P$ là *bảo toàn thứ tự* nếu $x \le y$ kéo theo $f(x) \le f(y)$. Một tập sắp thứ tự $P$ có *tính chất điểm bất động* nếu mọi ánh xạ bảo toàn thứ tự $f : P \to P$ đều có một điểm bất động, tức là một phần tử $x$ với $f(x) = x$. Một xích khác rỗng có tính chất này: bắt đầu tại phần tử nhỏ nhất $x$, và để ý rằng $x \le f(x) \le f(f(x)) \le \dots$, dãy này dừng tại một điểm bất động. Vương miện không có tính chất này (@exr:ocx-crown).

::: theorem thm:ocx-rival (Định lý điểm bất động của Rival) {lean="none: Mathlib has order-preserving maps as `OrderHom` and fixed points of monotone maps on complete lattices, not this theorem; planned for Math3/D13/Ch07OrderComplex.lean, which is not written yet"}
Mọi tập sắp thứ tự hữu hạn khác rỗng tháo dỡ được đều có tính chất điểm bất động.
:::

::: proof
Ta quy nạp theo số phần tử. Một tập sắp thứ tự có một phần tử có tính chất này. Cho $P$ có $n \ge 2$ phần tử, và cho $x = x_1$ là phần tử đầu tiên của một danh sách như trong @def:ocx-dismantlable. Khi đó $Q = P \setminus \{x\}$ tháo dỡ được, với danh sách $x_2, \dots, x_n$. Theo giả thiết quy nạp, $Q$ có tính chất điểm bất động.

Trước hết cho $x$ có đúng một phần tử phủ trên $u$. Định nghĩa $r : P \to Q$ bởi $r(x) = u$ và $r(y) = y$ với $y \ne x$. Ta chỉ ra rằng $r$ bảo toàn thứ tự. Cho $y < z$. Nếu cả hai đều khác $x$ thì $r(y) < r(z)$. Nếu $y = x$ thì $z \ge u$ theo nhận xét trước @prop:ocx-irreducible, nên $r(y) = u \le z = r(z)$. Nếu $z = x$ thì $y < x < u$, nên $r(y) = y < u = r(z)$.

Cho $f : P \to P$ bảo toàn thứ tự. Ánh xạ $g : Q \to Q$, $g(y) = r(f(y))$, bảo toàn thứ tự, nên nó có một điểm bất động $y \in Q$ với $r(f(y)) = y$. Nếu $f(y) \ne x$ thì $f(y) = r(f(y)) = y$, và $y$ là một điểm bất động của $f$. Nếu $f(y) = x$ thì $y = r(x) = u$, nên $f(u) = x$. Vì $x < u$ nên $f(x) \le f(u) = x$. Áp dụng $f$ nhiều lần liên tiếp:
$$ x \ge f(x) \ge f^2(x) \ge f^3(x) \ge \dots . $$
Một tập sắp thứ tự hữu hạn không có xích giảm ngặt vô hạn, nên $f^{k+1}(x) = f^k(x)$ với một $k$ nào đó. Khi đó $f^k(x)$ là một điểm bất động của $f$.

Nếu $x$ có đúng một phần tử phủ dưới, ta áp dụng trường hợp thứ nhất cho tập sắp thứ tự đối ngẫu. Tập này có cùng các ánh xạ bảo toàn thứ tự và cùng các điểm bất động, và cùng danh sách đó chỉ ra rằng nó tháo dỡ được.
:::

Chứng minh cho thấy nhiều hơn phát biểu: nếu $x$ gỡ được và $P \setminus \{x\}$ có tính chất điểm bất động thì $P$ cũng có tính chất đó. Định lý này là của Rival [@rival1976]. Ta theo phát biểu trong [@gargantiniottina2020]. Do đó tập sắp thứ tự của @ex:ocx-dismantle có tính chất điểm bất động. Chương trình `examples/D13/ordercomplex` kiểm tra định lý trên mọi tập sắp thứ tự có nhiều nhất sáu phần tử, bằng cách tìm các ánh xạ không có điểm bất động.

::: check chk:ocx-dismantling

1. Những phần tử nào của hàng rào $a < b > c < d > e$ là gỡ được?
2. Cho $P$ có một phần tử nhỏ nhất. Chỉ ra rằng $P$ tháo dỡ được.
3. Trong @ex:ocx-dismantle, hãy liệt kê sáu tam giác của $\Delta(P)$.
:::
