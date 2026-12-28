---
title: "Các định lý ngược"
source: content/N23-special-functions-asymptotics-approximation/13-jackson-and-bernstein/06-jkbn-inverse.md
source_hash: "3342ab50"
translator: agent
reviewed_by: ""
---

## Các khối

Bây giờ ta biết $E_n^*(f)$ và hỏi về $f$. Ý tưởng là viết $f$ thành một tổng các hiệu của những xấp xỉ tốt nhất. Các bậc $2^k$ là lựa chọn thích hợp. Khi đó một khối có bậc nhiều nhất là $2^k$, và theo bất đẳng thức Bernstein, việc lấy đạo hàm của khối đó chỉ tốn một thừa số $2^k$.

::: lemma lem:jkbn-blocks (Tổng của các khối) {lean="none: Mathlib không có bổ đề như vậy; bổ đề này sẽ có cùng với tệp Lean của tập này"}
Cho $0 < \alpha \le 1$ và $A \ge 0$. Với $k \ge 0$, cho $P_k$ là một đa thức lượng giác bậc nhiều nhất là $2^k$ với $\lVert P_k \rVert \le A \, 2^{-k\alpha}$. Khi đó $g = \sum_{k \ge 0} P_k$ liên tục. Nếu $\alpha < 1$, thì có một $C$ chỉ phụ thuộc vào $\alpha$ sao cho $\omega(g, h) \le C A h^\alpha$ với $0 < h \le 1$. Nếu $\alpha = 1$, thì $\omega_2(g, h) \le 10 A h$ với $h > 0$.
:::

::: proof
Chuỗi hội tụ đều, nên $g$ liên tục. Cho $0 < h \le 1$, và gọi $m \ge 0$ là số nguyên với $2^m \le \frac1h < 2^{m+1}$. Với $k \le m$ ta dùng đạo hàm, và với $k > m$ ta dùng độ lớn.

*Trường hợp $\alpha < 1$.* Theo @thm:jkbn-bernstein, $\lVert P_k' \rVert \le A \, 2^{k(1 - \alpha)}$. Vậy với $|x - y| \le h$
$$ |g(x) - g(y)| \le h \sum_{k=0}^m A \, 2^{k(1-\alpha)} + 2 \sum_{k > m} A \, 2^{-k\alpha} \le \frac{A h \, 2^{(m+1)(1-\alpha)}}{2^{1-\alpha} - 1} + \frac{2 A \, 2^{-(m+1)\alpha}}{1 - 2^{-\alpha}} . $$
Ở đây $2^{m+1} \le \frac2h$ trong số hạng thứ nhất và $2^{-(m+1)} < h$ trong số hạng thứ hai. Vậy cả hai đều không vượt quá một hằng số nhân với $A h^\alpha$.

*Trường hợp $\alpha = 1$.* Sai phân bậc hai của $P_k$ không vượt quá $h^2 \lVert P_k'' \rVert \le h^2 \, 4^k \cdot A \, 2^{-k}$, và cũng không vượt quá $4 A \, 2^{-k}$. Với $2^m \le \frac1h$ và $2^{-m} < 2h$ ta được
$$ \omega_2(g, h) \le A h^2 \sum_{k=0}^m 2^k + 4A \sum_{k > m} 2^{-k} \le 2^{m+1} A h^2 + 4A \, 2^{-m} \le 2Ah + 8Ah . $$
Với $h > 1$ ta có $\omega_2(g, h) \le 4 \lVert g \rVert \le 8A$.
:::

## Hai định lý kết hợp với nhau

::: theorem thm:jkbn-inverse (Bernstein, Zygmund) {lean="none: Mathlib không có định lý ngược nào của lý thuyết xấp xỉ; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $f$ là một hàm liên tục có chu kỳ $2\pi$.

1. Cho $0 < \alpha < 1$. Khi đó $E_n^*(f) = O(n^{-\alpha})$ với $n \to \infty$ khi và chỉ khi $f$ liên tục Hölder với số mũ $\alpha$.
2. Ta có $E_n^*(f) = O(n^{-1})$ với $n \to \infty$ khi và chỉ khi $f$ thuộc lớp Zygmund.
:::

Phần đi từ tốc độ đến hàm là **định lý ngược của lý thuyết xấp xỉ**.

::: proof
*Từ $f$ đến tốc độ, $\alpha < 1$.* Nếu $\omega(f, \delta) \le C \delta^\alpha$, thì $E_n^*(f) \le 2C (\frac{\pi}{2(n+1)})^\alpha$ theo @thm:jkbn-jackson.

*Từ $f$ đến tốc độ, $\alpha = 1$.* Đặt $q = \frac{\pi}{2(n+1)}$, và lấy $f_{hh}$ từ @lem:jkbn-steklov với $h = q$. Đạo hàm cấp một của hàm này liên tục. Vậy @thm:jkbn-favard cho $E_n^*(f_{hh}) \le q \, E_n^*(f_{hh}') \le q^2 \lVert f_{hh}'' \rVert$, và
$$ E_n^*(f) \le \lVert f - f_{hh} \rVert + q^2 \lVert f_{hh}'' \rVert \le \frac32 \, \omega_2 \Big( f, \frac{\pi}{2(n+1)} \Big) . $$ {#eq:jkbn-second-jackson}
Nếu $\omega_2(f, h) \le Ch$, thì vế phải là $O(\frac1n)$.

*Từ tốc độ đến $f$.* Cho $0 < \alpha \le 1$ và $E_n^*(f) \le C n^{-\alpha}$ với mọi $n \ge 1$. Gọi $S_k$ là xấp xỉ tốt nhất của $f$ trong $\mathcal{T}_{2^k}$, và đặt $P_0 = S_0$ và $P_k = S_k - S_{k-1}$ với $k \ge 1$. Khi đó $P_k$ có bậc nhiều nhất là $2^k$, và với $k \ge 1$
$$ \lVert P_k \rVert \le \lVert S_k - f \rVert + \lVert f - S_{k-1} \rVert \le C \, 2^{-k\alpha} + C \, 2^{-(k-1)\alpha} \le 3C \, 2^{-k\alpha} . $$
Ngoài ra $\lVert P_0 \rVert \le \lVert f \rVert + E_1^*(f) \le 2 \lVert f \rVert$. Tổng của các khối là $\lim S_k = f$. Vậy @lem:jkbn-blocks với $A = \max(3C, 2 \lVert f \rVert)$ cho khẳng định.
:::

Với $\alpha = 1$, ta có thể chờ đợi các hàm Lipschitz. Các hàm này có tốc độ $\frac1n$, nhưng không chỉ các hàm này mới có tốc độ đó.

::: example ex:jkbn-not-lipschitz (Tốc độ $\frac1n$ mà không có đạo hàm)
Đặt $f(t) = \sum 2^{-k} \cos 2^k t$ như trong @ex:jkbn-lacunary, và gọi $2^m$ là lũy thừa đầu tiên của 2 với $2^m > n$. Các số hạng với $k < m$ thuộc $\mathcal{T}_n$. Vậy $E_n^*(f) \le \sum_{k \ge m} 2^{-k} = 2^{1-m} < \frac2n$. Nhưng $f$ không khả vi tại điểm nào, nên không phải là hàm Lipschitz. Với $\alpha = 1$, phép tính thứ nhất trong chứng minh của @lem:jkbn-blocks có $m + 1$ số hạng bằng nhau. Phép tính này chỉ cho $\omega(f, h) = O(h \ln \frac1h)$ khi $h \to 0$.
:::

## Các đạo hàm cấp cao hơn

::: corollary cor:jkbn-inverse-smooth (Tốc độ khi có đạo hàm) {lean="none: Mathlib không có định lý ngược nào của lý thuyết xấp xỉ; chứng minh sẽ có cùng với tệp Lean của tập này"}
Cho $f$ là một hàm liên tục có chu kỳ $2\pi$, cho $r \ge 1$ là một số nguyên và $0 < \alpha \le 1$. Khi đó $E_n^*(f) = O(n^{-r-\alpha})$ với $n \to \infty$ khi và chỉ khi $f$ có đạo hàm liên tục $f^{(r)}$, và đạo hàm này liên tục Hölder với số mũ $\alpha$ (với $\alpha < 1$) hoặc thuộc lớp Zygmund (với $\alpha = 1$).
:::

::: proof
*Từ $f$ đến tốc độ.* Nếu $f^{(r)}$ liên tục, thì $r$ bước với @eq:jkbn-favard-step cho $E_n^*(f) \le (\frac{\pi}{2(n+1)})^r E_n^*(f^{(r)})$. Thừa số cuối cùng là $O(n^{-\alpha})$ theo @thm:jkbn-inverse.

*Từ tốc độ đến $f$.* Ta lấy các khối của chứng minh trước. Bây giờ $\lVert P_k \rVert \le A \, 2^{-k(r + \alpha)}$ với một $A$ nào đó. Theo bất đẳng thức Bernstein, $\lVert P_k^{(j)} \rVert \le 2^{kj} \lVert P_k \rVert \le A \, 2^{-k(r - j + \alpha)}$ với $0 \le j \le r$. Vậy các chuỗi $\sum_k P_k^{(j)}$ hội tụ đều với mọi $j \le r$. Theo @thm:uniform-limit-derivative, dùng $r$ lần, $f^{(r)}$ tồn tại và bằng $\sum_k P_k^{(r)}$. Các khối $P_k^{(r)}$ thỏa mãn điều kiện của @lem:jkbn-blocks với $\alpha$.
:::

Vậy đối với các hàm tuần hoàn, tốc độ và độ trơn là cùng một thông tin. Nói riêng, $f$ có đạo hàm mọi cấp khi và chỉ khi $n^s E_n^*(f) \to 0$ với mỗi $s$.

::: pitfall pit:jkbn-constants (Ý nghĩa của các hằng số)
Định lý so sánh các lũy thừa của $n$, và không nói gì về một $n$ riêng lẻ. Hằng số trong $O(n^{-\alpha})$ không phải là hằng số Hölder của $f$. Cận cho hằng số Hölder trong @lem:jkbn-blocks tiến tới vô cùng khi $\alpha \to 1$ và khi $\alpha \to 0$.
:::

::: check chk:jkbn-inverse
1. Đối với một hàm $f$, các số $E_n^*(f)$ có cỡ $n^{-1/2}$. Bạn biết gì về $\omega(f, \delta)$?
2. Các số $E_n^*(f)$ có cỡ $n^{-5/2}$. Hàm $f$ có bao nhiêu đạo hàm liên tục?
3. Chứng minh của @lem:jkbn-blocks hỏng ở chỗ nào khi $\alpha = 1$ nếu ta dùng các sai phân bậc nhất?
:::
