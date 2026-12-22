---
title: Nghiệm bội
source: content/D1-discrete-mathematics/06-recurrence-relations/03-repeated-roots.md
source_hash: "de12843b"
translator: agent
reviewed_by: ""
---

Quy tắc $a_n = 4a_{n-1} - 4a_{n-2}$ có đa thức đặc trưng $x^2 - 4x + 4 = (x - 2)^2$, với một nghiệm duy nhất là 2. Dãy $2^n$ là nghiệm của quy tắc, và các bội $b 2^n$ của nó cũng vậy. Nhưng chúng không thể khớp với mọi giá trị ban đầu: $b 2^n$ có $a_1 = 2a_0$. Ta cần một nghiệm thứ hai. Thử $a_n = n 2^n$:
$$ n 2^n - 4(n-1) 2^{n-1} + 4(n-2) 2^{n-2} = 2^n \bigl( n - 2(n - 1) + (n - 2) \bigr) = 0 . $$
Vậy $n 2^n$ cũng là một nghiệm, và $(b_1 + b_2 n) 2^n$ cũng vậy. Với $a_0 = b_1$ và $a_1 = 2b_1 + 2b_2$, các nghiệm này khớp với mọi giá trị ban đầu. Mục này chứng tỏ rằng điều đó cũng đúng với mọi nghiệm bội.

## Định lý

Nhắc lại từ đại số ở trường phổ thông rằng một nghiệm $r$ của đa thức $p$ có bội $m$ khi $p(x) = (x - r)^m q(x)$ với $q(r) \ne 0$. Một đa thức bậc $k$ với hệ số phức phân tích được thành các nhân tử $x - r$, nên nó có dạng
$$ p(x) = (x - r_1)^{m_1} (x - r_2)^{m_2} \cdots (x - r_s)^{m_s} , $$
với các nghiệm phân biệt $r_1, \dots, r_s$ và các bội $m_1 + \dots + m_s = k$. Trong định lý tiếp theo, một “đa thức bậc nhỏ hơn $m$” có thể là đa thức không.

::: theorem thm:repeated-roots-solution (Nghiệm bội)
Xét một hệ thức truy hồi tuyến tính thuần nhất có đa thức đặc trưng với các nghiệm phân biệt $r_1, \dots, r_s$ có bội lần lượt là $m_1, \dots, m_s$. Một dãy $(a_n)$ là một nghiệm khi và chỉ khi có các đa thức $q_1, \dots, q_s$, với $q_j$ có bậc nhỏ hơn $m_j$, sao cho
$$ a_n = q_1(n) r_1^n + q_2(n) r_2^n + \dots + q_s(n) r_s^n \qquad \text{với mọi } n \ge 0 . $$
:::

::: lean thm:repeated-roots-solution
:::

Khi mọi nghiệm đều là nghiệm đơn, mỗi $q_j$ là một hằng số, và định lý trở thành @thm:distinct-roots-solution. Với quy tắc $a_n = 4a_{n-1} - 4a_{n-2}$, nó cho các nghiệm $(b_1 + b_2 n) 2^n$ mà ta đã tìm bằng tay. Các $q_j$ có tất cả $m_1 + \dots + m_s = k$ hệ số, mỗi hệ số ứng với một giá trị ban đầu.

::: example ex:rec-double-root (Một nghiệm kép)
Giải $a_n = 6a_{n-1} - 9a_{n-2}$ với $a_0 = 2$ và $a_1 = 3$. Đa thức đặc trưng là $x^2 - 6x + 9 = (x - 3)^2$. Vậy $a_n = (b_1 + b_2 n) 3^n$, và các giá trị ban đầu cho $b_1 = 2$ và $3(b_1 + b_2) = 3$, nên $b_2 = -1$ và $a_n = (2 - n) 3^n$. Kiểm tra: quy tắc cho $a_2 = 18 - 18 = 0$, và công thức cũng vậy.
:::

::: example ex:rec-polynomial-solutions (Nghiệm 1 bội ba)
Quy tắc $a_n = 3a_{n-1} - 3a_{n-2} + a_{n-3}$ có đa thức đặc trưng $x^3 - 3x^2 + 3x - 1 = (x - 1)^3$. Vì $1^n = 1$, các nghiệm của nó chính là các đa thức $q(n)$ bậc không quá 2. Giả sử một dãy tuân theo quy tắc này và ba số hạng đầu của nó là 1, 3 và 6. Khi đó nó là dãy các số tam giác $\binom{n+2}{2}$, vì các số này tuân theo quy tắc và có cùng các số hạng đầu.
:::

@fig:rec-growth so sánh các nghiệm ứng với nghiệm đơn và nghiệm bội. Một nghiệm $r > 1$ cho tăng trưởng mũ, và nghiệm lớn hơn thắng. Một nghiệm 1 bội cho một đa thức, tăng chậm hơn mọi lũy thừa $r^n$ với $r > 1$.

::: figure fig:rec-growth {fig=d1-recurrence-growth width=0.85}
Bốn nghiệm của các hệ thức truy hồi tuyến tính trên thang lũy thừa của 2: $2^n$ (nghiệm 2), $F_{n+1}$ (các nghiệm $\phi$ và $\psi$), $(n + 1)^2$ (nghiệm 1 bội ba) và $n + 1$ (nghiệm 1 bội hai). Một cấp số nhân $r^n$ là một đường thẳng có hệ số góc $\log_2 r$ trên thang này, còn một đa thức thì cong xuống.
:::

## Chứng minh

Chứng minh xử lý từng nghiệm một. Với một số $r$ và một dãy $a = (a_n)$, viết $\Delta_r a$ cho dãy có các số hạng
$$ (\Delta_r a)_n = a_{n+1} - r a_n . $$
Với một đa thức $p(x) = e_0 + e_1 x + \dots + e_k x^k$, viết $L_p a$ cho dãy có các số hạng
$$ (L_p a)_n = e_0 a_n + e_1 a_{n+1} + \dots + e_k a_{n+k} , $$
và nói rằng $a$ tuân theo $p$ khi $L_p a$ là dãy không. Một dãy là nghiệm của hệ thức truy hồi thuần nhất có đa thức đặc trưng $p$ khi và chỉ khi nó tuân theo $p$: đây là quy tắc @eq:rec-linear với $n + k$ thay cho $n$. Cả $\Delta_r$ và $L_p$ đều bảo toàn tổng và bội của các dãy.

::: lemma lem:rec-peel (Tách một nghiệm)
Cho $p(x) = (x - r) p_1(x)$. Với mỗi dãy $a$,
$$ L_p a = L_{p_1} (\Delta_r a) = \Delta_r (L_{p_1} a) . $$
Đặc biệt, $a$ tuân theo $p$ khi và chỉ khi $\Delta_r a$ tuân theo $p_1$.
:::

::: proof
Viết $p_1(x) = g_0 + g_1 x + \dots + g_{k-1} x^{k-1}$. Khi đó
$$ p(x) = \sum_{i=0}^{k-1} g_i x^{i+1} - r \sum_{i=0}^{k-1} g_i x^i , $$
nên số hạng thứ $n$ của $L_p a$ là $\sum_i g_i a_{n+i+1} - r \sum_i g_i a_{n+i}$. Đây là $\sum_i g_i (\Delta_r a)_{n+i}$, số hạng thứ $n$ của $L_{p_1} (\Delta_r a)$. Nó cũng là $(L_{p_1} a)_{n+1} - r (L_{p_1} a)_n$, số hạng thứ $n$ của $\Delta_r (L_{p_1} a)$.
:::

::: lean lem:rec-peel
:::

Tiếp theo ta xem $\Delta_r$ tác động thế nào lên một dãy $q(n) s^n$, với một đa thức $q$ và một số $s \ne 0$. Theo định nghĩa,
$$ \Delta_r \bigl( q(n) s^n \bigr) = \bigl( s \, q(n+1) - r \, q(n) \bigr) s^n . $$ {#eq:rec-delta}

::: lemma lem:rec-step (Một bước)
Cho $r, s \ne 0$, và cho $Q$ là một đa thức bậc $d$.

1. Nếu $s \ne r$, thì $\Delta_r$ biến mỗi $q(n) s^n$ với $\deg q = d$ thành một $Q'(n) s^n$ nào đó với $\deg Q' = d$. Mỗi $Q(n) s^n$ là ảnh qua $\Delta_r$ của một $q(n) s^n$ nào đó với $\deg q = d$.
2. Nếu $s = r$, thì $\Delta_r$ biến mỗi $q(n) r^n$ với $\deg q = d$ thành một $Q'(n) r^n$ nào đó với $\deg Q' < d$. Mỗi $Q(n) r^n$ là ảnh qua $\Delta_r$ của một $q(n) r^n$ nào đó với $\deg q = d + 1$.
:::

::: proof
Cho $q$ có hạng tử cao nhất $c n^d$. Theo @eq:rec-delta, $\Delta_r (q(n) s^n) = Q'(n) s^n$ với $Q'(n) = s q(n+1) - r q(n)$. Hạng tử cao nhất của $q(n+1)$ cũng là $c n^d$, theo định lý nhị thức.

1. Nếu $s \ne r$, hạng tử cao nhất của $Q'$ là $(s - r) c n^d \ne 0$, nên $\deg Q' = d$. Với khẳng định thứ hai, ta dùng quy nạp mạnh theo $d$. Cho $Q$ có hạng tử cao nhất $e n^d$, và đặt $q_0(n) = \frac{e}{s - r} n^d$. Khi đó $\Delta_r (q_0(n) s^n) = Q_0(n) s^n$, trong đó $Q_0$ có cùng hạng tử cao nhất với $Q$. Vậy $Q - Q_0$ có bậc nhỏ hơn $d$, hoặc bằng không. Theo giả thiết quy nạp, $(Q - Q_0)(n) s^n$ là ảnh qua $\Delta_r$ của một $q_1(n) s^n$ nào đó với $\deg q_1 < d$, và $q = q_0 + q_1$ thỏa mãn, vì $\Delta_r$ bảo toàn tổng.
2. Nếu $s = r$, thì $Q'(n) = r \bigl( q(n+1) - q(n) \bigr)$, và các hạng tử $c n^d$ triệt tiêu nhau. Vậy $\deg Q' < d$. Với khẳng định thứ hai, $(n+1)^{d+1} - n^{d+1}$ có hạng tử cao nhất $(d + 1) n^d$. Vậy $q_0(n) = \frac{e}{(d+1) r} n^{d+1}$ cho một $Q_0$ có hạng tử cao nhất $e n^d$, và phép quy nạp tiến hành như ở phần 1.
:::

::: lean lem:rec-step
:::

::: proof (Chứng minh định lý về nghiệm bội)
Ta dùng quy nạp theo cấp $k$. Với $k = 1$, quy tắc là $a_{n+1} = r_1 a_n$, các nghiệm của nó là các dãy $a_0 r_1^n$, và định lý đúng. Cho $k \ge 2$ và viết $p(x) = (x - r) p_1(x)$, trong đó $r = r_s$. Đa thức $p_1$ có cùng các nghiệm và các bội như $p$, ngoại trừ $r$ có bội $m_s - 1$, và nó biến mất khi $m_s = 1$. Định lý đúng với $p_1$ theo giả thiết quy nạp.

Cho $a_n = \sum_j q_j(n) r_j^n$ với $\deg q_j < m_j$. Theo @lem:rec-step, $\Delta_r a = \sum_j Q_j(n) r_j^n$ với $\deg Q_j < m_j$ khi $j < s$ và $\deg Q_s < m_s - 1$. Theo định lý cho $p_1$, $\Delta_r a$ tuân theo $p_1$, và theo @lem:rec-peel, $a$ tuân theo $p$.

Ngược lại, cho $a$ tuân theo $p$. Theo @lem:rec-peel, $\Delta_r a$ tuân theo $p_1$, nên $\Delta_r a = \sum_j Q_j(n) r_j^n$ với các bậc như đã nêu ở trên. Theo @lem:rec-step, có một dãy $u_n = \sum_j q_j(n) r_j^n$ với $\Delta_r u = \Delta_r a$, $\deg q_j = \deg Q_j < m_j$ khi $j < s$ và $\deg q_s \le \deg Q_s + 1 < m_s$. Khi đó $\Delta_r (a - u) = 0$, tức là $a_{n+1} - u_{n+1} = r (a_n - u_n)$ với mỗi $n$. Vậy $a_n - u_n = c r^n$ với $c = a_0 - u_0$. Khi đó $a_n = u_n + c r^n$, có dạng như trong định lý: cộng $c$ vào hệ số tự do của $q_s$.
:::

Chứng minh này cũng hoàn tất chứng minh của @thm:distinct-roots-solution với mọi cấp $k$. Theo ngôn ngữ của A1 Đại số tuyến tính, các nghiệm tạo thành một không gian vectơ chiều $k$, và các dãy $n^i r_j^n$ với $i < m_j$ là một cơ sở. Chương 7 tìm ra cùng các công thức này theo một cách khác, với hàm sinh và phân thức đơn giản.

::: check chk:rec-repeated
1. Tìm nghiệm của $a_n = 4a_{n-1} - 4a_{n-2}$ với $a_0 = 0$ và $a_1 = 2$.
2. Một hệ thức truy hồi có đa thức đặc trưng $(x - 1)^2 (x + 2)$. Viết dạng các nghiệm của nó.
3. $a_n = n^2 2^n$ có phải là nghiệm của $a_n = 4a_{n-1} - 4a_{n-2}$ không?
:::
