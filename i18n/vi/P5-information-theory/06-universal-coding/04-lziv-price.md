---
title: "Không mã nào trả ít hơn"
source: content/P5-information-theory/06-universal-coding/04-lziv-price.md
source_hash: "80a9c159"
translator: agent
reviewed_by: ""
---

Ước lượng của @sec:lziv-kt trả không quá $\frac12 \log n + 1$ bit cho một đồng xu chưa biết. Một phân phối khéo hơn có thể làm tốt hơn không, chẳng hạn với $\frac14 \log n$ bit? Với một đồng xu thì có thể: nếu phân phối $q$ chính là $p_{0.3}$, thì nó không phải trả gì cho $\theta = 0.3$. Nhưng khi đó nó trả nhiều hơn hẳn cho các đồng xu khác. Ta chứng minh rằng mỗi phân phối phải trả khoảng $\frac12 \log n$ bit tại một đồng xu nào đó, và ngay cả khi lấy trung bình trên tất cả các đồng xu.

## Phân phối tốt nhất khi lấy trung bình

Cho $\theta$ có phân phối đều trên $[0, 1]$, và ta tìm phân phối $q$ có độ dư thừa trung bình $\int_0^1 D(p_\theta \,\Vert\, q) \, d\theta$ nhỏ nhất. Ứng viên là trung bình của các phân phối $p_\theta$. Theo @eq:lziv-uniform-mixture, đây là phân phối $q^*$ của @prop:lziv-two-part.

::: lemma lem:lziv-mixture (Hỗn hợp là tốt nhất) {lean="none: chưa có trong Mathlib"}
Cho $q$ là một phân phối trên $\{0, 1\}^n$. Khi đó
$$ \int_0^1 D(p_\theta \,\Vert\, q) \, d\theta = \int_0^1 D(p_\theta \,\Vert\, q^*) \, d\theta + D(q^* \,\Vert\, q) . $$ {#eq:lziv-compensation}
:::

::: proof
Nếu $q(x^n) = 0$ với một từ nào đó, thì $D(p_\theta \,\Vert\, q) = \infty$ với $0 < \theta < 1$, và $D(q^* \,\Vert\, q) = \infty$. Bây giờ giả sử $q > 0$. Với mỗi $\theta$,
$$ D(p_\theta \,\Vert\, q) - D(p_\theta \,\Vert\, q^*) = \sum_{x^n} p_\theta(x^n) \log \frac{q^*(x^n)}{q(x^n)} . $$
Đây là một tổng hữu hạn các đa thức theo $\theta$. Tích phân của $p_\theta(x^n)$ theo $\theta$ là $q^*(x^n)$, nên tích phân của vế phải là $D(q^* \,\Vert\, q)$.
:::

Vì một độ phân kỳ ít nhất bằng 0 (@thm:mutu-nonnegative), không phân phối nào có độ dư thừa trung bình nhỏ hơn $q^*$. Vậy ta chỉ cần độ dư thừa của $q^*$, và ta tính được số này. Gọi $K$ là số các số 1 trong $n$ lần tung đồng xu $\theta$. Khi đó $p_\theta(x^n) \binom nk = \mathbb{P}(K = k)$ với mỗi từ có $k$ số 1, nên
$$ D(p_\theta \,\Vert\, q^*) = \mathbb{E} \log \Big( (n + 1) \binom nK p_\theta(X^n) \Big) = \log (n + 1) - H(K) . $$ {#eq:lziv-mixture-redundancy}
Công thức này có ý nghĩa rõ ràng. Phân phối $q^*$ trả $\log (n + 1)$ bit cho số đếm, còn một bộ mã hóa biết $\theta$ sẽ trả entropy $H(K)$ cho số đếm này. Số đếm $K$ thường cách trung bình của nó không quá vài lần $\sqrt n$, nên ta chờ đợi $H(K)$ gần với $\log \sqrt n$.

::: lemma lem:lziv-binomial-entropy (Entropy của số đếm) {lean="none: chưa có trong Mathlib"}
Cho $K$ có phân phối nhị thức với $n \ge 1$ lần tung và xác suất $\theta$ trong $[0, 1]$. Khi đó $H(K) \le \frac12 \log n + 1.9$.
:::

::: proof
Ta so sánh phân phối của $K$ với các trọng số có hình quả chuông. Với $k = 0, \ldots, n$, đặt
$$ w(k) = e^{-2 (k - n \theta)^2 / n} , \qquad W = \sum_{k = 0}^n w(k) . $$
Các số $w(k)/W$ lập thành một phân phối. Bất đẳng thức Gibbs (@lem:entr-gibbs) cho
$$ H(K) \le \mathbb{E} \log \frac W{w(K)} = \log W + \frac{2 \log e}n \, \mathbb{E} (K - n \theta)^2 . $$
Theo @thm:binomial-mean-variance, kỳ vọng cuối cùng là $n \theta (1 - \theta) \le \frac n4$. Vậy số hạng thứ hai không vượt quá $\frac12 \log e$.

Còn phải chặn $W$. Hàm $w(t) = e^{-2 (t - n \theta)^2/n}$ tăng cho tới $t = n \theta$ và giảm sau đó. Với một số nguyên $k$ ở bên phải đỉnh, $w(k)$ không vượt quá tích phân của $w$ trên $[k - 1, k]$, nếu khoảng này cũng nằm ở bên phải đỉnh. Ở bên trái, điều tương tự đúng với $[k, k + 1]$. Còn lại một hoặc hai số nguyên ở ngay cạnh đỉnh. Nếu đỉnh nằm giữa $j$ và $j + 1$, thì tích phân trên $[j, j + 1]$ ít nhất bằng số nhỏ hơn trong hai số $w(j)$ và $w(j + 1)$, còn số lớn hơn không vượt quá 1. Vậy
$$ W \le 1 + \int_{-\infty}^\infty e^{-2 (t - n \theta)^2/n} \, dt = 1 + \sqrt{\frac{\pi n}2} , $$
theo @thm:normal-density-integrates với phương sai $\frac n4$. Vì $1 \le \sqrt n$, ta được $\log W \le \frac12 \log n + \log \big( 1 + \sqrt{\pi/2} \big)$. Tổng của các hằng số là $\log 2.2533 + \frac12 \log e = 1.172 + 0.721 < 1.9$.
:::

@fig:lziv-binomial cho thấy số đếm với hai giá trị của $n$ và entropy $H(K)$. Với $\theta = \frac12$ và $n$ lớn, cận của bổ đề cao hơn giá trị đúng khoảng 0.85 bit.

::: figure fig:lziv-binomial {fig=p5-lziv-binomial panels=2 width=1.0}
Bên trái: các xác suất của các số đếm với $\theta = 0.3$, cho $n = 25$ (các vòng tròn) và $n = 100$ (các điểm), được vẽ theo $k - 0.3 n$. Số lần tung gấp bốn làm ngọn đồi rộng gấp đôi và thấp đi một nửa, và như vậy entropy tăng thêm một bit. Bên phải: hai chi phí của số đếm. Đường cong phía trên là $\log(n + 1)$, đường cong phía dưới là $H(K)$ với $\theta = \frac12$. Khoảng cách giữa hai đường là độ dư thừa của $q^*$ đối với $\theta = \frac12$.
:::

::: theorem thm:lziv-minimax-lower (Cái giá của một đồng xu chưa biết) {lean="none: chưa có trong Mathlib"}
Cho $n \ge 1$, và cho $q$ là một phân phối tùy ý trên $\{0, 1\}^n$. Khi đó
$$ \int_0^1 D(p_\theta \,\Vert\, q) \, d\theta \ge \frac12 \log n - 1.9 . $$ {#eq:lziv-lower}
Vậy có một đồng xu $\theta$ với $D(p_\theta \,\Vert\, q) \ge \frac12 \log n - 1.9$. Mặt khác, với ước lượng Krichevsky-Trofimov ta có $D(p_\theta \,\Vert\, q) \le \frac12 \log n + 1$ với mọi $\theta$.
:::

::: proof
Theo @lem:lziv-mixture, tích phân này ít nhất bằng $\int_0^1 D(p_\theta \,\Vert\, q^*) \, d\theta$. Theo @eq:lziv-mixture-redundancy và @lem:lziv-binomial-entropy, hàm dưới dấu tích phân này ít nhất bằng $\log(n + 1) - \frac12 \log n - 1.9 \ge \frac12 \log n - 1.9$. Nếu mọi đồng xu đều có độ dư thừa nhỏ hơn cận này, thì tích phân sẽ nhỏ hơn cận. Cận trên là @thm:lziv-kt cùng với @eq:lziv-red-reg.
:::

Điều tương tự đúng với các mã. Với một mã giải mã được duy nhất có các độ dài $\ell(x^n)$, tồn tại một phân phối $q$ với $\log \frac1{q(x^n)} \le \ell(x^n)$, như ta đã thấy trong @sec:lziv-redundancy. Vậy với một đồng xu nào đó, độ dài trung bình ít nhất bằng $n h(\theta) + \frac12 \log n - 1.9$.

::: example ex:lziv-price (Một nghìn lần tung)
Đặt $n = 1000$. Định lý cho cận dưới $4.98 - 1.9 = 3.08$ bit. Một phép tính chính xác của @eq:lziv-mixture-redundancy cho biết nhiều hơn. Độ dư thừa trung bình của $q^*$ là 4.38 bit, nên với mỗi phân phối trên các văn bản gồm 1000 bit có một đồng xu với độ dư thừa ít nhất bằng 4.38. Ước lượng Krichevsky-Trofimov không bao giờ trả nhiều hơn 5.81 bit. Ước lượng này trả đúng số đó tại $\theta = 0$, nơi văn bản chắc chắn gồm toàn số 0. Vậy giá trị nhỏ nhất có thể của độ dư thừa trong trường hợp xấu nhất nằm giữa 4.38 và 5.81 bit.

Đây là các bit thêm cho cả văn bản. Tính trên mỗi chữ cái, cái giá của một đồng xu chưa biết là khoảng 0.005 bit.
:::

::: pitfall pit:lziv-price (Cận này dành cho đồng xu xấu nhất)
Định lý không nói rằng mỗi đồng xu đều tốn $\frac12 \log n$ bit. Phân phối $p_{0.3}$ không phải trả gì tại $\theta = 0.3$. Một phân phối cũng có thể ưu tiên một số hữu hạn đồng xu và trả một số bit cố định tại mỗi đồng xu này. Điều không thể xảy ra là một cái giá nhỏ tại mọi đồng xu.
:::

## Nhiều số chưa biết hơn

Một đồng xu có một số chưa biết. Một nguồn gồm các chữ cái độc lập từ một bảng chữ cái có $m$ chữ cái thì có $m - 1$ số chưa biết, vì các xác suất có tổng bằng 1. Ước lượng cộng $\frac12$ vào số đếm của mỗi chữ cái có độ hối tiếc không vượt quá $\frac{m - 1}2 \log n$ cộng với một hằng số chỉ phụ thuộc vào $m$. @exr:lziv-letters chứng minh một cận có dạng này bằng các kết quả của @sec:lziv-kt. Theo chiều ngược lại, không phân phối nào có số hạng đầu tiên nhỏ hơn. Ta phát biểu điều này mà không chứng minh: với mỗi $m$ cố định, giá trị nhỏ nhất có thể của độ dư thừa trong trường hợp xấu nhất là $\frac{m - 1}2 \log n$ cộng với một số bị chặn [@xiebarron2000].

Một xích bậc $k$ gồm các bit có $2^k$ số chưa biết, mỗi ngữ cảnh một số, và cái giá của xích này trong @eq:lziv-contexts là khoảng $2^k \cdot \frac12 \log n$. Rissanen đã chứng minh một cận dưới cho các lớp tổng quát phụ thuộc trơn vào $r$ số chưa biết, dưới những điều kiện mà ta không liệt kê. Với mỗi $\varepsilon > 0$, cái giá của mọi mã ít nhất bằng $\frac{r - \varepsilon}2 \log n$, trừ một tập giá trị có thể tích dần tới 0 khi $n$ tăng [@rissanen1984]. Các xích bậc $k$ là một lớp như vậy, với $r = 2^k$.

Vậy một lớp phong phú thì đắt. Lớp tất cả các nguồn dừng chứa các xích thuộc mọi bậc. Theo cận dưới này, mà ta chưa chứng minh, không cái giá $c \log n$ nào với một số $c$ cố định có thể đúng cho cả lớp. Với từng nguồn riêng lẻ, ta vẫn có thể đạt tới tốc độ entropy. Hai mục tiếp theo làm điều này bằng một phương pháp chung cho mọi nguồn.

::: check chk:lziv-price
1. Tính $D(p_\theta \,\Vert\, q^*)$ với $n = 1$. Với những đồng xu nào thì số này lớn nhất?
2. Vì sao trung bình theo $\theta$ là đủ để tìm ra một đồng xu xấu?
3. Một phân phối $q$ dành một nửa trọng số cho $p_{0.3}$ và một nửa cho ước lượng Krichevsky-Trofimov. Phân phối này trả nhiều nhất bao nhiêu bit tại $\theta = 0.3$, và nhiều nhất bao nhiêu bit tại các đồng xu khác?
:::
