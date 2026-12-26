---
title: "Lời giải"
source: content/P5-information-theory/03-entropy-inequalities/solutions.md
source_hash: "c71ba5b0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:shea-opening
1. Ta có $\sqrt{5 \cdot 5 \cdot 5} = 11.18$, nên tập có nhiều nhất 11 điểm.
2. Lấy $(0, 0, 0)$ và sáu điểm $(\pm 1, 0, 0)$, $(0, \pm 1, 0)$, $(0, 0, \pm 1)$. Mỗi hình chiếu là một hình chữ thập phẳng có 5 điểm.
3. Mọi điểm của $A$ có cùng $x$ và cùng $y$. Vậy một điểm được xác định bởi độ cao $z$ của nó, và cả hai hình chiếu kia đều có $|A|$ điểm. Cận là $\sqrt{1 \cdot |A| \cdot |A|} = |A|$, và cận này là chính xác.
:::

::: answer chk:shea-submodular
1. Ta có $H(X_\emptyset) = 0$, ba tập có một phần tử có entropy 1, còn các cặp và bộ ba có entropy 2. Với hai cặp khác nhau, hiệu là $2 + 2 - 2 - 1 = 1$. Với $\{i\}$ và cặp gồm hai phần tử còn lại, hiệu là $1 + 2 - 2 - 0 = 1$. Với hai tập khác nhau có một phần tử, hiệu là $1 + 1 - 2 - 0 = 0$. Trong mọi trường hợp khác, một tập nằm trong tập kia, và hiệu bằng 0.
2. Dùng phần 2 với $S = \{1, 2\}$ và $T = \{2, 3\}$.
3. Có, nếu các biến có chỉ số thuộc $T \setminus S$ là các hàm của $X_S$. Một ví dụ là $X_1 = X_2$ với $S = \{1\}$ và $T = \{1, 2\}$.
:::

::: answer chk:shea-han
1. Ta có $3 H(X_1, \ldots, X_4) \le 4 \cdot 3$, nên entropy không vượt quá 4. Bốn bit cân đối độc lập có entropy này.
2. Mỗi biến có entropy 1. Các cặp có entropy 1, 2 và 2, và bộ ba có entropy 2. Vậy $h_1 = 1$, $h_2 = \frac12 \cdot \frac53 = \frac56$ và $h_3 = \frac23$. Từ phía kia, $H(X_1 \mid X_2, X_3) = H(X_2 \mid X_1, X_3) = 0$ và $H(X_3 \mid X_1, X_2) = 1$, nên $g_1 = \frac13$. Một cặp khi biết biến thứ ba có entropy $2 - 1 = 1$ trong cả ba trường hợp, nên $g_2 = \frac12$. Cuối cùng, $g_3 = \frac23$.
3. Đẳng thức $h_1 = h_n$ nói rằng $\sum_i H(X_i) = H(X_1, \ldots, X_n)$. Theo @cor:entr-subadditivity, các biến độc lập.
:::

::: answer chk:shea-shearer
1. Chứng minh dùng việc này khi một chỉ số nằm trong nhiều hơn $t$ tập. Với $\{1, 2\}$, $\{1\}$ và $t = 1$, chỉ số 1 xuất hiện hai lần. Cận là $H(X_1, X_2) + H(X_1)$, và cận này lớn hơn $H(X_1, X_2)$ một lượng là $H(X_1)$.
2. Mỗi chỉ số nằm trong 2 tập. Vậy $|A|^2 \le 4^5$ và $|A| \le 32$. Tập $\{0, 1\}^5$ có 32 điểm, và mỗi hình chiếu lên hai tọa độ có 4 điểm.
3. Chỉ số 3 có tổng trọng số $w_{13} + w_{23} = 0 < 1$. Cặp $(X_1, X_2)$ không nói gì về $X_3$.
:::

::: answer chk:shea-triangles
1. Gọi 1 là đỉnh của tam giác nằm trên cạnh thêm vào. Đầu mút kia của cạnh thêm vào chỉ nằm trên cạnh này, nên cạnh này cần trọng số 1. Các đỉnh 2 và 3 của tam giác cần tổng ít nhất là 1 từ các cạnh của tam giác, vì cộng hai điều kiện của chúng ta được $2 w_{23} + w_{12} + w_{13} \ge 2$, và do đó $w_{12} + w_{13} + w_{23} \ge 1$. Trọng số 1 trên cạnh nối hai đỉnh này là đủ. Vậy $\rho = 2$, và cận là $(2m)^2$.
2. Một đỉnh không nằm trên cạnh nào có thể được đưa đến bất kỳ đỉnh nào của $G$. Khi đó số đồng cấu phụ thuộc vào số đỉnh của $G$, và $m$ không cho cận nào cho số đỉnh này. Ngoài ra, khi đó không có phủ nào.
3. Có 2 đồng cấu. Ảnh của đỉnh thứ nhất có thể được chọn theo 2 cách, và sau đó ảnh của các đỉnh còn lại luân phiên nhau. Cận là $(2 \cdot 1)^2 = 4$.
:::

::: answer chk:shea-kahn
1. Với $d = 1$, đồ thị gồm $\frac N2$ cạnh rời nhau. Mỗi cạnh có 3 tập độc lập, nên $i(G) = 3^{N/2}$, và đây chính là cận.
2. Ta có $N(v) = A$ với mỗi $v \in B$. Tập $I \cap A$ rỗng với $2^d$ trong số $2^{d+1} - 1$ tập độc lập, nên $q_v = \frac{2^d}{2^{d+1} - 1}$. Đây là niềm tin trong bất đẳng thức Gibbs. Mọi tập $N(v)$ đều bằng $A$, nên bất đẳng thức Shearer là một đẳng thức. Nếu $I \cap A$ khác rỗng, thì tập này có phân phối đều trên $2^d - 1$ tập con còn lại. Nếu tập này rỗng, thì $d$ bit của $I \cap B$ cân đối và độc lập.
3. Tính chất đó sẽ cho $H(I \cap A) \le \sum_{a \in A} H(\text{bit } a \in I) \le \frac N2$. Cùng với $H(I \cap B \mid I \cap A) \le \frac N2$, ta chỉ được $i(G) \le 2^N$, và điều này không có gì mới.
:::

::: answer chk:shea-bregman
1. Cận là $6^{1/3} \cdot 2^{1/2} \cdot 1 = 2.57$. Hàng 3 phải chiếm cột 3, và các hàng 1 và 2 chia nhau các cột 1 và 2 theo hai cách. Vậy có 2 cặp ghép hoàn hảo.
2. Cột $\sigma(i)$ kề với hàng $i$, và không hàng nào đứng trước $i$ đã chiếm cột này.
3. Với một $\tau$ cố định, hàng đầu tiên luôn có $N_i = r_i$. Vậy nói chung $N_i$ không có phân phối đều. Phân phối đều đến từ thứ tự ngẫu nhiên, với một $\sigma$ cố định.
:::

::: answer chk:shea-sums
1. Tập $\{0, 4\}$ là một nhóm con modulo 8, nên $d(X, X) = 0$. Trong các số nguyên, hiệu có các giá trị $-4, 0, 4$ với các xác suất $\frac14, \frac12, \frac14$. Vậy $d(X, X) = 1.5 - 1 = 0.5$.
2. Hiệu $X - Y$ có entropy bằng entropy của $X$, và $H(Y) = 0$. Vậy $d(X, Y) = \frac12 H(X)$.
3. Đó là bước $H(U, V) = H(X, Z) + H(Y)$. Nếu $Y$ phụ thuộc vào $(X, Z)$, thì bộ ba có entropy nhỏ hơn.
:::

::: answer chk:shea-beyond
1. Ta có $a = 1$, $b = 2$, $c = 2.5$. Vậy $H(U) = c - b = 0.5$, $H(V) = c - a = 1.5$ và $H(W) = a + b - c = 0.5$. Lấy một đồng xu có $h(p) = 0.5$ cho $U$ và một đồng xu khác như vậy cho $W$, còn cho $V$ thì lấy một bit cân đối cùng với một đồng xu thứ ba như vậy.
2. Có. Cả hai vế là các tổng của các giá trị của $f$ với các hệ số cố định, nên cả hai được chia cho 2, và $1 \le \frac12$ là sai.
3. Bất đẳng thức đó đúng với $f$, vì $f$ dưới môđun. Vậy đó không thể là bất đẳng thức Zhang và Yeung, cũng không thể là bất đẳng thức nào khác mà $f$ vi phạm.
:::

## Bài tập

::: solution exr:shea-ball
*Phần 1.* Với $R^2 = 2$, các điểm có nhiều nhất hai tọa độ khác 0, với các giá trị $\pm 1$. Có $1 + 6 + 12 = 19$ điểm. Một hình chiếu gồm các điểm $(x, y)$ có $x^2 + y^2 \le 2$, và có 9 điểm như vậy. Cận là $\sqrt{9^3} = 27$. Với $R^2 = 3$, có thêm 8 điểm $(\pm 1, \pm 1, \pm 1)$, và $A$ có 27 điểm. Các hình chiếu vẫn có 9 điểm. Lúc này $A$ là hình hộp $\{-1, 0, 1\}^3$, và cận là chính xác.

*Phần 2.* Quanh mỗi điểm của $A$, đặt một hình lập phương cạnh 1 nhận điểm đó làm tâm. Một điểm của hình lập phương cách tâm không quá $\frac{\sqrt3}2 < 1$. Vậy các hình lập phương nằm trong hình cầu bán kính $R + 1$, và phủ hình cầu bán kính $R - 1$. Tổng thể tích của chúng là $|A|$. Do đó
$$ \tfrac43 \pi (R - 1)^3 \le |A| \le \tfrac43 \pi (R + 1)^3 , $$
và $|A| / R^3 \to \frac43 \pi$. Tương tự, mỗi hình chiếu là tập các điểm nguyên của một hình tròn trong mặt phẳng, và có $|A_{12}| / R^2 \to \pi$. Cận chia cho $R^3$ tiến tới $\pi^{3/2}$. Thương tiến tới $\frac43 \pi / \pi^{3/2} = \frac4{3 \sqrt \pi} = 0.752$.
:::

::: solution exr:shea-equal-bits
*Phần 1.* Mọi danh sách khác rỗng đều có entropy 1. Vế trái của bất đẳng thức Han là $2 \cdot 1 = 2$, và vế phải là 3. Ta có $h_k = \frac1k$, tức là $1, \frac12, \frac13$. Nếu biết ít nhất một trong các bit, thì không còn gì để biết, nên $g_1 = g_2 = 0$, và $g_3 = \frac13$.

*Phần 2.* Dấu bằng xảy ra khi và chỉ khi các biến độc lập. Nếu các biến độc lập, thì mọi entropy là tổng của các entropy của từng biến, và cả hai vế bằng $2(H(X_1) + H(X_2) + H(X_3))$. Bây giờ giả sử dấu bằng xảy ra. Chứng minh của @thm:shea-han cộng một bất đẳng thức cho mỗi $i$, nên mỗi bất đẳng thức đó là một đẳng thức. Với $i = 1$, đó là $H(X_1, X_2, X_3) = H(X_1) + H(X_2, X_3)$, và $X_1$ độc lập với cặp $(X_2, X_3)$. Bất đẳng thức Han không thay đổi nếu ta đánh số các biến theo cách khác. Vậy $X_2$ cũng độc lập với $(X_1, X_3)$. Nói riêng, $H(X_2, X_3) = H(X_2) + H(X_3)$, và entropy của bộ ba là tổng của ba entropy của từng biến. Theo @cor:entr-subadditivity, các biến độc lập.
:::

::: solution exr:shea-family
*Phần 1.* Các tập là $\{1, 2, 3\}$, $\{3, 4, 5\}$, $\{1, 4\}$ và $\{2, 5\}$. Mỗi chỉ số nằm trong đúng hai tập trong số đó. Vậy $2 H(X_1, \ldots, X_5) \le 3 + 3 + 2 + 2 = 10$, và entropy không vượt quá 5. Năm bit cân đối độc lập đạt được cận này.

*Phần 2.* Gọi $w_1, w_2, w_3$ là các trọng số của $\{1, 2, 3\}$, $\{3, 4, 5\}$ và $\{1, 4\}$. Chỉ số 2 chỉ nằm trong tập thứ nhất, nên $w_1 \ge 1$. Chỉ số 5 chỉ nằm trong tập thứ hai, nên $w_2 \ge 1$. Với $w_1 = w_2 = 1$ và $w_3 = 0$, mọi điều kiện đều được thỏa mãn. Vậy cận tốt nhất là $H \le 3 + 3 = 6$. Để đạt được cận này, cho $X_3$ là hằng số, cho $X_1$ và $X_4$ là các bit cân đối, và cho $X_2$ và $X_5$ là các cặp bit cân đối, tất cả đều độc lập. Khi đó ba điều kiện xảy ra với dấu bằng, và tổng cộng là 6.
:::

::: solution exr:shea-hundred-edges
Cận là $\frac{\sqrt2}3 \cdot 1000 = 471.4$, nên có nhiều nhất 471 tam giác. Đồ thị $K_{14}$ có $\binom{14}2 = 91$ cạnh và $\binom{14}3 = 364$ tam giác. Thêm một đỉnh và nối đỉnh này với 9 đỉnh của $K_{14}$. Bây giờ có 100 cạnh. Mỗi cặp trong 9 đỉnh kề này cho một tam giác mới, và có $\binom92 = 36$ cặp. Tổng cộng có 400 tam giác.
:::

::: solution exr:shea-loomis-whitney
*Phần 1.* Đặt $\ell_i = |I_i|$. Hình chiếu bỏ tọa độ $i$ có $\prod_{j \ne i} \ell_j$ điểm. Trong tích theo mọi $i$, mỗi $\ell_j$ xuất hiện $d - 1$ lần. Vậy vế phải là $(\ell_1 \cdots \ell_d)^{d-1} = |A|^{d-1}$.

*Phần 2.* Gọi $A_i$ là hình chiếu của $A$ khi bỏ tọa độ $i$. Mỗi điểm của $A_i$ ứng với một đường thẳng theo hướng $i$ có gặp $A$. Ô cao nhất và ô thấp nhất của $A$ trên đường thẳng này, mỗi ô có một mặt tự do theo hướng $i$. Vậy có ít nhất $2 \sum_i |A_i|$ mặt tự do. Hàm lôgarit lõm, nên theo @prop:jensen-finite, lôgarit của một trung bình ít nhất bằng trung bình của các lôgarit:
$$ \frac1d \sum_{i=1}^d |A_i| \ge \left( \prod_{i=1}^d |A_i| \right)^{1/d} \ge |A|^{(d-1)/d} . $$
Bước thứ hai là bất đẳng thức Loomis và Whitney. Nhân với $2d$.

*Phần 3.* Cận là $6 \cdot 27^{2/3} = 54$. Hình lập phương cạnh 3 có $6 \cdot 9 = 54$ mặt tự do. Vậy số nhỏ nhất là 54.
:::

::: solution exr:shea-three-sums
*Phần 1.* Gọi $T$ là tập các bộ ba được chọn. Các tổng khác nhau có các bộ ba khác nhau, nên $|T| = |A + B + C|$. Ta khẳng định rằng $|T_{12}| \le |A + B|$, $|T_{13}| \le |A + C|$ và $|T_{23}| \le |B + C|$. Khi đó @cor:shea-projections cho $|T|^2 \le |T_{12}| \, |T_{13}| \, |T_{23}|$ và cho kết quả cần chứng minh.

Với khẳng định thứ nhất, ta chỉ ra rằng ánh xạ $(a, b) \mapsto a + b$ là đơn ánh trên $T_{12}$. Cho $(a, b, c)$ và $(a', b', c')$ thuộc $T$ với $a + b = a' + b'$. Bộ ba $(a', b', c)$ có cùng tổng với $(a, b, c)$, và $(a, b, c)$ là bộ ba đầu tiên có tổng này. Vậy $(a, b)$ không đứng sau $(a', b')$. Đổi vai trò của hai bộ ba, ta thấy $(a', b')$ không đứng sau $(a, b)$. Do đó hai cặp bằng nhau.

Hai khẳng định còn lại có cùng chứng minh. Nếu $a + c = a' + c'$, ta so sánh $(a, b, c)$ với $(a', b, c')$. Bộ ba thứ nhất không đứng sau bộ ba thứ hai, nên $a$ không đứng sau $a'$. Theo tính đối xứng, $a = a'$, và khi đó $c = c'$. Nếu $b + c = b' + c'$, ta so sánh $(a, b, c)$ với $(a, b', c')$.

*Phần 2.* Ta làm việc trong $\mathbb{Z}^3$. Cho $A$, $B$ và $C$ có 2, 3 và 4 điểm, mỗi tập nằm trên một trục tọa độ riêng. Khi đó $A + B + C$ là một hình hộp có 24 điểm, và ba tổng còn lại có 6, 8 và 12 điểm. Đây là @ex:shea-box, và $24^2 = 6 \cdot 8 \cdot 12$.
:::

::: solution exr:shea-dual
*Phần 1.* Đặt $a_i = H(X_i \mid X_1, \ldots, X_{i-1})$. Khai triển $H(X_S \mid X_{[n] \setminus S})$ bằng quy tắc dây chuyền theo thứ tự của các chỉ số. Số hạng của $i \in S$ có điều kiện là $X_{[n] \setminus S}$ cùng với $X_{S \cap [i-1]}$. Điều kiện này chứa toàn bộ $X_{[i-1]}$, nên số hạng không vượt quá $a_i$. Do đó
$$ \sum_{j=1}^m H(X_{S_j} \mid X_{[n] \setminus S_j}) \le \sum_{j=1}^m \sum_{i \in S_j} a_i \le t \sum_{i=1}^n a_i = t \, H(X_1, \ldots, X_n) . $$
Bước thứ hai dùng $a_i \ge 0$ và việc $i$ nằm trong nhiều nhất $t$ tập.

*Phần 2.* Bộ ba có entropy 2, và một biến có entropy 1. Vậy mỗi cặp khi biết biến thứ ba có entropy 1, và tổng là 3. Với $t = 2$, vế phải là 4.

*Phần 3.* Lấy mọi tập có $k$ phần tử. Mỗi $i$ nằm trong $t = \binom{n-1}{k-1}$ tập trong số đó. Vế trái là $k \binom nk g_k$. Vì $k \binom nk = n \binom{n-1}{k-1}$, ta được $g_k \le \frac1n H(X_1, \ldots, X_n) = g_n$.
:::

::: solution exr:shea-cube-boundary
*Phần 1.* Cho $X$ có phân phối đều trên $A$, nên $H(X) = \log |A|$. Cố định $i$. Nếu biết $X_{\setminus i}$, thì có thể có một hoặc hai từ của $A$. Nếu có thể có hai từ, thì $X_i$ là một bit cân đối, và nếu chỉ có thể có một từ, thì giá trị của $X_i$ là chắc chắn. Vậy $H(X_i \mid X_{\setminus i})$ là xác suất để từ $X$ sau khi đổi bit $i$ vẫn thuộc $A$. Các từ của $A$ mà sau khi đổi như vậy không còn thuộc $A$ tương ứng với các cạnh của $\partial A$ theo hướng $i$. Gọi $b_i$ là số các từ này. Khi đó
$$ H(X_i \mid X_{\setminus i}) = 1 - \frac{b_i}{|A|} , \qquad \sum_{i=1}^n H(X_i \mid X_{\setminus i}) = n - \frac{|\partial A|}{|A|} . $$
Số đầu tiên trong @thm:shea-han-averages thỏa mãn $g_1 \le g_n$. Điều này nói rằng tổng không vượt quá $H(X) = \log |A|$. Vậy $|\partial A| \ge |A| (n - \log |A|)$.

*Phần 2.* Nếu $r$ bit được cố định, thì $|A| = 2^{n - r}$. Một từ của $A$ ra khỏi $A$ khi và chỉ khi một trong $r$ bit cố định bị đổi. Vậy $|\partial A| = r |A|$, và $\log \frac{2^n}{|A|} = r$.
:::

::: solution exr:shea-triangle-families
*Phần 1.* Trong ba đỉnh của một tam giác có hai đỉnh thuộc cùng một phần, nên mỗi tam giác có một cạnh trong $E_0$. Do đó $G \cap E_0$ và $G' \cap E_0$ có một phần tử chung với mọi $G, G' \in \mathcal{F}$. Vậy với một tập $D \subseteq E_0$, hai tập $D$ và $E_0 \setminus D$ không cùng xuất hiện. Các tập con của $E_0$, với số lượng $2^{|E_0|}$, tạo thành $2^{|E_0| - 1}$ cặp như vậy, và mỗi cặp có nhiều nhất một tập xuất hiện.

*Phần 2.* Xem $G$ là một vectơ gồm $N = \binom n2$ bit, mỗi cặp đỉnh một bit. Mọi cách chia có cùng số $s = |E_0|$. Gọi $M$ là số cách chia. Theo tính đối xứng, mỗi cặp đỉnh nằm trong tập $E_0$ của cùng một số $t$ cách chia. Đếm theo hai cách cho $t N = M s$. Nếu $\mathcal{F}$ khác rỗng, @cor:shea-projections và phần 1 cho
$$ |\mathcal{F}|^t \le \left( 2^{s-1} \right)^M , \qquad \log |\mathcal{F}| \le \frac{M (s - 1)}t = \frac{N (s - 1)}s = N - \frac Ns . $$
Ta chỉ ra rằng $\frac Ns \ge 2$. Với $n = 2k$, ta có $N = k (2k - 1)$ và $s = 2 \binom k2 = k (k - 1)$ với $k \ge 2$, nên $\frac Ns = 2 + \frac1{k-1}$. Với $n = 2k + 1$, ta có $N = k (2k + 1)$ và $s = \binom k2 + \binom{k+1}2 = k^2$, nên $\frac Ns = 2 + \frac1k$.

*Phần 3.* Lấy mọi đồ thị chứa tam giác có các đỉnh 1, 2 và 3. Còn lại $\binom n2 - 3$ cặp đỉnh được tự do. Ellis, Filmus và Friedgut chứng minh rằng không họ nào lớn hơn [@galvin2014]. Vậy cận của phần 2 cũng chỉ lớn hơn giá trị đúng không quá 2 lần.
:::

::: solution exr:shea-derangements
*Phần 1.* Các cặp ghép hoàn hảo của $K_{n,n}$ là tất cả $n!$ song ánh. Mọi bậc đều bằng $n$, và cận là $(n!)^{n/n} = n!$.

*Phần 2.* Đánh số các đỉnh sao cho các cặp bị bỏ đi là các cặp $(i, i)$. Các cặp ghép hoàn hảo của phần còn lại là các hoán vị không có điểm bất động. Số các hoán vị này là $D_n$ (@thm:derangement-count). Mọi bậc đều bằng $n - 1$, nên cận là $((n-1)!)^{n/(n-1)}$. Với $n = 4$, ta có $D_4 = 9$, và cận là $6^{4/3} = 10.90$.

*Phần 3.* Theo @prop:ie-derangement-limit, $\frac{D_n}{n!} \to \frac1e$. Cận chia cho $n!$ là
$$ \frac{(n-1)! \cdot ((n-1)!)^{1/(n-1)}}{n!} = \frac{((n-1)!)^{1/(n-1)}}n . $$
Đặt $k = n - 1$. So sánh $\ln k! = \sum_{j \le k} \ln j$ với tích phân của $\ln x$. Vì hàm $\ln$ tăng, tổng nằm giữa $k \ln k - k$ và $k \ln k - k + \ln k + 1$. Vậy $\frac1k \ln k! - \ln k \to -1$, và $(k!)^{1/k} / k \to \frac1e$. Ngoài ra $\frac k{k+1} \to 1$. Do đó cận chia cho $n!$ cũng tiến tới $\frac1e$, và thương tiến tới 1.
:::

::: solution exr:shea-four-cycles
*Phần 1.* Đồ thị $C_4$ có bốn đỉnh bậc 2, nên $\rho(C_4) = 2$ theo @ex:shea-covers. Đồ thị này có 8 phép đẳng cấu đến chính nó: đỉnh thứ nhất có thể đi đến 4 chỗ, và sau đó có 2 chiều. Vậy có nhiều nhất $\frac{(2m)^2}8 = \frac{m^2}2$ bản sao.

*Phần 2.* Trong $K_n$, mỗi tập gồm 4 đỉnh mang 3 chu trình, nên có $3 \binom n4 = \frac18 n (n-1)(n-2)(n-3)$ chu trình. Với $m = \frac12 n (n - 1)$, cận là $\frac18 n^2 (n-1)^2$. Thương là $\frac{(n-2)(n-3)}{n (n-1)}$, và tiến tới 1.

*Phần 3.* Một chu trình độ dài 4 có hai cặp cạnh đối. Hai cạnh $\{a, b\}$ và $\{c, d\}$ không có đỉnh chung là hai cạnh đối trong nhiều nhất hai chu trình độ dài 4: hai cạnh còn lại là $bc$ và $da$, hoặc là $bd$ và $ca$. Vậy hai lần số chu trình độ dài 4 không vượt quá $2 \binom m2$, và có nhiều nhất $\binom m2 = \frac{m (m - 1)}2$ chu trình như vậy.
:::

::: solution exr:shea-sum-entropy
*Phần 1.* Tổng là một hàm của cặp, nên $H(X + Y) \le H(X, Y) \le H(X) + H(Y)$. Bước thứ hai là một đẳng thức khi và chỉ khi $X$ và $Y$ độc lập. Bước thứ nhất là một đẳng thức khi và chỉ khi cặp là một hàm của tổng (@prop:entr-functions). Vậy dấu bằng xảy ra khi và chỉ khi $X$ và $Y$ độc lập và mọi tổng $x + y$ của các giá trị có xác suất dương đều khác nhau. Một ví dụ là $X \in \{0, 1\}$ và $Y \in \{0, 2\}$.

*Phần 2.* Cho $X$ là một bit cân đối trong các số nguyên và $Y = -X$. Khi đó chắc chắn $X + Y = 0$, và $H(X + Y) = 0 < 1 = H(X)$.

*Phần 3.* Nếu biết $Y = y$, thì $X + Y$ có entropy bằng entropy của $X$. Vậy $H(X + Y \mid Y) = H(X)$, và $H(X + Y) = H(X)$ khi và chỉ khi $X + Y$ độc lập với $Y$, theo phần 1 của @thm:entr-conditioning. Dưới điều kiện $Y = y$, tổng nhận giá trị $s$ với xác suất $p(s - y)$. Tính độc lập nói rằng $p(s - y) = p(s - y')$ với mọi $s$ và mọi giá trị $y, y'$ của $Y$. Viết $x = s - y$. Khi đó $s - y' = x + y - y'$, và đây là điều kiện trong bài tập.
:::

::: solution exr:shea-paths
*Phần 1.* Có $2m$ cặp có thứ tự các đỉnh kề nhau. Cho $(X_1, X_2)$ có phân phối đều trên các cặp này. Khi đó $X_1$ nhận giá trị $v$ với xác suất $\deg(v)/(2m)$, và $X_2$ cũng vậy. Khi biết $X_1$ và $X_2$, cho $X_0$ là một đỉnh kề của $X_1$ được chọn đều, và cho $X_3$ là một đỉnh kề của $X_2$ được chọn đều, sao cho $X_0$ chỉ phụ thuộc vào $X_1$ và $X_3$ chỉ phụ thuộc vào $X_2$. Cặp $(X_1, X_0)$ nhận giá trị $(v, u)$ với xác suất $\frac{\deg(v)}{2m} \cdot \frac1{\deg(v)} = \frac1{2m}$. Vậy cặp này có phân phối đều trên $2m$ cặp, và $(X_2, X_3)$ cũng vậy. Do đó
$$ H(X_0 \mid X_1) = \log(2m) - H(X_1) , \qquad H(X_3 \mid X_2) = \log(2m) - H(X_2) . $$
Quy tắc dây chuyền cho
$$ H(X_0, X_1, X_2, X_3) = H(X_1, X_2) + H(X_0 \mid X_1) + H(X_3 \mid X_2) = 3 \log(2m) - H(X_1) - H(X_2) . $$
Cả $H(X_1)$ và $H(X_2)$ đều không vượt quá $\log n$. Danh sách $(X_0, \ldots, X_3)$ là một hành trình, nên entropy của danh sách không vượt quá lôgarit của số hành trình. Vậy số hành trình ít nhất là $\frac{(2m)^3}{n^2}$.

*Phần 2.* Bắt đầu với một cặp kề nhau $(X_0, X_1)$ có phân phối đều, và cho mỗi đỉnh tiếp theo $X_{i+1}$ là một đỉnh kề của $X_i$ được chọn đều, chỉ phụ thuộc vào $X_i$. Theo phép tính ở trên, mỗi cặp $(X_i, X_{i+1})$ có phân phối đều trên $2m$ cặp. Vậy entropy của hành trình là $k \log(2m) - H(X_1) - \cdots - H(X_{k-1})$, và có ít nhất $\frac{(2m)^k}{n^{k-1}}$ hành trình. Nếu mọi bậc đều bằng $r$, thì $2m = n r$, và cận là $n r^k$. Đây đúng là số hành trình: có $n$ lựa chọn cho $x_0$ và $r$ lựa chọn cho mỗi bước.

*Phần 3.* Các đỉnh có các bậc $1, 2, 2, 1$. Số hành trình có một bước xuất phát từ mỗi đỉnh là $1, 2, 2, 1$. Với hai bước, các số là $2, 3, 3, 2$, vì ta cộng các số tại các đỉnh kề, và với ba bước, các số là $3, 5, 5, 3$. Vậy có 16 hành trình có 3 bước. Cận dưới là $\frac{8 \cdot 27}{16} = 13.5$. Một hành trình có 3 bước là một đồng cấu từ đường đi có ba cạnh, và $\rho = 2$ theo @ex:shea-covers. Vậy cận trên là $6^2 = 36$.
:::

::: solution exr:shea-kahn-weights
Ta dùng bất đẳng thức Gibbs ở dạng sau: nếu $r$ là một phân phối và $w > 0$ là các trọng số có tổng $W$, thì $\sum_x r(x) \log \frac{w(x)}{r(x)} \le \log W$. Đó là @lem:entr-gibbs với niềm tin $\frac wW$. Dấu bằng xảy ra khi và chỉ khi $r = \frac wW$.

Đặt $Z = \sum_I \lambda^{|I|}$, và cho $I$ có phân phối $\lambda^{|I|}/Z$. Khi đó $H(I) = \log Z - \mathbb{E}|I| \log \lambda$. Cho $A$, $B$, $N(v)$ và $q_v$ như trong chứng minh của @thm:shea-kahn. Vậy
$$ \log Z = \left( H(I \cap A) + \mathbb{E}|I \cap A| \log \lambda \right) + \left( H(I \cap B \mid I \cap A) + \mathbb{E}|I \cap B| \log \lambda \right) . $$

*Ngoặc thứ hai.* Theo tính cộng tính dưới có điều kiện, biểu thức này không vượt quá một tổng theo $v \in B$. Nếu một đỉnh kề của $v$ thuộc $I$, thì $v$ đóng góp 0. Nếu không có đỉnh kề nào của $v$ thuộc $I$, gọi $p$ là xác suất để $v \in I$ dưới điều kiện này. Khi đó $v$ đóng góp $h(p) + p \log \lambda$, và số này không vượt quá $\log(1 + \lambda)$ theo bất đẳng thức Gibbs với các trọng số $\lambda$ và 1. Vậy ngoặc thứ hai không vượt quá $\sum_{v \in B} q_v \log(1 + \lambda)$.

*Ngoặc thứ nhất.* Mỗi $a \in A$ nằm trong đúng $d$ tập trong các tập $N(v)$. Vậy $\mathbb{E}|I \cap A| = \frac1d \sum_v \mathbb{E}|I \cap N(v)|$, và cùng với bất đẳng thức Shearer, ngoặc thứ nhất không vượt quá
$$ \frac1d \sum_{v \in B} \left( H(I \cap N(v)) + \mathbb{E}|I \cap N(v)| \log \lambda \right) = \frac1d \sum_{v \in B} \sum_{T \subseteq N(v)} r_v(T) \log \frac{\lambda^{|T|}}{r_v(T)} , $$
trong đó $r_v$ là phân phối của $I \cap N(v)$. Các số hạng có $r_v(T) = 0$ được bỏ đi.

*Gộp lại.* Ta có $q_v = r_v(\emptyset)$. Chuyển số hạng $q_v \log(1 + \lambda) = \frac1d q_v \log(1 + \lambda)^d$ vào tổng theo $T$. Khi đó tập rỗng có trọng số $(1 + \lambda)^d$ thay cho $\lambda^0 = 1$, còn các tập khác giữ trọng số $\lambda^{|T|}$. Tất cả các tập $T \subseteq N(v)$ có tổng $\sum_T \lambda^{|T|} = (1 + \lambda)^d$. Vậy các trọng số mới có tổng $2 (1 + \lambda)^d - 1$. Bất đẳng thức Gibbs cho
$$ \log Z \le \frac1d \cdot \frac N2 \log \left( 2 (1 + \lambda)^d - 1 \right) . $$

*Dấu bằng.* Trong $K_{d,d}$, một tập độc lập là một tập con của một phía, nên $Z = 2 (1 + \lambda)^d - 1$, và đó là cận với $N = 2d$. Với một hợp rời, mỗi vế là tích của các vế tương ứng cho từng phần. Vậy các bản sao rời nhau của $K_{d,d}$ cho đẳng thức. Với $\lambda = 1$, bất đẳng thức là @thm:shea-kahn.
:::

::: solution exr:shea-latin
*Phần 1.* Giả sử $k$ hàng đầu tiên đã được điền, với $0 \le k < n$. Với hàng tiếp theo, ta cần một song ánh từ $n$ cột đến $n$ số, và một cột không được nhận một số đã có trong cột đó. Trong một cột đã có $k$ số khác nhau, nên có $n - k$ số được phép dùng. Các song ánh này là các cặp ghép hoàn hảo của một đồ thị hai phía trong đó $n$ đỉnh của một phía có bậc $r = n - k$. Theo @thm:shea-bregman, có nhiều nhất $(r!)^{n/r}$ song ánh như vậy, dù các hàng đầu tiên được điền thế nào. Nhân theo $k = 0, \ldots, n - 1$. Với $n = 4$, cận là $24 \cdot 6^{4/3} \cdot 2^2 \cdot 1 = 1047$, so với 576.

*Phần 2.* Tích phân của $\ln x$ cho $\ln r! \le r \ln r - r + \ln r + 1$, vì $\ln 1 + \cdots + \ln (r-1) \le \int_1^r \ln x \, dx = r \ln r - r + 1$. Vậy
$$ \frac{\ln L_n}{n^2} \le \frac1n \sum_{r=1}^n \frac{\ln r!}r \le \frac1n \sum_{r=1}^n \left( \ln r - 1 + \frac{\ln r + 1}r \right) . $$
Tổng của các số $\ln r$ là $\ln n! \le n \ln n - n + \ln n + 1$. Tổng của các phân số không vượt quá $(1 + \ln n) \sum_r \frac1r \le (1 + \ln n)^2$. Gộp lại,
$$ \frac{\ln L_n}{n^2} \le \ln n - 2 + \delta_n , \qquad \delta_n = \frac{\ln n + 1 + (1 + \ln n)^2}n , $$
và $\delta_n \to 0$. Nói cách khác, $L_n \le \left( e^{\delta_n} \frac n{e^2} \right)^{n^2}$.
:::

::: solution exr:shea-zhao
*Phần 1.* Mỗi cạnh nối một bản sao $u_1$ với một bản sao $v_2$. Vậy đồ thị là hai phía, và có $2N$ đỉnh. Các đỉnh kề của $u_1$ là các $v_2$ mà $uv$ là một cạnh của $G$, và có $d$ đỉnh như vậy. Với $u_2$ cũng vậy.

*Phần 2.* Lấy $P$ và $Q \setminus P$. Cả hai là các tập con của các tập độc lập.

*Phần 3.* Giả sử $u_1$ và $v_2$ kề nhau, với $u \in P'$ và $v \in Q'$. Khi đó $uv$ là một cạnh của $G$, và $u, v \in W$. Các tập $W_1$ và $W_2$ là độc lập, nên $u$ và $v$ nằm trong hai tập khác nhau. Nếu $u \in W_1$ và $v \in W_2$, thì theo định nghĩa, $u \in P$ và $v \in P$. Nếu $u \in W_2$ và $v \in W_1$, thì theo định nghĩa, $u \in Q$ và $v \in Q$. Cả hai trường hợp đều mâu thuẫn với tính độc lập của $P$ hoặc của $Q$. Vậy các bản sao này tạo thành một tập độc lập.

Bây giờ giả sử tập này được cho trước. Ta biết $P'$ và $Q'$, và $P' \cup Q' = P \cup Q = W$. Vậy ta biết $W$, và do đó biết cách tách đã cố định $W_1, W_2$. Khi đó $P \cap W_1 = P' \cap W_1$ và $P \cap W_2 = Q' \cap W_2$ cho $P$. Tương tự, $Q \cap W_1 = Q' \cap W_1$ và $Q \cap W_2 = P' \cap W_2$ cho $Q$.

*Phần 4.* Theo phần 3, có một đơn ánh từ $i(G)^2$ cặp $(P, Q)$ vào các tập độc lập của $G \times K_2$. Dùng @thm:shea-kahn cho $2N$ đỉnh của $G \times K_2$, ta có
$$ i(G)^2 \le i(G \times K_2) \le \left( 2^{d+1} - 1 \right)^{2N/(2d)} . $$
Lấy căn bậc hai. Chẳng hạn, $G = K_4$ có 5 tập độc lập, còn $K_4 \times K_2$ là đồ thị lập phương với 35 tập độc lập, và $25 \le 35$.
:::

::: solution exr:shea-cubic-list
Một đồ thị như vậy có $k$ đỉnh ở mỗi phía với $k \le 6$, và $k \ge 3$. Đồ thị này được cho bởi một bảng gồm $k \times k$ bit có ba số 1 trong mỗi hàng và mỗi cột. Hai bảng thuộc về hai đồ thị đẳng cấu nếu bảng này trở thành bảng kia nhờ một thứ tự mới của các hàng và của các cột, và có thể thêm một phép đổi chỗ các hàng với các cột. Nếu đồ thị có nhiều thành phần, thì còn có một khả năng nữa là đổi chỗ hai phía của một thành phần. Với $k \le 6$, chỉ có đồ thị gồm hai bản sao rời nhau của $K_{3,3}$ là không liên thông, và khi đó phép đổi chỗ không thay đổi gì.

Hàm `Cubic` trong `examples/P5/shearer` dựng các bảng theo từng hàng và giữ lại một bảng của mỗi lớp. Hàm này tìm được

| số đỉnh | số lớp | các số tập độc lập | cận |
| --- | --- | --- | --- |
| 6 | 1 | 15 | 15 |
| 8 | 1 | 35 | 36.99 |
| 10 | 2 | 84, 83 | 91.23 |
| 12 | 6 | 225, 207, 200, 199, 197, 196 | 225 |

Cận là $15^{N/6}$. Với 6 đỉnh, $K_{3,3}$ đạt được cận này, và với 12 đỉnh, hai bản sao của đồ thị đó đạt được cận. Với 8 và 10 đỉnh, không đồ thị nào là hợp của các bản sao của $K_{3,3}$, và các số lớn nhất vẫn nhỏ hơn cận.
:::

::: solution exr:shea-lean-projections
Gọi `f` là phép chiếu lên hai tọa độ đầu tiên, và gọi `T` là tập các cặp $(p, q)$ gồm các điểm của $A$ có `f p = f q`. Các bước `h1` và `h2` đếm $A$ và `T` theo các thớ của `f`. Ánh xạ trong `h3` đưa $((x, y, z), (x, y, z'))$ đến $((x, z), (y, z'))$, và cặp này xác định mọi tọa độ.

```lean
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic

open Finset

theorem card_sq_le_projections {α β γ : Type*} [DecidableEq α] [DecidableEq β]
    [DecidableEq γ] (A : Finset (α × β × γ)) :
    A.card ^ 2 ≤ (A.image fun p => (p.1, p.2.1)).card *
      (A.image fun p => (p.1, p.2.2)).card *
      (A.image fun p => (p.2.1, p.2.2)).card := by
  let f : α × β × γ → α × β := fun p => (p.1, p.2.1)
  let T := (A ×ˢ A).filter fun t => f t.1 = f t.2
  have h1 : A.card = ∑ b ∈ A.image f, (A.filter fun p => f p = b).card :=
    card_eq_sum_card_image f A
  have h2 : ∑ b ∈ A.image f, (A.filter fun p => f p = b).card ^ 2 = T.card := by
    rw [card_eq_sum_card_fiberwise (f := fun t => f t.1) (t := A.image f)]
    · refine sum_congr rfl fun b _ => ?_
      rw [sq, ← card_product]
      congr 1
      ext ⟨p, q⟩
      simp only [T, mem_product, mem_filter]
      constructor
      · rintro ⟨⟨hp, h⟩, hq, h'⟩
        exact ⟨⟨⟨hp, hq⟩, h.trans h'.symm⟩, h⟩
      · rintro ⟨⟨⟨hp, hq⟩, h⟩, h'⟩
        exact ⟨⟨hp, h'⟩, hq, h.symm.trans h'⟩
    · intro t ht
      have ht' := mem_filter.1 (mem_coe.1 ht)
      exact mem_coe.2 (mem_image_of_mem f (mem_product.1 ht'.1).1)
  have h3 : T.card ≤ ((A.image fun p => (p.1, p.2.2)) ×ˢ
      (A.image fun p => (p.2.1, p.2.2))).card := by
    refine card_le_card_of_injOn
      (fun t => ((t.1.1, t.1.2.2), (t.2.2.1, t.2.2.2))) ?_ ?_
    · intro t ht
      have ht' := mem_product.1 (mem_filter.1 (mem_coe.1 ht)).1
      exact mem_coe.2 (mem_product.2
        ⟨mem_image_of_mem _ ht'.1, mem_image_of_mem _ ht'.2⟩)
    · rintro ⟨⟨x, y, z⟩, ⟨x₁, y₁, z₁⟩⟩ ht ⟨⟨u, v, w⟩, ⟨u₁, v₁, w₁⟩⟩ hs h
      have ht' := (mem_filter.1 (mem_coe.1 ht)).2
      have hs' := (mem_filter.1 (mem_coe.1 hs)).2
      simp only [f, Prod.mk.injEq] at ht' hs' h ⊢
      obtain ⟨⟨h1, h2⟩, h3, h4⟩ := h
      obtain ⟨a1, a2⟩ := ht'
      obtain ⟨b1, b2⟩ := hs'
      subst a1 a2 b1 b2 h1 h2 h3 h4
      simp
  calc A.card ^ 2
      = (∑ b ∈ A.image f, (A.filter fun p => f p = b).card) ^ 2 := by rw [← h1]
    _ ≤ (A.image f).card * ∑ b ∈ A.image f, (A.filter fun p => f p = b).card ^ 2 :=
        sq_sum_le_card_mul_sum_sq
    _ = (A.image f).card * T.card := by rw [h2]
    _ ≤ (A.image f).card * ((A.image fun p => (p.1, p.2.2)) ×ˢ
          (A.image fun p => (p.2.1, p.2.2))).card := Nat.mul_le_mul_left _ h3
    _ = _ := by rw [card_product, mul_assoc]
```
:::
