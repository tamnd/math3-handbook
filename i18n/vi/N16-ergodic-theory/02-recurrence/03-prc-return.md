---
title: "Thời gian quay lại"
source: content/N16-ergodic-theory/02-recurrence/03-prc-return.md
source_hash: "411f415c"
translator: agent
reviewed_by: ""
---

Trong mục này $(X, \mathcal{B}, \mu, T)$ là một hệ và $\mu(A) > 0$.

## Thời gian quay lại và ánh xạ cảm sinh

::: definition def:prc-return-time (Thời gian quay lại và phép biến đổi cảm sinh)
**Thời gian quay lại một tập** $A$ là hàm $r_A(x) = \min \{ n \ge 1 : T^n x \in A \}$ trên $X$, với $r_A(x) = \infty$ nếu không có $n$ như vậy. Cho $\mu_A(E) = \mu(A \cap E) / \mu(A)$, một độ đo xác suất trên $A$. **Phép biến đổi cảm sinh** của $T$ trên $A$ là $T_A x = T^{r_A(x)} x$, với các điểm $x$ của $A$ có $r_A(x) < \infty$.
:::

Tập $\{r_A \le n\}$ là $T^{-1}A \cup \dots \cup T^{-n}A$, nên $r_A$ đo được. Theo @thm:prc-poincare các điểm của $A$ quay lại vô hạn lần có độ đo đầy đủ trong $A$, và $T_A$ ánh xạ tập này vào chính nó.

Ánh xạ $T_A$ có bảo toàn độ đo $\mu_A$ không? Nếu $T$ khả nghịch, các mảnh $\{r_A = n\}$ của $A$ có các ảnh rời nhau dưới $T^n$, và các ảnh này lấp đầy $A$, sai khác một tập không. Khi không có ánh xạ ngược, các ảnh có thể chồng lên nhau. Vì vậy ta đếm các điểm *trước khi* chúng đi vào $A$. Với $n \ge 0$ và $C \subseteq A$ đặt
$$ E_n(C) = \{ x : T^n x \in C , \; T^j x \notin A \text{ với } 0 \le j < n \} , \qquad E_n = E_n(A) . $$ {#eq:prc-entry-sets}
Vậy $E_n$ là tập các điểm đi vào $A$ lần đầu tại thời điểm $n$, trong đó thời điểm $0$ cũng được tính. Các tập $E_0 = A, E_1, E_2, \dots$ đôi một rời nhau, và $E_0(C) = C$.

::: lemma lem:prc-entry (Một bước trước khi đi vào)
Với $n \ge 0$ và $C \subseteq A$, tập $T^{-1}E_n(C)$ là hợp rời của $E_{n+1}(C)$ và $\{ x \in A : r_A(x) = n + 1, \; T_A x \in C \}$. Do đó
$$ \mu(E_n(C)) = \mu(E_{n+1}(C)) + \mu( \{ x \in A : r_A(x) = n + 1, \; T_A x \in C \} ) . $$ {#eq:prc-entry}
:::

::: proof
Điểm $Tx$ thuộc $E_n(C)$ khi và chỉ khi $T^{n+1} x \in C$ và $T^j x \notin A$ với $1 \le j \le n$. Nếu $x \notin A$, điều này nói rằng $x \in E_{n+1}(C)$. Nếu $x \in A$, nó nói rằng $x$ quay lại $A$ lần đầu tại thời điểm $n + 1$, ở một điểm của $C$. Đẳng thức được suy ra vì $T$ bảo toàn $\mu$, kể cả khi $\mu(X) = \infty$.
:::

::: proposition prop:prc-induced (Phép biến đổi cảm sinh bảo toàn độ đo)
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ và $\mu(A) > 0$. Khi đó $\mu_A(T_A^{-1} C) = \mu_A(C)$ với mỗi $C \subseteq A$.
:::

::: proof
Cộng @eq:prc-entry với $n = 0, 1, \dots, N - 1$. Ta được
$$ \mu(C) = \mu(E_N(C)) + \mu( \{ x \in A : r_A(x) \le N, \; T_A x \in C \} ) . $$ {#eq:prc-entry-sum}
Các tập $E_N$ rời nhau trong một không gian có độ đo $1$, nên $\mu(E_N(C)) \le \mu(E_N) \to 0$. Số hạng cuối dần tới $\mu(T_A^{-1}C)$ theo tính liên tục của độ đo.
:::

## Định lý Kac

::: theorem thm:prc-kac (Kac)
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ và $\mu(A) > 0$. Khi đó
$$ \int_A r_A \, d\mu = \mu\Big( \bigcup_{n \ge 0} T^{-n}A \Big) , $$ {#eq:prc-kac}
tức độ đo của tập các điểm có lúc đi vào $A$. Nếu hệ là ergodic thì tích phân này bằng $1$, và trung bình của $r_A$ theo độ đo $\mu_A$ là $1/\mu(A)$.
:::

Đây là **định lý Kac về thời gian quay lại**. Với $T$ khả nghịch, định lý có một hình minh họa. Trên mỗi $x \in A$ hãy dựng một cột gồm $r_A(x)$ tầng, với các điểm $x, Tx, \dots, T^{r_A(x) - 1}x$ nằm trên các tầng đó (@fig:prc-kac). Sai khác một tập không, các cột chứa mỗi điểm có lúc đi vào $A$ đúng một lần.

::: figure fig:prc-kac {fig=n16-prc-kac width=0.85}
Các cột trên $A = [0, 0.1)$ cho phép quay theo $\frac{\sqrt5 - 1}{2}$. Mỗi bước ánh xạ đi lên một tầng, và từ tầng trên cùng nó trở về $A$. Tất cả các tầng cộng lại có diện tích $1$.
:::

::: proof
Lấy $C = A$ trong @eq:prc-entry, và cộng các đẳng thức với $n = m, m + 1, \dots$. Vì $\mu(E_N) \to 0$ và hầu mọi điểm của $A$ quay lại, ta có
$$ \mu(E_m) = \sum_{n \ge m} \mu( A \cap \{r_A = n + 1\} ) = \mu( A \cap \{r_A > m\} ) , \qquad m \ge 0 . $$ {#eq:prc-kac-tail}
Tổng các vế trái theo $m \ge 0$ là độ đo của $\bigcup_m E_m = \bigcup_m T^{-m}A$. Trên $A$ ta có $r_A = \sum_{m \ge 0} 1_{\{r_A > m\}}$, nên tổng các vế phải là $\int_A r_A \, d\mu$ (@prop:mct-series). Với một hệ ergodic, hợp này có độ đo $1$ theo @thm:mps-ergodic-forms.
:::

## Hai ví dụ

::: example ex:prc-golden (Phép quay vàng)
Cho $\alpha = \frac{\sqrt5 - 1}{2} = 0.6180\dots$, $Tx = x + \alpha \bmod 1$ và $A = [0, 0.1)$. Trong các số $\alpha, 2\alpha, \dots, 13\alpha$, chỉ có $5\alpha = 3 + 0.0902$, $8\alpha = 5 - 0.0557$ và $13\alpha = 8 + 0.0344$ cách một số nguyên không quá $0.1$. Vậy $r_A = 5$ với $x < 0.0098$, $r_A = 8$ với $x \ge 0.0557$, và $r_A = 13$ ở giữa, nơi $x + 0.0344 < 0.1$. Tỉ lệ của các phần này trong $A$ là $0.0983$, $0.4427$ và $0.4590$. Trung bình là $5 \cdot 0.0983 + 8 \cdot 0.4427 + 13 \cdot 0.4590 = 10 = 1 / m(A)$, sai khác do làm tròn. Đây là định lý Kac, vì phép quay này ergodic (@thm:mps-rotation). Ánh xạ $T_A$ xếp ba khoảng theo thứ tự ngược lại (@fig:prc-golden).
:::

::: figure fig:prc-golden {fig=n16-prc-golden width=0.9}
Phép biến đổi cảm sinh của phép quay vàng trên $A = [0, 0.1)$. Thanh trên: các phần của $A$ có thời gian quay lại $5$, $13$ và $8$. Thanh dưới: ảnh của chúng dưới $T_A$.
:::

::: example ex:prc-coin (Hai từ trong các lần tung đồng xu)
Cho $T$ là phép dịch trên các dãy lần tung một đồng xu cân đối, và cho $A$ là tập trụ của một từ gồm ba ký hiệu. Hệ này ergodic (@prop:mps-bernoulli-ergodic) và $\mu(A) = \frac18$. Vậy sau từ $000$ ta chờ trung bình $8$ lần tung tới lần xuất hiện $000$ kế tiếp, và sau $001$ cũng chờ trung bình $8$ lần tới $001$ kế tiếp.

Nếu bắt đầu khi chưa tung lần nào, trung bình phải tung bao nhiêu lần thì từ đó hoàn thành? Trung bình này hữu hạn, vì mỗi khối ba lần tung là từ đã cho với xác suất $\frac18$. Với $000$, cho $e_j$ là số lần tung trung bình còn phải chờ nếu $j$ lần tung cuối là $0$. Khi đó $e_0 = 1 + \frac12 e_1 + \frac12 e_0$, $e_1 = 1 + \frac12 e_2 + \frac12 e_0$ và $e_2 = 1 + \frac12 e_0$, nên $e_0 = 14$. Với $001$, một chữ số bằng không thứ ba liên tiếp không làm mất gì, nên phương trình cuối trở thành $e_2 = 1 + \frac12 e_2$, và $e_0 = 8$.
:::

Vì sao $14$ và $8$ khác nhau? Từ $000$ xuất hiện thành từng nhóm: lần tung kế tiếp hoàn thành thêm một $000$ với xác suất $\frac12$, và để bù lại, các lần chờ khác phải dài. Một điểm xuất phát tại một thời điểm ngẫu nhiên có nhiều khả năng rơi vào một khoảng trống dài. @exr:prc-waiting làm điều này chính xác: trung bình của $r_A$ trên $X$ là $\frac12 \int_A r_A (r_A + 1) \, d\mu$.

Định lý Kac không cho biết phân phối của thời gian quay lại. Với $000$, các thời gian quay lại $1, 2, \dots, 8$ có các xác suất
$$ \tfrac12, \; 0, \; 0, \; \tfrac{1}{16}, \; \tfrac{1}{32}, \; \tfrac{1}{32}, \; \tfrac{1}{32}, \; \tfrac{7}{256} , $$ {#eq:prc-law}
như @alg:prc-returns tính được (@fig:prc-geometric).

::: figure fig:prc-geometric {fig=n16-prc-geometric width=1.0}
Phân phối của thời gian quay lại $r$ của từ $000$. (a) Các xác suất, cùng mật độ $\frac18 e^{-t/8}$ của phân phối mũ có trung bình $8$ (nét đứt). (b) Đuôi $P(r > n)$, và $e^{-t/8}$ (nét đứt).
:::

::: pitfall pit:prc-kac (Trung bình nào?)
Trung bình $1/\mu(A)$ được lấy trên các điểm của $A$. Nó không phải là thời gian chờ trung bình từ một điểm ngẫu nhiên của $X$. Nó cũng cần điều kiện hầu mọi điểm đi vào $A$. Với ánh xạ đồng nhất, $r_A = 1$ trên $A$.
:::

Bây giờ trở lại với chất khí. Giả sử mỗi phân tử trong $100$ phân tử ở nửa trái với xác suất $\frac12$, độc lập với các phân tử khác. Tập $A$ mà ở đó tất cả đều ở bên trái có độ đo $2^{-100}$. Nếu hệ là ergodic, thời gian quay lại trung bình là $2^{100} = 1.27 \cdot 10^{30}$ bước. Với mỗi giây một bước, đó là $4 \cdot 10^{22}$ năm.

::: check chk:prc-return
1. Cho $T$ là phép quay theo $\frac14$ và $A = [0, \frac18)$. Tìm $r_A$ trên $A$, tích phân trong @eq:prc-kac, và tập các điểm có lúc đi vào $A$.
2. Từ nào trong hai từ $00$ và $01$ có thời gian chờ trung bình lớn hơn khi bắt đầu mà chưa tung lần nào? Từ nào có thời gian quay lại trung bình lớn hơn?
3. Giả sử hệ là ergodic và $r_A \le 1/\mu(A)$ trên $A$. Chứng minh rằng $r_A$ là hằng số hầu khắp nơi trên $A$.
:::
