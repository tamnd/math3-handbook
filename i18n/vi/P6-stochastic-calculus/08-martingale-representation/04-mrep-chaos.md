---
title: "Hỗn loạn Wiener"
source: content/P6-stochastic-calculus/08-martingale-representation/04-mrep-chaos.md
source_hash: "3b9d2334"
translator: agent
reviewed_by: ""
---

Trong @thm:mrep-ito, hàm dưới dấu tích phân $H_s$ lại là một biến bình phương khả tích và $\mathcal{F}_s$-đo được, nên nó cũng có một biểu diễn riêng, và cứ thế tiếp tục. Khai triển hết các bước đó, ta viết được $F$ thành một tổng các tích phân theo $n$ thời điểm, mỗi $n$ có một tích phân. Mục này xây dựng trực tiếp các tích phân ấy, bằng các tích của các số gia trên những ô rời nhau.

Ký hiệu $\langle f, g \rangle$ và $\lVert f \rVert$ là tích trong và chuẩn của $L^2([0, T]^n)$ với độ đo Lebesgue. Đối xứng hóa của $f$ là
$$ \tilde f (s_1, \dots, s_n) = \frac{1}{n!} \sum_{\pi} f(s_{\pi(1)}, \dots, s_{\pi(n)}) , $$
trong đó tổng lấy trên các hoán vị $\pi$ của $\{1, \dots, n\}$. Đó là trung bình của $n!$ ánh xạ bảo toàn chuẩn, nên $\lVert \tilde f \rVert \le \lVert f \rVert$. Với $f$ trên $[0, T]$, $f^{\otimes n}(s_1, \dots, s_n) = f(s_1) \cdots f(s_n)$.

Cho $0 = r_0 < r_1 < \dots < r_m = T$ là một phân hoạch của $[0, T]$, với các ô $A_k = (r_{k-1}, r_k]$, các số gia $\Delta B_k = B_{r_k} - B_{r_{k-1}}$ và đường kính $\max_k \lvert A_k \rvert$. Một hàm sơ cấp bậc $n$ là một hàm
$$ f = \sum_{k_1, \dots, k_n = 1}^m a_{k_1 \dots k_n} \mathbf{1}_{A_{k_1} \times \dots \times A_{k_n}} \quad \text{với } a_{k_1 \dots k_n} = 0 \text{ khi có hai chỉ số bằng nhau}. $$ {#eq:mrep-elementary}
Nó bằng $0$ trên các ô chạm vào một đường chéo $s_i = s_j$.

::: definition def:mrep-multiple-integral (Tích phân Wiener-Itô bội)
Với một hàm sơ cấp $f$ như trong @eq:mrep-elementary, đặt
$$ I_n(f) = \sum_{k_1, \dots, k_n = 1}^m a_{k_1 \dots k_n} \Delta B_{k_1} \cdots \Delta B_{k_n} . $$
Với $f \in L^2([0, T]^n)$, gọi $I_n(f)$ là giới hạn trong $L^2(\mathbb{P})$ của $I_n(f_j)$ với các hàm sơ cấp $f_j \to f$ trong $L^2([0, T]^n)$. Đây là **tích phân Wiener-Itô bội** bậc $n$ của $f$. Đặt $I_0(c) = c$ với các hằng số. Hỗn loạn Wiener bậc $n$ là $\mathcal{H}_n = \{ I_n(f) : f \in L^2([0, T]^n) \}$, và $\mathcal{H}_0$ là không gian các hằng số.
:::

Định nghĩa này cần bốn sự kiện. Thứ nhất, $I_n(f)$ với $f$ sơ cấp không phụ thuộc vào phân hoạch. Một phép làm mịn phân hoạch chia mỗi ô ngoài đường chéo thành các ô ngoài đường chéo, và chia mỗi $\Delta B_k$ thành một tổng các số gia, nên tích khai triển ra cùng một giá trị. Hai phân hoạch có một phân hoạch chung mịn hơn cả hai.

Thứ hai, $I_n(f) = I_n(\tilde f)$, vì tích $\Delta B_{k_1} \cdots \Delta B_{k_n}$ không đổi khi hoán vị các chỉ số.

Thứ ba, phép đẳng cự. Cho $f$ và $g$ là các hàm sơ cấp có bậc $n$ và $n'$ trên cùng một phân hoạch, với các hệ số $a$ và $b$. Với $k_1, \dots, k_n$ đôi một khác nhau và $l_1, \dots, l_{n'}$ đôi một khác nhau, trung bình của $\Delta B_{k_1} \cdots \Delta B_{k_n} \Delta B_{l_1} \cdots \Delta B_{l_{n'}}$ là tích của các thừa số $\mathbb{E} \Delta B_k^e$ với $e \le 2$ lấy trên các ô, do tính độc lập. Một ô xuất hiện đúng một lần cho thừa số $0$, nên trung bình bằng $0$ trừ khi hai tập chỉ số bằng nhau, và khi đó nó là $\lvert A_{k_1} \rvert \cdots \lvert A_{k_n} \rvert$. Vậy $\mathbb{E} I_n(f) I_{n'}(g) = 0$ với $n \ne n'$. Với $n = n'$ và $f$, $g$ đối xứng, mỗi tập chỉ số đến từ $n!$ bộ có thứ tự ở mỗi phía, nên
$$ \mathbb{E} I_n(f) I_n(g) = n! \sum_{k_1, \dots, k_n} a_{k_1 \dots k_n} b_{k_1 \dots k_n} \lvert A_{k_1} \rvert \cdots \lvert A_{k_n} \rvert = n! \langle f, g \rangle . $$
Kết hợp với sự kiện thứ hai, với mọi hàm sơ cấp $f$ và $g$ ta có
$$ \mathbb{E} I_n(f) I_{n'}(g) = \delta_{n n'} \, n! \, \langle \tilde f, \tilde g \rangle , \qquad \mathbb{E} I_n(f)^2 = n! \, \lVert \tilde f \rVert^2 \le n! \, \lVert f \rVert^2 . $$ {#eq:mrep-chaos-isometry}

Thứ tư, các hàm sơ cấp trù mật trong $L^2([0, T]^n)$. Gọi $K$ là bao đóng của tập các hàm bậc thang trên các ô của các phân hoạch $r_k = k T 2^{-j}$. Các tập Borel $A \subseteq [0, T]^n$ với $\mathbf{1}_A \in K$ lập thành một hệ Dynkin, nhờ hội tụ bị trội cho các hợp tăng, và hệ này chứa các tích của những khoảng nhị phân này, một π-hệ sinh ra các tập Borel. Theo @thm:salg-pi-lambda, mọi $\mathbf{1}_A$ thuộc $K$, nên $K = L^2([0, T]^n)$ theo @thm:lsp-dense. Một hàm bậc thang $g$ với $\lvert g \rvert \le c$ trên lưới nhị phân mức $j$ cũng là một hàm bậc thang trên mọi mức mịn hơn $j' \ge j$. Ở mức đó, các ô có $k_i = k_{i'}$ ứng với một cặp $i < i'$ cố định có tổng độ đo $T^n 2^{-j'}$, nên việc bỏ các ô chạm vào một đường chéo làm $g$ thay đổi không quá $c^2 \binom{n}{2} T^n 2^{-j'}$ theo bình phương của chuẩn. Đại lượng này dần tới $0$.

Theo @eq:mrep-chaos-isometry, $I_n(f_j)$ là một dãy Cauchy khi $f_j$ là một dãy Cauchy, và hai dãy có cùng giới hạn cho cùng một giới hạn. Vậy $I_n(f)$ được xác định đúng đắn, và @eq:mrep-chaos-isometry cùng $I_n(f) = I_n(\tilde f)$ đúng với mọi $f$ do tính liên tục. Mỗi $I_n(f)$ là $\mathcal{F}_T$-đo được, và có trung bình $0$ với $n \ge 1$, vì trực giao với $\mathcal{H}_0$. Trên các hàm đối xứng, $I_n / \sqrt{n!}$ bảo toàn chuẩn, nên $\mathcal{H}_n$ là ảnh của một không gian đầy đủ qua một phép đẳng cự, tức là một không gian con đóng của $L^2(\mathcal{F}_T)$. Các hỗn loạn Wiener có bậc khác nhau thì trực giao với nhau.

Các tích phân của những tích $f^{\otimes n}$ là các đa thức của một biến Gauss. Nhắc lại các đa thức không-thời gian $H_n(t, x)$ của @eq:itof-space-time. Chúng thỏa mãn @eq:itof-backward-heat, và có $H_n(0, x) = x^n$, và lấy đạo hàm của chuỗi theo $x$ ta được $\partial_x H_n = n H_{n-1}$. Đa thức $\mathrm{He}_n(x) = H_n(1, x)$ là đa thức Hermite bậc $n$, và $H_n(t, x) = t^{n/2} \mathrm{He}_n(x/\sqrt t)$ với $t > 0$, nhờ phép thế $\theta \mapsto \theta/\sqrt t$ trong @eq:itof-space-time.

::: proposition prop:mrep-hermite (Các tích là đa thức Hermite)
Cho $f$ là một hàm bậc thang trên $[0, T]$, đặt $X_t = \int_0^t f \, dB$ và $V_t = \int_0^t f(s)^2 \, ds$. Với $n \ge 1$ và $t \in [0, T]$,
$$ I_n \big( (f \mathbf{1}_{[0, t]})^{\otimes n} \big) = H_n(V_t, X_t) = n \int_0^t H_{n-1}(V_s, X_s) \, f(s) \, dB_s . $$ {#eq:mrep-hermite}
Nói riêng, $I_n(\mathbf{1}_{[0, 1]^n}) = \mathrm{He}_n(B_1)$, và $\mathbb{E} \mathrm{He}_n(B_1) \mathrm{He}_{n'}(B_1) = \delta_{n n'} \, n!$.
:::

::: proof
Đẳng thức thứ hai. Giả sử $f = a_j$ trên $(s_{j-1}, s_j]$. Ở đó $V_s = V_{s_{j-1}} + a_j^2 (s - s_{j-1})$, nên $u(s, x) = H_n(V_s, x)$ là một đa thức theo $(s, x)$ với $\partial_s u = a_j^2 \partial_t H_n(V_s, x)$. Quá trình $X$ là một martingale liên tục với $\langle X \rangle_s = V_s$. Trên $[s_{j-1}, s_j]$, @cor:itof-time và phương trình truyền nhiệt ngược cho
$$ H_n(V_s, X_s) - H_n(V_{s_{j-1}}, X_{s_{j-1}}) = \int_{s_{j-1}}^s n H_{n-1}(V_r, X_r) \, dX_r , $$
và $dX = f \, dB$ theo @eq:itoi-associativity. Lấy tổng theo $j$ và dùng $H_n(0, 0) = 0$.

Đẳng thức thứ nhất, bằng quy nạp theo $n$. Với $n = 1$ cả hai vế là $X_t$. Cho $n \ge 2$, giả sử khẳng định đúng cho $n - 1$ tại mọi thời điểm, và cố định $t$; ta có thể lấy $t = T$. Đặt $c = \max \lvert f \rvert$, $Z_s = H_{n-1}(V_s, X_s)$, và lấy các phân hoạch của $[0, T]$ chứa các điểm nhảy của $f$, sao cho $f = c_k$ trên $A_k$. Với $j \le m$, gọi $G^n_j$ là tổng của $c_{k_1} \Delta B_{k_1} \cdots c_{k_n} \Delta B_{k_n}$ trên các bộ có thứ tự gồm các chỉ số đôi một khác nhau trong $\{1, \dots, j\}$. Nó là $I_n$ của phần ngoài đường chéo của $(f \mathbf{1}_{[0, r_j]})^{\otimes n}$, và phần này chỉ khác $(f \mathbf{1}_{[0, r_j]})^{\otimes n}$ trên các ô chạm vào một đường chéo, có tổng độ đo không quá $\binom{n}{2} T^{n-1} h$, trong đó đường kính của phân hoạch là $h$. Theo @eq:mrep-chaos-isometry,
$$ \mathbb{E} \big( G^n_j - I_n((f \mathbf{1}_{[0, r_j]})^{\otimes n}) \big)^2 \le \varepsilon_n h , \qquad \varepsilon_n = n! \binom{n}{2} c^{2n} T^{n-1} , $$ {#eq:mrep-offdiagonal}
với mọi $j$. Một bộ có chứa chỉ số $j$ thì chứa nó ở một trong $n$ vị trí, nên $G^n_j = G^n_{j-1} + n c_j \Delta B_j \, G^{n-1}_{j-1}$, và $G^n_m = n \sum_k c_k \Delta B_k \, G^{n-1}_{k-1}$. Do đó
$$ G^n_m - n \int_0^T Z_s f(s) \, dB_s = n \sum_k c_k \Delta B_k \, D_k - n \sum_k c_k \int_{A_k} (Z_s - Z_{r_{k-1}}) \, dB_s , $$
với $D_k = G^{n-1}_{k-1} - Z_{r_{k-1}}$. Theo giả thiết quy nạp cho $n - 1$ tại thời điểm $r_{k-1}$, $Z_{r_{k-1}} = I_{n-1}((f \mathbf{1}_{[0, r_{k-1}]})^{\otimes (n-1)})$, nên $\mathbb{E} D_k^2 \le \varepsilon_{n-1} h$ theo @eq:mrep-offdiagonal. Mỗi $D_k$ là $\mathcal{F}_{r_{k-1}}$-đo được và $\Delta B_k$ độc lập với σ-đại số đó, nên các số hạng của tổng thứ nhất trực giao với nhau, và trung bình bình phương của tổng này là $n^2 \sum_k c_k^2 \lvert A_k \rvert \mathbb{E} D_k^2 \le n^2 c^2 T \varepsilon_{n-1} h$. Theo phép đẳng cự, tổng thứ hai có trung bình bình phương $n^2 \sum_k c_k^2 \int_{A_k} \mathbb{E} (Z_s - Z_{r_{k-1}})^2 \, ds$. Đa thức $Z_s$ bị chặn bởi một hằng số nhân với $1 + \sup_{r \le T} \lvert X_r \rvert^{n-1}$, và biến này thuộc $L^2$ theo @prop:ctm-doob. Vậy $s \mapsto Z_s$ liên tục trong $L^2$ theo hội tụ bị trội, liên tục đều trên $[0, T]$, và tổng này dần tới $0$ cùng với $h$. Dùng @eq:mrep-offdiagonal với $j = m$ và đẳng thức thứ hai, ta được $I_n(f^{\otimes n}) = H_n(V_T, X_T)$.

Với $T = 1$ và $f = 1$, ta có $V_1 = 1$ và $X_1 = B_1$. Khẳng định cuối là @eq:mrep-chaos-isometry với $\lVert \mathbf{1}_{[0, 1]^n} \rVert = 1$.
:::

Mệnh đề cho tính trực giao của các đa thức Hermite đối với phân phối chuẩn mà không cần tính tích phân nào với trọng $\varphi$. Để có một hệ thức truy hồi, lấy đạo hàm của $e^{\theta x - \theta^2/2} = \sum_n \theta^n \mathrm{He}_n(x)/n!$ theo $\theta$: vế trái trở thành $(x - \theta) e^{\theta x - \theta^2/2}$, và so sánh các hệ số của $\theta^n/n!$, ta được
$$ \mathrm{He}_0 = 1 , \quad \mathrm{He}_1 = x , \quad \mathrm{He}_{n+1}(x) = x \, \mathrm{He}_n(x) - n \, \mathrm{He}_{n-1}(x) . $$ {#eq:mrep-hermite-recurrence}
Vậy $\mathrm{He}_2 = x^2 - 1$, $\mathrm{He}_3 = x^3 - 3x$ và $\mathrm{He}_4 = x^4 - 6x^2 + 3$ (@fig:mrep-hermite).

::: figure fig:mrep-hermite {fig=p6-mrep-hermite width=0.95 panels=2}
(a) $\mathrm{He}_0$, $\mathrm{He}_1$ và $\mathrm{He}_2$ trên $[-3, 3]$. (b) $\mathrm{He}_3$, với các không điểm $0$ và $\pm \sqrt 3$ tô đặc, và $\mathrm{He}_4$, với các không điểm $\pm 0.74$ và $\pm 2.33$ để rỗng.
:::

::: algorithm alg:mrep-hermite (Đa thức Hermite bằng hệ thức truy hồi)
Hàm `Hermite` trả về $\mathrm{He}_n(x)$ theo @eq:mrep-hermite-recurrence, chỉ giữ hai giá trị và không bao giờ lập các hệ số.

```go file=examples/P6/representation/representation.go region=hermite
prev, cur := 1.0, x
for k := 1; k < n; k++ {
    prev, cur = cur, x*cur-float64(k)*prev
}
```
:::

::: example ex:mrep-hermite-three (Hỗn loạn Wiener bậc ba của $B_1$)
Theo @prop:mrep-hermite với $T = 1$, $f = 1$ và $n = 3$,
$$ \mathrm{He}_3(B_1) = B_1^3 - 3 B_1 = I_3(\mathbf{1}_{[0, 1]^3}) = 3 \int_0^1 (B_s^2 - s) \, dB_s . $$
Điều này khớp với @eq:mrep-cube: ở đó $B_1^3 = \int_0^1 3 (B_s^2 + 1 - s) \, dB_s$, và $3 B_1 = \int_0^1 3 \, dB_s$, nên hiệu có hàm dưới dấu tích phân $3 (B_s^2 - s)$. Phương sai là $3! = 6 = \mathbb{E} B_1^6 - 6 \mathbb{E} B_1^4 + 9 \mathbb{E} B_1^2$. Bản thân hàm dưới dấu tích phân $3 (B_s^2 - s)$ là $3 I_2(\mathbf{1}_{[0, s]^2})$, thuộc hỗn loạn Wiener bậc hai tại thời điểm $s$.
:::

Khai triển lặp lại @eq:mrep-hermite, ta viết được $\mathrm{He}_n(B_1)$ thành $n!$ lần tích phân lặp $\int_0^1 \int_0^{s_n} \cdots \int_0^{s_2} dB_{s_1} \cdots dB_{s_n}$ trên đơn hình $0 < s_1 < \dots < s_n < 1$. Khối lập phương $[0, 1]^n$ là hợp của $n!$ đơn hình như vậy, mỗi thứ tự của các tọa độ ứng với một đơn hình, mỗi đơn hình có thể tích $1/n!$, nếu không kể các đường chéo (@fig:mrep-simplex). Các tổng sơ cấp của @def:mrep-multiple-integral lấy trên tất cả các đơn hình đó, và thừa số $n!$ đến từ đây.

::: figure fig:mrep-simplex {fig=p6-mrep-simplex width=0.95 panels=2}
(a) Tam giác $0 < s_1 < s_2 < 1$, có diện tích $\frac12$, trong hình vuông đơn vị. (b) Đơn hình $0 < s_1 < s_2 < s_3 < 1$ trong khối lập phương đơn vị, với các đỉnh $(0, 0, 0)$, $(0, 0, 1)$, $(0, 1, 1)$ và $(1, 1, 1)$; sáu đơn hình như vậy lấp đầy khối lập phương.
:::

::: theorem thm:mrep-chaos (Khai triển hỗn loạn Wiener)
Các hỗn loạn Wiener là các không gian con đóng, trực giao với nhau, và $L^2(\mathcal{F}_T) = \bigoplus_{n \ge 0} \mathcal{H}_n$. Mọi $F \in L^2(\mathcal{F}_T)$ có dạng
$$ F = \sum_{n \ge 0} I_n(f_n) \quad \text{trong } L^2 , \qquad \mathbb{E} F^2 = \sum_{n \ge 0} n! \, \lVert f_n \rVert^2 , $$ {#eq:mrep-chaos}
với $f_0 = \mathbb{E} F$ và các hàm đối xứng $f_n \in L^2([0, T]^n)$, duy nhất nếu không kể một tập có độ đo không.
:::

Đây là **khai triển hỗn loạn Wiener** của $F$.

::: proof
Tính trực giao và tính đóng đã được chứng minh sau @def:mrep-multiple-integral. Cho $Z \in L^2(\mathcal{F}_T)$ trực giao với mọi $\mathcal{H}_n$. Cho $f$ là một hàm bậc thang trên $[0, T]$, với $X_T$ và $V_T$ như trong @prop:mrep-hermite. Các số hạng $H_n(V_T, X_T)/n! = I_n(f^{\otimes n})/n!$ trực giao với nhau và có trung bình bình phương $n! V_T^n / (n!)^2 = V_T^n/n!$; các số này có tổng hữu hạn, nên chuỗi $\sum_n H_n(V_T, X_T)/n!$ hội tụ trong $L^2$. Theo @eq:itof-space-time với $\theta = 1$, chuỗi hội tụ từng điểm tới $e^{X_T - V_T/2}$, và một dãy con của các tổng riêng hội tụ hầu chắc chắn tới giới hạn trong $L^2$, nên hai giới hạn trùng nhau. Vậy $Z$ trực giao với $e^{X_T}$. Các hàm bậc thang $f = \sum_j \mu_j \mathbf{1}_{(0, t_j]}$ cho $X_T = \sum_j \mu_j B_{t_j}$, nên @lem:mrep-dense với $S = T$ cho $\mathbb{E}[Z \mathbf{1}_G] = 0$ với mọi $G$ thuộc $\sigma(\mathcal{F}^0_T \cup \mathcal{N})$, và σ-đại số này là $\mathcal{F}_T$ theo @thm:mrep-ito. Theo @thm:lsp-dense, $\mathbb{E} Z^2 = 0$.

Cho $F \in L^2(\mathcal{F}_T)$ và gọi $P_n F$ là hình chiếu trực giao của nó lên $\mathcal{H}_n$ (@thm:hilb-decomposition). Các hình chiếu này đôi một trực giao, nên $\sum_{n \le N} \mathbb{E} (P_n F)^2 \le \mathbb{E} F^2$ với mọi $N$, và các tổng riêng $\sum_{n \le N} P_n F$ lập thành một dãy Cauchy. Giới hạn $G$ của chúng có $P_n G = P_n F$, nên $F - G$ trực giao với mọi hỗn loạn Wiener, và $F = G$ theo phần thứ nhất. Viết $P_n F = I_n(f_n)$ với $f_n$ đối xứng. Khi đó $\mathbb{E} F^2 = \sum_n \mathbb{E} I_n(f_n)^2 = \sum_n n! \lVert f_n \rVert^2$. Nếu $\sum_n I_n(g_n)$ là một khai triển thứ hai, thì chiếu lên $\mathcal{H}_n$ ta được $I_n(g_n) = I_n(f_n)$, và @eq:mrep-chaos-isometry cho $\lVert g_n - f_n \rVert = 0$.
:::

Định lý này và @thm:mrep-ito là hai cách nhìn cùng một sự kiện: hàm dưới dấu tích phân của $I_n(f_n)$ là $H_s = n I_{n-1}(f_n(\cdot, s) \mathbf{1}_{[0, s]^{n-1}})$, thuộc hỗn loạn Wiener bậc $n - 1$. Với $f_n = f^{\otimes n}$, đây là @eq:mrep-hermite; với các $f_n$ khác, nó suy ra từ các tổ hợp tuyến tính và giới hạn, mà ta không trình bày chi tiết.

::: example ex:mrep-exp-chaos (Khai triển hỗn loạn Wiener của một hàm mũ)
Lấy $T = 1$ và $F = e^{B_1 - 1/2}$. Chứng minh ở trên, với $f = 1$, cho
$$ e^{B_1 - 1/2} = \sum_{n \ge 0} \frac{\mathrm{He}_n(B_1)}{n!} , \qquad f_n = \frac{1}{n!} \mathbf{1}_{[0, 1]^n} . $$
Hỗn loạn Wiener bậc $n$ có mômen bậc hai $n! \lVert f_n \rVert^2 = 1/n!$, và @eq:mrep-chaos trở thành $\mathbb{E} e^{2 B_1 - 1} = e = \sum_n 1/n!$. Vậy $\operatorname{Var} F = e - 1$. Cắt chuỗi sau bậc $n$ để lại sai số $(\sum_{k > n} 1/k!)^{1/2}$ trong $L^2$:

| bậc $n$ | $\sum_{k \le n} 1/k!$ | sai số trong $L^2$ |
| --- | --- | --- |
| $0$ | $1$ | $1.310832$ |
| $2$ | $2.5$ | $0.467206$ |
| $4$ | $2.7083333333$ | $0.099742$ |
| $8$ | $2.7182787698$ | $0.001749$ |

Một vài hỗn loạn Wiener đầu mang gần như toàn bộ $F$ (@fig:mrep-chaos). Sai số ở bậc $0$ là độ lệch chuẩn $\sqrt{e - 1}$.
:::

::: figure fig:mrep-chaos {fig=p6-mrep-chaos width=0.95 panels=2}
(a) Mômen bậc hai $1/n!$ của hỗn loạn Wiener bậc $n$ của $e^{B_1 - 1/2}$, cũng là phương sai của nó khi $n \ge 1$, vẽ cho $n = 0, \dots, 6$. (b) Các tổng riêng $\sum_{k \le n} 1/k!$ với $n = 0, \dots, 8$, tăng dần tới $\mathbb{E} F^2 = e$, đường nét đứt.
:::

Quyển P8 Xác suất nhiều chiều đưa ra các cận cho các biến thuộc một hỗn loạn Wiener cố định. Các mômen của chúng được kiểm soát bởi phương sai: với $q \ge 2$, $\lVert I_n(f) \rVert_q \le (q - 1)^{n/2} \lVert I_n(f) \rVert_2$ [@nualart2006, Chapter 1]. Tính siêu co này suy ra từ bất đẳng thức Sobolev lôgarit của @thm:lsi-gauss, và @exr:lsi-hypercontractive xét nó trên siêu lập phương. Một $I_2(f)$ sơ cấp là một dạng toàn phương có đường chéo bằng $0$ của các biến chuẩn $\Delta B_k / \sqrt{\lvert A_k \rvert}$, nên @thm:rmn-hanson-wright chặn được đuôi của nó. Chương này không chứng minh cận nào trong số đó.

::: check chk:mrep-chaos
1. Vì sao định nghĩa của $I_n$ trên các hàm sơ cấp bỏ đi các ô nằm trên đường chéo? Hãy tính $\sum_k \Delta B_k^2$ cho một phân hoạch của $[0, 1]$ và so sánh với $I_2(\mathbf{1}_{[0, 1]^2})$.
2. Tìm khai triển hỗn loạn Wiener của $B_1^2$ và của $B_{1/2} B_1$ trên $[0, 1]$.
:::
