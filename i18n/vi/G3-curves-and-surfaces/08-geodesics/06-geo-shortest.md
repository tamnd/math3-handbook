---
title: Đường trắc địa và đường cong ngắn nhất
source: content/G3-curves-and-surfaces/08-geodesics/06-geo-shortest.md
source_hash: "f26c9cfc"
translator: agent
reviewed_by: ""
---

Một đoạn thẳng là đường cong ngắn nhất giữa hai đầu mút của nó. Trên một mặt các đường trắc địa đảm nhận vai trò này, nhưng chỉ ở mức địa phương: cung dài của một đường tròn lớn là một đường trắc địa nhưng không là đường cong ngắn nhất. Trong mục này ta chứng minh hai nửa của khẳng định. Một đường trắc địa xuyên tâm trong một lân cận chuẩn tắc ngắn hơn mọi đường cong khác có cùng hai đầu mút, và một đường cong ngắn nhất, đi với tốc độ không đổi, là một đường trắc địa.

Ta cho phép các đường cong có điểm gãy. Một đường cong $\boldsymbol{\alpha} \colon [a, b] \to S$ là trơn từng khúc nếu nó liên tục và có các điểm $a = t_0 < t_1 < \dots < t_k = b$ sao cho $\boldsymbol{\alpha}$ trơn trên mỗi $[t_{i-1}, t_i]$. Độ dài của nó là tổng độ dài các khúc, như trong @def:ffm-length.

## Khoảng cách trên một mặt

::: definition def:geo-distance (Khoảng cách nội tại)
Cho $S$ là một mặt liên thông. **Khoảng cách nội tại** $d(\mathbf{p}, \mathbf{q})$ giữa hai điểm của $S$ là cận dưới đúng của độ dài các đường cong trơn từng khúc trên $S$ từ $\mathbf{p}$ đến $\mathbf{q}$.
:::

::: lean def:geo-distance
:::

Mỗi đường cong trên $S$ là một đường cong trong không gian, nên $d(\mathbf{p}, \mathbf{q}) \ge \lVert \mathbf{p} - \mathbf{q} \rVert$. Khoảng cách chỉ phụ thuộc vào dạng cơ bản thứ nhất, nên một phép đẳng cự địa phương không làm nó tăng và một phép đẳng cự giữ nguyên nó. Cận dưới đúng không nhất thiết đạt được. Trên mặt phẳng bỏ đi gốc tọa độ, các điểm $(-1, 0)$ và $(1, 0)$ có khoảng cách $2$, và mọi đường cong giữa chúng trên mặt này đều dài hơn $2$.

::: theorem thm:geo-locally-shortest (Đường trắc địa xuyên tâm là đường cong ngắn nhất)
Cho $V$ là một lân cận chuẩn tắc của $\mathbf{p}$ bán kính $\varepsilon$, và cho $\mathbf{q} = \exp_{\mathbf{p}}(\mathbf{w})$ với $0 < \lVert \mathbf{w} \rVert = r < \varepsilon$. Đường trắc địa xuyên tâm $\boldsymbol{\gamma}(t) = \exp_{\mathbf{p}}(t\mathbf{w}/r)$, $0 \le t \le r$, từ $\mathbf{p}$ đến $\mathbf{q}$ có độ dài $r$. Mọi đường cong trơn từng khúc trên $S$ từ $\mathbf{p}$ đến $\mathbf{q}$ có độ dài ít nhất là $r$. Nếu độ dài bằng $r$, đường cong chạy dọc theo $\boldsymbol{\gamma}$ và tham số của nó là một hàm đơn điệu của tham số của $\boldsymbol{\gamma}$. Đặc biệt $d(\mathbf{p}, \mathbf{q}) = r$.
:::

::: proof
Trên $V$ đặt $\rho(\mathbf{y}) = \lVert \exp_{\mathbf{p}}^{-1}(\mathbf{y}) \rVert$. Hàm này liên tục trên $V$ và trơn trên $V \setminus \{\mathbf{p}\}$, nơi nó là tọa độ $\rho$ của mỗi bản đồ tọa độ cực trắc địa. Cho $\boldsymbol{\alpha} \colon [a, b] \to S$ trơn từng khúc với $\boldsymbol{\alpha}(a) = \mathbf{p}$ và $\boldsymbol{\alpha}(b) = \mathbf{q}$.

Trước hết cho $\boldsymbol{\alpha}$ nằm trong $V$. Cho $a_0$ là thời điểm cuối cùng mà $\boldsymbol{\alpha}(a_0) = \mathbf{p}$. Trên $(a_0, b]$ điểm $\boldsymbol{\alpha}(t)$ nằm trong ảnh của một bản đồ tọa độ cực, và trên mỗi khúc $\boldsymbol{\alpha}' = \rho'\,\mathbf{x}_\rho + \theta'\,\mathbf{x}_\theta$, với $\rho' = (\rho \circ \boldsymbol{\alpha})'$. Theo @thm:geo-gauss-lemma các vectơ $\mathbf{x}_\rho$ và $\mathbf{x}_\theta$ trực giao và $\lVert \mathbf{x}_\rho \rVert = 1$, nên
$$ \lVert \boldsymbol{\alpha}' \rVert = \sqrt{\rho'^2 + G\,\theta'^2} \ge \lvert \rho' \rvert \ge \rho' . $$ {#eq:geo-radial-bound}
Với $a_0 < c < b$ độ dài của $\boldsymbol{\alpha}$ trên $[c, b]$ ít nhất là $\int_c^b \rho'\,dt = r - \rho(\boldsymbol{\alpha}(c))$. Khi $c \to a_0$, $\rho(\boldsymbol{\alpha}(c)) \to 0$, nên độ dài của $\boldsymbol{\alpha}$ ít nhất là $r$.

Nếu độ dài bằng $r$, thì mọi bất đẳng thức đều là đẳng thức. Đường cong có độ dài $0$ trên $[a, a_0]$, nên nó đứng yên tại $\mathbf{p}$ ở đó. Trên $(a_0, b]$, $\theta' = 0$ vì $G > 0$, và $\rho' \ge 0$. Vậy $\theta$ là hằng số, và đường cong chạy ra dọc theo một đường trắc địa xuyên tâm với $\rho$ tăng, và đường này phải là đường kết thúc tại $\mathbf{q}$.

Bây giờ cho $\boldsymbol{\alpha}$ ra khỏi $V$, và cho $r < r' < \varepsilon$. Tập $\exp_{\mathbf{p}}(\overline{B}_{r'}(\mathbf{0}))$ là compact, nên nó đóng trong $S$, và nó chứa tập mở $\exp_{\mathbf{p}}(B_{r'}(\mathbf{0}))$. Cho $t_1$ là thời điểm đầu tiên mà $\boldsymbol{\alpha}(t_1) \notin \exp_{\mathbf{p}}(B_{r'}(\mathbf{0}))$. Khi đó $\boldsymbol{\alpha}(t_1)$ nằm trên đường tròn trắc địa bán kính $r'$, và theo trường hợp đầu phần của $\boldsymbol{\alpha}$ trên $[a, t_1]$ có độ dài ít nhất là $r' > r$.
:::

Vậy một đường trắc địa là đường cong ngắn nhất giữa hai điểm bất kỳ của nó đủ gần nhau. Trên mặt cầu mỗi $\varepsilon \le \pi$ cho một lân cận chuẩn tắc, nên cung ngắn của một đường tròn lớn giữa hai điểm cách nhau $r < \pi$ là đường cong ngắn nhất duy nhất giữa chúng, sai khác tham số. @exr:geo-sphere-shortest chứng minh điều này theo cách khác.

## Biến phân bậc nhất

Để chứng minh chiều ngược lại ta biến dạng một đường cong và tính xem độ dài của nó thay đổi thế nào. Cho $\boldsymbol{\alpha} \colon [a, b] \to S$ trơn từng khúc, trơn trên mỗi $[t_{i-1}, t_i]$, với $\boldsymbol{\alpha}(a) = \mathbf{p}$ và $\boldsymbol{\alpha}(b) = \mathbf{q}$. Một biến phân của $\boldsymbol{\alpha}$ với hai đầu cố định là một ánh xạ liên tục $\mathbf{H} \colon [a, b] \times (-\delta, \delta) \to S$ trơn trên mỗi $[t_{i-1}, t_i] \times (-\delta, \delta)$, với $\mathbf{H}(t, 0) = \boldsymbol{\alpha}(t)$, $\mathbf{H}(a, s) = \mathbf{p}$ và $\mathbf{H}(b, s) = \mathbf{q}$. Trường biến phân của nó là $\mathbf{W}(t) = \mathbf{H}_s(t, 0)$, một trường tiếp xúc trơn từng khúc dọc theo $\boldsymbol{\alpha}$ với $\mathbf{W}(a) = \mathbf{W}(b) = \mathbf{0}$. Cho $L(s)$ là độ dài của đường cong $t \mapsto \mathbf{H}(t, s)$. Tại một điểm gãy $t_i$ ta viết $\Delta\boldsymbol{\alpha}'(t_i) = \boldsymbol{\alpha}'(t_i^+) - \boldsymbol{\alpha}'(t_i^-)$ cho bước nhảy của vận tốc.

::: definition def:geo-energy (Năng lượng của đường cong)
**Năng lượng** của một đường cong trơn từng khúc $\boldsymbol{\alpha} \colon [a, b] \to S$ là
$$ \mathcal{E}(\boldsymbol{\alpha}) = \frac12 \int_a^b \lVert \boldsymbol{\alpha}'(t) \rVert^2\,dt . $$ {#eq:geo-energy}
:::

::: lean def:geo-energy
:::

Theo bất đẳng thức Cauchy và Schwarz, $L(\boldsymbol{\alpha})^2 \le 2(b - a)\,\mathcal{E}(\boldsymbol{\alpha})$, với dấu bằng khi và chỉ khi tốc độ không đổi (@exr:geo-energy-length). Năng lượng, khác với độ dài, phụ thuộc vào tham số, và nó có lợi thế là hàm dưới dấu tích phân không có căn. Ta dùng nó trong các bài tập. Ở đây ta tính biến phân bậc nhất của chính độ dài.

::: theorem thm:geo-first-variation (Biến phân bậc nhất của độ dài)
Cho $\boldsymbol{\alpha}$ có tốc độ không đổi $c > 0$ trên mỗi khúc, và cho $\mathbf{H}$ là một biến phân với hai đầu cố định và trường biến phân $\mathbf{W}$. Khi đó $L$ khả vi tại $0$, và
$$ L'(0) = -\frac{1}{c} \Big( \int_a^b \Big\langle \frac{D\boldsymbol{\alpha}'}{dt}, \mathbf{W} \Big\rangle\,dt + \sum_{i=1}^{k-1} \big\langle \mathbf{W}(t_i), \Delta\boldsymbol{\alpha}'(t_i) \big\rangle \Big) . $$ {#eq:geo-first-variation}
Công thức này là **biến phân bậc nhất của độ dài**.
:::

::: proof
Trên mỗi hình chữ nhật $[t_{i-1}, t_i] \times (-\delta, \delta)$ ánh xạ $\mathbf{H}$ trơn và $\lVert \mathbf{H}_t(t, 0) \rVert = c > 0$. Do tính compact, $\mathbf{H}_t \ne \mathbf{0}$ với $\lvert s \rvert$ nhỏ, nên $\lVert \mathbf{H}_t \rVert$ trơn ở đó, và ta có thể đạo hàm dưới dấu tích phân. Vì $\mathbf{H}_{ts} = \mathbf{H}_{st}$ và $\mathbf{H}_t$ tiếp xúc,
$$ \frac{\partial}{\partial s} \lVert \mathbf{H}_t \rVert = \frac{\langle \mathbf{H}_{st}, \mathbf{H}_t \rangle}{\lVert \mathbf{H}_t \rVert} = \frac{1}{\lVert \mathbf{H}_t \rVert} \Big\langle \frac{D\mathbf{H}_s}{\partial t}, \mathbf{H}_t \Big\rangle , $$
trong đó $D/\partial t$ là đạo hàm hiệp biến dọc theo các đường cong $s = \text{const}$. Tại $s = 0$ đại lượng này là $\frac1c \langle D\mathbf{W}/dt, \boldsymbol{\alpha}' \rangle$, và theo @eq:geo-covariant-rules
$$ \Big\langle \frac{D\mathbf{W}}{dt}, \boldsymbol{\alpha}' \Big\rangle = \frac{d}{dt} \langle \mathbf{W}, \boldsymbol{\alpha}' \rangle - \Big\langle \mathbf{W}, \frac{D\boldsymbol{\alpha}'}{dt} \Big\rangle . $$
Tích phân trên mỗi khúc rồi cộng lại. Số hạng thứ nhất cho $\sum_{i=1}^{k} \big( \langle \mathbf{W}(t_i), \boldsymbol{\alpha}'(t_i^-) \rangle - \langle \mathbf{W}(t_{i-1}), \boldsymbol{\alpha}'(t_{i-1}^+) \rangle \big)$. Vì $\mathbf{W}(t_0) = \mathbf{W}(t_k) = \mathbf{0}$, tổng này là $-\sum_{i=1}^{k-1} \langle \mathbf{W}(t_i), \Delta\boldsymbol{\alpha}'(t_i) \rangle$.
:::

Mỗi trường tiếp xúc là trường biến phân của một biến phân. Cho $\mathbf{W}$ là một trường tiếp xúc trơn từng khúc dọc theo $\boldsymbol{\alpha}$ với $\mathbf{W}(a) = \mathbf{W}(b) = \mathbf{0}$, và đặt
$$ \mathbf{H}(t, s) = \exp_{\boldsymbol{\alpha}(t)}\big(s\,\mathbf{W}(t)\big) . $$ {#eq:geo-variation-exp}
Tập compact $\boldsymbol{\alpha}([a, b])$ được phủ bởi hữu hạn tập $V$ của phần 3 của @thm:geo-existence, nên có một $\delta > 0$ để $\mathbf{H}$ được xác định và trơn trên mỗi hình chữ nhật. Nó có $\mathbf{H}(t, 0) = \boldsymbol{\alpha}(t)$, hai đầu cố định, và $\mathbf{H}_s(t, 0) = \mathbf{W}(t)$ theo @thm:geo-exp-diffeo.

::: proposition prop:geo-shortest-is-geodesic (Đường cong ngắn nhất là đường trắc địa)
Cho $\boldsymbol{\alpha} \colon [a, b] \to S$ là một đường cong trơn từng khúc có tốc độ không đổi từ $\mathbf{p}$ đến $\mathbf{q}$, có độ dài bằng $d(\mathbf{p}, \mathbf{q})$. Khi đó $\boldsymbol{\alpha}$ trơn, và nó là một đường trắc địa.
:::

::: proof
Nếu $\mathbf{p} = \mathbf{q}$, thì $\boldsymbol{\alpha}$ có độ dài $0$ và là hằng. Nếu không, tốc độ $c$ dương. Với mỗi biến phân có hai đầu cố định, $L(s) \ge d(\mathbf{p}, \mathbf{q}) = L(0)$, nên $L$ đạt cực tiểu tại $0$ và $L'(0) = 0$.

Cho $f \colon [a, b] \to \mathbb{R}$ trơn, dương trên mỗi $(t_{i-1}, t_i)$ và bằng không tại mỗi $t_i$, chẳng hạn $f(t) = \prod_i (t - t_i)^2$. Lấy biến phân @eq:geo-variation-exp với $\mathbf{W} = f\,D\boldsymbol{\alpha}'/dt$. Trường của nó triệt tiêu tại mọi $t_i$, và @eq:geo-first-variation cho $\int_a^b f\,\lVert D\boldsymbol{\alpha}'/dt \rVert^2\,dt = 0$. Vậy $D\boldsymbol{\alpha}'/dt = \mathbf{0}$ trên mỗi khúc, và mỗi khúc là một đường trắc địa.

Bây giờ cố định một điểm gãy $t_j$. Cho $\mathbf{P}$ là trường song song dọc theo $\boldsymbol{\alpha}$ gần $t_j$ với $\mathbf{P}(t_j) = \Delta\boldsymbol{\alpha}'(t_j)$, và cho $g$ là một hàm trơn với $g(t_j) = 1$ triệt tiêu bên ngoài một khoảng nhỏ quanh $t_j$ không chứa $t_i$ nào khác. Với $\mathbf{W} = g\,\mathbf{P}$, tích phân trong @eq:geo-first-variation bằng $0$ theo bước đầu, và tổng là $\lVert \Delta\boldsymbol{\alpha}'(t_j) \rVert^2$. Vậy $\boldsymbol{\alpha}'$ không có bước nhảy tại $t_j$. Hai khúc tại $t_j$ là các đường trắc địa có cùng điểm và cùng vận tốc tại $t_j$, nên theo @thm:geo-existence chúng là các phần của một đường trắc địa.
:::

Điều kiện tốc độ không đổi không làm mất gì: một đường cong có độ dài ngắn nhất có thể được tham số hóa lại theo độ dài cung, và việc này không đổi độ dài của nó. Vậy mỗi đường cong ngắn nhất chạy dọc theo một đường trắc địa. Một đường cong ngắn nhất không nhất thiết tồn tại, như mặt phẳng bỏ đi một điểm đã cho thấy, và không nhất thiết duy nhất, như hai điểm xuyên tâm đối của mặt cầu cho thấy. Định lý Hopf và Rinow, trong G8, cho một điều kiện để tồn tại: nếu mọi đường trắc địa được xác định với mọi $t$, thì hai điểm bất kỳ được nối bởi một đường trắc địa ngắn nhất.

::: check chk:geo-shortest
1. Trên mặt cầu đơn vị, $d(\mathbf{p}, -\mathbf{p})$ bằng bao nhiêu? Có bao nhiêu đường cong ngắn nhất nối $\mathbf{p}$ và $-\mathbf{p}$?
2. Một đường cong của mặt phẳng có tốc độ $1$ trên $[0, 1]$ và $2$ trên $[1, 2]$. Tính độ dài và năng lượng của nó, và so sánh $L^2$ với $2(b - a)\mathcal{E}$.
3. Vì sao @thm:geo-first-variation cần hai đầu của biến phân cố định?
:::
