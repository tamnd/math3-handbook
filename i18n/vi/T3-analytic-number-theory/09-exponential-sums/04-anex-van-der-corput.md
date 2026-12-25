---
title: "Phương pháp van der Corput"
source: content/T3-analytic-number-theory/09-exponential-sums/04-anex-van-der-corput.md
source_hash: "6bc4ace5"
translator: agent
reviewed_by: ""
---

Bây giờ cho $f$ là một hàm trơn có đạo hàm đi qua nhiều số nguyên. Nếu $f''$ nhỏ, ta cắt khoảng tại những chỗ mà $f'$ gần một số nguyên. Nếu $f''$ không nhỏ, trước hết ta thay $f$ bằng một hiệu $f(x + h) - f(x)$, vì các đạo hàm của hiệu này nhỏ hơn.

## Đạo hàm cấp hai

::: theorem thm:anex-second-derivative (Tiêu chuẩn đạo hàm cấp hai)
Cho $a \le b$ và $N \ge b - a + 1$ là các số nguyên, $\lambda > 0$ và $R \ge 1$. Cho $f$ khả vi hai lần trên $[a, b]$, sao cho $\lambda \le f''(x) \le R\lambda$ với mọi $x$ trong $[a, b]$, hoặc $\lambda \le -f''(x) \le R\lambda$ với mọi $x$. Khi đó
$$ \Big|\sum_{n = a}^b e(f(n)) \Big| \le 3 R N \sqrt\lambda + \frac{6}{\sqrt\lambda} . $$ {#eq:anex-second-derivative}
:::

::: proof
Nếu $\lambda \ge \frac14$, số hạng thứ nhất ít nhất là $\frac32 N$, và cận tầm thường là đủ. Cho $\lambda < \frac14$. Khi đổi $f$ thành $-f$, tổng trở thành liên hợp phức của nó, nên ta có thể giả sử $f'' \ge \lambda$. Khi đó $f'$ tăng ngặt. Theo định lý giá trị trung bình, độ dài $L$ của khoảng các giá trị của đạo hàm không vượt quá $R \lambda N$.

Đặt $\delta = \sqrt{\lambda / \pi}$, nên $\delta < \frac12$. Với một số nguyên $k$, các điểm có $|f'(x) - k| < \delta$ tạo thành một khoảng, nếu có điểm nào như vậy. Độ dài của khoảng này không vượt quá $\frac{2\delta}{\lambda}$, vì $f'' \ge \lambda$. Vậy nó chứa nhiều nhất $\frac{2\delta}{\lambda} + 1$ số nguyên, và ở đó ta dùng cận tầm thường. Có nhiều nhất $L + 1 + 2\delta \le L + 2$ số nguyên $k$ xuất hiện.

Các điểm còn lại nằm trong nhiều nhất $L + 2$ khoảng, trên mỗi khoảng đó $k + \delta \le f'(x) \le k + 1 - \delta$ với một $k$ nào đó. Trên mỗi khoảng, @thm:anex-kusmin-landau cho nhiều nhất $\frac{2}{\pi\delta}$. Với $\delta$ đã chọn, cả $\frac{2\delta}{\lambda}$ và $\frac{2}{\pi\delta}$ đều bằng $\frac{2}{\sqrt{\pi\lambda}}$. Vì $1 < \frac{1}{2\sqrt\lambda}$, tổng có giá trị tuyệt đối không vượt quá $(R \lambda N + 2) (\frac{4}{\sqrt{\pi\lambda}} + 1) \le (R\lambda N + 2) \frac{2.8}{\sqrt\lambda}$. Điều này chứng minh cận.
:::

Số hạng thứ nhất đếm các số nguyên $k$ mà $f'$ gặp, khoảng $\lambda N$ số. Mỗi số như vậy cho khoảng $\frac{1}{\sqrt\lambda}$ số hạng gần như cùng hướng.

## Bất đẳng thức van der Corput

Trong bình phương $|S|^2 = \sum_n \sum_m z_n \bar z_m$, mọi hiệu $h = n - m$ tới $N$ đều xuất hiện. Bất đẳng thức van der Corput chỉ dùng các hiệu có $|h| < H$, và ta được chọn $H$.

::: lemma lem:anex-van-der-corput (Bất đẳng thức van der Corput)
Cho $1 \le H \le N$ là các số nguyên. Cho $z_n$ là một số phức với mỗi số nguyên $n$, với $z_n = 0$ ở ngoài một tập gồm $N$ số nguyên liên tiếp. Khi đó
$$ \Big|\sum_n z_n \Big|^2 \le \frac{N + H - 1}{H} \sum_{|h| < H} \Big( 1 - \frac{|h|}{H} \Big) \sum_n z_{n + h} \, \overline{z_n} . $$ {#eq:anex-van-der-corput}
:::

::: proof
Mỗi $z_n$ xuất hiện $H$ lần trong tổng kép $\sum_m \sum_{0 \le r < H} z_{m + r}$. Vậy tổng kép này bằng $H \sum_n z_n$. Tổng bên trong khác 0 với nhiều nhất $N + H - 1$ giá trị của $m$. Theo bất đẳng thức Cauchy-Schwarz
$$ H^2 \Big|\sum_n z_n \Big|^2 \le (N + H - 1) \sum_m \Big|\sum_{0 \le r < H} z_{m + r} \Big|^2 = (N + H - 1) \sum_{0 \le r, s < H} \sum_m z_{m + r} \, \overline{z_{m + s}} . $$
Tổng theo $m$ chỉ phụ thuộc vào $h = r - s$. Nó bằng $\sum_n z_{n + h} \overline{z_n}$. Có $H - |h|$ cặp $(r, s)$ có hiệu $h$. Chia cho $H^2$.
:::

Ta gọi đây là **bất đẳng thức van der Corput**. Với $z_n = e(f(n))$ tại các số nguyên của $[a, b]$, số hạng $h = 0$ không vượt quá $N$, còn $h$ và $-h$ cho các giá trị liên hợp. Vì $N + H - 1 \le 2N$, ta được
$$ \Big|\sum_{n = a}^b e(f(n)) \Big|^2 \le \frac{2N^2}{H} + \frac{4N}{H} \sum_{h = 1}^{H - 1} \Big|\sum_{n = a}^{b - h} e(f(n + h) - f(n)) \Big| . $$ {#eq:anex-difference-step}
Nếu tổng bên trong rỗng, nó bằng 0. Cái lợi nằm ở số hạng thứ hai. Đạo hàm cấp $j$ của $f(x + h) - f(x)$ là $h f^{(j + 1)}(\xi)$ với một $\xi$ nằm giữa $x$ và $x + h$. Nếu $f$ giống một lũy thừa hoặc một lôgarit, số này nhỏ hơn $f^{(j)}$ rất nhiều.

## Các đạo hàm cấp cao

::: theorem thm:anex-kth-derivative (Tiêu chuẩn đạo hàm cấp k)
Cho $k \ge 2$ là một số nguyên và $K = 2^{k - 1}$. Cho $a \le b$ và $N \ge b - a + 1$ là các số nguyên, $\lambda > 0$ và $R \ge 1$. Cho $f$ khả vi $k$ lần trên $[a, b]$, sao cho $\lambda \le f^{(k)}(x) \le R\lambda$ với mọi $x$ trong $[a, b]$, hoặc $\lambda \le -f^{(k)}(x) \le R\lambda$ với mọi $x$. Khi đó
$$ \Big|\sum_{n = a}^b e(f(n)) \Big| \le 6 R^{2/K} N \lambda^{\frac{1}{2K - 2}} + 8 N^{1 - \frac 2K} \lambda^{- \frac{1}{2K - 2}} . $$ {#eq:anex-kth-derivative}
:::

Các hằng số 6 và 8 không phụ thuộc vào $k$. Mục sau cần điều này. Với $k = 3$, các hằng số tốt hơn một chút.

::: theorem thm:anex-third-derivative (Tiêu chuẩn đạo hàm cấp ba)
Cho $k = 3$ trong @thm:anex-kth-derivative, nên $\lambda \le f''' \le R\lambda$ hoặc $\lambda \le -f''' \le R\lambda$ trên $[a, b]$. Khi đó tổng của $e(f(n))$ theo $a \le n \le b$ có giá trị tuyệt đối không vượt quá $5 \sqrt R \, N \lambda^{1/6} + 7 \sqrt N \, \lambda^{-1/6}$.
:::

::: proof
Ta chứng minh cả hai định lý bằng quy nạp theo $k$. Với $k = 2$, ta có $K = 2$, và @thm:anex-second-derivative cho cận với các hằng số $C_1 = 3$ và $C_2 = 6$ thay cho 6 và 8.

Cho $k \ge 3$, nên $K \ge 4$, và giả sử cận đúng cho $k - 1$ với các hằng số $C_1$ và $C_2$. Ta có thể lấy $f^{(k)} \ge \lambda$.

*Bước 1: các trường hợp dễ.* Nếu $\lambda \ge 1$, số hạng thứ nhất ít nhất là $N$. Cho $\lambda < 1$ và đặt $H = \lceil \lambda^{-1/(K - 1)} \rceil$. Nếu $H > N$, thì $\lambda^{-1/(K - 1)} > N$, và số hạng thứ hai ít nhất là $N^{1 - 2/K} N^{1/2} \ge N$. Vậy cho $H \le N$. Lưu ý rằng $\lambda^{-1/(K - 1)} \le H \le 2 \lambda^{-1/(K - 1)}$.

*Bước 2: các hiệu.* Với $1 \le h < H$, hàm $f(x + h) - f(x)$ trên $[a, b - h]$ có đạo hàm cấp $k - 1$ nằm giữa $h\lambda$ và $R h\lambda$. Với $k - 1$, số $K$ được thay bằng $\frac K2$, và $2 \cdot \frac K2 - 2 = K - 2$. Vậy tổng bên trong ở @eq:anex-difference-step không vượt quá $C_1 R^{4/K} N (h\lambda)^c + C_2 N^{1 - 4/K} (h\lambda)^{-c}$ với $c = \frac{1}{K - 2} \le \frac12$.

*Bước 3: tổng theo $h$.* Ta có $\sum_{h < H} h^c \le H^{1 + c}$ và $\sum_{h < H} h^{-c} \le 2 H^{1 - c}$. Vậy @eq:anex-difference-step cho $|S|^2 \le \frac{2N^2}{H} + 4 C_1 R^{4/K} N^2 (H\lambda)^c + 8 C_2 N^{2 - 4/K} (H\lambda)^{-c}$.

*Bước 4: chọn $H$.* Theo Bước 1, số $H\lambda$ nằm giữa $\lambda^{(K - 2)/(K - 1)}$ và hai lần số này. Vậy $(H\lambda)^{-c} \le \lambda^{-1/(K - 1)}$ và $(H\lambda)^c \le \sqrt2 \, \lambda^{1/(K - 1)}$. Ta cũng có $\frac1H \le \lambda^{1/(K - 1)}$. Gộp lại, ta được
$$ |S|^2 \le (2 + 4 \sqrt2 \, C_1) R^{4/K} N^2 \lambda^{\frac{1}{K - 1}} + 8 C_2 N^{2 - \frac 4K} \lambda^{- \frac{1}{K - 1}} . $$
Lấy căn bậc hai và dùng $\sqrt{u + v} \le \sqrt u + \sqrt v$. Đây là cận cho $k$ với các hằng số $\sqrt{2 + 4 \sqrt2 \, C_1}$ và $\sqrt{8 C_2}$.

*Bước 5: các hằng số.* Từ $C_1 = 3$ và $C_2 = 6$, ta được $\sqrt{2 + 12\sqrt2} < 5$ và $\sqrt{48} < 7$. Đây là @thm:anex-third-derivative. Nếu $C_1 \le 6$ và $C_2 \le 8$, thì $2 + 4\sqrt2 \cdot 6 < 36$ và $8 \cdot 8 = 64$, nên các hằng số mới lại không vượt quá 6 và 8. Điều này chứng minh @thm:anex-kth-derivative với mọi $k$.
:::

::: example ex:anex-zeta-block (Một khối của một tổng zeta)
Cho $f(u) = -\frac{t}{2\pi} \log u$ trên $[N + 1, 2N]$. Khi đó $|f^{(k)}(u)| = \frac{(k - 1)! \, t}{2\pi u^k}$, nên ta có thể lấy $R = 2^k$. Tiêu chuẩn cấp hai cho $O(t^{1/2} + N t^{-1/2})$, và tiêu chuẩn cấp ba cho $O(N^{1/2} t^{1/6} + N t^{-1/6})$. Tiêu chuẩn cấp ba tốt hơn khi $N < t^{2/3}$. Các hằng số không tốt: với $t = 10^6$ và $N = 10^4$, tổng có độ lớn 54.0, còn tiêu chuẩn cấp hai cho 2694.
:::

::: pitfall pit:anex-one-sign
Đạo hàm $f^{(k)}$ không được đổi dấu, và độ lớn của nó chỉ được thay đổi trong phạm vi một thừa số $R$. Trên một khoảng dài như $[1, N]$, các đạo hàm của một lôgarit thay đổi theo một thừa số lớn. Vậy trước hết hãy cắt khoảng thành các khối $M < n \le 2M$.
:::

## Quá trình thứ hai

Bước đi từ $f$ tới $f(x + h) - f(x)$ là quá trình thứ nhất của van der Corput. Quá trình thứ hai của ông biến tổng thành một tổng khác, thường ngắn hơn. Theo công thức Poisson (@thm:anzf-poisson), tổng của $e(f(n))$ xấp xỉ tổng theo $\nu$ của các tích phân của $e(f(x) - \nu x)$. Cho $f'' > 0$. Tích phân này nhỏ, trừ khi phương trình $f'(x) = \nu$ có một nghiệm $x_\nu$ trong $[a, b]$. Gần điểm này, tích phân giống như tích phân của một hàm Gauss, và kết quả là
$$ \sum_{a < n \le b} e(f(n)) = e(\tfrac18) \sum_{f'(a) \le \nu \le f'(b)} \frac{e(f(x_\nu) - \nu x_\nu)}{\sqrt{f''(x_\nu)}} + \text{các sai số} . $$ {#eq:anex-process-b}
Ta phát biểu điều này mà không chứng minh và không dùng nó. Các giả thiết và các sai số có trong [@titchmarsh1986, Chương 4]. Có thể dùng luân phiên hai quá trình này (@exr:anex-exponent-pairs).

::: check chk:anex-van-der-corput
1. Cho $f(n) = \frac{n^2}{200}$ và $N = 1000$. @thm:anex-second-derivative cho gì?
2. Trong chứng minh của @thm:anex-kth-derivative, vì sao ta cần cận cho $k - 1$ với mọi $\lambda > 0$, chứ không chỉ với các giá trị nhỏ?
:::
