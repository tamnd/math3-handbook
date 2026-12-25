---
title: "Các họ đóng với phép hợp"
source: content/D7-extremal-combinatorics/07-sunflowers/08-sunf-union-closed.md
source_hash: "356b6a5d"
translator: agent
reviewed_by: ""
---

## Giả thuyết

::: definition def:sunf-union-closed (Họ đóng với phép hợp)
Một họ $\mathcal{F}$ là một **họ đóng với phép hợp** nếu $A \cup B \in \mathcal{F}$ với mọi $A, B \in \mathcal{F}$. *Tần số* của một điểm $i$ trong một họ hữu hạn khác rỗng $\mathcal{F}$ là tỉ phần các thành viên của $\mathcal{F}$ chứa $i$.
:::

Tập lũy thừa $\mathcal{P}([n])$ đóng với phép hợp, và mọi điểm có tần số $\frac 12$. Họ gồm $\emptyset$, $\{1\}$, $\{1, 2\}$ cũng đóng với phép hợp. Ở đó điểm 1 có tần số $\frac 23$, và điểm 2 có tần số $\frac 13$. Mỗi danh sách hữu hạn các tập sinh ra một họ đóng với phép hợp: lấy mọi hợp của một hay nhiều tập trong danh sách. @fig:sunf-union-closed cho một ví dụ.

::: figure fig:sunf-union-closed {fig=d7-sunf-union-closed width=1}
Họ gồm $\emptyset$ và mọi hợp của các tập $12$, $23$ và $34$. Nó có bảy thành viên. Mỗi đường đi từ một tập lên các tập lớn hơn kế tiếp. Các số ở bên phải là các tần số: các điểm 2 và 3 nằm trong năm trên bảy thành viên.
:::

::: remark rem:sunf-frankl (Giả thuyết của Frankl)
**Giả thuyết về họ đóng với phép hợp** nói như sau. Cho một họ hữu hạn đóng với phép hợp và có ít nhất một thành viên khác rỗng. Khi đó có một điểm có tần số ít nhất là $\frac 12$. P. Frankl hỏi điều này năm 1979, và câu hỏi còn mở. Các tập lũy thừa cho thấy $\frac 12$ sẽ là tốt nhất có thể. Phải loại trừ họ $\{\emptyset\}$, vì nó không có điểm nào.
:::

Giả thuyết đã được chứng minh cho nhiều họ đặc biệt [@bruhnschaudt2015]. Nếu một thành viên nào đó có một hoặc hai điểm, thì một trong các điểm đó có tần số ít nhất là $\frac 12$ (@exr:sunf-small-member). Nhưng với các họ tổng quát, trong hơn bốn mươi năm người ta không biết một cận hằng số nào. Tháng 11 năm 2022, J. Gilmer chứng minh cận đầu tiên như vậy, với hằng số $0.01$ [@gilmer2022]. Ý tưởng của ông rất ngắn gọn. Lấy hai thành viên ngẫu nhiên độc lập $A$ và $B$. Nếu mọi điểm đều có tần số nhỏ, thì hợp $A \cup B$ có entropy lớn hơn $A$. Nhưng $A \cup B$ là một thành viên ngẫu nhiên của cùng họ đó, và một thành viên ngẫu nhiên có phân phối đều có entropy lớn nhất có thể.

Trong vòng vài ngày, nhiều tác giả tìm ra hằng số tốt nhất mà lập luận này cho [@chaselovett2022; @alweisshuang2024]. Đó là
$$ \psi = \frac{3 - \sqrt 5}{2} = 0.38196\ldots $$ {#eq:sunf-psi}

## Một bất đẳng thức một biến

Gọi $\varphi = \frac{1 + \sqrt 5}{2} = 1.618\ldots$ là tỉ số vàng, và đặt $\lambda = \frac 1\varphi = \varphi - 1 = 0.618\ldots$ Từ $\varphi^2 = \varphi + 1$ ta được
$$ \psi = 2 - \varphi = 1 - \lambda = \lambda^2 . $$ {#eq:sunf-golden}

Giả sử một điểm không nằm trong $A$ với xác suất $x$, độc lập với mọi điểm khác. Khi đó nó không nằm trong $A \cup B$ với xác suất $x^2$. Vì vậy ta so sánh $h(x^2)$ với $h(x)$.

::: lemma lem:sunf-entropy-inequality (Entropy của một bình phương)
Với $0 \le x \le 1$, ta có $h(x^2) \ge \varphi \, x \, h(x)$. Đẳng thức xảy ra khi và chỉ khi $x = 0$, $x = \lambda$ hoặc $x = 1$.
:::

@fig:sunf-inequality vẽ thương của hai vế. Thương này chỉ có giá trị $\varphi$ tại một điểm, và ở đó đồ thị tiếp xúc với đường thẳng. Vì vậy một chứng minh bằng các đánh giá thô không thể thành công. Ta đếm các không điểm của các đạo hàm.

::: figure fig:sunf-inequality {fig=d7-sunf-inequality width=0.68}
Thương $\frac{h(x^2)}{x \, h(x)}$ với $0 < x < 1$. Nó tiến đến 2 ở cả hai đầu, và giá trị nhỏ nhất của nó là $\varphi$, tại $x = \lambda = \frac 1\varphi$.
:::

::: proof
Kế hoạch: nhân hiệu của hai vế với $\ln 2$ và gọi kết quả là $g$. Hàm này có các không điểm kép tại $0$ và $\lambda$ và một không điểm tại 1. Theo định lý Rolle, thêm một không điểm nữa sẽ buộc $g'''$ có ba không điểm, nhưng $g'''$ chỉ có hai.

*Bước 1, các đạo hàm.* Đặt $g(x) = \ln 2 \cdot \big( h(x^2) - \varphi x \, h(x) \big)$ trên $[0, 1]$. Hàm này liên tục, và $g(0) = g(1) = 0$. Với $0 < x < 1$, ta viết $\ln(1 - x^2) = \ln(1-x) + \ln(1+x)$ và dùng $2 - \varphi = \psi$ và $1 + x - \varphi x = 1 - \lambda x$. Khi đó
$$ g(x) = -\psi x^2 \ln x - (1-x)(1 - \lambda x) \ln(1-x) - (1 - x^2) \ln(1+x) . $$ {#eq:sunf-g}
Trong đạo hàm, các số hạng không có lôgarit là $-\psi x + (1 - \lambda x) - (1 - x) = (1 - \psi - \lambda) x = 0$. Vì $1 + \lambda = \varphi$, ta có
$$ g'(x) = -2 \psi x \ln x + (\varphi - 2 \lambda x) \ln(1-x) + 2x \ln(1+x) . $$ {#eq:sunf-g-one}
Lấy đạo hàm hai lần nữa và dùng $\varphi - 2\lambda = \psi$, ta được
$$ g'''(x) = -\frac{2\psi}{x} + \frac{2\lambda}{1-x} - \frac{\psi}{(1-x)^2} + \frac{4 + 2x}{(1+x)^2} . $$
Nhân với $x (1-x)^2 (1+x)^2$, là số dương trên $(0, 1)$, và dùng @eq:sunf-golden. Kết quả là đa thức
$$ N(x) = -2\psi + 3 \varphi x - 4x^2 - \varphi x^3 . $$
Trên $(0, 1)$ ta có $N''(x) = -8 - 6 \varphi x < 0$, nên $N$ lõm ngặt. Các giá trị của nó là $N(0) = -2\psi < 0$, $N(\frac 12) = 0.46\ldots > 0$ và $N(1) = 4\varphi - 8 < 0$. Vậy $N$, và cùng với nó là $g'''$, có đúng hai không điểm trong $(0, 1)$.

*Bước 2, các không điểm đã biết.* Theo @eq:sunf-golden, ta có $h(\lambda^2) = h(1 - \lambda) = h(\lambda)$, và $\varphi \lambda = 1$. Vậy $g(\lambda) = 0$. Ta thay $\ln(1 - \lambda) = 2 \ln \lambda$ và $\ln(1 + \lambda) = \ln \varphi = -\ln \lambda$ vào @eq:sunf-g-one. Điều này cho
$$ g'(\lambda) = \big( -2 \psi \lambda + 2 \varphi - 4 \lambda^2 - 2 \lambda \big) \ln \lambda = 0 , $$
vì $\psi \lambda + \lambda = (3 - \varphi) \lambda = 3\lambda - 1 = 3\varphi - 4$ và $\varphi - 2 \lambda^2 = \varphi - 2(2 - \varphi) = 3\varphi - 4$. Ngoài ra $g'(x) \to 0$ khi $x \to 0$. Vậy $g$ có đạo hàm một phía $g'(0) = 0$, và $g'$ liên tục trên $[0, 1)$.

*Bước 3, gần hai đầu.* Khi $x \to 0$, hai số hạng cuối của @eq:sunf-g là $x + (\frac 12 - \varphi) x^2 + O(x^3)$ và $-x + \frac 12 x^2 + O(x^3)$. Vậy $g(x) = x^2 \big( \psi \ln \frac 1x - \lambda + O(x) \big)$, và số này dương với mọi $x > 0$ đủ nhỏ. Với $x = 1 - s$ và $s \to 0$, số hạng thứ nhất và số hạng thứ ba của @eq:sunf-g là $O(s)$, còn số hạng thứ hai là $s (\psi + \lambda s) \ln \frac 1s$. Vậy $g(1 - s) = s \big( \psi \ln \frac 1s + O(1) \big)$ dương với mọi $s > 0$ đủ nhỏ.

*Bước 4, không còn không điểm nào khác.* Giả sử $g(x_0) \le 0$ với một $x_0 \ne \lambda$ nào đó trong $(0, 1)$. Nếu $x_0 < \lambda$ thì $g$ có một không điểm trong $(0, x_0]$, vì nó dương ở gần 0. Nếu $x_0 > \lambda$ thì nó có một không điểm trong $[x_0, 1)$, vì nó dương ở gần 1. Vậy $g$ có ít nhất bốn không điểm trong $[0, 1]$: các điểm $0$, $\lambda$, 1 và một điểm mới. Theo định lý Rolle, $g'$ có một không điểm nằm thực sự giữa hai điểm liên tiếp bất kỳ trong số đó, và nó cũng triệt tiêu tại $0$ và tại $\lambda$. Như vậy $g'$ có năm không điểm trong $[0, 1)$. Khi đó $g''$ có ít nhất bốn không điểm trong $(0, 1)$, và $g'''$ có ít nhất ba. Điều này mâu thuẫn với Bước 1. Vậy $g > 0$ trên $(0, 1)$, trừ tại $\lambda$.
:::

## Hai biến

::: lemma lem:sunf-two-variables (Entropy của một tích)
Với mọi $x, y \in [0, 1]$, ta có
$$ h(xy) \ge \frac{\varphi}{2} \big( x \, h(y) + y \, h(x) \big) . $$ {#eq:sunf-two-variables}
:::

::: proof
Nếu $x = 0$ hoặc $y = 0$ thì cả hai vế bằng 0. Giả sử $x, y > 0$. Với $t \ge 0$, đặt $f(t) = e^t \, h(e^{-t})$. Ta viết $x = e^{-s}$ và $y = e^{-t}$ với $s, t \ge 0$ và chia @eq:sunf-two-variables cho $xy$. Bất đẳng thức trở thành
$$ f(s + t) \ge \frac{\varphi}{2} \big( f(s) + f(t) \big) . $$

Trước hết ta chứng minh rằng $f$ lõm. Với $t > 0$, chuỗi $-\ln(1 - e^{-t}) = \sum_{j \ge 1} \frac 1j e^{-jt}$ cho
$$ \ln 2 \cdot f(t) = t + (e^t - 1) \sum_{j \ge 1} \frac{e^{-jt}}{j} = t + 1 - \sum_{j \ge 1} \frac{e^{-jt}}{j(j+1)} , $$
vì $e^{-(j-1)t}$ có hệ số $\frac 1j$ trong tích thứ nhất, và $e^{-jt}$ có tổng cộng hệ số $\frac{1}{j+1} - \frac 1j$. Với $t = 0$, vế phải là $1 - 1 = 0 = f(0)$. Mỗi hàm $-e^{-jt}$ đều lõm, và một tổng hội tụ của các hàm lõm là một hàm lõm. Vậy $f$ lõm trên $[0, \infty)$.

Bây giờ đặt $u = \frac{s+t}{2}$. Áp dụng @lem:sunf-entropy-inequality cho $e^{-u}$ rồi chia cho $e^{-2u}$, ta được $f(2u) \ge \varphi f(u)$. Do tính lõm, ta có $f(u) \ge \frac 12 (f(s) + f(t))$. Kết hợp hai bước này, ta được điều phải chứng minh.
:::

## Một hằng số cho mọi họ

::: theorem thm:sunf-gilmer (Phương pháp của Gilmer với hằng số ψ)
Cho $\mathcal{F}$ là một họ hữu hạn đóng với phép hợp, gồm các tập hữu hạn và có ít nhất một thành viên khác rỗng. Khi đó có một điểm nằm trong ít nhất $\psi \, \lvert \mathcal{F} \rvert$ thành viên của $\mathcal{F}$, trong đó $\psi = \frac{3 - \sqrt 5}{2} = 0.38196\ldots$
:::

::: proof
Kế hoạch: giả sử mọi tần số đều nhỏ hơn $\psi$. Ta mở dần một hợp ngẫu nhiên, từng điểm một. Ở mỗi bước, nó có entropy ít nhất bằng entropy của một thành viên ngẫu nhiên riêng lẻ, và ở một bước nào đó nó có nhiều hơn. Điều này mâu thuẫn với quy tắc 1.

Ta đặt tên cho các điểm của hợp của tất cả các thành viên là $1, \dots, n$, với $n \ge 1$. Nếu $\mathcal{F}$ chỉ có một thành viên, thì thành viên này khác rỗng, và các điểm của nó có tần số 1. Vậy giả sử $\lvert \mathcal{F} \rvert \ge 2$, và giả sử mỗi điểm $i$ có tần số $p_i < \psi$.

*Bước 1, các tập ngẫu nhiên.* Gọi $A$ và $B$ là hai thành viên ngẫu nhiên độc lập có phân phối đều của $\mathcal{F}$, và đặt $U = A \cup B$. Đặt $A_i = 1$ nếu $i \in A$ và $A_i = 0$ nếu không, và đặt $A_{<i} = (A_1, \dots, A_{i-1})$. Định nghĩa $B_i$, $B_{<i}$, $U_i$ và $U_{<i}$ theo cùng cách đó. Danh sách $U_{<i}$ là một hàm của cặp $(A_{<i}, B_{<i})$. Theo quy tắc dây chuyền và quy tắc 4, ta có
$$ H(U) = \sum_{i=1}^n H(U_i \mid U_{<i}) \ge \sum_{i=1}^n H(U_i \mid A_{<i}, B_{<i}) . $$ {#eq:sunf-union-chain}

*Bước 2, một điểm.* Cố định $i$. Với mỗi giá trị $\alpha$ của $A_{<i}$ có xác suất dương, đặt $q(\alpha) = \mathbb{P}(A_i = 0 \mid A_{<i} = \alpha)$. Vì $B$ có cùng phân phối với $A$, ta cũng có $\mathbb{P}(B_i = 0 \mid B_{<i} = \beta) = q(\beta)$. Ta có $U_i = 0$ khi và chỉ khi $A_i = 0$ và $B_i = 0$. Các tập $A$ và $B$ độc lập, nên
$$ \mathbb{P}(U_i = 0 \mid A_{<i} = \alpha, \, B_{<i} = \beta) = q(\alpha) \, q(\beta) . $$
Đặt $x = q(A_{<i})$ và $y = q(B_{<i})$. Đây là hai số ngẫu nhiên độc lập trong $[0, 1]$ có cùng phân phối. Công thức vừa rồi và @lem:sunf-two-variables cho
$$ H(U_i \mid A_{<i}, B_{<i}) = \mathbb{E}[h(xy)] \ge \frac{\varphi}{2} \, \mathbb{E}\big[ x \, h(y) + y \, h(x) \big] = \varphi \, \mathbb{E}[x] \, \mathbb{E}[h(x)] . $$
Bước cuối dùng tính độc lập của $x$ và $y$. Ở đây $\mathbb{E}[x] = \mathbb{P}(A_i = 0) = 1 - p_i$, và $\mathbb{E}[h(x)] = H(A_i \mid A_{<i})$ theo định nghĩa của entropy có điều kiện. Vậy
$$ H(U_i \mid A_{<i}, B_{<i}) \ge \varphi (1 - p_i) \, H(A_i \mid A_{<i}) . $$ {#eq:sunf-one-point}

*Bước 3, tổng.* Từ $p_i < \psi$ ta được $\varphi (1 - p_i) > \varphi (1 - \psi) = \varphi \lambda = 1$. Các số $H(A_i \mid A_{<i})$ ít nhất là 0, và tổng của chúng là $H(A) = \log_2 \lvert \mathcal{F} \rvert > 0$. Vậy ít nhất một số trong đó dương, và @eq:sunf-union-chain cùng với @eq:sunf-one-point cho
$$ H(U) \ge \sum_{i=1}^n \varphi (1 - p_i) \, H(A_i \mid A_{<i}) > \sum_{i=1}^n H(A_i \mid A_{<i}) = \log_2 \lvert \mathcal{F} \rvert . $$
Nhưng $\mathcal{F}$ đóng với phép hợp, nên mọi giá trị của $U$ đều là thành viên của $\mathcal{F}$. Theo quy tắc 1, $H(U) \le \log_2 \lvert \mathcal{F} \rvert$. Đây là một mâu thuẫn.
:::

Số $\psi$ là số vô tỉ, còn tần số là một số hữu tỉ. Vậy điểm trong định lý có tần số thực sự lớn hơn $\psi$.

::: example ex:sunf-hundred (Một trăm tập)
Trong một họ đóng với phép hợp có 100 thành viên, định lý cho một điểm nằm trong ít nhất $38.196\ldots$ thành viên, tức là trong ít nhất 39 thành viên. Giả thuyết nói là 50.
:::

::: pitfall pit:sunf-infinite (Họ phải hữu hạn)
Với các họ vô hạn thì không có tỉ phần, và ta có thể thử tìm một điểm nằm trong vô hạn thành viên. Điều này có thể không đúng. Với $k \ge 1$, gọi $A_k$ là tập vô hạn $\{k, k+1, k+2, \dots\}$. Hợp của hai tập trong số này là tập lớn hơn, nên họ này đóng với phép hợp. Nhưng mỗi điểm $i$ chỉ nằm trong $i$ tập, đó là $A_1, \dots, A_i$.
:::

## Những gì đã biết ngoài kết quả này

Hằng số $\psi$ là giới hạn của chứng minh này. Lý do là chứng minh cũng dùng được cho các họ chỉ gần như đóng với phép hợp, và với chúng $\psi$ là giá trị thật. Z. Chase và S. Lovett làm cho điều này trở nên chính xác [@chaselovett2022]. Có những họ gồm các tập con của $[n]$ mà hầu hết các cặp $A, B$ có $A \cup B$ thuộc họ, và mọi tần số đều gần $\psi$ (@exr:sunf-nearly-closed). Vậy một hằng số tốt hơn cần một lập luận không dùng được cho các họ này.

Các thành viên $A$ và $B$ không nhất thiết phải độc lập. W. Sawin chứng minh rằng một sự phụ thuộc thích hợp cho một hằng số lớn hơn $\psi$ một chút, và L. Yu tính một hằng số như vậy, khoảng $0.38234$ [@yu2023]. Một bản thảo của S. Costa và A. Sadhu, ngày 1 tháng 10 năm 2026, tuyên bố đạt được hằng số $0.38288$ [@costasadhu2026]. Bản thảo này chưa được bình duyệt, và chương này không dùng kết quả đó. Bước từ đó đến $\frac 12$ còn mở.

::: check chk:sunf-union-closed
1. Họ $\mathcal{F}$ có các thành viên $\{1, 2\}$, $\{3, 4\}$ và $\{1, 2, 3, 4\}$. Họ này có đóng với phép hợp không? Tìm mọi tần số.
2. Chứng minh của @thm:sunf-gilmer dùng giả thiết $\mathcal{F}$ đóng với phép hợp ở đâu?
3. Giả sử mọi điểm có cùng tần số $p$ trong một họ hữu hạn đóng với phép hợp. Định lý nói gì về $p$?
:::
