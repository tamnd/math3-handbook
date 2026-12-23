---
title: Quỹ đạo
source: content/N10-dynamical-systems/01-orbits/02-orb-orbits.md
source_hash: "48131393"
translator: agent
reviewed_by: ""
---

Quỹ đạo của một điểm là danh sách các trạng thái của nó, mỗi bước một trạng thái. Mục này đặt tên cho các quỹ đạo và các tập mà quỹ đạo không rời khỏi, và nó chuyển các tập giới hạn $\omega$ của N4 sang các ánh xạ. Mục kết thúc bằng một chương trình tìm chu trình ở cuối một quỹ đạo.

## Quỹ đạo thuận và quỹ đạo ngược

::: definition def:orb-forward-orbit (Quỹ đạo)
Cho $f \colon X \to X$ là một ánh xạ và $x \in X$. **Quỹ đạo thuận** của $x$ là tập $O^+(x) = \{ f^n(x) : n \ge 0 \}$. Nếu $f$ là một phép đồng phôi, **quỹ đạo ngược** của $x$ là $O^-(x) = \{ f^{-n}(x) : n \ge 0 \}$, và quỹ đạo của $x$ là $O(x) = O^+(x) \cup O^-(x)$.
:::

Ta cũng gọi dãy $x_n = f^n(x)$ là quỹ đạo của $x$ dưới $f$, và ta vẽ nó như một chuỗi thời gian, tức là các điểm $(n, x_n)$, như trong @fig:orb-opening. Tập thì quên thứ tự, còn dãy thì giữ nó. Khi $f$ không đơn ánh, một điểm có thể có nhiều nghịch ảnh, hoặc không có nghịch ảnh nào, và không có quỹ đạo ngược. Khi đó hai quỹ đạo thuận có thể nhập vào nhau: với ánh xạ lều, $T(\frac14) = T(\frac34) = \frac12$.

Các quỹ đạo của một phép đồng phôi hành xử giống các quỹ đạo của một dòng (@def:exu-orbit). Nếu hai quỹ đạo gặp nhau thì chúng bằng nhau, vì $f^m(x) = f^n(y)$ cho $y = f^{m - n}(x)$. Vậy các quỹ đạo cắt $X$ thành các mảnh rời nhau.

::: example ex:orb-squaring
Cho $f(x) = x^2$ trên $\mathbb{R}$. Khi đó $f^n(x) = x^{2^n}$. Với $|x| < 1$ quỹ đạo dần tới $0$, với $|x| > 1$ nó dần tới $\infty$, điểm $1$ là điểm bất động, và $-1$ đi tới $1$ sau một bước. Quỹ đạo của $x \in (0, 1)$ giảm, và số chữ số đúng của $0$ tăng gấp đôi sau mỗi bước: $0.5, 0.25, 0.0625, 0.0039, 1.5 \cdot 10^{-5}$.
:::

## Tập bất biến

Một tập $A \subseteq X$ là *bất biến thuận* dưới $f$ nếu $f(A) \subseteq A$, và nó là *bất biến* nếu $f(A) = A$. Đây là các từ của N4 cho dòng (@def:exu-invariant), với các ánh xạ thời gian $n$ thay cho các ánh xạ thời gian $t$. Một quỹ đạo thuận là bất biến thuận, và một quỹ đạo của một phép đồng phôi là bất biến. Với ánh xạ logistic và $0 < \mu \le 4$, khoảng $[0, 1]$ là bất biến thuận, vì $\mu x (1 - x) \le \mu/4 \le 1$ trên đó. Với $\mu = 4$ nó là bất biến, vì $f_4(\frac12) = 1$ và ảnh của $[0, 1]$ là liên thông.

Bao đóng của một tập bất biến là bất biến khi $X$ compact: theo tính liên tục $f(\overline{A}) \subseteq \overline{f(A)} = \overline{A}$, và $f(\overline{A})$ là một tập compact chứa $f(A) = A$, nên nó chứa $\overline{A}$.

## Tập giới hạn

Tập giới hạn $\omega$ của một điểm, từ @def:pbt-omega-limit của N4, có một phiên bản cho ánh xạ.

::: definition def:orb-omega-limit (Tập giới hạn của một ánh xạ)
Cho $f \colon X \to X$ liên tục và $x \in X$. Tập giới hạn $\omega$, ký hiệu $\omega(x)$, là tập các điểm $q \in X$ sao cho có các số nguyên $n_k \to \infty$ với $f^{n_k}(x) \to q$.
:::

Với một phép đồng phôi, tập giới hạn $\alpha$, ký hiệu $\alpha(x)$, là tập giới hạn $\omega$ của $x$ đối với $f^{-1}$. Một điểm $q$ nằm trong $\omega(x)$ khi quỹ đạo của $x$ quay lại gần $q$ lặp đi lặp lại, tại những thời điểm muộn tùy ý. Trong @fig:orb-opening, $\omega(0.2)$ là điểm bất động với $\mu = 2.8$ và là hai điểm của chu trình $2$ điểm với $\mu = 3.3$. Với ánh xạ bình phương của @ex:orb-squaring, $\omega(x) = \{ 0 \}$ với $|x| < 1$ và $\omega(x)$ là tập rỗng với $|x| > 1$.

::: remark
Các chứng minh của @thm:pbt-limit-set chuyển được sang ánh xạ, với thời gian nguyên. Chúng cho
$$ \omega(x) = \bigcap_{N \ge 0} \overline{ \{ f^n(x) : n \ge N \} } , $$ {#eq:orb-omega-intersection}
nên $\omega(x)$ là tập đóng. Nếu quỹ đạo thuận của $x$ nằm trong một tập compact $K$, thì $\omega(x)$ là một tập con compact khác rỗng của $K$, nó bất biến, và khoảng cách từ $f^n(x)$ tới $\omega(x)$ dần tới $0$. Về tính bất biến: nếu $f^{n_k}(x) \to q$ thì $f^{n_k + 1}(x) \to f(q)$, và một dãy con của $f^{n_k - 1}(x)$ hội tụ tới một điểm $r$ với $f(r) = q$. Có một tính chất bị mất: $\omega(x)$ không nhất thiết liên thông. Dòng của N4 di chuyển liên tục từ một điểm của tập giới hạn tới điểm tiếp theo, còn một ánh xạ thì nhảy, như chu trình $2$ điểm với $\mu = 3.3$ cho thấy.
:::

## Tìm chu trình ở cuối một quỹ đạo

Một điểm có quỹ đạo thuận hữu hạn sẽ, sau một số bước, rơi vào một chu trình: có một $\mu \ge 0$ nhỏ nhất và một $\lambda \ge 1$ nhỏ nhất với $f^{\mu + \lambda}(x) = f^\mu(x)$. Số $\mu$ là tiền chu kỳ và $\lambda$ là chu kỳ. Ánh xạ nhân đôi và ánh xạ lều biến các số hữu tỉ của $[0, 1]$ có mẫu số $q$ thành các số hữu tỉ có mẫu số chia hết $q$. Có hữu hạn số như vậy, nên mọi điểm hữu tỉ có một quỹ đạo hữu hạn. Để tìm $\mu$ và $\lambda$, ta có thể lưu quỹ đạo và tìm lần lặp lại đầu tiên. Phương pháp Floyd không cần bộ nhớ. Một con trỏ chậm đi mỗi lần một bước và một con trỏ nhanh đi hai bước, cho tới khi chúng gặp nhau bên trong chu trình.

::: algorithm alg:orb-orbit (Chu trình của một quỹ đạo, bằng phương pháp Floyd)
1. đầu vào: một ánh xạ $f$ trên một tập mà các điểm so sánh được chính xác, một điểm $x_0$ và một cận $M$
2. $s \leftarrow f(x_0)$, $r \leftarrow f(f(x_0))$, $k \leftarrow 1$
3. trong khi $s \ne r$: nếu $k > M$, dừng với một lỗi; ngược lại $s \leftarrow f(s)$, $r \leftarrow f(f(r))$, $k \leftarrow k + 1$
4. $s \leftarrow x_0$, $\mu \leftarrow 0$; trong khi $s \ne r$: $s \leftarrow f(s)$, $r \leftarrow f(r)$, $\mu \leftarrow \mu + 1$
5. $\lambda \leftarrow 1$, $r \leftarrow f(s)$; trong khi $r \ne s$: $r \leftarrow f(r)$, $\lambda \leftarrow \lambda + 1$
6. trả về $\mu$ và $\lambda$
:::

Sau bước 3 ta có $f^k(x_0) = f^{2k}(x_0)$, nên $k \ge \mu$ và $\lambda$ chia hết $k$. Ở bước 4 con trỏ $r$ bắt đầu tại $f^k(x_0)$, và sau $\mu$ bước nó ở tại $f^{k + \mu}(x_0) = f^\mu(x_0)$, vì $\lambda$ chia hết $k$. Vậy hai con trỏ gặp nhau lần đầu tại $f^\mu(x_0)$. Bước 5 đếm chu trình. Hàm `Floyd` của gói Go `iterate` làm theo thuật toán, cho mọi ánh xạ trên một kiểu mà các giá trị so sánh được chính xác.

```go file=examples/N10/iterate/iterate.go region=floyd
slow, fast := f(x0), f(f(x0))
for k := 1; slow != fast; k++ {
    if k > maxSteps {
        return 0, 0, ErrNoCycle
    }
    slow, fast = f(slow), f(f(fast))
}
// Now f^k(x0) = f^{2k}(x0), so lambda divides k. Restart one pointer
// at x0 and move both by one step: they meet at f^mu(x0).
slow = x0
for slow != fast {
    slow, fast = f(slow), f(fast)
    mu++
}
lambda = 1
for fast = f(slow); slow != fast; fast = f(fast) {
    lambda++
}
return mu, lambda, nil
```

Các kiểm thử của gói chạy `Floyd` trên ánh xạ nhân đôi với mọi số hữu tỉ $p/q$ với $q \le 200$, ở dạng tối giản. Viết $q = 2^e q'$ với $q'$ lẻ. Tiền chu kỳ là $e$, và chu kỳ là cấp của $2$ modulo $q'$, tức là $\lambda \ge 1$ nhỏ nhất với $2^\lambda \equiv 1 \pmod{q'}$. Ví dụ, $\frac{1}{12}$ có tiền chu kỳ $2$ và chu kỳ $2$: quỹ đạo của nó là $\frac1{12}, \frac16, \frac13, \frac23, \frac13, \ldots$. Với ánh xạ lều, các kiểm thử tìm được tiền chu kỳ $1$ và chu kỳ $3$ cho $\frac17$, có quỹ đạo là $\frac17, \frac27, \frac47, \frac67, \frac27, \ldots$.

::: check chk:orb-orbits
1. Tìm quỹ đạo của $\frac15$ dưới $D$ và dưới $T$. Tiền chu kỳ và chu kỳ trong mỗi trường hợp là bao nhiêu?
2. Tìm $\omega(x)$ với mọi $x \in \mathbb{R}$ dưới $f(x) = x/2$ và dưới $f(x) = -x$.
3. $[0, \frac12]$ có bất biến thuận dưới ánh xạ lều không? $\{ 0, \frac23 \}$ có bất biến không?
:::
