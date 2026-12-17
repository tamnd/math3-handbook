---
title: σ-đại số của một biến ngẫu nhiên
source: content/P3-probability-theory/01-measure-foundations/04-pspace-generated.md
source_hash: "aec7b331"
translator: agent
reviewed_by: ""
---

Tung hai con xúc xắc, và gọi $i$ và $j$ là hai số chấm. Một người bạn chỉ cho bạn biết $X = \operatorname{sign}(i - j)$: giá trị $1$ nếu con xúc xắc thứ nhất cao hơn, $-1$ nếu con thứ hai cao hơn, và $0$ nếu hòa. Từ một số này, bạn quyết định được những biến cố nào? Biến cố “hòa” thì bạn quyết định được, và biến cố “con thứ nhất không thấp hơn” cũng vậy. Biến cố “con thứ nhất ra $6$” thì không, vì $X = 1$ với $(6, 1)$ và cả với $(5, 1)$.

::: example ex:pspace-dice-partition (Các biến cố mà một biến quyết định)
$36$ kết cục chia thành ba ô, là các tập mức của $X$, như trong @fig:pspace-partition (a):
$$ A_1 = \{ X = 1 \}, \quad A_0 = \{ X = 0 \}, \quad A_{-1} = \{ X = -1 \} , $$
với lần lượt $15$, $6$ và $15$ kết cục. Bạn quyết định được một biến cố $A$ từ giá trị của $X$ đúng khi $A$ là một hợp các ô. Có $2^3 = 8$ hợp như vậy, từ $\emptyset$ đến $\Omega$. Chúng là các nghịch ảnh $\{ X \in B \}$ của các tập $B \subseteq \{-1, 0, 1\}$, và chúng tạo thành một σ-đại số.

Bây giờ cho $Y = |X|$, biến này bằng $1$ trừ khi hai con xúc xắc hòa. Các ô của nó là $A_0$ và $A_1 \cup A_{-1}$, như trong @fig:pspace-partition (b). Mỗi biến cố trong bốn biến cố của nó là một trong tám biến cố của $X$. Bạn tính được $Y$ từ $X$, và $Y = g(X)$ với $g(x) = |x|$. Bạn không tính được $X$ từ $Y$.
:::

::: figure fig:pspace-partition {fig=p3-pspace-partition width=1.0 panels=2}
Hai con xúc xắc và các biến cố mà một biến quyết định. (a) Biến $X = \operatorname{sign}(i - j)$, với con xúc xắc thứ nhất theo chiều ngang và con thứ hai theo chiều dọc, chia $36$ kết cục thành ba ô, và $\sigma(X)$ gồm $8$ hợp các ô. (b) Biến $|X|$ gộp hai trong số các ô lại, và $\sigma(|X|)$ có $4$ biến cố, tất cả đều thuộc $\sigma(X)$.
:::

## σ-đại số sinh bởi một phần tử ngẫu nhiên

::: definition def:pspace-generated (σ-đại số của một phần tử ngẫu nhiên)
Cho $X$ là một phần tử ngẫu nhiên nhận giá trị trong $(E, \mathcal{E})$ trên $(\Omega, \mathcal{F}, \mathbb{P})$. Họ
$$ \sigma(X) = \{ X^{-1}(B) : B \in \mathcal{E} \} $$ {#eq:pspace-sigma-x}
là **σ-đại số sinh bởi biến ngẫu nhiên** $X$, hay sinh bởi phần tử ngẫu nhiên $X$. Với một họ $(X_i)_{i \in I}$ các phần tử ngẫu nhiên, $\sigma(X_i : i \in I)$ là σ-đại số sinh bởi hợp của các $\sigma(X_i)$.
:::

Họ $\sigma(X)$ là một σ-đại số, vì nghịch ảnh bảo toàn phần bù và hợp đếm được. Nó nằm trong $\mathcal{F}$, vì $X$ là một phần tử ngẫu nhiên. Một σ-đại số con $\mathcal{G} \subseteq \mathcal{F}$ làm cho $X$ đo được đúng khi nó chứa mọi tập $X^{-1}(B)$. Vậy $\sigma(X)$ là σ-đại số nhỏ nhất trên $\Omega$ mà đối với nó $X$ đo được. Tương tự, $\sigma(X_i : i \in I)$ là σ-đại số nhỏ nhất mà đối với nó mỗi $X_i$ đều đo được. Với hữu hạn biến ngẫu nhiên, $\sigma(X_1, \ldots, X_n)$ là σ-đại số $\sigma(X)$ của vectơ ngẫu nhiên $X = (X_1, \ldots, X_n)$, theo @ex:pspace-coordinates.

Các biến cố của $\sigma(X)$ là các biến cố mà $X$ quyết định. Nếu $A \in \sigma(X)$ và $X(\omega) = X(\omega')$, thì $\omega$ và $\omega'$ hoặc cùng thuộc $A$, hoặc cùng nằm ngoài nó, vì $A = \{ X \in B \}$ với một $B$ nào đó. Khi $X$ nhận đếm được giá trị, chiều ngược lại cũng đúng: một tập không tách đôi tập mức nào của $X$ là một hợp đếm được các tập mức, nên nó thuộc $\sigma(X)$. Chương 9 xem một σ-đại số con như thông tin mà một người quan sát có được, và $\sigma(X)$ là thông tin chứa trong giá trị của $X$.

::: example ex:pspace-digits-information (Thông tin trong các lần tung đầu tiên)
Trong mô hình các chữ số nhị phân, $\sigma(d_1, \ldots, d_n)$ là σ-đại số có các ô là $2^n$ khoảng của @eq:pspace-dyadic. Các biến cố của nó là các hợp của những khoảng này, và có $2^{2^n}$ biến cố như vậy. Khi $n$ tăng, các ô tách làm đôi ở mỗi bước, và các σ-đại số lớn dần:
$$ \sigma(d_1) \subseteq \sigma(d_1, d_2) \subseteq \sigma(d_1, d_2, d_3) \subseteq \cdots . $$
Một dãy tăng các σ-đại số như vậy là một bộ lọc, chủ đề của Chương 10. Tất cả các chữ số cùng nhau sinh ra các tập Borel của $[0, 1)$: mỗi khoảng nhị phân thuộc $\sigma(d_1, d_2, \ldots)$, và các khoảng nhị phân sinh ra các tập Borel, vì mỗi tập mở là một hợp đếm được của chúng. Toàn bộ dãy lần tung quyết định mọi tập Borel, trong khi không phần hữu hạn nào của nó quyết định được biến cố của @eq:pspace-frequency-event.
:::

## Bổ đề Doob-Dynkin

Trong @ex:pspace-dice-partition, biến $Y$ là hằng trên mỗi ô của $X$, nên nó là một hàm của $X$. Kết quả tiếp theo nói rằng điều này đúng trong trường hợp tổng quát: một biến thực mà $\sigma(X)$ quyết định là một hàm đo được của $X$. Kết quả này được gọi là **bổ đề Doob-Dynkin**. @fig:pspace-doob-dynkin cho thấy ý tưởng.

::: figure fig:pspace-doob-dynkin {fig=p3-pspace-doob-dynkin width=0.9}
Một biến $Y$ là $\sigma(X)$-đo được thì là hằng trên mỗi ô của $X$, nên nó được phân tích qua các giá trị của $X$: $Y = g(X)$. Ở đây $X$ có ba giá trị như trong @fig:pspace-partition, và $g(-1) = g(1) = 1$, $g(0) = 0$ cho $Y = |X|$.
:::

::: theorem thm:pspace-doob-dynkin (Bổ đề Doob-Dynkin)
Cho $X$ là một phần tử ngẫu nhiên nhận giá trị trong $(E, \mathcal{E})$ và $Y$ là một biến ngẫu nhiên trên cùng không gian. Khi đó $Y$ là $\sigma(X)$-đo được khi và chỉ khi $Y = g(X)$ với một hàm đo được $g \colon E \to \mathbb{R}$ nào đó.
:::

::: proof
Nếu $Y = g(X)$, thì $\{ Y \in B \} = \{ X \in g^{-1}(B) \}$, và $g^{-1}(B) \in \mathcal{E}$, nên $Y$ là $\sigma(X)$-đo được.

Với chiều ngược lại, giả sử $Y$ là $\sigma(X)$-đo được. Ta đi theo ba bước, như khi xây dựng tích phân trong N6.

*Hàm chỉ thị.* Nếu $Y = \mathbf{1}_A$ với $A \in \sigma(X)$, thì $A = X^{-1}(B)$ với một $B \in \mathcal{E}$ nào đó, và $Y = \mathbf{1}_B(X)$.

*Biến đơn giản.* Nếu $Y = \sum_{i=1}^m c_i \mathbf{1}_{A_i}$ với $A_i \in \sigma(X)$, thì $A_i = X^{-1}(B_i)$, và $Y = g(X)$ với $g = \sum_i c_i \mathbf{1}_{B_i}$.

*Giới hạn.* Trong trường hợp tổng quát, đặt $h_n(y) = \max(-n, \min(n, 2^{-n} \lfloor 2^n y \rfloor))$. Mỗi $h_n$ là một hàm Borel chỉ có hữu hạn giá trị, và $h_n(y) \to y$ với mỗi số thực $y$. Biến $Y_n = h_n(Y)$ là biến đơn giản và $\sigma(X)$-đo được, nên theo bước thứ hai, $Y_n = g_n(X)$ với $g_n$ đo được. Gọi $L$ là tập các $e \in E$ mà tại đó $g_n(e)$ hội tụ trong $\mathbb{R}$. Tập này thuộc $\mathcal{E}$, theo lập luận của @ex:pspace-limits. Đặt $g = \lim_n g_n$ trên $L$ và $g = 0$ ngoài $L$. Khi đó $g$ đo được. Với mỗi $\omega$, dãy $g_n(X(\omega)) = Y_n(\omega)$ hội tụ về $Y(\omega)$, nên $X(\omega) \in L$ và $g(X(\omega)) = Y(\omega)$.
:::

Chứng minh không hề dùng đến xác suất $\mathbb{P}$, và điều tương tự cũng đúng cho một $Y$ nhận giá trị trong $\mathbb{R}^n$, xét từng tọa độ (@exr:pspace-doob-dynkin-vector). Hàm $g$ không duy nhất. Các giá trị của nó ngoài tập giá trị của $X$ là tùy ý, và chúng không ảnh hưởng gì. Mathlib phát biểu bổ đề cho giá trị trong một không gian Borel chuẩn dưới tên `Measurable.exists_eq_measurable_comp`, và @exr:pspace-lean kiểm tra nó trong Lean.

Bổ đề nối hai cách nhìn về phép lấy điều kiện. P1, Chương 8 định nghĩa $\mathbb{E}[Y \mid X]$ cho một $X$ rời rạc như một hàm $g(X)$ của $X$. Chương 9 định nghĩa $\mathbb{E}[Y \mid \mathcal{G}]$ cho một σ-đại số $\mathcal{G}$ như một biến $\mathcal{G}$-đo được. Với $\mathcal{G} = \sigma(X)$, bổ đề nói rằng hai thứ này là cùng một loại đối tượng: một biến $\sigma(X)$-đo được là một hàm của $X$.

::: example ex:pspace-sum-max (Một cặp quyết định được gì)
Cho $X_1$ và $X_2$ là số chấm của hai con xúc xắc, $S = X_1 + X_2$ và $M = \max(X_1, X_2)$. Liệu $M$ có là một hàm của $S$ không? Không: $S = 7$ với $(1, 6)$, khi đó $M = 6$, và với $(3, 4)$, khi đó $M = 4$. Vậy $M$ không $\sigma(S)$-đo được, và theo bổ đề, không có $g$ nào với $M = g(S)$. Liệu cặp $(X_1, X_2)$, không kể thứ tự, có là một hàm của $(S, M)$ không? Có: số chấm nhỏ hơn là $S - M$. Vậy $\sigma(S, M) = \sigma(\min(X_1, X_2), \max(X_1, X_2))$. σ-đại số này có $21$ ô, là các cặp số chấm không kể thứ tự. Nó nhỏ hơn $\sigma(X_1, X_2)$, vốn có $36$ ô.
:::

::: pitfall pit:pspace-sigma-values (σ-đại số thấy các ô, không thấy các giá trị)
σ-đại số $\sigma(X)$ chỉ phụ thuộc vào các ô $\{ X = x \}$ và vào cách chúng được gộp lại, không phụ thuộc vào các giá trị. Nếu $\varphi$ là một song ánh Borel của $\mathbb{R}$ có ánh xạ ngược Borel, thì $\sigma(\varphi(X)) = \sigma(X)$. Vậy $\sigma(X) = \sigma(X^3) = \sigma(e^X)$. Nhưng $\sigma(X^2)$ có thể nhỏ hơn, vì $X^2$ gộp các ô của $x$ và $-x$ lại, như $|X|$ đã làm trong @fig:pspace-partition. Đừng đọc “$\sigma(Y) \subseteq \sigma(X)$” thành “$Y$ nhỏ hơn $X$”. Nó nói rằng $Y$ là một hàm của $X$.
:::

::: check chk:pspace-generated
1. Cho $X$ là số mặt ngửa trong ba lần tung. Hỏi $\sigma(X)$ có bao nhiêu ô và bao nhiêu biến cố?
2. Trong mô hình các chữ số nhị phân, hãy viết biến cố $\{ d_2 = 1 \}$ thành một hợp các ô của $\sigma(d_1, d_2)$.
3. Cho $X$ có phân phối đều trên $(-1, 1)$. Liệu $X$ có là một hàm của $X^2$ không? Liệu $X^2$ có là một hàm của $X$ không?
:::
