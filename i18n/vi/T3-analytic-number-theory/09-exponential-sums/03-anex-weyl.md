---
title: "Phương pháp Weyl"
source: content/T3-analytic-number-theory/09-exponential-sums/03-anex-weyl.md
source_hash: "41a3928f"
translator: agent
reviewed_by: ""
---

Từ $n$ tới $n + 1$, pha $n^2\alpha$ thay đổi một lượng $(2n + 1)\alpha$, và với $\alpha$ vô tỉ, lượng này đến gần mọi giá trị modulo 1. Ý tưởng của Weyl là xét $|S|^2$ thay cho $S$. Trong bình phương này có các tích của hai số hạng, và pha của mỗi tích là một hiệu.

## Bình phương của một tổng

Cho $S = \sum_{n \le N} e(n^2\alpha)$. Trong $|S|^2 = S \bar S$, viết $n + h$ cho biến của $S$ và $n$ cho biến của $\bar S$. Pha của một tích là $(n + h)^2 \alpha - n^2 \alpha = 2hn\alpha + h^2\alpha$. Với $h$ cố định, pha này tuyến tính theo $n$, và tổng theo $n$ là tổng của một cấp số nhân. @fig:anex-differencing cho thấy các cặp này.

::: figure fig:anex-differencing {fig=t3-anex-differencing width=0.6}
Các cặp $(n, n + h)$ trong một hình vuông với $N = 9$. Mỗi đường chéo ứng với một giá trị của $h$, và trên đó pha tuyến tính theo $n$. Các chấm của đường chéo $h = 3$ có màu đen.
:::

Bước này là **phép lấy hiệu Weyl**: bình phương của tổng là một tổng theo $h$ của các tổng có pha $f(n + h) - f(n)$. Nếu $f$ là một đa thức bậc $k$, thì hiệu này có bậc $k - 1$. Sau $k - 1$ bước, pha là tuyến tính.

::: lemma lem:anex-differencing (Lấy hiệu nhiều lần)
Cho $k \ge 1$, $K = 2^{k - 1}$ và $N \ge 1$. Cho $f$ là một đa thức thực có bậc không vượt quá $k$, và cho $\alpha$ là hệ số của $x^k$ trong đa thức này. Cho $I$ là một khoảng chứa nhiều nhất $N$ số nguyên. Với mọi số nguyên $h_1, \dots, h_{k - 1}$ thỏa mãn $|h_i| < N$, có các khoảng $I(h)$, có thể rỗng, mỗi khoảng là một phần của $I$, sao cho
$$ \Big|\sum_{n \in I} e(f(n)) \Big|^K \le (2N)^{K - k} \sum_{|h_1| < N} \dots \sum_{|h_{k - 1}| < N} \Big|\sum_{n \in I(h)} e(k! \, h_1 \cdots h_{k - 1} \, n\alpha) \Big| . $$ {#eq:anex-differencing}
:::

::: proof
Ta quy nạp theo $k$. Với $k = 1$, đa thức là $\alpha x + \beta$, và $e(\beta)$ có giá trị tuyệt đối 1. Cả hai vế đều bằng $|\sum_{n \in I} e(n\alpha) |$.

Cho $k \ge 2$. Với $|h| < N$, gọi $I_h$ là khoảng gồm các $n \in I$ sao cho $n + h \in I$, và đặt $S_h = \sum_{n \in I_h} e(f(n + h) - f(n))$. Khi đó $|S|^2 = \sum_{|h| < N} S_h$. Có nhiều nhất $2N$ giá trị của $h$. Bất đẳng thức giữa trung bình và trung bình lũy thừa, với số mũ $\frac K2 \ge 1$, cho
$$ |S|^K \le \Big( \sum_{|h| < N} |S_h| \Big)^{K/2} \le (2N)^{K/2 - 1} \sum_{|h| < N} |S_h|^{K/2} . $$
Đa thức $f(x + h) - f(x)$ có bậc không vượt quá $k - 1$, và hệ số của $x^{k - 1}$ trong nó là $kh\alpha$. Điều này cũng đúng với $h = 0$, khi đa thức bằng 0. Áp dụng bổ đề với $k - 1$ cho mỗi $S_h$. Pha trở thành $(k - 1)! \, h_2 \cdots h_{k - 1} \cdot kh \, n\alpha$, sai khác một hằng số. Lũy thừa của $2N$ có số mũ $\frac K2 - 1 + \frac K2 - (k - 1) = K - k$.
:::

## Bất đẳng thức Weyl

::: theorem thm:anex-weyl (Weyl)
Cho $k \ge 2$ và $N \ge 1$ là các số nguyên. Cho $f(x) = \alpha x^k + \alpha_1 x^{k - 1} + \dots + \alpha_k$ với các hệ số thực, và giả sử $|\alpha - \frac aq| \le \frac{1}{q^2}$ với các số nguyên $a$ và $q \ge 1$ sao cho $\gcd(a, q) = 1$. Khi đó với mỗi $\varepsilon > 0$
$$ \sum_{n \le N} e(f(n)) = O_{k, \varepsilon}\Big( N^{1 + \varepsilon} \Big( \frac1q + \frac1N + \frac{q}{N^k} \Big)^{2^{1 - k}} \Big) . $$ {#eq:anex-weyl}
Hằng số không phụ thuộc vào các hệ số, cũng không phụ thuộc vào $q$.
:::

::: proof
Đặt $K = 2^{k - 1}$. Nếu $q > N^k$, biểu thức trong ngoặc lớn hơn 1, và cận tầm thường là đủ. Vậy cho $q \le N^k$.

*Bước 1: các tổng tuyến tính.* Theo @lem:anex-differencing và @lem:anex-geometric, $|S|^K$ không vượt quá $(2N)^{K - k}$ nhân với tổng của $\min(N, \frac12 \lVert k! \, h_1 \cdots h_{k - 1} \alpha \rVert^{-1})$ theo các $h_i$.

*Bước 2: đưa về một biến.* Nếu tích của các $h_i$ bằng 0, thì ít nhất một trong chúng bằng 0. Có nhiều nhất $(k - 1) (2N)^{k - 2}$ cách chọn như vậy, và mỗi cách cho $N$. Trong các số hạng khác, đặt $m = k! \, |h_1 \cdots h_{k - 1}|$, nên $1 \le m \le k! \, N^{k - 1}$. Mỗi $m$ cho trước đến từ nhiều nhất $2^{k - 1} \tau(m)^{k - 1}$ cách chọn, vì mỗi $|h_i|$ là một ước của $m$. Số này là $O_{k, \varepsilon}(N^\varepsilon)$ theo *cận cho số ước* $\tau(m) = O_\varepsilon(m^\varepsilon)$, đúng với mỗi $\varepsilon > 0$. (Chứng minh: $\tau(m) m^{-\varepsilon}$ là tích của các số $\frac{j + 1}{p^{j\varepsilon}}$ theo các lũy thừa nguyên tố $p^j$ trong $m$. Nếu $p^\varepsilon \ge 2$, mỗi số như vậy không vượt quá $\frac{j + 1}{2^j} \le 1$. Với mỗi số nguyên tố trong hữu hạn số nguyên tố còn lại, nó bị chặn.) Do đó $|S|^K = O_{k, \varepsilon}(N^{K - k + \varepsilon} (N^{k - 1} + \sum_m \min(N, \frac{1}{2 \lVert m\alpha \rVert})))$, với tổng lấy theo $m \le k! \, N^{k - 1}$.

*Bước 3: tổng của các giá trị nhỏ nhất.* Theo @lem:anex-sum-minima (a), tổng theo $m$ không vượt quá $(k! \, N^{k - 1} q^{-1} + 1) (3N + q \log 8q)$. Biểu thức này là $O_{k, \varepsilon}(N^\varepsilon (N^k q^{-1} + N^{k - 1} + N + q))$, vì $\log 8q = O_{k, \varepsilon}(N^\varepsilon)$ với $q \le N^k$ và $N \ge 2$. (Với $N = 1$, định lý không nói gì.) Vì $k \ge 2$, số hạng $N$ không vượt quá $N^{k - 1}$. Gộp lại, ta được
$$ |S|^K = O_{k, \varepsilon}\Big( N^{K + 2\varepsilon} \Big( \frac1q + \frac1N + \frac{q}{N^k} \Big) \Big) . $$
Lấy căn bậc $K$. Số mũ của $N$ trở thành $1 + \frac{2\varepsilon}{K} \le 1 + \varepsilon$.
:::

Đây là **bất đẳng thức Weyl cho tổng mũ**. Chỉ hệ số đầu tiên phải thỏa mãn một điều kiện, vì phép lấy hiệu loại bỏ các hệ số khác.

Nếu $q$ nằm giữa $N$ và $N^{k - 1}$, biểu thức trong ngoặc không vượt quá $\frac3N$, và tổng là $O(N^{1 - 2^{1 - k} + \varepsilon})$. Với $k = 2$, đó là $N^{1/2 + \varepsilon}$, tức là độ lớn thông thường.

::: example ex:anex-golden-squares (Chuyến đi thứ hai)
Các phân số hội tụ của $\alpha = \frac{\sqrt 5 - 1}{2}$ là $\frac{F_{j - 1}}{F_j}$ với các số Fibonacci $F_j$. Với mỗi $N \ge 1$, có một số Fibonacci $q$ thỏa mãn $N \le q < 2N$. Với $q$ này và $k = 2$, biểu thức trong ngoặc ở @eq:anex-weyl nhỏ hơn $\frac4N$. Vậy $\sum_{n \le N} e(n^2\alpha) = O_\varepsilon(N^{1/2 + \varepsilon})$ với mọi $N$.
:::

::: pitfall pit:anex-weyl-small
Với $q$ nhỏ, cận này yếu, và tổng thực sự lớn. Với $\alpha = \frac13$, ta đã tìm được $|S| \approx 0.577 N$. Một số vô tỉ $\alpha$ cực kỳ gần các phân số có mẫu số nhỏ có những tổng lớn gần như vậy, với một số giá trị của $N$.
:::

@fig:anex-weyl cho thấy $|S|$ với $k = 2$ và $N = 60$ như một hàm của $\alpha$. Các đỉnh nằm ở các phân số có mẫu số nhỏ. Tại $\frac aq$, tổng có khoảng $\frac Nq$ khối bằng nhau, mỗi khối dài $q$. Với một số nguyên tố lẻ $q$, mỗi khối là một tổng Gauss bậc hai có độ lớn $\sqrt q$, nên chiều cao vào khoảng $\frac{N}{\sqrt q}$.

::: figure fig:anex-weyl {fig=t3-anex-weyl width=0.9}
Độ lớn của $\sum_{n \le 60} e(n^2\alpha)$ với $0 \le \alpha \le 1$. Đường nét đứt là $\sqrt{60} = 7.75$. Các đỉnh cao nhất nằm tại $0$, $\frac14$, $\frac13$, $\frac23$, $\frac34$ và $1$. Tại $\frac12$, các số hạng là $(-1)^n$, và tổng bằng 0.
:::

## Các tổng dài hơn của lũy thừa

Với $k$ lớn, phương pháp Vinogradov tốt hơn. Nó dùng số nghiệm $J_{s, k}(N)$ của $k$ phương trình $x_1^i + \dots + x_s^i = x_{s + 1}^i + \dots + x_{2s}^i$ với $1 \le i \le k$ và mọi $x_j \le N$. Như trong @prop:anex-mean-square, đây là trung bình của $|\sum_{n \le N} e(\alpha_1 n + \dots + \alpha_k n^k)|^{2s}$ theo mọi hệ số. Bourgain, Demeter và Guth đã chứng minh [@bourgaindemeterguth2016] rằng với $s \ge 1$ và $k \ge 2$, ta có $J_{s, k}(N) = O_{s, k, \varepsilon}(N^{s + \varepsilon} + N^{2s - k(k + 1)/2 + \varepsilon})$. Ta phát biểu điều này mà không chứng minh. Trong các kết quả như @thm:anex-weyl, nó thay $2^{1 - k}$ bằng khoảng $\frac{1}{k(k - 1)}$, và điều này tốt hơn với $k \ge 6$.

::: check chk:anex-weyl
1. @thm:anex-weyl cho gì với $k = 2$, $\alpha = \sqrt 2$ và $N = 985$, nếu ta lấy $q = 985$ và bỏ qua $\varepsilon$ cùng hằng số?
2. Với những $q$ nào thì cận của @thm:anex-weyl là tầm thường?
:::
