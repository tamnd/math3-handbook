---
title: Hàm đơn giản
source: content/N6-measure/04-measurable-functions/03-mfn-simple.md
source_hash: "9747b512"
translator: agent
reviewed_by: ""
---

Các hàm bậc thang của @fig:mfn-opening chỉ nhận hữu hạn giá trị. Những hàm như vậy là những viên gạch của tích phân: Chương 5 gán cho mỗi hàm như thế một diện tích, rồi chuyển qua giới hạn.

## Hàm đơn giản và dạng chuẩn của nó

::: definition def:mfn-simple (Hàm đơn giản)
Một **hàm đơn giản** trên một không gian đo được $(X, \mathcal{A})$ là một hàm đo được $\varphi : X \to \mathbb{R}$ chỉ nhận hữu hạn giá trị. Nếu $a_1, \dots, a_k$ là các giá trị phân biệt của nó và $A_i = \{\varphi = a_i\}$ thì
$$ \varphi = \sum_{i=1}^k a_i \mathbf{1}_{A_i} , $$
trong đó các tập $A_i$ đo được, rời nhau và phủ $X$. Tổng này là **dạng chuẩn của hàm đơn giản**.
:::

Cùng một hàm có nhiều dạng khác. Lấy $\varphi = \mathbf{1}_{[0, 2]} + 2 \cdot \mathbf{1}_{[1, 3]}$ trên $\mathbb{R}$. Nó bằng $1$ trên $[0, 1)$, rồi bằng $3$ trên $[1, 2]$, rồi bằng $2$ trên $(2, 3]$, và bằng $0$ ở những chỗ khác. Vậy dạng chuẩn của nó là
$$ \varphi = 0 \cdot \mathbf{1}_{(-\infty, 0) \cup (3, \infty)} + 1 \cdot \mathbf{1}_{[0, 1)} + 2 \cdot \mathbf{1}_{(2, 3]} + 3 \cdot \mathbf{1}_{[1, 2]} . $$
Tổng quát, một tổng $\sum_{j=1}^m c_j \mathbf{1}_{E_j}$ với các $E_j$ đo được là một hàm đơn giản. Nó đo được theo @thm:mfn-operations, và các giá trị của nó nằm trong số $2^m$ tổng $\sum_{j \in J} c_j$ với $J \subseteq \{1, \dots, m\}$. Ngược lại, mỗi hàm đơn giản có dạng chuẩn của nó. Tổng, tích, giá trị lớn nhất và giá trị nhỏ nhất của các hàm đơn giản là hàm đơn giản.

Một hàm đơn giản không nhất thiết là một hàm bậc thang. Hàm chỉ thị $\mathbf{1}_{\mathbb{Q}}$ của các số hữu tỉ là hàm đơn giản, với dạng chuẩn $1 \cdot \mathbf{1}_{\mathbb{Q}} + 0 \cdot \mathbf{1}_{\mathbb{R} \setminus \mathbb{Q}}$, nhưng không hàm bậc thang nào trên một khoảng bằng nó.

## Xấp xỉ bằng hàm bậc thang

Với $y \in [0, \infty]$ và $n \ge 1$, gọi $s_n(y)$ là bội lớn nhất của $2^{-n}$ không vượt quá $y$, bị cắt tại $n$:
$$ s_n(y) = \min\big(n, \ 2^{-n} \lfloor 2^n y \rfloor\big), \qquad s_n(\infty) = n . $$
Với $y = 0.7$ ta được $s_1 = 0.5$, $s_2 = 0.5$ và $s_3 = 0.625$. Với $y = 2.5$ ta được $s_1 = 1$, $s_2 = 2$ và $s_3 = 2.5$, trong đó phép cắt tại $n$ có tác dụng với $n = 1, 2$.

::: theorem thm:mfn-simple-approx (Xấp xỉ bằng hàm đơn giản)
Cho $f : X \to [0, \infty]$ đo được, và cho $\varphi_n = s_n \circ f$. Khi đó mỗi $\varphi_n$ là hàm đơn giản, và
$$ 0 \le \varphi_1 \le \varphi_2 \le \dots \le f , \qquad \varphi_n(x) \to f(x) \text{ với mỗi } x . $$
Trên mỗi tập mà trên đó $f \le M$ với một số thực $M$, sự hội tụ là đều.
:::

::: proof
Hàm $s_n$ nhận các giá trị $k 2^{-n}$ với $0 \le k \le n 2^n$. Nó tăng, nên nó đo được Borel theo @prop:mfn-continuous-borel, và $\varphi_n$ là hàm đơn giản theo @prop:mfn-composition. Viết tường minh,
$$ \varphi_n = \sum_{k=0}^{n 2^n - 1} \frac{k}{2^n} \mathbf{1}_{\{k 2^{-n} \le f < (k + 1) 2^{-n}\}} + n \mathbf{1}_{\{f \ge n\}} . $$

Dãy này tăng. Với một số thực $a$ ta có $2 \lfloor a \rfloor \le \lfloor 2a \rfloor$, vì $2 \lfloor a \rfloor$ là một số nguyên không vượt quá $2a$. Với $a = 2^n y$ điều này cho $2^{-n} \lfloor 2^n y \rfloor \le 2^{-n-1} \lfloor 2^{n+1} y \rfloor$. Ngoài ra $n \le n + 1$, nên $s_n(y) \le s_{n+1}(y)$. Theo cách chọn, $s_n(y) \le y$.

Tại một điểm có $f(x) < n$ phép cắt không có tác dụng, và $0 \le f(x) - \varphi_n(x) < 2^{-n}$. Nếu $f(x) < \infty$, điều này đúng với mọi $n > f(x)$, nên $\varphi_n(x) \to f(x)$. Nếu $f(x) = \infty$ thì $\varphi_n(x) = n \to \infty$. Trên một tập mà trên đó $f \le M$, với mọi $n > M$ sai số nhỏ hơn $2^{-n}$ tại mọi điểm cùng lúc.
:::

@fig:mfn-staircase cho thấy chứng minh hoạt động với một $n$. Miền giá trị được chia thành các lớp, và $\varphi_n$ không đổi trên nghịch ảnh của mỗi lớp.

::: figure fig:mfn-staircase {fig=n6-mfn-staircase width=0.95}
Hàm $f(x) = 1 + \sin(3x)/2 + x/4$ trên $[0, 3]$ với các lớp $[k/4, (k+1)/4)$ có độ cao $2^{-2}$. Dưới trục hoành, tập mà trên đó $\varphi_2 = k/4$ được vẽ với $k = 3, 4, \dots, 8$. Tập $\{\varphi_2 = 5/4\}$ có ba mảnh.
:::

Với một hàm đo được thực $f$, hãy áp dụng định lý cho $f^+$ và $f^-$. Các hiệu $\varphi_n^+ - \varphi_n^-$ là hàm đơn giản, hội tụ tới $f$ tại mỗi điểm, và thỏa $|\varphi_n^+ - \varphi_n^-| \le |f|$. Vậy mọi hàm đo được là giới hạn từng điểm của các hàm đơn giản, và mọi hàm đo được bị chặn là giới hạn đều của chúng.

## Tính các hàm bậc thang

Hàm `Stair` của gói `examples/N6/simple` tính $s_n(y)$. Gói này lấy mẫu một hàm tại các trung điểm của $M$ ô bằng nhau của $[0, 1]$, và kiểm tra hai khẳng định của @thm:mfn-simple-approx tại đó.

::: algorithm alg:mfn-staircase (Các hàm bậc thang của một hàm trên một lưới)
1. cho $f \ge 0$ tại các điểm $x_1, \dots, x_M$, và một bước lớn nhất $N$
2. với $n = 1, \dots, N$
3. | tại mỗi điểm đặt $\varphi_n(x_i) = \min(n, 2^{-n} \lfloor 2^n f(x_i) \rfloor)$
4. | kiểm tra $\varphi_{n-1}(x_i) \le \varphi_n(x_i) \le f(x_i)$, với $\varphi_0 = 0$
5. | tại những điểm có $f(x_i) < n$, kiểm tra $f(x_i) - \varphi_n(x_i) \le 2^{-n}$
:::

Bước 3 là

```go file=examples/N6/simple/simple.go region=stair
if y >= float64(n) {
    return float64(n)
}
step := math.Ldexp(1, -n) // 2^-n
return step * math.Floor(y/step)
```

Các phép thử chạy các kiểm tra cho $\sqrt{x}$, $1/x$, $1 + \sin(20 x)$ và $\lfloor 3x \rfloor$ với $M = 1000$ và $N = 12$. Với $f(x) = 1/x$, chúng còn tìm độ đo của tập mà trên đó $f - \varphi_n > 2^{-n}$. Đây là tập mà trên đó $1/x > n + 2^{-n}$, có độ đo $1/(n + 2^{-n})$. Độ đo này dần tới $0$, nhưng sự hội tụ không đều, vì $f$ không bị chặn.

::: check chk:mfn-simple
1. Viết $\varphi = 3 \cdot \mathbf{1}_{[0, 2]} - \mathbf{1}_{[1, 4]}$ ở dạng chuẩn.
2. Với $f(x) = x$ trên $[0, 3]$, hãy vẽ $\varphi_1$ và $\varphi_2$.
3. Vì sao định lý cần $\varphi_n \le f$, chứ không chỉ $\varphi_n \to f$?
:::
