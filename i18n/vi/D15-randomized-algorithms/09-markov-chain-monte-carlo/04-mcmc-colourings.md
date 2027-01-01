---
title: "Các cách tô màu với hơn hai lần bậc"
source: content/D15-randomized-algorithms/09-markov-chain-monte-carlo/04-mcmc-colourings.md
source_hash: "3b0135da"
translator: agent
reviewed_by: ""
---

Cho $G = (V, E)$ là một đồ thị có $n$ đỉnh và bậc lớn nhất $\Delta \ge 1$, và cho $q > \Delta$. Chúng ta mở rộng động lực học Glauber cho các cách tô màu lên tập $S = [q]^V$ gồm mọi ánh xạ $V \to [q]$, đúng hay không đúng. Từ $x \in S$, xích chọn một đỉnh $w$ theo phân phối đều và cho nó một màu theo phân phối đều trên $A_w(x)$, tập các màu mà không láng giềng nào của $w$ có theo $x$. Tập này có ít nhất $q - \Delta \ge 1$ màu, nên quy tắc có nghĩa trên toàn bộ $S$. Tập $\Omega$ các cách tô màu đúng là đóng, vì màu mới của $w$ khác các màu của các láng giềng của nó. Trên $\Omega$, đây là xích của @sec:mcmc-rules. Cận đầu tiên thuộc loại này là của Jerrum [@jerrum1995]. Chúng tôi theo chứng minh bằng ghép cặp theo đường trong sách của Levin, Peres và Wilmer [@levin2017, Theorem 14.10].

::: theorem thm:mcmc-colourings (Động lực học Glauber cho các cách tô màu) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Nếu $q > 2\Delta$, thì động lực học Glauber trên các cách tô màu đúng bằng $q$ màu của $G$ thỏa mãn
$$
t_{\mathrm{mix}}(\varepsilon)
    \le \Big\lceil \frac{q - \Delta}{q - 2\Delta} \, n \big(\ln n
    + \ln \tfrac1\varepsilon\big) \Big\rceil .
$$
:::

::: proof
Chúng ta kiểm tra các giả thiết của @thm:mcmc-path-coupling. Vì $q \ge 2\Delta + 1 \ge \Delta + 2$, xích tối giản trên $\Omega$ theo @prop:mcmc-colouring-irreducible. Phân phối dừng của nó là phân phối đều trên $\Omega$ theo @prop:mcmc-glauber-reversible. Cho $H$ nối hai ánh xạ trong $S$ khác nhau tại đúng một đỉnh. Đồ thị này liên thông, $\rho$ là khoảng cách Hamming, và $D \le n$.

Cho $x, y \in S$ chỉ khác nhau tại đỉnh $v$. Cả hai bản sao chọn cùng một đỉnh $w$. Sau đó chúng ta chọn các màu mới như sau.

1. Nếu $w = v$, thì $A_v(x) = A_v(y)$, vì $x$ và $y$ trùng nhau tại các láng giềng của $v$. Cả hai bản sao lấy cùng một màu theo phân phối đều trên tập này. Bây giờ chúng trùng nhau ở mọi nơi.
2. Nếu $w \ne v$ và $w$ không phải là một láng giềng của $v$, thì lại có $A_w(x) = A_w(y)$, và cả hai lấy cùng một màu. Chúng vẫn chỉ khác nhau tại $v$.
3. Cho $w$ là một láng giềng của $v$. Các láng giềng của $w$ có cùng màu theo $x$ và theo $y$, trừ $v$. Vậy $A_w(y) \setminus A_w(x) \subseteq \{x(v)\}$ và $A_w(x) \setminus A_w(y) \subseteq \{y(v)\}$. Do tính đối xứng của $x$ và $y$, ta có thể giả sử $|A_w(x)| \le |A_w(y)|$. Rút $U$ theo phân phối đều trên $A_w(y)$ và cho $y$ màu đó. Nếu $U \ne x(v)$, thì $U \in A_w(x)$, và $x$ cũng lấy $U$.

Trong trường hợp 3 với $U = x(v)$, màu $x(v)$ nằm trong $A_w(y)$ nhưng không nằm trong $A_w(x)$. Nếu hai tập có cùng cỡ, thì $A_w(x) = B \cup \{y(v)\}$ và $A_w(y) = B \cup \{x(v)\}$ với một tập $B$ nào đó. Khi đó $x$ lấy $y(v)$. Ánh xạ gửi $x(v)$ tới $y(v)$ và giữ cố định $B$ là một song ánh từ $A_w(y)$ lên $A_w(x)$, nên màu của $x$ phân phối đều trên $A_w(x)$. Nếu không, $A_w(x) = A_w(y) \setminus \{x(v)\}$ có $k$ màu và $A_w(y)$ có $k + 1$ màu. Ở đây $x$ lấy một màu mới theo phân phối đều trên $A_w(x)$. Khi đó mỗi $c \in A_w(x)$ có xác suất
$$
\frac{1}{k + 1} + \frac{1}{k + 1} \cdot \frac1k = \frac1k .
$$
Vậy trong mọi trường hợp, mỗi bản sao thực hiện một bước của xích, và ta có một phép ghép cặp của $P(x, \cdot)$ và $P(y, \cdot)$.

Trong trường hợp 3, nếu các bản sao khác nhau tại $w$ thì $U = x(v)$. Điều này có xác suất không quá $1/|A_w(y)| \le 1/(q - \Delta)$. Đỉnh $v$ có nhiều nhất $\Delta$ láng giềng. Vậy
$$
\mathbb{E} \rho(X_1, Y_1) \le 1 - \frac1n + \frac{\Delta}{n}
    \cdot \frac{1}{q - \Delta} = 1 - \frac{q - 2\Delta}{n (q - \Delta)} .
$$
Đặt $\alpha = (q - 2\Delta)/(n(q - \Delta))$. Khi đó $0 < \alpha \le 1$, và @thm:mcmc-path-coupling với $D \le n$ cho cận cần chứng minh.
:::

Chứng minh dùng các ánh xạ không đúng. Trên toàn bộ $S$, khoảng cách Hamming là mêtric đường đi của $H$, nhưng trên $\Omega$ thì không. Trên một cạnh với $3$ màu, $ab$ và $ba$ khác nhau tại $2$ đỉnh, nhưng một đường đi bên trong $\Omega$ cần $3$ nước đi, chẳng hạn $ab, cb, ca, ba$. Với ít màu hơn, hai cách tô màu đúng có thể hoàn toàn không được nối với nhau bên trong $\Omega$ (@exr:mcmc-outside).

::: example ex:mcmc-c6-five (Chu trình có sáu đỉnh và năm màu)
Với $C_6$ và $q = 5$, ta có $n = 6$, $\Delta = 2$ và $\alpha = \frac{1}{18}$. Cận tại $\varepsilon = \frac14$ là $\lceil 18 \ln 24 \rceil = \lceil 57.205 \rceil = 58$. Xích có $4^6 + 4 = 4100$ trạng thái. Chương trình `TestNumbersCycleMixing` tính chính xác $d(t)$ từ một điểm xuất phát trong mỗi lớp của $11$ lớp cách tô màu theo các phép quay, các phép đối xứng và các hoán vị của các màu. Nó tìm được $d(16) \approx 0.2604$ và $d(17) \approx 0.2378$, nên $t_{\mathrm{mix}}(\frac14) = 17$. Với $C_5$ và $q = 5$, cận là $\lceil 15 \ln 20 \rceil = 45$, và giá trị chính xác là $13$.
:::

Chương trình `TestColouringCoupling` dựng phép ghép cặp của chứng minh thành một phân phối đồng thời chính xác. Với $C_4$ và $C_5$ với $5$ màu, và với $K_4$ với $7$ màu, nó kiểm tra rằng cả hai phân phối biên đều là các hàng của xích trên $S$. Giá trị lớn nhất của $\mathbb{E} \rho(X_1, Y_1)$ trên mọi cặp là $\frac{11}{12}$, $\frac{14}{15}$ và $\frac{15}{16}$. Đây là các cận của chứng minh, nên chứng minh không mất gì trong một bước. Nó mất ở chỗ dùng $D \le n$ và dùng cặp xấu nhất trong mỗi bước.

Định lý cho một bộ lấy mẫu. Bắt đầu từ một cách tô màu đúng, do phương pháp tham lam tìm ra, và chạy xích trong $T$ bước, với $T$ là cận ứng với một $\varepsilon$ cho trước. Mỗi bước đọc các màu của nhiều nhất $\Delta$ láng giềng và rút một màu, trong thời gian $O(q)$. Đây là một thuật toán Monte Carlo: nó luôn dừng sau $T$ bước, và phân phối của đầu ra của nó cách phân phối đều không quá $\varepsilon$ theo biến phân toàn phần. Với $q \ge 3\Delta$, thừa số $(q - \Delta)/(q - 2\Delta)$ không quá $2$, nên $T \le \lceil 2 n \ln(n/\varepsilon) \rceil$.

::: check chk:mcmc-colourings

1. Trong trường hợp 3 của chứng minh, với $x(v) \notin A_w(y)$, hai bản sao làm gì?
2. Hãy cho cận của @thm:mcmc-colourings với $C_{100}$, $q = 6$ và $\varepsilon = \frac14$.
:::
