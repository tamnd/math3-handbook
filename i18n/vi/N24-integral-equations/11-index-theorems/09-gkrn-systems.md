---
title: "Hệ phương trình và bước nhảy"
source: content/N24-integral-equations/11-index-theorems/09-gkrn-systems.md
source_hash: "d7734b54"
translator: agent
reviewed_by: ""
---

Mục này mở rộng định lý chỉ số theo hai hướng. Ký hiệu có thể có giá trị là các ma trận, và nó có thể có các bước nhảy. Với ma trận, định thức thay thế ký hiệu, nhưng bổ đề Coburn không còn đúng. Với các bước nhảy, ta phải khép kín đường cong bằng các đoạn thẳng.

## Ký hiệu ma trận

::: definition def:gkrn-matrix-symbol (Ký hiệu ma trận) {lean="none: thư viện không có không gian Hardy của đường tròn"}
Gọi $H^2_N$ là không gian các cột $f = (f_1, \dots, f_N)$ với $f_j \in H^2$ và $\lVert f \rVert^2 = \sum_j \lVert f_j \rVert_2^2$. Một **ký hiệu ma trận** là một hàm liên tục $a$ trên $\mathbb{T}$ có giá trị là các ma trận phức cỡ $N \times N$. Toán tử
$$ T(a) : H^2_N \to H^2_N , \qquad T(a) f = P(af) , $$ {#eq:gkrn-matrix-toeplitz}
áp dụng $P$ cho từng phần tử của cột $af$.
:::

Vậy $T(a)$ là một ma trận cỡ $N \times N$ của các toán tử, với các phần tử $T(a_{ij})$. Phương trình $T(a) f = g$ là một hệ gồm $N$ phương trình. Nếu $\sup_z \lVert a(z) \rVert$ nhỏ, thì $\lVert T(a) \rVert$ cũng nhỏ, vì $\lVert T(a) f \rVert \le \lVert af \rVert \le \sup_z \lVert a(z) \rVert \, \lVert f \rVert$. Với một ma trận hằng khả nghịch $c$, toán tử $T(c)$ là phép nhân với $c$. Nó khả nghịch, và $T(cb) = T(c) T(b)$ với mỗi ký hiệu ma trận $b$.

::: theorem thm:gkrn-matrix (Chỉ số với ký hiệu ma trận) {lean="none: dựa trên thm:gkrn-gohberg-krein"}
Cho $a$ là một ký hiệu ma trận cỡ $N$, và cho $K$ là một toán tử compact trên $H^2_N$. Khi đó $T(a) + K$ là một toán tử Fredholm khi và chỉ khi $\det a(z) \ne 0$ với mọi $z \in \mathbb{T}$. Trong trường hợp này,
$$ \operatorname{ind}(T(a) + K) = -\operatorname{wind} \det a . $$ {#eq:gkrn-matrix-index}
:::

Chứng minh của khẳng định thứ nhất là chứng minh cho $N = 1$ với những thay đổi nhỏ. Công thức cho chỉ số cần một ý tưởng mới, vì một ma trận không phải là một lũy thừa của $z$ nhân với một hàm mũ. Kế hoạch có bốn ý.

- Một đường gồm các ký hiệu ma trận khả nghịch không làm thay đổi chỉ số và cũng không làm thay đổi số vòng quấn của định thức.
- Cột đầu tiên của $a$ là một đường cong kín trong $\mathbb{C}^N$ không đi qua 0. Với $N \ge 2$, có đủ chỗ để quay nó về một hướng không đổi (@fig:gkrn-column). Các cột khác quay theo nó.
- Khi đó ký hiệu có dạng khối, với một số và một khối $a''$ cỡ $N - 1$, và phần còn lại của hàng đầu tiên được khử bằng một đường.
- Phép quy nạp theo $N$ kết thúc ở cỡ 1, và ở đó ta đã biết định lý.

::: figure fig:gkrn-column {fig=n24-gkrn-column width=0.62}
Các hướng của cột đầu tiên của một ký hiệu cỡ 2. Các cột là $(\varrho z, \varepsilon)$ với $\varrho^2 + \varepsilon^2 = 1$, và $\varepsilon$ là số thực. Vậy các hướng nằm trên một mặt cầu trong không gian của $(x, y, \varepsilon)$ với $z = x + iy$. Đường cong đầu tiên nằm gần xích đạo. Các đường cong di chuyển trên mặt cầu đến cực, và đường cong cuối cùng là một điểm. Trong mặt phẳng, đường cong $z$ không thể co lại thành một điểm mà không đi qua 0.
:::

::: proof (Chứng minh của @thm:gkrn-matrix)
Theo @thm:fred-index-stable, ta có thể giả sử $K = 0$.

*Bước 1. Định thức không có không điểm: toán tử Fredholm.* Đặt $c(z) = a(z)^{-1}$. Theo quy tắc Cramer, hàm này liên tục. Toán tử $T(c) T(a) - I$ có các phần tử
$$ \sum_{k=1}^N \big( T(c_{ik}) T(a_{kj}) - T(c_{ik} a_{kj}) \big) , $$
vì $\sum_k c_{ik} a_{kj}$ là hằng số 1 hoặc 0. Mỗi số hạng compact theo @prop:gkrn-semicommutator. Một ma trận gồm các toán tử compact là compact. Điều tương tự đúng với $T(a) T(c) - I$. Vậy $T(a)$ là một toán tử Fredholm theo @thm:gkrn-atkinson.

*Bước 2. Toán tử Fredholm: định thức không có không điểm.* Cho $B T(a) = I + L$ với một toán tử compact $L$. Cho $v \in \mathbb{C}^N$, và cho $q$ là một đa thức lượng giác có giá trị trong $\mathbb{C}$. Đặt $q_n = z^n q \, v$, một cột các hàm. Như trong @lem:gkrn-translates, $q_n$ hội tụ yếu tới 0, và $\lVert T(a) q_n \rVert \to \lVert q \, av \rVert$, vì chứng minh đó áp dụng được cho từng phần tử. Vậy $\lVert q \rVert_2 \, |v| \le \lVert B \rVert \, \lVert q \, av \rVert$. Số $\lVert q \, av \rVert$ là chuẩn $L^2$ của hàm $q \cdot |av|$ với nhân tử liên tục $|a(z)v|$. Theo phần 2 của @lem:tplz-multiplication, $|a(z) v| \ge \lVert B \rVert^{-1} |v|$ với mọi $z$ và mọi $v$. Vậy $a(z)$ là đơn ánh, và $\det a(z) \ne 0$.

*Bước 3. Các đường.* Cho $a_s(z)$ là một hàm liên tục của $(s, z) \in [0, 1] \times \mathbb{T}$, có giá trị là các ma trận khả nghịch. Khi đó $s \mapsto T(a_s)$ liên tục theo chuẩn, vì $a_s$ liên tục đều. Theo Bước 1 và phần 3 của @cor:gkrn-calkin, chỉ số của $T(a_s)$ không phụ thuộc vào $s$. Số $\operatorname{wind} \det a_s$ cũng không phụ thuộc vào $s$ (@prop:rhpr-index, phần 3). Vậy nếu @eq:gkrn-matrix-index đúng với một ký hiệu của một đường, thì nó đúng với mọi ký hiệu của đường đó. Nếu $c$ là một ma trận hằng khả nghịch, thì công thức đúng với $a$ khi và chỉ khi nó đúng với $ca$: chỉ số là như nhau vì $T(c)$ khả nghịch, và $\det(ca)$ là một hằng số nhân với $\det a$.

*Bước 4. Bắt đầu quy nạp.* Với $N = 1$, công thức là @thm:gkrn-gohberg-krein. Cho $N \ge 2$, và giả sử công thức đúng với cỡ $N - 1$. Cho $a$ là một ký hiệu ma trận cỡ $N$ với $\det a \ne 0$ trên $\mathbb{T}$. Các số $\lVert a(z)^{-1} \rVert$ bị chặn, chẳng hạn bởi $M$. Theo @thm:fejr-fejer, có một ma trận $p$ gồm các đa thức lượng giác với $\lVert p(z) - a(z) \rVert < \frac1M$ với mọi $z$. Các ma trận $a + s(p - a) = a \, \big( I + s a^{-1}(p - a) \big)$ khả nghịch với $0 \le s \le 1$ nhờ chuỗi Neumann (@prop:cmap-neumann). Vậy ta có thể thay $a$ bằng $p$, và ta giả sử rằng các phần tử của $a$ là các hàm trơn của $\theta$.

*Bước 5. Một hướng bị bỏ sót.* Gọi $u(z)$ là cột đầu tiên của $a(z)$. Nó không bao giờ bằng 0, và $\hat u = \frac{u}{|u|}$ là một đường cong kín trơn trên mặt cầu đơn vị của $\mathbb{C}^N = \mathbb{R}^{2N}$. Ta chỉ ra rằng $\hat u$ không đi qua hết mọi điểm của mặt cầu. Nếu nó đi qua hết, thì ánh xạ $(r, \theta) \mapsto r \, \hat u(e^{i\theta})$ sẽ ánh xạ hình chữ nhật $[0, 1] \times [0, 2\pi]$ lên hình cầu đơn vị đóng của $\mathbb{R}^{2N}$. Ánh xạ này thỏa mãn một điều kiện Lipschitz với một hằng số $\Lambda$ nào đó. Chia hình chữ nhật thành $m^2$ phần bằng nhau có đường kính không vượt quá $\frac{7}{m}$. Ảnh của mỗi phần nằm trong một hình cầu bán kính $\frac{7\Lambda}{m}$. Thể tích của các hình cầu này có tổng là $m^2 \cdot C \big( \frac{7\Lambda}{m} \big)^{2N}$, và tổng này tiến tới 0 khi $m \to \infty$ vì $2N \ge 4$. Nhưng hình cầu đơn vị có thể tích dương. Vậy có một vectơ đơn vị $w$ sao cho $\hat u(z) \ne -w$ với mọi $z$.

*Bước 6. Quay cột.* Với $0 \le s \le 1$, đặt
$$ \hat u_s(z) = \frac{(1 - s) \, \hat u(z) + s w}{\big| (1 - s) \, \hat u(z) + s w \big|} . $$ {#eq:gkrn-turn}
Mẫu số khác 0. Nếu không, $(1 - s) \hat u(z) = -sw$, các chuẩn cho $1 - s = s$, và $\hat u(z) = -w$. Vậy $\hat u_s(z)$ liên tục theo $(s, z)$ và có chuẩn 1, với $\hat u_0 = \hat u$ và $\hat u_1 = w$. Nhờ tính liên tục đều, có một phân hoạch $0 = s_0 < s_1 < \dots < s_l = 1$ sao cho $|\hat u_s(z) - \hat u_{s_j}(z)| < 1$ với mọi $z$ và mọi $s \in [s_j, s_{j+1}]$. Ta bắt đầu với $g_0(z) = I$ và định nghĩa các ma trận với $s \in [s_j, s_{j+1}]$, lần lượt từng khoảng một, bởi
$$ g_s(z) = \Big( I + \big( \hat u_s(z) - \hat u_{s_j}(z) \big) \, \hat u_{s_j}(z)^* \Big) \, g_{s_j}(z) . $$ {#eq:gkrn-turning-matrix}
Ở đây $x y^*$ là ma trận của $v \mapsto x \, (y^* v)$, với chuẩn $|x| \, |y|$. Vậy ma trận trong cặp ngoặc đơn lớn khả nghịch nhờ chuỗi Neumann. Nó chuyển $\hat u_{s_j}$ thành $\hat u_s$, vì $\hat u_{s_j}^* \hat u_{s_j} = 1$. Do đó $g_s(z)$ liên tục theo $(s, z)$ và khả nghịch, và $g_s(z) \, \hat u(z) = \hat u_s(z)$. Các ký hiệu $g_s a$ là một đường như trong Bước 3. Ở cuối đường, cột đầu tiên của $g_1 a$ là $|u(z)| \, w$.

*Bước 7. Giảm cỡ đi một.* Chọn một ma trận hằng khả nghịch $c$ với $cw = e_1 = (1, 0, \dots, 0)$. Khi đó
$$ c \, g_1 \, a = \begin{pmatrix} |u| & r \\ 0 & a'' \end{pmatrix} $$ {#eq:gkrn-block}
với một hàng $r$ và một ký hiệu ma trận $a''$ cỡ $N - 1$. Định thức là $|u| \det a''$, nên $\det a'' \ne 0$ trên $\mathbb{T}$. Thay $|u|$ bằng $|u|^{1-s}$ và $r$ bằng $(1 - s) r$ với $0 \le s \le 1$. Định thức $|u|^{1-s} \det a''$ không bao giờ bằng 0. Đường này kết thúc ở ký hiệu có các khối 1 và $a''$ trên đường chéo. Với ký hiệu này, toán tử là toán tử đơn vị trên phần tử đầu tiên và là $T(a'')$ trên các phần tử khác. Vậy chỉ số của nó là $\operatorname{ind} T(a'') = -\operatorname{wind} \det a''$, theo giả thiết quy nạp. Định thức của cả ký hiệu là $\det a''$. Vậy công thức đúng ở cuối đường, và theo Bước 3, nó đúng với $a$.
:::

Chứng minh này dùng được vì $2N \ge 4$. Trong $\mathbb{C} = \mathbb{R}^2$, một đường cong kín quanh 0 không thể được dời về một điểm mà không đi qua 0, và số vòng quấn cho biết điều đó. Trong $\mathbb{C}^N$ với $N \ge 2$ thì có đủ chỗ. Khi đó mọi thông tin về số vòng nằm trong định thức.

::: example ex:gkrn-matrix-null (Chỉ số 0 nhưng hạt nhân khác 0)
Cho $\varepsilon \in \mathbb{C}$ và
$$ a(z) = \begin{pmatrix} z^{-1} & 0 \\ \varepsilon & z \end{pmatrix} . $$ {#eq:gkrn-matrix-example}
Khi đó $\det a = 1$, và chỉ số là 0 với mỗi $\varepsilon$. Phương trình $T(a) f = 0$ nói rằng $T(z^{-1}) f_1 = 0$ và $\varepsilon f_1 + z f_2 = 0$. Phần thứ nhất cho $f_1$ là hằng số. Phần thứ hai tại điểm 0 cho $\varepsilon f_1 = 0$.

*Với $\varepsilon = 0$*, cột $(1, 0)$ là một vectơ của hạt nhân. Ảnh gồm mọi $(g_1, g_2)$ với $g_2(0) = 0$, nên có một điều kiện.

*Với $\varepsilon \ne 0$*, ta được $f_1 = 0$ và $f_2 = 0$. Khi đó $T(a)$ là đơn ánh và có chỉ số 0, nên nó khả nghịch.

Hàm `BlockNullity` của `examples/N24/index` tìm được các số chiều giống như vậy: hạt nhân có số chiều 1 với $T(a)$ và 1 với toán tử liên hợp của nó khi $\varepsilon = 0$, và các số chiều là 0 và 0 khi $\varepsilon = 0.1$ và $\varepsilon = 1$.
:::

Vậy bổ đề Coburn sai với ma trận, và chỉ số không quyết định được $T(a)$ có khả nghịch hay không. Nghịch đảo của ma trận trong @eq:gkrn-matrix-example là hệ số $G$ của @ex:rhpr-partial-indices với $-\varepsilon$ thay cho $\varepsilon$. Các vectơ $f$ thuộc hạt nhân của $T(a)$ là phần bên trong của các nghiệm của $\Phi^+ = G \Phi^-$ với $\Phi(\infty) = 0$, vì $af$ chỉ có các lũy thừa âm. Chỉ số là tổng của hai chỉ số riêng, và nó ổn định. Các chỉ số riêng xác định các số chiều, và chúng nhảy tại $\varepsilon = 0$. Các ký hiệu ma trận của hệ phương trình kỳ dị và của hệ phương trình Wiener-Hopf trên nửa đường thẳng có cùng các tính chất này, theo các bước của @thm:gkrn-noether và @thm:gkrn-half-line.

::: pitfall pit:gkrn-determinant (Kiểm tra định thức, không phải các phần tử)
Điều kiện là điều kiện về $\det a$. Xét hai ký hiệu hằng
$$ \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} , \qquad \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} . $$
Ký hiệu thứ nhất có hai phần tử bằng 0, và $T(a)$ khả nghịch. Ký hiệu thứ hai không có phần tử nào bằng 0, nhưng định thức bằng 0, và hạt nhân của $T(a)$ vô hạn chiều.
:::

## Ký hiệu có bước nhảy

Cho $a$ liên tục trừ tại hữu hạn điểm, với các giới hạn từ cả hai phía tại các điểm này. Khi đó đường cong $a(\mathbb{T})$ bị đứt. Ta khép kín nó bằng các đoạn thẳng. Tại mỗi bước nhảy $\tau$, ta thêm đoạn thẳng từ giới hạn $a(\tau - 0)$ trước bước nhảy đến giới hạn $a(\tau + 0)$ sau bước nhảy. Ta được một đường cong kín $a^{\#}$. Định lý tiếp theo có từ công trình của Harold Widom năm 1960 và của Israel Gohberg và Nahum Krupnik năm 1968 [@widom1960; @gohbergkrupnik2010]. Ta phát biểu nó mà không chứng minh. Bài tổng quan [@karlovychshargorodsky2026] phác thảo một chứng minh, cho mọi không gian $H^p$ với $1 < p < \infty$.

::: theorem thm:gkrn-jumps (Widom, Gohberg và Krupnik) {lean="none: thư viện không có toán tử Toeplitz trên không gian Hardy, và cuốn sách này phát biểu định lý mà không chứng minh"}
Cho $a$ liên tục trên $\mathbb{T}$ trừ tại hữu hạn điểm, với các giới hạn hữu hạn từ cả hai phía tại mỗi điểm này. Khi đó $T(a)$ là một toán tử Fredholm trên $H^2$ khi và chỉ khi đường cong kín $a^{\#}$ không chứa 0. Trong trường hợp này, $\operatorname{ind} T(a)$ là số đối của số vòng quấn của $a^{\#}$ quanh 0.
:::

Với họ ký hiệu có một bước nhảy trong ví dụ sau, ta có thể chứng minh tất cả bằng các công cụ của cuốn này.

::: example ex:gkrn-jump (Một bước nhảy)
Với $0 \le \beta < \frac32$, đặt $a_\beta(e^{i\theta}) = e^{i\beta\theta}$ với $0 < \theta < 2\pi$. Tại $z = 1$, ký hiệu nhảy từ $e^{2\pi i \beta}$ đến 1.

*Khi $\beta$ nhỏ.* Với $0 \le \beta < \frac12$, các giá trị nằm trên một cung của đường tròn đơn vị ngắn hơn nửa đường tròn. Vậy 0 không thuộc bao lồi của cung, và $T(a_\beta)$ khả nghịch theo @thm:tplz-hartman-wintner. Chỉ số là 0.

*Khi $\beta$ lớn.* Với $\frac12 < \beta < \frac32$, ta viết $a_\beta = a_{\beta - 1} \cdot z$. Các giá trị của $a_{\beta-1}$ lại nằm trên một cung ngắn hơn nửa đường tròn, và $T(a_{\beta - 1})$ khả nghịch theo cùng lập luận. Theo @prop:tplz-product, $T(a_\beta) = T(a_{\beta-1}) \, T(z)$, vì $z \in H^\infty$. Vậy chỉ số là $-1$.

*Trường hợp $\beta = \frac12$.* Ký hiệu $e^{i\theta/2}$ chạy trên nửa đường tròn trên từ 1 đến $-1$, rồi nhảy trở về 1. Ta có $\lVert T(a_\beta) - T(a_{1/2}) \rVert \le \sup_\theta |e^{i\beta\theta} - e^{i\theta/2}| \le 2\pi |\beta - \frac12|$. Vậy ở gần $T(a_{1/2})$, gần bao nhiêu tùy ý, có các toán tử Fredholm có chỉ số 0 và các toán tử Fredholm có chỉ số $-1$. Theo @prop:fred-open, $T(a_{1/2})$ không phải là toán tử Fredholm, mặc dù ký hiệu không có không điểm và $|a_{1/2}| = 1$.

Định lý cho cùng kết luận. Đoạn thẳng từ $e^{2\pi i\beta}$ đến 1 khép kín cung (@fig:gkrn-jump). Với $\beta < \frac12$, đường cong kín không quay quanh 0. Với $\beta = \frac12$, đoạn thẳng từ $-1$ đến 1 chứa 0, và với $\beta > \frac12$, đường cong quay một vòng quanh 0. Hàm `Jump` của `examples/N24/index` tìm được số vòng quấn 0 với $\beta = 0.35$ và $0.45$, và 1 với $\beta = 0.55$, $0.65$ và $1.4$.
:::

::: figure fig:gkrn-jump {fig=n24-gkrn-jump width=0.95}
Các đường cong của $a_\beta(e^{i\theta}) = e^{i\beta\theta}$ cùng với đoạn thẳng khép kín chúng, với $\beta = 0.35$, $0.5$ và $0.65$. Ở bên trái, 0 nằm ngoài đường cong kín, và chỉ số là 0. Ở giữa, 0 nằm trên đoạn thẳng, và $T(a)$ không phải là toán tử Fredholm. Ở bên phải, đường cong quay quanh 0, và chỉ số là $-1$.
:::

Việc phải dùng đoạn thẳng là một tính chất của không gian $H^2$. Trên các không gian dãy $\ell^p$ với $p \ne 2$, các cung tròn thay thế các đoạn thẳng, và hình dạng của chúng phụ thuộc vào $p$ [@rochsilbermann2012]. Vậy với các ký hiệu có bước nhảy, chỉ số có thể phụ thuộc vào $p$. Với một ký hiệu có chuỗi Fourier hội tụ tuyệt đối, điều này không xảy ra. Toán tử của nó bị chặn trên mỗi $\ell^p$, và đường cong của nó không có chỗ đứt nào phải khép kín.

::: check chk:gkrn-systems
1. Tìm chỉ số của $T(a)$ với ký hiệu ma trận $a$ có các phần tử trên đường chéo là $z^2$ và $z^{-1}$ và phần tử 1 ở hàng thứ nhất, cột thứ hai.
2. Cho $a = 1$ trên nửa đường tròn trên và $a = i$ trên nửa đường tròn dưới. Toán tử $T(a)$ có phải là một toán tử Fredholm không? Chỉ số của nó là bao nhiêu?
3. Bước 5 của chứng minh không còn đúng ở chỗ nào khi $N = 1$?
:::
