---
title: "Ánh xạ tuyến tính"
source: content/N6-measure/11-change-of-variables-rn/01-cvar-linear.md
source_hash: "4377cdd3"
translator: agent
reviewed_by: ""
---

Một ánh xạ tuyến tính $T : \mathbb{R}^n \to \mathbb{R}^n$ biến khối lập phương đơn vị thành một hình hộp, và A1 đã chứng tỏ rằng thể tích của hình hộp đó là $|\det T|$ (@thm:det-volume). N2 đã mở rộng điều này cho các tập đo được Jordan (@thm:linear-change-volume), và trên các tập này thể tích Jordan là độ đo Lebesgue (@prop:omeas-jordan). Ở đây ta chứng minh nó cho mọi tập đo được Lebesgue. Trước hết là hai ánh xạ của mặt phẳng, trong @fig:cvar-linear.

::: example ex:cvar-shear-scaling
Phép trượt $S(x, y) = (x + y, y)$ biến hình vuông đơn vị $[0, 1]^2$ thành hình bình hành với các đỉnh $(0, 0)$, $(1, 0)$, $(2, 1)$ và $(1, 1)$. Đường thẳng ở độ cao $y$ cắt hình vuông theo một đoạn có độ dài $1$, và $S$ dời đoạn này sang phải một khoảng $y$. Vậy mỗi lát cắt nằm ngang của ảnh có độ dài $1$, và theo định lý Tonelli diện tích của ảnh là $1 = \det S$. Phép co giãn $D(x, y) = (2x, 1.5y)$ biến hình vuông thành hình chữ nhật $[0, 2] \times [0, 1.5]$, có diện tích $3 = \det D$.
:::

::: figure fig:cvar-linear {fig=n6-cvar-linear width=0.85}
Hình vuông đơn vị (đường viền) và các ảnh của nó qua phép trượt $S$ (bên trái) và phép co giãn $D$ (bên phải) của @ex:cvar-shear-scaling. Trong cả hai trường hợp, diện tích là $|\det|$.
:::

::: theorem thm:cvar-linear (Đổi biến tuyến tính)
Cho $T : \mathbb{R}^n \to \mathbb{R}^n$ tuyến tính, và cho $E \subseteq \mathbb{R}^n$ đo được Lebesgue. Khi đó $T(E)$ đo được Lebesgue, và
$$ m(T(E)) = |\det T| \, m(E) . $$ {#eq:cvar-linear}
:::

Chứng minh tách $T$ thành các ánh xạ sơ cấp. Một ma trận sơ cấp (@def:elementary-matrix) đổi chỗ hai tọa độ, nhân một tọa độ với một số $c \ne 0$, hoặc cộng $c$ lần một tọa độ vào một tọa độ khác. @fig:cvar-elementary cho thấy một ánh xạ của mỗi loại.

::: figure fig:cvar-elementary {fig=n6-cvar-elementary width=0.95}
Hình vuông $[1, 2] \times [0.25, 1.25]$ (nét đứt) và ảnh của nó (tô màu) qua ba ánh xạ sơ cấp. Mũi tên là ảnh của cạnh dưới. (a) Phép đổi chỗ $(x, y) \mapsto (y, x)$, với $|\det| = 1$. (b) Phép co giãn $(x, y) \mapsto (2x, y)$, với $|\det| = 2$. (c) Phép trượt $(x, y) \mapsto (x, y + x)$, với $|\det| = 1$.
:::

::: proof
Kế hoạch có bốn bước. Một $T$ suy biến ánh xạ vào một siêu phẳng có độ đo không. Một $T$ khả nghịch nhân các độ đo Borel với một hằng số $c_T$. Các hằng số nhân với nhau, nên chỉ cần xét các ánh xạ sơ cấp. Sau đó các tập không mở rộng kết quả cho mọi tập đo được.

Trước hết cho $\det T = 0$. Khi đó $T(\mathbb{R}^n)$ nằm trong một siêu phẳng $H = \{ y : a \cdot y = 0 \}$ với $a \ne 0$. Giả sử $a_n \ne 0$. Với $y_1, \dots, y_{n-1}$ cố định, lát cắt của $H$ theo hướng $y_n$ là một điểm, có độ đo $0$. Vậy $m(H) = 0$ theo định lý Tonelli (@thm:fub-tonelli), và tập con $T(E)$ của $H$ đo được với độ đo $0$, vì độ đo Lebesgue đầy đủ.

Bây giờ cho $T$ khả nghịch. Khi đó $T$ là một đồng phôi, nên nó biến tập Borel thành tập Borel. Với một tập Borel $B$, đặt $\mu(B) = m(T(B))$. Vì $T$ là đơn ánh, $\mu$ là một độ đo. Vì $T(B + x) = T(B) + T(x)$, độ đo này bất biến tịnh tiến. Tập $T((0, 1]^n)$ bị chặn, nên $\mu((0, 1]^n) < \infty$. Theo @thm:omeas-translation-unique có một số $c_T \ge 0$ với $m(T(B)) = c_T \, m(B)$ cho mọi tập Borel $B$.

Với $S$ và $T$ khả nghịch, ta có $m(ST(B)) = c_S c_T \, m(B)$, nên $c_{ST} = c_S c_T$. Ngoài ra $|\det ST| = |\det S| \, |\det T|$ (@thm:det-product). Mọi ma trận khả nghịch là tích của các ma trận sơ cấp (@thm:invertible-elementary), nên chỉ cần chứng minh $c_T = |\det T|$ cho một $T$ sơ cấp. Một phép đổi chỗ biến $(0, 1]^n$ thành chính nó, nên $c_T = 1$. Một phép co giãn một tọa độ với hệ số $c$ biến $(0, 1]^n$ thành một hộp với một cạnh $|c|$ và các cạnh khác bằng $1$, nên $c_T = |c|$. Cho $T$ cộng $c x_j$ vào $x_i$ với $i \ne j$. Cố định mọi tọa độ trừ $x_i$. Lát cắt của $T((0, 1]^n)$ theo hướng $x_i$ là một khoảng có độ dài $1$, được dời đi $c x_j$. Vậy $c_T = 1$ theo định lý Tonelli.

Cuối cùng, cho $E$ đo được. Chứng minh của @thm:omeas-regularity đúng trong $\mathbb{R}^n$ (@sec:omeas-rn), nên $E = B \cup N$ với $B$ là một tập $F_\sigma$ và $m(N) = 0$. Có một tập Borel $Z \supseteq N$ với $m(Z) = 0$. Khi đó $m(T(Z)) = c_T \cdot 0 = 0$, nên $T(N)$ là một tập không. Vậy $T(E) = T(B) \cup T(N)$ đo được, và $m(T(E)) = m(T(B)) = |\det T| \, m(E)$.
:::

Định lý áp dụng được cho cả những tập không phải là tập đo được Jordan, như tập các điểm của $[0, 1]^n$ có tọa độ hữu tỉ. Một ánh xạ trực giao giữ nguyên khoảng cách, và nó cũng giữ nguyên độ đo Lebesgue.

::: proposition prop:cvar-rotation (Phép quay giữ nguyên độ đo Lebesgue)
Cho $R : \mathbb{R}^n \to \mathbb{R}^n$ tuyến tính với $|Rx| = |x|$ cho mọi $x$. Khi đó $m(R(E)) = m(E)$ cho mọi tập đo được $E$.
:::

::: proof
Ánh xạ $R$ là đơn ánh, và nó biến hình cầu đơn vị mở $B(0, 1)$ lên chính nó. Theo @eq:cvar-linear, $m(B(0, 1)) = |\det R| \, m(B(0, 1))$, và $0 < m(B(0, 1)) < \infty$. Vậy $|\det R| = 1$.
:::

::: check chk:cvar-linear
1. Tìm diện tích của ảnh của hình tròn $\{ x^2 + y^2 \le 1 \}$ qua $T(x, y) = (3x, x + 2y)$.
2. Vì sao $T(\mathbb{R}^2)$ là một tập không với $T(x, y) = (x + y, 2x + 2y)$?
3. Phép đổi chỗ $T(x, y) = (y, x)$ có $\det T = -1$. Tìm $m(T(E))$ theo $m(E)$.
:::
