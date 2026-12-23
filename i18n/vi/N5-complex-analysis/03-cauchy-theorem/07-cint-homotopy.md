---
title: Đồng luân
source: content/N5-complex-analysis/03-cauchy-theorem/07-cint-homotopy.md
source_hash: "8f3ff67e"
translator: agent
reviewed_by: ""
---

Nhiều miền không có hình sao, chẳng hạn một hình vành khăn hoặc một đĩa có vết cắt dọc một đường xoắn ốc. Với chúng câu hỏi đúng là liệu một đường cong đóng có thể được di chuyển bên trong miền cho tới khi nó thành một điểm hay không. Tích phân của một hàm chỉnh hình không thay đổi dưới một sự di chuyển như vậy.

## Các đường cong đồng luân

Ta lấy mọi đường cong đóng trên $[0, 1]$, sau một phép đổi biến tuyến tính.

::: definition def:cint-homotopy (Các đường cong đóng đồng luân)
Cho $U \subseteq \mathbb{C}$ mở, và cho $\gamma_0, \gamma_1 \colon [0, 1] \to U$ là các đường cong đóng liên tục. Một **đồng luân của các đường cong đóng** từ $\gamma_0$ tới $\gamma_1$ trong $U$ là một ánh xạ liên tục $H \colon [0, 1] \times [0, 1] \to U$ với
$$ H(s, 0) = \gamma_0(s) , \qquad H(s, 1) = \gamma_1(s) , \qquad H(0, t) = H(1, t) $$
với mọi $s, t \in [0, 1]$. Nếu một ánh xạ như vậy tồn tại, $\gamma_0$ và $\gamma_1$ đồng luân trong $U$. Một đường cong đóng là đồng luân không trong $U$ nếu nó đồng luân trong $U$ với một đường cong hằng.
:::

::: lean def:cint-homotopy
:::

Với mỗi $t$ đường cong $\gamma_t(s) = H(s, t)$ đóng. Khi $t$ chạy từ $0$ tới $1$, các đường cong này di chuyển từ $\gamma_0$ tới $\gamma_1$ bên trong $U$. Chúng chỉ cần liên tục, nên chứng minh dưới đây thay chúng bằng các đường gấp khúc.

Đồng luân là một quan hệ tương đương trên các đường cong đóng trong $U$. Ánh xạ $H(s, t) = \gamma_0(s)$ cho tính phản xạ, và $H(s, 1 - t)$ đi ngược từ $\gamma_1$ về $\gamma_0$. Với một đồng luân $K$ từ $\gamma_1$ tới $\gamma_2$, chạy $H(s, 2t)$ khi $t \le \frac12$ và $K(s, 2t - 1)$ khi $t \ge \frac12$.

::: example ex:cint-straight-homotopy (Đồng luân thẳng)
Cho $\gamma_0$ và $\gamma_1$ là các đường cong đóng trong $U$, và giả sử $U$ chứa đoạn thẳng $[\gamma_0(s), \gamma_1(s)]$ với mỗi $s$. Khi đó
$$ H(s, t) = (1 - t) \, \gamma_0(s) + t \, \gamma_1(s) $$ {#eq:cint-straight-homotopy}
là một đồng luân trong $U$. Ví dụ, cho $U = \mathbb{C} \setminus \{0\}$, cho $\gamma_0$ là elip $a \cos 2\pi s + i b \sin 2\pi s$ với $a, b > 0$, và cho $\gamma_1 = C(0, 1)$. Điểm $H(s, t)$ có phần thực $((1 - t) a + t) \cos 2\pi s$ và phần ảo $((1 - t) b + t) \sin 2\pi s$. Hai thừa số đứng trước côsin và sin đều dương, nên $H(s, t) \ne 0$.
:::

@fig:cint-homotopy vẽ một đồng luân thẳng.

::: figure fig:cint-homotopy {fig=n5-cint-homotopy width=0.5}
Một đồng luân trong $\mathbb{C} \setminus \{0\}$ từ đường cong $\gamma_0(s) = (1 + 0.4 \cos 6\pi s) e^{2\pi i s}$ tới đường tròn $\gamma_1 = C(0, 0.6)$. Các đường cong $\gamma_t$ với $t = 0.25$, $0.5$ và $0.75$ nằm giữa chúng, và các đoạn mảnh là các đường $t \mapsto H(s, t)$ với $12$ giá trị của $s$. Mọi đường cong đều cách điểm $0$ một khoảng ít nhất $0.6$.
:::

## Các đường cong đồng luân cho cùng tích phân

::: theorem thm:cint-homotopy (Định lý Cauchy cho các đường cong đồng luân) {lean="none: Mathlib has no homotopy form of the theorem of Cauchy"}
Cho $U$ mở và $f$ chỉnh hình trên $U$. Cho $\gamma_0$ và $\gamma_1$ là các đường cong đóng trơn từng khúc đồng luân trong $U$. Khi đó
$$ \oint_{\gamma_0} f(z) \, dz = \oint_{\gamma_1} f(z) \, dz . $$ {#eq:cint-homotopy}
:::

::: proof
Cho $H$ là một đồng luân từ $\gamma_0$ tới $\gamma_1$ trong $U$. Ảnh $K$ của nó compact theo @thm:mcont-compact-image. Nếu $U \ne \mathbb{C}$, khoảng cách từ $z$ tới $\mathbb{C} \setminus U$ là một hàm liên tục dương trên $K$. Theo @thm:mcont-extreme-value nó có một giá trị nhỏ nhất dương $\delta$, và khi đó $D(z, \delta) \subseteq U$ với mỗi $z \in K$. Nếu $U = \mathbb{C}$, lấy $\delta = 1$.

Ánh xạ $H$ liên tục đều trên hình vuông compact, theo @thm:mcont-heine-cantor. Vậy có một số nguyên $n$ với $|H(s, t) - H(s', t')| < \delta$ mỗi khi $|s - s'| \le \frac1n$ và $|t - t'| \le \frac1n$. Đặt
$$ z_{j, k} = H \big( \tfrac{j}{n}, \tfrac{k}{n} \big) , \qquad D_{j, k} = D(z_{j, k}, \delta) \qquad (0 \le j, k \le n) . $$
Ánh xạ $H$ đưa hình vuông nhỏ $[\frac{j}{n}, \frac{j + 1}{n}] \times [\frac{k}{n}, \frac{k + 1}{n}]$ vào đĩa $D_{j, k}$, đĩa này nằm trong $U$. Trên mỗi đĩa như vậy $f$ có một nguyên hàm, theo @thm:cint-cauchy-disc.

Với mỗi $k$ cho $P_k$ là đường gấp khúc đóng $[z_{0, k}, z_{1, k}, \dots, z_{n, k}]$. Nó đóng, vì $z_{n, k} = H(1, \frac{k}{n}) = H(0, \frac{k}{n}) = z_{0, k}$. Cho $\sigma_{j, k}$ là đường gấp khúc đóng
$$ \sigma_{j, k} = [z_{j, k}, \, z_{j + 1, k}, \, z_{j + 1, k + 1}, \, z_{j, k + 1}, \, z_{j, k}] \qquad (0 \le j, k < n) . $$
Bốn đỉnh của nó nằm trong đĩa lồi $D_{j, k}$, nên toàn bộ đường gấp khúc nằm ở đó, và $\oint_{\sigma_{j, k}} f = 0$. Cộng các tích phân này theo $j = 0, \dots, n - 1$ với một $k$ cố định. Cạnh $[z_{j + 1, k}, z_{j + 1, k + 1}]$ của $\sigma_{j, k}$ xuất hiện theo chiều ngược trong $\sigma_{j + 1, k}$, và hai tích phân triệt tiêu nhau. Cạnh dọc đầu tiên và cuối cùng là $[z_{0, k + 1}, z_{0, k}]$ và $[z_{n, k}, z_{n, k + 1}]$, ngược chiều nhau, vì $z_{n, \cdot} = z_{0, \cdot}$. Phần còn lại là các cạnh dưới, tạo thành $P_k$, và các cạnh trên, tạo thành $P_{k + 1}$ theo chiều ngược. Vậy
$$ 0 = \sum_{j = 0}^{n - 1} \oint_{\sigma_{j, k}} f = \oint_{P_k} f - \oint_{P_{k + 1}} f . $$

Còn phải so sánh $\gamma_0$ với $P_0$. Cho $\gamma_0^j$ là phần của $\gamma_0$ trên $[\frac{j}{n}, \frac{j + 1}{n}]$. Nó nằm trong $D_{j, 0}$, và đoạn thẳng $[z_{j, 0}, z_{j + 1, 0}]$ cũng vậy. Nguyên hàm của $f$ trên đĩa này cho $\int_{\gamma_0^j} f = \int_{[z_{j, 0}, z_{j + 1, 0}]} f$, theo @thm:cint-primitive-integral. Tổng theo $j$ là $\oint_{\gamma_0} f = \oint_{P_0} f$. Tương tự $\oint_{\gamma_1} f = \oint_{P_n} f$. Chuỗi các tích phân bằng nhau từ $P_0$ tới $P_n$ cho @eq:cint-homotopy.
:::

Định lý đồng luân hoàn tất @ex:cint-estimate. Hai đường tròn $C(0, R_1)$ và $C(0, R_2)$ với $R_1, R_2 > 1$ đồng luân trong miền $|z| > 1$ theo @eq:cint-straight-homotopy. Vậy tích phân của $1/(z^2 + 1)$ như nhau trên mọi đường tròn này, và nó bằng $0$.

## Miền đơn liên

::: definition def:cint-simply-connected (Miền đơn liên)
Một miền $U$ là một **miền đơn liên** nếu mọi đường cong đóng trong $U$ đều đồng luân không trong $U$.
:::

::: lean def:cint-simply-connected
:::

Mọi miền hình sao đều đơn liên. Nếu $U$ có hình sao đối với $c$ và $\gamma$ là một đường cong đóng trong $U$, thì $H(s, t) = (1 - t) \gamma(s) + t c$ nằm trên đoạn thẳng từ $\gamma(s)$ tới $c$, nên nó nằm trong $U$. Điều này bao gồm đĩa, nửa mặt phẳng, miền lồi và mặt phẳng có vết cắt $\mathbb{C} \setminus (-\infty, 0]$. Ảnh của một miền đơn liên qua một ánh xạ liên tục có ánh xạ ngược liên tục lại là đơn liên: hợp đồng luân với ánh xạ đó.

::: theorem thm:cint-simply-connected (Định lý Cauchy cho miền đơn liên) {lean="none: rests on thm:cint-homotopy"}
Cho $U$ là một miền đơn liên và $f$ chỉnh hình trên $U$. Khi đó $\oint_\gamma f(z) \, dz = 0$ với mọi đường cong đóng trơn từng khúc $\gamma$ trong $U$, và $f$ có một nguyên hàm trên $U$.
:::

::: proof
Đường cong $\gamma$ đồng luân trong $U$ với một đường cong hằng, có tích phân bằng $0$. Theo @thm:cint-homotopy, $\oint_\gamma f = 0$. Khi đó @thm:cint-primitive-exists cho nguyên hàm.
:::

Một miền có lỗ thủng thì không đơn liên. @fig:cint-hole vẽ hình vành khăn $A = \{ 1 < |z| < 2 \}$ và đường tròn $C(0, \frac32)$ trong nó. Hàm $1/z$ chỉnh hình trên $A$, và tích phân của nó dọc đường tròn bằng $2\pi i \ne 0$. Nếu đường tròn đồng luân không trong $A$, @thm:cint-homotopy sẽ cho $0$. Vậy $A$ không đơn liên. Cùng lập luận đó dùng được cho đĩa thủng và cho $\mathbb{C} \setminus \{0\}$.

::: figure fig:cint-hole {fig=n5-cint-hole width=0.42}
Hình vành khăn $1 < |z| < 2$ với đường tròn $C(0, 1.5)$. Tích phân của $1/z$ dọc đường tròn bằng $2\pi i$, nên đường tròn không đồng luân không trong hình vành khăn. Các đường tròn nét đứt là các đường cong $s \mapsto 1.5 (1 - t) e^{2\pi i s}$ của đồng luân thẳng về tâm, với $t = \frac13$ và $t = \frac23$. Với $t \ge \frac13$ chúng rời khỏi hình vành khăn.
:::

::: corollary cor:cint-log-simply-connected (Lôgarit và căn)
Cho $U$ là một miền đơn liên và $f$ chỉnh hình trên $U$ không có không điểm. Khi đó có một hàm chỉnh hình $g$ trên $U$ với $e^{g} = f$. Với mỗi số nguyên $m \ge 2$ có một hàm chỉnh hình $h$ trên $U$ với $h^m = f$.
:::

::: proof
Chương 4 chứng minh rằng đạo hàm của một hàm chỉnh hình là chỉnh hình (@thm:cif-derivative-formula), và chứng minh đó không dùng hệ quả này. Vậy $f'/f$ chỉnh hình trên $U$, và theo @thm:cint-simply-connected nó có một nguyên hàm $G$. Khi đó
$$ \big( f e^{-G} \big)' = f' e^{-G} - f G' e^{-G} = \big( f' - f \cdot \tfrac{f'}{f} \big) e^{-G} = 0 . $$
Một hàm có đạo hàm $0$ trên một miền là hằng (@thm:hol-zero-derivative), nên $f e^{-G} = c$ với $c \ne 0$. Hàm mũ nhận mọi giá trị trừ $0$ (Chương 2), nên $c = e^b$ với một $b$ nào đó. Khi đó $g = G + b$ có $e^g = f$. Đặt $h = e^{g/m}$. Khi đó $h^m = e^{g} = f$.
:::

::: lean cor:cint-log-simply-connected
:::

Một lôgarit $g$ của $f$ là duy nhất sai khác một hằng số cộng thêm $2\pi i k$, vì $e^{g_1 - g_2} = 1$ trên một miền buộc $g_1 - g_2$ là một hàm liên tục nhận giá trị trong $2\pi i \mathbb{Z}$ (@prop:mcon-constant). Trên $\mathbb{C} \setminus \{0\}$ hàm $z$ không có lôgarit (@prop:cps-no-global-log), đó là thêm một chứng minh rằng $\mathbb{C} \setminus \{0\}$ không đơn liên.

Tôpô gọi các lớp đồng luân của các đường cong đóng là các phần tử của nhóm cơ bản, và một miền là đơn liên khi nhóm này có một phần tử. Chương 10 chứng tỏ rằng với một miền của mặt phẳng, đơn liên có nghĩa là mọi hàm chỉnh hình đều có nguyên hàm. Nó cũng có nghĩa là không đường cong đóng nào có chỉ số khác không đối với một điểm nằm ngoài miền.

::: check chk:cint-homotopy
1. Viết ra một đồng luân từ $C(0, 1)$ tới $C(3, 1)$ trong $\mathbb{C}$. Nó có thể tránh điểm $0$ không?
2. Hình vành khăn có vết cắt $\{ 1 < |z| < 2 \} \setminus [-2, -1]$ có đơn liên không? Nêu lý do.
3. $\mathbb{C} \setminus \{0\}$ có đơn liên không?
:::
