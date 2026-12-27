---
title: "Định lý giới hạn thứ nhất"
source: content/N24-integral-equations/10-toeplitz-szego/05-tplz-first-szego.md
source_hash: "a3cbac1a"
translator: agent
reviewed_by: ""
---

Trong mục này, ký hiệu $a$ là một hàm trong $L^1(\mathbb{T})$ với $a \ge 0$, và $a > 0$ trên một tập có độ đo dương. Hàm này không nhất thiết bị chặn, vì ta chỉ dùng các ma trận $T_n(a)$. Thương của hai định thức liên tiếp là giá trị nhỏ nhất của một tích phân trên các đa thức. Sau đó không gian Hardy cho ta giới hạn của thương này.

Vì $\log a \le a$, tích phân $\int \log a \, dm$ tồn tại, và là một số thực hoặc $-\infty$. Ta đặt
$$ G(a) = \exp \Big( \int \log a \, dm \Big) , \qquad G(a) = 0 \ \text{ nếu } \int \log a \, dm = - \infty . $$

## Thương dưới dạng một giá trị nhỏ nhất

Với một đa thức $p(z) = \sum_{k=0}^{n-1} p_k z^k$, ta có
$$ \int |p|^2 a \, dm = \sum_{j, k = 0}^{n-1} \overline{p_j} \, p_k \int z^{k-j} a \, dm = \sum_{j, k = 0}^{n-1} \overline{p_j} \, a_{j-k} \, p_k . $$ {#eq:tplz-quadratic-form}
Vậy $T_n(a)$ là ma trận Gram của $1, z, \dots, z^{n-1}$ đối với tích trong $\int \overline{f} g \, a \, dm$. Nếu tích phân này bằng 0, thì $p = 0$ trên tập $\{a > 0\}$. Tập này vô hạn, nên $p = 0$. Do đó $T_n(a)$ xác định dương, và $D_n(a) > 0$ với mỗi $n$.

::: lemma lem:tplz-least (Thương của hai định thức) {lean="none: thư viện không có ma trận Toeplitz của một ký hiệu, và cuốn sách thực hiện phép khử bằng tay"}
Với mỗi $n \ge 0$,
$$ \frac{D_{n+1}(a)}{D_n(a)} = \min_p \int |p|^2 a \, dm = \min_q \int |q|^2 a \, dm , $$ {#eq:tplz-least}
trong đó $p$ chạy trên các đa thức bậc $n$ có hệ số cao nhất bằng 1, và $q$ chạy trên các đa thức có bậc không vượt quá $n$ với $q(0) = 1$.
:::

::: proof
Với $n = 0$, cả ba số đều là $a_0$. Cho $n \ge 1$, và viết $p = z^n + \sum_{k < n} c_k z^k$. Gọi $v$ là cột có các phần tử $v_j = a_{j-n}$ với $0 \le j < n$. Vì $a$ là hàm thực, ta có $a_{n-k} = \overline{v_k}$. Vậy
$$ T_{n+1}(a) = \begin{pmatrix} T_n(a) & v \\ v^* & a_0 \end{pmatrix} , \qquad \int |p|^2 a \, dm = c^* T_n(a) c + c^* v + v^* c + a_0 . $$
Viết $T = T_n(a)$ và $w = c + T^{-1} v$. Khi đó biểu thức cuối cùng là $w^* T w + a_0 - v^* T^{-1} v$. Ma trận $T$ xác định dương, nên giá trị nhỏ nhất là $s = a_0 - v^* T^{-1} v$, đạt được tại $w = 0$. Nếu ta lấy hàng cuối của $T_{n+1}(a)$ trừ đi $v^* T^{-1}$ nhân với $n$ hàng đầu, thì hàng cuối trở thành $(0, \dots, 0, s)$. Phép biến đổi này không làm thay đổi định thức. Vậy $D_{n+1}(a) = s \, D_n(a)$.

Với dạng thứ hai, đặt $q(z) = z^n \overline{p(z)}$ trên đường tròn. Đây là đa thức có các hệ số $q_k = \overline{p_{n-k}}$. Vậy $q(0) = \overline{p_n} = 1$ và $|q| = |p|$ trên đường tròn. Mỗi $q$ với $q(0) = 1$ đến từ đúng một $p$.
:::

Khi $n$ tăng, tập các đa thức $q$ lớn lên. Vì vậy các thương giảm dần,
$$ a_0 = \frac{D_1(a)}{D_0(a)} \ge \frac{D_2(a)}{D_1(a)} \ge \frac{D_3(a)}{D_2(a)} \ge \cdots > 0 , $$
và chúng có giới hạn. Giới hạn này là cận dưới đúng của $\int |q|^2 a \, dm$ trên mọi đa thức $q$ với $q(0) = 1$. @fig:tplz-minimum cho thấy hai trong số các đa thức tốt nhất.

::: figure fig:tplz-minimum {fig=n24-tplz-minimum width=0.85}
Ký hiệu $a(e^{i\theta}) = \frac52 - 2\cos\theta$ và các hàm $|p|^2$ ứng với các đa thức tốt nhất bậc 1 và bậc 4. Đa thức tốt nhất lớn ở nơi $a$ nhỏ. Đường cong nét đứt là $\frac{2}{a}$.
:::

## Định lý

::: theorem thm:tplz-first-szego (Định lý giới hạn thứ nhất của Szegő) {lean="none: thư viện không có định thức Toeplitz và không có không gian Hardy"}
Cho $a \ge 0$ là một hàm trong $L^1(\mathbb{T})$, với $a > 0$ trên một tập có độ đo dương. Khi đó
$$ \lim_{n \to \infty} \frac{D_{n+1}(a)}{D_n(a)} = \lim_{n \to \infty} D_n(a)^{1/n} = G(a) = \exp \Big( \int \log a \, dm \Big) . $$ {#eq:tplz-first-szego}
:::

::: proof
Giới hạn thứ hai suy ra từ giới hạn thứ nhất, vì $D_n(a)$ là tích của $n$ thương đầu tiên. Nếu một dãy có giới hạn trong $[-\infty, \infty)$, thì các trung bình của dãy có cùng giới hạn đó, và ta dùng điều này cho lôgarit của các thương.

Gọi $L$ là giới hạn của các thương. Theo @lem:tplz-least, đó là một cận dưới đúng trên các đa thức $q$ với $q(0) = 1$. Cận dưới $L \ge G(a)$ đến từ bất đẳng thức Jensen, áp dụng cho từng $q$ như vậy. Với cận trên, ta cần các đa thức tốt. Ta muốn lấy $|q|^2 = \frac{G(a)}{a}$. Một hàm ngoài có tính chất này, sai khác một thay đổi nhỏ của $a$, và các trung bình Fejér của hàm đó là các đa thức.

*Cận dưới.* Ta có thể giả sử $G(a) > 0$, nên $\log a \in L^1(\mathbb{T})$. Cho $q$ là một đa thức với $q(0) = 1$. Theo @thm:tplz-log-integrable, $\log |q|$ khả tích với $\int \log |q| \, dm \ge \log |q(0)| = 0$. Vậy hàm $h = \log (|q|^2 a)$ khả tích. Theo bất đẳng thức Jensen (@prop:lsp-jensen) cho hàm mũ,
$$ \int |q|^2 a \, dm = \int e^h \, dm \ge e^{\int h \, dm} = \exp \Big( 2 \int \log |q| \, dm + \int \log a \, dm \Big) \ge G(a) . $$

*Cận trên.* Cho $\varepsilon > 0$ và đặt $a_\varepsilon = a + \varepsilon$. Hàm $u = - \frac12 \log a_\varepsilon$ khả tích, và $u \le \frac12 \log \frac1\varepsilon$. Theo @prop:tplz-outer, có một hàm $F \in H^\infty$ với
$$ |F|^2 = \frac{1}{a_\varepsilon} , \qquad F(0) > 0 , \qquad F(0)^2 = \exp \Big( - \int \log a_\varepsilon \, dm \Big) = \frac{1}{G(a_\varepsilon)} . $$
Trung bình Fejér $\sigma_N F$ là một đa thức có bậc không vượt quá $N$ và có giá trị $F(0)$ tại 0. Vậy $q_N = \frac{\sigma_N F}{F(0)}$ là một đa thức với $q_N(0) = 1$, và
$$ L \le \int |q_N|^2 a \, dm = G(a_\varepsilon) \int |\sigma_N F|^2 a \, dm . $$ {#eq:tplz-upper}
Vì $\sigma_N F = F_N * F$ với một nhân $F_N \ge 0$ có trung bình 1, ta có $|\sigma_N F| \le \varepsilon^{-1/2}$. Vậy các hàm dưới dấu tích phân không vượt quá $\frac a\varepsilon$, và hàm này khả tích. Theo @thm:fejr-fejer, $\sigma_N F \to F$ trong $L^2(\mathbb{T})$, và một dãy con hội tụ hầu khắp nơi. Định lý hội tụ bị trội (@thm:mct-dominated) dọc theo dãy con này cho
$$ L \le G(a_\varepsilon) \int |F|^2 a \, dm = G(a_\varepsilon) \int \frac{a}{a + \varepsilon} \, dm \le G(a_\varepsilon) . $$

*Giới hạn $\varepsilon \to 0$.* Các hàm $\log(a + 1) - \log(a + \varepsilon)$ với $0 < \varepsilon \le 1$ không âm, và chúng tăng tới $\log(a+1) - \log a$ khi $\varepsilon$ giảm về 0. Theo định lý hội tụ đơn điệu (@thm:mct-monotone), các tích phân của chúng hội tụ. Vì $\log(a + 1) \le a$ khả tích, ta có $\int \log(a + \varepsilon) \, dm \to \int \log a \, dm$, trong đó giới hạn có thể là $-\infty$. Vậy $G(a_\varepsilon) \to G(a)$, và $L \le G(a)$.
:::

Đây là **định lý giới hạn thứ nhất của Szegő**. Trong chứng minh, tên “Jensen” chỉ hai kết quả. Bất đẳng thức Jensen so sánh trung bình của một hàm mũ với hàm mũ của một trung bình. Công thức Jensen cho các không điểm của hàm chỉnh hình là cơ sở của @thm:tplz-log-integrable.

::: example ex:tplz-first-opening (Hai ký hiệu có ba đường chéo)
Với $a = \frac52 - z - \frac1z = 2 \, |1 - \frac z2|^2$, ta dùng @ex:tplz-one-minus-z. Trung bình của $\log |1 - \frac z2|$ bằng 0, nên $G(a) = 2$. Điều này giải thích giới hạn 2 ở đầu chương. Chứng minh của cận trên cho thấy các đa thức tốt nhất khi $n$ lớn. Ở đây $F = \frac{1}{\sqrt2 \, (1 - z/2)}$, nên $q$ gần với $\frac{1}{1 - z/2} = 1 + \frac z2 + \frac{z^2}{4} + \cdots$. Với $n = 1$, đa thức tốt nhất là $q = 1 + \frac25 z$, với giá trị nhỏ nhất $\frac{21}{10}$.

Với $a = |1 - z|^2 = 2 - z - \frac1z$, hàm $\frac1a$ không khả tích. Trung bình của $\log |1 - z|$ vẫn bằng 0, nên $G(a) = 1$. Ta tìm được giá trị nhỏ nhất với mỗi $n$. Cho $p$ có bậc $n$ và hệ số cao nhất bằng 1, và đặt $r = (1 - z)p = \sum_{k=0}^{n+1} r_k z^k$. Khi đó $r_{n+1} = -1$ và $r(1) = 0$, nên $r_0 + \dots + r_n = 1$. Theo bất đẳng thức Cauchy-Schwarz,
$$ \int |p|^2 a \, dm = \sum_{k=0}^{n+1} |r_k|^2 \ge 1 + \frac{1}{n+1} . $$
Dấu bằng xảy ra khi $r_0 = \dots = r_n = \frac{1}{n+1}$, tức là khi $p = \frac{1 + 2z + 3z^2 + \dots + (n+1) z^n}{n+1}$. Vậy $\frac{D_{n+1}}{D_n} = \frac{n+2}{n+1}$, và tích của các thương này là $D_n = n + 1$. Các thương tiến tới 1, như định lý nói, nhưng $D_n / G^n = n + 1$ không có giới hạn hữu hạn.
:::

Ký hiệu thứ hai là một lời cảnh báo. Định lý chỉ tìm ra tốc độ tăng theo hàm mũ của $D_n$, và không cho điều gì tinh hơn.

## Dự báo

Định lý này có một ý nghĩa đối với các dãy ngẫu nhiên. Cho $X_0, X_1, X_2, \dots$ là các biến ngẫu nhiên phức có kỳ vọng 0, và giả sử kỳ vọng của $\overline{X_j} X_k$ là $a_{j-k}$. Vậy tương quan của hai số hạng chỉ phụ thuộc vào hiệu của các chỉ số. Theo @eq:tplz-quadratic-form, số $\int |p|^2 a \, dm$ với $p = z^n + \sum_{k<n} c_k z^k$ là kỳ vọng của $|X_n + c_{n-1} X_{n-1} + \dots + c_0 X_0|^2$. Vậy $D_{n+1}/D_n$ là sai số bình phương trung bình nhỏ nhất, nếu ta dự báo $X_n$ bằng một tổ hợp tuyến tính của $n$ giá trị trước đó. Giới hạn $G(a)$ là sai số nhỏ nhất của một dự báo từ toàn bộ quá khứ. Nếu $G(a) = 0$, thì quá khứ xác định giá trị tiếp theo. Điều này xảy ra nếu $a = 0$ trên một cung, và cũng xảy ra với một hàm dương như $e^{-1/|\theta|}$, vì lôgarit của hàm này không khả tích.

Hai nhận xét sau nối mục này với các chủ đề khác. Các đa thức tốt nhất $p$ trực giao với $1, z, \dots, z^{n-1}$ đối với tích trong $\int \overline{f} g \, a \, dm$. Đó là các đa thức trực giao trên đường tròn đơn vị, chủ đề của [@simon2005b]. Nếu $a \ge 0$ là một đa thức lượng giác, thì hàm ngoài $f$ với $|f|^2 = a$ cũng là một đa thức. Đây là định lý Fejér-Riesz, được chứng minh trong C6.

::: check chk:tplz-first-szego
1. Tính $D_1$, $D_2$, thương của chúng và $G(a)$ với $a(e^{i\theta}) = 5 + 4\cos\theta = |2 + z|^2$.
2. Cho $a = 2$ trên một nửa đường tròn và $a = \frac12$ trên nửa còn lại. Giới hạn của $D_{n+1}/D_n$ là gì? Giới hạn này có phụ thuộc vào vị trí của hai nửa đó không?
3. Vì sao $D_{n+1}(a)/D_n(a) \le a_0$, và vì sao $G(a) \le a_0$?
:::
