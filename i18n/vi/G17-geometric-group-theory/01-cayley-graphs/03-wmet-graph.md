---
title: "Đồ thị Cayley như một không gian mêtric"
source: content/G17-geometric-group-theory/01-cayley-graphs/03-wmet-graph.md
source_hash: "28951121"
translator: agent
reviewed_by: ""
---

Mêtric từ chỉ biết các số nguyên. Trong mặt phẳng bạn còn có thể dừng lại ở mỗi điểm của một đường đi ngắn nhất. Trong đồ thị Cayley, các cạnh lấp các khoảng trống giữa các phần tử.

## Các cạnh có độ dài một

Trong A3, đồ thị Cayley của $G$ ứng với $S$ có một mũi tên từ $g$ đến $gs$, mang nhãn $s$, cho mỗi $g \in G$ và mỗi $s \in S$ (@def:cos-cayley-graph). Bây giờ ta tạo một không gian từ nó. Ta lấy một điểm cho mỗi $g \in G$ và một bản sao $e_{g,s}$ của $[0, 1]$ cho mỗi cặp $(g, s)$. Ta dán điểm đầu của $e_{g,s}$ vào $g$ và điểm cuối của nó vào $gs$. Đây là một đồ thị theo nghĩa của @def:svk-graph, và ta viết nó là $\mathrm{Cay}(G, S)$.

Nếu $s$ có cấp $2$, thì $e_{g,s}$ đi từ $g$ đến $gs$, còn $e_{gs,s}$ đi ngược về, nên có hai cạnh giữa $g$ và $gs$. Trong hình vẽ, ta vẽ một cặp như vậy thành một đoạn, vì các khoảng cách không thấy sự khác biệt. Trong @sec:wmet-loops ta dán các đĩa vào các cạnh, và ở đó ta giữ cả hai cạnh.

Đi dọc theo $e_{g,s}$ là nhân với $s$ từ bên phải, và đi ngược lại là nhân với $s^{-1}$. Vậy một từ $w = x_1 \cdots x_k$ và một đỉnh $g$ cho một đường đi theo các cạnh, từ $g$ qua $gx_1$, $gx_1x_2$ và cứ thế đến $gw$. Ta nói rằng đường đi này *đọc* $w$. Vì $S$ sinh ra $G$, đồ thị là liên thông (@prop:cos-cayley-connected).

Cho mỗi cạnh độ dài $1$. Khoảng cách $d(p, q)$ của hai điểm trong $\mathrm{Cay}(G, S)$ là độ dài nhỏ nhất của một đường đi từ $p$ đến $q$ gồm hữu hạn cạnh và phần của cạnh. Độ dài nhỏ nhất tồn tại. Thật vậy, hoặc đường đi nằm trong một cạnh, hoặc nó rời cạnh của $p$ qua một trong hai đầu, đi theo các cạnh, rồi vào cạnh của $q$ qua một đầu. Khoảng cách này là một mêtric: các đường đi có thể được đảo chiều và nối với nhau.

::: definition def:wmet-geodesic-space (Không gian trắc địa)
Cho $(X, d)$ là một không gian mêtric. Một *đường trắc địa* từ $p$ đến $q$ trong $X$ là một ánh xạ $c \colon [0, L] \to X$ với $c(0) = p$, $c(L) = q$ và $d(c(s), c(t)) = |s - t|$ với mọi $s, t \in [0, L]$. Không gian $X$ là một **không gian mêtric trắc địa** nếu mỗi cặp hai điểm của nó được nối bởi một đường trắc địa.
:::

Vậy $L = d(p, q)$, và một đường trắc địa là một đường đi ngắn nhất. Trong hình học Riemann, một đường trắc địa chỉ cần là ngắn nhất giữa các điểm gần nhau.

::: proposition prop:wmet-cayley-geodesic (Đồ thị Cayley là trắc địa)
Cho $S$ là một tập phần tử sinh của $G$.

1. Không gian $\mathrm{Cay}(G, S)$ là một không gian mêtric trắc địa, và trên các đỉnh của nó khoảng cách là mêtric từ $d_S$.
2. Mỗi $k \in G$ tác động bằng phép đẳng cự đưa $g$ đến $kg$ và $e_{g,s}$ đến $e_{kg,s}$. Chỉ có $k = 1$ có điểm cố định.
:::

::: proof
Một đường đi từ $g$ đến $h$ có độ dài nhỏ nhất không quay đầu ở điểm nào bên trong một cạnh, nên nó là một đường đi theo các cạnh. Nó đọc một từ $w$ với $gw = h$, tức là một từ gọi tên $g^{-1}h$. Vậy độ dài nhỏ nhất là $|g^{-1}h|_S$. Bây giờ hãy đi trên một đường đi có độ dài nhỏ nhất từ $p$ đến $q$ với vận tốc $1$. Mỗi phần của nó là một đường đi ngắn nhất giữa hai đầu của phần ấy, vì một phần ngắn hơn sẽ cho một đường đi ngắn hơn. Vậy đường đi này là một đường trắc địa.

Ánh xạ trong phần 2 tương thích với phép dán, vì điểm cuối của $e_{kg,s}$ là $kgs$. Nó bảo toàn độ dài của các đường đi và có nghịch đảo, nên nó là một phép đẳng cự. Với $k \ne 1$, nó dời mỗi đỉnh $g$ đến $kg \ne g$ và mỗi cạnh $e_{g,s}$ đến một cạnh khác $e_{kg,s}$.
:::

Giữa hai điểm có thể có nhiều đường trắc địa. Lấy $\mathbb{Z}^2$ với các phần tử sinh $(1,0)$ và $(0,1)$, và $p, q \ge 0$. Một đường trắc địa từ $(0,0)$ đến $(p, q)$ là một từ có $p$ chữ cái loại này và $q$ chữ cái loại kia. Vậy có $\binom{p+q}{p}$ đường như thế.

## Những đồ thị nào là đồ thị Cayley?

Hãy bỏ các nhãn, các hướng và các khuyên, tức là các cạnh từ một đỉnh đến chính nó, và nối hai đỉnh bằng không quá một đoạn. Ta gọi kết quả là *đồ thị Cayley đơn* của $G$ ứng với $S$. Với $1 \notin S$, hai đỉnh $g, h$ kề nhau trong đồ thị này đúng khi $g^{-1}h$ hoặc $h^{-1}g$ thuộc $S$. Định lý sau nhận ra các đồ thị này nhờ tính đối xứng của chúng. Một nhóm tác động tự do và bắc cầu lên một tập $V$ nếu với mỗi $u, v \in V$ có đúng một $g$ trong nhóm với $gu = v$.

::: theorem thm:wmet-sabidussi (Định lý Sabidussi)
Cho $G$ là một nhóm, và cho $\Gamma$ là một đồ thị liên thông không có khuyên và không có cạnh bội, trong đó mỗi đỉnh có hữu hạn đỉnh kề. Các điều sau tương đương.

1. Đồ thị $\Gamma$ đẳng cấu với đồ thị Cayley đơn của $G$ ứng với một tập phần tử sinh hữu hạn $S$ với $1 \notin S$.
2. Nhóm $G$ tác động lên $\Gamma$ bằng các tự đẳng cấu, và tác động lên tập đỉnh $V$ là tự do và bắc cầu.
:::

::: proof
Giả sử có điều 1. Nhóm $G$ tác động lên đồ thị Cayley đơn bởi $k \cdot g = kg$. Tác động này đưa hai đỉnh kề nhau thành hai đỉnh kề nhau, vì $(kg)^{-1}(kh) = g^{-1}h$. Với hai đỉnh $u, v$, phần tử $k$ duy nhất với $ku = v$ là $vu^{-1}$.

Giả sử có điều 2. Chọn một đỉnh $v_0$, và cho $S$ là tập các $s \in G$ mà $sv_0$ là một đỉnh kề của $v_0$. Các $s$ khác nhau cho các đỉnh kề khác nhau, nên $S$ hữu hạn, và $1 \notin S$, vì không có khuyên. Ánh xạ $\varphi \colon G \to V$, $\varphi(g) = gv_0$, là một song ánh. Hai đỉnh $gv_0$ và $hv_0$ kề nhau đúng khi $v_0$ và $g^{-1}hv_0$ kề nhau, tức là khi $g^{-1}h \in S$. Nếu $s \in S$, thì $s^{-1}$ đưa hai đỉnh kề nhau $v_0, sv_0$ đến $s^{-1}v_0, v_0$, nên $s^{-1} \in S$. Vậy $\varphi$ là một đẳng cấu từ đồ thị Cayley đơn của $G$ ứng với $S$ đến $\Gamma$, một khi ta biết rằng $S$ sinh ra $G$. Cho $g \in G$. Vì $\Gamma$ liên thông, có các đỉnh $v_0 = g_0v_0, g_1v_0, \dots, g_kv_0 = gv_0$, mỗi đỉnh kề với đỉnh đứng ngay trước nó, với $g_0 = 1$ và $g_k = g$. Khi đó $s_i = g_{i-1}^{-1}g_i \in S$, và $g = s_1 s_2 \cdots s_k$.
:::

Định lý này là của Sabidussi [@sabidussi1958]. Tác động trong phần 2 không nhất thiết tự do trên các cạnh. Nếu $s \in S$ có cấp $2$, thì $gsg^{-1}$ đổi chỗ hai đỉnh $g$ và $gs$, nên nó cố định trung điểm của đoạn nối chúng.

::: example ex:wmet-hexagon (Một đồ thị và hai nhóm)
Một hình lục giác là đồ thị Cayley đơn của $\mathbb{Z}/6$ với $S = \{1\}$: nhóm tác động bằng các phép quay. Nó cũng là đồ thị Cayley đơn của $S_3$ với $S = \{ (1\ 2), (2\ 3) \}$. Tích $(1\ 2)(2\ 3)$ có cấp $3$, nên đường đi dùng luân phiên hai phần tử sinh ghé thăm cả sáu phần tử rồi khép kín. Ở đây các phần tử sinh tác động như các phép phản xạ, có trục lần lượt đi qua trung điểm của hai cạnh kề nhau. Vậy đồ thị không xác định nhóm.
:::

::: check chk:wmet-graph
1. Trong trường hợp nào $\mathrm{Cay}(G, S)$ có hai cạnh giữa $1$ và $s$?
2. Trong $\mathrm{Cay}(\mathbb{Z}, \{1\})$, khoảng cách từ trung điểm của cạnh $e_{0,1}$ đến đỉnh $4$ là bao nhiêu?
3. Có bao nhiêu đường trắc địa đi từ $(0, 0)$ đến $(2, 2)$ trong $\mathbb{Z}^2$ với các phần tử sinh $(1, 0)$ và $(0, 1)$?
4. Nhóm $\mathbb{Z}/6$ tác động tự do và bắc cầu lên sáu đỉnh của một hình lăng trụ tam giác. Tập $S$ nào cho hình lăng trụ này?
:::
