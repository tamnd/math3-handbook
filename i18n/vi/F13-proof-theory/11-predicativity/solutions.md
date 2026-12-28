---
title: "Lời giải"
source: content/F13-proof-theory/11-predicativity/solutions.md
source_hash: "5ec7c578"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pdic-opening

1. Ta có $\omega^{\varepsilon_0 \cdot 2 + 1} = \omega^{\varepsilon_0} \cdot \omega^{\varepsilon_0} \cdot \omega = \varepsilon_0^2 \cdot \omega$.
2. Mọi phần tử đều bằng $\varepsilon_0$, vì $\omega^{\varepsilon_0} = \varepsilon_0$. Ta phải bắt đầu ở trên điểm bất động, chẳng hạn với $\varepsilon_0 + 1$.
3. Một số thứ tự $\varepsilon_\alpha$ là một lũy thừa của $\omega$. Nhưng $\varepsilon_0 \cdot 2 = \omega^{\varepsilon_0} \cdot 2$ có hai số hạng ở dạng chuẩn Cantor. Ta cũng có thể tính $\omega^{\varepsilon_0 \cdot 2} = \varepsilon_0^2 > \varepsilon_0 \cdot 2$.
:::

::: answer chk:pdic-veblen

1. Ta có $\varphi_0(\varphi_2(3)) = \varphi_2(3) < \varphi_1(\varphi_2(3) + 1)$. Hai số đầu bằng nhau, vì $\varphi_0$ giữ nguyên các giá trị của $\varphi_2$. Số thứ ba lớn hơn $\varphi_1(\varphi_2(3)) = \varphi_2(3)$.
2. Ta có $\varphi_1(\varphi_2(\beta)) = \varphi_2(\beta)$. Vậy đó là các giá trị $\varphi_2(\beta)$ nhỏ hơn $\varphi_3(0)$. Chúng là các $\varphi_2(\beta)$ với $\beta < \varphi_3(0)$, vì $\varphi_2(\varphi_3(0)) = \varphi_3(0)$.
3. Số $\varepsilon_{\omega} = \varphi_1(\omega)$ nhỏ hơn $\Gamma_0$, và $\varepsilon_{\omega} + 5$ cũng vậy. Theo @prop:pdic-gamma-closed, giá trị của $\varphi$ ở hai số thứ tự này cũng nhỏ hơn $\Gamma_0$.
:::

::: answer chk:pdic-codes

1. Số thứ nhất là $\varphi_1(1 + 1 + 1)$, vì $\varphi_0$ giữ nguyên số ấy. Số $\varepsilon_0^2 = \omega^{\varepsilon_0 \cdot 2}$ có mã $\varphi_0(\varphi_1(0) + \varphi_1(0))$. Số thứ ba đã là một mã: $\varphi_2(\varphi_1(1 + 1 + 1 + 1 + 1))$. Đối số là một số hạng duy nhất, nhưng chỉ số 1 của nó nhỏ hơn 2.
2. Biểu thức thứ nhất vi phạm quy tắc 1, vì đối số là một số hạng duy nhất với chỉ số lớn hơn. Biểu thức thứ hai vi phạm quy tắc 2: nó là $1 + \omega$, và các số hạng đi lên.
3. Các chỉ số là $1 < 2$. Vậy hãy so sánh $\varphi_0(\varphi_2(0) + 1)$ với $\varphi_2(1)$. Các chỉ số là $0 < 2$. Vậy hãy so sánh $\varphi_2(0) + 1$ với $\varphi_2(1)$. Các số hạng đầu có cùng chỉ số, và $0 < 1$. Câu trả lời là $<$.
:::

::: answer chk:pdic-girard-hirst

1. Các số 1, 3 và 4 đúng ở giai đoạn 4. Thứ tự là $0 < 2 < 4 < 3 < 1$.
2. Ta có $a_3 = \omega^T \cdot 2 + \omega^{(1, 0)} \cdot 2 + \omega^{(3, 1)}$ và $a_4 = \omega^T \cdot 2 + \omega^{(1, 0)} \cdot 2 + \omega^{(3, 0)} \cdot 6 + \omega^{(4, 1)}$.
3. Câu “số $n$ là đúng” nói về mọi giai đoạn sau đó. Nó là một công thức $\Pi^0_1$, và $\mathsf{RCA}_0$ không nhất thiết có tập các số đúng. Vì vậy ở trong lý thuyết này, ta không thể đi qua chúng. Dãy giảm đến từ nguyên lý, thông qua $\omega^{X'}$.
:::

::: answer chk:pdic-ramified

1. Chỉ số lớn nhất là 3, nên tầng là 3. Phần $\exists Y^1 \, \neg Y^1(1)$ có hạng $\omega$, và với $\vee$ ta được $\omega + 1$. Toàn bộ công thức có hạng $\max(\omega \cdot 3, \omega + 2) = \omega \cdot 3$.
2. Mọi tập ở một tầng hữu hạn. Hạng là $\max(\omega \cdot \omega, 1) = \omega^2$.
3. Tập $B$ được định nghĩa bằng một lượng từ trên các tập ở tầng 0, và $B$ ở tầng 1. Vậy tập này không nói về chính nó. Lượng từ $\exists Y^2$ đến sau, và nó chạy trên những thứ đã có từ trước.
:::

::: answer chk:pdic-elimination

1. Ta có $\omega \cdot 2 = \omega + \omega^1$. Vậy hai bước với $\gamma = 1$ cho chiều cao $\varphi_1(\varphi_1(\varepsilon_0)) = \varepsilon_{\varepsilon_{\varepsilon_0}}$.
2. Ở những dòng cuối, cho chiều cao sau phép cắt. Ở đó chứng minh dùng $\varphi_{\delta}(\varphi_{\gamma}(\alpha)) = \varphi_{\gamma}(\alpha)$. Chỉ số $\delta$ phụ thuộc vào hạng của phép cắt, và nó có thể là một số thứ tự tùy ý nhỏ hơn $\gamma$.
3. Một trường hợp riêng $F(A)$ với một tập $A$ ở tầng $\delta$ có thể có hạng $\omega \cdot \delta$ hoặc lớn hơn, và hạng này có thể bằng hoặc lớn hơn hạng của $\forall X^{\delta} F$. Khi đó phép cắt mới không được phép dùng.
:::

::: answer chk:pdic-gamma

1. Ta có $\rho = \omega = 0 + \omega^1$. Chiều cao khi không có phép cắt là $\varphi_1(\varepsilon_0) = \varepsilon_{\varepsilon_0}$, và kiểu nhiều nhất là $2^{\varepsilon_{\varepsilon_0}} = \varepsilon_{\varepsilon_0}$.
2. Tập $\{ x : X(x) \}$ ở tầng 0. Vậy @eq:pdic-inversion cho $\vdash^{\alpha}_{\rho} \mathrm{TI}_\sqsubset(X)$ với cùng $\alpha$ và $\rho$, và tính chất 2 của định nghĩa áp dụng được.
3. Không. Định lý của Feferman và Schütte nói về các hệ của chính họ, còn các số thứ tự đạt tới được thì được định nghĩa theo một cách khác. Điều ấy sẽ cho thấy rằng mô hình của ta yếu hơn các hệ của họ.
:::

::: answer chk:pdic-kruskal

1. Có, theo hai cách. Gốc phải đi đến gốc, vì không nút nào khác có hai nút ở dưới nó. Khi đó hai nút còn lại đi đến một trong hai nhánh, theo đúng thứ tự của chúng.
2. Một gốc với năm lá có số thứ tự $F_4(0, 0) = \varphi_0(0) = 1$. Cây thứ hai có số thứ tự $1 + 1 = 2$.
3. Các chữ cái của những từ $w_0, w_1, \dots$ đến từ các cây $T_i$ khác nhau. Bổ đề Higman cần một tựa thứ tự tốt duy nhất chứa tất cả các chữ cái này.
:::

::: answer chk:pdic-computing

1. Đó là $\varepsilon_0$, $\varepsilon_1$, $\varphi_2(0)$, $\varphi_{\omega}(0)$ và $\varphi_{\varepsilon_0}(0)$: các mã gồm một số hạng duy nhất với chỉ số lớn hơn 0.
2. Giá trị $E(x, y)$ dùng $E(x, d)$ với các con $d$ của $y$, và dùng $E(c, d)$ với các con của cả hai nút. Mọi giá trị này phải có sẵn khi ta điền $E(x, y)$.
3. Cho cả hai cây là gốc với một lá và một nhánh gồm hai nút. Nếu trong $S$ lá đứng trước và trong $T$ nhánh đứng trước thì lá lấy mất nhánh, và không còn gì cho nhánh của $S$.
:::

## Bài tập

::: solution exr:pdic-sort
Ta có $\omega^{\varepsilon_0 + 1} < \varepsilon_0^2 < \varepsilon_1 < \varphi_2(0)$. Các mã là $\varphi_0(\varphi_1(0) + 1)$, $\varphi_0(\varphi_1(0) + \varphi_1(0))$, $\varphi_1(1)$ và $\varphi_2(0)$. Hai số đầu là các lũy thừa của $\omega$ với các số mũ $\varepsilon_0 + 1 < \varepsilon_0 \cdot 2$. Số mũ của số thứ hai nhỏ hơn $\varepsilon_1$, nên lũy thừa cũng vậy. Và $\varphi_1(1) < \varphi_1(\varphi_2(0)) = \varphi_2(0)$.
:::

::: solution exr:pdic-normal-forms

1. Ta có $\omega^{\omega^{\varepsilon_2}} = \varepsilon_2$, với mã $\varphi_1(1 + 1)$.
2. Ta có $\omega^{\varepsilon_0} = \varepsilon_0$, và $\omega$ biến mất khi đứng trước $\varepsilon_0$. Mã là $\varphi_1(0) + \varphi_1(0)$.
3. Cho $c$ là $\varphi_1(\varphi_3(1) + \varphi_1(0))$. Đây là một số hạng, vì đối số của nó là một tổng của hai số hạng. Nó là một điểm bất động của $\varphi_0$, nên tích với $\omega$ là $\omega^{c + 1}$, với mã $\varphi_0(c + 1)$.
:::

::: solution exr:pdic-tree-pairs

1. Có. Lá đi đến lá. Con có hai lá đi đến nút có hai lá ở dưới gốc hai cạnh. Một cạnh của $S$ trở thành một đường đi có hai cạnh.
2. Không. Nếu gốc của $S$ đi đến gốc của $T$ thì hai nhánh của $S$ phải đi đến những cây con khác nhau tại các nút con của $T$. Một nhánh có hai nút và không vừa với lá. Nếu gốc của $S$ đi đến một nút ở dưới gốc của $T$ thì $S$ nằm trong hình sao có ba lá. Ở dưới tâm của hình sao này không có đường đi nào có ít nhất một cạnh, nên không nhánh nào vừa.
:::

::: solution exr:pdic-rank
Chỉ $x = 0$ thỏa mãn $C$. Nếu $x \ne 0$ thì tập $\{ x \}$ chứa $x$ và không chứa 0. Công thức $C(x)$ có hạng $\omega$. Mũi tên cộng thêm 1, và $\forall x$ cộng thêm 1, nên câu này có hạng $\omega + 2$. Với $x = 5$, hãy lấy $A = \{ y : y = 5 \}$. Trường hợp riêng là $5 = 5 \rightarrow 0 = 5$, nó sai và có hạng 1. Tập $\{ x : C(x) \}$ ở tầng 1, nên nó không được đứng ở chỗ của $X^1$. Nó được đứng ở chỗ của $X^2$.
:::

::: solution exr:pdic-epsilon-table
Ta dùng quy nạp theo $\beta$. Hàm $\varphi_1$ liệt kê các điểm bất động của $\xi \mapsto \omega^\xi$. Điểm đầu tiên là $\varepsilon_0 = e_0$ (@prop:oar-epsilon-zero).

Cho $\varphi_1(\beta) = e_\beta$. Tháp trên $e_\beta + 1$ tăng ngặt, vì $e_\beta + 1 < \omega^{e_\beta + 1}$ và các lũy thừa giữ quan hệ $<$. Vì các lũy thừa là liên tục, giới hạn của tháp là một điểm bất động, và nó lớn hơn $e_\beta$. Nếu $\xi > e_\beta$ là một điểm bất động tùy ý thì $\xi \ge e_\beta + 1$, nên $\xi = \omega^\xi \ge \omega^{e_\beta + 1}$, và cứ thế tiếp tục. Vậy $\xi$ ít nhất bằng giới hạn ấy. Giới hạn ấy là điểm bất động kế tiếp $\varphi_1(\beta + 1)$.

Với một số giới hạn $\lambda$, ta có $\varphi_1(\lambda) = \sup_{\beta < \lambda} \varphi_1(\beta) = e_\lambda$, vì $\varphi_1$ là chuẩn tắc (@thm:pdic-veblen-normal).
:::

::: solution exr:pdic-gamma-normal
*Tăng ngặt.* Cho $\alpha < \gamma$. Khi đó $0 < \varphi_{\gamma}(0)$, nên $\varphi_{\alpha}(0) < \varphi_{\alpha}(\varphi_{\gamma}(0)) = \varphi_{\gamma}(0)$.

*Liên tục.* Cho $\lambda$ là một số giới hạn và $\delta = \sup_{\alpha < \lambda} \varphi_{\alpha}(0)$. Với $\gamma < \lambda$, chỉ cần lấy cận trên nhỏ nhất trên $\gamma < \alpha < \lambda$. Vì $\varphi_{\gamma}$ liên tục, $\varphi_{\gamma}(\delta) = \sup_{\gamma < \alpha < \lambda} \varphi_{\gamma}(\varphi_{\alpha}(0)) = \delta$. Vậy $\delta$ là một điểm bất động chung của mọi $\varphi_{\gamma}$ với $\gamma < \lambda$, và $\varphi_{\lambda}(0) \le \delta$. Chiều ngược lại suy ra từ phần thứ nhất.

Theo @thm:tfr-fixed-point, có các điểm bất động ở trên mỗi số thứ tự. Sau $\Gamma_0$, hãy lấy $\Gamma_0 + 1$, $\varphi_{\Gamma_0 + 1}(0)$, và cứ thế tiếp tục, luôn lấy $\varphi_{\alpha}(0)$ với số thứ tự cuối cùng $\alpha$. Giới hạn là một điểm bất động. Mỗi điểm bất động $\xi > \Gamma_0$ ít nhất bằng $\Gamma_0 + 1$, nên $\xi = \varphi_{\xi}(0) \ge \varphi_{\Gamma_0 + 1}(0)$, và cứ thế tiếp tục. Vậy giới hạn là điểm bất động kế tiếp.
:::

::: solution exr:pdic-two-powers
Theo @thm:pdic-girard-hirst, $\mathsf{ACA}_0$ chứng minh: nếu $X$ là một thứ tự tốt thì $\omega^X$ cũng là một thứ tự tốt. Hãy áp dụng cùng điều này cho thứ tự $\omega^X$. Vậy $\omega^{\omega^X}$ là một thứ tự tốt.

Bây giờ hãy giả thiết mệnh đề cho $\omega^{\omega^X}$, và cho $X$ là một thứ tự tốt. Giả sử $t_0 > t_1 > \dots$ là một dãy giảm trong $\omega^X$. Khi đó các tổng $\omega^{t_0} > \omega^{t_1} > \dots$, mỗi tổng có một số hạng, là một dãy giảm trong $\omega^{\omega^X}$, và $\mathsf{RCA}_0$ chứng minh rằng dãy này tồn tại. Điều này trái với giả thiết. Vậy $\omega^X$ là một thứ tự tốt, với mỗi thứ tự tốt $X$. Theo @thm:pdic-girard-hirst, ta có $\mathsf{ACA}_0$.
:::

::: solution exr:pdic-product
Cho $(q_0, r_0), (q_1, r_1), \dots$ là một dãy vô hạn. Theo @lem:pdic-rising-part, có $i_0 < i_1 < \dots$ với $q_{i_0} \le q_{i_1} \le \dots$ Trong dãy $r_{i_0}, r_{i_1}, \dots$ có $k < l$ với $r_{i_k} \le r_{i_l}$. Vậy $(q_{i_k}, r_{i_k}) \le (q_{i_l}, r_{i_l})$.

Tập $\mathbb{N}$ với $\le$ là một thứ tự tốt, nên nó là một tựa thứ tự tốt. Bằng quy nạp theo $n$, các vectơ trong $\mathbb{N}^{n + 1} = \mathbb{N}^n \times \mathbb{N}$ cũng là một tựa thứ tự tốt. Đây là phần 2 của bổ đề Dickson.
:::

::: solution exr:pdic-special-case
Một gốc với ba lá có số thứ tự 1, nên một gốc với hai con như vậy có số thứ tự 2. Cho $x$ là gốc có các con là cây này và ba lá. Nó có bốn con với các số thứ tự $2, 0, 0, 0$, nên số thứ tự của nó là $\varphi_2(0)$. Trường hợp đặc biệt không xuất hiện cho đến đây, nên $g$ và $h$ bằng nhau trên các cây này. Cho $y$ là gốc với ba lá, có số thứ tự 1.

Cho $S$ có các con $x, y$, và cho $T$ có các con $x, y$ và một lá. Khi đó $S$ nhúng được vào $T$, và
$$ g(S) = \varphi_2(0) + 1 , \qquad g(T) = \varphi_1(\varphi_2(0)) = \varphi_2(0) . $$
Vậy $g(S) > g(T)$. Với trường hợp đặc biệt thì $h(T) = \varphi_2(0) + 1$. Hai cây này có 18 và 19 nút.
:::

::: solution exr:pdic-closed-words
Chỉ có hữu hạn chữ cái, nên với $=$ chúng là một tựa thứ tự tốt. Theo bổ đề Higman, các từ cũng là một tựa thứ tự tốt. Ta gọi $m \in W$ là *tối tiểu* nếu không từ nào khác của $W$ tìm thấy được trong nó. Với hai từ tối tiểu khác nhau, không từ nào tìm thấy được trong từ kia. Nếu có vô hạn từ tối tiểu thì chúng sẽ là một dãy xấu. Vậy chỉ có hữu hạn từ như vậy, là $m_1, \dots, m_k$ ($k = 0$ nếu $W$ rỗng).

Nếu có một $m_i$ tìm thấy được trong $w$ thì $w \in W$, vì $W$ đóng dưới việc thêm các chữ cái. Cho $w \in W$. Trong số các từ của $W$ tìm thấy được trong $w$, hãy lấy một từ có độ dài nhỏ nhất. Từ này là tối tiểu, vì một từ tìm thấy được trong nó cũng tìm thấy được trong $w$, và ngắn hơn nó nếu là một từ khác.

Một chương trình có danh sách $m_1, \dots, m_k$ quyết định $W$: với mỗi $m_i$, nó kiểm tra xem từ ấy có tìm thấy được trong $w$ hay không. Một chương trình như vậy tồn tại với mỗi $W$, ngay cả khi ta không biết cách tìm ra danh sách.
:::

::: solution exr:pdic-not-well
Một tập con thực sự của một tập hữu hạn có ít phần tử hơn. Vậy không có dãy giảm vô hạn nào. Nhưng $\{0\}, \{1\}, \{2\}, \dots$ là một dãy xấu.

Cho $Q$ là một tựa thứ tự tốt. Một tập vô hạn những phần tử mà không có hai phần tử nào so sánh được cho một dãy xấu. Cho $q_0 > q_1 > \dots$, trong đó $q > q'$ có nghĩa là $q' \le q$ và không có $q \le q'$. Nếu $i < j$ và $q_i \le q_j$ thì $q_i \le q_j \le q_{i + 1}$, trái với $q_i > q_{i + 1}$. Vậy dãy này cũng xấu, và không có dãy nào như thế.

Bây giờ cho $Q$ không có dãy giảm vô hạn và cũng không có tập vô hạn như trên, và cho $q_0, q_1, \dots$ là một dãy vô hạn. Hãy cho cặp $i < j$ màu 1 nếu $q_i \le q_j$, màu 2 nếu $q_i > q_j$, và màu 3 nếu chúng không so sánh được. Theo định lý Ramsey, có một tập vô hạn các vị trí mà trên đó mọi cặp có cùng một màu. Màu 2 sẽ cho một dãy giảm vô hạn, và màu 3 sẽ cho một tập vô hạn như trên. Vậy màu ấy là 1, và dãy không xấu.
:::

::: solution exr:pdic-epsilon-reachable

1. Công thức $\mathrm{TI}(a, X^1)$ có hạng hữu hạn, nên hạng của $J(a)$ là $\omega$.
2. Cho $A$ là một công thức tùy ý ở tầng 0, và cho $A'$ là bước nhảy của nó. Cả $A$ và $A'$ là các công thức của $\mathsf{PA}(X)$. Theo @lem:gent-jump, lý thuyết này chứng minh $\mathrm{TI}(a, A') \rightarrow \mathrm{TI}(\omega^a, A)$. Theo @thm:gent-embedding và phép nghịch đảo, ta được $\vdash^{\omega + m}_{\rho} \neg \mathrm{TI}(a, A'), \mathrm{TI}(\omega^a, A)$ với các số $m$ và $\rho$ phụ thuộc vào $A$. Quy tắc cho $\exists X^1$ với tập $A'$ cho $\neg J(a), \mathrm{TI}(\omega^a, A)$, với thêm một bước. Mọi chiều cao này đều nhỏ hơn $\omega \cdot 2$. Quy tắc cho $\forall X^1$ trên mọi $A$ cho $\neg J(a), J(\omega^a)$ với chiều cao $\omega \cdot 2$. Mọi hạng cắt đều hữu hạn, nên chúng nhỏ hơn $\omega$.
3. Lý thuyết $\mathsf{PA}(X)$ chứng minh $\mathrm{TI}(1, A)$ với mỗi $A$, vì 0 là mã duy nhất dưới 1. Vậy $\vdash^{\omega \cdot 2}_{\omega} J(\omega_0)$ như trong phần 2. Một phép cắt trên $J(\omega_n)$, với hạng $\omega$, giữa $J(\omega_n)$ và $\neg J(\omega_n), J(\omega_{n + 1})$ cộng thêm 1 vào chiều cao.
4. Cho $z$ là một mã dưới $\varepsilon_0$. Hãy chọn $n$ với $z \prec \omega_n$. Theo @eq:pdic-inversion với tập $\{ x : X(x) \}$, ta được $\mathrm{TI}(\omega_n, X)$ từ phần 3. Lý thuyết $\mathsf{PA}(X)$ chứng minh $\mathrm{TI}(\omega_n, X) \rightarrow ( \mathrm{Prog}(X) \rightarrow X(z) )$. Vậy một phép cắt có hạng hữu hạn cho $\neg \mathrm{Prog}(X), X(z)$ với một chiều cao nhỏ hơn $\omega \cdot 3$. Quy tắc ω trên mọi $z$ và thêm hữu hạn quy tắc cho $\mathrm{TI}(\varepsilon_0, X)$, với một chiều cao $\omega \cdot 3 + c$. Một phép cắt cuối cùng có hạng hữu hạn cùng với phần 1 của @lem:gent-two-forms cho $\mathrm{TI}_{\prec}(X)$. Mọi hạng của các công thức cắt nhiều nhất là $\omega$.
:::

::: solution exr:pdic-closed-ordinals
Cho $\varphi_{\kappa}(0) = \kappa$ và $\alpha, \beta < \kappa$. Khi đó $\varphi_{\alpha}(\beta) < \varphi_{\alpha}(\kappa) = \varphi_{\alpha}(\varphi_{\kappa}(0)) = \varphi_{\kappa}(0) = \kappa$.

Bây giờ cho $\kappa > 0$ có tính đóng ấy.

*Số $\kappa$ là một số giới hạn.* Giả sử $\kappa = \beta + 1$. Khi đó $\varphi_{\beta}(0) \le \beta$, và $\beta \le \varphi_{\beta}(0)$ luôn đúng. Vậy $\varphi_{\beta}(0) = \beta$, và $\beta > 0$. Nhưng khi đó $\varphi_{\beta}(\beta) > \varphi_{\beta}(0) = \beta$, nên $\varphi_{\beta}(\beta) \ge \kappa$, trái với tính đóng.

*Số $\kappa$ là một điểm bất động chung.* Cho $\alpha < \kappa$. Vì $\varphi_{\alpha}$ liên tục, $\varphi_{\alpha}(\kappa) = \sup_{\beta < \kappa} \varphi_{\alpha}(\beta) \le \kappa$, và $\kappa \le \varphi_{\alpha}(\kappa)$ luôn đúng.

Vậy $\kappa$ là một giá trị của $\varphi_{\kappa}$, và $\varphi_{\kappa}(0) \le \kappa$. Chiều ngược lại $\kappa \le \varphi_{\kappa}(0)$ đúng với mọi số thứ tự.
:::

::: solution exr:pdic-epsilon-descent
Nếu $s_0$ không có ký hiệu $\varepsilon_x$ nào thì mọi $s_i$ là các mã của Chương 3, và không có dãy giảm nào gồm các mã này.

1. Ta dùng quy nạp theo biểu thức $s$ có chỉ số lớn nhất là $x$. Ký hiệu $\varepsilon_x$ nhỏ hơn $\varepsilon_x + 1$, và một ký hiệu nhỏ hơn cũng vậy. Nếu $s$ là một tổng các lũy thừa $\omega^t$ thì theo giả thiết quy nạp, mọi $t$ nằm dưới một trong các tháp. Vậy các lũy thừa và tổng của chúng nằm dưới tháp kế tiếp.
2. Cho $Y_0$ là thứ tự của mọi biểu thức dưới $\varepsilon_x + 1$, và $Y_{k + 1}$ là thứ tự của các biểu thức dưới tháp có $k + 1$ lũy thừa. Mỗi phần tử của $Y_{k + 1}$ là một tổng các lũy thừa $\omega^t$ với $t$ thuộc $Y_k$, nếu ta đọc $\varepsilon_y$ là $\omega^{\varepsilon_y}$. Vậy $Y_{k + 1}$ là $\omega^{Y_k}$. Dãy của ta nằm trong một $Y_n$ nào đó. Sau $n$ lần dùng bài tập trước đó, ta có một dãy giảm trong $Y_0$. Phần tử đầu tiên của nó nhiều nhất là $\varepsilon_x$. Hãy bỏ phần tử ấy đi. Các phần tử khác nhỏ hơn $\varepsilon_x$, nên mọi chỉ số trong chúng nhỏ hơn $x$.
3. Cho $x_0 = x$, và lặp lại cách dựng với dãy mới. Ta được một chỉ số lớn nhất $x_1 < x_0$, rồi $x_2 < x_1$, và cứ thế tiếp tục. Đây là dãy giảm trong $X$. Nó không bao giờ dừng, vì trong mỗi dãy phải có một ký hiệu nào đó xuất hiện, như ta đã thấy ở đầu. Mỗi lần dùng bài tập trước đó cần một bước nhảy. Số lần dùng trong một vòng là hữu hạn, nhưng nó phụ thuộc vào dãy. Vậy không có số bước nhảy cố định nào của $(s_i)$ là đủ cho cách dựng này. Với mọi bước nhảy hữu hạn gộp trong một tập, một chương trình có thể thực hiện toàn bộ cách dựng. Đây là tập trong phần 1 của @thm:pdic-well-ordering-principles.
:::

::: solution exr:pdic-low-trees
Cho $Q_n$ là tập các cây có chiều cao nhiều nhất là $n$. Tập $Q_0$ có một cây, nên nó là một tựa thứ tự tốt. Giả sử $Q_n$ là một tựa thứ tự tốt. Các cây con tại các nút con của một cây trong $Q_{n + 1}$ thuộc $Q_n$. Hãy viết chúng theo một thứ tự tùy ý thành một từ trên $Q_n$. Trong một dãy vô hạn các cây thuộc $Q_{n + 1}$, theo @lem:pdic-higman, có $i < j$ sao cho từ của $T_i$ nhúng được vào từ của $T_j$. Theo trường hợp 2 của @lem:pdic-embedding-children, $T_i$ nhúng được vào $T_j$. Vậy $Q_{n + 1}$ là một tựa thứ tự tốt. Hai bước cho chiều cao nhiều nhất là 2. Trong trường hợp này, các chữ cái là các hình sao có $0, 1, 2, \dots$ lá, và chúng được sắp thứ tự như các số tự nhiên.

Trong một dãy vô hạn các cây hữu hạn, các chiều cao có thể không có cận nào. Khi đó không $Q_n$ nào chứa toàn bộ dãy.
:::

::: solution exr:pdic-epsilon-numbers

1. Theo @lem:gent-identity, $\neg A(x), A(x)$ có một phép suy dẫn không có phép cắt với một chiều cao nhỏ hơn $\omega \cdot 2$. Chứng minh ở đó cũng dùng được với các tập hợp, vì $\neg F(D), F(D)$ với mọi $D$ trước hết cho $\exists X^{\beta} \, \neg F, F(D)$ rồi cho $\exists X^{\beta} \, \neg F, \forall X^{\beta} F$. Giả sử khẳng định đúng với mọi $y \prec x$. Nếu $\eta$ là số thứ tự của $y$ thì $\neg \mathrm{Prog}(A), \; y \prec x \rightarrow A(y)$ có chiều cao nhiều nhất là $\omega \cdot 2 + 5 \cdot (\eta + 1) + 1$. Với mọi $y$ khác, literal $\neg \, y \prec x$ là đúng. Quy tắc ω cho $\neg \mathrm{Prog}(A), \forall y \prec x \, A(y)$ với chiều cao nhiều nhất là $\omega \cdot 2 + 5 \cdot \xi + 2$. Với $\neg A(x), A(x)$ và quy tắc cho $\wedge$, rồi quy tắc cho $\exists x$, ta được $\neg \mathrm{Prog}(A), A(x)$. Việc này cộng thêm 2, và thêm 1 nữa nếu “$x$ là một mã” được viết vào công thức. Tổng nhiều nhất là $\omega \cdot 2 + 5 \cdot \xi + 5$.
2. Như trong @exr:pdic-epsilon-reachable, ta được $\vdash^{\omega \cdot 2}_{\omega}$ cho $\neg J(a), J(\omega^a)$, cho $\neg J(a), J(a + 1)$ và cho $J(1)$. Cho $x$ là một mã và $z$ là một mã dưới $\varepsilon_x$. Theo gợi ý, $z$ nằm dưới một tháp gồm $n$ lũy thừa của $\omega$ trên một mã $b$, trong đó $b = 1$ hoặc $b = \varepsilon_y + 1$ với $y \prec x$. Hữu hạn phép cắt có hạng $\omega$ cho $J$ của tháp này, với $\neg J(\varepsilon_y)$ là một công thức ngữ cảnh trong trường hợp thứ hai. Từ đó ta được $\neg \mathrm{Prog}(D), D(z)$ với mỗi tập $D$ ở tầng 0, bằng phép nghịch đảo và một phép cắt có hạng hữu hạn. Hai quy tắc tạo ra $\neg \forall y \prec x \; J(\varepsilon_y)$ từ $\neg J(\varepsilon_y)$. Mọi chiều cao này đều nhỏ hơn $\omega \cdot 3$. Bây giờ hãy dùng quy tắc ω trên $z$, quy tắc cho $\forall X^1$ trên $D$, và quy tắc ω trên $x$, cùng với hữu hạn quy tắc mệnh đề. Kết quả là $\mathrm{Prog}(A)$ với chiều cao $\omega \cdot 3 + c$.
3. Công thức $\mathrm{Prog}(A)$ có hạng nhỏ hơn $\omega \cdot 2$. Phép cắt có chiều cao $\max(\omega \cdot 3 + c, \; \omega \cdot 2 + 5 \cdot (\alpha + 1)) + 1$. Hãy viết $\alpha = \omega \cdot \beta + k$ với một số $k$. Từ $\alpha \ge \omega^2$ ta được $\beta \ge \omega$. Vậy $5 \cdot \alpha = \omega \cdot \beta + 5k$ và $\omega \cdot 2 + \omega \cdot \beta = \omega \cdot (2 + \beta) = \omega \cdot \beta$. Do đó $\omega \cdot 2 + 5 \cdot (\alpha + 1) = \omega \cdot \beta + 5k + 5 < \alpha + \omega$. Ta cũng có $\omega \cdot 3 + c < \omega^2 \le \alpha$. Với một $\alpha$ nhỏ, chẳng hạn $\alpha = \omega$, số thứ tự $\omega \cdot 3$ không nhỏ hơn $\alpha + \omega$.
4. Lý thuyết $\mathsf{PA}(X)$ chứng minh $\mathrm{TI}(a, D) \rightarrow \mathrm{TI}(a + \omega, D)$, vì các mã kể từ $a$ là $a, a + 1, a + 2, \dots$, và phép quy nạp thông thường đi qua chúng. Vậy ta được $\neg J(\varepsilon_{\alpha}), J(\varepsilon_{\alpha} + \omega)$, và bằng một phép cắt ta được $J(\varepsilon_{\alpha} + \omega)$. Như trong phần 2 của @lem:gent-two-forms, điều này cho $\mathrm{TI}_{\sqsubset}(X)$ với thứ tự $\sqsubset$ của các mã dưới $\varepsilon_{\alpha} + \omega$. Chiều cao và các hạng cắt vẫn nhỏ hơn $\alpha + \omega$, nên chúng đạt tới được. Theo tính chất 2 của @def:pdic-reachable, kiểu $\varepsilon_{\alpha} + \omega$ đạt tới được. Bây giờ cho $\alpha_0 = \omega^2$ và $\alpha_{n + 1} = \varepsilon_{\alpha_n}$. Số thứ tự $\alpha_0 + \omega$ nhỏ hơn $\varepsilon_0$, nên nó đạt tới được, và khi đó mọi $\alpha_n + \omega$ cũng vậy. Giới hạn của các $\alpha_n$ là một điểm bất động của $\varphi_1$, và mọi $\alpha_n$ đều nhỏ hơn $\varphi_2(0)$. Vậy giới hạn là $\varphi_2(0)$, và mỗi số thứ tự nhỏ hơn đều đạt tới được.
:::

::: solution exr:pdic-longest-bad
Cây $T_1$ không thể là cây có một nút nếu có một cây thứ hai, vì cây có một nút nhúng được vào mọi cây khác.

*Trường hợp $k = 1$.* Cây $T_1$ có nhiều nhất hai nút. Nếu nó là đường đi có hai nút thì nó nhúng được vào mỗi cây có ít nhất một cạnh. Vậy $T_2$ là cây có một nút, và độ dài lớn nhất là 2.

*Trường hợp $k = 2$.* Cây $T_1$ có nhiều nhất ba nút. Với đường đi có hai nút, ta được độ dài 2 như trước. Nếu $T_1$ là đường đi có ba nút thì mọi cây sau đó có chiều cao 0 hoặc 1. Chúng là các hình sao, và số lá phải giảm. Cây $T_2$ có nhiều nhất bốn nút, nên có nhiều nhất ba lá. Dãy gồm đường đi có ba nút rồi đến các hình sao có $3, 2, 1, 0$ lá, với độ dài 5. Nếu $T_1$ là hình sao có hai lá thì không cây nào sau đó có một nút với hai con. Chúng là các đường đi có $4, 3, 2, 1$ nút, và độ dài lại là 5. Vậy 5 là độ dài lớn nhất. Chương trình cũng cho 2 và 5.

Với mỗi $k$, có hữu hạn cách chọn cho mỗi $T_i$. Nếu trong các dãy xấu không có dãy dài nhất thì sẽ có các dãy xấu với mọi độ dài, và bổ đề Kőnig sẽ cho một dãy xấu vô hạn, trái với định lý Kruskal. Vậy việc tìm kiếm kết thúc. Nhưng với $k = 3$, hàm này không tìm đến được điểm kết thúc. Với một giới hạn nhỏ, nó dừng ở giới hạn ấy. Với một giới hạn lớn hơn, nó dừng vì nó cần các cây có 11 nút, mà `All` chỉ liệt kê các cây có nhiều nhất 10 nút.
:::

::: solution exr:pdic-lean-falling
Định nghĩa cho $m < n$ với $f(m) \le f(n)$, còn một dãy giảm thì có $f(n) < f(m)$.

```lean
import Mathlib

example {α : Type*} [Preorder α]
    (h : WellQuasiOrdered (fun x y : α => x ≤ y))
    (f : ℕ → α) : ¬ StrictAnti f := by
  intro hf
  obtain ⟨m, n, hmn, hle⟩ := h f
  exact absurd hle (not_le_of_gt (hf hmn))
```
:::
