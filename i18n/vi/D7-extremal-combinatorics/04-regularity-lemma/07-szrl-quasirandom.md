---
title: "Các đồ thị tựa ngẫu nhiên"
source: content/D7-extremal-combinatorics/04-regularity-lemma/07-szrl-quasirandom.md
source_hash: "0fb39e5b"
translator: agent
reviewed_by: ""
---

## Năm cách để trông như ngẫu nhiên

Một đồ thị ngẫu nhiên với xác suất cạnh $p$ có nhiều tính chất điển hình: số cạnh giữa hai tập lớn gần với con số kỳ vọng, hai đỉnh có khoảng $p^2 n$ đỉnh kề chung, và nhiều tính chất khác nữa. Điều đáng ngạc nhiên là chỉ một con số, số chu trình 4 đỉnh, chi phối tất cả các tính chất đó.

Đây là các phát biểu về những đồ thị lớn dần. Trong cả mục này, cho $0 \le p \le 1$ cố định, cho $S$ là một tập vô hạn các số nguyên dương, và với mỗi $n \in S$ cho $G_n$ là một đồ thị có $n$ đỉnh và $e(G_n)$ cạnh, trong đó $2 e(G_n) = p n^2 + o(n^2)$. Vậy mật độ $d(V, V)$ có giới hạn $p$. Ký hiệu $o(f(n))$ thay cho một sai số nhỏ hơn $\eta f(n)$ với mỗi $\eta > 0$ cố định và mọi $n \in S$ đủ lớn.

::: definition def:szrl-quasirandom (Các đồ thị tựa ngẫu nhiên)
Dãy các đồ thị $G_n$ được gọi là *tựa ngẫu nhiên* với mật độ $p$, và mỗi $G_n$ được gọi là một **đồ thị tựa ngẫu nhiên**, nếu giá trị lớn nhất của $\big\lvert e(X, Y) - p \, \lvert X \rvert \, \lvert Y \rvert \big\rvert$ trên mọi tập $X, Y \subseteq V(G_n)$ là $o(n^2)$.
:::

Khi đó phân hoạch có một phần đã mô tả được một đồ thị $G_n$ lớn theo nghĩa của @thm:szrl-weak.

Gọi $v(H)$ và $e(H)$ là số đỉnh và số cạnh của một đồ thị $H$. Gọi $\hom(H, G)$ là số các ánh xạ từ tập đỉnh của $H$ đến tập đỉnh của $G$ biến mỗi cạnh của $H$ thành một cạnh của $G$. Ảnh của hai đỉnh có thể bằng nhau nếu hai đỉnh đó không kề nhau. Chẳng hạn, $\hom(C_4, G)$ đếm các hành trình đóng $u, x, v, y, u$ có độ dài 4. Với $u$ và $v$ cố định, có $\lvert N(u) \cap N(v) \rvert$ cách chọn cho mỗi đỉnh $x$ và $y$. Vậy
$$ \hom(C_4, G) = \sum_{u, v \in V} \lvert N(u) \cap N(v) \rvert^2 = \lambda_1^4 + \dots + \lambda_n^4 , $$ {#eq:szrl-hom-c4}
trong đó $\lambda_1 \ge \dots \ge \lambda_n$ là các trị riêng của ma trận kề. Đẳng thức thứ hai đúng vì cả hai vế đều là vết của lũy thừa bậc bốn của ma trận này (@thm:walks, @thm:trace-det-eigenvalues).

Có không quá $\binom{v(H)}{2} n^{v(H) - 1} = o(n^{v(H)})$ ánh xạ không đơn ánh. Vì vậy trong phần sau, đếm tất cả các ánh xạ hay chỉ đếm các đơn ánh, tức là các bản sao có nhãn của $H$, đều như nhau.

::: theorem thm:szrl-quasirandom (Chung, Graham và Wilson)
Với các đồ thị $G_n$ có $2e(G_n) = p n^2 + o(n^2)$ như trên, các tính chất sau tương đương với nhau.

(a) Dãy này tựa ngẫu nhiên với mật độ $p$.

(b) Với mỗi đồ thị $H$ cố định, $\hom(H, G_n) = p^{e(H)} n^{v(H)} + o(n^{v(H)})$.

(c) Dãy này có ít chu trình 4 đỉnh: $\hom(C_4, G_n) \le p^4 n^4 + o(n^4)$.

(d) Ta có $\displaystyle \sum_{u, v \in V(G_n)} \big\lvert \lvert N(u) \cap N(v) \rvert - p^2 n \big\rvert = o(n^3)$.

(e) Trị riêng $\lambda_1 = pn + o(n)$, và giá trị $\lvert \lambda_i \rvert$ lớn nhất với $i \ge 2$ là $o(n)$.
:::

@fig:szrl-quasirandom cho thấy các phép kéo theo mà ta chứng minh. Tính chất (c) trông yếu hơn (b) nhiều, nhưng các mũi tên đi thành một vòng.

::: figure fig:szrl-quasirandom {fig=d7-szrl-quasirandom width=0.8}
Năm tính chất và các phép kéo theo trong chứng minh. Bước từ (a) đến (b) thay lần lượt từng cạnh của $H$. Các bước từ (c) qua (d) đến (a) dùng bất đẳng thức Cauchy-Schwarz, và các bước giữa (c) và (e) dùng vết.
:::

::: proof
Kế hoạch: ta đi theo vòng từ (a) đến (b), (c), (d) rồi trở về (a), sau đó nối (e) với (c).

*(a) kéo theo (b).* Gọi $\delta_n n^2$ là giá trị lớn nhất trong @def:szrl-quasirandom, nên $\delta_n \to 0$. Gọi $e_1, \dots, e_r$ là các cạnh của $H$ và đặt $h = v(H)$. Với mỗi ánh xạ $\varphi \colon V(H) \to V(G_n)$, lấy một tích gồm $r$ thừa số, mỗi thừa số ứng với một cạnh $e_i = xy$. Thừa số này là $p$ với $i \le j$. Với $i > j$, nó là 1 nếu $\varphi(x)\varphi(y)$ là một cạnh và là 0 nếu không. Gọi $S_j$ là tổng của các tích này trên mọi $\varphi$, với $0 \le j \le r$. Khi đó $S_0 = \hom(H, G_n)$ và $S_r = p^r n^h$. Ta so sánh $S_{j-1}$ với $S_j$. Cho $e_j = xy$, và cố định ảnh của mọi đỉnh khác của $H$. Không thừa số nào khác phụ thuộc vào cả $\varphi(x)$ và $\varphi(y)$. Vậy tích của các thừa số khác là $p^{j-1}$ nếu $\varphi(x)$ nằm trong một tập $X$ nào đó và $\varphi(y)$ nằm trong một tập $Y$ nào đó, và là 0 trong các trường hợp còn lại. Tổng theo $\varphi(x)$ và $\varphi(y)$ đóng góp $p^{j-1} \big( e(X, Y) - p \lvert X \rvert \lvert Y \rvert \big)$ vào $S_{j-1} - S_j$, có giá trị tuyệt đối không quá $\delta_n n^2$, và có $n^{h-2}$ cách chọn cho các ảnh khác. Vậy $\lvert S_{j-1} - S_j \rvert \le \delta_n n^h$, và $\big\lvert \hom(H, G_n) - p^r n^h \big\rvert \le r \, \delta_n n^h = o(n^h)$.

*(b) kéo theo (c).* Lấy $H = C_4$.

*(c) kéo theo (d).* Đặt $c(u, v) = \lvert N(u) \cap N(v) \rvert$. Mỗi đỉnh $w$ có bậc $d(w)$ là một đỉnh kề chung của $d(w)^2$ cặp có thứ tự. Theo bất đẳng thức Cauchy-Schwarz,
$$ \sum_{u, v} c(u, v) = \sum_w d(w)^2 \ge \frac{1}{n} \Big( \sum_w d(w) \Big)^2 = p^2 n^3 + o(n^3) . $$ {#eq:szrl-codegree-sum}
Theo (c) và @eq:szrl-hom-c4, tổng của tất cả các $c(u, v)^2$ không quá $p^4 n^4 + o(n^4)$. Vậy
$$ \sum_{u, v} \big( c(u, v) - p^2 n \big)^2 = \sum_{u, v} c(u, v)^2 - 2 p^2 n \sum_{u, v} c(u, v) + p^4 n^4 \le o(n^4) . $$
Có $n^2$ cặp. Theo Cauchy-Schwarz, tổng trong (d) không quá $\big( n^2 \cdot o(n^4) \big)^{1/2} = o(n^3)$.

*(d) kéo theo (a).* Trước hết ta chỉ ra rằng hầu hết các bậc đều gần $pn$. Theo (d) và đẳng thức thứ nhất của @eq:szrl-codegree-sum, $\sum_w d(w)^2 = p^2 n^3 + o(n^3)$, và $\sum_w d(w) = p n^2 + o(n^2)$. Vậy
$$ \sum_w \big( d(w) - pn \big)^2 = p^2 n^3 - 2pn \cdot p n^2 + p^2 n^3 + o(n^3) = o(n^3) , $$
và theo Cauchy-Schwarz, $\sum_w \lvert d(w) - pn \rvert = o(n^2)$. Bây giờ cho $X, Y \subseteq V(G_n)$, và với mỗi đỉnh $y$ đặt $f(y) = \lvert N(y) \cap X \rvert - p \lvert X \rvert$. Khi đó
$$ \sum_{y \in V} f(y)^2 = \sum_{u, v \in X} c(u, v) - 2p \lvert X \rvert \sum_{u \in X} d(u) + p^2 \lvert X \rvert^2 n . $$
Tổng thứ nhất là $p^2 n \lvert X \rvert^2 + o(n^3)$ theo (d), và tổng thứ hai là $pn \lvert X \rvert + o(n^2)$. Vậy vế phải là $o(n^3)$, với một sai số không phụ thuộc vào $X$. Do đó
$$ \big\lvert e(X, Y) - p \lvert X \rvert \lvert Y \rvert \big\rvert = \Big\lvert \sum_{y \in Y} f(y) \Big\rvert \le \Big( \lvert Y \rvert \sum_{y \in V} f(y)^2 \Big)^{1/2} = o(n^2) . $$

*(c) kéo theo (e).* Trị riêng lớn nhất không nhỏ hơn bậc trung bình (@thm:gmx-degree-bounds), nên $\lambda_1 \ge pn + o(n)$. Theo (c) và @eq:szrl-hom-c4, $\lambda_1^4 \le p^4 n^4 + o(n^4)$, nên $\lambda_1 = pn + o(n)$. Khi đó $\sum_{i \ge 2} \lambda_i^4 \le p^4 n^4 + o(n^4) - \lambda_1^4 = o(n^4)$, và mỗi $\lvert \lambda_i \rvert$ với $i \ge 2$ là $o(n)$.

*(e) kéo theo (c).* Tổng của tất cả các $\lambda_i^2$ là vết của bình phương của ma trận kề, tức là $2e(G_n) \le n^2$. Nếu $\lvert \lambda_i \rvert \le \mu$ với mọi $i \ge 2$ thì $\hom(C_4, G_n) = \lambda_1^4 + \sum_{i \ge 2} \lambda_i^4 \le \lambda_1^4 + \mu^2 n^2$. Với $\lambda_1 = pn + o(n)$ và $\mu = o(n)$, giá trị này là $p^4 n^4 + o(n^4)$.
:::

Một đồ thị có $2e(G) = d n^2$ luôn có $\hom(C_4, G) \ge \lambda_1^4 \ge d^4 n^4$. Vậy, sai khác một sai số nhỏ, các dãy tựa ngẫu nhiên có số chu trình 4 đỉnh nhỏ nhất có thể đối với mật độ của chúng.

::: example ex:szrl-random-graph (Đồ thị ngẫu nhiên là tựa ngẫu nhiên)
Cho mỗi cặp trong $n$ đỉnh là một cạnh với xác suất $p$, mọi lựa chọn đều độc lập với nhau. Với $X$ và $Y$ cố định, số $e(X, Y)$ là một tổng theo $\binom{n}{2}$ cặp $\{u, v\}$. Mỗi cạnh được tính 0, 1 hoặc 2 lần. Theo @thm:hoeffding, $e(X, Y)$ khác kỳ vọng của nó ít nhất $\eta n^2$ với xác suất không quá $2 \exp \Big( - \frac{2 \eta^2 n^4}{4 \binom{n}{2}} \Big) \le 2 e^{-\eta^2 n^2}$. Kỳ vọng đó là $p \, \lvert X \rvert \, \lvert Y \rvert - p \, \lvert X \cap Y \rvert$, vì một đỉnh không kề với chính nó. Số hạng cuối không quá $n$. Có $4^n$ cặp $(X, Y)$, và $4^n \cdot 2 e^{-\eta^2 n^2} \to 0$ với mỗi $\eta > 0$ cố định. Vậy với một xác suất dần tới 1, mọi sai số đều không quá $(\eta + \frac{1}{n}) n^2$.
:::

## Đồ thị Paley

Với một số nguyên tố $n \equiv 1 \pmod 4$, đồ thị Paley $P(n)$ có các đỉnh là các thặng dư modulo $n$, và $x$ và $y$ kề nhau nếu $x - y$ là một số chính phương khác 0 (@def:srg-paley-graph).

::: proposition prop:szrl-paley (Đồ thị Paley là tựa ngẫu nhiên)
Các đồ thị Paley $P(n)$, với các số nguyên tố $n \equiv 1 \pmod 4$, là tựa ngẫu nhiên với mật độ $\frac{1}{2}$.
:::

::: proof
Theo @thm:srg-paley, mỗi đỉnh có bậc $\frac{n-1}{2}$, hai đỉnh kề nhau có $\frac{n - 5}{4}$ đỉnh kề chung, và hai đỉnh khác nhau không kề nhau có $\frac{n-1}{4}$ đỉnh kề chung. Vậy $2e = \frac{n(n-1)}{2} = \frac{1}{2} n^2 + o(n^2)$. Trong tổng của (d) với $p = \frac{1}{2}$, các số hạng có $u \ne v$ không quá $\frac{5}{4}$, và $n$ số hạng còn lại không quá $\frac{n}{4}$. Tổng này không quá $\frac{5}{4} n^2 + \frac{1}{4} n^2 = o(n^3)$.
:::

Vậy cả năm tính chất đều đúng với các đồ thị Paley. Chẳng hạn, tính chất (b) cho tam giác nói rằng $P(n)$ có khoảng $\frac{1}{6} \cdot \frac{n^3}{8}$ tam giác. Còn tính chất (a) là một phát biểu về các số: nếu $X$ và $Y$ là các tập thặng dư lớn thì khoảng một nửa số hiệu $x - y$ là số chính phương.

::: example ex:szrl-paley-13 (Đồ thị Paley với 13 đỉnh)
Các số chính phương khác 0 modulo 13 là $1, 3, 4, 9, 10, 12$. Mỗi đỉnh có 6 đỉnh kề, hai đỉnh kề nhau có 2 đỉnh kề chung, và các cặp khác có 3 đỉnh kề chung. Với $u$ cố định, có một đỉnh $v = u$ với 6 đỉnh kề chung, sáu đỉnh với 2 và sáu đỉnh với 3. Vậy theo @eq:szrl-hom-c4
$$ \hom(C_4, P(13)) = 13 \cdot (6^2 + 6 \cdot 2^2 + 6 \cdot 3^2) = 13 \cdot 114 = 1482 . $$
Các trị riêng cho cùng con số đó. Chúng là $6$, một lần, và $\frac{-1 + \sqrt{13}}{2} \approx 1.303$ cùng $\frac{-1 - \sqrt{13}}{2} \approx -2.303$, mỗi số sáu lần (@thm:srg-multiplicities). Bình phương của hai số cuối là $\frac{7 \mp \sqrt{13}}{2}$, và các lũy thừa bậc bốn của chúng có tổng $\frac{2 (49 + 13)}{4} = 31$. Vậy tổng của tất cả các lũy thừa bậc bốn là $6^4 + 6 \cdot 31 = 1296 + 186 = 1482$.

Cận dưới $d^4 n^4$ cho mật độ này là $6^4 = 1296$.
:::

Với $n$ tổng quát, cùng phép tính đó cho các trị riêng $\frac{n-1}{2}$ và $\frac{-1 \pm \sqrt{n}}{2}$. Loại thứ hai có cấp $\sqrt{n}$, nhỏ hơn nhiều so với cận $o(n)$ của (e).

::: pitfall pit:szrl-edges-needed (Số cạnh là một phần của định lý)
Giả thiết $2 e(G_n) = p n^2 + o(n^2)$ là một phần của định lý. Tính chất (c) với $p = \frac{1}{2}$ đúng với các đồ thị không có cạnh nào, nhưng chúng không tựa ngẫu nhiên với mật độ $\frac{1}{2}$. Với các đồ thị có $o(n^2)$ cạnh, định lý đúng với $p = 0$ và không cho biết gì: khi đó cả năm tính chất đều đúng vì những lý do tầm thường.
:::

Cho $\varepsilon > 0$ cố định. Nếu các $G_n$ là tựa ngẫu nhiên thì với $n$ lớn, cặp $(V, V)$ là $\varepsilon$-chính quy: với $\lvert X \rvert, \lvert Y \rvert \ge \varepsilon n$, sai số $o(n^2)$ trong $e(X, Y)$ là một sai số $o(1)$ trong mật độ.

::: check chk:szrl-quasirandom
1. Tìm $\hom(K_2, G)$ và $\hom(K_3, G)$ với một đồ thị có $m$ cạnh và $t$ tam giác.
2. Các đồ thị hai phía đầy đủ $K_{n,n}$ với $2n$ đỉnh có mật độ $d(V, V) = \frac{1}{2}$. Trong các tính chất (a), (c) và (e), những tính chất nào sai? Kiểm tra trực tiếp từng tính chất.
3. Chứng minh rằng (d) kéo theo (a) dùng số cạnh ở chỗ nào?
:::
