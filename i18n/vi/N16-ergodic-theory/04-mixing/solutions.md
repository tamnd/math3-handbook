---
title: "Lời giải"
source: content/N16-ergodic-theory/04-mixing/solutions.md
source_hash: "15e0931d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wmx-opening
1. Theo lập luận của @eq:wmx-translation độ đo là $\frac12 - \lVert \frac n3 \rVert_{\mathbb{Z}}$. Giá trị này là $\frac16$, $\frac16$ và $\frac12$ với $n = 1, 2, 3$.
2. Nó là $\frac14$ với mỗi $n \ge 0$. Hàm $1_B$ chỉ có các sóng $e_{(0, l)}$. Theo công thức cho $M^n$ hàm $1_B \circ T^n$ có các sóng $e_k$ với $k = (l F_{2n}, l F_{2n-1})$, trong đó $F_{-1} = 1$. Với $l \ne 0$ tọa độ thứ hai khác $0$, nhưng $1_A$ chỉ có các sóng với tọa độ thứ hai bằng $0$. Vậy chỉ có sóng hằng là chung.
:::

::: answer chk:wmx-averages
1. Có. Phương trình $\pi_2 = \frac12 \pi_2$ cho trạng thái cuối dẫn đến $\pi_2 = 0$, và khi đó $\pi = (\frac25, \frac35, 0)$. Phần $P_S$ có các hàng $(\frac12, \frac12)$ và $(\frac13, \frac23)$, đều dương, nên nó bất khả quy. Bản thân ma trận đã cho thì không bất khả quy.
2. Với mọi $a$ có $\lvert a \rvert \ge 2$. Trị riêng của ma trận cỡ $1 \times 1$ là $a$, và nó là một căn của đơn vị khi và chỉ khi $a = \pm 1$.
3. Với $A = [0, \frac12)$ các số hạng là $\frac12, 0, \frac12, 0, \dots$, nên giới hạn là $\frac14 = m(A)^2$. Với $A = [0, \frac14)$ các số hạng là $\frac14, 0, \frac14, 0, \dots$, nên giới hạn là $\frac18$ chứ không phải $\frac1{16}$. Giá trị thứ nhất không cho thấy điều gì: @prop:wmx-cesaro đòi hỏi mọi cặp tập, và giá trị thứ hai cho thấy rằng $R$ không ergodic.
:::

::: answer chk:wmx-mixing
1. Nếu $\mu(A) = 0$, cả hai vế là $0$. Nếu $\mu(A) = 1$, thì $\mu(A \cap T^{-n}B) = \mu(T^{-n}B) = \mu(B)$.
2. Chỉ trong một trường hợp tầm thường. Với $B = A$ điều kiện là $\mu(A) = \mu(A)^2$, nên mỗi tập đo được có độ đo $0$ hoặc $1$. Hệ có một điểm là một ví dụ.
3. Theo @ex:wmx-markov nó là $\frac56 (P^n)_{01} = \frac56 \cdot \frac16 (1 - 0.4^n)$. Giới hạn là $\frac{5}{36} = \mu[0]\mu[1]$.
:::

::: answer chk:wmx-weak
1. Các lũy thừa của $2$ có mật độ $0$, vì nhiều nhất $1 + \log_2 N$ số trong chúng không vượt quá $N$. Tập kia thì không. Với $N = 2 \cdot 10^m$ nó chứa mọi $n$ có $10^m \le n < N$, tức là một nửa các số nhỏ hơn $N$.
2. Có. Hai tập ngoại lệ có mật độ $0$, và hợp của chúng cũng vậy. Bên ngoài hợp này cả hai dãy đều hội tụ.
3. Có. Nếu $T^{-1}A = A$, thì $A \times Y$ bất biến dưới $T \times S$ và có độ đo $\mu(A)$. Vậy số này là $0$ hoặc $1$. Điều tương tự đúng cho $S$.
:::

::: answer chk:wmx-eigenfunctions
1. Cho $f = \sum_k c_k e_k$. Khi đó $f \circ T = \sum_k c_k e_{2k}$. So sánh với $\lambda f$, trong đó $\lambda \ne 0$: với $k$ lẻ ta được $c_k = 0$, và với mỗi $k$ ta được $c_k = \lambda c_{2k}$. Vậy $c_{2^s k} = \lambda^{-s} c_k = 0$ với $k$ lẻ và $s \ge 0$. Mỗi số nguyên trừ $0$ có dạng này, nên $f = c_0$.
2. Hàm này bị chặn, nên nó là một hàm riêng và là hằng số. Giá trị của nó khác $0$, nên $\lambda = 1$.
3. Các căn bậc $q$ của đơn vị. Từ $f(x + 1) = \lambda f(x)$ ta được $f(x) = f(x + q) = \lambda^q f(x)$, nên $\lambda^q = 1$. Với mỗi $\lambda$ như vậy hàm $f(x) = \lambda^x$ là một hàm riêng.
:::

::: answer chk:wmx-orders
1. Ta có $u_{n+h} \overline{u_n} = e^{2 \pi i h^2 \alpha} e^{2 \pi i n \cdot 2h\alpha}$. Với $h \ge 1$ số $2h\alpha$ không phải là số nguyên, nên các trung bình theo $n$ của dãy cấp số nhân này dần tới $0$, và $\gamma_h = 0$. Chỉ còn lại $\gamma_0 = 1$, nên bổ đề cho $\frac1N \sum_{n<N} e^{2 \pi i n^2 \alpha} \to 0$. Điều tương tự đúng cho $k\alpha$ với mỗi số nguyên $k \ne 0$. Vậy các trung bình của mỗi đa thức lượng giác tại các điểm $n^2 \alpha \bmod 1$ dần tới tích phân của nó. Bằng phép xấp xỉ đều, điều tương tự đúng cho mỗi hàm liên tục trên đường tròn.
2. Với $k = 2$ phương trình là $\langle u_{n+h}, u_n \rangle = \int F_1 (F_2 \circ T^n) \, d\mu$ với $F_1 = (f_1 \circ T^h) \overline{f_1}$ và $F_2 = (f_2 \circ T^{2h}) \overline{f_2}$. Vế trái là tích phân của $f_1(T^{n+h}x) f_2(T^{2n+2h}x) \overline{f_1(T^n x)} \, \overline{f_2(T^{2n}x)}$. Đây là $F_1(T^n x) F_2(T^{2n}x)$, nên nó là hàm $F_1 (F_2 \circ T^n)$ tại điểm $T^n x$. Ánh xạ $T^n$ bảo toàn $\mu$.
:::

::: answer chk:wmx-chacon
1. Ta có $B_2 = 0010\,0010\,1\,0010$, với $9$ ký hiệu không và $4$ ký hiệu một.
2. Đúng các số $\lambda$ có $\lambda^{3^n} = 1$ với một $n \ge 0$ nào đó. Các tháp có chiều cao $3^n$ và lấp đầy khoảng đầu tiên, và tầng trên cùng của tháp $n$ đi vào tầng dưới cùng của nó. Vậy nếu $\lambda^{3^n} = 1$, thì hàm có giá trị $\lambda^i$ trên tầng $i$ của tháp $n$ là một hàm riêng. Ngược lại, ánh xạ là ergodic theo cùng chứng minh ấy, và chứng minh tính trộn yếu cho $\lambda^{3^n} \to 1$, bởi vì @lem:wmx-full-level cho một tầng trong mỗi tháp lớn. Đặt $\lambda^{3^n} = e^{2 \pi i t_n}$ với $\lvert t_n \rvert \le \frac12$ và $t_n \to 0$. Với $n$ lớn ta có $t_{n+1} = 3 t_n$. Một dãy như vậy chỉ dần tới $0$ nếu $t_n = 0$ với $n$ lớn.
3. Ở một chỗ: phần ba ở giữa cần $h + 1$ bước để quay lại, còn phần ba bên trái cần $h$ bước. Vậy $\lambda^h$ và $\lambda^{h+1}$ đều gần $1$, và $\lambda$ cũng vậy.
:::

::: answer chk:wmx-generic
1. Có. Với một khoảng $A$ các tập $R_{\alpha_j}A$ và $R_\alpha A$ khác nhau trên một tập có độ đo nhiều nhất $2 \lVert \alpha_j - \alpha \rVert_{\mathbb{Z}}$. Vậy sự hội tụ đúng với các hợp hữu hạn của các khoảng. Với mỗi tập Borel $A$ và $\varepsilon > 0$ có một hợp hữu hạn $D$ các khoảng với $m(A \mathbin{\triangle} D) < \varepsilon$ (@lem:indep-approximation), và mọi ánh xạ ở đây đều bảo toàn $m$. Vậy giới hạn trên của $m(R_{\alpha_j}A \mathbin{\triangle} R_\alpha A)$ nhiều nhất là $2 \varepsilon$.
2. Không. Theo @thm:baire-category giao của hai tập sẽ trù mật trong $G$, nhưng nó rỗng.
:::

::: answer chk:wmx-computing
1. Ta có $B_1 = 0010$ và $h_1 = 4$. Chỗ $0$ đi tới $2$, một tầng đệm. Chỗ $1$ đi tới $3$, nơi có ký hiệu không, và cộng thêm $2$. Chỗ $3$ đi tới $5$, nằm bên ngoài. Các chỗ $5 - 4 = 1$ và $0$ có ký hiệu không, và mỗi chỗ cộng thêm $1$. Vậy $p = 4$, và độ đo là $\frac49$.
2. Cần $2.5 \cdot 10^7$ điểm. Vì $\hat p (1 - \hat p) \le \frac14$, sai số nhiều nhất là $\frac{1}{2 \sqrt N}$, và số này nhiều nhất là $10^{-4}$ với $\sqrt N \ge 5000$.
:::

## Lời giải

::: solution exr:wmx-doubling
Với $n = 0$ độ đo là $\frac12$. Với $n \ge 1$ tập $A \cap T^{-n}A$ là tập các $x$ có chữ số nhị phân thứ $1$ và chữ số nhị phân thứ $n + 1$ đều bằng $0$. Theo @prop:mps-digits độ đo là $\frac14$.
:::

::: solution exr:wmx-rotation-sets
Lấy $A = B = [0, \frac14)$. Các điểm $0, \alpha, \dots, j\alpha$ của đường tròn khác nhau, và có hai điểm trong chúng cách nhau nhiều nhất $\frac1j$. Vậy có các số $n_j \ge 1$ với $\lVert n_j \alpha \rVert_{\mathbb{Z}} \le \frac1j$, và chúng nhận vô hạn giá trị bởi vì không có $n\alpha$ nào là số nguyên. Nếu $\lVert n\alpha \rVert_{\mathbb{Z}} \le \frac14$, thì $m(A \cap R_\alpha^{-n}A) = \frac14 - \lVert n\alpha \rVert_{\mathbb{Z}}$. Dọc theo các $n_j$ số này dần tới $\frac14$ chứ không tới $\frac{1}{16}$.
:::

::: solution exr:wmx-order-four
Không. Các trị riêng là $\pm i$, và $i^4 = 1$, nên @thm:wmx-toral áp dụng được. Ánh xạ là $(x, y) \mapsto (-y, x)$. Hàm $\cos 2 \pi x + \cos 2 \pi y$ là bất biến và không phải là hằng số.
:::

::: solution exr:wmx-three-states
Cho các trạng thái đi vòng quanh: $P_{01} = P_{12} = P_{20} = 1$ và mọi phần tử khác là $0$, với $\pi = (\frac13, \frac13, \frac13)$. Ma trận này bất khả quy, nên phép dịch là ergodic theo @thm:wmx-markov. Mỗi lũy thừa của $P$ là một ma trận hoán vị, nên nó có những phần tử bằng $0$. Do đó $P$ không nguyên thủy, và phép dịch không trộn theo @thm:wmx-mixing-examples.
:::

::: solution exr:wmx-factor
Cho $\varphi : X' \to Y$ là một ánh xạ nhân tử tới $(Y, \mathcal{C}, \nu, S)$ và $A, B \in \mathcal{C}$. Đặt $A' = \varphi^{-1}A$ và $B' = \varphi^{-1}B$, hai tập con của $X'$. Với $x \in X'$ ta có $\varphi(T^n x) = S^n \varphi(x)$, nên $\varphi^{-1}(A \cap S^{-n}B) = A' \cap T^{-n}B'$, sai khác các điểm nằm ngoài $X'$. Tập $X'$ có độ đo toàn phần, nên
$$ \nu(A \cap S^{-n}B) = \mu(A' \cap T^{-n}B') \to \mu(A')\mu(B') = \nu(A)\nu(B) . $$
Tương tự, một nhân tử của một hệ trộn yếu là trộn yếu.
:::

::: solution exr:wmx-power-mixing
Các số $\mu(A \cap T^{-kn}B)$ với $n = 1, 2, \dots$ là một dãy con của các số $\mu(A \cap T^{-n}B)$, nên chúng có cùng giới hạn $\mu(A)\mu(B)$.
:::

::: solution exr:wmx-power-weak
Cho $T$ trộn yếu và đặt $b_m = \lvert \mu(A \cap T^{-m}B) - \mu(A)\mu(B) \rvert$. Các số $kn$ với $n < N$ nằm trong số các $m < kN$, nên
$$ \frac1N \sum_{n<N} b_{kn} \le k \cdot \frac{1}{kN} \sum_{m<kN} b_m \to 0 , $$
và $T^k$ trộn yếu.

Cho $T^k$ trộn yếu và $f \circ T = \lambda f$. Khi đó $f \circ T^k = \lambda^k f$, nên $f$ là một hàm riêng của $T^k$ và là hằng số theo @thm:wmx-eigenfunctions. Cũng định lý ấy cho thấy rằng $T$ trộn yếu.

Với “ergodic” chỉ có một chiều đúng. Nếu $T^k$ là ergodic, thì $T$ cũng vậy, vì một tập bất biến dưới $T$ cũng bất biến dưới $T^k$. Nhưng hệ của @ex:wmx-swap là ergodic, và bình phương của nó là ánh xạ đồng nhất trên hai điểm có độ đo $\frac12$, sai khác một tập không.
:::

::: solution exr:wmx-dense-family
*Từ 1 suy ra 3.* Lấy họ các hàm chỉ thị. Bao tuyến tính của họ này trù mật, và $\langle U^n 1_B, 1_A \rangle = \mu(A \cap T^{-n}B)$.

*Từ 3 suy ra 2.* Đặt $b_n(f, g) = \langle U^n f, g \rangle - \int f \, d\mu \int \overline{g} \, d\mu$. Biểu thức này tuyến tính theo $f$, tuyến tính liên hợp theo $g$, và $\lvert b_n(f, g) \rvert \le 2 \lVert f \rVert \lVert g \rVert$. Vậy $b_n(f, g) \to 0$ với mọi $f, g$ trong bao tuyến tính. Cho $f, g \in L^2$ và $0 < \varepsilon < 1$, và lấy $f', g'$ trong bao tuyến tính với $\lVert f - f' \rVert < \varepsilon$ và $\lVert g - g' \rVert < \varepsilon$. Khi đó
$$ \lvert b_n(f, g) \rvert \le \lvert b_n(f', g') \rvert + \lvert b_n(f - f', g) \rvert + \lvert b_n(f', g - g') \rvert \le \lvert b_n(f', g') \rvert + 2 \varepsilon \lVert g \rVert + 2 (\lVert f \rVert + 1) \varepsilon . $$
Giới hạn trên của vế trái nhiều nhất là một hằng số nhân với $\varepsilon$, với mỗi $\varepsilon$.

*Từ 2 suy ra 1.* Lấy $f = 1_B$ và $g = 1_A$.
:::

::: solution exr:wmx-simple
Cho $f \circ T = \lambda f$. Vì $\lvert \lambda \rvert = 1$, hàm $\lvert f \rvert$ là bất biến. Vậy nó là hằng số hầu khắp nơi, theo @thm:mps-ergodic-forms, và hằng số ấy khác $0$.

Cũng cho $g \circ T = \lambda g$, với $g$ không bằng $0$ hầu khắp nơi. Khi đó $\lvert g \rvert = r > 0$ hầu khắp nơi. Hàm $f \overline{g}$ thỏa mãn $(f \overline{g}) \circ T = \lambda \overline{\lambda} f \overline{g} = f \overline{g}$, nên nó là một hằng số $c$. Nhân với $g$: $r^2 f = c g$.
:::

::: solution exr:wmx-rotation-test
Nếu $T$ trộn yếu, thì mọi tích này là ergodic theo dạng 4 của @thm:wmx-forms.

Cho $T$ ergodic và không trộn yếu. Theo @thm:wmx-eigenfunctions có một hàm riêng $f$ không phải là hằng số, với một trị riêng $\lambda$. Ở đây $\lambda \ne 1$, bởi vì các hàm bất biến của một hệ ergodic là hằng số. Theo @exr:wmx-simple ta có thể giả sử $\lvert f \rvert = 1$. Viết $\lambda = e^{2 \pi i \alpha}$.

Nếu $\alpha$ vô tỉ, cho $S = R_\alpha$, một ánh xạ ergodic, và $F(x, y) = f(x) e^{-2 \pi i y}$. Khi đó $F(Tx, Sy) = \lambda f(x) e^{-2 \pi i \alpha} e^{-2 \pi i y} = F(x, y)$. Hàm $F$ có môđun $1$ và tích phân $0$, vì tích phân theo $y$ là $0$. Vậy nó bất biến và không phải là hằng số, và $T \times S$ không ergodic.

Nếu $\alpha = p/q$ ở dạng tối giản, thì $q \ge 2$ vì $\lambda \ne 1$. Cho $S$ là hệ tuần hoàn có $q$ điểm và $F(x, y) = f(x) e^{-2 \pi i p y / q}$. Hàm này xác định tốt modulo $q$ và bất biến dưới $T \times S$. Nó có môđun $1$, và tổng của nó theo $y$ là $0$. Vậy $T \times S$ không ergodic.
:::

::: solution exr:wmx-doubling-orders
Cho $T$ là ánh xạ nhân đôi. Trước hết cho mỗi $A_i$ là một hợp của các khoảng nhị phân có độ dài $2^{-s}$, với cùng một $s$. Khi đó $x \in T^{-n}A_i$ chỉ phụ thuộc vào các chữ số nhị phân $n + 1, \dots, n + s$ của $x$. Đặt $n_1 = 0$. Nếu mọi khoảng hở $n_{i+1} - n_i$ ít nhất là $s$, thì các tập $T^{-n_i}A_i$ phụ thuộc vào các chữ số khác nhau. Theo @prop:mps-digits các chữ số độc lập, nên
$$ m(A_1 \cap T^{-n_2}A_2 \cap \dots \cap T^{-n_k}A_k) = m(A_1) m(A_2) \cdots m(A_k) . $$
Bây giờ cho các $A_i$ là các tập Borel và $\varepsilon > 0$. Theo @lem:indep-approximation có $s$ và các hợp $A_i'$ của các khoảng nhị phân có độ dài $2^{-s}$ với $m(A_i \mathbin{\triangle} A_i') < \varepsilon$. Thay lần lượt từng tập. Vế trái thay đổi nhiều nhất $k \varepsilon$, vì $T$ bảo toàn $m$, và tích ở vế phải cũng thay đổi nhiều nhất $k \varepsilon$. Vậy với mọi khoảng hở ít nhất là $s$, hai vế khác nhau nhiều nhất $2k\varepsilon$.

Với một phép dịch Bernoulli một phía, hãy dùng cùng chứng minh ấy với các ký hiệu $x_n, \dots, x_{n+s-1}$ thay cho các chữ số. Với một phép dịch hai phía, hãy lấy các tập $A_i'$ phụ thuộc vào $x_{-s}, \dots, x_s$, và các khoảng hở ít nhất là $2s + 1$.
:::

::: solution exr:wmx-blum-hanson
Trừ đi hằng số $\int f \, d\mu$, để có $\int f \, d\mu = 0$. Đặt $b_m = \lvert \langle U^m f, f \rangle \rvert$. Theo @prop:wmx-dense-family $b_m \to 0$, và $b_m \le \lVert f \rVert^2$. Với $i \ge j$ ta có $\langle U^{n_i} f, U^{n_j} f \rangle = \langle U^{n_i - n_j} f, f \rangle$, bởi vì $U$ bảo toàn tích vô hướng. Vậy
$$ \Big\lVert \frac1N \sum_{i=1}^{N} f \circ T^{n_i} \Big\rVert^2 \le \frac{1}{N^2} \sum_{i, j = 1}^{N} b_{\lvert n_i - n_j \rvert} . $$
Cho $\varepsilon > 0$ và chọn $K$ với $b_m < \varepsilon$ với mọi $m \ge K$. Các số $n_i$ là các số nguyên khác nhau theo thứ tự tăng, nên $\lvert n_i - n_j \rvert \ge \lvert i - j \rvert$. Có nhiều nhất $2KN$ cặp với $\lvert i - j \rvert < K$. Vế phải nhiều nhất là $\frac{2K}{N} \lVert f \rVert^2 + \varepsilon$, và giới hạn trên của nó nhiều nhất là $\varepsilon$.
:::

::: solution exr:wmx-isometry
Cho $T$ trộn yếu. Khoảng cách $d : X \times X \to \mathbb{R}$ liên tục, và $d(Tx, Ty) = d(x, y)$. Vậy nó là một hàm bất biến của $T \times T$. Tích này là ergodic theo @thm:wmx-forms, nên $d$ bằng một hằng số $c$ hầu khắp nơi. Tập $\{ (x, y) : d(x, y) \ne c \}$ là tập mở. Nếu nó khác rỗng, nó chứa một tích $V \times W$ của các tập mở khác rỗng, có độ đo $\mu(V)\mu(W) > 0$. Vậy nó rỗng, và $d = c$ khắp nơi. Trên đường chéo $d = 0$, nên $c = 0$, và $X$ là một điểm.
:::

::: solution exr:wmx-chacon-measure
1. Ta có $h_0 = 1 = \frac12 (3 - 1)$. Nếu $h_n = \frac12 (3^{n+1} - 1)$, thì $3h_n + 1 = \frac12 (3^{n+2} - 3 + 2) = \frac12 (3^{n+2} - 1) = h_{n+1}$. Cho $a$ là độ dài của khoảng đầu tiên. Bước từ tháp $n$ tới tháp $n + 1$ thêm một tầng đệm có độ dài $3^{-n-1} a$. Tổng theo $n \ge 0$ là $a (\frac13 + \frac19 + \cdots) = \frac{a}{2}$. Với $a = \frac23$ toàn không gian có độ đo $\frac23 + \frac13 = 1$.
2. Trong bước $n$ các tầng đệm có độ dài $3^{-n-1}$. Vậy độ đo của toàn không gian là $1 + \sum_{n \ge 0} s_n 3^{-n-1}$, và nó hữu hạn khi và chỉ khi $\sum_n s_n 3^{-n} < \infty$. Nếu $s_n = h_n$, thì $h_{n+1} = 4 h_n$ và $s_n = 4^n$. Các số hạng $(\frac43)^n$ thậm chí không dần tới $0$, nên độ đo là vô hạn. Khi đó ánh xạ là một ánh xạ có độ đo bất biến vô hạn.
:::

::: solution exr:wmx-halmos
Mọi mệnh đề đều được hiểu là sai khác các tập không. Nếu $T_j \to T$ trong $G$, thì $m(T_j^{-1}A \mathbin{\triangle} T^{-1}A) = m(A \mathbin{\triangle} T_jT^{-1}A) = m(T(T^{-1}A) \mathbin{\triangle} T_j(T^{-1}A)) \to 0$. Bằng quy nạp $m(T_j^{-n}A \mathbin{\triangle} T^{-n}A) \to 0$ với mỗi $n \ge 1$, bởi vì $T_j^{-n}A$ và $T_j^{-1}(T^{-(n-1)}A)$ khác nhau trên một tập có độ đo $m(T_j^{-(n-1)}A \mathbin{\triangle} T^{-(n-1)}A)$. Vậy $T \mapsto m(C \cap T^{-n}D)$ liên tục trên $G$ với mọi tập Borel $C, D$ và mỗi $n$. Tôpô này đến từ một mêtric, nên ta chỉ cần xét các dãy.

*Phần 1.* Cho $C_1, C_2, \dots$ là các hợp hữu hạn của các khoảng $[a, b)$ có đầu mút hữu tỉ. Với $r \ge 1$ cho $O_r$ là tập các $T \in G$ sao cho có một $n \ge 1$ thỏa mãn
$$ \lvert m(C_i \cap T^{-n}C_j) - m(C_i)m(C_j) \rvert < \tfrac1r \qquad \text{với mọi } i, j \le r . $$
Tập $O_r$ là hợp theo $n$ của các tập mở, nên nó mở. Ta chứng tỏ rằng $\bigcap_r O_r$ là tập các ánh xạ trộn yếu.

Cho $T$ trộn yếu. Theo dạng 2 của @thm:wmx-forms mỗi bất đẳng thức trong $r^2$ bất đẳng thức này đúng với mọi $n$ bên ngoài một tập có mật độ $0$. Vậy có một $n$ nào đó thỏa mãn tất cả chúng, và $T \in O_r$.

Cho $T \in O_r$ với mỗi $r$, với các số $n_r$. Khi đó $\langle U^{n_r} 1_D, 1_C \rangle \to m(C)m(D)$ với mọi tập $C, D$ của danh sách. Các khoảng có đầu mút hữu tỉ, cùng với $\emptyset$, tạo thành một π-hệ, nên theo @lem:wmx-pi-dense các hàm $1_C$ sinh ra một không gian con trù mật. Như trong @exr:wmx-dense-family ta suy ra $\langle U^{n_r} f, g \rangle \to \int f \, dm \int \overline{g} \, dm$ với mọi $f, g \in L^2$. Cho $f$ là một hàm riêng với trị riêng $\lambda$. Khi đó $\lvert \langle U^{n_r} f, f \rangle \rvert = \lvert \lambda^{n_r} \rvert \lVert f \rVert^2 = \lVert f \rVert^2$, nên $\lvert \int f \, dm \rvert^2 = \lVert f \rVert^2$. Đây là dấu bằng trong bất đẳng thức Cauchy-Schwarz cho $f$ và $1$, nên $f$ là hằng số. Theo @thm:wmx-eigenfunctions $T$ trộn yếu.

*Phần 2.* Cho $T \in G$, cho $A_1, \dots, A_l$ là các tập Borel và $\varepsilon > 0$. Ta tìm một $S \in G$ trộn yếu với $m(SA_i \mathbin{\triangle} TA_i) < \varepsilon$ với mỗi $i$. Theo @lem:indep-approximation ta có thể thay các $A_i$ bằng các hợp của các khoảng nhị phân, với cái giá là một phần nhỏ của $\varepsilon$. Vậy ta chỉ cần xét $q = 2^s$ khoảng nhị phân $I_1, \dots, I_q$ có cùng độ dài $2^{-s}$, với $\varepsilon / q$ thay cho $\varepsilon$. Ta lại viết $\varepsilon$.

*Một hoán vị của các khoảng.* Cho $0 < \delta < 1$. Các tập $TI_i$ chia $[0, 1)$ thành các phần có độ đo $\frac1q$. Với $t$ lớn có các tập rời nhau $E_1, \dots, E_q$ có hợp là $[0, 1)$, mỗi tập là hợp của các khoảng nhị phân có độ dài $2^{-t}$, sao cho $m(E_i \mathbin{\triangle} TI_i) < \delta$. Để có chúng, hãy xấp xỉ các tập $TI_i$. Trao mỗi khoảng nằm trong nhiều tập xấp xỉ cho tập đầu tiên trong số đó, và trao các khoảng không nằm trong tập xấp xỉ nào cho $E_1$. Độ đo của $E_i$ khác $\frac1q$ một lượng nhỏ hơn $\delta$. Chuyển các khoảng có độ dài $2^{-t}$ từ các tập quá lớn sang các tập quá nhỏ, cho đến khi mỗi tập có độ đo $\frac1q$. Tổng độ đo được chuyển nhiều nhất là $q\delta$, nên bây giờ $m(E_i \mathbin{\triangle} TI_i) < (q + 1)\delta$. Đặt $p = 2^t$. Mỗi $I_i$ và mỗi $E_i$ gồm $p/q$ khoảng nhỏ. Vậy có một hoán vị $Q$ của $p$ khoảng nhỏ, bằng các phép tịnh tiến, với $QI_i = E_i$ với mỗi $i$.

*Một chu trình.* Nếu hai khoảng nhỏ $J, J'$ nằm trong các chu trình khác nhau của $Q$ và ta đổi chỗ các ảnh $QJ$ và $QJ'$ của chúng, thì hai chu trình trở thành một. Nếu $J$ và $J'$ nằm trong cùng một $I_i$, thì $QI_i$ không thay đổi. Hãy làm như vậy chừng nào còn có thể. Cuối cùng mỗi $I_i$ chỉ gặp một chu trình, nên có nhiều nhất $q$ chu trình. Nối chúng lại bằng nhiều nhất $q - 1$ lần đổi chỗ nữa. Mỗi lần đổi chỗ thay đổi $Q$ trên một tập có độ đo $2/p$, nên $m(QI_i \mathbin{\triangle} E_i) \le 4q/p$. Với $\delta$ nhỏ và $t$ lớn ta được một $Q$ có đúng một chu trình và $m(QI_i \mathbin{\triangle} TI_i) < \varepsilon / 2$. Đánh số các khoảng nhỏ sao cho $QJ_j = J_{j+1}$ với $0 \le j < p - 1$ và $QJ_{p-1} = J_0$.

*Một tháp.* Cho $S_0$ là phép biến đổi Chacon. Nó thuộc $G$, nó trộn yếu và do đó ergodic, và $m$ không có nguyên tử. Cho $\eta > 0$. Theo @thm:prc-rokhlin có một tập $D$ sao cho $D, S_0D, \dots, S_0^{p-1}D$ rời nhau và hợp của chúng có độ đo lớn hơn $1 - \eta$. Khi đó $m(D) = b$ với $\frac{1 - \eta}{p} < b \le \frac1p$. Ta dùng sự kiện sau. Cho các tập Borel $E, F$ với $m(E) = m(F) > 0$. Khi đó, sai khác các tập không, có một song ánh từ $E$ lên $F$ bảo toàn $m$ và đo được cùng với nghịch đảo của nó. Để chứng minh, ta chỉ cần lấy $F = [0, m(E))$. Đặt $g(x) = m(E \cap [0, x))$. Hàm này liên tục và tăng theo nghĩa yếu, và $m(E \cap \{g < u\}) = u$ với $0 \le u \le m(E)$, nên $g$ mang $m$ trên $E$ tới $m$ trên $F$. Các khoảng mà trên đó $g$ là hằng số tạo thành một họ đếm được, và chúng gặp $E$ theo các tập không. Trên phần còn lại của $E$ hàm $g$ là đơn ánh. Theo @lem:mps-inverse ta có thể bỏ đi thêm một tập không nữa, và khi đó ảnh là một tập Borel và nghịch đảo đo được.

Cho $J' \subseteq J_0$ là một khoảng có độ dài $b$ và $\varphi : D \to J'$ là một ánh xạ như vậy. Đặt $\varphi(S_0^j x) = Q^j \varphi(x)$ với $x \in D$ và $0 \le j < p$. Ánh xạ này đưa tháp lên hợp của các tập $Q^jJ' \subseteq J_j$. Phần còn lại của $[0, 1)$ có cùng độ đo ở cả hai phía, và ở đó ta mở rộng $\varphi$ bằng một ánh xạ cùng loại. Vậy $\varphi \in G$. Đặt $S = \varphi S_0 \varphi^{-1}$. Ánh xạ $\varphi$ là một ánh xạ nhân tử từ hệ của $S_0$ tới hệ của $S$, nên $S$ trộn yếu (@exr:wmx-factor). Trên $Q^jJ'$ với $j < p - 1$ ta có $S = Q$. Vậy $S$ và $Q$ khác nhau trên một tập có độ đo nhiều nhất $\eta + \frac1p$, và $m(SI_i \mathbin{\triangle} QI_i) \le 2 (\eta + \frac1p)$. Với $\eta$ nhỏ và $t$ lớn số này nhỏ hơn $\varepsilon / 2$, và $m(SI_i \mathbin{\triangle} TI_i) < \varepsilon$.
:::

::: solution exr:wmx-chacon-centralizer
Viết $b_n = [0, w_n)$ cho tầng dưới cùng của tháp $n$. Nó là hợp rời của các phần ba $b_n^1, b_n^2, b_n^3$ của nó, và $b_n^1 = b_{n+1}$. Hầu mọi điểm $x$ có một quỹ đạo $(T^t x)$ với mọi $t \in \mathbb{Z}$, và ta chỉ dùng những điểm như vậy. Tên của nó là dãy có $0$ tại các thời điểm $t$ mà $T^t x \in B = [0, \frac23)$ và $1$ tại các thời điểm khác. Trong khi $x$ đi qua tháp $n$ từ đáy lên đỉnh, nó đọc trọn từ $B_n$. Giữa hai lần đi qua như vậy nó ở ngoài tháp trong $0$ hoặc $1$ bước. Lý do là mỗi $B_{m+1} = B_mB_m1B_m$ là một danh sách các từ $B_n$ có $0$ hoặc $1$ ký hiệu $1$ xen giữa. Vậy hai lần khác nhau mà một điểm ở trong $b_n$ cách nhau ít nhất $h_n$ bước.

*Các thay đổi trong từ.* Với $n \ge 1$ từ $B_n$ gồm các từ $0010$ có $0$ hoặc $1$ ký hiệu $1$ xen giữa. Vậy bốn ký hiệu liên tiếp bất kỳ chứa một ký hiệu $1$, và chúng chứa một ký hiệu $0$ bởi vì không có hai ký hiệu một nào đứng cạnh nhau. Do đó trong $l$ ký hiệu liên tiếp của $B_n$ có ít nhất $\frac l4 - 1$ cặp ký hiệu cạnh nhau mà khác nhau.

*Bước 1: các từ bị dời không bao giờ khớp.* Ta khẳng định rằng $c = \inf_{j \ge 1} m(B \mathbin{\triangle} T^{-j}B)$ là số dương. Với từng $j$ cố định, độ đo là dương. Nếu không, $B$ bất biến dưới $T^j$ sai khác một tập không, nhưng $T^j$ trộn yếu theo @exr:wmx-power-weak, nên nó ergodic, và $m(B) = \frac23$. Còn phải tìm một cận dưới dương của độ đo với $j$ lớn. Cho $k$ là số nhỏ nhất có $h_k \ge j$. Khi đó $j \ge h_{k-1} + 1 > \frac13 h_k$. Lấy $1 \le r \le j - 1$ sao cho $B_k$ có các ký hiệu khác nhau ở các chỗ $r - 1$ và $r$. Theo @ex:wmx-chacon ánh xạ $T^j$ đưa một nửa của tầng $h_k - j + r$ của tháp $k$ tới tầng $r$ và nửa kia tới tầng $r - 1$. Một trong hai tầng này nằm trong $B$ và tầng còn lại thì không. Vậy một nửa của tầng $h_k - j + r$ nằm trong $B \mathbin{\triangle} T^{-j}B$, bất kể ký hiệu của chính tầng ấy là gì. Có ít nhất $\frac j4 - 1$ số $r$ như vậy, nên
$$ m(B \mathbin{\triangle} T^{-j}B) \ge \tfrac12 w_k \left( \tfrac j4 - 1 \right) \ge \tfrac{1}{24} h_k w_k - \tfrac12 w_k \ge \tfrac{1}{36} - \tfrac12 w_k . $$
Bất đẳng thức cuối dùng $h_kw_k = 1 - 3^{-k-1} \ge \frac23$. Với $j \to \infty$ ta có $w_k \to 0$. Vậy cận dưới đúng ấy là dương.

*Bước 2: ba cửa sổ.* Cho $h = h_n$ với $n \ge 1$, cho $y$ là một điểm, và cho $M \ge 0$. Cắt ra từ tên của $y$ các từ ở các thời điểm $[0, h)$, $[h, 2h)$ và $[2h + 1, 3h + 1)$. Giả sử từ thứ nhất và từ thứ hai khác nhau ở nhiều nhất $M$ chỗ, và từ thứ hai và từ thứ ba cũng vậy. Ta khẳng định rằng $y \in T^k b_n$ với một $k$ nào đó có $\lvert k \rvert \le 4M + 5$.

Cho $t_1$ là thời điểm đầu tiên $t \ge 0$ có $T^t y \in b_n$. Khi đó $t_1 \le h$. Cho $t_0 < t_1 < t_2$ là các thời điểm liên tiếp mà điểm ở trong $b_n$, với $t_1 - t_0 = h + s_0$ và $t_2 - t_1 = h + s_1$, trong đó $s_0, s_1 \in \{0, 1\}$.

Cho $s_1 = 1$. Tại thời điểm $t_1 + u$ với $0 \le u < h - t_1$ điểm ở chỗ $u$ của tháp $n$. Sau $h$ bước nữa nó ở chỗ $u - 1$, nếu $u \ge 1$. Vậy hai cửa sổ đầu khác nhau ít nhất tại mỗi $u$ có $B_n(u) \ne B_n(u - 1)$, và có ít nhất $\frac14 (h - t_1) - 1$ số như vậy. Do đó $h - t_1 \le 4M + 4$. Điểm $y = T^{-t_0}(T^{t_0}y)$ nằm trong $T^kb_n$ với $k = -t_0 = h + s_0 - t_1 \le 4M + 5$.

Cho $s_1 = 0$. Tại thời điểm $t_1 + u$ với $h - t_1 \le u \le h - 2$, nằm trong cửa sổ thứ hai, điểm ở chỗ $u$. Sau $h + 1$ bước nữa nó ở chỗ $u + 1$. Vậy hai cửa sổ cuối khác nhau ít nhất tại mỗi $u$ như thế có $B_n(u) \ne B_n(u + 1)$, và có ít nhất $\frac14 t_1 - 1$ số như vậy. Do đó $t_1 \le 4M + 4$, và $k = -t_1$.

*Bước 3: $S$ dời $b_n^1$ dọc theo quỹ đạo.* Bỏ đi tập không mà trên đó $ST^t = T^tS$ sai với một $t \in \mathbb{Z}$ nào đó. Đặt $D = S^{-1}B$. Như trong chứng minh của @lem:wmx-full-level có các hợp $D_n$ của các tầng của tháp $n$ với $\varepsilon_n = m(D \mathbin{\triangle} D_n) \to 0$. Cho $C_n$ là từ có độ dài $h_n$ với $0$ ở các chỗ của các tầng trong $D_n$ và $1$ ở các chỗ khác. Với $x \in b_n$ cho $e(x)$ là số các $t \in [0, h_n)$ mà có đúng một trong hai điều $T^t x \in D$ và $T^t x \in D_n$ đúng. Vì $T^t x \in D$ nghĩa là $T^t Sx \in B$, đây là số chỗ mà tên của $Sx$ trên $[0, h_n)$ khác với $C_n$. Tích phân của $e$ trên $b_n$ nhiều nhất là $\varepsilon_n$. Vậy $e(x) > \sqrt{\varepsilon_n} \, h_n$ chỉ đúng trên một tập có độ đo nhiều nhất $\sqrt{\varepsilon_n} / h_n \le 2 \sqrt{\varepsilon_n} \, w_n$.

Một điểm $x \in b_n^1$ ở trong $b_n$ tại các thời điểm $0$, $h_n$ và $2h_n + 1$. Cho $G_n$ là tập các $x \in b_n^1$ mà cả ba điểm $x' = x, T^{h_n}x, T^{2h_n + 1}x$ thỏa mãn $e(x') \le \sqrt{\varepsilon_n} \, h_n$. Khi đó
$$ m(b_n^1 \setminus G_n) \le 6 \sqrt{\varepsilon_n} \, w_n . $$
Với $x \in G_n$ ba cửa sổ của $y = Sx$ trong Bước 2 đều gần $C_n$, nên hai cửa sổ bất kỳ trong số đó khác nhau ở nhiều nhất $2 \sqrt{\varepsilon_n} \, h_n$ chỗ. Do đó $Sx \in T^k b_n$ với $\lvert k \rvert \le r_n = 8 \sqrt{\varepsilon_n} \, h_n + 5$. Ta có $r_n / h_n \to 0$. Với $n$ lớn số $k = k_n(x)$ là duy nhất, vì $2r_n < h_n$.

*Bước 4: số này như nhau với mọi $x \in G_n$.* Cho $x, x' \in G_n$ có các số $k$ và $k + j$ với $j \ge 1$. Tại một thời điểm $t \in [0, h_n)$ với $0 \le t + k < h_n$ tên của $Sx$ có ký hiệu $B_n(t + k)$. Vậy $C_n(t) = B_n(t + k)$ với mọi $t$ này, trừ nhiều nhất $\sqrt{\varepsilon_n} \, h_n$ số trong chúng. Điều tương tự đúng cho $k + j$. Với $u = t + k$ ta được $B_n(u) = B_n(u + j)$ với mọi $u \in [0, h_n - j)$, trừ nhiều nhất $2 \sqrt{\varepsilon_n} \, h_n + r_n$ số trong chúng. Các tầng của những ngoại lệ này, $j \le 2r_n$ tầng trên cùng và phần còn lại $R_n$ phủ $B \mathbin{\triangle} T^{-j}B$. Vậy
$$ c \le m(B \mathbin{\triangle} T^{-j}B) \le w_n \left( 2 \sqrt{\varepsilon_n} \, h_n + 3 r_n \right) + 3^{-n-1} . $$
Vế phải dần tới $0$. Vậy với $n$ lớn điều này không thể xảy ra, và $k_n(x) = k_n$ là hằng số trên $G_n$.

*Bước 5: số này không phụ thuộc vào $n$.* Với $n$ lớn các tập $G_n$ và $G_{n+1}$ có một điểm chung $x$. Cả hai nằm trong $b_n^1 = b_{n+1}$, tập $G_n$ lấp đầy nó trừ một phần có độ đo nhiều nhất $6 \sqrt{\varepsilon_n} \, w_n$, và $m(G_{n+1})$ ở gần $\frac19 w_n$. Khi đó $T^{-k_n}Sx \in b_n$ và $T^{-k_{n+1}}Sx \in b_{n+1} \subseteq b_n$. Vậy $k_n - k_{n+1}$ là $0$, hoặc môđun của nó ít nhất là $h_n$. Nhưng $\lvert k_n \rvert + \lvert k_{n+1} \rvert \le r_n + r_{n+1}$, và số này nhỏ hơn $h_n$ với $n$ lớn, vì $h_{n+1} \le 4h_n$. Vậy $k_n = k_{n+1}$, và có một số $k$ với $k_n = k$ với mọi $n$ lớn.

*Bước 6: $S = T^k$.* Cho $x \in G_n$ và $\lvert k \rvert \le i < h_n - \lvert k \rvert$, và đặt $z = T^ix$. Khi đó $Sz = T^iSx \in T^{i+k}b_n$, và $T^kz = T^{i+k}x \in T^{i+k}b_n$. Tập này là một tầng của tháp $n$, nên $\lvert Sz - T^kz \rvert < w_n$. Các điểm $z$ loại này tạo thành một tập $E_n$ có độ đo
$$ (h_n - 2 \lvert k \rvert) \, m(G_n) \ge (h_n - 2 \lvert k \rvert) \left( \tfrac13 - 6 \sqrt{\varepsilon_n} \right) w_n \to \tfrac13 . $$
Tập các điểm thuộc vô hạn tập $E_n$ có độ đo ít nhất $\frac13$, và $Sz = T^kz$ đúng trên tập ấy. Tập $\{ z : Sz = T^kz \}$ bất biến dưới $T$ sai khác một tập không, vì $S$ và $T$ giao hoán và $T$ là đơn ánh. Ánh xạ $T$ là ergodic, nên tập ấy có độ đo $1$.
:::

::: solution exr:wmx-chacon-compute
Dùng `Correlation` của @sec:wmx-computing. Tại các chiều cao $1, 4, 13, 40, 121, 364, 1093$ chương trình cho $\frac13, \frac49, \frac{13}{27}, \frac{40}{81}, \frac{121}{243}, \frac{364}{729}, \frac{1093}{2187}$. Đây là các giá trị $\frac12 (1 - 3^{-n-1})$ của @eq:wmx-peaks.

Với $1 \le n \le 2000$ khoảng cách tới $\frac49$ lớn hơn $\frac{1}{20}$ với $41$ giá trị của $n$. Cho đến $123$ chúng là $1, 9, 27, 41, 42, 54, 81, 108, 120, 121, 122, 123$. Từ $124$ đến $366$ chúng là $162, 216, 243, 270, 324, 363, 364, 365, 366$. Trên $366$ chúng là $1092$, $1093$, $1094$, $1095$ và $16$ bội của $27$. Giá trị lớn nhất là $\frac{1214}{2187} = 0.5551$ tại $n = 729$, nên các giá trị tại các chiều cao ở cách xa $\frac49$, nhưng chúng không phải là các giá trị lớn nhất. Tại $n = 1095 = h_6 + 2$ giá trị là $0.3890$, nhỏ nhất sau $n = 1$. Khoảng cách trung bình với $1 \le n \le 2000$ là $0.0145$.
:::

::: solution exr:wmx-lean
```lean
import Mathlib.Dynamics.Ergodic.Ergodic
import Mathlib.MeasureTheory.Measure.Prod

open MeasureTheory

theorem ergodic_of_ergodic_prod {X : Type*} [MeasurableSpace X]
    {μ : Measure X} [IsProbabilityMeasure μ] {T : X → X}
    (hT : MeasurePreserving T μ μ)
    (h : Ergodic (Prod.map T T) (μ.prod μ)) : Ergodic T μ := by
  refine Ergodic.of_preimage_eq hT fun A hA hinv => ?_
  have hinv' : Prod.map T T ⁻¹' (A ×ˢ Set.univ) = A ×ˢ Set.univ := by
    rw [Set.preimage_prod_map_prod, hinv, Set.preimage_univ]
  have h01 := h.prob_eq_zero_or_one
    (hA.prod MeasurableSet.univ).nullMeasurableSet (by rw [hinv'])
  rw [Measure.prod_prod, measure_univ, mul_one] at h01
  rw [Filter.eventuallyEmptyOrUniv_iff']
  rcases h01 with h0 | h1
  · exact Or.inl (ae_eq_empty.2 h0)
  · exact Or.inr (ae_eq_univ.2 ((prob_compl_eq_zero_iff hA).2 h1))
```

Dòng đầu tiên quy khẳng định về các tập đo được có $T^{-1}A = A$. Chứng minh thử tập $A \times X$. Nếu $T^{-1}A = A$, thì tập này bất biến dưới $T \times T$ (`hinv'`), và nó đo được. Từ tính ergodic của $T \times T$ suy ra độ đo của nó là $0$ hoặc $1$ (`h01`). Độ đo này là $\mu(A) \mu(X) = \mu(A)$. Các dòng cuối diễn đạt lại hai trường hợp: một tập có độ đo $0$ bằng $\emptyset$ hầu khắp nơi, và một tập có độ đo $1$ bằng $X$ hầu khắp nơi.

Mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
