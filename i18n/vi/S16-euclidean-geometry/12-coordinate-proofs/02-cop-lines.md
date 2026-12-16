---
title: "Đường thẳng và hệ số góc"
source: content/S16-euclidean-geometry/12-coordinate-proofs/02-cop-lines.md
source_hash: "ef061f02"
translator: agent
reviewed_by: ""
---

Ở S14, một đường thẳng có phương trình $y = mx + b$, và hệ số góc $m$ của nó là độ tăng chia cho độ chạy. Tập đó dùng tam giác đồng dạng để chỉ ra rằng hệ số góc không phụ thuộc vào hai điểm ta chọn, và tìm hệ số góc của hai đường thẳng vuông góc bằng phép quay một phần tư vòng. Mục này chứng minh các điều đó từ @sec:cop-axes. Ta viết phương trình dưới dạng $y = mx + k$, vì các mục sau dùng chữ $b$ cho một tọa độ.

## Phương trình của một đường thẳng

::: proposition prop:cop-line (Phương trình của một đường thẳng)
(a) Một đường thẳng đứng là tập hợp các điểm $(x, y)$ với $x = a$, với một số $a$ nào đó.

(b) Cho $\ell$ là một đường thẳng không thẳng đứng. Hai điểm khác nhau bất kỳ $(x_1, y_1)$ và $(x_2, y_2)$ của $\ell$ có $x_1 \ne x_2$, và thương
$$ m = \frac{y_2 - y_1}{x_2 - x_1} $$
như nhau với mọi cặp điểm như vậy. Đó là hệ số góc của $\ell$. Có một số $k$ sao cho $\ell$ là tập hợp các điểm có $y = mx + k$.

(c) Ngược lại, với mọi số $m$ và $k$, các điểm có $y = mx + k$ tạo thành một đường thẳng không thẳng đứng.
:::

::: proof
Phần (a) là @lem:cop-vertical.

(b) Trước hết ta chỉ ra rằng $\ell$ cắt mỗi đường thẳng đứng $v$ tại đúng một điểm. Nó cắt $v$ nhiều nhất một lần, vì $\ell \ne v$ (@thm:prf-lines-meet-once). Giả sử $\ell$ và $v$ song song. Trục hoành vuông góc với $v$, nên theo @cor:pll-perp-to-parallel, nó cắt $\ell$ và vuông góc với $\ell$. Khi đó $\ell$ là đường thẳng đứng, điều này sai. Vậy $\ell$ cắt $v$. Do đó với mỗi số $x$, đường thẳng $\ell$ có đúng một điểm có hoành độ này, và hai điểm khác nhau của $\ell$ có hoành độ khác nhau.

Bây giờ lấy ba điểm khác nhau $P_1$, $P_2$, $P_3$ của $\ell$. Theo tiên đề thước thẳng trên $\ell$, một trong ba điểm nằm giữa hai điểm kia; ta đánh số sao cho $P_2$ nằm giữa $P_1$ và $P_3$. Với $t = P_1 P_2 / P_1 P_3$, @prop:cop-section cho $x_2 - x_1 = t(x_3 - x_1)$ và $y_2 - y_1 = t(y_3 - y_1)$, và cũng cho $x_3 - x_2 = (1 - t)(x_3 - x_1)$ và $y_3 - y_2 = (1 - t)(y_3 - y_1)$. Vậy các cặp $P_1 P_2$, $P_2 P_3$ và $P_1 P_3$ cho cùng một thương. Bây giờ lấy hai cặp điểm bất kỳ $PQ$ và $RS$ của $\ell$. Các bộ ba $P, Q, R$ và $Q, R, S$ cho thấy $PQ$, $QR$ và $RS$ cho cùng một thương; nếu có hai điểm trùng nhau thì một bộ ba là đủ. Vậy mọi cặp đều cho cùng một số $m$.

Cố định một điểm $(x_0, y_0)$ của $\ell$, và đặt $k = y_0 - m x_0$. Mỗi điểm $(x, y)$ của $\ell$ có $y - y_0 = m(x - x_0)$, nên $y = mx + k$. Ngược lại, cho $y = mx + k$. Điểm của $\ell$ có hoành độ $x$ có tung độ $mx + k = y$, nên nó là điểm $(x, y)$, và $(x, y)$ nằm trên $\ell$.

(c) Các điểm $(0, k)$ và $(1, m + k)$ nằm trên hai đường thẳng đứng khác nhau, nên đường thẳng đi qua chúng không thẳng đứng. Theo (b), hệ số góc của nó là $\frac{(m + k) - k}{1 - 0} = m$, và phương trình của nó là $y = mx + k$, vì nó đi qua $(0, k)$. Vậy các điểm có $y = mx + k$ là các điểm của đường thẳng này.
:::

Một đường thẳng đứng không có hệ số góc, vì độ chạy $x_2 - x_1$ bằng 0. Mỗi đường thẳng có một phương trình $px + qy = r$ với $p$ và $q$ không đồng thời bằng 0: với $x = a$ lấy $p = 1$ và $q = 0$, và với $y = mx + k$ lấy $p = -m$ và $q = 1$.

## Đường thẳng song song và đường thẳng vuông góc

::: theorem thm:cop-parallel (Hai đường thẳng song song có hệ số góc bằng nhau)
Hai đường thẳng khác nhau không thẳng đứng song song với nhau khi và chỉ khi chúng có cùng hệ số góc. Hai đường thẳng đứng khác nhau thì song song, và một đường thẳng đứng cắt mọi đường thẳng không thẳng đứng.
:::

::: proof
Cho hai đường thẳng là $y = m_1 x + k_1$ và $y = m_2 x + k_2$. Một điểm chung có $m_1 x + k_1 = m_2 x + k_2$. Nếu $m_1 = m_2$ thì $k_1 \ne k_2$, vì hai đường thẳng khác nhau, và phương trình vô nghiệm: hai đường thẳng song song. Nếu $m_1 \ne m_2$, phương trình có nghiệm $x = \frac{k_2 - k_1}{m_1 - m_2}$, và hai đường thẳng cắt nhau. Các điều về đường thẳng đứng nằm trong chứng minh của @thm:cop-coordinates và @prop:cop-line.
:::

::: theorem thm:cop-perpendicular (Hai đường thẳng vuông góc)
Hai đường thẳng không thẳng đứng, có hệ số góc $m_1$ và $m_2$, vuông góc với nhau khi và chỉ khi
$$ m_1 m_2 = -1 . $$
Một đường thẳng đứng vuông góc với đúng các đường nằm ngang, tức là các đường thẳng có hệ số góc 0.
:::

::: proof
Nếu $m_1 = m_2$ thì hai đường thẳng song song hoặc trùng nhau, nên chúng không vuông góc, và $m_1 m_2 = m_1^2 \ge 0$ không bằng $-1$. Vậy cho $m_1 \ne m_2$. Theo @thm:cop-parallel, hai đường thẳng cắt nhau tại một điểm $P = (p, q)$. Như ở @fig:cop-slopes (b), đặt
$$ Q = (p + 1,\ q + m_1) , \qquad R = (p + 1,\ q + m_2) . $$
Điểm $Q$ nằm trên đường thẳng thứ nhất, vì nó cách $P$ một bước về bên phải và hệ số góc là $m_1$, và $R$ nằm trên đường thẳng thứ hai. Các điểm $Q$ và $R$ nằm trên một đường thẳng đứng, và $Q \ne R$. Theo @eq:cop-distance và @prop:cop-level-distance,
$$ PQ^2 = 1 + m_1^2 , \qquad PR^2 = 1 + m_2^2 , \qquad QR^2 = (m_1 - m_2)^2 = m_1^2 - 2 m_1 m_2 + m_2^2 . $$
Vậy
$$ PQ^2 + PR^2 - QR^2 = 2 + 2 m_1 m_2 . $$
Nếu $m_1 m_2 = -1$ thì biểu thức này bằng 0, nên $PQ^2 + PR^2 = QR^2$, và góc $QPR$ là góc vuông theo định lý Pythagore đảo (@thm:pyt-converse). Nếu hai đường thẳng vuông góc thì góc $QPR$ là góc vuông, nên $PQ^2 + PR^2 = QR^2$ theo định lý Pythagore (@thm:pyt-similar), và $m_1 m_2 = -1$.

Cho $v$ là một đường thẳng đứng. Mỗi đường nằm ngang vuông góc với nó theo @thm:cop-coordinates. Ngược lại, cho $\ell \perp v$. Đường thẳng $v$ là trục tung hoặc song song với trục tung, nên $\ell$ vuông góc với trục tung (@cor:pll-perp-to-parallel), và $\ell$ là đường nằm ngang.
:::

::: figure fig:cop-slopes {fig=s16-cop-slopes width=0.8}
(a) Hai đường thẳng song song có hệ số góc $\tfrac12$: các tam giác hệ số góc với độ chạy 2 và độ tăng 1 trên hai đường thẳng là như nhau. (b) Các đường thẳng đi qua $P$ có hệ số góc $m_1$ và $m_2$. Các điểm $Q$ và $R$ cách $P$ một bước về bên phải trên hai đường thẳng, và $QR$ thẳng đứng, có độ dài $|m_1 - m_2|$.
:::

Ở S14, số $-\frac{1}{m}$ được gọi là số đối của nghịch đảo của $m$, và dấu hiệu được chứng minh bằng cách quay một tam giác hệ số góc một góc vuông. Ở đây chứng minh dùng định lý Pythagore và định lý đảo của nó. Hai chứng minh dựa trên những điều khác nhau và cho cùng một dấu hiệu.

::: example ex:cop-foot (Khoảng cách từ một điểm đến một đường thẳng)
Tìm khoảng cách từ điểm $P = (6, 1)$ đến đường thẳng $\ell$ có phương trình $y = 2x - 1$.

Đoạn thẳng ngắn nhất từ $P$ đến $\ell$ là đường vuông góc (@thm:iso-shortest). Đường thẳng đi qua $P$ và vuông góc với $\ell$ có hệ số góc $-\frac12$, nên phương trình của nó là $y - 1 = -\frac12 (x - 6)$, hay $x + 2y = 8$. Chân $F$ nằm trên cả hai đường thẳng: $x + 2(2x - 1) = 8$ cho $x = 2$ và $y = 3$. Vậy $F = (2, 3)$, và khoảng cách là $PF = \sqrt{4^2 + 2^2} = 2\sqrt5 \approx 4.47$.
:::

## Phép vị tự

Chương 6 nghiên cứu tam giác đồng dạng, và S12 tạo ra các hình đồng dạng bằng phép vị tự. Với tọa độ, phép vị tự là một công thức ngắn.

::: proposition prop:cop-enlargement (Phép vị tự trong tọa độ)
Cho $k > 0$, và cho phép biến hình $E$ biến mỗi điểm $(x, y)$ thành $(kx, ky)$. Khi đó $E(P) E(Q) = k \cdot PQ$ với mọi điểm $P$ và $Q$. Vậy $E$ biến mỗi tam giác thành một tam giác đồng dạng với tỉ số $k$, và biến mỗi đường thẳng thành một đường thẳng song song với nó hoặc thành chính nó.
:::

::: proof
Theo @eq:cop-distance, $E(P) E(Q)^2 = (k x_2 - k x_1)^2 + (k y_2 - k y_1)^2 = k^2 \cdot PQ^2$. Một tam giác $PQR$ biến thành một tam giác có ba cạnh dài gấp $k$ lần, nên hai tam giác đồng dạng theo trường hợp c.c.c (@thm:smr-sss). Đường thẳng $y = mx + c$ biến thành các điểm $(kx, k(mx + c))$, thỏa mãn $Y = mX + kc$ với $X = kx$ và $Y = ky$: một đường thẳng có cùng hệ số góc. Một đường thẳng đứng $x = a$ biến thành đường thẳng đứng $x = ka$.
:::

Điểm $O$ đứng yên, và mỗi điểm $P$ di chuyển dọc theo tia $OP$ đến khoảng cách gấp $k$ lần khoảng cách cũ của nó đến $O$. Đây là phép vị tự tâm $O$ tỉ số $k$ của S12.

::: check chk:cop-lines
1. Tìm hệ số góc và phương trình của đường thẳng đi qua $(-1, 4)$ và $(3, -4)$.
2. Các đường thẳng $y = \frac23 x + 1$ và $3x + 2y = 5$ song song, vuông góc hay không phải cả hai?
3. Trong chứng minh của @thm:cop-perpendicular, vì sao ta cần $m_1 \ne m_2$ trước khi chọn $P$?
:::
