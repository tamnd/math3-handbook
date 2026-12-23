---
title: "Bảng bị chặn"
source: content/F5-computability/14-time/05-pnp-cook-levin.md
source_hash: "60085f13"
translator: agent
reviewed_by: ""
---

Định lý Church đã viết một lần chạy thành một câu bậc nhất (@prop:rice-tableau-sentence). Với một cận $T$ cho số bước, một công thức mệnh đề là đủ, đó là bảng của D12 (@def:ckl-tableau), ở đây cho các máy một chiều (@thm:turm-one-way).

Cho $M$ là một máy một chiều với $g = |\Gamma| \ge 2$ ký hiệu băng và $q = |Q|$ trạng thái. Một *ký hiệu ô* là $(\mathord{-}, a)$, một ô không có đầu đọc, hoặc $(p, a)$, đầu đọc ở trạng thái $p$; có $s = g(q + 1)$ ký hiệu như vậy. $(p, a)$ là *ký hiệu dừng* nếu $\delta(p, a)$ không xác định. Trong $T$ bước, đầu đọc chỉ đi qua các ô $0, \dots, T$.

*Quy tắc cục bộ* $f$ cho ký hiệu của ô $x$ sau một bước từ các ký hiệu $l$, $c$ và $r$ của các ô $x - 1$, $x$ và $x + 1$, khi nhiều nhất một trong số chúng chứa đầu đọc. Ô $0$ không có $l$, và ô $T$ không có $r$.

1. Nếu $c = (p, a)$ là ký hiệu dừng, thì $f = c$. Nếu $\delta(p, a) = (b, \mathrm{L}, p')$ tại ô $0$, thì $f = (p', b)$. Trong trường hợp còn lại, $\delta(p, a) = (b, D, p')$ cho $f = (\mathord{-}, b)$.
2. Nếu $c = (\mathord{-}, a)$ và $l = (p, e)$ với $\delta(p, e) = (b, \mathrm{R}, p')$, thì $f = (p', a)$.
3. Nếu $c = (\mathord{-}, a)$ và $r = (p, e)$ với $\delta(p, e) = (b, \mathrm{L}, p')$, thì $f = (p', a)$.
4. Trong mọi trường hợp khác, $f = c$.

::: theorem thm:pnp-bounded-tableau (Bảng bị chặn) {lean="none: chứng minh dựng công thức bảng của một lần chạy, và chứng minh này dài"}
Cho $u$ là một từ, $m \ge 0$ và $T \ge 1$ với $|u| + m \le T + 1$. Cho $\varphi$ là công thức CNF có một biến $z_{t, x, \sigma}$ với $0 \le t, x \le T$ và mỗi ký hiệu ô $\sigma$, và có các mệnh đề tuyển sau.

(a) Với mỗi $t$ và $x$: mệnh đề tuyển $\bigvee_{\sigma} z_{t, x, \sigma}$, và $\neg z_{t, x, \sigma} \vee \neg z_{t, x, \tau}$ với $\sigma \ne \tau$.

(b) Với mỗi $x$: mệnh đề tuyển đơn vị $z_{0, x, \sigma}$ với $\sigma$ chứa $u_x$ nếu $x < |u|$ và $\sqcup$ nếu $x \ge |u| + m$, và $z_{0, x, \sigma_0} \vee z_{0, x, \sigma_1}$ với $\sigma_i$ chứa $i$ trong trường hợp còn lại. Các ký hiệu này mang $q_0$ tại ô $0$ và không có đầu đọc ở chỗ khác.

(c) Với mỗi $t < T$, mỗi $x$ và mỗi bộ ba $(l, c, r)$ có nhiều nhất một đầu đọc: $\neg z_{t, x - 1, l} \vee \neg z_{t, x, c} \vee \neg z_{t, x + 1, r} \vee z_{t + 1, x, f(l, c, r)}$, không có $l$ tại $x = 0$ và không có $r$ tại $x = T$.

(d) Mệnh đề tuyển $\bigvee z_{T, x, \sigma}$ trên mọi $x$ và mọi ký hiệu dừng $\sigma$.

Khi đó $\varphi$ thỏa được đúng khi $M$ dừng trên $u y$ trong vòng $T$ bước với một $y \in \{ 0, 1 \}^m$ nào đó.
:::

::: proof
Với một từ $y$, cho $h$ là số bước của $M$ trên $u y$, với $h = \infty$ nếu nó không dừng. Cho $R_t$ là hàng các ký hiệu ô sau $\min(t, h)$ bước, trên các ô $0, \dots, T$. Bất biến là: $R_t$ có đúng một đầu đọc, tại một ô $\le \min(t, h)$; mỗi bước dịch đầu đọc nhiều nhất một ô. Ta khẳng định rằng $f$ ánh xạ các cửa sổ của $R_t$ thành $R_{t + 1}$ với $t < T$. Nếu $t \ge h$, các trường hợp 1 và 4 chép lại mọi ô. Nếu $t < h$, đầu đọc ở tại một ô $\le t \le T - 1$; trường hợp 1 viết ô mà nó rời đi hoặc giữ đầu đọc tại ô $0$, các trường hợp 2 và 3 dịch nó, và trường hợp 4 chép lại phần còn lại. Ô $T + 1$ không bao giờ chứa đầu đọc, nên việc thiếu $r$ tại $x = T$ không làm mất gì.

Nếu $h \le T$, cho $z_{t, x, \sigma}$ nhận giá trị đúng khi và chỉ khi ô $x$ của $R_t$ là $\sigma$. Khi đó (a) và (b) thỏa mãn, (c) thỏa mãn theo khẳng định trên, và (d) thỏa mãn vì $R_T$ là cấu hình dừng. Ngược lại, cho một phép gán thỏa $\varphi$. Theo (a), mỗi ô của mỗi hàng có đúng một ký hiệu, và theo (b), hàng $0$ là $R_0$ với từ $y$ mà nó chứa trong các ô $|u|, \dots, |u| + m - 1$. Bằng quy nạp theo $t$, hàng $t$ là $R_t$: các cửa sổ của nó có nhiều nhất một đầu đọc theo bất biến, nên (c) buộc hàng $t + 1$ là $R_{t + 1}$ theo khẳng định trên. Theo (d), $R_T$ có một ký hiệu dừng. Nếu $h > T$, thì $R_T$ là cấu hình sau $T$ bước, và đầu đọc của nó ở trên một ký hiệu có một hàng của $\delta$. Vậy $h \le T$.
:::

::: proposition prop:pnp-tableau-size (Kích thước của bảng) {lean="none: phát biểu dùng công thức bảng, mà thư viện này chưa phát biểu"}
Công thức $\varphi$ của @thm:pnp-bounded-tableau có $(T + 1)^2 s$ biến và
$$ N = (T + 1)^2 \Bigl( 1 + \frac{s(s - 1)}{2} \Bigr) + (T + 1) + T \bigl( 2 g^2 (1 + 2q) + (T - 1) g^3 (1 + 3q) \bigr) + 1 $$ {#eq:pnp-tableau-count}
mệnh đề tuyển, và $N \le (T + 1)^2 \bigl( s^2 + g^3 (1 + 3q) \bigr)$.
:::

::: proof
Bốn số hạng đếm (a), (b), (c) và (d). Trong (c), các ô $0$ và $T$ có các cặp, $g^2$ cặp không có đầu đọc và $2 q g^2$ cặp có đầu đọc, còn $T - 1$ ô khác có các bộ ba, $g^3 + 3 q g^3$ bộ. Về cận, $1 + s(s - 1)/2 \le s^2 / 2$ và $T(T - 1) \le (T + 1)^2$. Vì $T \le (T + 1)^2 / 4$ và $T + 2 \le 3(T + 1)^2 / 4 \le (T + 1)^2 g^2 q^2 / 2$, các số hạng còn lại nhiều nhất là $(T + 1)^2 s^2 / 2$.
:::

Điều này chứng minh định lý Cook-Levin, rằng CNF-SAT là NP-đầy đủ (@thm:ckl-cook-levin). CNF-SAT thuộc NP, với một phép gán thỏa công thức làm chứng chỉ. Cho $A \in \mathrm{NP}$, với $M$ và $p$ như trong chứng minh của @prop:pnp-np-sigma-one, sao cho $M$ dừng trên $x \# y$ trong vòng $p(|x|)$ bước hoặc không dừng. Theo phần 2 của @thm:turm-one-way, ta có thể lấy $M$ là máy một chiều. Với $|x| = n$, đặt $u = x \#$, $m = p(n)$ và $T = n + 1 + p(n)$. Khi đó $x \in A$ đúng khi $\varphi$ thỏa được. Nó có $O(T^2)$ mệnh đề tuyển, mỗi mệnh đề tuyển có nhiều nhất $s$ literal, trừ (d) với nhiều nhất $(T + 1) s$ literal, nên $x \mapsto \varphi$ là một phép quy dẫn trong thời gian đa thức.

Các cửa sổ hợp lệ của D12 (@def:ckl-window) chính là các mệnh đề tuyển (c).

::: algorithm alg:pnp-tableau (Viết bảng bị chặn)
Đầu vào: một máy một chiều $M$, một từ $u$, một số $m$ các ô tự do và $T \ge 1$ với $|u| + m \le T + 1$.

1. Đánh số các biến $z_{t, x, \sigma}$, và viết các mệnh đề tuyển (a), (b) và (d).
2. Với mỗi $t < T$, mỗi $x$ và mỗi cửa sổ $(l, c, r)$ có nhiều nhất một đầu đọc, tính $f(l, c, r)$ và viết mệnh đề tuyển (c).
:::

`Build` viết công thức, và `Solve` chạy DPLL (@alg:bool-dpll). Ví dụ của ta là máy một chiều Parity, máy này đi sang phải và chuyển qua lại giữa các trạng thái $E$ và $O$ tại mỗi số $1$. Tại một ký hiệu trống, $E$ đi tiếp mãi mãi còn $O$ đi sang trái vào trạng thái dừng $H$. Vậy nó dừng trên $w$ đúng khi $w$ có một số lẻ các số $1$, sau $|w| + 1$ bước. Ở đây $g = 3$, $q = 3$ và $s = 12$ (@fig:pnp-tableau, @fig:pnp-clauses).

::: figure fig:pnp-tableau {fig=f5-pnp-tableau width=1.0}
Các hàng $R_0, \dots, R_5$ của Parity trên $1011$, trên các ô $0, \dots, 5$, với trạng thái ghi tại đầu đọc. Lần chạy dừng sau $5$ bước ở $H$, nên mệnh đề tuyển (d) thỏa mãn.
:::

::: figure fig:pnp-clauses {fig=f5-pnp-clauses width=1.0}
Ô $x = 1$ của @fig:pnp-tableau. Cửa sổ tại $t = 1$ có $l = (\mathord{-}, 1)$, $c = (O, 0)$ và $r = (\mathord{-}, 1)$, và quy tắc cục bộ cho $(\mathord{-}, 0)$ ở hàng $2$. Mỗi ô có $67$ mệnh đề tuyển (a), mỗi ô bên trong có $270$ mệnh đề tuyển (c) cho một bước, và các ô $0$ và $T$ có $63$.
:::

Với $u$ rỗng, $m = 4$ và $T = 5$, công thức có $432$ biến và $8449$ mệnh đề tuyển, và DPLL tìm ra $y = 1110$ trong $9$ lời gọi. Bảng của D12 cho cùng trường hợp có $540$ biến và $11\,653$ mệnh đề tuyển, và `TestD12` kiểm tra rằng cả hai công thức khớp với lần chạy trên cả $16$ từ độ dài $4$.

::: check chk:pnp-cook-levin
1. Vì sao các cửa sổ có hai đầu đọc bị bỏ ra khỏi (c)?
2. Công thức cho Parity với $T = 2$ có bao nhiêu biến?
3. Vì sao chứng minh của @thm:ckl-cook-levin ở trên cần một máy dừng trong vòng $p(|x|)$ bước hoặc không dừng?
:::
