---
title: Tích phân và tiêu chuẩn Riemann
source: content/N1-calculus/10-riemann-integral/03-ri-definition.md
source_hash: "a39d0f23"
translator: agent
reviewed_by: ""
---

Theo @lem:ri-lower-upper, mỗi tổng trên là một cận trên của tập mọi tổng dưới. Tập này khác rỗng, nên theo tính đầy đủ, nó có cận trên đúng, và cận trên đúng này không vượt quá mỗi tổng trên. Tương tự, tập mọi tổng trên có cận dưới đúng.

::: definition def:ri-lower-upper-integral (Tích phân dưới và tích phân trên)
Cho $f$ bị chặn trên $[a, b]$. **Tích phân dưới** và **tích phân trên** của $f$ trên $[a, b]$ là
$$ \begin{gathered} L(f) = \sup \{ L(f, P) : P \text{ là một phân hoạch của } [a, b] \} , \\ U(f) = \inf \{ U(f, P) : P \text{ là một phân hoạch của } [a, b] \} . \end{gathered} $$
:::

::: lean def:ri-lower-upper-integral
:::

::: proposition prop:ri-lower-le-upper (Tích phân dưới không vượt quá tích phân trên)
Với mỗi hàm bị chặn $f$ trên $[a, b]$ và mỗi phân hoạch $P$,
$$ L(f, P) \le L(f) \le U(f) \le U(f, P) . $$
:::

::: proof
Hai bất đẳng thức ở ngoài đúng theo định nghĩa của cận trên đúng và cận dưới đúng. Cố định một phân hoạch $Q$. Theo @lem:ri-lower-upper, $U(f, Q)$ là một cận trên của mọi tổng dưới, nên $L(f) \le U(f, Q)$, vì $L(f)$ là cận trên nhỏ nhất. Điều này đúng với mọi $Q$, nên $L(f)$ là một cận dưới của mọi tổng trên, và $L(f) \le U(f)$, vì $U(f)$ là cận dưới lớn nhất.
:::

::: lean prop:ri-lower-le-upper
:::

Diện tích mà ta muốn tìm nằm giữa mọi tổng dưới và mọi tổng trên, nên nó nằm trong $[L(f), U(f)]$. Nếu khoảng này chỉ gồm một điểm, thì điểm đó là ứng viên duy nhất.

::: definition def:riemann-integrable (Khả tích Riemann)
Một hàm bị chặn $f$ trên $[a, b]$ là **khả tích Riemann** trên $[a, b]$ khi $L(f) = U(f)$. Ta cũng nói $f$ khả tích.
:::

::: lean def:riemann-integrable
:::

::: definition def:riemann-integral (Tích phân Riemann)
Nếu $f$ khả tích trên $[a, b]$, giá trị chung $L(f) = U(f)$ là **tích phân Riemann** của $f$ trên $[a, b]$, hay tích phân của $f$ từ $a$ đến $b$. Ta viết nó là
$$ \int_a^b f \qquad\text{hoặc}\qquad \int_a^b f(x) \, dx . $$
:::

::: lean def:riemann-integral
:::

Trong cách viết thứ hai, $x$ là một biến câm, giống như chỉ số của một tổng: $\int_a^b f(x)\,dx$, $\int_a^b f(t)\,dt$ và $\int_a^b f(u)\,du$ là cùng một số. Ký hiệu $dx$ chỉ ra biến, và dấu $\int$ là một chữ S kéo dài, chữ đầu của “sum” (tổng). Leibniz chọn cả hai ký hiệu này vào năm 1675, để gợi nhớ một tổng của các số hạng $f(x) \cdot \Delta x$.

Chỉ hàm bị chặn mới có tổng dưới và tổng trên, nên chỉ hàm bị chặn mới khả tích Riemann. @sec:ri-not-integrable sẽ trở lại điểm này.

::: example ex:ri-constant (Một hàm hằng)
Cho $f(x) = c$ trên $[a, b]$. Với mỗi phân hoạch, $m_k = M_k = c$, nên $L(f, P) = U(f, P) = c \sum \Delta x_k = c(b - a)$. Do đó $L(f) = U(f) = c(b - a)$, và
$$ \int_a^b c \, dx = c(b - a) . $$
Đây là diện tích của một hình chữ nhật, đúng như sự kiện 1 của @sec:ri-area đòi hỏi.
:::

::: example ex:ri-x-squared (Tích phân của $x^2$ trên $[0, 1]$)
Gọi $P_n$ là phân hoạch chia $[0, 1]$ thành $n$ đoạn con bằng nhau. Theo @ex:ri-squares, $L(f, P_n) = L_n$ và $U(f, P_n) = U_n$, với $U_n - L_n = \tfrac1n$. Theo @prop:ri-lower-le-upper,
$$ L_n \le L(f) \le U(f) \le U_n , $$
nên $0 \le U(f) - L(f) \le \tfrac1n$ với mọi $n$. Theo @cor:reals-one-over-n, $U(f) = L(f)$, và $x^2$ khả tích trên $[0, 1]$. Tích phân nằm trong $[L_n, U_n]$ với mọi $n$, và $\tfrac13$ cũng vậy, nên theo lập luận ở @sec:ri-area, tích phân bằng $\tfrac13$:
$$ \int_0^1 x^2 \, dx = \frac13 . $$
:::

Ví dụ này không hề tính $L(f)$ hay $U(f)$ như một cận trên đúng hay cận dưới đúng trên mọi phân hoạch. Nó dùng một dãy phân hoạch có độ chênh $U - L$ dần tới 0. Định lý tiếp theo chỉ ra rằng điều này luôn đủ.

::: theorem thm:riemann-criterion (Tiêu chuẩn Riemann)
Một hàm bị chặn $f$ trên $[a, b]$ khả tích khi và chỉ khi với mỗi $\varepsilon > 0$ có một phân hoạch $P$ của $[a, b]$ thỏa mãn
$$ U(f, P) - L(f, P) < \varepsilon . $$
:::

::: proof
Giả sử $f$ khả tích, với tích phân $I = L(f) = U(f)$, và cho $\varepsilon > 0$. Vì $I - \varepsilon/2$ nhỏ hơn cận trên đúng $L(f)$, nó không phải là một cận trên của các tổng dưới (@prop:reals-sup-approx), nên có một phân hoạch $P_1$ với $L(f, P_1) > I - \varepsilon/2$. Tương tự, có một phân hoạch $P_2$ với $U(f, P_2) < I + \varepsilon/2$. Đặt $P = P_1 \cup P_2$. Theo @lem:ri-refinement,
$$ I - \frac{\varepsilon}{2} < L(f, P_1) \le L(f, P) \le U(f, P) \le U(f, P_2) < I + \frac{\varepsilon}{2} , $$
nên $U(f, P) - L(f, P) < \varepsilon$.

Ngược lại, giả sử với mỗi $\varepsilon > 0$ có một phân hoạch $P$ như vậy. Theo @prop:ri-lower-le-upper,
$$ 0 \le U(f) - L(f) \le U(f, P) - L(f, P) < \varepsilon . $$
Vậy số $U(f) - L(f) \ge 0$ nhỏ hơn mọi số dương, nên nó bằng 0. Do đó $f$ khả tích.
:::

::: lean thm:riemann-criterion
:::

Tiêu chuẩn này thay hai số khó tính, $L(f)$ và $U(f)$, bằng một phân hoạch. Để chứng minh $f$ khả tích, ta tìm một phân hoạch có độ chênh nhỏ. @fig:ri-riemann-criterion vẽ các độ chênh của $x^2$: các dải nhạt có tổng diện tích $U - L$, và chúng mỏng dần khi $n$ tăng.

::: figure fig:ri-riemann-criterion {fig=n1-riemann-criterion width=1}
Hàm $x^2$ trên $[0, 1]$ với $n = 4$, 8 và 16 đoạn con bằng nhau. Các hình chữ nhật đậm tạo thành tổng dưới, và các dải nhạt nằm giữa hình chữ nhật dưới và hình chữ nhật trên tạo thành độ chênh $U - L$. Các dải xếp chồng lên nhau thành một cột rộng $\tfrac1n$ và cao 1, nên độ chênh bằng $\tfrac1n$.
:::

Chứng minh của tiêu chuẩn còn cho ta nhiều hơn: nếu $U(f, P) - L(f, P) < \varepsilon$, thì cả $L(f, P)$ và $U(f, P)$ đều cách tích phân không quá $\varepsilon$, vì cả ba số đều nằm trong $[L(f, P), U(f, P)]$. Với một dãy phân hoạch, điều này trở thành một phương pháp tính.

::: corollary cor:ri-sequence-of-partitions (Tích phân là giới hạn của các tổng)
Cho $f$ bị chặn trên $[a, b]$, và cho $(P_n)$ là một dãy phân hoạch với $U(f, P_n) - L(f, P_n) \to 0$. Khi đó $f$ khả tích, và
$$ \int_a^b f = \lim_{n \to \infty} L(f, P_n) = \lim_{n \to \infty} U(f, P_n) . $$
:::

::: proof
Với $\varepsilon > 0$, có một $P_n$ có độ chênh nhỏ hơn $\varepsilon$, nên $f$ khả tích theo @thm:riemann-criterion. Gọi $I$ là tích phân. Khi đó $L(f, P_n) \le I \le U(f, P_n)$, nên $0 \le I - L(f, P_n) \le U(f, P_n) - L(f, P_n) \to 0$, và $L(f, P_n) \to I$ theo @thm:squeeze. Với các tổng trên, lập luận tương tự.
:::

::: lean cor:ri-sequence-of-partitions
:::

Chương trình Go dưới đây tính hai tổng của một hàm tăng với $n$ đoạn con bằng nhau, bằng số học hữu tỉ chính xác với `math/big`. Với một hàm tăng, cận dưới đúng trên một đoạn con là giá trị tại đầu mút trái và cận trên đúng là giá trị tại đầu mút phải, nên không cần tìm cận trên đúng nào cả.

```go file=examples/N1/riemann/riemann.go region=sums
h := new(big.Rat).Sub(b, a)
h.Quo(h, big.NewRat(int64(n), 1)) // the width of each piece
lower, upper = new(big.Rat), new(big.Rat)
for k := 1; k <= n; k++ {
    lower.Add(lower, f(point(a, b, n, k-1))) // m_k = f(x_{k-1})
    upper.Add(upper, f(point(a, b, n, k)))   // M_k = f(x_k)
}
lower.Mul(lower, h)
upper.Mul(upper, h)
return lower, upper
```

Với $x^2$ trên $[0, 1]$, chương trình cho đúng các phân số của @ex:ri-squares. Với $n = 10$, $L = \tfrac{57}{200} = 0.285$ và $U = \tfrac{77}{200} = 0.385$. Với $n = 1000$, $L = 0.3328335$ và $U = 0.3338335$. Độ chênh bằng $\tfrac1n$ với mọi $n$, và các bài kiểm thử kiểm tra điều này với $n \le 60$. Độ chênh giảm chậm: muốn thêm ba chữ số đúng, ta phải dùng số đoạn con nhiều gấp một nghìn lần. Chương 13 tìm những phương pháp nhanh hơn.

::: check chk:ri-definition
1. Vì sao một hàm không bị chặn trên $[a, b]$ không khả tích Riemann theo @def:riemann-integrable?
2. Giả sử $U(f, P) - L(f, P) < 0.01$ và $L(f, P) = 2.37$. Bạn nói được gì về $\int_a^b f$?
3. Dùng @cor:ri-sequence-of-partitions với các đoạn con bằng nhau để tìm $\int_0^1 x \, dx$. Dùng công thức $1 + 2 + \dots + m = m(m + 1)/2$.
:::
