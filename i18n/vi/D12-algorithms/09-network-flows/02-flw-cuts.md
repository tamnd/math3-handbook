---
title: "Lát cắt"
source: content/D12-algorithms/09-network-flows/02-flw-cuts.md
source_hash: "fca8fc81"
translator: agent
reviewed_by: ""
---

Một lát cắt chia các đỉnh thành một phía chứa đỉnh phát và một phía chứa đỉnh thu. Mọi hàng hóa tới được $t$ đều đi từ phía thứ nhất sang phía thứ hai, nên các cung đi qua lát cắt chặn luồng.

::: definition def:flw-cut (Lát cắt và khả năng thông qua của nó)
Một **lát cắt s-t** của $N$ là một phân hoạch $(S, T)$ của $V$ với $s \in S$ và $t \in T$. Khả năng thông qua của nó là
$$c(S, T) = \sum_{u \in S} \sum_{v \in T} c(u, v),$$
tổng các khả năng thông qua của các cung từ $S$ tới $T$. Các cung này là các cung thuận của lát cắt, và các cung từ $T$ tới $S$ là các cung nghịch của nó. Một lát cắt cực tiểu là một lát cắt có khả năng thông qua nhỏ nhất.
:::

::: lean def:flw-cut
:::

Ta thường nói “lát cắt” thay cho lát cắt $s$-$t$. Phía $S$ xác định lát cắt, vì $T = V \setminus S$. Có $2^{n-2}$ lát cắt, mỗi lát cắt ứng với một tập con của $V \setminus \{s, t\}$, nên một lát cắt cực tiểu tồn tại. Các cung nghịch mang luồng quay về phía $s$, và bổ đề tiếp theo trừ phần luồng đó.

::: lemma lem:flw-cut-flow (Luồng ròng qua một lát cắt)
Với mỗi luồng $f$ và mỗi lát cắt $(S, T)$,
$$|f| = f(S, T) - f(T, S).$$
:::

::: proof
Với một đỉnh $u$, hiệu $f(u, V) - f(V, u)$ bằng $|f|$ khi $u = s$ và bằng 0 khi $u \in S \setminus \{s\}$, theo điều kiện bảo toàn, vì $t \notin S$. Cộng trên $u \in S$:
$$|f| = \sum_{u \in S} \sum_{v \in V} \bigl( f(u, v) - f(v, u) \bigr).$$
Tách tổng bên trong thành phần $v \in S$ và phần $v \in T$. Phần với $v \in S$ là $f(S, S) - f(S, S) = 0$, vì mỗi cặp của $S$ xuất hiện một lần với mỗi dấu. Phần với $v \in T$ là $f(S, T) - f(T, S)$.
:::

::: lean lem:flw-cut-flow
:::

@fig:flw-cut cho thấy luồng của @fig:flw-opening và lát cắt với $S = \{s, a, c\}$. Ba cung thuận mang $7 + 3 + 7 = 17$ đơn vị ra khỏi $S$, và hai cung nghịch mang $1 + 3 = 4$ đơn vị quay lại. Luồng ròng là $17 - 4 = 13$, đúng bằng giá trị của luồng, như bổ đề nói. Khả năng thông qua của lát cắt này là $8 + 6 + 9 = 23$, lớn hơn 13 rất nhiều.

::: figure fig:flw-cut {fig=d12-flw-cut width=0.95}
Lát cắt với $S = \{s, a, c\}$, tô bóng, cho luồng của @fig:flw-opening. Các cung thuận $sb$, $ad$ và $ce$, có màu thứ nhất, mang 17 đơn vị từ $S$ sang $T$. Các cung nghịch $ba$ và $dc$, có màu thứ hai, mang 4 đơn vị quay lại. Luồng ròng $17 - 4$ là giá trị 13, và khả năng thông qua của lát cắt là 23.
:::

Bổ đề cho lát cắt với $S = \{s\}$ chính là định nghĩa của $|f|$. Với lát cắt có $T = \{t\}$, nó nói rằng $|f| = f(V, t) - f(t, V)$, sự kiện của @sec:flw-networks. Giữa hai lát cắt này, mỗi lát cắt đều thấy cùng một luồng ròng.

::: proposition prop:flw-weak-duality (Mỗi luồng nhiều nhất bằng mỗi lát cắt)
Với mỗi luồng $f$ và mỗi lát cắt $(S, T)$, $|f| \le c(S, T)$. Nếu $|f| = c(S, T)$, thì $f$ là một luồng cực đại và $(S, T)$ là một lát cắt cực tiểu. Trong trường hợp này, mỗi cung thuận của lát cắt đều đầy, với $f(u, v) = c(u, v)$, và mỗi cung nghịch đều trống, với $f(v, u) = 0$.
:::

::: proof
Theo @lem:flw-cut-flow và điều kiện khả năng thông qua,
$$|f| = f(S, T) - f(T, S) \le f(S, T) \le c(S, T).$$
Nếu $|f| = c(S, T)$, thì mỗi luồng $f'$ có $|f'| \le c(S, T) = |f|$, và mỗi lát cắt $(S', T')$ có $c(S', T') \ge |f| = c(S, T)$. Đẳng thức cũng xảy ra ở cả hai bước của chuỗi. Bước thứ hai là một tổng các số hạng $c(u, v) - f(u, v) \ge 0$ trên các cung thuận, nên mỗi số hạng bằng 0. Bước thứ nhất là tổng $f(T, S) \ge 0$ của các luồng trên các cung nghịch, nên mỗi luồng này bằng 0.
:::

::: lean prop:flw-weak-duality
:::

Mệnh đề là một dạng của tính đối ngẫu. Mỗi luồng cho một cận dưới của giá trị lớn nhất, và mỗi lát cắt cho một cận trên. Trong @fig:flw-opening, hai cận gặp nhau tại 13, nên lát cắt tô bóng chứng minh rằng luồng là một luồng cực đại, và luồng chứng minh rằng lát cắt là một lát cắt cực tiểu. Các cung $ac$, $dc$ và $df$ đều đầy, và không cung nào đi vào phía tô bóng.

Một luồng và một lát cắt có luôn gặp nhau không, và làm sao tìm được chúng? Hai mục tiếp theo trả lời cả hai câu hỏi. Các phép thử của gói Go tìm qua mọi $2^{n-2}$ lát cắt của các mạng có nhiều nhất 10 đỉnh.

::: check chk:flw-cuts
1. Trong @fig:flw-opening, tính khả năng thông qua của các lát cắt với $S = \{s\}$, $S = \{s, a, b\}$ và $S = V \setminus \{t\}$.
2. Với lát cắt có $S = \{s, b, d\}$ trong @fig:flw-opening, liệt kê các cung thuận và các cung nghịch, và kiểm tra @lem:flw-cut-flow.
3. Một cung nghịch của một lát cắt cực tiểu có thể mang luồng trong một luồng cực đại không?
:::
