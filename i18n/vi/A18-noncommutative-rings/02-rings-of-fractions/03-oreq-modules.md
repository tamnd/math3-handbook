---
title: "Thương và môđun"
source: content/A18-noncommutative-rings/02-rings-of-fractions/03-oreq-modules.md
source_hash: "5875a647"
translator: agent
reviewed_by: ""
---

Trong mục này, $S$ là một tập mẫu số trái của $R$, và $\varphi : R \to Q$ là vành $Q = S^{-1} R$ của @thm:oreq-localization. Mọi môđun đều là [[left-module|môđun trái]]. Ta lập các thương của môđun và so sánh các iđêan trái của $Q$ với các iđêan trái của $R$.

## Thương của một môđun

Cho $M$ là một $R$-môđun trái. Trên $S \times M$, đặt $(s_1, m_1) \sim (s_2, m_2)$ nếu có $a, b \in R$ sao cho $a s_1 = b s_2 \in S$ và $a m_1 = b m_2$. Viết $[s, m]$ cho lớp của $(s, m)$ và $S^{-1} M$ cho tập các lớp. Ta xem $[s, m]$ như $s^{-1} m$.

Trong chứng minh của @thm:oreq-localization, các Bước 2 đến 8 chỉ nhân tử số của thừa số cuối cùng vào bên trái. Vậy các bước này đúng nguyên văn khi thay tử số đó bằng $m \in M$. Chúng cho ta:

1. $\sim$ là một quan hệ tương đương, và $(s, m) \sim (c s, c m)$ khi $c s \in S$;
2. hữu hạn lớp có một mẫu số chung, và $[w, m] = [w, m']$ khi và chỉ khi $e m = e m'$ với một $e \in S$ nào đó;
3. $[w, m] + [w, m'] = [w, m + m']$ là một phép cộng xác định tốt;
4. $[s, r] \cdot [t, m] = [t' s, r' m]$, với một cặp Ore $t' r = r' t$, là một tác động xác định tốt của $Q$, và nó biến $S^{-1} M$ thành một $Q$-môđun trái.

Ánh xạ $m \mapsto [1, m]$ từ $M$ vào $S^{-1} M$ là $R$-tuyến tính, trong đó $R$ tác động lên $S^{-1} M$ qua $\varphi$. Theo mục 2, hạt nhân của nó là tập các $m$ có $e m = 0$ với một $e \in S$ nào đó. Với $M = R$, ta lại được $S^{-1} R = Q$.

Một ánh xạ $R$-tuyến tính $f : M \to N$ cho ta $S^{-1} f : S^{-1} M \to S^{-1} N$ với $S^{-1} f ([s, m]) = [s, f(m)]$. Ánh xạ này xác định tốt theo Bước 3 của chứng minh định lý, vì $f(c m) = c f(m)$. Nó là $Q$-tuyến tính, vì $[s, r] \cdot [t, m] = [t' s, r' m]$ được biến thành $[t' s, r' f(m)] = [s, r] \cdot [t, f(m)]$.

## Iđêan trái và tính khớp

::: proposition prop:oreq-ideals (Iđêan trái và tính khớp) {lean="none: Mathlib has OreLocalization but no statement on the left ideals of the localization"}
Cho $S$ là một tập mẫu số trái của $R$ và $\varphi : R \to Q = S^{-1} R$.

1. Mọi iđêan trái $J$ của $Q$ thỏa $J = \{ \varphi(s)^{-1} \varphi(r) : s \in S, \ r \in \varphi^{-1}(J) \} = Q \varphi(\varphi^{-1}(J))$. Vậy $J \mapsto \varphi^{-1}(J)$ là một đơn ánh từ tập các iđêan trái của $Q$ vào tập các iđêan trái của $R$, và nó bảo toàn quan hệ bao hàm.
2. Nếu $R$ là Noether trái, thì $Q$ là Noether trái.
3. Nếu $L \to M \to N$ khớp tại $M$, với các ánh xạ $f$ và $g$, thì $S^{-1} L \to S^{-1} M \to S^{-1} N$ khớp tại $S^{-1} M$.
:::

::: proof
1. Nghịch ảnh $\varphi^{-1}(J)$ của một iđêan trái là một iđêan trái của $R$. Cho $q = \varphi(s)^{-1} \varphi(r)$ thuộc $J$. Khi đó $\varphi(r) = \varphi(s) q \in J$, nên $r \in \varphi^{-1}(J)$. Ngược lại, nếu $r \in \varphi^{-1}(J)$, thì $\varphi(s)^{-1} \varphi(r) \in J$, vì $J$ là một iđêan trái. Điều này chứng minh đẳng thức thứ nhất. Iđêan $Q \varphi(\varphi^{-1}(J))$ nằm trong $J$ và chứa mọi phần tử $\varphi(s)^{-1} \varphi(r)$ của tập thứ nhất, nên nó bằng $J$. Như vậy $J$ được xác định bởi $\varphi^{-1}(J)$, và $J_1 \subseteq J_2$ cho $\varphi^{-1}(J_1) \subseteq \varphi^{-1}(J_2)$.
2. Cho $J_1 \subseteq J_2 \subseteq \cdots$ là một dây chuyền các iđêan trái của $Q$. Dây chuyền $\varphi^{-1}(J_1) \subseteq \varphi^{-1}(J_2) \subseteq \cdots$ dừng, vì $R$ là Noether trái (@sec:weya-noetherian). Theo phần 1, dây chuyền các $J_i$ dừng tại cùng chỗ đó.
3. Vì $g f = 0$, ta có $S^{-1} g (S^{-1} f [s, l]) = [s, g f (l)] = 0$. Ngược lại, cho $S^{-1} g ([s, m]) = [s, g(m)]$ bằng không, tức là bằng $[s, 0]$. Theo mục 2 ở trên, $e g(m) = 0$ với một $e \in S$ nào đó. Khi đó $g(e m) = 0$, nên theo tính khớp, $e m = f(l)$ với một $l \in L$ nào đó. Nhờ một mở rộng, $[s, m] = [e s, e m] = [e s, f(l)] = S^{-1} f ([e s, l])$.
:::

Chứng minh không dùng đến việc $\varphi$ là đơn ánh, nên mệnh đề vẫn đúng khi $S$ chứa ước của không. Ví dụ sau cho một trường hợp như vậy, và chỉ ra rằng ánh xạ của phần 1 không nhất thiết là toàn ánh.

::: example ex:oreq-zero-divisors (Thương trong các số nguyên modulo 6)
Cho $R = \mathbb{Z}/6$ và $S = \{1, 2, 4\}$, tập các lũy thừa của $2$ modulo $6$. $R$ giao hoán, nên $S$ là một tập mẫu số trái, và $2$ là một ước của không: $2 \cdot 3 = 0$. Ánh xạ rút gọn $\varphi : \mathbb{Z}/6 \to \mathbb{Z}/3$ là một vành các thương trái. Thật vậy, $\varphi(2) = 2$ và $\varphi(4) = 1$ là các phần tử khả nghịch, $\varphi$ là toàn ánh, và hạt nhân $\{0, 3\}$ của nó là tập các $r$ có $2 r = 0$ hoặc $4 r = 0$. Trường $\mathbb{Z}/3$ có các iđêan trái $0$ và $\mathbb{Z}/3$, với các nghịch ảnh $\{0, 3\}$ và $R$. Các iđêan $0$ và $\{0, 2, 4\}$ của $R$ không phải là nghịch ảnh.
:::

Một iđêan trái $I$ của $R$ cho ta iđêan trái $Q \varphi(I)$ của $Q$. Nhờ các mẫu số chung (@prop:oreq-common-denominator), các phần tử của nó là các thương $\varphi(w)^{-1} \varphi(r)$ với $w \in S$ và $r \in I$: một tổng $\sum q_i \varphi(r_i)$ trở thành $\varphi(w)^{-1} \sum \varphi(p_i r_i)$. Trong ngôn ngữ môđun, $Q \varphi(I)$ là ảnh của $S^{-1} I$ trong $S^{-1} R$, và phần 3 nói rằng ánh xạ này là đơn ánh.

::: check chk:oreq-modules

1. Cho $R = \mathbb{Z}$, $S = \{1, 2, 4, \dots\}$ và $M = \mathbb{Z}/6$. Tìm $S^{-1} M$.
2. Iđêan trái $J$ nào của $Q$ có $\varphi^{-1}(J) = R$? Iđêan nào có nghịch ảnh là hạt nhân của $\varphi$?
3. Trong @ex:oreq-zero-divisors, tìm $Q \varphi(I)$ với iđêan $I = \{0, 2, 4\}$.
:::
