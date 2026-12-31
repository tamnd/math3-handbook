---
title: Định lý chọn Helly
source: content/P3-probability-theory/05-weak-convergence/04-wconv-helly.md
source_hash: "e8f6572a"
translator: agent
reviewed_by: ""
---

Một dãy số thực bị chặn có một dãy con hội tụ. Có phát biểu tương tự cho các phân phối không? Một phân phối trên $\mathbb{R}$ được cho bởi hàm phân phối của nó, một hàm không giảm với giá trị trong $[0, 1]$. Mục này chỉ ra rằng một dãy các hàm như vậy luôn có một dãy con hội tụ tại mọi điểm, trừ nhiều nhất đếm được điểm. Giới hạn là hàm không giảm, nhưng không nhất thiết là một hàm phân phối: một phần khối lượng có thể thoát ra $\pm\infty$.

## Khối lượng thoát ra

::: example ex:wconv-escape (Hai cách mất khối lượng)
Cho $\mu_n = \delta_n$, khối lượng điểm tại $n$. Hàm phân phối $F_n$ của nó bằng $0$ trước $n$ và bằng $1$ từ $n$ trở đi. Với mỗi $x$ cố định, $F_n(x) = 0$ ngay khi $n > x$, nên $F_n(x) \to 0$. Toàn bộ khối lượng dịch chuyển ra $+\infty$.

Cho $\mu_n$ là phân phối chuẩn $N(0, n)$, với $F_n(x) = \Phi(x / \sqrt{n})$. Với mỗi $x$ cố định, $F_n(x) \to \Phi(0) = \frac12$. Tại $x = 1$ và $n = 100$, giá trị đã là $\Phi(0.1) = 0.5398$. Một nửa khối lượng dịch chuyển ra $+\infty$ và một nửa ra $-\infty$.
:::

@fig:wconv-escape vẽ các hàm phân phối của cả hai dãy.

::: figure fig:wconv-escape {fig=p3-wconv-escape width=1.0 panels=2}
(a) Các hàm phân phối của $\delta_n$ với $n = 1$, $2$ và $4$: các bậc thang dịch sang phải, với giới hạn $0$ tại mỗi $x$. (b) Các hàm phân phối của $N(0, n)$ với $n = 1$, $10$ và $100$: chúng dẹt dần về đường thẳng ở độ cao $\frac12$ (nét đứt).
:::

::: proposition prop:wconv-escape (Một dãy không có dãy con hội tụ)
Cả các phân phối $\delta_n$ lẫn các phân phối $N(0, n)$ đều không có dãy con hội tụ yếu.
:::

::: proof
Giả sử một dãy con của $\delta_n$ hội tụ yếu tới một phân phối $\mu$ với hàm phân phối $F$. Theo @prop:wconv-cdf, $F(x) = \lim_k F_{n_k}(x) = 0$ tại mỗi điểm liên tục $x$ của $F$. Các điểm liên tục trù mật, và $F$ liên tục bên phải và không giảm, nên $F = 0$ tại mọi điểm. Điều này mâu thuẫn với $F(x) \to 1$ khi $x \to \infty$. Với $N(0, n)$, cùng lập luận đó cho $F = \frac12$ tại mỗi điểm liên tục, do đó tại mọi điểm, và điều này lại mâu thuẫn với $F(x) \to 1$.
:::

::: lean prop:wconv-escape
:::

## Định lý chọn

Giới hạn trong @ex:wconv-escape tồn tại tại mỗi điểm, nhưng nó không phải là một hàm phân phối. Ta gọi một hàm $G : \mathbb{R} \to [0, 1]$ là một *hàm phân phối khuyết* nếu nó không giảm và liên tục bên phải. Nó có dạng $G(x) = G(-\infty) + \nu((-\infty, x])$ với một độ đo $\nu$, tức là $\nu((a, b]) = G(b) - G(a)$, với tổng khối lượng $\nu(\mathbb{R}) = G(\infty) - G(-\infty) \le 1$, trong đó $G(\pm\infty)$ là các giới hạn tại $\pm\infty$. Khối lượng $1 - \nu(\mathbb{R})$ là phần khối lượng đã thoát ra.

**Định lý chọn Helly** nói rằng mọi dãy hàm phân phối đều có một dãy con hội tụ tới một hàm như vậy.

::: theorem thm:wconv-helly (Định lý chọn Helly)
Cho $F_1, F_2, \ldots$ là các hàm phân phối trên $\mathbb{R}$. Tồn tại một dãy con $F_{n_k}$ và một hàm phân phối khuyết $G$ sao cho $F_{n_k}(x) \to G(x)$ tại mỗi điểm $x$ mà $G$ liên tục.
:::

::: proof
Bước 1: các số hữu tỉ. Liệt kê các số hữu tỉ thành $q_1, q_2, \ldots$. Các số $F_n(q_1)$ nằm trong $[0, 1]$, nên theo định lý Bolzano-Weierstrass có một dãy con $F_{n}$, $n \in N_1$, hội tụ tại $q_1$. Bên trong $N_1$, chọn một tập vô hạn $N_2$ mà dọc theo nó $F_n(q_2)$ hội tụ, và cứ tiếp tục như vậy. Cho $n_k$ là phần tử thứ $k$ của $N_k$. Với mỗi $j$, dãy $(n_k)_{k \ge j}$ nằm trong $N_j$, nên $F_{n_k}(q_j)$ hội tụ. Gọi giới hạn của nó là $H(q_j)$. Vì mỗi $F_n$ không giảm, $H$ không giảm trên các số hữu tỉ, với giá trị trong $[0, 1]$.

Bước 2: hàm giới hạn. Đặt
$$ G(x) = \inf \{ H(q) : q \text{ hữu tỉ}, \; q > x \} . $$
Khi đó $G$ không giảm, với giá trị trong $[0, 1]$. Nó liên tục bên phải: cho $x$ và $\varepsilon > 0$, chọn một số hữu tỉ $q > x$ với $H(q) < G(x) + \varepsilon$. Với $x \le y < q$, ta có $G(x) \le G(y) \le H(q) < G(x) + \varepsilon$.

Bước 3: hội tụ tại các điểm liên tục. Cho $G$ liên tục tại $x$, và cho $\varepsilon > 0$. Chọn một số hữu tỉ $q > x$ với $H(q) < G(x) + \varepsilon$. Khi đó
$$ \limsup_k F_{n_k}(x) \le \lim_k F_{n_k}(q) = H(q) < G(x) + \varepsilon . $$
Nhờ tính liên tục, chọn $y < x$ với $G(y) > G(x) - \varepsilon$, và một số hữu tỉ $r$ với $y < r < x$. Khi đó $H(r) \ge G(y)$ theo định nghĩa của $G(y)$, nên
$$ \liminf_k F_{n_k}(x) \ge \lim_k F_{n_k}(r) = H(r) \ge G(y) > G(x) - \varepsilon . $$
Vì $\varepsilon$ tùy ý, $F_{n_k}(x) \to G(x)$.
:::

::: lean thm:wconv-helly
:::

Cách chọn $n_k$ ở Bước 1 là lập luận đường chéo. Đó cũng là lập luận trong chứng minh định lý Arzelà-Ascoli ở N3 (@thm:asc-arzela-ascoli). Ở đây tính đơn điệu của mỗi $F_n$ thay cho tính đồng liên tục, và nó chuyển sự hội tụ từ các số hữu tỉ sang mọi điểm liên tục.

::: example ex:wconv-helly-sine (Các tâm đi lang thang)
Cho $\mu_n = N(m_n, 1)$ với $m_n = 2 \sin n$. Các tâm $m_n$ lấp đầy khoảng $[-2, 2]$ một cách trù mật, nên $F_n(x) = \Phi(x - m_n)$ không có giới hạn. Chương trình vẽ hình chọn $n_1 = 1$, rồi mỗi lần chọn $n$ tiếp theo có khoảng cách $2 - m_n$ tới $2$ nhỏ hơn một nửa khoảng cách của chỉ số đã chọn trước đó. Nó tìm được $n_k = 1, 8, 33, 366, 15609$ cho năm chỉ số đầu, với $m_8 = 1.97872$ và $m_{33} = 1.99982$. Dọc theo toàn bộ dãy con như vậy, $F_{n_k}(x) \to \Phi(x - 2)$ tại mỗi $x$. Ở đây giới hạn là một hàm phân phối, vì các tâm vẫn bị chặn.
:::

@fig:wconv-helly vẽ mười hàm phân phối đầu tiên của dãy, và một dãy con hội tụ.

::: figure fig:wconv-helly {fig=p3-wconv-helly width=1.0 panels=2}
(a) Các hàm phân phối của $N(2 \sin n, 1)$ với $n = 1, \ldots, 10$: dãy này không có giới hạn. (b) Một dãy con có các tâm tiến tới $2$, với giới hạn $\Phi(x - 2)$ (nét đứt).
:::

Khi nào giới hạn $G$ của một dãy con giữ được toàn bộ khối lượng? Trong @ex:wconv-helly-sine, các phân phối nằm trong một miền bị chặn, còn trong @ex:wconv-escape thì không. Mục sau biến điều này thành một điều kiện, tính chặt, và chứng minh rằng đó đúng là điều ta cần.

::: check chk:wconv-helly
1. Cho $\mu_n$ là phân phối đều trên $[-n, n]$. Tìm giới hạn $G(x)$ của các hàm phân phối. Bao nhiêu khối lượng thoát ra?
2. Cho $\mu_n = \delta_{(-1)^n n}$. Tìm hai dãy con có các giới hạn khuyết khác nhau.
3. Chứng minh của @thm:wconv-helly dùng giả thiết $G$ liên tục tại $x$ ở đâu?
:::
