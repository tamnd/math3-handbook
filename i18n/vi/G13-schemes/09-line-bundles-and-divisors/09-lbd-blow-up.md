---
title: "Trở lại phép nổ"
source: content/G13-schemes/09-line-bundles-and-divisors/09-lbd-blow-up.md
source_hash: "c915d1ae"
translator: agent
reviewed_by: ""
---

## Một iđêan trở thành khả nghịch

Cho $Z$ là một lược đồ con đóng của $X$ với bó iđêan $\mathcal{I}$, và cho $f : T \to X$ là một cấu xạ. Ta viết $\mathcal{I}\mathcal{O}_T$ cho bó iđêan của lược đồ con đóng $f^{-1}(Z) = Z \times_X T$. Trên các tập afin, đó là iđêan $IC$ với $A \to C$ và $I \subseteq A$. Nó là ảnh của $f^\ast\mathcal{I} \to \mathcal{O}_T$. Hai bó này có thể khác nhau, như ví dụ dưới đây cho thấy.

::: theorem thm:lbd-blow-up (Tính chất phổ dụng của phép nổ) {lean="none: phát biểu dùng các phép nổ, mà Mathlib không có"}
Cho $X$ là một lược đồ Noether, $Z$ là một lược đồ con đóng với bó iđêan $\mathcal{I}$, và $b : \operatorname{Bl}_Z X \to X$ là phép nổ.

1. Ước ngoại lệ $b^{-1}(Z)$ là một ước Cartier hữu hiệu trên $\operatorname{Bl}_Z X$.
2. Cho $T$ là một lược đồ và $f : T \to X$ là một cấu xạ sao cho $f^{-1}(Z)$ là một ước Cartier hữu hiệu trên $T$. Khi đó có đúng một cấu xạ $g : T \to \operatorname{Bl}_Z X$ với $b \circ g = f$.
:::

Vậy iđêan của $Z$ trở thành khả nghịch trên $\operatorname{Bl}_Z X$, và mỗi cấu xạ làm cho nó khả nghịch đều đi qua $b$ theo đúng một cách. Đây là **tính chất phổ dụng của phép nổ**. Nó xác định $\operatorname{Bl}_Z X$ sai khác một đẳng cấu duy nhất trên $X$.

::: proof
1. Trên một tập mở afin $\operatorname{Spec} A$ với $I = \Gamma(\operatorname{Spec} A, \mathcal{I})$, phép nổ được phủ bởi các tập $\operatorname{Spec} A[I/a]$, $a \in I$. Ở đó $I \cdot A[I/a]$ được sinh bởi $a$, và phần tử này không phải là một ước của không (@prop:prj-blow-up-pieces).
2. *Tính duy nhất.* Cho $g$ và $g'$ là hai cấu xạ như vậy. Trên mỗi tập mở afin của $X$, cấu xạ $b$ là riêng, nên $b$ là tách. Theo @prop:vlc-graph, có một lược đồ con đóng $F$ của $T$ sao cho một cấu xạ $h : T' \to T$ phân tích qua $F$ khi và chỉ khi $gh = g'h$. Trên $X \setminus Z$, cấu xạ $b$ là một đẳng cấu. Vậy $g = g'$ trên $T \setminus f^{-1}(Z)$. Cho $\operatorname{Spec} C \subseteq T$ là một tập mở mà trên đó $\mathcal{I}\mathcal{O}_T$ được sinh bởi một phần tử $c \in C$ không phải là một ước của không, và gọi $J \subseteq C$ là iđêan của $F$. Khi đó $\operatorname{Spec} C_c$ phân tích qua $F$, nên $J$ đi đến $0$ trong $C_c$. Ánh xạ $C \to C_c$ là đơn ánh. Do đó $J = 0$. Vậy $F = T$ và $g = g'$.

   *Sự tồn tại.* Lược đồ $T$ được phủ bởi các tập mở $T'$ mà $f$ ánh xạ vào một tập mở afin $\operatorname{Spec} A$ của $X$. Giả thiết đúng với mỗi tập con mở của $T'$. Vậy theo tính duy nhất, các cấu xạ trên các tập $T'$ trùng nhau trên các phần giao, và chúng dán lại được. Do đó ta có thể lấy $X = \operatorname{Spec} A$. Cho $I = (a_0, \dots, a_r)$. Ảnh của các $a_i$ là các lát cắt của bó khả nghịch $\mathcal{I}\mathcal{O}_T$ và sinh ra nó. Theo @thm:lbd-maps, chúng cho một cấu xạ $\varphi = (a_0 : \dots : a_r) : T \to \mathbb{P}^r_A$ trên $A$. Phép nổ là lược đồ con đóng của $\mathbb{P}^r_A$ ứng với hạt nhân $K$ của $A[x_0, \dots, x_r] \to A[It]$, $x_i \mapsto a_it$. Gọi $T_{a_i}$ là tập mở mà trên đó $a_i$ sinh ra $\mathcal{I}\mathcal{O}_T$. Trên tập này, đặt $e_j = a_j/a_i$, nên $e_ja_i = a_j$ trong $\mathcal{O}_T$. Cho $P \in K$ là thuần nhất bậc $d$. Khi đó $P(a_0, \dots, a_r) = 0$ trong $A$, nên $a_i^dP(e_0, \dots, e_r) = 0$ trên $T_{a_i}$. Ở đó $a_i$ là một cơ sở của $\mathcal{I}\mathcal{O}_T$, nên nó không phải là một ước của không. Do đó $P(e_0, \dots, e_r) = 0$. Iđêan của phép nổ trên $U_i$ được sinh bởi các phần tử $P/x_i^d$, và $\varphi$ gửi chúng đến $0$. Vậy $\varphi$ phân tích qua phép nổ.
:::

Nếu $\mathcal{I}$ khả nghịch trên $X$ thì cấu xạ đồng nhất của $X$ có tính chất của phần 2, nên $b$ là một đẳng cấu. Ta gặp lại @exr:prj-principal ở đây. Nếu $\mathcal{I}$ là lũy linh, ví dụ nếu $Z = X$, thì một phần tử sinh địa phương $c$ của $\mathcal{I}\mathcal{O}_T$ là lũy linh. Một phần tử như vậy chỉ có thể không phải là ước của không nếu vành là $0$. Vậy lược đồ rỗng là $T$ duy nhất, và nó là phép nổ.

## Mặt phẳng tại gốc tọa độ

::: example ex:lbd-blow-up-plane (Mặt phẳng nhìn từ tính chất phổ dụng)
Cho $X = \mathbb{A}^2_k = \operatorname{Spec} k[x, y]$, cho $Z$ là gốc tọa độ, và $\widetilde{X} = \operatorname{Bl}_Z X$.

*Các cấu xạ đến $\widetilde{X}$.* Một cấu xạ $f : T \to X$ là một cặp hàm $(x, y)$ trên $T$. Nó đi qua $\widetilde{X}$ nếu, một cách địa phương trên $T$, một trong hai hàm chia hết hàm kia và không phải là một ước của không. Với đường cong $t \mapsto (t^2, t^3)$, iđêan là $(t^2, t^3) = (t^2)$. Vậy đường cong đi qua phép nổ, trên mảnh $\operatorname{Spec} k[x, s]$ với $y = sx$, theo $t \mapsto (x, s) = (t^2, t)$. Đường cong có điểm lùi đã trở thành một đường cong trơn, tiếp xúc với ước ngoại lệ $x = 0$ (@fig:lbd-blow-up). Cấu xạ đồng nhất của $X$ không đi qua $\widetilde{X}$, vì $(x, y)$ không khả nghịch.

*Phép chiếu mở rộng được.* Các lát cắt $x$ và $y$ sinh ra bó khả nghịch $\mathcal{I}\mathcal{O}_{\widetilde{X}} = \mathcal{O}_{\widetilde{X}}(-E)$. Vậy chúng cho một cấu xạ $\widetilde{X} \to \mathbb{P}^1_k$, bằng $(x : y)$ bên ngoài $E$. Trên $E$, đó là một đẳng cấu $E \to \mathbb{P}^1_k$, và $\mathcal{O}_{\widetilde{X}}(-E)|_E = \mathcal{O}(1)$. Theo cùng cách, phép chiếu của @ex:lbd-projection trở thành một cấu xạ trên phép nổ của $\mathbb{P}^2_k$ tại điểm cơ sở của nó.

*Kéo lùi không phải là iđêan.* Trên $\operatorname{Spec} B$, $B = k[x, s]$, môđun của $b^\ast\mathcal{I}$ là $(x, y) \otimes_{k[x, y]} B$. Nó có các phần tử sinh $e_1, e_2$ ứng với $x$ và $y$, với một quan hệ duy nhất $ye_1 = xe_2$. Vì $y = sx$, quan hệ này là $x(se_1 - e_2) = 0$. Phần tử $se_1 - e_2$ khác $0$ và $x$ triệt tiêu nó. Trong $\mathcal{I}\mathcal{O}_{\widetilde{X}}$, tức là iđêan $xB$, nó trở thành $sx - y = 0$. Vậy $b^\ast\mathcal{I}$ không khả nghịch.
:::

::: figure fig:lbd-blow-up {fig=g13-lbd-blow-up width=0.95}
Ánh xạ $f(t) = (t^2, t^3)$ từ đường thẳng đến mặt phẳng đi qua phép nổ. Ở giữa là mảnh của phép nổ với các tọa độ $x$ và $s = y/x$, cùng với phép nâng $g(t) = (t^2, t)$ và ước ngoại lệ $E$. Các đường nằm ngang $s = c$ đi đến các đường thẳng $y = cx$ qua gốc tọa độ ở bên phải. Điểm $t = 0$ đi đến điểm $s = 0$ của $E$, tức là hướng của tiếp tuyến của điểm lùi.
:::

Với một hệ tuyến tính $V \subseteq \Gamma(X, \mathcal{L})$ trên một lược đồ $X$ kiểu hữu hạn trên $k$, các lát cắt trong $V$ sinh ra $\mathcal{B}\mathcal{L} \subseteq \mathcal{L}$ với một bó iđêan $\mathcal{B}$. Tập không điểm của nó là tập các điểm cơ sở. Hãy nổ $\mathcal{B}$, với $b : \widetilde{X} \to X$. Khi đó các kéo lùi của các lát cắt sinh ra bó khả nghịch $\mathcal{B}\mathcal{O}_{\widetilde{X}} \otimes b^\ast\mathcal{L}$. Vậy cấu xạ đến $\mathbb{P}^n_k$ mà $V$ cho bên ngoài các điểm cơ sở mở rộng được lên cả $\widetilde{X}$.

::: check chk:lbd-blow-up
1. Những cấu xạ nào trong các cấu xạ $\mathbb{A}^2_k \to \mathbb{A}^2_k$ cho bởi $(p, q) \mapsto (p, pq)$, $(p, q) \mapsto (p, q^2)$ và $(p, q) \mapsto (pq, pq)$ đi qua phép nổ của gốc tọa độ?
2. Cho $Z$ là gốc tọa độ của $\operatorname{Spec} k[x]/(x^2)$. Tìm phép nổ từ tính chất phổ dụng.
3. Vì sao tính duy nhất trong định lý không còn đúng nếu $f^{-1}(Z)$ là cả $T$? Cho một ví dụ với hai cấu xạ $g$.
4. Tìm phép nâng của đường cong $t \mapsto (t, t^2 + t)$ lên phép nổ của gốc tọa độ của mặt phẳng, và điểm của nó trên $E$.
:::
