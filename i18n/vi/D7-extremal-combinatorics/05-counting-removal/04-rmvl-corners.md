---
title: "Góc và cấp số cộng"
source: content/D7-extremal-combinatorics/05-counting-removal/04-rmvl-corners.md
source_hash: "2af283ca"
translator: agent
reviewed_by: ""
---

Đánh dấu một số điểm của lưới vuông $[n]^2 = \{1, \dots, n\}^2$. Một *góc* là một tập gồm ba điểm $(x, y)$, $(x + d, y)$, $(x, y + d)$ với một số nguyên $d > 0$. Ta có thể đánh dấu bao nhiêu điểm mà không có góc?

::: example ex:rmvl-grid-four (Lưới có 16 điểm)
Trong $[4]^2$, câu trả lời là 11. @fig:rmvl-corners (b) cho thấy 11 điểm được đánh dấu mà không có góc. Với cận trên, ta phủ 15 trong 16 điểm bằng năm góc rời nhau:
$$ \begin{aligned} &(1,1), (2,1), (1,2); \qquad (3,1), (4,1), (3,2); \qquad (1,3), (2,3), (1,4); \\ &(3,3), (4,3), (3,4); \qquad (2,2), (4,2), (2,4) . \end{aligned} $$
Bốn góc đầu có $d = 1$, và góc cuối có $d = 2$. Một tập điểm được đánh dấu không chứa góc phải thiếu ít nhất một điểm trong mỗi góc này, nên nó có không quá $16 - 5 = 11$ điểm.
:::

Tỉ lệ các điểm được đánh dấu là $\frac{11}{16}$ với $n = 4$. Khi $n$ lớn, tỉ lệ này dần đến 0.

::: theorem thm:rmvl-corners (Định lý về các góc, Ajtai và Szemerédi)
Với mỗi $\varepsilon > 0$, có một số $n_0$ với tính chất sau. Với mọi $n \ge n_0$, mỗi tập $A \subseteq [n]^2$ có ít nhất $\varepsilon n^2$ điểm đều chứa ba điểm $(x, y)$, $(x + d, y)$, $(x, y + d)$ với một số nguyên $d > 0$.
:::

Đây là **định lý về các góc**. Chứng minh dưới đây là của J. Solymosi [@solymosi2003]. Kế hoạch của nó: ta dùng các đường thẳng làm các đỉnh của một đồ thị. Lấy các đường thẳng đứng, các đường nằm ngang và các đường chéo $x + y = s$. Hai đường kề nhau nếu chúng cắt nhau tại một điểm của $A$. Mỗi điểm của $A$ nằm trên một đường của mỗi loại, nên nó cho một tam giác. Nếu không có tam giác nào khác thì đồ thị có quá ít tam giác so với số tam giác đôi một không có cạnh chung của nó. Một tam giác khác là một góc, có thể với $d$ âm. @fig:rmvl-corners (a) cho thấy một tam giác như vậy. Một tập con đối xứng của $A$ sửa được dấu.

::: figure fig:rmvl-corners {fig=d7-rmvl-corners width=1}
(a) Một lưới có 36 điểm. Một đường thẳng đứng, một đường nằm ngang và một đường chéo cắt nhau tại ba điểm $(2, 2)$, $(5, 2)$ và $(2, 5)$. Các điểm này tạo thành một góc với $d = 3$. (b) Lưới $[4]^2$ với 11 điểm được đánh dấu và không có góc. Năm tam giác là các góc rời nhau của @ex:rmvl-grid-four. Mỗi góc có một điểm không được đánh dấu, vẽ bằng một vòng tròn nhỏ.
:::

::: proof
Ta có thể giả sử $\varepsilon \le 1$.

*Một tập con đối xứng.* Với một cặp số nguyên $z$, đặt $A_z = A \cap (z - A)$, là tập tất cả các $p \in A$ có $z - p \in A$. Tổng của $\lvert A_z \rvert$ trên mọi $z$ đếm các cặp có thứ tự gồm hai điểm của $A$, nên nó bằng $\lvert A \rvert^2 \ge \varepsilon^2 n^4$. Chỉ có $(2n - 1)^2 < 4n^2$ vectơ $z$ có các tọa độ nằm giữa 2 và $2n$ đóng góp vào tổng này. Vậy có một tập $B = A_z$ với ít nhất $\eta n^2$ điểm, trong đó $\eta = \frac{\varepsilon^2}{4}$. Nếu $p \in B$ thì $z - p \in B$.

*Đồ thị.* Cho $G$ là đồ thị có các đỉnh là $n$ đường thẳng $x = a$, $n$ đường thẳng $y = b$ với $1 \le a, b \le n$, và $2n - 1$ đường thẳng $x + y = s$ với $2 \le s \le 2n$. Đặt $N = 4n - 1$, đó là số đỉnh của nó. Hai đường thẳng khác loại cắt nhau tại một điểm, và chúng kề nhau nếu điểm này nằm trong $B$. Mỗi điểm của $B$ nằm trên ba trong các đường thẳng, và ba đường này tạo thành một tam giác. Tam giác của các điểm khác nhau không có cạnh chung, vì một cạnh xác định điểm mà hai đường thẳng của nó cắt nhau.

*Một tam giác khác.* Vậy phải xóa ít nhất $\lvert B \rvert \ge \eta n^2$ cạnh để phá hủy mọi tam giác của $G$. Vì $N^2 < 16 n^2$, số này lớn hơn $\frac{\eta}{16} N^2$. Theo @thm:rmvl-triangle-removal với $\frac{\eta}{16}$, có một số $\delta > 0$ chỉ phụ thuộc vào $\varepsilon$ sao cho $G$ có nhiều hơn $\delta N^3 \ge 27 \delta n^3$ tam giác. Các điểm của $B$ cho không quá $n^2$ tam giác trong số đó. Vậy với $n \ge n_0 = \lceil \frac{1}{27 \delta} \rceil$, có một tam giác của $G$ mà ba đường thẳng của nó không có điểm chung. Gọi các đường thẳng đó là $x = a$, $y = b$ và $x + y = s$, và đặt $d = s - a - b$. Khi đó $d \ne 0$, và ba giao điểm
$$ (a, b), \qquad (a, s - a) = (a, b + d), \qquad (s - b, b) = (a + d, b) $$
nằm trong $B$.

*Dấu.* Nếu $d > 0$ thì các điểm này là một góc trong $A$. Nếu $d < 0$, ta áp dụng ánh xạ $p \mapsto z - p$, ánh xạ này biến $B$ thành chính nó. Với $(a', b') = z - (a, b)$, các ảnh là $(a', b')$, $(a', b' - d)$ và $(a' - d, b')$. Đó là một góc trong $A$ với $-d > 0$.
:::

::: pitfall pit:rmvl-corner-sign (Dấu của $d$)
Một tập có thể chứa ba điểm có dạng đó với $d$ âm mà không chứa ba điểm nào như vậy với $d$ dương. Trong $[3]^2$, lấy các điểm $(1,3), (2,3), (3,3), (1,2), (3,2), (2,1), (3,1)$. Không có góc nào, nhưng $(3,3)$, $(2,3)$, $(3,2)$ có dạng đó với $d = -1$. Vì vậy bước cuối của chứng minh là cần thiết.
:::

## Định lý Roth

Một góc trở thành một cấp số cộng khi ta chiếu dọc theo một đường chéo.

::: corollary cor:rmvl-roth (Roth)
Với mỗi $\varepsilon > 0$, có $n_0$ sao cho với mọi $n \ge n_0$, mỗi tập $S \subseteq \{1, \dots, n\}$ có ít nhất $\varepsilon n$ phần tử đều chứa ba số hạng $a$, $a + d$, $a + 2d$ của một cấp số cộng với $d > 0$. Nói cách khác, $r_3(n) = o(n)$.
:::

::: proof
Gọi $A$ là tập tất cả các $(x, y) \in [2n]^2$ có $x - y \in S$. Với mỗi $s \in S$ và mỗi $y \in \{1, \dots, n\}$, điểm $(s + y, y)$ nằm trong $A$. Vậy $\lvert A \rvert \ge n \lvert S \rvert \ge \varepsilon n^2 = \frac{\varepsilon}{4} (2n)^2$. Theo @thm:rmvl-corners với $\frac{\varepsilon}{4}$, khi $n$ đủ lớn, tập $A$ chứa một góc $(x, y)$, $(x + d, y)$, $(x, y + d)$ với $d > 0$. Hiệu hai tọa độ của các điểm này là $x - y$, $x - y + d$ và $x - y - d$. Vậy $S$ chứa cấp số cộng $x - y - d$, $x - y$, $x - y + d$.
:::

::: example ex:rmvl-density-needed (Số $n$ phải lớn đến mức nào?)
Với $\varepsilon = \frac{1}{2}$, số $n_0$ tốt nhất đến từ các giá trị của $r_3(n)$. Bảng trong @sec:rmvl-computing cho $r_3(14) = 8 \ge \frac{14}{2}$, $r_3(16) = 8 = \frac{16}{2}$ và $r_3(n) < \frac{n}{2}$ với $17 \le n \le 24$. Các $n$ lớn hơn không phải là ngoại lệ, vì $r_3(n + 8) \le r_3(n) + r_3(8) = r_3(n) + 4$ theo @eq:rmvl-subadditive. Vậy $n_0 = 17$. Chứng minh bằng bổ đề chính quy cho một con số mà không ai viết ra được.
:::

## Cấp số cộng dài hơn và giải tích Fourier {#sec:rmvl-d8-link}

Chứng minh năm 1953 của Roth không dùng đồ thị. Nó so sánh số cấp số cộng trong một tập $S$ với con số tương ứng trong một tập ngẫu nhiên có cùng mật độ. Hiệu của chúng là một tổng theo các hệ số Fourier của $S$. Nếu một hệ số lớn thì $S$ dày hơn trên một cấp số cộng dài, và ta bắt đầu lại ở đó. Cách này cho một cận tốt hơn nhiều so với bổ đề xóa bỏ. Năm 2023, Z. Kelley và R. Meka chứng minh một cận trên cho $r_3(n)$ có dạng tương tự cận dưới @eq:rmvl-behrend của Behrend [@kelleymeka2023].

E. Szemerédi chứng minh năm 1975 rằng một tập dày các số nguyên chứa các cấp số cộng có độ dài tùy ý [@szemeredi1975]. Bổ đề chính quy ra đời như một công cụ trong chứng minh này. Con đường của chương này cũng dẫn đến đó. Với bốn số hạng, ta thay các đường thẳng bằng các mặt phẳng, và thay đồ thị bằng một siêu đồ thị có ba đỉnh trong mỗi cạnh. Khi đó công cụ chính là một bổ đề xóa bỏ cho siêu đồ thị, được phát biểu trong @sec:rmvl-testing. D8 Tổ hợp cộng tính chứng minh định lý Roth bằng giải tích Fourier, dựng các tập của Behrend, và trình bày các cấp số cộng dài hơn.

::: check chk:rmvl-corners
1. Ba đường thẳng nào của đồ thị trong chứng minh ứng với điểm $(2, 3)$? Chúng có những cạnh nào?
2. Tập $S = \{1, 2, 4\}$ không có ba số hạng lập thành cấp số cộng. Với $n = 4$, tập $A$ trong chứng minh của @cor:rmvl-roth có bao nhiêu điểm?
3. Vì sao $d$ khác 0 với một tam giác mà ba đường thẳng của nó không có điểm chung?
:::
