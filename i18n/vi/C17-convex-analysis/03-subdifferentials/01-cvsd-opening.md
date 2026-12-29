---
title: "Một hàm lồi hữu hạn không có dưới gradient"
source: content/C17-convex-analysis/03-subdifferentials/01-cvsd-opening.md
source_hash: "13b3c1f8"
translator: agent
reviewed_by: ""
---

Ta bắt đầu với ví dụ ở đầu chương. Nó cho thấy một hàm trong $\Gamma_0(\ell^2)$ có thể hữu hạn tại một điểm mà không có dưới gradient tại đó.

## Hàm số và điểm

Cho $f(x) = \sum_{n \ge 1} n x_n^2$ trên $\ell^2$, với giá trị $+\infty$ khi chuỗi phân kỳ, như trong @eq:lcvf-opening. Theo @sec:lcvf-opening, hàm này lồi và nửa liên tục dưới, nên $f \in \Gamma_0(\ell^2)$, và hàm liên hợp của nó là dạng toàn phương bị chặn $f^*(y) = \sum y_n^2 / (4n)$ của @eq:lcvf-opening-conjugate. Cho
$$ x_n = n^{-1.4} , \qquad \lVert x \rVert^2 = \sum_n n^{-2.8} < \infty , \qquad f(x) = \sum_n n \cdot n^{-2.8} = \sum_n n^{-1.8} < \infty . $$ {#eq:cvsd-opening-point}
Một [[subgradient|dưới gradient]] của $f$ tại $x$ là một $y \in \ell^2$ với $f(u) \ge f(x) + \langle u - x, y \rangle$ với mọi $u \in \ell^2$. Ở đây $\langle u, y \rangle = \sum u_n y_n$, theo định lý Riesz-Fréchet.

## Không có dưới gradient

Giả sử $y$ là một dưới gradient tại $x$. Cố định $n$, và thử với $u = x + t e_n$, trong đó $t$ là một số thực. Chỉ có số hạng thứ $n$ của $f$ thay đổi, nên
$$ f(u) - f(x) = n \bigl( (x_n + t)^2 - x_n^2 \bigr) = n (2 t x_n + t^2) \ge t y_n . $$
Chia cho $t > 0$ và cho $t \to 0$, ta được $2 n x_n \ge y_n$. Chia cho $t < 0$ và cho $t \to 0$, ta được $2 n x_n \le y_n$. Vậy $y_n = 2 n x_n = 2 n^{-0.4}$ với mỗi $n$. Nhưng $\sum_n 4 n^{-0.8} = \infty$, nên $y$ này không thuộc $\ell^2$. Do đó $f$ không có dưới gradient tại $x$.

Mỗi vectơ thử $e_n$ chỉ cho biết một tọa độ. Trong $\mathbb{R}^n$, chúng sẽ xác định gradient. Ở đây chúng xác định một dãy, và dãy này quá lớn đối với không gian đối ngẫu.

## Khe Fenchel-Young

Với $x \in \operatorname{dom} f$ và $y \in \ell^2$, cả ba chuỗi dưới đây đều hội tụ, và ta đưa được từng số hạng về bình phương đủ:
$$ f(x) + f^*(y) - \langle x, y \rangle = \sum_{n \ge 1} \Bigl( n x_n^2 + \frac{y_n^2}{4n} - x_n y_n \Bigr) = \sum_{n \ge 1} \frac{(y_n - 2 n x_n)^2}{4n} . $$ {#eq:cvsd-opening-gap}
Theo [[fenchel-young-inequality|bất đẳng thức Fenchel-Young]], vế trái không bao giờ âm. @sec:cvsd-max-formula chứng minh trong trường hợp tổng quát rằng $y$ là một dưới gradient tại $x$ khi và chỉ khi khe này bằng $0$. Ở đây, điều đó lại cho $y_n = 2 n x_n$ với mỗi $n$.

Khe này có thể nhỏ mà không bằng $0$. Cố định $N$, và cắt cụt ứng viên sau $N$ số hạng:
$$ y^{(N)}_n = 2 n x_n \ (n \le N) , \quad y^{(N)}_n = 0 \ (n > N) , \qquad z^{(N)}_n = x_n \ (n \le N) , \quad z^{(N)}_n = 0 \ (n > N) . $$
Khi đó $y^{(N)} \in \ell^2$, và @eq:cvsd-opening-gap cho khe
$$ \varepsilon_N = \sum_{n > N} \frac{(2 n x_n)^2}{4n} = \sum_{n > N} n^{-1.8} \le \int_N^\infty t^{-1.8} \, dt = 1.25 \, N^{-0.8} . $$ {#eq:cvsd-opening-eps}
Vậy $f(u) \ge f(x) + \langle u - x, y^{(N)} \rangle - \varepsilon_N$ với mỗi $u$: vectơ $y^{(N)}$ là một dưới gradient với sai số không vượt quá $\varepsilon_N$. @sec:cvsd-epsilon gọi một vectơ như vậy là một $\varepsilon$-dưới gradient.

Điểm cắt cụt $z^{(N)}$ có một dưới gradient. Khe tại $(z^{(N)}, y)$ là $\sum_n (y_n - 2 n z^{(N)}_n)^2 / (4n)$, và nó bằng $0$ khi và chỉ khi $y = y^{(N)}$. Vậy $y^{(N)}$ là dưới gradient duy nhất của $f$ tại $z^{(N)}$. Hơn nữa,
$$ \lVert z^{(N)} - x \rVert^2 = \sum_{n > N} n^{-2.8} \le \sum_{n > N} n^{-1.8} = \varepsilon_N . $$
Vậy điểm $z^{(N)}$ cách $x$ không quá $\sqrt{\varepsilon_N}$, và dưới gradient của nó chính là $\varepsilon_N$-dưới gradient đã cho. @thm:cvsd-brondsted-rockafellar chứng minh rằng điều này luôn xảy ra trong một không gian Banach.

## Các con số

Hàm `Opening` của gói tính tổng các phần đuôi của $\varepsilon_N$ và của $\lVert z^{(N)} - x \rVert^2$, rồi cộng thêm một ước lượng cho các số hạng sau $n = 2 \cdot 10^6$.

```go file=examples/C17/subdifferential/examples.go region=opening
eps, d2 := 0.0, 0.0
for k := terms; k > n; k-- { // small terms first
    x := math.Pow(float64(k), -1.4)
    eps += float64(k) * x * x // for n > N the term (y_n - 2n x_n)^2/(4n) of the gap is n x_n^2
    d2 += x * x
}
// The terms after n = terms: sum over n > T of n^-s is T^(1-s)/(s-1) - T^-s/2
// up to an error of order T^(-s-1).
t := float64(terms)
eps += math.Pow(t, -0.8)/0.8 - math.Pow(t, -1.8)/2
d2 += math.Pow(t, -1.8)/1.8 - math.Pow(t, -2.8)/2
```

| $N$ | $\varepsilon_N$ | $1.25 N^{-0.8}$ | $\lVert z^{(N)} - x \rVert$ | $\sqrt{\varepsilon_N}$ | $\lVert y^{(N)} \rVert$ |
| --- | --- | --- | --- | --- | --- |
| $1$ | $0.8822$ | $1.2500$ | $0.4970$ | $0.9393$ | $2.0000$ |
| $10$ | $0.1904$ | $0.1981$ | $0.0897$ | $0.4364$ | $3.7763$ |
| $100$ | $0.0313$ | $0.0314$ | $0.0118$ | $0.1768$ | $5.7042$ |
| $1000$ | $0.0050$ | $0.0050$ | $0.0015$ | $0.0705$ | $7.8663$ |

Các điểm $z^{(N)}$ dần tới $x$, và các dưới gradient của chúng có chuẩn dần tới $\infty$, vì $\lVert y^{(N)} \rVert^2 = 4 \sum_{n \le N} n^{-0.8}$.

## Chỗ nào không ổn

Hàm $f$ không liên tục tại $x$. Theo @sec:lcvf-opening, nó không liên tục tại điểm nào của miền hữu hiệu, và miền hữu hiệu của nó không có điểm trong. @thm:cvsd-max-formula cho thấy tính liên tục tại $x$ cho một dưới gradient. Khi không có tính liên tục, ba kết quả vẫn còn đúng. Các điểm có dưới gradient trù mật trong miền hữu hiệu (@cor:cvsd-dense-domain). Các $\varepsilon$-dưới gradient tồn tại tại mọi điểm của miền hữu hiệu (@sec:cvsd-epsilon). Các cặp $(x, y)$ với $y \in \partial f(x)$ cho lại một hàm lồi qua một công thức (@sec:cvsd-cyclic).

::: check chk:cvsd-opening
1. Chứng tỏ rằng vectơ $x$ với $x_n = 1/n$ nằm ngoài $\operatorname{dom} f$.
2. Cho $x_n = n^{-2}$. Hàm $f$ có dưới gradient tại $x$ không? Hãy tìm nó, hoặc chứng tỏ rằng không có dưới gradient nào.
3. Dùng bảng để tìm một $N$ với $\varepsilon_N < 0.05$, và cho biết khoảng cách từ $z^{(N)}$ tới $x$.
:::
