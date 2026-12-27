---
title: "Lời giải"
source: content/N16-ergodic-theory/11-multiple-recurrence/solutions.md
source_hash: "ed0b02fa"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fmr-opening
1. Tập $\{1, 2, 4\}$. Trong $\{1, 2, 4, 5\}$ các cặp có cùng tính chẵn lẻ là $1, 5$ và $2, 4$. Cả hai có trung bình $3$, và số này không thuộc tập.
2. Cả hai mật độ của tập các số chẵn đều là $\frac12$. Tập các số nguyên âm có $\overline{d} = 0$ và $d^* = 1$.
3. Giả sử $E$ không chứa khối nào có độ dài $L$. Khi đó mỗi khoảng có độ dài $L$ chứa không quá $L - 1$ phần tử của $E$. Giới hạn trong @eq:fmr-banach-density là cận dưới đúng của các số $\frac{s_N}{N}$, nên $d^*(E) \le 1 - \frac1L$.
:::

::: answer chk:fmr-correspondence
1. Độ đo nằm trên một chu trình gồm năm điểm với các trọng số $\frac15$, và $A$ là một trong các điểm đó. Với $n_1 = 1$ cả hai vế đều là $0$. Với $n_1 = 5$ cả hai vế đều là $\frac15$.
2. Các độ đo $\mu_i$ chỉ hội tụ tại các hàm liên tục. Hàm chỉ thị của $W$ liên tục vì $A$ vừa mở vừa đóng.
3. Phần dương có tỉ lệ $\frac12$ và phần âm có tỉ lệ $\frac25$, nên $d^*(E) = \frac12$. Khi đó các khoảng $I_i$ nằm ở phía dương, sai khác một tỉ lệ dần tới $0$. Vậy $\mu$ là độ đo của tập các số chẵn, và vế phải là $0$. Tập $E \cap (E - 1)$ gồm các bội âm của $5$. Mật độ $d^*$ của nó là $\frac15$.
:::

::: answer chk:fmr-extremes
1. Mọi tập $T^{-jn}A$ đều là $A$, nên mỗi trung bình là $\mu(A)$.
2. Ở đây $c(t) = \max(0, \delta - 2\lVert t \rVert)$. Giới hạn là $2 \int_0^{\delta/2} (\delta - 2t) \, dt = \frac{\delta^2}{2}$.
3. Điểm quay lại tại các thời điểm $n$ là bội của $q$. Khi đó độ đo là $\frac1q$, còn ngoài ra nó là $0$. Giới hạn là $\frac{1}{q^2}$.
:::

::: answer chk:fmr-roth
1. Các trung bình theo $n$ trong @eq:fmr-roth-differences dần tới tích của hai tích phân vì $T$ ergodic. Với các ánh xạ khác, chúng dần tới tích phân của một tích các hình chiếu lên các hàm bất biến.
2. Nhân tử $\mathcal{K}$ chỉ chứa các tập có độ đo $0$ hoặc $1$. Phần 1 nói rằng các trung bình của $U^n f \cdot U^{2n} g$ dần tới $\int f \, d\mu \int g \, d\mu$. Đây là @thm:wmx-multiple với $k = 2$.
3. Ta có $-3n(n-1) + 3 \cdot 2n(2n-1) - 3n(3n-1) = (-3 + 12 - 9) n^2 + (3 - 6 + 3) n = 0$.
:::

::: answer chk:fmr-chains
1. Ta có $f = 1_A$, và $B = A$, sai khác một tập có độ đo không. Bất đẳng thức đúng ngay cả khi không có thừa số $\frac12$.
2. Nếu $n$ chẵn, thì mọi số $x + jn$ đều có chữ số đầu tiên của $x$, và độ đo là $\frac12$. Nếu $n$ lẻ, thì $x + n$ có chữ số đầu tiên khác, và độ đo là $0$. Giới hạn là $\frac14$.
3. Khi đó mỗi tập trong ba tập $W \setminus T^{-jn}A$ có thể có tới một nửa độ đo của $W$. Cộng lại, ba phần này có thể có độ đo tới $\frac32 \mu(W)$, nên có thể không còn lại gì.
:::

::: answer chk:fmr-weak-mixing-extensions
1. Không. Trên các thớ, $y - y'$ bất biến dưới $F \times F$, vì cả hai tọa độ tăng thêm cùng một $x$. Hàm này không phải là hằng số đối với $\lambda$.
2. Bổ đề nói về một hàm được dịch và một hàm cố định. Các trung bình trong phần 1 chứa hai hàm di chuyển với các tốc độ khác nhau, và ta cần chuẩn của một trung bình. Trước hết, bổ đề van der Corput biến chuẩn này thành các tương quan của các hiệu.
3. Trong $F_i = U^{ih} f_i \cdot \overline{f_i}$ hàm $f_i$ di chuyển $ih$ bước, vì nó có thời điểm $in$ trong tích.
:::

::: answer chk:fmr-compact-extensions
1. Mọi hàm đo được bị chặn, theo phần đầu của @lem:fmr-ap-algebra.
2. Từ $32 \varepsilon^2 \le 0.1$ ta được $\varepsilon \le 0.0559$. Lưới cần $2 \sin \frac{\pi}{2r} < \varepsilon$. Với $r = 57$ vế trái là $0.0551$, và với $r = 56$ nó là $0.0561$. Vậy trong lưới này, $57$ hàm là đủ.
3. Cặp này phụ thuộc vào $x$, nên không thể dùng ngay nó trong tích phân theo $x$. Tổng không cần lựa chọn nào, và tích phân của mỗi số hạng của nó là một số $p(dn)$.
:::

::: answer chk:fmr-dichotomy
1. Trong @lem:edc-kernel-detects và trong phần 2 của @lem:edc-kernel-compact. Không có tính ergodic thì lưới chỉ dùng được bên ngoài một tập có độ đo nhỏ.
2. Các độ đo có điều kiện $\mu_x$ và phép nối $\mu \times_{\mathcal{Y}} \mu$ cần điều này. Chúng được dùng cho cả hai loại mở rộng và trong @thm:fmr-dichotomy. Bổ đề về các xích và bổ đề Zorn không cần nó.
3. Các khối $\{1\}$, $\{3\}$ và $\{5\}$.
:::

::: answer chk:fmr-after
1. Các phần tử là $1, 2, 4, 5, 10, 11, 13, 14, 28, 29$. Tới $27$ có $8$ phần tử, còn tập tốt nhất có $11$.
2. Cơ số là $5$. Mỗi mặt cầu $\lvert v \rvert^2 = 1, 4, 5$ có hai điểm, và mỗi mặt cầu $0, 2, 8$ có một điểm. Với $5$, các điểm $(1, 2)$ và $(2, 1)$ cho $1 + 1 + 10 = 12$ và $1 + 2 + 5 = 8$, nên tập là $\{8, 12\}$.
3. Giả sử không có cấp số cộng nào như vậy. Khi đó $\frac{N}{2 \log N} \le r_3(N) \le N (\log N)^{-c}$ với mọi $N$ lớn, nên $(\log N)^{c - 1} \le 2$. Điều này sai với $N$ lớn.
:::

## Lời giải

::: solution exr:fmr-five
Một tập như vậy là $\{1, 2, 4, 8, 9\}$. Hai đầu mút của một cấp số cộng ba số hạng có cùng tính chẵn lẻ, và số hạng ở giữa là trung bình của chúng. Các cặp có cùng tính chẵn lẻ là $1, 9$ và $2, 4$ và $2, 8$ và $4, 8$. Trung bình của chúng là $5$, $3$, $5$ và $6$. Không số nào trong đó thuộc tập.
:::

::: solution exr:fmr-digits
Tới $N$ có $\lfloor \frac N3 \rfloor$ bội của $3$, nên mật độ trên là $\frac13$.

Có $9 \cdot 10^{2i - 1}$ số với $2i$ chữ số. Tới $10^{2j} - 1$ tập thứ hai có
$$ \sum_{i=1}^{j} 9 \cdot 10^{2i-1} = \frac{10}{11} \big( 100^j - 1 \big) $$
phần tử, tức là tỉ lệ $\frac{10}{11}$. Trong khi $N$ đi qua các số có số chữ số là số lẻ, tỉ lệ giảm. Trong khi nó đi qua các số có số chữ số là số chẵn, tỉ lệ tăng. Vậy tỉ lệ lớn nhất tại các đầu mút $10^{2j} - 1$, và mật độ trên là $\frac{10}{11}$. Tập này chứa các khối có mọi độ dài, nên mật độ Banach trên của nó là $1$.
:::

::: solution exr:fmr-longer-blocks
Các khoảng rời nhau, vì $m^3 + m^2 < (m+1)^3$. Cho $m^3 \le N < (m+1)^3$. Khi đó
$$ \sum_{j=1}^{m-1} (j^2 + 1) \le \lvert E \cap \{1, \dots, N\} \rvert \le \sum_{j=1}^{m} (j^2 + 1) . $$
Cả hai tổng chia cho $m^3$ đều dần tới $\frac13$, và $\frac{N}{m^3} \to 1$. Vậy tỉ lệ của $E$ có giới hạn $\frac13$, và $\overline{d}(E) = \frac13$. Các khối cho $d^*(E) = 1$. Trong @ex:fmr-blocks các khối quá ngắn đối với mật độ thứ nhất. Ở đây chúng lấp đầy khoảng một phần ba của mỗi khoảng trống.
:::

::: solution exr:fmr-density-zero
Với mỗi $k$, các số $4^k + j \cdot 2^k$ với $0 \le j < k$ là một cấp số cộng $k$ số hạng.

Ta gọi chúng là nhóm thứ $k$. Phần tử lớn nhất của nhóm này nhỏ hơn $4^k + k 2^k \le 2 \cdot 4^k$, nên nhóm tiếp theo bắt đầu sau đó hơn $2 \cdot 4^k$. Cho $L = 2^m$. Hai phần tử khác nhau từ các nhóm với $k \ge m$ cách nhau ít nhất $2^m$. Vậy một khoảng có độ dài $L$ chứa không quá một phần tử trong số đó. Các nhóm với $k < m$ có ít hơn $m^2$ phần tử. Vậy $s_L \le m^2 + 1$, và $\frac{s_L}{L} \le \frac{m^2 + 1}{2^m} \to 0$.
:::

::: solution exr:fmr-base-three
Cho $a, b, c \in S$ với $a + c = 2b$. Mọi chữ số của $2b$ đều là $0$ hoặc $2$. Các chữ số của $a$ và $c$ là $0$ hoặc $1$, nên trong tổng $a + c$ không chữ số nào lớn hơn $2$, và không có nhớ. Vậy tại mỗi vị trí các chữ số thỏa mãn $a_i + c_i = 2b_i$. Nếu $b_i = 0$, thì $a_i = c_i = 0$. Nếu $b_i = 1$, thì $a_i = c_i = 1$. Do đó $a = b = c$.
:::

::: solution exr:fmr-finite-back
Đặt $\delta = d^*(E) > 0$. Chọn $N$ sao cho mỗi tập con của một khoảng có độ dài $N$ với ít nhất $\frac{\delta}{2} N$ phần tử đều chứa một cấp số cộng $k$ số hạng. Điều này làm được theo @cor:fmr-finite, vì một phép tịnh tiến không làm thay đổi gì.

Cho $q \ge 1$. Vì $d^*(E)$ là cận dưới đúng của các số $\frac{s_L}{L}$, có một khoảng $I$ có độ dài $qN$ với ít nhất $\delta qN$ phần tử của $E$. Chia $I$ thành $q$ khoảng có độ dài $N$. Gọi $p$ là số các khoảng chứa ít nhất $\frac\delta2 N$ phần tử của $E$. Khi đó $\delta q N \le pN + q \frac\delta2 N$, nên $p \ge \frac{\delta q}{2}$. Mỗi khoảng trong $p$ khoảng này chứa một cấp số cộng $k$ số hạng của $E$. Với $k \ge 2$ công sai $n$ của nó nhỏ hơn $N$. Với $k = 1$ ta lấy $n = 1$. Vậy có một $n \le N$ thuộc về ít nhất $\frac{\delta q}{2N}$ trong các khoảng này. Các số hạng đầu $a$ của chúng là các phần tử khác nhau của $I$. Do đó tập $E_n$ gồm mọi $a$ với $a, a + n, \dots, a + (k-1)n \in E$ có tỉ lệ ít nhất $\frac{\delta}{2N^2}$ trong $I$.

Số $n$ phụ thuộc vào $q$. Nhưng chỉ có $N$ giá trị, nên có một $n$ xuất hiện với vô hạn $q$. Với $n$ này ta được $d^*(E_n) \ge \frac{\delta}{2N^2} > 0$.
:::

::: solution exr:fmr-van-der-waerden
Gọi $E_1, \dots, E_r$ là các lớp màu. Với mỗi $N$, các tỉ lệ của các lớp trong $\{1, \dots, N\}$ có tổng bằng $1$. Giới hạn trên của một tổng không quá tổng các giới hạn trên, nên $1 \le \sum_i \overline{d}(E_i)$. Có một lớp với $\overline{d}(E_i) \ge \frac1r > 0$. Theo @eq:fmr-two-densities và @thm:fmr-szemeredi, nó chứa các cấp số cộng với mọi độ dài.

Ngoài ra ta biết màu nào là tốt: mọi màu có mật độ trên dương đều tốt. Cùng một màu dùng được cho mọi độ dài.

Đây không phải là một chứng minh mới. Chứng minh của @thm:fmr-compact-extension dùng định lý van der Waerden.
:::

::: solution exr:fmr-rotation
Cho $t \in [-\frac12, \frac12]$ và $x \in [0, \delta)$. Số $x + t$ thuộc $[-\frac12, 1)$. Nếu nó thuộc $A$ modulo $1$, thì chính nó thuộc $[0, \delta)$, vì $\delta \le \frac12$. Ta lặp lại điều này. Vậy $x, x + t, \dots, x + (k-1)t$ thuộc $A$ modulo $1$ khi và chỉ khi các số thực này thuộc $[0, \delta)$. Điều này để lại cho $x$ một khoảng có độ dài $\delta - (k-1) \lvert t \rvert$, nếu số này là dương. Vậy
$$ m\Big( \bigcap_{j<k} (A - jt) \Big) = c_k(t) = \max\big( 0, \; \delta - (k-1) \lVert t \rVert \big) . $$
Hàm $c_k$ liên tục trên đường tròn và các bội của $\alpha$ phân bố đều (@thm:erg-weyl). Vậy giới hạn là
$$ \int_0^1 c_k(t) \, dt = 2 \int_0^{\delta/(k-1)} \big( \delta - (k-1)t \big) \, dt = \frac{\delta^2}{k-1} . $$
Với một ánh xạ trộn yếu, giới hạn là $\delta^k$. Với $k = 2$ cả hai đều là $\delta^2$. Với $k \ge 3$ ta có $\delta^{k-2} \le 2^{-(k-2)} \le \frac{1}{k-1}$, và dấu bằng chỉ xảy ra với $k = 3$ và $\delta = \frac12$. Vậy trừ trường hợp này, phép quay có giới hạn lớn hơn.
:::

::: solution exr:fmr-more-than-half
Cho $d^*(E) = \frac12 + \eta$ với $\eta > 0$. Vì giới hạn là một cận dưới đúng, với mỗi $N$ có một khoảng $I$ có độ dài $N$ với $\lvert E \cap I \rvert \ge (\frac12 + \eta)N$. Số phần tử của $E - n$ trong $I$ là số phần tử của $E$ trong $I + n$, và số này sai khác với $\lvert E \cap I \rvert$ không quá $\lvert n \rvert$. Nếu $E \cap (E - n)$ rỗng, thì
$$ N \ge \lvert E \cap I \rvert + \lvert (E - n) \cap I \rvert \ge (1 + 2\eta)N - \lvert n \rvert . $$
Điều này sai với $N > \frac{\lvert n \rvert}{2\eta}$. Tập các số chẵn có $d^* = \frac12$, và với $n = 1$ giao này rỗng.
:::

::: solution exr:fmr-one-is-enough
Cho $M \ge 1$ và $q = \lceil \frac MN \rceil$. Khi đó $q$ khoảng có độ dài $N$ phủ $\{1, \dots, M\}$. Một tập không chứa cấp số cộng ba số hạng nào có không quá $r_3(N)$ phần tử trong mỗi khoảng đó. Vậy
$$ r_3(M) \le q \, r_3(N) \le \Big( \frac MN + 1 \Big) r_3(N) , \qquad \frac{r_3(M)}{M} \le \frac{r_3(N)}{N} + \frac{r_3(N)}{M} . $$
Vế phải dần tới $\frac{r_3(N)}{N} < \delta$ khi $M \to \infty$.

Với $N = 27$ ta dùng $\lceil \frac{M}{27} \rceil \le \frac{M + 26}{27}$. Vậy $r_3(M) \le \frac{11(M + 26)}{27}$. Số này nhỏ hơn $0.41 M$ khi và chỉ khi $11M + 286 < 11.07M$, tức là $M > 4085.7\ldots$ Vậy $M_0 = 4086$ dùng được.
:::

::: solution exr:fmr-squares
Đặt $f = 1_A$ và gọi $\sigma$ là độ đo phổ của nó trên $\mathbb{T}$, nên $\hat\sigma(n) = \langle U^n f, f \rangle = \mu(A \cap T^{-n}A)$ với $n \ge 0$ (@thm:kpm-herglotz). Các trung bình của $e^{2\pi i n x}$ trên $0 \le n < N$ có môđun không quá $1$. Chúng dần tới $1$ với $x = 0$ và tới $0$ với mọi $x \in \mathbb{T}$ khác. Vậy các trung bình của $\hat\sigma(n)$ dần tới $\sigma(\{0\})$. Theo định lý ergodic trung bình, chúng cũng dần tới $\lVert P f \rVert^2$, trong đó $P$ là phép chiếu lên các hàm bất biến. Vì $1$ bất biến, $\lVert Pf \rVert \ge \langle Pf, 1 \rangle = \langle f, 1 \rangle = \mu(A)$. Do đó $\sigma(\{0\}) \ge \mu(A)^2 > 0$.

Cho $q \ge 1$. Ta xét các thời điểm $(qn)^2$ và các trung bình
$$ \frac1N \sum_{n=0}^{N-1} \mu\big( A \cap T^{-(qn)^2}A \big) = \int \Big( \frac1N \sum_{n=0}^{N-1} e^{2\pi i q^2 n^2 x} \Big) d\sigma(x) . $$
Với $x$ vô tỉ, các trung bình bên trong dần tới $0$, theo @thm:uqe-weyl-polynomial cho đa thức $q^2 x t^2$. Với $x$ hữu tỉ, các số $e^{2\pi i q^2 n^2 x}$ tuần hoàn theo $n$, nên các trung bình dần tới một số $g_q(x)$ với $\lvert g_q(x) \rvert \le 1$. Nếu $q^2 x$ là một số nguyên, thì $g_q(x) = 1$. Vậy các trung bình dần tới $\int_{\mathbb{Q}/\mathbb{Z}} g_q \, d\sigma$, theo định lý hội tụ bị trội.

Bây giờ cho $q = Q!$ và $Q \to \infty$. Với mỗi $x$ hữu tỉ, số $q^2 x$ là một số nguyên với mọi $Q$ lớn. Vậy $\int_{\mathbb{Q}/\mathbb{Z}} g_q \, d\sigma \to \sigma(\mathbb{Q}/\mathbb{Z}) \ge \sigma(\{0\}) > 0$. Do đó với một $q$ nào đó, các trung bình có giới hạn dương. Khi đó $\mu(A \cap T^{-(qn)^2}A) > 0$ với vô hạn $n$, nên với một $n \ge 1$ nào đó.

Cho $E$ là một tập các số nguyên với $d^*(E) > 0$. Với @thm:fmr-correspondence ta tìm được $n \ge 1$ với $d^*(E \cap (E - n^2)) > 0$. Vậy có hai phần tử của $E$ hơn kém nhau bình phương của một số nguyên dương.
:::

::: solution exr:fmr-syndetic
Đặt $p(n) = \mu(A \cap T^{-n}A \cap T^{-2n}A)$ và $f = \mathbb{E}[1_A \mid \mathcal{K}]$ ứng với nhân tử Kronecker.

*Phần compact.* Đặt $p'(n) = \int f \cdot U^n f \cdot U^{2n} f \, d\mu \ge 0$. Theo @thm:fmr-compact có $c > 0$ và $L$ sao cho mỗi khối gồm $L$ số nguyên dương liên tiếp đều chứa một $n$ với $p'(n) \ge c$. Vậy với $N \ge L$, trung bình của $p'$ trên một khoảng bất kỳ gồm $N$ số nguyên dương ít nhất là $\frac{c}{N} \lfloor \frac NL \rfloor \ge \frac{c}{2L}$.

*Hiệu.* Cho $I_i = [M_i, M_i + N_i)$ là các khoảng số nguyên dương với $N_i \to \infty$. Ta chỉ ra rằng các trung bình của $p - p'$ trên $I_i$ dần tới $0$. Để làm điều này, ta đi lại chứng minh của @thm:fmr-roth với các trung bình trên $I_i$ thay cho $[0, N)$. Bổ đề van der Corput đúng cho các trung bình như vậy, với cùng chứng minh. Chứng minh đó chỉ dùng việc dịch tổng đi $h$ vị trí làm nó thay đổi không quá $2hC$. Các trung bình của @eq:fmr-roth-differences trên $I_i$ có cùng giới hạn như trước, vì định lý ergodic trung bình là đều theo thời điểm xuất phát (@eq:bkh-uniform). Vậy các số $\gamma_h$ vẫn như cũ, và các trung bình theo $h$ không thay đổi. Phần còn lại giống như trong phần 2.

*Kết luận.* Giả sử tập các $n$ với $p(n) > 0$ không phải là syndetic. Khi đó có các khoảng $I_i$ gồm các số nguyên dương với $N_i \to \infty$ mà trên đó $p = 0$. Vậy các trung bình của $p'$ trên $I_i$ dần tới $0$. Nhưng chúng ít nhất là $\frac{c}{2L}$ với $i$ lớn. Đây là một mâu thuẫn.
:::

::: solution exr:fmr-skew
*Một mở rộng compact.* Các sóng $e^{2\pi i(kx + ly)}$ với $k, l \in \mathbb{Z}$ có bao tuyến tính trù mật trong $L^2$ của xuyến. Hàm $e^{2\pi i kx}$ đo được theo $\mathcal{Y}$, và $e^{2\pi i y}$ hầu tuần hoàn có điều kiện theo @ex:fmr-skew-net, với $r$ lớn tùy ý. Theo @lem:fmr-ap-algebra, mọi sóng và các tổ hợp tuyến tính của chúng đều hầu tuần hoàn có điều kiện. Vậy $\mathcal{B}$ là một mở rộng compact của $\mathcal{Y}$.

*Không có phổ rời rạc.* Đặt $f = e^{2\pi i y}$. Với $n \ne m$ các hàm $U^n f$ và $U^m f$ chứa các thừa số $e^{2\pi i nx}$ và $e^{2\pi i mx}$, nên chúng trực giao, và $\lVert U^n f - U^m f \rVert = \sqrt2$. Một hình cầu bán kính $\frac12$ chứa không quá một điểm của quỹ đạo, nên quỹ đạo không hoàn toàn bị chặn. Trong @sec:fmr-extremes ta đã thấy rằng với một hệ có phổ rời rạc, mọi quỹ đạo trong $L^2$ đều hoàn toàn bị chặn.
:::

::: solution exr:fmr-product
Cho $T$ tác động lên $(X, \mu)$ và $S$ lên $(Z, \nu)$. Theo phần 4 của @thm:wmx-forms, áp dụng cho $S$, tích với ánh xạ ergodic $T$ là ergodic.

*Phép nối.* Theo định lý Fubini, $\mathbb{E}[f \mid \mathcal{Y}](x, z) = \int f(x, w) \, d\nu(w)$ với $f$ bị chặn trên $X \times Z$. Vậy theo @eq:edc-relative-integral
$$ \int f(x, z) \, g(x', z') \, d\lambda = \int_X \int_Z \int_Z f(x, z) \, g(x, z') \, d\nu(z) \, d\nu(z') \, d\mu(x) . $$
Độ đo $\lambda$ là độ đo duy nhất có tính chất này. Vậy $\lambda$ là ảnh của $\mu \times \nu \times \nu$ qua ánh xạ $\big( x, z, z' \big) \mapsto \big( (x, z), (x, z') \big)$. Ánh xạ này là đơn ánh, và nó biến ánh xạ $T \times (S \times S)$ thành $(T \times S) \times (T \times S)$.

*Tính ergodic.* Theo phần 3 của @thm:wmx-forms, $S \times S$ trộn yếu. Theo phần 4, tích của nó với ánh xạ ergodic $T$ là ergodic. Vậy $(T \times S) \times (T \times S)$ ergodic đối với $\lambda$.
:::

::: solution exr:fmr-many
Ta có thể giả sử $\delta \le 1$. Theo @cor:fmr-finite có một $m \ge 3$ với $r_3(m) < \frac{\delta m}{4}$. Cho $N \ge m$, cho $A \subseteq \{1, \dots, N\}$ có ít nhất $\delta N$ phần tử, và đặt $D = \lfloor \frac Nm \rfloor \ge \frac{N}{2m}$.

*Các cấp số cộng dài.* Cho $1 \le d \le D$, và cho $P_{a,d} = \{a, a + d, \dots, a + (m-1)d\}$ với $a \in \mathbb{Z}$. Mỗi phần tử của $A$ thuộc $P_{a,d}$ với đúng $m$ giá trị của $a$. Vậy $\sum_a \lvert A \cap P_{a,d} \rvert = m \lvert A \rvert \ge \delta m N$. Chỉ các $a$ với $1 - (m-1)d \le a \le N$ có vai trò, và có không quá $N + md \le 2N$ số như vậy. Gọi $G_d$ là số các $a$ với $\lvert A \cap P_{a,d} \rvert \ge \frac{\delta m}{4}$. Khi đó
$$ \delta m N \le G_d \, m + 2N \cdot \frac{\delta m}{4} , \qquad \text{nên} \qquad G_d \ge \frac{\delta N}{2} . $$

*Các cấp số cộng ngắn.* Nếu $\lvert A \cap P_{a,d} \rvert \ge \frac{\delta m}{4} > r_3(m)$, thì $A \cap P_{a,d}$ chứa một cấp số cộng ba số hạng, vì $P_{a,d}$ là một ảnh của $\{1, \dots, m\}$. Điều này xảy ra với ít nhất $D \cdot \frac{\delta N}{2} \ge \frac{\delta N^2}{4m}$ cặp $(a, d)$.

*Mỗi cấp số cộng được đếm bao nhiêu lần?* Cho $x, x + e, x + 2e$ là các số hạng của $P_{a,d}$. Khi đó $e = id$ với $1 \le i < m$, và $x = a + jd$ với $0 \le j < m$. Các số $i$ và $j$ xác định $d$ và $a$. Vậy mỗi cấp số cộng được đếm không quá $m^2$ lần, và $A$ chứa ít nhất
$$ \frac{\delta}{4 m^3} \, N^2 $$
cấp số cộng ba số hạng. Vậy $c = \frac{\delta}{4m^3}$ và $N_0 = m$ dùng được.
:::

::: solution exr:fmr-commuting
*1.* Các ánh xạ $T_j = T^{j - 1}$ với $j = 1, \dots, k$ giao hoán với nhau, và $T_1$ là ánh xạ đồng nhất.

*2.* Đặt $X = \{0, 1\}^{\mathbb{Z}^d}$, một không gian mêtric compact, và với $v \in \mathbb{Z}^d$ đặt $(T_v x)_u = x_{u + v}$. Các phép đồng phôi này giao hoán với nhau. Đặt $A = \{ x : x_0 = 1 \}$, và gọi $\omega \in X$ là hàm chỉ thị của $E$. Có các khối lập phương $Q_i$ với độ dài cạnh $N_i \to \infty$ sao cho tỉ lệ của $E$ trong $Q_i$ dần tới $d^*(E)$. Gọi $\mu_i$ là trung bình của các khối lượng điểm tại $T_u \omega$ với $u \in Q_i$. Như trong chứng minh của @thm:fmr-correspondence, một dãy con hội tụ tới một độ đo xác suất $\mu$ tại mỗi hàm liên tục. Các khối lập phương $Q_i$ và $Q_i + v$ khác nhau tại không quá $C_v N_i^{d-1}$ điểm. Vậy các tích phân của $f \circ T_v$ và của $f$ đối với $\mu_i$ khác nhau không quá $\max \lvert f \rvert \, C_v / N_i$, và mỗi $T_v$ bảo toàn $\mu$. Ta có $\mu(A) = d^*(E) > 0$.

Đặt $V = \{ v_1, \dots, v_k \}$. Định lý cho các ánh xạ $T_{v_1}, \dots, T_{v_k}$ cho một $n \ge 1$ sao cho $W = \bigcap_j T_{v_j}^{-n}A$ có $\mu(W) > 0$. Tập $W$ vừa mở vừa đóng, nên $\mu(W)$ là giới hạn của $\mu_i(W)$. Đây là tỉ lệ các $u \in Q_i$ với $u + n v_j \in E$ với mọi $j$. Vậy có một $u$ như vậy, và ta lấy $a = u$.

*3.* Tập $V = \{ (0, 0), (1, 0), (0, 1) \}$ cho góc cần tìm. Bây giờ cho $E \subseteq \mathbb{Z}$ với $\delta = d^*(E) > 0$, và đặt $E' = \{ (a, b) \in \mathbb{Z}^2 : a + 2b \in E \}$. Với mỗi $N$ có một khoảng $[M, M + N)$ chứa ít nhất $\delta N$ phần tử của $E$. Với mỗi phần tử $e$ như vậy và mỗi $b$ với $0 \le b < N$, điểm $(e - 2b, b)$ thuộc $E'$ và thuộc hình vuông $[M - 2N, M + N) \times [0, 3N)$. Vậy tỉ lệ của $E'$ trong hình vuông này ít nhất là $\frac{\delta N^2}{9N^2} = \frac\delta9$, và $d^*(E') \ge \frac\delta9$. Do đó $E'$ chứa một góc $(a, b), (a + n, b), (a, b + n)$. Ba số $a + 2b$, $a + 2b + n$ và $a + 2b + 2n$ thuộc $E$.
:::

::: solution exr:fmr-compute
Chương trình cho @alg:fmr-r3 tìm ra các giá trị và các tập này. Bảng cho thấy các $N$ với $r_3(N) > r_3(N - 1)$. Với mọi $N \le 40$ khác, giá trị và tập là của số $N$ cuối cùng trước đó trong bảng.

| $N$ | $r_3(N)$ | một tập lớn nhất |
| --- | --- | --------------- |
| $1$ | $1$ | $1$ |
| $2$ | $2$ | $1, 2$ |
| $4$ | $3$ | $1, 3, 4$ |
| $5$ | $4$ | $1, 2, 4, 5$ |
| $9$ | $5$ | $1, 2, 6, 8, 9$ |
| $11$ | $6$ | $1, 2, 7, 8, 10, 11$ |
| $13$ | $7$ | $1, 3, 4, 9, 10, 12, 13$ |
| $14$ | $8$ | $1, 2, 4, 5, 10, 11, 13, 14$ |
| $20$ | $9$ | $1, 3, 6, 7, 12, 14, 15, 19, 20$ |
| $24$ | $10$ | $1, 2, 6, 7, 9, 14, 18, 20, 23, 24$ |
| $26$ | $11$ | $1, 3, 4, 8, 9, 11, 16, 20, 22, 25, 26$ |
| $30$ | $12$ | $1, 3, 4, 8, 9, 11, 20, 22, 23, 27, 28, 30$ |
| $32$ | $13$ | $1, 2, 5, 7, 10, 11, 14, 22, 24, 25, 29, 31, 32$ |
| $36$ | $14$ | $1, 2, 5, 7, 10, 11, 14, 16, 24, 28, 29, 33, 35, 36$ |
| $40$ | $15$ | $1, 3, 4, 9, 10, 12, 13, 27, 28, 30, 31, 36, 37, 39, 40$ |

Tập ứng với $N = 40$ gồm các phần tử dương của $S$ không vượt quá $40$, trong đó $S$ là tập các số có các chữ số $0$ và $1$ trong cơ số $3$. Vậy ở đó $S$ cho một tập lớn nhất. Các tập ứng với $N = 13$ và $N = 4$ cũng thuộc loại này. Tập ứng với $N = 14$ gồm các phần tử của $1 + S$.
:::

::: solution exr:fmr-lean
Mathlib đếm trong $\{0, \dots, 8\}$. Một phép tịnh tiến đi $1$ cho $\{1, \dots, 9\}$ và không làm thay đổi cấp số cộng nào.

```lean
import Mathlib.Combinatorics.Additive.AP.Three.Defs

/-- The set `{1, 2, 4, 8, 9}`, moved down by 1. -/
theorem five_free :
    ThreeAPFree (({0, 1, 3, 7, 8} : Finset ℕ) : Set ℕ) := by
  decide

theorem r3_nine : rothNumberNat 9 = 5 := by
  decide +kernel
```

Định lý thứ nhất nói rằng tập của @exr:fmr-five không chứa cấp số cộng ba số hạng nào. Định lý thứ hai còn nói rằng không có tập sáu phần tử nào dùng được. Số `rothNumberNat 9` được định nghĩa bằng một phép tìm kiếm qua hữu hạn tập, nên nhân của Lean tính được nó. Mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
