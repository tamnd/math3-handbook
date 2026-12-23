---
title: "Các phép thế"
source: content/N16-ergodic-theory/05-invariant-measures/07-uqe-substitutions.md
source_hash: "3310a7fe"
translator: agent
reviewed_by: ""
---

Bắt đầu với $0$ rồi lặp đi lặp lại việc thay mỗi $0$ bởi $01$ và mỗi $1$ bởi $10$ (@fig:uqe-substitution). Ta được $0, 01, 0110, 01101001, \dots$. Mỗi [[word|từ]] bắt đầu bằng từ đứng trước nó, nên chúng có một giới hạn, một dãy vô hạn $t_0t_1t_2\ldots$, gọi là **dãy Thue-Morse**. Ký hiệu $t_n$ là tính chẵn lẻ của số các chữ số một trong biểu diễn nhị phân của $n$, vì $t_{2n} = t_n$ và $t_{2n+1} = 1 - t_n$. Tần suất của từ $00$, hay của $010$, là bao nhiêu?

::: figure fig:uqe-substitution {fig=n16-uqe-substitution width=0.95}
Năm bước của phép thế Thue-Morse dưới dạng các dải ô, với màu trắng cho $0$ và ô tô màu cho $1$. Mỗi ô của một hàng được thay bởi hai ô có nửa bề rộng trong hàng tiếp theo.
:::

::: definition def:uqe-substitution (Phép thế)
Cho $\mathcal{A}$ là một tập hữu hạn các ký hiệu, gọi là các chữ cái. Một **phép thế trên các từ** là một ánh xạ $\zeta$ đưa mỗi chữ cái tới một từ khác rỗng trên $\mathcal{A}$. Nó tác động lên các từ theo $\zeta(w_0 \dots w_{l-1}) = \zeta(w_0) \dots \zeta(w_{l-1})$. Phần tử $Q_{ab}$ của ma trận $Q$ của nó là số lần $a$ xuất hiện trong $\zeta(b)$. Phép thế là nguyên thủy nếu $Q$ là một [[primitive-matrix|ma trận nguyên thủy]]: một lũy thừa nào đó của $Q$ chỉ có các phần tử dương.
:::

Gọi $\lvert w \rvert$ là độ dài của $w$, và gọi $\lvert w \rvert_u$ là số các vị trí mà $u$ xuất hiện trong $w$. Vectơ của các số $\lvert \zeta(w) \rvert_a$ là $Q$ nhân với vectơ của các số $\lvert w \rvert_b$. Vậy $Q^n$ là ma trận của $\zeta^n$. Nếu $Q^{n_0} > 0$, thì $Q^n > 0$ với mỗi $n \ge n_0$, vì không cột nào của $Q$ bằng $0$: khi đó mỗi chữ cái xuất hiện trong mỗi từ $\zeta^n(b)$. Ta lấy ít nhất hai chữ cái. Khi đó $\zeta^{n_0}(b)$ có ít nhất hai chữ cái với mỗi $b$, nên độ dài của các từ $\zeta^n(b)$ tăng không bị chặn.

::: definition def:uqe-substitution-system (Hệ động lực của một phép thế)
Cho $\zeta$ là một phép thế nguyên thủy trên ít nhất hai chữ cái. Ngôn ngữ $L$ của nó là tập các từ xuất hiện trong $\zeta^n(a)$ với một chữ cái $a$ nào đó và một $n \ge 0$ nào đó. **Hệ động lực của phép thế** $\zeta$ là tập $X_\zeta$ các dãy hai phía $x \in \mathcal{A}^{\mathbb{Z}}$ mà mọi từ hữu hạn của chúng nằm trong $L$, với phép dịch $\sigma$.
:::

Tập $X_\zeta$ là đóng với $\sigma(X_\zeta) = X_\zeta$. Theo tính compact nó khác rỗng: đặt các từ ngày càng dài của $L$ sao cho điểm giữa của chúng ở vị trí $0$.

::: theorem thm:uqe-substitution (Các phép thế nguyên thủy)
Cho $\zeta$ là một phép thế nguyên thủy trên ít nhất hai chữ cái.

1. Phép dịch $\sigma$ trên $X_\zeta$ là cực tiểu: $X_\zeta$ là một tập cực tiểu của $\sigma$.
2. Nó là ergodic duy nhất. Độ đo bất biến $\mu$ có $\mu([u]) > 0$ với mỗi $u \in L$.
3. Các số $\mu([a])$ với các chữ cái $a$ tạo thành vectơ riêng dương của $Q$ có tổng $1$.
:::

::: proof
*Mỗi từ sớm trở lại.* Cho $u \in L$ xuất hiện trong $\zeta^n(a)$. Đặt $k = n + n_0$. Với $N \ge k$ và mỗi chữ cái $c$, từ $\zeta^{N}(c) = \zeta^n(\zeta^{N - n}(c))$ chứa $\zeta^n(a)$, nên $u$ xuất hiện trong nó. Gọi $\Lambda$ là độ dài của từ dài nhất trong các từ $\zeta^k(c)$. Ta khẳng định rằng $u$ xuất hiện trong mỗi $z \in L$ có $\lvert z \rvert \ge 2\Lambda$. Theo cùng lập luận đó $z$ xuất hiện trong $\zeta^i(b)$ với mọi $i$ lớn. Đây là một hàng các khối $\zeta^k(c)$ có độ dài nhiều nhất $\Lambda$. Vậy $z$ chứa trọn một khối, và do đó chứa $u$.

*Cực tiểu.* Cho $Y \subseteq X_\zeta$ khác rỗng và đóng với $\sigma(Y) \subseteq Y$. Cho $y \in Y$ và $x \in X_\zeta$. Với mỗi $j$ từ $x_{-j} \dots x_j$ nằm trong $L$, nên nó xuất hiện trong $y_0 y_1 y_2 \dots$. Do đó một $\sigma^i y$ nào đó với $i \ge 0$ trùng với $x$ ở các vị trí từ $-j$ đến $j$. Vậy $x \in Y$, và $Y = X_\zeta$.

*Các chữ cái.* Cho $r$ là [[perron-root|nghiệm Perron]] của $Q$. Theo @thm:man-perron-frobenius cho $Q$ và cho ma trận chuyển vị của nó, có các vectơ $v > 0$ với $Qv = rv$ và $\ell > 0$ với $\ell \cdot Qy = r \ell \cdot y$ với mỗi $y$. Ta nhân $v$ với một số để tổng của nó là $1$, và nhân $\ell$ với một số để $\ell \cdot v = 1$. Ánh xạ $Q$ đưa không gian con $\ell \cdot y = 0$ vào chính nó. Mọi trị riêng của nó ở đó có môđun nhỏ hơn $r$, vì $Q$ nguyên thủy và $r$ là một trị riêng đơn. Vậy $r^{-n}Q^n y \to 0$ ở đó, và $r^{-n} Q^n y \to (\ell \cdot y) \, v$ với mỗi $y$. Với vectơ $y$ của chữ cái $b$, các tọa độ của $Q^n y$ là các số $\lvert \zeta^n(b) \rvert_a$, và $\ell \cdot y > 0$. Vậy tỉ lệ của $a$ trong $\zeta^n(b)$ dần tới $v_a$, với mỗi chữ cái $b$.

*Các từ.* Cho $l \ge 2$, và gọi $\mathcal{A}_l$ là tập các từ có độ dài $l$ trong $L$. Chúng là các chữ cái mới của ta. Với $w \in \mathcal{A}_l$ gọi $\zeta_l(w)$ là hàng các từ có độ dài $l$ trong $\zeta(w)$ bắt đầu ở các vị trí $0, 1, \dots, \lvert \zeta(w_0) \rvert - 1$. Chúng nằm gọn trong $\zeta(w)$, vì $\zeta(w_1), \dots, \zeta(w_{l-1})$ có tổng cộng ít nhất $l - 1$ chữ cái. Theo quy nạp $(\zeta_l)^n(w)$ là hàng các từ có độ dài $l$ trong $\zeta^n(w)$ bắt đầu ở bên trong khối đầu tiên $\zeta^n(w_0)$. Theo bước thứ nhất có một $N$ sao cho $\zeta^N(w_0)$ chứa mỗi $u \in \mathcal{A}_l$, dù $w$ là từ nào. Vậy $\zeta_l$ là nguyên thủy, và bước cho các chữ cái áp dụng được cho nó. Bước ấy cho các số $p_u > 0$ sao cho tỉ lệ của $u$ trong hàng $(\zeta_l)^n(w)$ dần tới $p_u$, với mỗi $w$. Nhiều nhất $l - 1$ từ của hàng không nằm bên trong $\zeta^n(w_0)$. Theo bước thứ nhất, với $i$ lớn, $\zeta^i(b)$ là một hàng có ít nhất hai khối dài hơn $l$, mỗi khối đều chứa $b$. Vậy $b$ là chữ cái đầu của một $w \in \mathcal{A}_l$ nào đó, và tỉ lệ $\lvert \zeta^n(b) \rvert_u / \lvert \zeta^n(b) \rvert$ dần tới $p_u$, với mỗi $b$. Với $l = 1$ đây là bước cho các chữ cái, với $p_a = v_a$.

*Vị trí bất kỳ.* Cho $u \in \mathcal{A}_l$ và $\varepsilon > 0$. Cố định $n$ lớn đến mức với mỗi khối $z' = \zeta^n(b)$ ta có $\lvert \lvert z' \rvert_u - p_u \lvert z' \rvert \rvert \le \varepsilon \lvert z' \rvert$ và $l \le \varepsilon \lvert z' \rvert$. Gọi $\Lambda'$ là độ dài của khối dài nhất. Như trước, một từ $z \in L$ là một hàng các khối trọn vẹn với một phần của một khối ở mỗi đầu. Các lần xuất hiện của $u$ trong $z$ gồm ba loại. Có những lần nằm bên trong các khối trọn vẹn, nhiều nhất $l$ lần nữa cho mỗi khối trọn vẹn, và nhiều nhất $2\Lambda'$ lần bắt đầu trong hai phần kia. Vậy
$$ \big\lvert \lvert z \rvert_u - p_u \lvert z \rvert \big\rvert \le 3 \varepsilon \lvert z \rvert \qquad \text{nếu } \lvert z \rvert \ge \frac{4\Lambda'}{\varepsilon} . $$ {#eq:uqe-any-place}

*Ergodic duy nhất.* Cho $x \in X_\zeta$. Số các $n < N$ có $\sigma^n x \in [u]$ là $\lvert z \rvert_u$ với $z = x_0 x_1 \dots x_{N + l - 2}$. Vậy @eq:uqe-any-place nói rằng $A_N 1_{[u]} \to p_u$ đều trên $X_\zeta$. Với $1_{[u]} \circ \sigma^i$ trong đó $i \in \mathbb{Z}$, trung bình khác đi nhiều nhất $\frac{2 \lvert i \rvert}{N}$. Các tổ hợp tuyến tính của các hàm này trù mật trong $C(X_\zeta)$, như trong chứng minh của @thm:uqe-periodic-dense. Vậy với mỗi $f \in C(X_\zeta)$ các trung bình hội tụ đều tới một hằng số. Theo chiều ngược lại trong @thm:erg-unique-uniform $\sigma$ là ergodic duy nhất. Ta lấy tích phân của $A_N 1_{[u]} \to p_u$ và được $\mu([u]) = p_u$. Điều này chứng minh 2 và 3.
:::

Với các từ có độ dài $l$ ta dùng ma trận $Q_l$ của $\zeta_l$ theo cùng cách đó.

::: example ex:uqe-thue-morse (Các từ trong dãy Thue-Morse)
Cho $\zeta(0) = 01$ và $\zeta(1) = 10$. Mọi phần tử của $Q$ đều bằng $1$, nên $\zeta$ là nguyên thủy và cả hai chữ cái có tần suất $\frac12$. Với $l = 2$ các hàng của $00, 01, 10, 11$ là $(01, 10)$, $(01, 11)$, $(10, 00)$ và $(10, 01)$. Nghiệm Perron là $2$. Phương trình $Q_2 p = 2p$ nói rằng $2p_{00} = p_{10}$, $2p_{11} = p_{01}$, $2p_{01} = p_{00} + p_{01} + p_{11}$ và $2p_{10} = p_{00} + p_{10} + p_{11}$. Nghiệm có tổng $1$ là $p_{00} = p_{11} = \frac16$ và $p_{01} = p_{10} = \frac13$. Các từ $000$ và $111$ không xuất hiện, vì hai chữ cái của một khối $01$ hay $10$ là khác nhau. Vậy $001$ có tần suất $p_{00} = \frac16$, và $100$, $110$, $011$ cũng vậy. Khi đó $010$ có tần suất $p_{01} - p_{011} = \frac16$, và $101$ cũng vậy. Đây là tất cả các từ có độ dài $3$.
:::

::: example ex:uqe-fibonacci (Các từ Fibonacci)
Cho $\zeta(a) = ab$ và $\zeta(b) = a$. Các từ $\zeta^n(a)$ là $a, ab, aba, abaab, \dots$, và độ dài của chúng là các [[fibonacci-sequence|số Fibonacci]]. Ma trận $Q$ có các hàng $(1, 1)$ và $(1, 0)$, và $Q^2$ dương. Nghiệm Perron là $r = \frac{1 + \sqrt5}{2}$ với vectơ riêng $(r, 1)$. Vậy $a$ có tần suất $\frac{r}{r + 1} = \frac1r = 0.6180\ldots$ @fig:uqe-perron cho thấy các vectơ của các số đếm chữ cái quay dần về hướng này như thế nào.
:::

::: figure fig:uqe-perron {fig=n16-uqe-perron width=0.95}
Các số đếm của $a$ và $b$ trong $\zeta^n(a)$ và $\zeta^n(b)$ với phép thế Fibonacci. Trái: các vectơ với $n \le 6$ và đường thẳng của vectơ Perron. Phải: tỉ lệ của $a$ với $n \le 12$ dần tới $\frac1r$ từ cả hai phía, với cả hai chữ cái xuất phát.
:::

::: check chk:uqe-substitutions
1. Phép thế $0 \to 01$, $1 \to 1$ có nguyên thủy không? Những dãy hai phía nào có mọi từ hữu hạn của chúng nằm trong số các từ xuất hiện trong một $\zeta^n(a)$ nào đó?
2. Trong hệ của phép thế Fibonacci mỗi $b$ có hai chữ cái kề là $a$ và $a$. Từ đó tìm $\mu([ab])$, $\mu([ba])$ và $\mu([aa])$.
3. Trong hệ Thue-Morse, $\mu([0110])$ bằng bao nhiêu? Dùng việc $\mu([011]) = \frac16$.
:::
