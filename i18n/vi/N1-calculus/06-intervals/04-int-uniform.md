---
title: Tính liên tục đều
source: content/N1-calculus/06-intervals/04-int-uniform.md
source_hash: "4ee9a98a"
translator: agent
reviewed_by: ""
---

Trong @ex:cont-sqrt, số $\delta$ cho tính liên tục của $\sqrt x$ tại $a$ là $\varepsilon \sqrt a$, và số này trở nên nhỏ khi $a$ gần 0. Với $x^2$ trên $[0, 1]$ thì không có sự mất mát đó. Với $x, a \in [0, 1]$,
$$ |x^2 - a^2| = |x + a|\,|x - a| \le 2|x - a| , $$
nên $\delta = \varepsilon/2$ dùng được tại mọi điểm $a$ của $[0, 1]$ cùng một lúc. Với $1/x$ trên $(0, 1]$, tình hình khác hẳn. Với $\varepsilon = 0.5$, số $\delta$ lớn nhất dùng được tại $a$ là $\varepsilon a^2/(1 + \varepsilon a)$: nó bằng $0.1$ tại $a = 0.5$, bằng $0.039$ tại $a = 0.3$, và dần tới 0 khi $a \to 0$. @fig:int-uniform vẽ cả hai trường hợp dưới dạng các hình chữ nhật của định nghĩa liên tục, đặt tại một số điểm của đồ thị.

::: figure fig:int-uniform {fig=n1-uniform-continuity width=1}
Các hình chữ nhật cao $2\varepsilon$ và rộng $2\delta$, có tâm nằm trên một đồ thị. (a) $x^2$ trên $[0, 1]$ với $\varepsilon = 0.25$: cùng một $\delta = 0.125$ dùng được tại $a = 0.2$, $0.55$ và $0.9$, và đồ thị ra khỏi mỗi hình chữ nhật qua hai cạnh bên. (b) $1/x$ trên $(0, 1]$ với $\varepsilon = 0.5$: số $\delta$ lớn nhất dùng được là $0.254$ tại $a = 0.85$, $0.1$ tại $a = 0.5$ và $0.039$ tại $a = 0.3$, và không có một $\delta$ chung nào dùng được tại mọi điểm.
:::

Sự khác biệt nằm ở thứ tự của các lượng từ. Tính liên tục trên $D$ nói rằng: với mỗi $a \in D$ và mỗi $\varepsilon > 0$, có một $\delta > 0$, nên $\delta$ có thể phụ thuộc vào $a$. Định nghĩa tiếp theo đòi hỏi một $\delta$ được chọn trước điểm.

::: definition def:uniformly-continuous (Tính liên tục đều)
Một hàm $f : D \to \mathbb{R}$ là **liên tục đều** trên $D$ khi với mỗi $\varepsilon > 0$ có một $\delta > 0$ sao cho
$$ |f(x) - f(y)| < \varepsilon \quad\text{với mọi } x, y \in D \text{ thỏa mãn } |x - y| < \delta . $$
:::

::: lean def:uniformly-continuous
:::

Một hàm liên tục đều thì liên tục tại mọi điểm: chỉ cần đặt $y = a$. Những ví dụ đầu tiên đến từ các cận dạng $|f(x) - f(y)| \le K|x - y|$, như trong @exr:cont-lipschitz; khi đó $\delta = \varepsilon/K$ dùng được.

::: example ex:int-uniform (Các hàm liên tục đều)
1. $x^2$ trên $[0, 1]$, với $\delta = \varepsilon/2$, như ở trên. Trên $[-R, R]$, cùng lập luận đó cho $|x^2 - y^2| \le 2R|x - y|$ và $\delta = \varepsilon/(2R)$.
2. $|x|$ trên $\mathbb{R}$, với $\delta = \varepsilon$, vì $\big||x| - |y|\big| \le |x - y|$.
3. $1/x$ trên $[1, \infty)$. Với $x, y \ge 1$, $\left|\dfrac1x - \dfrac1y\right| = \dfrac{|x - y|}{xy} \le |x - y|$, nên $\delta = \varepsilon$ dùng được.
:::

Để chứng tỏ một hàm không liên tục đều, ta phủ định định nghĩa. Có một $\varepsilon > 0$ sao cho mọi $\delta > 0$ đều không dùng được: có những $x, y \in D$ với $|x - y| < \delta$ và $|f(x) - f(y)| \ge \varepsilon$. Với $\delta = 1/n$, điều này trở thành một phép thử bằng hai dãy.

::: proposition prop:int-not-uniform (Hai dãy chỉ ra sự thất bại)
Một hàm $f : D \to \mathbb{R}$ không liên tục đều trên $D$ khi và chỉ khi có một $\varepsilon > 0$ và hai dãy $(x_n)$ và $(y_n)$ trong $D$ với $x_n - y_n \to 0$ và $|f(x_n) - f(y_n)| \ge \varepsilon$ với mọi $n$.
:::

::: proof
Nếu $f$ không liên tục đều, lấy $\varepsilon$ trong phủ định, và với $\delta = 1/n$ lấy $x_n, y_n$ với $|x_n - y_n| < 1/n$ và $|f(x_n) - f(y_n)| \ge \varepsilon$. Ngược lại, nếu có hai dãy như vậy và một $\delta > 0$ bất kỳ, thì có một $n$ với $|x_n - y_n| < \delta$ và $|f(x_n) - f(y_n)| \ge \varepsilon$, nên $\delta$ này không dùng được.
:::

::: lean prop:int-not-uniform
:::

::: example ex:int-not-uniform (Các hàm không liên tục đều)
1. $1/x$ trên $(0, 1]$. Lấy $x_n = 1/n$ và $y_n = 1/(n + 1)$. Khi đó $x_n - y_n \to 0$, và $|f(x_n) - f(y_n)| = 1$ với mọi $n$.
2. $x^2$ trên $\mathbb{R}$. Lấy $x_n = n + 1/n$ và $y_n = n$. Khi đó $x_n - y_n = 1/n \to 0$, và $x_n^2 - y_n^2 = 2 + 1/n^2 \ge 2$. Đồ thị càng ngày càng dốc, nên một $\delta$ cố định sẽ không dùng được ở xa.
:::

Cả hai thất bại đều đến từ miền xác định. Miền thứ nhất không đóng, và miền thứ hai không bị chặn. Trên một khoảng đóng và bị chặn, tính liên tục là đủ.

::: theorem thm:heine-cantor (Định lý Heine-Cantor)
Cho $f$ liên tục trên $[a, b]$. Khi đó $f$ liên tục đều trên $[a, b]$.
:::

::: proof
Giả sử điều ngược lại. Theo @prop:int-not-uniform, có một $\varepsilon > 0$ và hai dãy $(x_n)$, $(y_n)$ trong $[a, b]$ với $x_n - y_n \to 0$ và $|f(x_n) - f(y_n)| \ge \varepsilon$. Theo @thm:bolzano-weierstrass, một dãy con $(x_{n_k})$ có giới hạn $c$, và $c \in [a, b]$ theo @prop:limit-preserves-le. Khi đó $y_{n_k} = x_{n_k} - (x_{n_k} - y_{n_k}) \to c - 0 = c$. Theo @cor:cont-sequential, cả $f(x_{n_k})$ và $f(y_{n_k})$ đều dần tới $f(c)$, nên hiệu của chúng dần tới 0. Điều này mâu thuẫn với $|f(x_{n_k}) - f(y_{n_k})| \ge \varepsilon$.
:::

::: lean thm:heine-cantor
:::

Ví dụ, $\sqrt x$ liên tục đều trên $[0, 1]$, mặc dù số $\delta = \varepsilon\sqrt a$ của @ex:cont-sqrt gợi ý điều ngược lại. Số $\delta$ đó chỉ là một cách chọn, không phải là số lớn nhất; gần 0, cách chọn $\delta = \varepsilon^2$ dùng được cho mọi điểm (@exr:int-sqrt-uniform). Định lý không cho công thức tính $\delta$, nhưng nó cho một sự bảo đảm. Nếu $f$ liên tục trên $[a, b]$ và ta có một bảng giá trị trên một lưới có bước $\delta$, thì mỗi giá trị của $f$ cách giá trị tại điểm lưới gần nhất không quá $\varepsilon$. Chương 10 dùng sự bảo đảm này để chứng minh rằng hàm liên tục có tích phân.

::: pitfall pit:int-uniform-pieces
Tính liên tục đều trên mỗi mảnh của một miền không kéo theo tính liên tục đều trên hợp của vô hạn mảnh. Hàm $x^2$ liên tục đều trên mỗi khoảng $[-R, R]$, nhưng không liên tục đều trên $\mathbb{R}$, là hợp của các khoảng này: số $\delta = \varepsilon/(2R)$ co lại khi $R$ tăng. Với hai mảnh, khẳng định đúng khi các mảnh là những khoảng đóng có chung một đầu mút (@exr:int-uniform-pieces).
:::

::: check chk:int-uniform
1. Cho một $\delta$ dùng được cho $x^3$ trên $[-1, 1]$ với $\varepsilon = 0.03$.
2. Chứng tỏ bằng hai dãy rằng $x^3$ không liên tục đều trên $\mathbb{R}$.
3. Hàm $1/x$ có liên tục đều trên $[0.01, 1]$ không? Nêu lý do và cho một $\delta$ ứng với $\varepsilon = 1$.
:::
