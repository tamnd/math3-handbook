---
title: "Mã hóa bằng dấu ngoặc"
source: content/N16-ergodic-theory/09-ornstein-theorem/03-orn-meshalkin.md
source_hash: "6763215a"
translator: agent
reviewed_by: ""
---

Ta viết các ký hiệu của cả hai nguồn theo một cách mới. Một ký hiệu của nguồn thứ nhất là một cặp $(t, b)$ gồm một *kiểu* $t \in \{1, -1\}$ và một bit $b \in \{0, 1\}$. Cả bốn cặp có xác suất $\frac14$, nên kiểu và bit độc lập và cân đối. Hãy đọc kiểu $1$ là một ngoặc mở và kiểu $-1$ là một ngoặc đóng. Đặt $A = \{1, -1\} \times \{0, 1\}$.

Ký hiệu thường gặp của nguồn thứ hai là $o$, một ngoặc mở không có bit. Bốn ký hiệu còn lại là các ngoặc đóng với hai bit. Vậy ta đặt $B = \{ o \} \cup \{0, 1\}^2$. Khi đó $q(o) = \frac12$ và $q(b, b') = \frac18$. Nếu chỉ nhìn các kiểu, cả hai nguồn cho một dãy các dấu cân đối, vì một ngoặc đóng có xác suất $4 \cdot \frac18 = \frac12$. Trong văn bản thứ nhất, mỗi dấu ngoặc có một bit. Trong văn bản thứ hai, một ngoặc mở không có bit nào và một ngoặc đóng có hai bit. Mã này chuyển bit của mỗi ngoặc mở tới một ngoặc đóng.

## Các ngoặc bạn

Cho $t = (t_i)_{i \in \mathbb{Z}}$ là một dãy các dấu. Cho $S_0 = 0$ và $S_{i+1} - S_i = t_i$ với mọi $i \in \mathbb{Z}$. Một ngoặc mở tại $i$ có *ngoặc bạn* $j$ nếu $j > i$ là vị trí nhỏ nhất với $S_{j+1} = S_i$. Đây là quy tắc thông thường cho các dấu ngoặc. Tại ngoặc bạn ta có $t_j = -1$. Ngược lại, cho $t_j = -1$, và cho $i$ là vị trí lớn nhất $i < j$ với $S_i = S_{j+1}$, nếu có vị trí như vậy. Khi đó $t_i = 1$, và $j$ là ngoặc bạn của $i$. Vậy các ngoặc bạn đi thành cặp, gồm một ngoặc mở và một ngoặc đóng. Ta phải đợi một ngoặc bạn bao lâu?

::: lemma lem:orn-open (Các ngoặc mở)
Cho các dấu độc lập và cân đối. Với $n \ge 1$, xác suất để một ngoặc mở không có ngoặc bạn trong $n$ vị trí tiếp theo là
$$ u_n = 2^{-n} \binom{n}{\lfloor n/2 \rfloor} . $$ {#eq:orn-open}
Điều tương tự đúng với một ngoặc đóng và $n$ vị trí trước nó. Vậy hầu chắc chắn mỗi dấu ngoặc có một ngoặc bạn.
:::

::: proof
Cho ngoặc mở ở vị trí $0$. Nó không có ngoặc bạn trong các vị trí $1, \dots, n$ khi và chỉ khi $t_1 + \dots + t_l \ge 0$ với $1 \le l \le n$. Hãy đổi các dấu: bước ngẫu nhiên mới có cực đại $M_n = 0$ theo nghĩa của @thm:brown-walk-reflection. Ở đây $S_n$ là vị trí của bước ngẫu nhiên mới sau $n$ bước. Định lý đó cho $\mathbb{P}(M_n = 0) = \mathbb{P}(S_n = 0) + \mathbb{P}(S_n = 1)$. Chỉ một trong hai số hạng là dương, tùy theo tính chẵn lẻ của $n$. Số hạng đó là $u_n$, vì một bước ngẫu nhiên gồm $n$ bước kết thúc tại $0$ hoặc $1$ có $\lfloor n/2 \rfloor$ bước đi xuống. Các dấu tại các vị trí $1, \dots, n$ độc lập với dấu tại $0$, nên xác suất vẫn như thế khi biết rằng dấu ngoặc tại $0$ là ngoặc mở. Với một ngoặc đóng, hãy đọc dãy theo chiều ngược lại và đổi mọi dấu. Việc này không làm thay đổi phân phối.

Với $n$ chẵn ta có $u_n = \frac{(n-1)(n-3) \cdots 1}{n(n-2) \cdots 2}$. Vì $u_n^2 \le \prod_{i \le n/2} \frac{2i-1}{2i} \cdot \frac{2i}{2i+1} = \frac{1}{n+1}$, số này dần tới $0$, và $u_n$ không bao giờ tăng theo $n$. Vậy một dấu ngoặc cố định hầu chắc chắn có một ngoặc bạn, và chỉ có đếm được vị trí.
:::

Theo công thức Stirling, $u_n$ vào khoảng $\sqrt{2 / (\pi n)}$. Các giá trị đầu là $u_{10} = 0.246$, $u_{100} = 0.0796$ và $u_{1000} = 0.0252$. Thời gian đợi trung bình là $1 + \sum_{n \ge 1} u_n = \infty$.

## Mã

Gọi $D$ là tập các dãy dấu mà trong đó mỗi dấu ngoặc có một ngoặc bạn. Theo @lem:orn-open tập này có độ đo $1$ với các dấu cân đối, và $\sigma D = D$.

::: theorem thm:orn-meshalkin (Mã Meshalkin)
Các phép dịch của $p = (\frac14, \frac14, \frac14, \frac14)$ và $q = (\frac12, \frac18, \frac18, \frac18, \frac18)$ đẳng cấu với nhau. Với một văn bản $x = (t_i, b_i)_{i \in \mathbb{Z}}$ có $t \in D$, cho $\varphi(x) = y$ với
$$ y_i = o \ \text{ nếu } t_i = 1, \qquad y_j = (b_i, b_j) \ \text{ nếu } t_j = -1 \text{ và } j \text{ là ngoặc bạn của } i . $$ {#eq:orn-code}
Khi đó $\varphi$ là một đẳng cấu.
:::

::: proof
*Một song ánh.* Các kiểu của $y$ là các kiểu của $x$. Gọi $X'$ và $Y'$ là các tập văn bản thuộc loại thứ nhất và loại thứ hai có dãy kiểu nằm trong $D$. Từ $y \in Y'$ ta tìm lại được $x$. Một ngoặc đóng tại $j$ với các bit $(b, b')$ nói rằng $b_j = b'$, và rằng ngoặc bạn của $j$ có bit $b$. Mỗi ngoặc mở có đúng một ngoặc bạn, nên cách này cho mỗi bit của $x$ đúng một lần. Do đó $\varphi : X' \to Y'$ là một song ánh.

*Đo được theo cả hai chiều.* Biến cố “$j$ là ngoặc bạn của $i$” phụ thuộc vào hữu hạn dấu. Vậy mỗi ký hiệu $y_j$ là một hàm đo được của $x$, và mỗi ký hiệu $x_i$ là một hàm đo được của $y$. Các quy tắc chỉ dùng thứ tự của các vị trí mà không dùng tên của chúng, nên $\varphi(\sigma x) = \sigma \varphi(x)$.

*Độ đo.* Dưới $p^{\mathbb{Z}}$, dãy $t$ các kiểu và dãy $b$ các bit độc lập với nhau, và mọi bit đều độc lập và cân đối. Cố định một $t \in D$. Khi đó $y_j$ với một ngoặc đóng $j$ là cặp các bit tại hai vị trí, và các ngoặc đóng khác nhau dùng các vị trí khác nhau. Vậy với $t$ này các cặp $y_j$ độc lập, và mỗi cặp có phân phối đều trên $\{0, 1\}^2$. Bây giờ cho $F$ là một tập hữu hạn các vị trí, và quy định một ký hiệu $w_i \in B$ cho mỗi $i \in F$. Gọi $c$ là số các $w_i$ là ngoặc đóng. Các kiểu tại các vị trí của $F$ đúng với xác suất $2^{-\lvert F \rvert}$. Ta dùng @thm:fub-tonelli cho tích của các phân phối của $t$ và $b$. Biến cố $y_i = w_i$ với mọi $i \in F$ có xác suất $2^{-\lvert F \rvert} \cdot 4^{-c} = \prod_{i \in F} q(w_i)$. Vậy $\varphi_* p^{\mathbb{Z}}$ và $q^{\mathbb{Z}}$ bằng nhau trên các tập trụ, nên chúng bằng nhau.
:::

::: example ex:orn-twenty (Hai mươi ký hiệu)
Để có một văn bản không do ai chọn, hãy lấy $20$ chữ số đầu tiên của $\pi - 3$ trong cơ số $4$. Chúng là $0210\,0333\,1222\,2020\,2011$. Một chữ số $a$ cho kiểu “mở” nếu $a \in \{0, 1\}$, và bit là $a \bmod 2$. Trong các hàng dưới đây, mỗi dấu ngoặc đứng cùng với bit của nó.

| vị trí | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x$ | $(0$ | $)0$ | $(1$ | $(0$ | $(0$ | $)1$ | $)1$ | $)1$ | $(1$ | $)0$ |
| $y$ | $o$ | $00$ | $o$ | $o$ | $o$ | $01$ | $01$ | $11$ | $o$ | $10$ |

| vị trí | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x$ | $)0$ | $)0$ | $)0$ | $(0$ | $)0$ | $(0$ | $)0$ | $(0$ | $(1$ | $(1$ |
| $y$ | $?0$ | $?0$ | $?0$ | $o$ | $00$ | $o$ | $00$ | $o$ | $o$ | $o$ |

Các dấu ngoặc tại $3, 4, 5$ có các ngoặc bạn tại $8, 7, 6$. Các ngoặc bạn của các ngoặc đóng tại $11, 12, 13$ đứng trước vị trí $1$, nên ở đây ta không biết bit thứ nhất của chúng. Các ngoặc bạn của $18, 19, 20$ đến sau, và đường về cần đến chúng (@fig:orn-brackets).
:::

::: figure fig:orn-brackets {fig=n16-orn-brackets width=0.95}
Văn bản của @ex:orn-twenty. Một cung nối mỗi ngoặc mở với ngoặc bạn của nó. Bit di chuyển dọc theo cung. Sáu dấu ngoặc có ngoặc bạn nằm ngoài hình.
:::

Năm 1959 Meshalkin chứng minh rằng hai phép dịch này đẳng cấu [@meshalkin1959].

::: check chk:orn-meshalkin
1. Trong @ex:orn-twenty, các ký hiệu nào của $y$ thay đổi nếu bit tại vị trí $4$ thay đổi?
2. Xác suất để một ngoặc mở tại $i$ có ngoặc bạn tại $i + 1$ là bao nhiêu? Và tại $i + 3$?
3. Nửa sau của chứng minh cố định $t$ và cho $b$ thay đổi. Điều gì sẽ hỏng nếu hai ngoặc đóng dùng cùng một bit?
:::
