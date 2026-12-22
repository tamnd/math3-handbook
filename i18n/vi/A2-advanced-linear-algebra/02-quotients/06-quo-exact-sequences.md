---
title: Dãy khớp
source: content/A2-advanced-linear-algebra/02-quotients/06-quo-exact-sequences.md
source_hash: "7a1709fa"
translator: agent
reviewed_by: ""
---

Các định lý của chương này so sánh hạt nhân và ảnh dọc theo các chuỗi ánh xạ. Dãy khớp là một cách viết ngắn gọn cho những chuỗi như vậy, và chúng biến các công thức số chiều thành một quy tắc duy nhất.

::: definition def:quo-exact-sequence (Dãy khớp)
Một dãy các ánh xạ tuyến tính
$$ V_0 \xrightarrow{f_1} V_1 \xrightarrow{f_2} V_2 \to \cdots \xrightarrow{f_n} V_n $$
là một **dãy khớp** nếu $\operatorname{im} f_i = \ker f_{i+1}$ với mọi $i$ từ 1 đến $n - 1$. Một **dãy khớp ngắn** là một dãy khớp $0 \to U \xrightarrow{f} V \xrightarrow{g} W \to 0$.
:::

::: lean def:quo-exact-sequence
:::

Trong một dãy khớp ngắn, các ánh xạ không ghi nhãn là các ánh xạ không. Tính khớp tại $U$ nói rằng $\ker f = 0$, nên $f$ là đơn ánh. Tính khớp tại $W$ nói rằng $\operatorname{im} g = W$, nên $g$ là toàn ánh. Tính khớp tại $V$ nói rằng $\operatorname{im} f = \ker g$. Vậy $V$ chứa một bản sao $f(U)$ của $U$, và theo @thm:quo-first-isomorphism, không gian thương $V/f(U)$ là một bản sao của $W$.

::: example ex:quo-ses-quotient (Dãy thương)
Với mọi không gian con $W$ của $V$, ánh xạ bao hàm $i$ của $W$ và ánh xạ thương $q$ cho dãy khớp ngắn
$$ 0 \to W \xrightarrow{i} V \xrightarrow{q} V/W \to 0 . $$
Mọi dãy khớp ngắn đều trông giống dãy này, sai khác các đẳng cấu $U \cong f(U)$ và $W \cong V/f(U)$.
:::

::: example ex:quo-ses-derivative (Phép lấy đạo hàm)
Cho $P_n$ là không gian các đa thức thực bậc không quá $n$. Dãy $0 \to \mathbb{R} \to P_n \to P_{n-1} \to 0$, với $c \mapsto c$ (một đa thức hằng) và $p \mapsto p'$, là khớp. Hạt nhân của phép lấy đạo hàm là các hằng số, và mỗi đa thức bậc không quá $n - 1$ có một nguyên hàm trong $P_n$.
:::

## Dãy khớp ngắn thì chẻ ra

::: proposition prop:quo-split (Dãy khớp ngắn của các không gian vectơ thì chẻ ra)
Cho $0 \to U \xrightarrow{f} V \xrightarrow{g} W \to 0$ là khớp. Khi đó có một ánh xạ tuyến tính $s \colon W \to V$ với $g \circ s = \mathrm{id}_W$, và $V = f(U) \oplus s(W)$. Đặc biệt $V \cong U \times W$.
:::

::: proof
Chọn một cơ sở $(w_k)$ của $W$ (@thm:fld-basis-exists). Vì $g$ là toàn ánh, chọn $v_k$ với $g(v_k) = w_k$, và cho $s$ là ánh xạ tuyến tính với $s(w_k) = v_k$ (@thm:fld-free-on-basis). Khi đó $g \circ s$ trùng với $\mathrm{id}_W$ trên một cơ sở, nên hai ánh xạ này bằng nhau. Mỗi $v$ là $(v - s(g(v))) + s(g(v))$, và số hạng thứ nhất thuộc $\ker g = f(U)$, nên $V = f(U) + s(W)$. Nếu $v$ thuộc cả hai, thì $v = s(w)$ và $0 = g(v) = w$, nên $v = 0$, và tổng là trực tiếp (@def:direct-sum-two).
:::

::: lean prop:quo-split
:::

Ánh xạ $s$ là một [lát cắt]{.idx}. Nó không duy nhất: mỗi cách chọn các $v_k$ cho một lát cắt, và các phần bù $s(W)$ của $f(U)$ xuất hiện theo cách này là tất cả các phần bù của $f(U)$. Đây là sự lựa chọn mà không gian thương tránh được.

::: corollary cor:quo-alternating-sum (Số chiều trong một dãy khớp)
Nếu $0 \to U \to V \to W \to 0$ là khớp và $V$ hữu hạn chiều, thì $\dim V = \dim U + \dim W$.
:::

::: proof
Theo @prop:quo-split, $V = f(U) \oplus s(W)$, và $f$ và $s$ là đơn ánh, nên các số chiều cộng lại (@thm:dimension-of-sum).
:::

::: lean cor:quo-alternating-sum
:::

@fig:quo-exact-bars vẽ hệ quả này thành các thanh có độ dài 2, 5 và 3. Với một dãy khớp dài hơn $0 \to V_1 \to \cdots \to V_n \to 0$ gồm các không gian hữu hạn chiều, quy tắc trở thành $\sum_i (-1)^i \dim V_i = 0$ (@exr:quo-alternating-proof). Định lý hạng và số khuyết là trường hợp $0 \to \ker T \to V \to \operatorname{im} T \to 0$.

::: figure fig:quo-exact-bars {fig=a2-quo-exact-bars width=0.85}
Một dãy khớp ngắn $0 \to U \to V \to W \to 0$ với $U = \mathbb{Q}^2$, $V = \mathbb{Q}^5$ và $W = \mathbb{Q}^3$. Thanh của $V$ tách thành $\operatorname{im} f = \ker g$, một bản sao của $U$, và một phần mà $g$ mang lên $W$. Vậy $5 = 2 + 3$.
:::

::: pitfall pit:quo-groups-do-not-split (Dãy khớp của các nhóm không nhất thiết chẻ ra)
@prop:quo-split dùng cơ sở, và nói chung chỉ không gian vectơ mới có cơ sở. Với các nhóm abel, dãy $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$, với $x \mapsto 2x$ và phép rút gọn modulo 2, là khớp nhưng không chẻ ra. Nhóm $\mathbb{Z}/4$ có một phần tử cấp 4, còn $\mathbb{Z}/2 \times \mathbb{Z}/2$ thì không có. Các tập về đại số sẽ quay lại vấn đề này.
:::

::: check chk:quo-exact-sequences
1. Dãy $0 \to \mathbb{R} \to \mathbb{R}^2 \to \mathbb{R} \to 0$, với $x \mapsto (x, x)$ và $(x, y) \mapsto x - y$, có khớp không?
2. Cho hai lát cắt $s$ khác nhau của ánh xạ $g(x, y) = x - y$ ở câu 1.
:::
