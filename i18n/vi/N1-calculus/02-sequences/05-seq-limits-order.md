---
title: Giới hạn và thứ tự
source: content/N1-calculus/02-sequences/05-seq-limits-order.md
source_hash: "10dd2412"
translator: agent
reviewed_by: ""
---

Giới hạn bảo toàn bất đẳng thức, với một thay đổi: bất đẳng thức ngặt giữa các số hạng trở thành bất đẳng thức không ngặt giữa các giới hạn.

::: proposition prop:limit-preserves-le (Giới hạn bảo toàn bất đẳng thức không ngặt)
Cho $a_n \to a$ và $b_n \to b$, và giả sử $a_n \le b_n$ với mọi $n$ kể từ một chỉ số $K$ nào đó. Khi đó $a \le b$.
:::

::: proof
Giả sử $a > b$ và đặt $\varepsilon = (a - b)/2$. Với mọi $n$ đủ lớn, ta có cả $\lvert a_n - a \rvert < \varepsilon$ lẫn $\lvert b_n - b \rvert < \varepsilon$, do đó
$$ a_n > a - \varepsilon = \frac{a + b}{2} = b + \varepsilon > b_n . $$
Lấy một $n$ như vậy mà cũng thỏa $n \ge K$. Khi đó $a_n > b_n$, trái với giả thiết. Vậy $a \le b$.
:::

::: lean prop:limit-preserves-le
:::

Khi một vế là dãy hằng: nếu $a_n \le c$ với mọi $n$ đủ lớn và $a_n \to a$, thì $a \le c$. Tương tự, $a_n \ge c$ cho $a \ge c$.

::: pitfall pit:seq-strict-not-preserved
Bất đẳng thức ngặt không được bảo toàn. Mọi số hạng của $1/n$ đều dương, nhưng giới hạn bằng 0. Mọi số hạng của $1 - 1/n$ đều nhỏ hơn 1, nhưng giới hạn bằng 1. Từ $a_n < b_n$ với mọi $n$, bạn chỉ có thể kết luận $\lim a_n \le \lim b_n$.
:::

## Định lý kẹp

::: theorem thm:squeeze (Định lý kẹp)
Giả sử $a_n \le b_n \le c_n$ với mọi $n$ kể từ một chỉ số $K$ nào đó, và $a_n \to L$, $c_n \to L$. Khi đó $b_n \to L$.
:::

::: proof
Cho $\varepsilon > 0$. Chọn $N \ge K$ sao cho $L - \varepsilon < a_n$ và $c_n < L + \varepsilon$ với mọi $n \ge N$. Với các $n$ đó,
$$ L - \varepsilon < a_n \le b_n \le c_n < L + \varepsilon , $$
nên $\lvert b_n - L \rvert < \varepsilon$.
:::

::: lean thm:squeeze
:::

Chú ý rằng định lý chứng minh được $(b_n)$ hội tụ. Nếu chỉ dùng @prop:limit-preserves-le, ta sẽ cần điều đó làm giả thiết. @fig:seq-squeeze minh họa định lý với dãy $(\sin n)/n$.

::: figure fig:seq-squeeze {fig=n1-squeeze width=1}
Định lý kẹp cho $b_n = (\sin n)/n$. Vì $-1 \le \sin n \le 1$, mọi điểm đều nằm giữa các điểm của $a_n = -1/n$ và $c_n = 1/n$, được vẽ bằng các đường cong nét đứt. Cả hai dãy bên ngoài đều dần tới 0, và chúng kẹp $b_n$ về 0 cùng với chúng.
:::

::: example ex:seq-squeeze-examples (Kẹp)
1. Với hàm sin quen thuộc ở phổ thông, $\lvert \sin x \rvert \le 1$ với mọi $x$, nên $-1/n \le (\sin n)/n \le 1/n$ và $(\sin n)/n \to 0$. @fig:seq-squeeze vẽ điều này. Chương 16 định nghĩa hàm sin và chứng minh bất đẳng thức này.
2. $0 \le n/(n^2 + 1) \le n/n^2 = 1/n$, nên $n/(n^2 + 1) \to 0$.
3. $\lvert a_n \rvert \to 0$ kéo theo $a_n \to 0$, vì $-\lvert a_n \rvert \le a_n \le \lvert a_n \rvert$. Chiều ngược lại cũng đúng, vì $\bigl\lvert \lvert a_n \rvert - 0 \bigr\rvert = \lvert a_n - 0 \rvert$.
:::

Ví dụ thứ ba có thể mở rộng. Để chứng minh $a_n \to L$, chỉ cần tìm một dãy $e_n \to 0$ sao cho $\lvert a_n - L \rvert \le e_n$ với mọi $n$ đủ lớn. Dãy $e_n$ là một cận sai số, và định lý kẹp biến cận đó thành giới hạn. Phần lớn các chứng minh ở mục sau có dạng này.

::: check chk:seq-limits-order
1. Cho $a_n \to a$ và $0 \le a_n \le 1/2$ với mọi $n$. Bạn nói được gì về $a$?
2. Dùng định lý kẹp để tìm $\lim (n + (-1)^n)/(n + 1)$.
3. Tìm hai dãy thỏa $a_n < b_n$ với mọi $n$ và $\lim a_n = \lim b_n$.
:::
