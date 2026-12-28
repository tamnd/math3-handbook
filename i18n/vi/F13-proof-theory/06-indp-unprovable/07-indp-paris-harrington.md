---
title: "Một phép tô màu từ các số thứ tự"
source: content/F13-proof-theory/06-indp-unprovable/07-indp-paris-harrington.md
source_hash: "c1565d2d"
translator: agent
reviewed_by: ""
---

Để chỉ ra rằng $\mathsf{PA}$ không chứng minh nguyên lý này, ta cần các phép tô màu mà với chúng $N$ phải cực kỳ lớn. Vậy ta cần một khoảng số dài và một phép tô màu các tập con $k$ phần tử của khoảng ấy trong đó không tập thuần nhất nào lớn tương đối. Các số trong một khoảng như vậy phải có một cấu trúc nào đó mà một màu nhìn thấy được. Ta có một nguồn cho cấu trúc như vậy: một dãy Goodstein. Nó cho mỗi cơ số $x$ một số thứ tự, các số thứ tự này giảm, và dãy dài bao nhiêu tùy ý ta.

Đây là chứng minh dài nhất của chương. Kế hoạch có bốn phần.

1. Nhìn hai mã và gọi tên số mũ mà ở đó chúng khác nhau lần đầu tiên.
2. Lặp lại việc này nhiều lần với các phần tử đứng cạnh nhau trong một danh sách các mã. Các dấu $<$, $=$, $>$ xuất hiện chính là màu.
3. Chỉ ra rằng một tập thuần nhất có phần tử nhỏ nhất $x$ thì có ít hơn $x + 2d$ phần tử, trong đó $d$ là chiều cao của tháp ở chỗ bắt đầu.
4. Dịch các số đi $2d$, chọn $d$, và so sánh với $F_{\varepsilon_0}$.

## Chỗ khác nhau đầu tiên

Ta viết một mã thành một tổng $\omega^{\xi_1} \cdot a_1 + \dots + \omega^{\xi_r} \cdot a_r$ với các số mũ giảm dần và các hệ số $a_i \ge 1$. Một số mũ không xuất hiện thì có hệ số 0. Cho $\alpha$ và $\beta$ là hai mã. Nếu chúng khác nhau, gọi $\delta(\alpha, \beta)$ là số mũ lớn nhất có hệ số trong $\alpha$ và hệ số trong $\beta$ khác nhau. Ta đặt $\delta(\alpha, \alpha) = 0$. Vậy
$$ \delta(\omega^2 \cdot 2 + \omega + 1, \; \omega^2 \cdot 2 + \omega) = 0 , \qquad \delta(\omega^2 \cdot 2 + \omega, \; \omega^2 \cdot 2) = 1 . $$ {#eq:indp-two-differences}
@fig:indp-first-difference cho thấy ba mã này. Theo quy tắc so sánh các mã, mã lớn hơn là mã có hệ số lớn hơn tại $\delta(\alpha, \beta)$. Vậy nếu $\alpha > \beta$ và $\delta = \delta(\alpha, \beta)$ thì

- (D1) hệ số của $\omega^\delta$ trong $\alpha$ lớn hơn hệ số ấy trong $\beta$, và tại mọi số mũ lớn hơn, các hệ số bằng nhau;
- (D2) số thứ tự $\delta$ xuất hiện làm một số mũ trong $\alpha$. Vậy nếu $\alpha < \omega^\zeta$ thì $\delta < \zeta$, và $K(\delta) \le K(\alpha)$.

Ở đây $K$ là hệ số lớn nhất ở độ sâu bất kỳ, như trong @sec:indp-cichon.

::: figure fig:indp-first-difference {fig=f13-indp-first-difference width=0.95}
Ba mã cùng với các hệ số của chúng tại các số mũ 2, 1 và 0. Đó là các số thứ tự của dãy bắt đầu từ 4 ở các cơ số 10, 11 và 23. Hai mã đầu khác nhau lần đầu tiên tại số mũ 0, hai mã cuối tại số mũ 1. Số mũ thứ nhất nhỏ hơn số mũ thứ hai, nên màu của ba cơ số này là dấu $<$.
:::

Vì sao ta nhìn các số mũ? Một mã dưới $\omega^{\omega^\omega}$ có các số mũ dưới $\omega^\omega$. Các số mũ này lại có các số mũ dưới $\omega$, và đó là các số. Với mỗi lượt lấy chỗ sai khác, các mã mất đi một tầng của tháp. Sau đủ số lượt, ta đi đến các số. Mà các số nằm giữa 0 và một cận thì không thể tăng hay giảm lâu được.

## Màu của một tập

Cho $d \ge 1$ và $n \ge 2$. Lấy số có biểu diễn di truyền $e_d$ trong cơ số $n$, một tháp gồm $d + 1$ số $n$, và cho dãy Goodstein bắt đầu từ số ấy trong cơ số $n$. Với mỗi cơ số $x$ từ $n$ đến cơ số cuối $L$, gọi $\alpha_x$ là số thứ tự của số hạng trong cơ số $x$. Ta biết:

- Ta có $\alpha_n = e_d$ và $\alpha_n > \alpha_{n + 1} > \dots > \alpha_L = 0$, nên $\alpha_x < e_d$ với $x > n$;
- Ta có $K(\alpha_x) \le x - 1$, vì $\alpha_x$ có được từ một biểu diễn trong cơ số $x$;
- Ta có $L = H_{e_d}(n) = F_{e_{d - 1}}(n)$, theo @thm:indp-cichon và @thm:ptot-hardy.

Ta tô màu các tập con có $d + 2$ phần tử của tập $Q = \{n + 1, \dots, L\}$. Cho $x_1 < x_2 < \dots < x_h$ là các số trong $Q$, với $h \ge 2$ bất kỳ. Từ các số này, ta lập các hàng gồm những mã. Hàng 0 có $h$ mã $c^0_j = \alpha_{x_j}$. Mỗi hàng sau đó gồm các chỗ sai khác của những phần tử đứng cạnh nhau trong hàng trước:
$$ c^{r + 1}_j = \delta(c^r_j, \; c^r_{j + 1}) . $$ {#eq:indp-rows}
Vậy hàng $r$ có $h - r$ phần tử. Với một tập có $h = d + 2$ phần tử, hàng $d$ có hai phần tử. *Màu* của tập này gồm $d$ dấu. Dấu số $r$, với $r = 1, \dots, d$, là $<$, $=$ hoặc $>$ tùy theo kết quả so sánh $c^r_1$ với $c^r_2$. Như vậy có $3^d$ màu.

::: example ex:indp-colours (Hai đường đi dưới $\omega^\omega$)
Cho $d = 1$. Các tập là các bộ ba, và có ba màu. Với $n = 2$, dãy bắt đầu bằng $2^2 = 4$, và với $n = 3$, dãy bắt đầu bằng $3^3 = 27$. Sau đây là một số số hạng, viết dưới dạng mã.

| Cơ số $x$ | Từ 4 trong cơ số 2 | Cơ số $x$ | Từ 27 trong cơ số 3 |
| --- | --- | --- | --- |
| 3 | $\omega^2 \cdot 2 + \omega \cdot 2 + 2$ | 4 | $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 3 + 3$ |
| 4 | $\omega^2 \cdot 2 + \omega \cdot 2 + 1$ | 7 | $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 3$ |
| 5 | $\omega^2 \cdot 2 + \omega \cdot 2$ | 8 | $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 2 + 7$ |
| 6 | $\omega^2 \cdot 2 + \omega + 5$ | 9 | $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 2 + 6$ |
| 11 | $\omega^2 \cdot 2 + \omega$ | 16 | $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega + 15$ |

Trong dãy bên trái, bộ ba $\{3, 4, 5\}$ có các chỗ sai khác là 0 và 0, nên màu của nó là $=$. Bộ ba $\{3, 4, 6\}$ có 0 và 1, và có màu $<$. Bộ ba $\{4, 6, 11\}$ có 1 và 0, và có màu $>$. Trong dãy bên phải, bộ ba $\{4, 7, 8\}$ có 0 và 1, và có màu $<$. Bộ ba $\{4, 8, 9\}$ có 1 và 0, và có màu $>$, còn $\{7, 8, 16\}$ có 1 và 1, và có màu $=$.

Có tập thuần nhất nào lớn không? Trong dãy bên trái, các cơ số $6, 7, \dots, 11$ có các mã $\omega^2 \cdot 2 + \omega + i$ với $i = 5, 4, \dots, 0$. Mọi chỗ sai khác đều là 0, nên mỗi bộ ba có màu $=$. Tập này có 6 phần tử, và không thể kéo dài thêm, vì hệ số tại số mũ 0 đã giảm xuống 0. Một tập thuần nhất có màu $=$ dùng hết một hệ số. Một tập thuần nhất có màu $>$ hoặc $<$ dùng hết các số mũ.
:::

Với $d = 2$, các tập có 4 phần tử và màu gồm hai dấu. Lấy bốn mã giảm dần:
$$ \omega^{\omega^2} + \omega^\omega + \omega , \quad \omega^{\omega^2} + \omega^\omega + 5 , \quad \omega^{\omega^2} + \omega^3 , \quad \omega^{\omega \cdot 2} . $$
Hàng 1 là $1, \omega, \omega^2$, và hàng 2 là $1, 2$. Cả hai hàng đều bắt đầu bằng một bước đi lên, nên màu là $(<, <)$. Các mã của hàng 0 ở dưới $\omega^{\omega^\omega}$, các mã của hàng 1 ở dưới $\omega^\omega$, và các mã của hàng 2 là các số. Hàng 1 đi lên, và mọi phần tử của nó đều là số mũ trong mã đầu tiên của hàng 0. Chứng minh sẽ dùng điều này.

::: lemma lem:indp-colouring (Các tập thuần nhất đều ngắn) {lean="none: dự kiến làm trong math3-lean trên các mã của Chương 3"}
Cho $d \ge 1$ và $n \ge 2$, và cho $H \subseteq Q$ thuần nhất đối với phép tô màu này của các tập con có $d + 2$ phần tử. Nếu $H$ có ít nhất $d + 2$ phần tử và $x_1$ là phần tử nhỏ nhất thì $|H| \le x_1 - 1 + 2d$.
:::

::: proof
Cho $H = \{x_1 < \dots < x_h\}$. Nếu $h < 2d$ thì không có gì phải chứng minh, vì $x_1 \ge 1$. Vậy giả sử $h \ge 2d$. Gọi $c^r_j$ là các phần tử của các hàng @eq:indp-rows cho toàn bộ tập $H$, và đặt $K_0 = K(\alpha_{x_1}) \le x_1 - 1$. Ta chỉ ra $h \le K_0 + 2d$.

*Bước 1: mỗi hàng đi theo một chiều.* Cho $1 \le r \le d$ và $1 \le j \le h - d - 1$. Các phần tử $c^r_j$ và $c^r_{j + 1}$ chỉ phụ thuộc vào các phần tử $x_j, \dots, x_{j + r + 1}$ của $H$. Vậy đó là hai phần tử đầu của hàng $r$ cho tập $\{x_j, x_{j + 1}, \dots, x_{j + d + 1}\}$. Mọi tập này có cùng một màu. Vậy dấu giữa $c^r_j$ và $c^r_{j + 1}$ là như nhau với mọi $j \le h - d - 1$. Các phần tử $c^r_1, \dots, c^r_{h - d}$ tăng ngặt, hoặc giảm ngặt, hoặc tất cả bằng nhau. Ta nói rằng hàng $r$ *tăng*, *giảm* hoặc *không đổi*.

Trong phần sau, ta mất một phần tử ở mỗi hàng. Đặt $h_0 = h$ và $h_r = h - d - r + 1$ với $1 \le r \le d$, và chỉ nhìn $h_r$ phần tử đầu của hàng $r$. Khi đó $h_{r + 1} + 1 \le h_r$, và $h_d = h - 2d + 1 \ge 1$.

*Bước 2: khẳng định về các hàng.* Cho $r \le d$, và giả sử không có hàng nào từ 1 đến $r$ là không đổi. Ta khẳng định: *$h_r$ phần tử đầu của hàng $r$ ở dưới $e_{d - r}$, và một trong hai trường hợp sau xảy ra.*

- (a) *Chúng giảm ngặt, và $K(c^r_1) \le K_0$.*
- (b) *Chúng tăng ngặt, và $K(c^r_j) \le K_0$ với mọi $j \le h_r$.*

Ta dùng quy nạp theo $r$. Trong hàng 0, các mã $\alpha_{x_j}$ ở dưới $e_d$ và giảm ngặt, và $K(c^0_1) = K_0$. Vậy trường hợp (a) xảy ra.

Bây giờ giả sử khẳng định đúng với $r < d$, và giả sử hàng $r + 1$ không phải là hàng không đổi. Với $j \le h_{r + 1}$, phần tử $c^{r + 1}_j$ là chỗ sai khác của $c^r_j$ và $c^r_{j + 1}$, và cả hai đều thuộc $h_r$ phần tử đầu của hàng $r$. Đó là hai mã khác nhau ở dưới $e_{d - r} = \omega^{e_{d - r - 1}}$. Vậy $c^{r + 1}_j < e_{d - r - 1}$ theo (D2).

*Hàng $r$ ở trường hợp (b).* Khi đó $c^r_{j + 1}$ là mã lớn hơn trong hai mã, và $c^{r + 1}_j$ là một số mũ trong mã ấy. Vậy $K(c^{r + 1}_j) \le K(c^r_{j + 1}) \le K_0$ với mọi $j \le h_{r + 1}$. Điều này cho ta (a) hoặc (b) đối với hàng $r + 1$.

*Hàng $r$ ở trường hợp (a).* Khi đó $c^r_1$ lớn hơn $c^r_2$, và $c^{r + 1}_1$ là một số mũ trong $c^r_1$. Vậy $K(c^{r + 1}_1) \le K(c^r_1) \le K_0$. Nếu hàng $r + 1$ giảm thì đây là (a). Giả sử hàng $r + 1$ tăng, và viết $\delta_j = c^{r + 1}_j$, nên $\delta_1 < \delta_2 < \dots$. Ta chỉ ra rằng $\delta_j$ là một số mũ trong mã đầu tiên $c^r_1$, với mỗi $j \le h_{r + 1}$. Theo (D1), các mã $c^r_1$ và $c^r_2$ có cùng hệ số tại mọi số mũ ở trên $\delta_1$, các mã $c^r_2$ và $c^r_3$ có cùng hệ số tại mọi số mũ ở trên $\delta_2$, và cứ thế tiếp tục. Vậy $c^r_1$ và $c^r_j$ có cùng hệ số tại mọi số mũ ở trên $\delta_{j - 1}$. Số mũ $\delta_j$ ở trên $\delta_{j - 1}$, và nó xuất hiện trong $c^r_j$ theo (D2). Vậy nó xuất hiện trong $c^r_1$ với cùng hệ số ấy. Do đó $K(\delta_j) \le K(c^r_1) \le K_0$, và đây là (b).

*Bước 3: có một hàng không đổi.* Giả sử có một hàng nào đó không đổi, và gọi $r + 1$ là số của hàng đầu tiên như vậy. Gọi $\xi$ là giá trị của $h_{r + 1}$ phần tử đầu của hàng ấy. Theo (D1), các hệ số của $\omega^\xi$ trong các mã $c^r_1, \dots, c^r_{h_{r + 1} + 1}$ giảm ngặt nếu hàng $r$ ở trường hợp (a), và tăng ngặt trong trường hợp (b). Trong trường hợp (a), hệ số thứ nhất nhiều nhất bằng $K_0$, và trong trường hợp (b), mọi hệ số đều như vậy. Vậy đây là $h_{r + 1} + 1$ số khác nhau nằm từ 0 đến $K_0$, và
$$ h - d - (r + 1) + 2 = h_{r + 1} + 1 \le K_0 + 1 , \quad \text{nên} \quad h \le K_0 + d + r < K_0 + 2d . $$

*Bước 4: không có hàng không đổi nào.* Khi đó khẳng định đúng với $r = d$. Các phần tử thuộc $h_d$ phần tử đầu của hàng $d$ ở dưới $e_0 = \omega$, nên đó là các số. Với một số $c$, ta có $K(c) = c$. Trong cả hai trường hợp, các phần tử này là các số khác nhau nằm từ 0 đến $K_0$. Vậy $h - 2d + 1 = h_d \le K_0 + 1$, và $h \le K_0 + 2d$.
:::

Trong bước 2, ta đã dùng điều đặc biệt của các số thứ tự: số mũ lớn nhất quyết định. Trong bước 3 và bước 4, ta đã dùng điều đặc biệt của các dãy Goodstein: các hệ số trong mã cho cơ số $x$ nhỏ hơn $x$. Số $x_1$ chặn mọi thứ đến sau nó, vì các mã về sau nhỏ hơn và các chỗ sai khác đọc được trong mã đầu tiên. Đây là nguồn gốc của điều kiện “lớn tương đối”. Cỡ của tập được so sánh với phần tử nhỏ nhất của nó.

## Cận dưới

Bổ đề cho phép các tập thuần nhất có $x_1 - 1 + 2d$ phần tử, và như vậy là hơi nhiều quá. Ta bỏ $2d$ đi bằng một phép dịch. Một tập con của $\{n + 1 + 2d, \dots, L + 2d\}$ nhận màu của tập có được khi ta trừ $2d$ khỏi mỗi phần tử. Cho $H$ thuần nhất đối với phép tô màu mới, với ít nhất $d + 2$ phần tử và phần tử nhỏ nhất $y_1$. Bổ đề đúng cho tập đã dịch, có phần tử nhỏ nhất là $y_1 - 2d$. Vậy
$$ |H| \le (y_1 - 2d) - 1 + 2d = y_1 - 1 < y_1 , $$ {#eq:indp-too-short}
và $H$ không lớn tương đối. Vậy khoảng đến $L + 2d$ là quá ngắn đối với nguyên lý.

| $d$ | Tập có cỡ | Số màu | Số đầu tiên | $N$ lớn hơn |
| --- | --- | --- | --- | --- |
| 1 | 3 | 3 | $n + 3$ | $F_\omega(n)$ |
| 2 | 4 | 9 | $n + 5$ | $F_{\omega^\omega}(n)$ |
| 3 | 5 | 27 | $n + 7$ | $F_{e_2}(n)$ |
| $n + 1$ | $n + 3$ | $3^{n + 1}$ | $3n + 3$ | $F_{\varepsilon_0}(n)$ |

Hãy nhìn dòng đầu tiên. Với các bộ ba và ba màu, $N$ đã tăng nhanh hơn mỗi hàm đệ quy nguyên thủy, theo @prop:ptot-primitive-recursive. Dòng cuối là dòng mà ta cần.

::: theorem thm:indp-paris-harrington (Nguyên lý không có chứng minh trong $\mathsf{PA}$) {lean="none: Mathlib không có số học Peano cùng với các chứng minh của nó"}
Cho $n \ge 2$, và cho $N$ là một số với
$$ [3n + 3, \; N] \to_* (n + 4)^{n + 3}_{c} , \qquad c = 3^{n + 1} . $$
Khi đó $N > F_{\varepsilon_0}(n)$.

Nguyên lý Paris-Harrington đúng, và $\mathsf{PA}$ không chứng minh nó.
:::

::: proof
Lấy $d = n + 1$. Khi đó $L = F_{e_{d - 1}}(n) = F_{e_n}(n) = F_{\varepsilon_0}(n)$, các tập có $d + 2 = n + 3$ phần tử, và số đầu tiên là $n + 1 + 2d = 3n + 3$. Theo @eq:indp-too-short, phép tô màu các tập con $(n + 3)$ phần tử của $\{3n + 3, \dots, L + 2d\}$ không có tập thuần nhất nào lớn tương đối và có ít nhất $n + 3$ phần tử. Vậy nó không có tập nào như thế với ít nhất $n + 4$ phần tử. Điều này cũng đúng với các thu hẹp của nó trên các khoảng ngắn hơn. Vậy $N > L + 2d > F_{\varepsilon_0}(n)$.

Bây giờ giả sử $\mathsf{PA}$ chứng minh nguyên lý. Gọi $R(n, N)$ là công thức nói rằng $[3n + 3, N] \to_* (n + 4)^{n + 3}_c$ với $c = 3^{n + 1}$. Với $n$ và $N$ cho trước, có hữu hạn phép tô màu và hữu hạn tập $H$, và các mã số của chúng có một cận đệ quy nguyên thủy. Vậy $R$ viết được thành một công thức không có lượng từ của $\mathsf{PRA}$, và $\mathsf{PA}$ chứng minh $\forall n \, \exists N \, R(n, N)$. Theo @lem:ptot-search, chương trình tìm $N$ và cho ra số ấy là toàn phần chứng minh được trong $\mathsf{PA}$. Đầu ra của nó lớn hơn $F_{\varepsilon_0}(n)$ với mỗi $n \ge 2$. Điều này mâu thuẫn với phần 1 và phần 2 của @cor:ptot-epsilon.

Theo @thm:indp-paris-harrington-true, nguyên lý này đúng.
:::

Số $m = n + 4$ không có vai trò gì ở đây. Số đầu tiên là $3n + 3$, nên mỗi tập lớn tương đối có ít nhất $3n + 3$ phần tử, tức là nhiều hơn $n + 4$. Ta viết $n + 4$ chỉ vì nguyên lý đòi hỏi một $m$ nào đó.

Trong định lý, $n$ xuất hiện ở ba chỗ: cỡ của các tập, số màu và số đầu tiên. Cỡ của các tập là chỗ quan trọng. Với mỗi cỡ $k$ cố định, $\mathsf{PA}$ chứng minh nguyên lý cho mọi số màu, mọi $m$ và mọi số đầu tiên. @exr:indp-ph-pairs cho thấy phương pháp với các cặp. Vậy một lần nữa, $\mathsf{PA}$ có một chứng minh cho mỗi $k$ và không có chứng minh nào cho mọi $k$.

Hãy nhìn lại các phương tiện. Phép tô màu và bổ đề là tổ hợp hữu hạn. Phép quy nạp trong bổ đề là theo số của hàng, và không có quy nạp theo số thứ tự nào. Vậy $\mathsf{PA}$ có thể theo dõi lập luận từ nguyên lý đến việc một dãy Goodstein kết thúc, và @exr:indp-ph-goodstein đi con đường này một cách chi tiết. Dưới mắt của $\mathsf{PA}$, nguyên lý này ít nhất cũng mạnh bằng định lý Goodstein.

::: check chk:indp-paris-harrington

1. Tính $\delta(\omega^\omega + \omega^3 \cdot 2, \; \omega^\omega + \omega^3 + \omega^2 \cdot 5)$ và $\delta(\omega^{\omega + 1}, \omega^\omega \cdot 7)$.
2. Trong dãy bắt đầu từ 4, màu của $\{5, 6, 7\}$ và màu của $\{3, 5, 6\}$ là gì?
3. Vì sao ta tô màu các cơ số từ $n + 1$ trở đi và bỏ cơ số $n$ ra?
4. Chứng minh của bổ đề chỉ xem màu của một số tập con có $d + 2$ phần tử của $H$. Đó là những tập nào?
:::
