---
title: "Phương pháp nghịch đảo"
source: content/C13-monte-carlo-methods/02-generating-random-variables/03-rvgn-inverse.md
source_hash: "b81f974d"
translator: agent
reviewed_by: ""
---

Từ đây trở đi, ta dùng giả thiết của P1 (@rem:sim-ideal): chương trình lấy được các số độc lập $U_1, U_2, \dots$, đều trên $(0, 1)$. @sec:rvgn-next quay lại giả thiết này. Cách thứ nhất để biến $U$ thành một mẫu là phép biến đổi ngược của P1 (@thm:inverse-transform). Nếu $F$ là một [[distribution-function|hàm phân phối]] và $F^{-1}(u) = \inf \{ x : F(x) \ge u \}$ là [[quantile-function|hàm phân vị]] của nó (@def:quantile-function), thì $F^{-1}(U)$ có hàm phân phối $F$. P3 chứng minh cùng sự kiện này bằng ngôn ngữ của độ đo: mọi phân phối trên $\mathbb{R}$ là ảnh của độ đo Lebesgue trên $(0, 1)$ qua hàm phân vị của nó (@prop:pspace-quantile-sample).

## Hai dạng đóng

Phương pháp nghịch đảo là lựa chọn hàng đầu khi $F^{-1}$ có dạng đóng. Với phân phối Cauchy, ta cần số

$$ \psi = \int_{-\infty}^{\infty} \frac{dx}{1 + x^2} = 3.14159\ldots , $$

là cùng một số với $\pi$ trong @eq:rvgn-normal-density. Ta gọi nó là $\psi$ vì $\pi$ là tên của phân phối mục tiêu.

::: example ex:rvgn-inversion (Phân phối mũ và phân phối Cauchy)
Phân phối $\operatorname{Exp}(1)$ có $F(x) = 1 - e^{-x}$ với $x \ge 0$, nên $F^{-1}(u) = -\log(1 - u)$ và $F^{-1}(0.5) = \log 2 = 0.6931$. [[cauchy-distribution|Phân phối Cauchy]] (P1, @def:cauchy-law) có mật độ $\psi^{-1} (1 + x^2)^{-1}$, nên
$$ F(x) = \frac12 + \frac{\arctan x}{\psi} , \qquad F^{-1}(u) = \tan\big( \psi (u - \tfrac12) \big) , $$
và $F^{-1}(0.9) = 3.0777$. P1 đã tìm ra cùng ánh xạ này trong @prop:cl-cauchy-tangent. Mã nguồn viết math.Pi cho $\psi$.
:::

Các hàm Exponential và Cauchy của inverse.go cài đặt cả hai ánh xạ.

## Các phân phối rời rạc và chi phí của một phép tìm kiếm

Cho $X$ nhận các giá trị $0, 1, 2, \dots$ với các xác suất $p_0, p_1, \dots$, và cho $F(k) = p_0 + \dots + p_k$. Phương pháp nghịch đảo trả về $k$ nhỏ nhất với $U \le F(k)$. Khi đó $X = k$ khi và chỉ khi $F(k - 1) < U \le F(k)$, là một biến cố có xác suất $p_k$. Cách đơn giản nhất để tìm $k$ là so sánh $U$ với $F(0)$, $F(1)$, và cứ thế tiếp tục. Một bảng chỉ dẫn cho phép bắt đầu tìm kiếm ở một chỗ tốt hơn. Cố định $m \ge 1$, cho $X$ chỉ nhận các giá trị $0, \dots, n - 1$, và cho $g_j$ là $k$ nhỏ nhất với $F(k) \ge j/m$, với $j = 0, \dots, m - 1$. Khi có $U$, đặt $J = \lfloor m U \rfloor$ và tìm kiếm đi lên từ $g_J$.

::: proposition prop:rvgn-sequential-search (Chi phí của một phép tìm kiếm) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
1. Phép tìm kiếm tuần tự trả về $X$ có phân phối $(p_k)$, và nó thực hiện $X + 1$ phép so sánh. Số phép so sánh trung bình là $1 + \mathbb{E} X$.
2. Phép tìm kiếm từ bảng chỉ dẫn trả về cùng $X$ đó. Số phép so sánh trung bình của nó là
$$ 1 + \mathbb{E} X - \frac{1}{m} \sum_{j=0}^{m-1} g_j \le 1 + \frac{n - 1}{m} . $$
:::

::: proof
1. Phép tìm kiếm so sánh $U$ với $F(0), F(1), \dots, F(X)$ và dừng ở lần thành công đầu tiên, nên nó thực hiện $X + 1$ phép so sánh. Lấy trung bình.
2. Mọi $k < g_J$ có $F(k) \le F(g_J - 1) < J/m \le U$. Vậy $k$ nhỏ nhất với $U \le F(k)$ ít nhất bằng $g_J$, và phép tìm kiếm từ $g_J$ tìm ra cùng $X$ đó với $X - g_J + 1$ phép so sánh. Biến $J$ đều trên $\{0, \dots, m - 1\}$, nên giá trị trung bình là $1 + \mathbb{E} X - \frac1m \sum_j g_j$. Để có cận, đặt $g_m = n - 1$. Vì $F(n - 1) = 1$, ta có $F(g_{j+1}) \ge (j + 1)/m > U$ trên $\{J = j\}$, nên $X \le g_{J+1}$. Số phép so sánh không vượt quá $g_{J+1} - g_J + 1$, và giá trị trung bình của số này là $1 + (g_m - g_0)/m \le 1 + (n - 1)/m$.
:::

Với [[poisson-distribution|phân phối Poisson]] có kỳ vọng $100$, phép tìm kiếm tuần tự trung bình thực hiện $101$ phép so sánh. Chương trình của chúng tôi tìm được $100.9896 \pm 0.0100$ với $10^6$ lần lấy mẫu từ hạt giống $32$; ở đây và ở dưới, $\pm$ cho một sai số chuẩn. Ta cắt phân phối ở $n = 250$ giá trị và đặt $F(249) = 1$. Việc này làm phân phối thay đổi một lượng bằng khối lượng xác suất nằm sau $249$, là $1.9 \cdot 10^{-36}$. Một bảng chỉ dẫn với $m = 100$ ô cần trung bình đúng $2.000000$ phép so sánh, so với cận $3.49$ của phần 2. Với $m = 250$ ô, giá trị trung bình là $1.404000$, so với cận $1.996$. Chương trình đo được $1.9926 \pm 0.0074$ và $1.4014 \pm 0.0045$ từ hạt giống $31$. Chi phí của bảng là $m$ số trong bộ nhớ, chỉ cần xây dựng một lần. P1 xây dựng bảng bí danh cho cùng mục đích này (@sec:sim-discrete).

Các hàm SequentialSearch và Guide.Sample của inverse.go cài đặt cả hai phép tìm kiếm.

## Nghịch đảo bằng một bộ giải số

Hàm phân phối chuẩn $\Phi$ không có hàm ngược ở dạng đóng. Một chương trình vẫn có thể nghịch đảo nó: giải $\Phi(x) = u$ bằng phương pháp chia đôi trên $[-40, 40]$. Sau $s$ bước, khoảng có độ dài $80 \cdot 2^{-s}$, nên $47$ bước đạt dung sai $10^{-12}$. Với $u = 0.975$, chương trình trả về $x = 1.95996398454042$. Đầu ra không chính xác, nhưng sai số của nó có một cận đơn giản. Giả sử giá trị tính được $\tilde x(u)$ luôn thỏa mãn $\lvert \tilde x(u) - F^{-1}(u) \rvert \le \delta$. Khi đó

$$ \{ F^{-1}(U) \le t - \delta \} \subseteq \{ \tilde x(U) \le t \} \subseteq \{ F^{-1}(U) \le t + \delta \} , $$

nên hàm phân phối $\tilde F$ của $\tilde x(U)$ thỏa mãn $F(t - \delta) \le \tilde F(t) \le F(t + \delta)$ với mọi $t$. Sai số làm tròn của $\Phi$ tính được cộng thêm vào $\delta$. Cái giá phải trả là thời gian: @sec:rvgn-opening đo được $1700$ ns cho mỗi giá trị, so với $25$ ns của ziggurat. Số thực kép đều thêm một giới hạn thứ hai. Giá trị dương nhỏ nhất của nó là $2^{-53}$ (@prop:rvgn-float-uniform), và $\Phi^{-1}(2^{-53}) = -8.2095$. Vậy phương pháp nghịch đảo áp dụng cho $1 - U$ không bao giờ trả về một giá trị nhỏ hơn $-8.2095$, trong khi một giá trị chuẩn chính xác nhỏ hơn số đó với xác suất $2^{-53}$.

::: check chk:rvgn-inverse

1. Tìm ánh xạ $F^{-1}$ cho mật độ $2x$ trên $[0, 1]$.
2. Trong phần 2 của @prop:rvgn-sequential-search, tại sao $J$ đều trên $\{0, \dots, m - 1\}$?
3. Cần bao nhiêu bước của phương pháp chia đôi trên $[-40, 40]$ để đạt dung sai $10^{-6}$?
:::
