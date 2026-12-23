---
title: Khoảng chứa nghiệm
source: content/C1-numerical-analysis/02-nonlinear-equations/01-nle-brackets.md
source_hash: "a8003bee"
translator: agent
reviewed_by: ""
---

Lấy $f(x) = x^3 - 2x - 5$ trên $[2, 3]$. Các giá trị $f(2) = -1$ và $f(3) = 16$ cho ta biết rằng nghiệm gần 2 hơn nhiều so với 3. [[bisection-method|Phương pháp chia đôi]] bỏ qua điều này và lấy trung điểm $2.5$. Mục này dùng các giá trị để chọn điểm kế tiếp, và giữ một khoảng chứa nghiệm, tức là một khoảng mà $f$ đổi dấu trên đó, ở mọi bước.

## Nhắc lại phương pháp chia đôi

Phương pháp chia đôi chia đôi khoảng chứa nghiệm ở mỗi bước, nên theo @prop:bisection-rate, trung điểm sau $n$ lần chia đôi cách một nghiệm không quá $(b - a)/2^{n + 1}$. Trong số học dấu phẩy động, nó đến được nghiệm với sai số cỡ $\eta/\mu$, trong đó $\eta$ chặn sai số của $f$ tính được và $\mu$ chặn dưới $\lvert f' \rvert$ (@prop:num-bisection-rounding). Hàm Go `Bisect` dừng khi trung điểm bằng một đầu mút. Trên $[2, 3]$, nó cần 52 trung điểm và dừng cách $p$ một đơn vị ở vị trí cuối; xem dòng đầu tiên của kết quả in ra dưới đây.

## Phương pháp dây cung

::: definition def:nle-regula-falsi (Phương pháp dây cung)
Cho $f$ liên tục trên $[a, b]$ với $f(a) f(b) < 0$. **Phương pháp dây cung** lấy không điểm của dây cung đi qua $(a, f(a))$ và $(b, f(b))$,
$$ x = b - f(b) \frac{b - a}{f(b) - f(a)} = \frac{a f(b) - b f(a)}{f(b) - f(a)} , $$ {#eq:nle-chord}
và thay bằng $x$ đầu mút mà tại đó $f$ có cùng dấu với $f(x)$. Phương pháp dừng khi $f(x) = 0$ hoặc khi một phép thử như dưới đây được thỏa mãn.
:::

::: lean def:nle-regula-falsi
:::

Điểm mới nằm trong $(a, b)$, nên khoảng chứa nghiệm vẫn là một khoảng chứa nghiệm. Trong Go:

```go file=examples/C1/roots/bracket.go region=regula-falsi
x := b - fb*(b-a)/(fb-fa) // the zero of the chord
fx := f(x)
```

Trên $x^3 - 2x - 5$, dây cung đầu tiên từ $[2, 3]$ cho $x_1 = 2.0588235294117645$, và dây cung thứ hai cho $x_2 = 2.0812636598450229$. Cả hai đều nằm bên trái $p$, và đầu mút phải $3$ không bao giờ bị thay. @fig:nle-regula-falsi cho thấy các dây cung.

::: figure fig:nle-regula-falsi {fig=c1-nle-regula-falsi width=0.85}
Phương pháp dây cung trên $x^3 - 2x - 5$ từ $[2, 3]$. Hàm lồi, nên mọi dây cung đều bắt đầu tại $(3, 16)$ và mọi điểm đều nằm bên trái nghiệm. Dây cung nét đứt của phương pháp Illinois bắt đầu tại $(3, 8)$ và cắt trục tại $2.0979$, bên phải nghiệm.
:::

Đầu mút cố định làm cho phương pháp dây cung hội tụ tuyến tính, như mệnh đề sau chỉ ra.

::: proposition prop:nle-regula-falsi-linear (Phương pháp dây cung hội tụ tuyến tính) {lean="none: chứng minh cần định lý giá trị trung bình ở mỗi bước và một giới hạn của các tỉ số sai số, và nó dài"}
Cho $f$ khả vi liên tục hai lần trên $[a, b]$ với $f'' > 0$ và $f(a) < 0 < f(b)$. Khi đó $f$ có đúng một nghiệm $p$ trong $(a, b)$. Phương pháp dây cung từ $[a, b]$ giữ đầu mút $b$, các điểm của nó tăng đến $p$, và các sai số $e_n = x_n - p$ của chúng thỏa mãn
$$ \frac{e_{n + 1}}{e_n} \to 1 - \frac{f'(p) (b - p)}{f(b)} \in (0, 1) . $$ {#eq:nle-falsi-rate}
:::

::: proof
Theo @thm:intermediate-value, $f$ có một nghiệm $p$. Với $x > p$, viết $p = \lambda a + (1 - \lambda) x$ với $\lambda \in (0, 1)$. Tính lồi cho $0 \le \lambda f(a) + (1 - \lambda) f(x)$, nên $f(x) > 0$. Tương tự, $f < 0$ trên $[a, p)$, và $p$ là nghiệm duy nhất.

Cho $f(x_n) < 0$. Dây cung từ $(x_n, f(x_n))$ đến $(b, f(b))$ nằm trên đồ thị trên $(x_n, b)$, nên tại không điểm $x_{n + 1}$ của nó ta có $f(x_{n + 1}) < 0$. Bằng quy nạp, mọi điểm đều nằm trong $(a, p)$, đầu mút $b$ được giữ, và $x_{n + 1} > x_n$. Dãy tăng này có một giới hạn $L \le p$. Cho $n \to \infty$ trong @eq:nle-chord, ta được $f(L)(b - L) = 0$, nên $L = p$.

Theo định lý giá trị trung bình, $f(x_n) = f'(\xi_n) e_n$ với $\xi_n$ nằm giữa $x_n$ và $p$. Trừ $p$ khỏi @eq:nle-chord với $a = x_n$, ta được
$$ e_{n + 1} = e_n \Bigl( 1 - \frac{f'(\xi_n)(b - x_n)}{f(b) - f(x_n)} \Bigr) , $$
và biểu thức trong ngoặc tiến đến giới hạn trong @eq:nle-falsi-rate. Tính lồi ngặt cho $f(b) = f(b) - f(p) > f'(p)(b - p) > 0$, nên giới hạn nằm trong $(0, 1)$.
:::

Với $x^3 - 2x - 5$, ta có $f'(p) = 11.1614$ và $b - p = 0.9054$, nên tốc độ là $1 - 10.106/16 = 0.3684$. Con số này tốt hơn $\tfrac12$ của phương pháp chia đôi, và phương pháp dây cung cần 33 điểm thay vì 52. Nhưng khoảng chứa nghiệm $[x_n, 3]$ không bao giờ ngắn hơn $0.905$.

Một phản ví dụ: phương pháp dây cung không phải lúc nào cũng nhanh hơn phương pháp chia đôi. Với $x^{10} - 1$ trên $[0, 1.3]$, tốc độ @eq:nle-falsi-rate là $1 - 10 \cdot 0.3/12.79 = 0.765$, và $x_{41}$ vẫn cách nghiệm $1.8 \cdot 10^{-4}$.

## Phương pháp Illinois

Cách chữa là ngăn đầu mút cố định kéo mọi dây cung về phía nó. Phương pháp Illinois chia đôi giá trị $f(b)$ được lưu khi đầu mút $b$ được giữ lần thứ hai liên tiếp, và xử lý đầu mút $a$ theo cùng cách:

```go file=examples/C1/roots/bracket.go region=illinois
if (fx < 0) == (fa < 0) {
    a, fa = x, fx // b is kept
    if illinois && side == 1 {
        fb /= 2 // b was kept twice: halve its value
    }
    side = 1
} else {
    b, fb = x, fx // a is kept
    if illinois && side == -1 {
        fa /= 2
    }
    side = -1
}
```

Trong @fig:nle-regula-falsi, giá trị đã chia đôi $8$ đẩy điểm thứ ba vượt qua nghiệm, nên cuối cùng đầu mút kia cũng di chuyển. Phương pháp giữ một khoảng chứa nghiệm, và M. Dowell và P. Jarratt đã chứng minh rằng bậc của nó là $3^{1/3} \approx 1.442$ [@dowell1971]. Ví dụ Go chạy ba phương pháp và in ra số điểm, điểm cuối cùng, tốc độ của phương pháp dây cung và các sai số của phương pháp Illinois:

```text
bisection    52 2.094551481542327
regula falsi 33 2.0945514815423261 rate 0.3684
Illinois     8 2.0945514815423265
 -3.6e-02 -1.3e-02 3.3e-03 -2.5e-05 -4.6e-08 4.6e-08 -8.9e-16 0.0e+00
```

## Phép thử dừng

Một phương pháp có thể dừng theo một trong ba phép thử, và mỗi phép thử đều có thể đánh lừa.

1. Phép thử bước $\lvert x_{n + 1} - x_n \rvert \le \tau$. Với một phương pháp tuyến tính có tốc độ $C$, sai số vào khoảng $C/(1 - C)$ lần bước, và con số này lớn khi $C$ gần 1.
2. Phép thử phần dư $\lvert f(x_n) \rvert \le \tau$. Nó phụ thuộc vào tỉ lệ của $f$: sai số vào khoảng $\lvert f(x_n) \rvert / \lvert f'(p) \rvert$, và con số này lớn khi $f$ thoải.
3. Phép thử khoảng chứa nghiệm $b - a \le \tau$. Nó an toàn, vì nghiệm nằm trong khoảng chứa nghiệm, nhưng phương pháp dây cung không bao giờ vượt qua được nó.

Một chương trình tốt dùng khoảng chứa nghiệm khi có, một dung sai tương đối như $\tau = 4u \lvert x \rvert + t$, và một cận cho số bước.

::: pitfall pit:nle-residual
Phần dư nhỏ không có nghĩa là sai số nhỏ. Với $f(x) = (x - 1)^{10}$, mọi $x$ với $\lvert x - 1 \rvert < 0.063$ đều có $\lvert f(x) \rvert < 10^{-12}$.
:::

::: check chk:nle-brackets
1. Thực hiện một bước của phương pháp dây cung cho $x^2 - 2$ từ $[1, 2]$.
2. Vì sao phương pháp dây cung giữ một đầu mút cố định với một hàm lồi tăng?
3. Một phương pháp giữ khoảng chứa nghiệm luôn dùng được phép thử dừng nào trong ba phép thử, và vì sao phép thử đó an toàn?
:::
