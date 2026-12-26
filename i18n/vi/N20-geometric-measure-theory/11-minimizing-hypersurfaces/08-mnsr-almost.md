---
title: "Tập gần cực tiểu hóa và vật cản"
source: content/N20-geometric-measure-theory/11-minimizing-hypersurfaces/08-mnsr-almost.md
source_hash: "4083affc"
translator: agent
reviewed_by: ""
---

Một bong bóng xà phòng không có diện tích nhỏ nhất trong mọi mặt. Nó có diện tích nhỏ nhất ứng với thể tích của nó. Một sợi dây vắt quanh một hình tròn có độ dài nhỏ nhất trong các đường cong không đi vào hình tròn. Trong cả hai trường hợp, không phải mọi tập so sánh đều được phép. Nhưng trong một hình cầu nhỏ, ràng buộc chỉ tốn ít.

::: definition def:mnsr-almost (Tập gần cực tiểu hóa) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $\Lambda \ge 0$ và $0 < r_0 \le \infty$. Một tập $E$ có chu vi hữu hạn địa phương trong $U$ là một **tập gần cực tiểu hóa** trong $U$ với các hằng số $\Lambda$ và $r_0$ nếu
$$ P(E; B(x, r)) \le P(F; B(x, r)) + \Lambda |E \Delta F| $$ {#eq:mnsr-almost}
với mỗi hình cầu $B(x, r) \Subset U$ có $r < r_0$ và mỗi tập đo được $F$ mà $\overline{E \Delta F}$ là một tập con compact của $B(x, r)$.
:::

Một tập cực tiểu hóa có $\Lambda = 0$. Số hạng $\Lambda |E \Delta F|$ không quá $\Lambda \omega_n r^n$, còn các chu vi có cỡ $r^{n-1}$. Nếu $E$ có các hằng số $\Lambda$ và $r_0$ thì $E_{x,\rho}$ có các hằng số $\rho \Lambda$ và $\frac{r_0}{\rho}$. Khi $\rho \to 0$, các tập phóng to ngày càng gần với các tập cực tiểu hóa. Cận $r_0$ là một phần của định nghĩa, vì ta thường chỉ có thể sửa lại một ràng buộc khi các thay đổi nằm trong những hình cầu nhỏ.

::: proposition prop:mnsr-volume (Ràng buộc thể tích) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $A \subset \mathbb{R}^n$ là bị chặn, mở và liên thông, và cho $E \subset A$ có $0 < |E| < |A|$ và $P(E; A) < \infty$. Giả sử $P(E; A) \le P(F; A)$ với mọi tập đo được $F \subset A$ có $|F| = |E|$. Khi đó $E$ là một tập gần cực tiểu hóa trong $A$ với một $\Lambda$ nào đó và một $r_0 > 0$ nào đó.
:::

::: proof
*Hai chỗ để sửa.* Nếu $P(E; A) = 0$ thì theo @thm:fper-relative, $|E \cap B|$ là $0$ hoặc $|B|$ với mỗi hình cầu $B \subset A$. Điều này không thể xảy ra, vì $A$ là liên thông. Độ đo $|D1_E|$ không có nguyên tử, vì $\mathcal{H}^{n-1}$ của một điểm là $0$. Vậy giá của nó chứa hai điểm khác nhau. Quanh chúng ta chọn các hình cầu đóng $B_1, B_2 \subset A$ có khoảng cách $2 r_0 > 0$, và các trường $T_i \in C_c^\infty(A; \mathbb{R}^n)$ có giá nằm ở phần trong của $B_i$ và $\int_E \operatorname{div} T_i \, dy = 1$.

*Phép sửa.* Với $|t|$ nhỏ, ánh xạ $\varphi_t(y) = y + t T_i(y)$ là một vi phôi của $B_i$, và độ thay đổi của thể tích
$$ g_i(t) = |\varphi_t(E \cap B_i)| - |E \cap B_i| = \int_{E \cap B_i} \big( \det(I + t \, DT_i) - 1 \big) \, dy $$ {#eq:mnsr-repair}
là một đa thức với $g_i(0) = 0$ và $g_i'(0) = 1$. Vậy có một $t_0 > 0$ sao cho với $i = 1, 2$, mỗi số $a$ có $|a| \le \frac{t_0}{2}$ có dạng $a = g_i(t)$ với $|t| \le 2|a|$. Công thức đổi biến và @thm:fper-approximation cho một hằng số $C$ với $P(\varphi_t(E); B_i) \le (1 + C|t|) \, P(E; B_i)$ khi $|t| \le t_0$.

*Phép so sánh.* Cho $B = B(x, r) \Subset A$ với $r < r_0$, và cho $F$ như trong @def:mnsr-almost. Hình cầu $B$ có đường kính nhỏ hơn $2r_0$, nên nó không gặp cả $B_1$ lẫn $B_2$. Cho $B_i$ là một hình cầu mà nó không gặp. Nếu $|E \Delta F| \le \frac{t_0}{2}$, lấy $t$ với $g_i(t) = |E| - |F|$, và thay $F \cap B_i = E \cap B_i$ bằng $\varphi_t(E \cap B_i)$. Tập mới có thể tích $|E|$. Vậy ta có
$$ P(E; A) \le P(F; A) + C |t| \, P(E; A) , \qquad |t| \le 2 |E \Delta F| . $$
Nếu $|E \Delta F| > \frac{t_0}{2}$ thì $P(E; A) \le \frac{2}{t_0} P(E; A) \, |E \Delta F|$. Trong cả hai trường hợp, @eq:mnsr-almost đúng với $\Lambda = \big( 2C + \frac{2}{t_0} \big) P(E; A)$, vì $E$ và $F$ trùng nhau ở ngoài một tập con compact của $B$.
:::

::: proposition prop:mnsr-obstacle (Vật cản) {lean="none: Mathlib has no sets of finite perimeter"}
Cho $O$ là một tập gần cực tiểu hóa trong $U$ với các hằng số $\Lambda$ và $r_0$. Cho $E \supset O$ có chu vi hữu hạn địa phương trong $U$, và giả sử @eq:mnsr-minimizer đúng với mọi tập so sánh $F$ có $F \supset O$. Khi đó $E$ là một tập gần cực tiểu hóa trong $U$ với cùng các hằng số.
:::

::: proof
Cho $B$ và $F$ như trong @def:mnsr-almost, với $P(F; B) < \infty$. Vì $O \subset E$, ta có $(F \cup O) \Delta E \subset F \Delta E$, nên $F \cup O$ là một tập so sánh được phép. Ta cũng có $O \setminus (F \cap O) \subset E \setminus F$, nên $F \cap O$ là một tập so sánh cho $O$. Với @prop:fper-union, ta được
$$ P(E; B) \le P(F \cup O; B) \le P(F; B) + P(O; B) - P(F \cap O; B) \le P(F; B) + \Lambda |E \setminus F| . $$
:::

::: example ex:mnsr-string (Một sợi dây vắt qua một hình tròn)
Một hình tròn bán kính $\rho$ là một tập gần cực tiểu hóa trong mặt phẳng với $\Lambda = \frac2\rho$ (@exr:mnsr-ball-almost). Cho hình tròn đơn vị là vật cản, và kéo căng một sợi dây vắt qua nó từ $(-2, 0)$ tới $(2, 0)$. Sợi dây gồm hai đoạn thẳng có độ dài $\sqrt3$ và một cung có góc $60°$. Nó có độ dài $2\sqrt3 + \frac\pi3 = 4.51130$. Tại các điểm $(\pm\frac12, \frac{\sqrt3}{2})$, độ cong của nó nhảy từ $0$ lên $1$. Vậy biên thuộc lớp $C^1$ với pháp tuyến Lipschitz, nhưng nó không thuộc lớp $C^2$. *Một tập gần cực tiểu hóa kém trơn hơn một tập cực tiểu hóa.*
:::

## Hai định lý không kèm chứng minh

Ta phát biểu định lý chính quy cho các tập gần cực tiểu hóa ở dạng của Cicalese và Leonardi [@cicaleseleonardi2012], hai tác giả này dẫn tới Tamanini [@tamanini1982]. Cho $0 < \gamma < 1$ và cho $E \subset \mathbb{R}^n$ thỏa mãn
$$ P(E; B(x, r)) \le P(F; B(x, r)) + \Lambda' r^{n-1+2\gamma} $$ {#eq:mnsr-tamanini}
với mọi $x \in \mathbb{R}^n$, mọi $0 < r < r_0$ và mọi $F$ như trong @def:mnsr-almost. *Khi đó $\partial^*E$ là một siêu mặt lớp $C^{1,\gamma}$, và số chiều của $\partial E \setminus \partial^*E$ không quá $n - 8$.* Với $n < 8$, không có điểm kỳ dị nào. Một tập gần cực tiểu hóa trong $\mathbb{R}^n$ thỏa mãn @eq:mnsr-tamanini với $\gamma = \frac12$ và $\Lambda' = \Lambda \omega_n$. Số $8$ là số mà Chương 12 tìm ra cho các tập cực tiểu hóa. Chứng minh theo kế hoạch của chương này, nhưng biên không dừng, nên một sự giảm của độ dôi thay cho @thm:vrfd-allard. Về ràng buộc thể tích, xem thêm [@gonzalezmassaritamanini1983].

Mọi kết quả của ta đều là kết quả ở phần trong. Điều gì xảy ra tại biên cho trước? Cho $\Gamma$ là một đa tạp con trơn, compact, có định hướng, có số chiều $n - 2$ trong $\mathbb{R}^n$ và không có biên, và cho $T$ là một dòng nguyên có khối lượng nhỏ nhất với $\partial T = \Gamma$, như trong Chương 8. *Hardt và Simon đã chứng minh rằng $T$ không có điểm kỳ dị nào trên $\Gamma$* [@hardtsimon1979]. Các điểm chính quy trên $\Gamma$ thuộc hai loại. Tại một điểm *một phía*, ở gần điểm đó $T$ là một siêu mặt trơn với biên $\Gamma$. Tại một điểm *hai phía*, $\Gamma$ nằm ở bên trong một siêu mặt trơn có các số bội khác nhau ở hai phía của $\Gamma$. Với hai đường tròn đồng tâm trong một mặt phẳng có cùng định hướng, $T$ là tổng của hai hình tròn, và mật độ trên đường tròn trong là $\frac32$. Các bài tổng quan và các kết quả cho đối chiều cao hơn có trong [@delellisdephilippishirschmassaccesi2023].

::: check chk:mnsr-almost
1. Cho $E$ là một tập gần cực tiểu hóa. Phần bù của nó có phải cũng vậy không?
2. Vì sao chứng minh của @prop:mnsr-volume cần hai hình cầu $B_1$ và $B_2$?
3. Biên của một tập gần cực tiểu hóa trong mặt phẳng có thể có điểm góc không?
:::
