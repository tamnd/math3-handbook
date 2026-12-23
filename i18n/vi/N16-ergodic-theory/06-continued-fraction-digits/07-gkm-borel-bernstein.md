---
title: "Các chữ số lớn"
source: content/N16-ergodic-theory/06-continued-fraction-digits/07-gkm-borel-bernstein.md
source_hash: "f446271b"
translator: agent
reviewed_by: ""
---

Trong $430$ chữ số đầu tiên của $\pi$, chữ số lớn nhất là $436$. Sau đó đến $a_{431} = 20776$. Nếu các chữ số độc lập thì hai bổ đề Borel-Cantelli sẽ cho biết những cận $b_n$ nào bị vượt qua vô hạn lần. Chúng không độc lập, nên ta phải dùng @eq:gkm-quasi thay cho tính độc lập.

::: theorem thm:gkm-borel-bernstein (Định lý Borel-Bernstein)
Cho $b_1, b_2, \dots \ge 1$ là các số thực.

1. Nếu $\sum \frac{1}{b_n} < \infty$, thì với hầu mọi $x$ ta có $a_n(x) \ge b_n$ chỉ với hữu hạn $n$.
2. Nếu $\sum \frac{1}{b_n} = \infty$, thì với hầu mọi $x$ ta có $a_n(x) \ge b_n$ với vô hạn $n$.
:::

::: proof
Tập $\{ x : a_1(x) \ge b \}$ là $(0, \frac{1}{\lceil b \rceil}]$ bỏ đi điểm $1$, và $b \le \lceil b \rceil \le 2b$ với $b \ge 1$. Vậy độ dài của nó nằm giữa $\frac{1}{2b}$ và $\frac1b$. Cho $I$ là một khoảng hạng $n - 1$. Ta có $a_n(x) = a_1(G^{n-1}x)$, nên @eq:gkm-quasi cho
$$ \frac{1}{4 b_n} \, m(I) \le m(I \cap \{ a_n \ge b_n \}) \le \frac{2}{b_n} \, m(I) . $$ {#eq:gkm-large}
Với $n = 1$ điều này cũng đúng.

1. Cộng nửa bên phải theo mọi $I$: $m \{ a_n \ge b_n \} \le \frac{2}{b_n}$. Bây giờ dùng bổ đề Borel-Cantelli thứ nhất (@prop:mct-borel-cantelli).
2. Với $M \le n$ gọi $A_n$ là tập các $x \in X$ có $a_j < b_j$ với $M \le j \le n$, và $A_{M-1} = X$. Tập $A_{n-1}$ là một hợp các khoảng hạng $n - 1$, sai khác các điểm hữu tỉ. Theo nửa bên trái của @eq:gkm-large ta có
$$ m(A_n) \le \Big( 1 - \frac{1}{4 b_n} \Big) m(A_{n-1}) \le \exp \Big( - \sum_{j=M}^n \frac{1}{4 b_j} \Big) \to 0 . $$
Vậy với mỗi $M$, hầu mọi $x$ có một $n \ge M$ nào đó với $a_n \ge b_n$. Lấy hợp của các tập có độ đo không này theo $M$.
:::

Chẳng hạn, lấy $b_n = n \log n$ hoặc $b_n = n (\log n)^2$ với $n \ge 3$. Hầu mọi $x$ có $a_n \ge n \log n$ vô hạn lần và có $a_n \ge n (\log n)^2$ chỉ hữu hạn lần. Chữ số lớn nhất trong $n$ chữ số đầu tiên có cỡ của $n$: chia cho $\frac{n}{\log 2}$, nó có một phân phối giới hạn (@exr:gkm-largest). Với $n = 431$ đơn vị này là $622$, nên $20776$ lớn gấp $33$ lần. Theo phân phối ấy, xác suất của một giá trị như vậy hoặc lớn hơn là $0.03$ (@fig:gkm-large).

::: figure fig:gkm-large {fig=n16-gkm-large width=0.75}
Chữ số lớn nhất trong $n$ chữ số đầu tiên của $\pi$ trên hai thang lôgarit, với đường thẳng $\frac{n}{\log 2}$. Các bậc thang ở $n = 2$, $4$, $307$ và $431$.
:::

## Xấp xỉ bằng các phân số

Theo @eq:gkm-error mỗi phân số hội tụ của $x \in X$ có $\lvert x - \frac{p_n}{q_n} \rvert < \frac{1}{q_n q_{n+1}} \le \frac{1}{q_n^2}$, và một chữ số lớn cho một sai số nhỏ hơn. Vậy ta cần @thm:gkm-borel-bernstein với thang $q_n$ thay cho $n$, và @thm:gkm-levy chuyển từ thang này sang thang kia. Kết quả là **định lý Khinchin về xấp xỉ**.

::: theorem thm:gkm-khinchin-approx (Định lý Khinchin về xấp xỉ)
Cho $\psi(1), \psi(2), \dots$ là các số dương, và xét bất đẳng thức
$$ \Big\lvert x - \frac pq \Big\rvert < \frac{\psi(q)}{q} . $$ {#eq:gkm-approx}

1. Nếu $\sum \psi(q) < \infty$, thì với hầu mọi số thực $x$ chỉ có hữu hạn cặp $(p, q)$ thỏa mãn @eq:gkm-approx.
2. Nếu $\sum \psi(q) = \infty$ và $q \psi(q)$ không tăng, thì với hầu mọi số thực $x$ có vô hạn phân số $\frac pq$ thỏa mãn @eq:gkm-approx.
:::

::: proof
Dịch $x$ đi một số nguyên chỉ làm thay đổi $p$. Vậy cho $x \in (0, 1)$.

1. Gọi $E_q$ là tập các $x \in (0, 1)$ mà với chúng có một $p$ thỏa mãn @eq:gkm-approx. Khi đó số nguyên $p$ gần $qx$ nhất cũng thỏa mãn, và $0 \le p \le q$. Vậy $m(E_q) \le (q + 1) \frac{2 \psi(q)}{q} \le 4 \psi(q)$. Theo @prop:mct-borel-cantelli hầu mọi $x$ chỉ thuộc hữu hạn tập $E_q$. Với mỗi $q$ chỉ có hữu hạn $p$ có thể.
2. Đặt $\phi(q) = q \psi(q)$, một dãy không tăng. Khi đó $\psi(q)$ cũng không tăng. Vậy tiêu chuẩn cô đọng (@prop:ser-condensation) cho $\sum_j \phi(2^j) = \sum_j 2^j \psi(2^j) = \infty$. Vì $\phi(2^{2n}) + \phi(2^{2n+1}) \le 2 \phi(4^n)$, ta cũng có $\sum_n \phi(4^n) = \infty$. Đặt $b_{n+1} = \max(1, 1 / \phi(4^n))$. Khi đó $\sum \frac{1}{b_{n+1}} = \sum \min(1, \phi(4^n)) = \infty$. Theo @thm:gkm-borel-bernstein hầu mọi $x$ có $a_{n+1} \ge b_{n+1}$ với vô hạn $n$. Theo @thm:gkm-levy nó cũng có $q_n \le 4^n$ với mọi $n$ đủ lớn, vì $\frac{\pi^2}{12 \log 2} < \log 4$. Với $x$ và $n$ như vậy ta được $a_{n+1} \ge \frac{1}{\phi(4^n)} \ge \frac{1}{\phi(q_n)}$, và @eq:gkm-error cho
$$ \Big\lvert x - \frac{p_n}{q_n} \Big\rvert < \frac{1}{a_{n+1} q_n^2} \le \frac{\phi(q_n)}{q_n^2} = \frac{\psi(q_n)}{q_n} . $$
Các phân số hội tụ là các phân số khác nhau, nên có vô hạn phân số như vậy.
:::

Với $\psi(q) = \frac{1}{q \log q}$ khi $q \ge 2$, chuỗi phân kỳ, còn với $\frac{1}{q (\log q)^2}$ thì chuỗi hội tụ.

Nếu $q \psi(q) \le \frac12$ với mọi $q$, thì mọi nghiệm của @eq:gkm-approx là phân số hội tụ. Đây là bổ đề tiếp theo, mà Mục 6.8 cũng cần.

::: lemma lem:gkm-legendre (Tiêu chuẩn Legendre)
Cho $x \in X$, và cho $p$ và $q \ge 1$ là các số nguyên với $\lvert x - \frac pq \rvert < \frac{1}{2 q^2}$. Khi đó $\frac pq$ là một phân số hội tụ của $x$.
:::

::: proof
Giả sử $\frac pq$ không phải là một phân số hội tụ. Vì $q_0 = 1$ và $q_n \to \infty$, có một $n \ge 0$ với $q_n \le q < q_{n+1}$. Định thức trong @prop:gkm-convergents là $\pm 1$, nên có các số nguyên $u$, $v$ với $p = u p_n + v p_{n+1}$ và $q = u q_n + v q_{n+1}$.

Ta có $v \ne 0$, vì $\frac pq \ne \frac{p_n}{q_n}$. Nếu $u = 0$, hoặc nếu $u$ và $v$ cùng dấu, thì $q \ge q_{n+1}$. Vậy $u$ và $v$ trái dấu, và $q_n x - p_n$ và $q_{n+1} x - p_{n+1}$ cũng trái dấu. Vậy trong $qx - p = u (q_n x - p_n) + v (q_{n+1} x - p_{n+1})$ hai số hạng cùng dấu, và
$$ \lvert q_n x - p_n \rvert \le \lvert q x - p \rvert < \frac{1}{2q} . $$
Số nguyên $p q_n - p_n q$ khác $0$. Vậy $\frac{1}{q q_n} \le \lvert \frac pq - \frac{p_n}{q_n} \rvert < \frac{1}{2 q^2} + \frac{1}{2 q q_n}$. Điều này cho $q < q_n$, một mâu thuẫn.
:::

::: check chk:gkm-borel-bernstein
1. Với hầu mọi $x$, bất đẳng thức $a_n \ge n^2$ có xảy ra vô hạn lần không? Còn $a_n \ge 10^6$ thì sao?
2. Hãy nêu các cận cho xác suất của $a_{10} \ge 100$ với một $x$ ngẫu nhiên, dựa vào @eq:gkm-large.
3. Với những $s > 0$ nào thì hầu mọi $x$ có vô hạn phân số với $\lvert x - \frac pq \rvert < q^{-s}$?
:::
