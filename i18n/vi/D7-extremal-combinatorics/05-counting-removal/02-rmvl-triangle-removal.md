---
title: "Ít tam giác, xóa ít cạnh"
source: content/D7-extremal-combinatorics/05-counting-removal/02-rmvl-triangle-removal.md
source_hash: "e333b04f"
translator: agent
reviewed_by: ""
---

Trong một đồ thị ngẫu nhiên có mật độ $p$, có khoảng $p^3 \lvert X \rvert \lvert Y \rvert \lvert Z \rvert$ tam giác có các đỉnh nằm trong ba tập cho trước $X$, $Y$, $Z$. Các cặp chính quy cũng có dáng điệu như vậy. Đây là *bổ đề đếm* đầu tiên, cho các tam giác.

## Tam giác trong các cặp chính quy

::: lemma lem:rmvl-triangle-counting (Đếm tam giác)
Cho $\varepsilon > 0$, và cho $X$, $Y$, $Z$ là các tập đỉnh khác rỗng của một đồ thị. Giả sử các cặp $(X, Y)$, $(X, Z)$ và $(Y, Z)$ là $\varepsilon$-chính quy với các mật độ $d_{XY}$, $d_{XZ}$, $d_{YZ}$, tất cả đều ít nhất $2\varepsilon$. Khi đó có ít nhất
$$ (1 - 2\varepsilon) (d_{XY} - \varepsilon) (d_{XZ} - \varepsilon) (d_{YZ} - \varepsilon) \, \lvert X \rvert \, \lvert Y \rvert \, \lvert Z \rvert $$
bộ ba $(x, y, z) \in X \times Y \times Z$ tạo thành một tam giác.
:::

Kế hoạch: hầu hết các đỉnh $x$ có nhiều đỉnh kề trong $Y$ và nhiều đỉnh kề trong $Z$. Hai tập đỉnh kề này là hai phần lớn của cặp chính quy $(Y, Z)$, nên có nhiều cạnh giữa chúng. Mỗi cạnh như vậy cho một tam giác với $x$. @fig:rmvl-counting cho thấy bước này với một đỉnh.

::: figure fig:rmvl-counting {fig=d7-rmvl-counting width=0.8}
Đếm các tam giác tại một đỉnh $x$ của $X$. Các phần tô bóng của $Y$ và $Z$ là các đỉnh kề của $x$. Chúng có ít nhất $(d_{XY} - \varepsilon) \lvert Y \rvert$ và $(d_{XZ} - \varepsilon) \lvert Z \rvert$ đỉnh với mọi $x$ nằm ngoài phần gạch chéo của $X$, và phần gạch chéo này có không quá $2 \varepsilon \lvert X \rvert$ đỉnh. Dải giữa hai phần tô bóng có mật độ ít nhất $d_{YZ} - \varepsilon$, và mỗi cạnh của nó khép kín một tam giác với $x$.
:::

::: proof
Các mật độ không quá 1, nên $2\varepsilon \le 1$. Ta áp dụng @lem:szrl-degrees cho cặp $(X, Y)$, và xét các đỉnh kề trong cả tập $Y$. Theo bổ đề đó, có ít hơn $\varepsilon \lvert X \rvert$ đỉnh $x \in X$ có ít hơn $(d_{XY} - \varepsilon) \lvert Y \rvert$ đỉnh kề trong $Y$. Điều tương tự đúng với $Z$. Vậy có ít nhất $(1 - 2\varepsilon) \lvert X \rvert$ đỉnh $x$ thỏa mãn
$$ \lvert N(x) \cap Y \rvert \ge (d_{XY} - \varepsilon) \lvert Y \rvert \quad \text{và} \quad \lvert N(x) \cap Z \rvert \ge (d_{XZ} - \varepsilon) \lvert Z \rvert . $$
Cho $x$ là một đỉnh như vậy. Hai tập trên có ít nhất $\varepsilon \lvert Y \rvert$ và $\varepsilon \lvert Z \rvert$ đỉnh, vì các mật độ ít nhất là $2 \varepsilon$. Cặp $(Y, Z)$ là $\varepsilon$-chính quy, nên mật độ giữa hai tập này ít nhất là $d_{YZ} - \varepsilon$. Vậy có ít nhất $(d_{YZ} - \varepsilon) \cdot (d_{XY} - \varepsilon) \lvert Y \rvert \cdot (d_{XZ} - \varepsilon) \lvert Z \rvert$ tam giác chứa $x$ này. Lấy tổng trên mọi $x$ như vậy, ta được khẳng định.
:::

Với ba mật độ $\frac{2}{5}$ và $\varepsilon = \frac{1}{20}$, bổ đề cho tỉ lệ ít nhất $0.9 \cdot 0.35^3 \ge 0.038$ trong tất cả các bộ ba. Một đồ thị ngẫu nhiên có tỉ lệ khoảng $0.4^3 = 0.064$. Với mật độ cố định, cận này dần đến con số của đồ thị ngẫu nhiên khi $\varepsilon$ dần đến 0.

::: pitfall pit:rmvl-density-only (Chỉ có mật độ là chưa đủ)
Chia mỗi tập $X$, $Y$, $Z$ thành hai nửa, với các chỉ số 1 và 2. Nối mọi đỉnh của $X_1$ với $Y_1$ và $Z_2$, mọi đỉnh của $X_2$ với $Y_2$ và $Z_1$, mọi đỉnh của $Y_1$ với $Z_1$ và mọi đỉnh của $Y_2$ với $Z_2$. Ba mật độ đều là $\frac{1}{2}$, nhưng không có tam giác nào: một đỉnh của $X_1$ có các đỉnh kề trong $Y_1$ và $Z_2$, và giữa hai tập này không có cạnh. Ở đây không có cặp nào $\frac{1}{3}$-chính quy.
:::

## Làm sạch một đồ thị

Bổ đề chính quy cho một phân hoạch trong đó hầu hết các cặp là chính quy. Ta xóa mọi cạnh không nằm trong một cặp chính quy có mật độ tốt. Khi đó mỗi cạnh còn lại nằm ở một nơi mà bổ đề đếm dùng được. Bổ đề tiếp theo trình bày riêng bước này, vì ta cần nó nhiều lần.

::: lemma lem:rmvl-cleaning (Làm sạch)
Cho $0 < \varepsilon \le 1$ và $0 < \rho \le 1$. Có một số nguyên $M$ chỉ phụ thuộc vào $\varepsilon$ với tính chất sau. Cho $G$ là một đồ thị có $n \ge M$ đỉnh. Khi đó có một phân hoạch $\{V_1, \dots, V_k\}$ của tập đỉnh của nó với $k \le M$ và một đồ thị $G'$ trên cùng các đỉnh ấy sao cho

1. ta có $\lvert V_i \rvert \ge \frac{n}{2M}$ với mỗi $i$;
2. đồ thị $G'$ có được từ $G$ bằng cách xóa không quá $\left( \varepsilon + \frac{\rho}{2} \right) n^2$ cạnh;
3. nếu $xy$ là một cạnh của $G'$ với $x \in V_i$ và $y \in V_j$ thì $i \ne j$, và trong $G$ cặp $(V_i, V_j)$ là $\varepsilon$-chính quy với $d(V_i, V_j) \ge \rho$.
:::

::: proof
Đặt $m_0 = \left\lceil \frac{2}{\varepsilon} \right\rceil$, và gọi $M$ là số mà @cor:szrl-equitable-weights cho với $\varepsilon$ và $m_0$. Ta có thể giả sử $M \ge m_0$. Với $n \ge M$, hệ quả này cho một phân hoạch $\varepsilon$-chính quy có $k \le M$ phần, và ta có
$$ \frac{n}{2M} \le \lvert V_i \rvert \le \frac{2n}{m_0} \le \varepsilon n $$
với mỗi phần. Cho $G'$ có các cạnh là những cạnh của $G$ nằm giữa hai phần kề nhau trong đồ thị rút gọn với các tham số $\varepsilon$ và $\rho$. Đó là điều kiện 3. Theo @prop:szrl-cleaning với $\beta = \varepsilon$ và $\delta = \rho$, có không quá $\frac{2 \varepsilon + \rho}{2} n^2$ cạnh của $G$ không có trong $G'$.
:::

@fig:rmvl-cleaning cho thấy ba loại cạnh bị xóa.

::: figure fig:rmvl-cleaning {fig=d7-rmvl-cleaning width=1}
Làm sạch một đồ thị có một phân hoạch thành năm phần. (a) Các dải giữa các phần là các cạnh của đồ thị. Các dải xám là các cặp chính quy có mật độ tốt, các dải nét đứt là các cặp không chính quy. Các đường mảnh là các cặp chính quy có mật độ nhỏ hơn $\rho$. Các vòng nhỏ là các cạnh nằm bên trong các phần. (b) Những gì còn lại sau khi xóa ba loại cuối. Một tam giác của đồ thị mới nằm trên một tam giác gồm các dải.
:::

## Bổ đề xóa bỏ

::: theorem thm:rmvl-triangle-removal (Bổ đề xóa bỏ tam giác, Ruzsa và Szemerédi)
Với mỗi $\varepsilon > 0$, có một số $\delta > 0$ chỉ phụ thuộc vào $\varepsilon$ với tính chất sau. Với mọi $n \ge 1$, mỗi đồ thị có $n$ đỉnh và không quá $\delta n^3$ tam giác đều có thể trở thành đồ thị không có tam giác sau khi xóa không quá $\varepsilon n^2$ cạnh.
:::

Đây là **bổ đề xóa bỏ tam giác**. Kế hoạch của chứng minh: ta làm sạch đồ thị. Nếu một tam giác còn sót lại thì ba đỉnh của nó nằm trong ba phần mà các cặp của chúng đều chính quy và dày. Khi đó bổ đề đếm cho không chỉ một tam giác mà $\delta n^3$ tam giác.

::: proof
Một đồ thị có ít hơn $\frac{n^2}{2}$ cạnh, nên ta có thể giả sử $\varepsilon \le \frac{1}{2}$. Đặt $\eta = \frac{\varepsilon}{2} \le \frac{1}{4}$, gọi $M$ là số mà @lem:rmvl-cleaning cho với $\eta$, và đặt $\delta = \frac{\eta^3}{20 M^3}$. Số này chỉ phụ thuộc vào $\varepsilon$. Cho $G$ là một đồ thị có $n$ đỉnh và không quá $\delta n^3$ tam giác.

Nếu $n < M$ thì $\delta n^3 < 1$, nên $G$ không có tam giác, và ta không phải xóa gì.

Cho $n \ge M$. Lấy phân hoạch và đồ thị $G'$ của @lem:rmvl-cleaning với $\eta$ và $\rho = 2\eta$. Có không quá $2 \eta n^2 = \varepsilon n^2$ cạnh bị xóa. Giả sử $G'$ có một tam giác $xyz$, với $x \in V_i$, $y \in V_j$ và $z \in V_l$. Theo điều kiện 3, các chỉ số $i, j, l$ khác nhau, và trong $G$ ba cặp phần là $\eta$-chính quy với mật độ ít nhất $2 \eta$. Theo @lem:rmvl-triangle-counting, đồ thị $G$ có ít nhất
$$ (1 - 2\eta) \, \eta^3 \, \lvert V_i \rvert \, \lvert V_j \rvert \, \lvert V_l \rvert \ge \frac{\eta^3}{2} \left( \frac{n}{2M} \right)^3 = \frac{\eta^3}{16 M^3} \, n^3 > \delta n^3 $$
tam giác. Đây là một mâu thuẫn, nên $G'$ không có tam giác.
:::

Chiều ngược lại thì dễ: một cạnh nằm trong ít hơn $n$ tam giác. Vậy một đồ thị trở thành không có tam giác sau khi xóa $\varepsilon n^2$ cạnh thì có không quá $\varepsilon n^3$ tam giác.

::: example ex:rmvl-few (“Ít” nghĩa là gì)
Một đồ thị có $n = 10^6$ đỉnh thì có ít hơn $5 \cdot 10^{11}$ cạnh, và có thể có hơn $10^{17}$ tam giác. Giả sử nó có $10^{12}$ tam giác. Con số này chỉ chiếm tỉ lệ $10^{-6}$ của $n^3$, nhưng số tam giác vẫn lớn hơn số cạnh. Vì vậy việc xóa một cạnh trong mỗi tam giác không thể giải thích được định lý. Một cạnh bị xóa phải phá hủy nhiều tam giác, và phân hoạch cho thấy những cạnh nào làm được điều này.
:::

Số $M$ đến từ bổ đề chính quy, nên $\frac{1}{\delta}$ không quá một tháp các số 2 có chiều cao là một lũy thừa của $\frac{1}{\varepsilon}$. (Chứng minh của @thm:szrl-equitable cho một cận như vậy, giống như trong @prop:szrl-tower.) J. Fox tìm ra một chứng minh không dùng bổ đề chính quy, trong đó chiều cao là $O\left( \log \frac{1}{\varepsilon} \right)$. @exr:rmvl-fox chứng minh điều này cho tam giác. Mặt khác, $\delta$ không thể là một lũy thừa cố định của $\varepsilon$ (@ex:rmvl-power).

::: check chk:rmvl-triangle-removal
1. Chứng minh của @lem:rmvl-triangle-counting dùng tính chính quy của $(Y, Z)$ ở đâu? Nó dùng điều kiện các mật độ ít nhất là $2 \varepsilon$ ở đâu?
2. Loại nào trong ba loại cạnh bị xóa có thể tự nó chứa một tam giác?
3. Cho $G$ là một đồ thị có $n$ đỉnh và $5n$ tam giác. Hãy chỉ ra mà không dùng định lý rằng chỉ cần xóa ít cạnh.
:::
