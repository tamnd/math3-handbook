---
title: "Bổ đề đếm và bổ đề xóa bỏ cho mỗi đồ thị"
source: content/D7-extremal-combinatorics/05-counting-removal/05-rmvl-graph-removal.md
source_hash: "85649aeb"
translator: agent
reviewed_by: ""
---

Bây giờ cho $H$ là một đồ thị cố định bất kỳ với các đỉnh $1, \dots, h$. Ta muốn tìm $H$ trong các cặp chính quy, đếm các bản sao của nó, và xóa hết chúng. Bổ đề thứ nhất tìm một bản sao, và nó dùng được ngay cả khi $H$ lớn, miễn là các bậc của nó nhỏ.

## Tìm một bản sao

::: lemma lem:rmvl-embedding (Bổ đề nhúng)
Cho $H$ là một đồ thị có các đỉnh $1, \dots, h$ và bậc lớn nhất $\Delta \ge 1$. Cho $0 < \varepsilon < d \le 1$ với
$$ (d - \varepsilon)^{\Delta} \ge 2 \Delta \varepsilon . $$ {#eq:rmvl-embedding-condition}
Cho $V_1, \dots, V_h$ là các tập đỉnh của một đồ thị $G$, không nhất thiết khác nhau. Giả sử với mỗi cạnh $ij$ của $H$, cặp $(V_i, V_j)$ là $\varepsilon$-chính quy với mật độ ít nhất $d$. Nếu $\lvert V_i \rvert \ge \frac{h}{\Delta \varepsilon}$ với mỗi $i$ thì có $h$ đỉnh khác nhau $x_i \in V_i$ sao cho $x_i x_j$ là một cạnh của $G$ với mỗi cạnh $ij$ của $H$.
:::

Đây là **bổ đề nhúng**. Ta chọn lần lượt $x_1, x_2, \dots, x_h$. Với mỗi đỉnh $j$ của $H$ chưa có ảnh, ta giữ một tập $C_j \subseteq V_j$ gồm các *ứng viên*, là các đỉnh kề với mọi $x_i$ đã chọn mà $ij \in E(H)$. Mỗi lần chọn làm một số tập này nhỏ đi, và ta chọn sao cho không có tập nào co lại quá nhiều. @fig:rmvl-embedding cho thấy các ứng viên với một chu trình 4 đỉnh.

::: figure fig:rmvl-embedding {fig=d7-rmvl-embedding width=1}
Các tập ứng viên trong khi ta đặt chu trình 4 đỉnh với các đỉnh 1, 2, 3, 4. Mỗi hình có bốn tập $V_1, \dots, V_4$, và phần tô bóng của một tập cho thấy các ứng viên của nó. (a) Sau khi chọn $x_1$, các ứng viên trong $V_2$ và $V_4$ là các đỉnh kề của $x_1$. (b) Việc chọn $x_2$ làm số ứng viên trong $V_3$ nhỏ đi. (c) Việc chọn $x_3$ làm số ứng viên trong $V_4$ giảm một nửa, vì chúng phải kề với cả $x_1$ và $x_3$. Mỗi đỉnh còn lại ở đó đều có thể là $x_4$.
:::

::: proof
Lúc đầu $C_j = V_j$. Khi $x_i$ được chọn, mỗi đỉnh kề $j > i$ của $i$ nhận tập mới $C_j \cap N(x_i)$. Ta duy trì tính chất
$$ \lvert C_j \rvert \ge (d - \varepsilon)^{s_j} \lvert V_j \rvert , $$ {#eq:rmvl-candidates}
trong đó $s_j$ là số các đỉnh kề của $j$ đã có ảnh được chọn. Vì $s_j \le \Delta$ và $0 < d - \varepsilon < 1$, điều kiện @eq:rmvl-embedding-condition cho $\lvert C_j \rvert \ge 2 \Delta \varepsilon \lvert V_j \rvert$ tại mọi thời điểm.

Giả sử $x_1, \dots, x_{i-1}$ đã được chọn. Cho $j > i$ là một đỉnh kề của $i$. Tập $C_j$ có ít nhất $\varepsilon \lvert V_j \rvert$ đỉnh. Vậy theo @lem:szrl-degrees, có ít hơn $\varepsilon \lvert V_i \rvert$ đỉnh của $V_i$ có ít hơn $(d - \varepsilon) \lvert C_j \rvert$ đỉnh kề trong $C_j$. Có không quá $\Delta$ đỉnh $j$ như vậy. Do đó có ít hơn $\Delta \varepsilon \lvert V_i \rvert$ đỉnh của $V_i$ là xấu với một $j$ nào đó. Ta cũng không được dùng lại $x_1, \dots, x_{i-1}$. Tập $C_i$ vẫn có nhiều hơn
$$ 2 \Delta \varepsilon \lvert V_i \rvert - \Delta \varepsilon \lvert V_i \rvert - (h - 1) \ge h - (h - 1) = 1 $$
đỉnh không xấu và chưa được dùng. Chọn $x_i$ trong số đó. Khi đó @eq:rmvl-candidates lại đúng. Đỉnh $x_i \in C_i$ kề với mọi $x_j$ có $j < i$ và $ij \in E(H)$.
:::

Các tập $V_i$ có thể bằng nhau, chẳng hạn với hai đỉnh không kề nhau của $H$. Bằng cách này, một đồ thị có nhiều đỉnh vẫn đặt vừa vào ít phần. Số $h$ thậm chí có thể tăng tỉ lệ với kích thước của các phần, trong khi $d$, $\varepsilon$ và $\Delta$ cố định.

## Đếm các bản sao

Bổ đề nhúng cho một bản sao. Định lý tiếp theo cho số bản sao, cả từ phía trên và từ phía dưới.

::: theorem thm:rmvl-counting (Bổ đề đếm)
Cho $H$ là một đồ thị có các đỉnh $1, \dots, h$, cho $\varepsilon > 0$, và cho $V_1, \dots, V_h$ là các tập đỉnh khác rỗng của một đồ thị $G$, không nhất thiết khác nhau. Giả sử với mỗi cạnh $ij$ của $H$, cặp $(V_i, V_j)$ là $\varepsilon$-chính quy với mật độ $d_{ij}$. Gọi $N$ là số các bộ gồm $h$ đỉnh $(x_1, \dots, x_h) \in V_1 \times \dots \times V_h$ sao cho $x_i x_j$ là một cạnh của $G$ với mỗi cạnh $ij$ của $H$. Khi đó
$$ \Bigl\lvert N - \prod_{ij \in E(H)} d_{ij} \cdot \prod_{i=1}^{h} \lvert V_i \rvert \Bigr\rvert \le \varepsilon \, e(H) \prod_{i=1}^{h} \lvert V_i \rvert . $$
:::

Đây là **bổ đề đếm**. Ở đây các đỉnh $x_i$ không cần phải khác nhau. Kế hoạch của chứng minh: ta thay lần lượt các cạnh của $H$ bằng mật độ của chúng. Mỗi lần thay làm số đếm thay đổi không quá $\varepsilon \prod \lvert V_i \rvert$.

::: proof
*Một cặp.* Cho $(A, B)$ là một cặp $\varepsilon$-chính quy với mật độ $d$. Khi đó với mọi $X \subseteq A$ và $Y \subseteq B$, ta có
$$ \bigl\lvert e(X, Y) - d \lvert X \rvert \lvert Y \rvert \bigr\rvert \le \varepsilon \lvert A \rvert \lvert B \rvert . $$ {#eq:rmvl-one-pair}
Nếu $\lvert X \rvert \ge \varepsilon \lvert A \rvert$ và $\lvert Y \rvert \ge \varepsilon \lvert B \rvert$ thì vế trái không quá $\varepsilon \lvert X \rvert \lvert Y \rvert$ theo tính chính quy. Nếu một trong hai tập nhỏ hơn mức đó thì $\lvert X \rvert \lvert Y \rvert \le \varepsilon \lvert A \rvert \lvert B \rvert$. Cả $e(X, Y)$ và $d \lvert X \rvert \lvert Y \rvert$ đều nằm giữa 0 và $\lvert X \rvert \lvert Y \rvert$, nên hiệu của chúng không quá $\varepsilon \lvert A \rvert \lvert B \rvert$.

*Một lần thay.* Viết $E(x, y) = 1$ nếu $xy$ là một cạnh của $G$, và $E(x, y) = 0$ nếu không. Gọi $e_1, \dots, e_m$ là các cạnh của $H$, và với một cạnh $e_s = ij$, viết $E_s(x) = E(x_i, x_j)$ và $d_s = d_{ij}$. Với $0 \le s \le m$, đặt
$$ N_s = \sum_{x \in V_1 \times \dots \times V_h} d_1 \cdots d_s \cdot E_{s+1}(x) \cdots E_m(x) . $$
Khi đó $N_0 = N$, và $N_m = \prod d_{ij} \prod \lvert V_i \rvert$. Ta so sánh $N_{s-1}$ với $N_s$. Cho $e_s = ij$. Ta có
$$ N_{s-1} - N_s = \sum_x d_1 \cdots d_{s-1} \, \bigl( E(x_i, x_j) - d_{ij} \bigr) \, E_{s+1}(x) \cdots E_m(x) . $$
Cố định mọi tọa độ của $x$ trừ $x_i$ và $x_j$. Không có cạnh nào trong các cạnh $e_{s+1}, \dots, e_m$ chứa cả $i$ và $j$. Vậy tích $E_{s+1} \cdots E_m$ là tích của một nhân tử cho $x_i$, một nhân tử cho $x_j$ và một hằng số, mỗi nhân tử và hằng số này bằng 0 hoặc 1. Hai nhân tử bằng 1 trên các tập $X \subseteq V_i$ và $Y \subseteq V_j$. Do đó tổng theo $x_i$ và $x_j$ là $e(X, Y) - d_{ij} \lvert X \rvert \lvert Y \rvert$, nhân với một số nằm giữa 0 và 1. Theo @eq:rmvl-one-pair, giá trị tuyệt đối của nó không quá $\varepsilon \lvert V_i \rvert \lvert V_j \rvert$. Lấy tổng theo các tọa độ còn lại, ta được $\lvert N_{s-1} - N_s \rvert \le \varepsilon \prod \lvert V_i \rvert$.

Lấy tổng theo $s = 1, \dots, m$, ta chứng minh được định lý.
:::

::: example ex:rmvl-cycle-count (Chu trình 4 đỉnh trong một cặp)
Cho $(A, B)$ là một cặp $\varepsilon$-chính quy với mật độ $d$. Lấy $H = C_4$ với $V_1 = V_3 = A$ và $V_2 = V_4 = B$. Xét các bộ $(x_1, x_2, x_3, x_4)$ đi vòng quanh một chu trình 4 đỉnh, trong đó $x_1 = x_3$ hoặc $x_2 = x_4$ cũng được phép. Số các bộ này nằm giữa $(d^4 - 4 \varepsilon) \lvert A \rvert^2 \lvert B \rvert^2$ và $(d^4 + 4 \varepsilon) \lvert A \rvert^2 \lvert B \rvert^2$. Với $d = \frac{1}{2}$ và $\varepsilon = \frac{1}{100}$, tỉ lệ của chúng trong tất cả các bộ bốn nằm giữa $0.0225$ và $0.1025$.
:::

::: pitfall pit:rmvl-epsilon-small (Số $\varepsilon$ phải nhỏ so với tích)
Cận dưới của @thm:rmvl-counting chỉ dương khi $\varepsilon \, e(H)$ nhỏ hơn tích của các mật độ. Với ba mật độ $\frac{2}{5}$ và $\varepsilon = \frac{1}{20}$, cận này là $0.064 - 0.15 < 0$, trong khi @lem:rmvl-triangle-counting vẫn cho $0.038$. Bổ đề đó nhân các sai số, còn định lý này cộng chúng. Vì vậy ta chọn $\varepsilon$ sau khi đã có $d$ và $H$.
:::

## Bổ đề xóa bỏ

::: theorem thm:rmvl-graph-removal (Bổ đề xóa bỏ đồ thị)
Cho $H$ là một đồ thị có $h$ đỉnh và ít nhất một cạnh. Với mỗi $\varepsilon > 0$, có một số $\delta > 0$ chỉ phụ thuộc vào $H$ và $\varepsilon$ với tính chất sau. Với mọi $n \ge 1$, mỗi đồ thị có $n$ đỉnh và không quá $\delta n^h$ bản sao của $H$ đều có thể trở thành đồ thị không chứa $H$ sau khi xóa không quá $\varepsilon n^2$ cạnh.
:::

Đây là **bổ đề xóa bỏ đồ thị**. Với tam giác, đó là @thm:rmvl-triangle-removal. Chứng minh có cùng kế hoạch. Có một điểm mới: hai đỉnh của một bản sao của $H$ có thể nằm trong cùng một phần. Vì vậy ta dùng bổ đề đếm với các tập $V_i$ có thể bằng nhau, và trừ đi các bộ trong đó một đỉnh được dùng hai lần.

::: proof
Ta có thể giả sử $\varepsilon \le 1$. Đặt $m = e(H) \ge 1$ và
$$ \eta = \frac{\varepsilon^m}{2m} \le \frac{\varepsilon}{2} . $$
Gọi $M$ là số mà @lem:rmvl-cleaning cho với $\eta$. Ta đặt
$$ \kappa = \frac{\varepsilon^m}{2 (2M)^h} , \qquad n_1 = \max\left( M, \left\lceil \frac{h^2}{\kappa} \right\rceil \right) , \qquad \delta = \min\left( \frac{\kappa}{4 \, h!}, \frac{1}{2 \, n_1^h} \right) . $$
Cho $G$ là một đồ thị có $n$ đỉnh và không quá $\delta n^h$ bản sao của $H$. Nếu $n < n_1$ thì $\delta n^h < 1$, nên $G$ không chứa $H$.

Cho $n \ge n_1$. Lấy phân hoạch và đồ thị $G'$ của @lem:rmvl-cleaning với $\eta$ và $\rho = \varepsilon$. Có không quá $(\eta + \frac{\varepsilon}{2}) n^2 \le \varepsilon n^2$ cạnh bị xóa. Giả sử $G'$ có một bản sao của $H$ với các đỉnh $y_1, \dots, y_h$, và gọi $U_i$ là phần chứa $y_i$. Với mỗi cạnh $ij$ của $H$, cặp $(U_i, U_j)$ là $\eta$-chính quy trong $G$ với mật độ ít nhất $\varepsilon$. Theo @thm:rmvl-counting, số các bộ trong $U_1 \times \dots \times U_h$ có đủ mọi cạnh của $H$ ít nhất là
$$ (\varepsilon^m - m \eta) \prod_{i=1}^{h} \lvert U_i \rvert \ge \frac{\varepsilon^m}{2} \left( \frac{n}{2M} \right)^h = \kappa n^h . $$
Có không quá $\binom{h}{2} n^{h-1}$ bộ dùng một đỉnh hai lần. Với $n \ge \frac{h^2}{\kappa}$, số này không quá $\frac{\kappa}{2} n^h$. Vậy có ít nhất $\frac{\kappa}{2} n^h$ bộ gồm các đỉnh khác nhau, và mỗi bộ này cho một bản sao của $H$ trong $G$. Một bản sao có $h$ đỉnh, nên nó đến từ không quá $h!$ bộ. Do đó $G$ có ít nhất $\frac{\kappa}{2 h!} n^h > \delta n^h$ bản sao của $H$, một mâu thuẫn. Vậy $G'$ không chứa $H$.
:::

Nếu $H$ là đồ thị hai phía thì định lý dễ. Theo tính siêu bão hòa (@thm:esst-supersaturation), một đồ thị có ít bản sao của $H$ thì có không quá $\varepsilon n^2$ cạnh, và ta xóa tất cả các cạnh đó. Sức mạnh của định lý thể hiện với các đồ thị có sắc số lớn hơn.

::: pitfall pit:rmvl-deletion (Xóa cạnh không tạo ra bản sao)
Một đồ thị con của một đồ thị không chứa $H$ cũng không chứa $H$. Vì vậy trong chứng minh, ta không bao giờ tạo ra bản sao mới khi xóa một cạnh. Điều này sai với các bản sao cảm sinh: nếu xóa một cạnh của một đồ thị đầy đủ, ta được một đường đi cảm sinh 3 đỉnh. Bổ đề xóa bỏ cho các đồ thị con cảm sinh trong @sec:rmvl-testing cần một chứng minh khó hơn.
:::

::: check chk:rmvl-graph-removal
1. Trong @lem:rmvl-embedding, cho $H = K_3$ và $d = \frac{1}{2}$. Số $\varepsilon = \frac{1}{20}$ có đủ nhỏ không? Còn $\varepsilon = \frac{1}{10}$ thì sao?
2. Áp dụng @thm:rmvl-counting cho một đồ thị $H$ có một cạnh. Nó cho biết điều gì, và cận tốt nhất là gì?
3. Có bao nhiêu bộ gồm các đỉnh khác nhau cho cùng một bản sao của $C_4$?
:::
