---
title: Kỳ vọng của một biến ngẫu nhiên có mật độ
source: content/P1-probability/04-expectation/02-exp-densities.md
source_hash: "472182fe"
translator: agent
reviewed_by: ""
---

Cứ 10 phút có một chuyến xe buýt, và bạn đến trạm vào một thời điểm ngẫu nhiên. Thời gian chờ $W$ của bạn có phân phối đều trên $[0, 10]$, với mật độ $f_W = \frac{1}{10}$ trên $[0, 10]$ và bằng 0 ở ngoài. Câu trả lời “trung bình 5 phút” là tự nhiên, nhưng công thức của @sec:exp-discrete không áp dụng được: mỗi trị riêng lẻ có xác suất 0. Chia $[0, 10]$ thành $n$ đoạn độ dài $h = 10/n$, và làm tròn $W$ xuống đầu mút trái của đoạn chứa nó. Thời gian đã làm tròn $W_n$ là rời rạc, với các giá trị $kh$ và các xác suất $h/10$, nên
$$ \mathbb{E}[W_n] = \sum_{k=0}^{n-1} k h \cdot \frac{h}{10} \approx \int_0^{10} x \cdot \frac{1}{10} \, dx = 5 . $$
Tổng này là một tổng Riemann (N1, Chương 10), và khi $n \to \infty$ nó dần tới tích phân. Các trọng số $p(x)$ trở thành $f(x) \, dx$, và tổng trở thành tích phân.

## Định nghĩa

::: definition def:expectation-density (Kỳ vọng của một biến ngẫu nhiên có mật độ)
Cho $X$ là một biến ngẫu nhiên có mật độ $f_X$ (@def:density). Nếu
$$ \int_{-\infty}^{\infty} |x| \, f_X(x) \, dx < \infty , $$
thì $X$ có kỳ vọng, và đó là số
$$ \mathbb{E}[X] = \int_{-\infty}^{\infty} x \, f_X(x) \, dx . $$
Nếu tích phân của $|x| \, f_X(x)$ bằng vô hạn thì $X$ không có kỳ vọng.
:::

::: lean def:expectation-density
:::

Các tích phân ở đây là tích phân Riemann suy rộng (N1, Chương 12). Điều kiện trên $|x| \, f_X(x)$ đóng vai trò của sự hội tụ tuyệt đối. Nó nói rằng cả $\int_0^\infty x f_X(x) \, dx$ và $\int_{-\infty}^0 |x| f_X(x) \, dx$ đều hữu hạn. Khi đó $\int_{-a}^{b} x f_X(x) \, dx$ có cùng một giới hạn khi $a$ và $b$ dần tới $\infty$ theo bất kỳ cách nào, và giới hạn đó là $\mathbb{E}[X]$. Với $X \ge 0$, ta lại viết $\mathbb{E}[X] = \infty$ khi tích phân phân kỳ.

@fig:exp-density biểu diễn giá trị trung bình của một mật độ như một điểm cân bằng, giống như với các cột của @fig:exp-balance. Hãy hình dung mật độ là một tấm kim loại có độ dày $f_X(x)$ tại $x$. Tấm kim loại cân bằng trên một điểm tựa đặt tại $\mathbb{E}[X]$.

::: figure fig:exp-density {fig=p1-expectation-density width=1}
Giá trị trung bình của một mật độ như một điểm cân bằng. (a) Mật độ $2x$ trên $[0, 1]$ cân bằng tại $\frac23$, không phải tại điểm giữa $\frac12$. (b) Mật độ mũ $e^{-x}$ cân bằng tại 1, trong khi trung vị của nó là $\ln 2 \approx 0.69$.
:::

## Ví dụ

::: example ex:exp-density-examples (Kỳ vọng tính từ mật độ)
1. Phân phối đều trên $[a, b]$: $\mathbb{E}[X] = \int_a^b \frac{x}{b - a} \, dx = \frac{b^2 - a^2}{2(b - a)} = \frac{a + b}{2}$, tức là trung điểm.
2. Mật độ $2x$ trên $[0, 1]$: $\mathbb{E}[X] = \int_0^1 2x^2 \, dx = \frac23$. Các giá trị lớn có khả năng xảy ra cao hơn, nên giá trị trung bình nằm bên phải điểm giữa.
3. Phân phối mũ với cường độ $\lambda > 0$, có mật độ $\lambda e^{-\lambda x}$ khi $x \ge 0$. Tích phân từng phần cho
$$ \int_0^b x \lambda e^{-\lambda x} \, dx = \Big[ -x e^{-\lambda x} \Big]_0^b + \int_0^b e^{-\lambda x} \, dx = -b e^{-\lambda b} + \frac{1 - e^{-\lambda b}}{\lambda} . $$
Khi $b \to \infty$, $b e^{-\lambda b} \to 0$, nên $\mathbb{E}[X] = \frac{1}{\lambda}$. Một bóng đèn hỏng với cường độ 1 lần trên 1000 giờ thì trung bình sáng được 1000 giờ.
:::

## Phân phối Cauchy không có giá trị trung bình

Phân phối Cauchy chuẩn tắc có mật độ
$$ f(x) = \frac{1}{\pi (1 + x^2)} , \qquad x \in \mathbb{R} . $$
Đây là một mật độ, vì $\int_{-\infty}^{\infty} f = \frac{1}{\pi} \big[ \arctan x \big]_{-\infty}^{\infty} = 1$. Mật độ này đối xứng qua 0, nên 0 trông như giá trị trung bình của nó. Nhưng không phải vậy.

::: example ex:exp-cauchy (Phân phối Cauchy không có kỳ vọng)
Với $b > 0$,
$$ \int_0^b \frac{x}{\pi (1 + x^2)} \, dx = \frac{1}{2\pi} \ln(1 + b^2) \to \infty \quad (b \to \infty) . $$
Vậy $\int |x| f(x) \, dx = \infty$, và một biến ngẫu nhiên có phân phối Cauchy không có kỳ vọng. Mật độ giảm như $\frac{1}{\pi x^2}$, nên $x f(x)$ giảm như $\frac{1}{\pi x}$, và tích phân của $\frac1x$ phân kỳ.
:::

Các tích phân đối xứng $\int_{-b}^{b} x f(x) \, dx$ bằng 0 với mọi $b$, nhưng các tích phân $\int_{-b}^{2b} x f(x) \, dx$ dần tới $\frac{\ln 2}{\pi}$ (@exr:exp-cauchy-no-mean). Kết quả phụ thuộc vào cách hai đầu tiến ra vô cực, nên không số nào xứng đáng với tên gọi giá trị trung bình. @fig:exp-cauchy cho thấy điều này có ý nghĩa gì với dữ liệu. Mật độ Cauchy có đuôi nặng: các giá trị xa 0 hiếm, nhưng không đủ hiếm. Trung bình lũy tiến của các mẫu chuẩn ổn định gần giá trị trung bình 0. Trung bình lũy tiến của các mẫu Cauchy cứ nhảy mãi, vì một mẫu cực lớn lại kéo nó đi hết lần này đến lần khác.

::: figure fig:exp-cauchy {fig=p1-cauchy-no-mean width=1}
(a) Mật độ Cauchy chuẩn tắc (màu) và mật độ chuẩn tắc (xám). Ở xa, mật độ Cauchy lớn hơn nhiều. (b) Các trung bình lũy tiến $\frac1n (X_1 + \cdots + X_n)$ của 10000 mẫu của mỗi phân phối, với thang lôgarit cho $n$. Trung bình lũy tiến của phân phối chuẩn ổn định tại 0. Trung bình lũy tiến của phân phối Cauchy nhảy tại mỗi mẫu cực lớn.
:::

Hàm Go dưới đây tính các trung bình lũy tiến. Một mẫu Cauchy là $\tan(\pi(U - \frac12))$ với $U$ đều trong $[0, 1)$; @exr:exp-running-means yêu cầu bạn kiểm tra điều này.

```go file=examples/P1/runningmean/runningmean.go region=means
s := 0.0
for k := 1; k <= n; k++ {
    s += draw(rng)          // the sum of the first k samples
    m[k-1] = s / float64(k) // their mean
}
```

Với một hạt giống cố định, một lần chạy cho mỗi phân phối cho các trung bình lũy tiến sau.

| số mẫu $n$ | Cauchy | chuẩn |
| --- | --- | --- |
| 10 | $-8.1954$ | $-0.3826$ |
| 100 | $-0.4181$ | $0.0645$ |
| 1000 | $0.3583$ | $-0.0264$ |
| 10000 | $-0.2762$ | $0.0232$ |
| 100000 | $0.4378$ | $0.0043$ |
| 1000000 | $2.6564$ | $0.0001$ |

Cột chuẩn co về 0. Cột Cauchy thì không: sau một triệu mẫu, giá trị trung bình xa 0 hơn so với sau một nghìn mẫu. Thật ra, trung bình của $n$ biến Cauchy chuẩn tắc độc lập lại có phân phối Cauchy chuẩn tắc, như một chương sau sẽ chứng minh, nên nó nằm ngoài $[-1, 1]$ với xác suất $\frac12$ với mọi $n$. Trong 400 lần chạy, mỗi lần 1000 mẫu, chương trình tìm thấy 197 lần chạy như vậy với phân phối Cauchy và không lần nào với phân phối chuẩn.

::: example ex:exp-density-worked (Ví dụ mẫu: giá trị trung bình tính từ hàm phân phối)
Một biến ngẫu nhiên $X$ có hàm phân phối $F_X(x) = 1 - x^{-3}$ khi $x \ge 1$, và bằng 0 khi $x < 1$. Tìm $\mathbb{E}[X]$.

Hàm phân phối có đạo hàm $3x^{-4}$ trên $(1, \infty)$, nên $f_X(x) = 3 x^{-4}$ khi $x > 1$ là một mật độ của $X$ (Chương 3). Khi đó
$$ \mathbb{E}[X] = \int_1^\infty x \cdot 3 x^{-4} \, dx = \int_1^\infty 3 x^{-3} \, dx = \Big[ -\tfrac32 x^{-2} \Big]_1^\infty = \frac32 . $$
Nếu thay vào đó $F_X(x) = 1 - x^{-1}$, thì mật độ là $x^{-2}$ và $\int_1^\infty x \cdot x^{-2} \, dx = \infty$: biến $X$ đó không có giá trị trung bình.
:::

::: pitfall pit:exp-symmetric-mean (Đối xứng không có nghĩa là trung bình nằm ở tâm)
Nếu một mật độ đối xứng qua $c$ và $X$ có kỳ vọng, thì $\mathbb{E}[X] = c$. Điều kiện “có kỳ vọng” là quan trọng. Mật độ Cauchy đối xứng qua 0 nhưng không có giá trị trung bình, và trung bình các mẫu của nó không ổn định gần 0. Hãy luôn kiểm tra $\int |x| f_X(x) \, dx < \infty$ trước.
:::

::: check chk:exp-densities
1. Tìm $\mathbb{E}[X]$ với mật độ $f(x) = \frac32 x^2$ trên $[-1, 1]$.
2. Với những $a > 1$ nào thì mật độ $(a - 1) x^{-a}$ trên $[1, \infty)$ có giá trị trung bình? Tìm giá trị trung bình đó.
3. Giải thích trong một câu vì sao phân phối Cauchy không có giá trị trung bình, mặc dù mật độ của nó đối xứng qua 0.
:::
