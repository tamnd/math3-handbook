---
title: Phân hoạch Markov
source: content/N10-dynamical-systems/08-symbolic-dynamics/06-symb-markov.md
source_hash: "118e2c75"
translator: agent
reviewed_by: ""
---

Với ánh xạ logistic khi tham số vượt quá $4$, phép mã hóa là một phép liên hợp. Với các ánh xạ giữ nguyên cả khoảng, như ánh xạ nhân đôi và ánh xạ lều, phép mã hóa chỉ là một phép nửa liên hợp: một tập đếm được các điểm, các số hữu tỉ nhị phân, có hai tên. Mục này mã hóa một ánh xạ bằng một phân hoạch của khoảng mà các mảnh của nó được biến lên các hợp của các mảnh, và chỉ ra cùng ý tưởng đó cho ánh xạ con mèo trên mặt xuyến của Chương 4.

## Ánh xạ nhân đôi

Cho $D(x) = 2x \bmod 1$ là ánh xạ nhân đôi trên đường tròn $\mathbb{R}/\mathbb{Z}$, và đặt
$$ \pi(s) = \sum_{k = 0}^{\infty} \frac{s_k}{2^{k+1}} \bmod 1 $$
với $s \in \Sigma_2$, số có các chữ số nhị phân $s_0 s_1 s_2 \ldots$. Khi đó $\pi(\sigma(s)) = 2 \pi(s) - s_0 \equiv D(\pi(s)) \pmod 1$, chính là @eq:orb-doubling-binary. Ánh xạ $\pi$ liên tục, vì các dãy trong cùng một tập trụ độ dài $n$ đi tới các số cách nhau không quá $2^{-n}$. Nó là toàn ánh, vì mọi số đều có một khai triển nhị phân. Nó là đơn ánh, trừ tại các số hữu tỉ nhị phân $j/2^m$ của đường tròn, vốn có hai khai triển, chẳng hạn $0111\ldots$ và $1000\ldots$ cho $\frac12$, và $\overline{0}$ và $\overline{1}$ cho $0$. Vậy $\pi$ là một phép nửa liên hợp từ phép dịch trên $\Sigma_2$ tới $D$ theo nghĩa của @def:orb-conjugacy, và không phải là một phép liên hợp: đường tròn liên thông còn $\Sigma_2$ thì không. Ký hiệu $s_k$ ghi lại $D^k(x)$ nằm trong $[0, \frac12]$ hay trong $[\frac12, 1]$.

## Phân hoạch Markov của khoảng

::: definition def:symb-markov-partition (Phân hoạch Markov)
Cho $f \colon [0, 1] \to [0, 1]$ liên tục, và cho $0 = c_0 < c_1 < \cdots < c_m = 1$ với các khoảng $J_i = [c_{i-1}, c_i]$. Các khoảng $J_1, \ldots, J_m$ tạo thành một **phân hoạch Markov** của $f$ nếu $f$ đơn điệu ngặt trên mỗi $J_i$ và $f$ biến tập $\{ c_0, \ldots, c_m \}$ vào chính nó. Ma trận chuyển $M$ của nó có $M_{ij} = 1$ khi $J_j \subseteq f(J_i)$ và $M_{ij} = 0$ trong trường hợp ngược lại.
:::

Vì $f$ đơn điệu trên $J_i$ và biến các đầu mút của nó tới các điểm $c_p$ và $c_q$, ảnh $f(J_i)$ là khoảng giữa $c_p$ và $c_q$, một hợp của các khoảng $J_j$ với $M_{ij} = 1$. Ánh xạ là giãn trên phân hoạch nếu có một $c > 1$ với $|f(x) - f(y)| \ge c\, |x - y|$ mỗi khi $x$ và $y$ nằm trong cùng một $J_i$.

::: proposition prop:symb-markov-semiconjugacy (Phép mã hóa của một phân hoạch Markov)
Cho $J_1, \ldots, J_m$ là một phân hoạch Markov của $f$ với ma trận chuyển $M$, trên đó $f$ giãn, và cho $\Sigma_M$ là dịch con của @eq:symb-sigma-a trên các ký hiệu $1, \ldots, m$. Với mỗi $s \in \Sigma_M$ có đúng một điểm $\pi(s)$ với $f^n(\pi(s)) \in J_{s_n}$ với mọi $n \ge 0$. Ánh xạ $\pi \colon \Sigma_M \to [0, 1]$ liên tục và là toàn ánh, và $\pi \circ \sigma = f \circ \pi$. Một điểm $x$ có đúng một tạo ảnh qua $\pi$, trừ khi quỹ đạo của nó gặp một trong các điểm $c_j$.
:::

::: proof
Cho $s \in \Sigma_M$ và $n \ge 0$. Đặt $K_n = J_{s_n}$, và với $k = n - 1, \ldots, 0$ gọi $K_k$ là tập các $x \in J_{s_k}$ với $f(x) \in K_{k+1}$. Vì $K_{k+1} \subseteq J_{s_{k+1}} \subseteq f(J_{s_k})$ và $f$ là một phép đồng phôi từ $J_{s_k}$ lên $f(J_{s_k})$, mỗi $K_k$ là một khoảng đóng khác rỗng mà $f$ biến lên $K_{k+1}$, và $|K_k| \le |K_{k+1}|/c$. Vậy tập $K^{(n)}(s) = K_0$ các điểm với $f^k(x) \in J_{s_k}$ với $k \le n$ là một khoảng đóng có độ dài không quá $c^{-n}$. Các khoảng này lồng nhau theo $n$, nên chúng giao nhau tại đúng một điểm $\pi(s)$. Nếu $s$ và $t$ trùng nhau tới vị trí $n$, thì $\pi(s)$ và $\pi(t)$ nằm trong $K^{(n)}(s)$, cách nhau không quá $c^{-n}$, nên $\pi$ liên tục. Điểm $f(\pi(s))$ có $f^n(f(\pi(s))) \in J_{s_{n+1}}$ với mọi $n$, nên theo tính duy nhất nó là $\pi(\sigma(s))$.

Cho $x \in [0, 1]$. Chọn $s_0$ với $x \in J_{s_0}$. Khi đã chọn $s_n$ với $f^n(x) \in J_{s_n}$, điểm $f^{n+1}(x)$ nằm trong $f(J_{s_n})$, một hợp của các khoảng $J_j$ với $M_{s_n j} = 1$, nên ta có thể chọn $s_{n+1}$ trong số đó với $f^{n+1}(x) \in J_{s_{n+1}}$. Điều này cho $s \in \Sigma_M$ với $\pi(s) = x$. Nếu quỹ đạo của $x$ không gặp $c_j$ nào, mỗi $f^n(x)$ nằm bên trong đúng một $J_i$, nên các lựa chọn là bắt buộc.
:::

Với ánh xạ lều $T(x) = 1 - |2x - 1|$ với các điểm $0, \frac12, 1$, cả hai khoảng đều được biến lên $[0, 1]$, ma trận chuyển chỉ có các số $1$, và $T$ giãn với $c = 2$. Vậy ánh xạ mã hóa $\pi$ là một phép nửa liên hợp từ phép dịch đầy đủ trên $\Sigma_2$ lên $T$, và qua @prop:orb-tent-logistic lên ánh xạ logistic với $\mu = 4$. Các điểm $0, \frac12, \frac23, 1$ cho một phân hoạch Markov mịn hơn, vì $T(\frac12) = 1$, $T(1) = 0$ và $T(\frac23) = \frac23$. Nó được vẽ trong @fig:symb-markov.

::: figure fig:symb-markov {fig=n10-symb-markov panels=2 width=1.0}
Một phân hoạch Markov của ánh xạ lều. (a) Đồ thị của $T$ với các điểm $0, \frac12, \frac23, 1$ trên cả hai trục, các điểm này cắt $[0, 1]$ thành $J_1 = [0, \frac12]$, $J_2 = [\frac12, \frac23]$ và $J_3 = [\frac23, 1]$. Khi đó $T(J_1) = J_1 \cup J_2 \cup J_3$, $T(J_2) = J_3$ và $T(J_3) = J_1 \cup J_2$. (b) Đồ thị của ma trận chuyển $M$ của @eq:symb-tent-matrix.
:::

Ma trận chuyển là
$$ M = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 0 & 1 \\ 1 & 1 & 0 \end{bmatrix} . $$ {#eq:symb-tent-matrix}
Độ dài $(\frac12, \frac16, \frac13)$ của ba khoảng tạo thành một vectơ riêng của $M$ ứng với giá trị riêng $2$, vì $T$ nhân đôi độ dài của mỗi $J_i$ và $(M\ell)_i$ là độ dài của $T(J_i)$. Các giá trị riêng của $M$ là $2$, $-1$ và $0$, nên $\operatorname{tr} M^n = 2^n + (-1)^n$. Ánh xạ lều có $2^n$ điểm với $T^n(x) = x$, một số khác. Sự khác biệt đến từ các điểm có quỹ đạo gặp các điểm phân hoạch. Điểm bất động $\frac23$ nằm trong $J_2$ và trong $J_3$, và vì $M_{22} = M_{33} = 0$ nên các mã của nó là $\overline{23}$ và $\overline{32}$, hai điểm có chu kỳ $2$ và không có điểm bất động nào. Phép nửa liên hợp thay đổi số điểm tuần hoàn trên một tập nhỏ, và @exr:symb-tent-markov đếm sự thay đổi này.

## Ánh xạ con mèo

Ánh xạ con mèo của Chương 4 là ánh xạ của mặt xuyến $\mathbb{R}^2/\mathbb{Z}^2$ cho bởi ma trận $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$. Các giá trị riêng của nó là $\lambda = \varphi^2 = 2.618$ và $\lambda^{-1}$, với các vectơ riêng đơn vị $u = (\varphi, 1)/\nu$ và $v = (-1, \varphi)/\nu$, trong đó $\nu = \sqrt{\varphi^2 + 1}$. Ánh xạ kéo giãn theo hệ số $\lambda$ dọc theo $u$ và co lại theo hệ số $\lambda^{-1}$ dọc theo $v$. Adler và Weiss đã tìm ra một phân hoạch Markov của nó thành hai hình chữ nhật có các cạnh dọc theo $u$ và $v$ [@adler1970]. Gọi $R_1$ là hình vuông có đỉnh $0$ và các cạnh $(\varphi/\nu) u$ và $(\varphi/\nu) v$, và gọi $R_2$ là hình vuông có đỉnh $(\varphi/\nu) v$ và các cạnh $(1/\nu) u$ và $(1/\nu) v$. Tổng diện tích của chúng là $(\varphi^2 + 1)/\nu^2 = 1$, và chúng được vẽ trong @fig:symb-cat-markov.

::: figure fig:symb-cat-markov {fig=n10-symb-cat-markov panels=2 width=1.0}
Phân hoạch Markov của ánh xạ con mèo. (a) Các hình vuông $R_1$ và $R_2$, có các cạnh dọc theo hướng không ổn định $u$ và hướng ổn định $v$, bên cạnh hình vuông đơn vị; cùng nhau chúng tạo thành một miền cơ bản của $\mathbb{Z}^2$. (b) Các ảnh $A(R_1)$ và $A(R_2)$, các hình chữ nhật dài và mảnh dọc theo $u$, trên phép lát mặt phẳng bởi các tịnh tiến của $R_1$ và $R_2$. Ảnh $A(R_1)$ cắt ngang hai tịnh tiến của $R_1$ và một tịnh tiến của $R_2$ từ cạnh này sang cạnh kia, và $A(R_2)$ cắt ngang mỗi loại một tịnh tiến.
:::

Các tịnh tiến của $R_1$ và $R_2$ theo $\mathbb{Z}^2$ lát kín mặt phẳng, nên hai hình vuông chiếu xuống thành một phân hoạch của mặt xuyến. Như @fig:symb-cat-markov chỉ ra, mỗi ảnh $A(R_i)$ cắt ngang các hình chữ nhật chiếu $R_j$ thành các dải trọn vẹn từ cạnh này sang cạnh kia dọc theo $u$, thành $M_{ij}$ dải với
$$ M = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix} . $$
Đây là tính chất Markov trong hai chiều: các ảnh cắt ngang hoàn toàn các mảnh dọc theo hướng giãn. Hãy mã hóa một điểm bằng dãy các dải mà quỹ đạo của nó đi qua, theo cả chiều xuôi lẫn chiều ngược thời gian. Điều này cho phép dịch cạnh hai phía của $M$ (@exr:symb-edge-shift), có năm cạnh gắn nhãn năm dải. Nó cũng cho một phép nửa liên hợp lên mặt xuyến, là đơn ánh bên ngoài các quỹ đạo của các biên [@adler1970]. Chứng minh giống chứng minh của @prop:symb-markov-semiconjugacy theo hai hướng, với các hình chữ nhật lồng nhau thay cho các khoảng lồng nhau; Chương 9 trình bày nó cho móng ngựa. Vết của $M^n$ là $\lambda^n + \lambda^{-n}$, trong khi ánh xạ con mèo có $\lambda^n + \lambda^{-n} - 2$ điểm với $A^n x = x$; như với ánh xạ lều, các biên tạo ra sự khác biệt.

::: check chk:symb-markov
1. Tìm điểm $\pi(s)$ của ánh xạ nhân đôi với $s = \overline{01}$, và kiểm tra rằng $D$ biến nó thành $\pi(\overline{10})$.
2. Phân hoạch của $[0, 1]$ bởi các điểm $0, \frac13, 1$ có phải là một phân hoạch Markov của ánh xạ lều không?
3. Tính $\operatorname{tr} M^2$ với ma trận @eq:symb-tent-matrix, và liệt kê các mã của các điểm với $T^2(x) = x$ mà nó đếm.
:::
