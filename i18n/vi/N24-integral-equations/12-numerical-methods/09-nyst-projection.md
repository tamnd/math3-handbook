---
title: "Phép chiếu và phép lặp"
source: content/N24-integral-equations/12-numerical-methods/09-nyst-projection.md
source_hash: "0f4cabdf"
translator: agent
reviewed_by: ""
---

Phương pháp Nyström thay thế tích phân. Họ phương pháp lớn còn lại giữ nguyên toán tử $K$ và thay thế không gian: ta tìm nghiệm trong một không gian hữu hạn chiều. Chứng minh sự hội tụ ngắn hơn, vì ở đây sai số thật sự tiến đến 0 theo chuẩn toán tử. Phần thứ hai của mục này giải các hệ. Phần này dùng không gian sinh bởi $g, Kg, K^2g, \dots$, và chỉ cần một vài phép nhân với ma trận.

## Các phương pháp chiếu

Cho $X$ là một không gian Banach. Một *phép chiếu* là một toán tử $P \in B(X)$ với $P^2 = P$. Cho $P_n$ là các phép chiếu có miền giá trị $X_n$ hữu hạn chiều. **Phương pháp chiếu** cho $u - Ku = g$ là phương trình
$$ u_n - P_n K u_n = P_n g . $$ {#eq:nyst-projection}
Mỗi nghiệm thuộc $X_n$, vì $u_n = P_n(g + Ku_n)$. Trong một cơ sở của $X_n$, đây là một hệ có số phương trình bằng số ẩn.

- *Collocation.* Cho $X = C(D)$, và cho $P_n v$ là hàm trong $X_n$ có cùng giá trị với $v$ tại một số điểm cố định $x_1, \dots, x_m$. Muốn vậy, mỗi bộ giá trị tại các điểm này phải ứng với đúng một hàm trong $X_n$. Khi đó @eq:nyst-projection nói rằng $u_n \in X_n$ thỏa mãn phương trình tích phân tại các điểm $x_i$. Phép nội suy tuyến tính giữa các điểm là một ví dụ. Các phần tử của ma trận là các tích phân đơn.
- *Phương pháp Galerkin.* Cho $X$ là một không gian Hilbert như $L^2(D)$, và cho $P_n$ là phép chiếu trực giao lên $X_n$. Khi đó @eq:nyst-projection nói rằng $u_n - Ku_n - g$ trực giao với $X_n$. Các phần tử của ma trận là các tích phân kép $\langle K e_j, e_i \rangle$ với một cơ sở $e_1, \dots, e_m$ của $X_n$.

::: theorem thm:nyst-projection (Các phương pháp chiếu hội tụ) {lean="none: thư viện không có phương pháp chiếu cho phương trình toán tử"}
Cho $K \in B(X)$ compact, cho $I - K$ là đơn ánh, và cho $P_n v \to v$ với mỗi $v \in X$.

1. $\lVert (I - P_n) K \rVert \to 0$.
2. Tồn tại các số $n_0$ và $C$ có các tính chất sau với $n \ge n_0$. Với mỗi $g \in X$, phương trình @eq:nyst-projection có đúng một nghiệm $u_n$, và với nghiệm $u$ của $u - Ku = g$,
$$ \frac1C \lVert u - P_n u \rVert \le \lVert u - u_n \rVert \le C \lVert u - P_n u \rVert . $$ {#eq:nyst-projection-error}
:::

::: proof
1. Theo @thm:omap-banach-steinhaus, tồn tại một $b$ sao cho $\lVert P_n \rVert \le b$ với mọi $n$. Cho $\varepsilon > 0$. Ảnh của hình cầu đơn vị qua $K$ có bao đóng compact. Vậy có hữu hạn phần tử $v_1, \dots, v_m$ sao cho mỗi $Kw$ với $\lVert w \rVert \le 1$ cách một trong các phần tử đó không quá $\varepsilon$. Khi đó
$$ \lVert (I - P_n) K w \rVert \le (1 + b) \varepsilon + \max_i \lVert (I - P_n) v_i \rVert . $$
Giá trị lớn nhất này tiến đến 0. Vậy chuẩn không vượt quá $(2 + b) \varepsilon$ với $n$ đủ lớn.

2. Toán tử $I - K$ khả nghịch theo @thm:fred-alternative. Cho $L$ là chuẩn của toán tử ngược. Ta có $I - P_n K = (I - K) + (I - P_n)K$. Chọn $n_0$ sao cho $L \, \lVert (I - P_n)K \rVert \le \frac12$ với $n \ge n_0$. Theo @prop:cmap-neumann, $I - P_n K$ khả nghịch, và toán tử ngược có chuẩn không vượt quá $2L$. Từ $P_n u - P_n K u = P_n g$ và @eq:nyst-projection, ta được
$$ (I - P_n K)(u_n - u) = P_n g - u + P_n K u = P_n u - u . $$
Vậy $\lVert u_n - u \rVert \le 2L \lVert u - P_n u \rVert$. Cũng đẳng thức này cho $\lVert u - P_n u \rVert \le (1 + b \lVert K \rVert) \lVert u - u_n \rVert$.
:::

Sai số của phương pháp là sai số của $P_n$ đối với một hàm duy nhất $u$, sai khác một hệ số hằng. Với phương pháp Galerkin, $\lVert u - P_n u \rVert$ là khoảng cách từ $u$ đến $X_n$, nên không có phần tử nào khác của $X_n$ tốt hơn quá một hệ số hằng. Trong @prop:hilb-galerkin, điều này đúng với mỗi $n$, vì dạng ở đó có tính cưỡng bức. Ở đây $I - K$ chỉ là đơn ánh, và một $n$ nhỏ có thể cho một hệ suy biến.

Chứng minh này vẫn đúng nếu $P_n v \to v$ chỉ đúng với mọi $v$ trong một không gian con đóng $Y$ chứa $Ku$ với mọi $u \in X$, nếu $\lVert P_n \rVert \le b$ với mọi $n$ và nếu $g \in Y$. Trường hợp này bao gồm các hàm bậc thang, vốn không liên tục: $X$ là không gian các hàm đo được bị chặn trên $[0, 1]$ với chuẩn supremum, và $Y = C[0, 1]$. Định lý nói về các toán tử $I - K$ với $K$ compact. Với một toán tử $T$ có chỉ số khác 0, không có phương pháp nào thuộc loại này hội tụ được với mọi $g$. Giả sử $P_n T u_n = P_n g$ có đúng một nghiệm $u_n = B_n g$ trong $X_n$ với mỗi $g$, và $B_n g \to Bg$. Theo @thm:omap-banach-steinhaus, các chuẩn $\lVert B_n \rVert$ có một cận chung. Lấy giới hạn của $P_n T B_n g = P_n g$, ta được $TBg = g$. Vì $B_n T P_n v = P_n v$, lấy giới hạn ta cũng được $BTv = v$. Vậy $T$ là song ánh, và chỉ số của nó bằng 0. Với các toán tử Toeplitz có số vòng quay 0, các phần cắt hữu hạn hội tụ, nhưng chứng minh cần nhiều hơn là một chuẩn nhỏ (@exr:gkrn-finite-section).

::: pitfall pit:nyst-runge (Đa thức tại các điểm cách đều)
Giả thiết $P_n v \to v$ là một điều kiện thực sự. Cho $P_n v$ là đa thức bậc $n$ có cùng giá trị với $v$ tại $n + 1$ điểm cách đều của $[-1, 1]$. Với $v(x) = \frac{1}{1 + 25x^2}$, sai số lớn nhất tăng không bị chặn theo $n$, như C. Runge đã phát hiện [@runge1901]. Vậy $P_n v \to v$ không đúng với hàm liên tục này, và @thm:nyst-projection không nói gì về phương pháp collocation với các đa thức này. Các hàm tuyến tính từng khúc có $\lVert P_n \rVert = 1$ và không gặp khó khăn như vậy.
:::

::: example ex:nyst-step (Hàm bậc thang, và thêm một tích phân)
Ta giải $u(t) = 1 + \int_0^t u(s) \, ds$ với nghiệm $e^t$ trên $[0, 1]$. Cho $u_m$ là hằng trên mỗi đoạn trong $m$ đoạn bằng nhau, và cho hàm này thỏa mãn phương trình tại trung điểm của các đoạn. Bảng cho sai số lớn nhất trên $[0, 1]$, sai số lớn nhất tại các trung điểm, và sai số lớn nhất tại các đầu của các đoạn đối với hàm mới $\hat u_m(t) = 1 + \int_0^t u_m(s) \, ds$.

| $m$ | 4 | 8 | 16 | 32 | 64 |
| --- | --- | --- | --- | --- | --- |
| $u_m$, mọi điểm | $.31$ | $.16$ | $.083$ | $.042$ | $.021$ |
| $u_m$, các trung điểm | $3.0 \cdot 10^{-2}$ | $8.1 \cdot 10^{-3}$ | $2.1 \cdot 10^{-3}$ | $5.4 \cdot 10^{-4}$ | $1.4 \cdot 10^{-4}$ |
| $\hat u_m$, các đầu đoạn | $1.4 \cdot 10^{-2}$ | $3.6 \cdot 10^{-3}$ | $8.9 \cdot 10^{-4}$ | $2.2 \cdot 10^{-4}$ | $5.5 \cdot 10^{-5}$ |

Đối với $e^t$, một hàm bậc thang tốt nhất cũng chỉ có sai số cỡ $h = \frac1m$, và $u - u_m$ có cỡ này. Nhưng một tích phân của nghiệm thì chính xác hơn, và các giá trị tại các trung điểm cũng vậy. Sai số của chúng có cỡ $h^2$ (@exr:nyst-step-collocation).
:::

Trong trường hợp tổng quát, hàm $\hat u_n = g + Ku_n$ được gọi là *nghiệm lặp*. Hàm này thỏa mãn $\hat u_n - u = K(u_n - u)$. Toán tử $K$ lấy trung bình, và sai số $u_n - u$ thường đổi dấu nhiều lần, nên $K(u_n - u)$ có thể nhỏ hơn nhiều. Điều này không phải là nhờ may mắn: $P_n \hat u_n = u_n$, nên $\hat u_n = g + KP_n \hat u_n$ là một phương trình kiểu Nyström, có sai số do $K(P_n u - u)$ quyết định.

Nếu các tích phân trong một phương pháp chiếu được tính bằng một công thức cầu phương, thì sai số của công thức này cộng thêm vào sai số của phép chiếu. Với một nhân trơn trên một đường cong hoặc trên một đoạn, phương pháp Nyström không cần tính tích phân nào và có tốc độ của các công thức tốt nhất. Các phương pháp chiếu được dùng khi thiếu những công thức tốt trên toàn miền, chẳng hạn với các mặt có đỉnh và cạnh.

## Phép lặp trong không gian các lũy thừa

Để giải trực tiếp một hệ có ma trận đặc với $N$ ẩn, ta cần $\frac{2N^3}{3}$ phép toán. Chuỗi Neumann $\sum_m K^m g$ chỉ cần các phép nhân, nhưng chỉ hội tụ nếu bán kính phổ của $K$ nhỏ hơn 1. Bây giờ ta giữ lại cùng các vectơ $g, Kg, K^2g, \dots$ và chọn các hệ số tốt hơn. Không gian
$$ \mathcal{K}_m = \operatorname{span} \{ g, Kg, \dots, K^{m-1}g \} $$ {#eq:nyst-krylov-space}
được gọi là một [[krylov-subspace|không gian con Krylov]]. Không gian này là như nhau đối với $K$ và đối với $I - K$. Với $v \in \mathcal{K}_m$, *phần dư* là $g - (I - K)v$. Nếu $v = q(K)g$ với một đa thức $q$ có bậc không quá $m - 1$, thì phần dư là $p(K)g$ với
$$ p(z) = 1 - (1 - z) q(z) , \qquad \deg p \le m , \quad p(1) = 1 . $$ {#eq:nyst-residual-polynomial}
Mỗi đa thức $p$ có hai tính chất này đều xuất hiện, vì khi đó $1 - p(z)$ chia hết cho $1 - z$.

Trong một không gian Hilbert, phương pháp GMRES lấy $v_m \in \mathcal{K}_m$ có chuẩn của phần dư nhỏ nhất [@saad1986]. Tên này là viết tắt của “generalized minimal residual”, nghĩa là phần dư cực tiểu suy rộng. Trong mỗi bước, phương pháp nhân một vectơ với ma trận, làm cho kết quả trực giao với các vectơ trước đó, và giải một bài toán bình phương tối thiểu nhỏ. Sau $m$ bước với một ma trận cỡ $N$, phương pháp đã dùng $m$ phép nhân với ma trận và khoảng $2m^2 N$ phép toán khác. Hàm `GMRES` trong `examples/N24/nystrom/gmres.go` là một chương trình cho phương pháp này.

::: theorem thm:nyst-krylov (Không gian con Krylov của một toán tử compact) {lean="none: thư viện không có không gian con Krylov và không có lý thuyết Riesz cho các không gian riêng suy rộng"}
Cho $X$ là một không gian Banach phức, cho $K \in B(X)$ compact, và cho $I - K$ là đơn ánh.

1. Với mỗi $\varepsilon > 0$, tồn tại một $C_\varepsilon$ sao cho với mọi $m \ge 0$ và mọi $g \in X$, tồn tại một $v_m \in \mathcal{K}_m$ thỏa mãn
$$ \lVert g - (I - K)v_m \rVert \le C_\varepsilon \, \varepsilon^m \, \lVert g \rVert . $$ {#eq:nyst-superlinear}
Trong một không gian Hilbert, các xấp xỉ liên tiếp của GMRES có tính chất này.
2. Cho $K_n$ là các toán tử compact chung với $K_n v \to Kv$ với mỗi $v \in X$. Với mỗi $\eta > 0$, tồn tại các số $m$ và $n_0$ và một đa thức $p$ với $\deg p \le m$ và $p(1) = 1$ sao cho $\lVert p(K_n) \rVert \le \eta$ với mọi $n \ge n_0$.
:::

::: proof
*Kế hoạch cho phần 1.* Chỉ có hữu hạn trị riêng của $K$ có giá trị tuyệt đối ít nhất là $\frac\varepsilon2$. Một đa thức cố định loại bỏ chúng. Trên phần còn lại, các lũy thừa của $K$ giảm như các lũy thừa của $\varepsilon$.

*Phần 1.* Theo @thm:fred-spectrum, phổ của $K$ chỉ có hữu hạn điểm $\mu_1, \dots, \mu_s$ với $|\mu_i| \ge \frac\varepsilon2$. Chúng là các trị riêng, và không có trị riêng nào trong số đó bằng 1. Theo @thm:fred-riesz và @exr:fred-riesz1918, áp dụng cho $\mu_i^{-1} K$, tồn tại các số nguyên $\nu_i \ge 1$ với
$$ X = \ker (K - \mu_i I)^{\nu_i} \oplus (K - \mu_i I)^{\nu_i} X , $$
và không gian thứ hai là đóng. Đặt $p_0(z) = \prod_i (z - \mu_i)^{\nu_i}$ với bậc $d = \sum_i \nu_i$, và cho $Y$ là giao của các không gian đóng $(K - \mu_i I)^{\nu_i} X$ (và $Y = X$ nếu $s = 0$). Không gian này bất biến đối với $K$, vì $K$ giao hoán với $K - \mu_i I$. Vì mọi thừa số giao hoán với nhau, $p_0(K)$ ánh xạ $X$ vào $Y$. Hạn chế $K_Y$ của $K$ trên $Y$ là compact. Giả sử phổ của $K_Y$ có một điểm $\mu$ với $|\mu| \ge \frac\varepsilon2$. Khi đó $\mu$ là một trị riêng của $K_Y$ với một vectơ riêng $v \in Y$, nên $\mu$ là một $\mu_i$ nào đó. Nhưng khi đó $v$ thuộc hạt nhân và thuộc miền giá trị của $(K - \mu_i I)^{\nu_i}$, mà hai không gian này chỉ có chung phần tử 0. Vậy bán kính phổ của $K_Y$ không vượt quá $\frac\varepsilon2$. (Với $Y = \{0\}$ thì không có gì phải chứng minh.) Theo @thm:sptr-gelfand, tồn tại một $C$ với $\lVert K_Y^k \rVert \le C \varepsilon^k$ với mọi $k \ge 0$. Với $m \ge d$, đa thức
$$ p(z) = z^{m-d} \, \frac{p_0(z)}{p_0(1)} $$ {#eq:nyst-krylov-polynomial}
có bậc $m$ và $p(1) = 1$, và
$$ \lVert p(K) g \rVert \le \lVert K_Y^{m-d} \rVert \, \frac{\lVert p_0(K) \rVert}{|p_0(1)|} \, \lVert g \rVert \le \frac{C \varepsilon^{-d} \, \lVert p_0(K) \rVert}{|p_0(1)|} \, \varepsilon^m \lVert g \rVert . $$
Với $m < d$, ta lấy $v_m = 0$ và một hằng số $C_\varepsilon \ge \max(1, \varepsilon^{-d})$. Trong một không gian Hilbert, GMRES có phần dư nhỏ nhất trong $\mathcal{K}_m$, nên phần dư này có cùng cận.

*Phần 2.* Theo @lem:nyst-product, toán tử $K$ là compact và $S = \sup_n \lVert K_n \rVert$ hữu hạn. Áp dụng phần 1 với $\varepsilon = \frac12$ cho mỗi $g$ với cùng một đa thức @eq:nyst-krylov-polynomial, ta được một đa thức $p_1$ với $p_1(1) = 1$ và $S \, \lVert p_1(K) \rVert \le \frac\eta2$. Cho $p(z) = z \, p_1(z)$. Khi đó $p(1) = 1$ và
$$ p(K_n) = p_1(K) K_n + \big( p_1(K_n) - p_1(K) \big) K_n . $$
Số hạng thứ nhất có chuẩn không vượt quá $\frac\eta2$. Với số hạng thứ hai, ta viết
$$ (K_n^j - K^j) K_n = \sum_{i=0}^{j-1} K^i \, (K_n - K) \, K_n^{j-1-i} \, K_n . $$
Mỗi số hạng chứa thừa số $(K_n - K)K_n$, có chuẩn tiến đến 0 theo @lem:nyst-product, và các thừa số khác bị chặn. Vậy số hạng thứ hai có chuẩn nhỏ hơn $\frac\eta2$ với $n$ đủ lớn.
:::

Tốc độ @eq:nyst-superlinear nhanh hơn mọi cấp số nhân. Điều này không có nghĩa là luôn chỉ cần một vài bước: hằng số $C_\varepsilon$ lớn nếu $K$ có nhiều trị riêng lớn hơn $\varepsilon$ hoặc có một trị riêng gần 1. Định lý đúng với mọi toán tử compact, chứ không chỉ với các toán tử đối xứng. Với một nhân thực và dữ kiện thực, ta có thể thay các hệ số của $p$ bằng phần thực của chúng. Khi đó $p(1) = 1$ vẫn đúng, cận vẫn giữ nguyên, và việc tính toán chỉ cần các số thực.

Phần 2 nói rằng số bước không tăng theo cỡ của ma trận. Ta phát biểu điều này một cách chính xác cho phương pháp Nyström. Cho $A = (w_j k(x_i, x_j))$ là ma trận với $N$ nút. Các giá trị của $K_n u$ tại các nút bằng $A$ nhân với các giá trị của $u$ tại các nút. Vậy với $b = (g(x_1), \dots, g(x_N))$, các thành phần của $p(A)b$ là các giá trị của $p(K_n)g$, và có giá trị tuyệt đối không vượt quá $\eta \lVert g \rVert$. GMRES làm cho chuẩn Euclid của phần dư nhỏ nhất có thể. Vậy phần dư $r_m$ của nó thỏa mãn
$$ \Big( \frac1N \sum_{i=1}^N |r_{m,i}|^2 \Big)^{1/2} \le \eta \, \max |g| \qquad \text{với mọi } n \ge n_0 , $$ {#eq:nyst-steps}
với cùng một $m$ cho mọi cỡ.

Phần dư nhỏ thì sai số nhỏ. Theo @thm:nyst-anselone, các ma trận nghịch đảo của $I - A$ bị chặn theo chuẩn cực đại bởi một số $C$ với $n \ge n_0$, nếu $n_0$ đủ lớn. Cho $|w_j| \le \frac\kappa N$ và $|k| \le M$. Sai số ứng với phần dư $r$ là $e = (I - A)^{-1} r = r + (I - A)^{-1} A r$. Mỗi thành phần của $Ar$ có giá trị tuyệt đối không vượt quá
$$ \frac{\kappa M}{N} \sum_j |r_j| \le \kappa M \Big( \frac1N \sum_j |r_j|^2 \Big)^{1/2} . $$
Vậy căn bậc hai của trung bình các bình phương của các thành phần của $e$ không vượt quá $1 + C \kappa M$ lần đại lượng tương ứng của $r$.

::: example ex:nyst-steps (Loại hai và loại một)
Ta đếm số bước của GMRES cho đến khi phần dư không vượt quá $10^{-10}$ lần vế phải, đối với elip có các bán trục 2 và 1. Toán tử thứ nhất là toán tử của bài toán Dirichlet, $K - \frac12 I$. Toán tử thứ hai là ma trận của @alg:nyst-symm cho phương trình Symm. Vế phải là $f = e^{x_1} \cos x_2$ hoặc một vectơ gồm $N$ số ngẫu nhiên.

| toán tử | vế phải | $N = 16$ | 32 | 64 | 128 | 256 |
| --- | --- | --- | --- | --- | --- | --- |
| $K - \frac12 I$ | $f$ | 6 | 6 | 6 | 6 | 6 |
| $K - \frac12 I$ | ngẫu nhiên | 9 | 9 | 9 | 9 | 9 |
| Symm | $f$ | 9 | 11 | 11 | 11 | 11 |
| Symm | ngẫu nhiên | 16 | 23 | 31 | 40 | 51 |

Với $N = 32$ và $f$, các phần dư tương đối của toán tử thứ nhất là $.23$, $.027$, $1.1 \cdot 10^{-3}$, $1.4 \cdot 10^{-5}$, $5 \cdot 10^{-8}$ và $5 \cdot 10^{-11}$. Mỗi bước có lợi hơn bước trước nó. Các trị riêng của $2K$ là $-1$ và $\pm 3^{-m}$ với $m \ge 1$ (@chk:nyst-projection), và có một đa thức bậc thấp nhận giá trị nhỏ tại tất cả các trị riêng này.

Toán tử của phương trình Symm là compact, và không có dạng $I - K$. Trị riêng của toán tử này ứng với tần số $m$ vào khoảng $\frac{1}{2m}$. Hàm $f$ gần như không có tần số cao, nên các trị riêng nhỏ không có vai trò gì, và số bước dừng ở 11. Một vectơ ngẫu nhiên có mọi tần số, và khi đó số bước tăng theo $N$.
:::

Đây là thêm một lý do để dùng các phương trình loại hai. Với các phương trình khác, ta nhân với một toán tử gần với toán tử ngược, gọi là *bộ tiền điều kiện*, để tích có dạng $I - K$ với $K$ compact. Với phương trình Symm, toán tử ngược của $\Lambda_1$ trong chứng minh của @thm:nyst-log-convergence làm được việc này, và đó là một phép nhân đối với các hệ số Fourier. Với các hệ Toeplitz, các ma trận luân hoàn đóng cùng vai trò đó, và tập C6 Xử lý tín hiệu trình bày chúng.

Khi dùng phương pháp đa cực nhanh cho các phép nhân, việc giải bài toán Dirichlet với $N$ nút cần $O(Np)$ phép toán cho mỗi bước, và số bước bị chặn. Với $N = 10000$ trên elip và $p = 30$, chương trình cần 7 bước để được phần dư tương đối $10^{-12}$ và mất khoảng nửa giây, và sai số của thế vị tại $(.5, .3)$ là $6 \cdot 10^{-15}$ (@exr:nyst-fast-ellipse). Ma trận đầy đủ sẽ có $10^8$ phần tử.

::: check chk:nyst-projection
1. Nhân của @eq:layr-opening-equation là $-\frac{1}{\pi(5 - 3\cos(t + \tau))}$. Dùng chuỗi của @ex:nyst-strip để tìm $2K \cos mt$ và $2K \sin mt$.
2. Cho $K$ có hạng 1. GMRES cần bao nhiêu bước để được nghiệm đúng của $u - Ku = g$?
3. Cho $K = \frac12 I$ trên một không gian vô hạn chiều, và cho $P_n v \to v$ với mọi $v$. Giả thiết nào của @thm:nyst-projection không được thỏa mãn? Phương pháp có vẫn hội tụ không?
:::
