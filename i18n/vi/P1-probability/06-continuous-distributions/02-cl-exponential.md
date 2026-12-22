---
title: Phân phối mũ
source: content/P1-probability/06-continuous-distributions/02-cl-exponential.md
source_hash: "3ed4ecb5"
translator: agent
reviewed_by: ""
---

Trở lại tổng đài hỗ trợ ở @sec:dl-rare-events, nơi các cuộc gọi đến vào những thời điểm ngẫu nhiên, trung bình 3 cuộc mỗi phút. Trong mô hình với các khe thời gian nhỏ, thời gian chờ cuộc gọi đầu tiên có đuôi $\mathbb{P}(T_n > t) = (1 - 3/n)^{\lfloor nt \rfloor}$, và đuôi này tiến tới $e^{-3t}$ (@prop:dl-slots-limit). Giới hạn là đuôi của một phân phối có mật độ, phân phối mũ. Nó mô tả thời gian chờ những biến cố đến mà không báo trước.

## Định nghĩa

::: definition def:exponential-law (Phân phối mũ)
Cho $\lambda > 0$. Một biến ngẫu nhiên $X$ có **phân phối mũ** với **cường độ** $\lambda$ nếu nó có mật độ
$$ f(x) = \begin{cases} \lambda e^{-\lambda x} , & x \ge 0 , \\ 0 , & x < 0 . \end{cases} $$
Ta viết $X \sim \operatorname{Exp}(\lambda)$.
:::

::: lean def:exponential-law
:::

Tích phân của mật độ trên $[0, b]$ bằng $1 - e^{-\lambda b}$, và nó tiến tới 1. Vậy hàm phân phối và đuôi là
$$ F(x) = 1 - e^{-\lambda x} , \qquad \mathbb{P}(X > x) = e^{-\lambda x} \qquad \text{với } x \ge 0 , $$ {#eq:cl-exponential-tail}
và $F(x) = 0$ với $x < 0$. Chương 3 đã gặp phân phối này dưới dạng ảnh của một biến có phân phối đều, $-\frac1\lambda \ln U$ (@ex:rv-exponential-from-uniform). @fig:cl-exponential vẽ ba mật độ. Cường độ lớn nghĩa là thời gian chờ ngắn: mật độ bắt đầu ở độ cao $\lambda$ và giảm nhanh.

::: figure fig:cl-exponential {fig=p1-exponential-density width=1}
(a) Các mật độ mũ $\lambda e^{-\lambda t}$ với $\lambda = \frac12$, 1 và 2. Mỗi mật độ bắt đầu ở độ cao $\lambda$. (b) Các đuôi $\mathbb{P}(G_n / n > t)$ của các biến hình học đã co tỉ lệ, với $G_n \sim \operatorname{Geom}(1/n)$, dưới dạng bậc thang với $n = 3$ và $n = 12$, so với giới hạn $e^{-t}$ của chúng.
:::

Ví dụ về các biến có phân phối mũ, trong trường hợp lý tưởng:

- thời gian đến cuộc gọi tiếp theo ở một tổng đài hỗ trợ, khi các cuộc gọi đến vào những thời điểm ngẫu nhiên với cường độ không đổi;
- tuổi thọ của một nguyên tử phóng xạ;
- thời gian giữa hai tiếng tách của một máy đếm Geiger;
- tuổi thọ của một linh kiện điện tử hỏng do sự cố ngẫu nhiên, không do hao mòn.

## Các mômen qua hàm gamma

Các mômen của phân phối mũ là giá trị của hàm gamma $\Gamma(x) = \int_0^\infty t^{x-1} e^{-t} \, dt$ trong @def:gamma-function. Nhắc lại rằng $\Gamma(n + 1) = n!$ với mọi số nguyên $n \ge 0$ (@prop:gamma-factorial).

::: proposition prop:cl-exponential-moments (Các mômen của phân phối mũ)
Cho $X \sim \operatorname{Exp}(\lambda)$ và cho $s > -1$ là một số thực. Khi đó
$$ \mathbb{E}[X^s] = \frac{\Gamma(s + 1)}{\lambda^s} . $$
Nói riêng, $\mathbb{E}[X^k] = k! / \lambda^k$ với mọi số nguyên $k \ge 0$, $\mathbb{E}[X] = \dfrac1\lambda$ và $\operatorname{Var}(X) = \dfrac{1}{\lambda^2}$.
:::

::: proof
Biến $X^s$ không âm, nên theo @thm:lotus kỳ vọng của nó bằng $\int_0^\infty x^s \lambda e^{-\lambda x} \, dx$. Đổi biến $t = \lambda x$ trên $[c, b]$ với $0 < c < b$ (@cor:ftc-linear-substitution), rồi cho $c \to 0^+$ và $b \to \infty$:
$$ \int_0^\infty x^s \lambda e^{-\lambda x} \, dx = \int_0^\infty \Big( \frac{t}{\lambda} \Big)^s e^{-t} \, dt = \frac{1}{\lambda^s} \int_0^\infty t^{(s+1) - 1} e^{-t} \, dt = \frac{\Gamma(s + 1)}{\lambda^s} . $$
Tích phân cuối hội tụ vì $s + 1 > 0$. Với $s = 1$ và $s = 2$ ta được $\mathbb{E}[X] = 1/\lambda$ và $\mathbb{E}[X^2] = 2/\lambda^2$, nên $\operatorname{Var}(X) = 2/\lambda^2 - 1/\lambda^2 = 1/\lambda^2$ theo @prop:variance-formula.
:::

::: lean prop:cl-exponential-moments
:::

Vậy cường độ là nghịch đảo của thời gian chờ trung bình, và độ lệch chuẩn bằng kỳ vọng. Trung vị $m$ là nghiệm của $e^{-\lambda m} = \frac12$, nên $m = \ln 2 / \lambda$, vào khoảng 69% của kỳ vọng. Với một nguyên tử phóng xạ, trung vị chính là chu kỳ bán rã.

## Giới hạn của các phân phối hình học

Mô hình khe thời gian của Chương 5 làm chính xác mối liên hệ giữa hai loại thời gian chờ. Một thời gian chờ hình học đếm các khe có độ dài $1/n$, và ở giới hạn nó trở thành một thời gian chờ mũ.

::: proposition prop:exponential-geometric-limit (Phân phối mũ là giới hạn của các phân phối hình học)
Cho $\lambda > 0$, và với mỗi số nguyên $n > \lambda$ cho $G_n \sim \operatorname{Geom}(\lambda / n)$. Khi đó với mỗi số thực $t$,
$$ \mathbb{P}\Big( \frac{G_n}{n} \le t \Big) \to F(t) \qquad (n \to \infty) , $$
trong đó $F$ là hàm phân phối của $\operatorname{Exp}(\lambda)$. Ngoài ra $\mathbb{E}[G_n / n] = 1/\lambda$ với mọi $n$.
:::

::: proof
Với $t < 0$, cả hai vế đều bằng 0, vì $G_n \ge 1$. Cho $t \ge 0$. Biến $G_n$ nhận giá trị nguyên, nên $G_n > nt$ đúng khi và chỉ khi $G_n > \lfloor nt \rfloor$. Theo @eq:dl-geometric-tail,
$$ \mathbb{P}\Big( \frac{G_n}{n} > t \Big) = \Big( 1 - \frac{\lambda}{n} \Big)^{\lfloor nt \rfloor} = \exp\Big( \frac{\lfloor nt \rfloor}{n} \cdot n \ln\Big( 1 - \frac\lambda n \Big) \Big) . $$
Khi $n \to \infty$, $(1 - \lambda/n)^n \to e^{-\lambda}$ theo @prop:elem-exp-limit, nên $n \ln(1 - \lambda/n) \to -\lambda$ do tính liên tục của hàm lôgarit. Ngoài ra $nt - 1 < \lfloor nt \rfloor \le nt$, nên $\lfloor nt \rfloor / n \to t$. Số mũ tiến tới $-\lambda t$, và do tính liên tục của hàm mũ, đuôi tiến tới $e^{-\lambda t}$. Vậy $\mathbb{P}(G_n / n \le t) \to 1 - e^{-\lambda t} = F(t)$. Kỳ vọng bằng $\frac1n \cdot \frac{n}{\lambda} = \frac1\lambda$ theo @prop:dl-geometric-mean-variance.
:::

::: lean prop:exponential-geometric-limit
:::

Hình (b) của @fig:cl-exponential cho thấy sự hội tụ với $\lambda = 1$. Các phương sai cũng hội tụ: $\operatorname{Var}(G_n / n) = (1 - \lambda/n) / \lambda^2 \to 1/\lambda^2$. Chương 11 gọi giới hạn như vậy là hội tụ theo phân phối.

## Không có trí nhớ

Phân phối hình học không có trí nhớ (@thm:geometric-memoryless). Tính chất này vẫn còn sau khi qua giới hạn.

::: theorem thm:exponential-memoryless (Phân phối mũ không có trí nhớ)
Cho $X \sim \operatorname{Exp}(\lambda)$. Khi đó với mọi $s, t \ge 0$,
$$ \mathbb{P}(X > s + t \mid X > s) = \mathbb{P}(X > t) . $$
Hơn nữa, với $s \ge 0$, phân phối có điều kiện của $X - s$ khi biết $X > s$ lại là $\operatorname{Exp}(\lambda)$.
:::

::: proof
Biến cố $\{X > s + t\}$ nằm trong $\{X > s\}$, và $\mathbb{P}(X > s) = e^{-\lambda s} > 0$. Theo @eq:cl-exponential-tail,
$$ \mathbb{P}(X > s + t \mid X > s) = \frac{\mathbb{P}(X > s + t)}{\mathbb{P}(X > s)} = \frac{e^{-\lambda (s + t)}}{e^{-\lambda s}} = e^{-\lambda t} = \mathbb{P}(X > t) . $$
Vậy khi biết $X > s$, biến $X - s$ có đuôi $e^{-\lambda t}$ với $t \ge 0$, và nó không âm. Hàm phân phối có điều kiện của nó bằng $1 - e^{-\lambda t}$ với $t \ge 0$ và bằng 0 với $t < 0$, đó là hàm phân phối của $\operatorname{Exp}(\lambda)$.
:::

::: lean thm:exponential-memoryless
:::

@fig:cl-memoryless biểu diễn chứng minh này bằng hình vẽ. Cắt mật độ tại $s$, giữ phần bên phải, dời nó về 0 và chia cho $e^{-\lambda s}$. Kết quả chính là mật độ ban đầu. Nguyên tử không già đi.

::: figure fig:cl-memoryless {fig=p1-memoryless-exponential width=1}
Tính không nhớ của $\operatorname{Exp}(1)$. (a) Mật độ $e^{-t}$, với phần ứng với $T > s = 1$ được tô bóng. (b) Phần tô bóng được dời sang trái một đoạn $s$ và chia cho $\mathbb{P}(T > s) = e^{-s}$. Nó phủ đúng mật độ ban đầu, được vẽ bằng đường viền nét đứt.
:::

Tính không nhớ cho cường độ một ý nghĩa thứ hai. Với $h > 0$ nhỏ,
$$ \mathbb{P}(X \le s + h \mid X > s) = 1 - e^{-\lambda h} = \lambda h + O(h^2) . $$
Vậy trong mỗi khoảng ngắn có độ dài $h$, một linh kiện còn hoạt động sẽ hỏng với xác suất khoảng $\lambda h$, bất kể tuổi của nó. Trong các phân phối có mật độ trên $[0, \infty)$, chỉ các phân phối mũ là không có trí nhớ (@exr:cl-memoryless-characterization).

Một phản ví dụ: thời gian chờ một chuyến xe buýt chạy đúng lịch, cứ 10 phút một chuyến, là $\operatorname{Unif}(0, 10)$ theo @sec:cl-uniform. Sau 9 phút chờ, chắc chắn xe buýt sẽ đến trong vòng một phút. Thời gian đã chờ cho biết nhiều về thời gian còn phải chờ.

## Biến cố đầu tiên trong nhiều biến cố

Một cỗ máy có hai linh kiện. Linh kiện thứ nhất hỏng sau một thời gian $\operatorname{Exp}(\lambda)$, linh kiện thứ hai hỏng sau một thời gian $\operatorname{Exp}(\mu)$ độc lập. Cỗ máy dừng ở lần hỏng đầu tiên. Khi nào nó dừng?

::: proposition prop:cl-exponential-minimum (Giá trị nhỏ nhất của các biến mũ độc lập)
Cho $X_1, \ldots, X_n$ độc lập với $X_i \sim \operatorname{Exp}(\lambda_i)$. Khi đó
$$ \min(X_1, \ldots, X_n) \sim \operatorname{Exp}(\lambda_1 + \cdots + \lambda_n) . $$
:::

::: proof
Đặt $M = \min(X_1, \ldots, X_n)$ và lấy $t \ge 0$. Giá trị nhỏ nhất vượt quá $t$ khi và chỉ khi mỗi $X_i$ vượt quá $t$. Các biến cố $\{X_i \le t\}$ độc lập toàn phần, nên các phần bù $\{X_i > t\}$ của chúng cũng vậy (@prop:cp-independent-complements). Do đó
$$ \mathbb{P}(M > t) = \prod_{i=1}^n \mathbb{P}(X_i > t) = \prod_{i=1}^n e^{-\lambda_i t} = e^{-(\lambda_1 + \cdots + \lambda_n) t} . $$
Với $t < 0$, $\mathbb{P}(M \le t) = 0$. Đây là hàm phân phối của $\operatorname{Exp}(\lambda_1 + \cdots + \lambda_n)$, nên theo @thm:cdf-determines-distribution, $M$ có phân phối này.
:::

::: lean prop:cl-exponential-minimum
:::

Các cường độ cộng lại với nhau. Giả sử các cuộc gọi của người lớn đến với cường độ 2 cuộc mỗi phút, và các cuộc gọi của trẻ em đến với cường độ 1 cuộc mỗi phút, một cách độc lập. Khi đó cuộc gọi đầu tiên, của người lớn hay trẻ em, đến với cường độ 3.

::: example ex:cl-exponential-lamps (Ví dụ mẫu: hai bóng đèn)
Một căn phòng có hai bóng đèn. Tuổi thọ của chúng độc lập, có kỳ vọng 1000 giờ và 500 giờ, và chúng không già đi. Tìm thời gian trung bình cho đến khi bóng đầu tiên hỏng, và xác suất để cả hai bóng vẫn sáng sau 400 giờ.

Tuổi thọ là $X \sim \operatorname{Exp}(\frac{1}{1000})$ và $Y \sim \operatorname{Exp}(\frac{1}{500})$, với cường độ tính bằng số lần hỏng mỗi giờ. Theo @prop:cl-exponential-minimum, lần hỏng đầu tiên có phân phối mũ với cường độ $\frac{1}{1000} + \frac{2}{1000} = \frac{3}{1000}$. Kỳ vọng của nó là $\frac{1000}{3} \approx 333$ giờ. Cả hai bóng còn sáng sau 400 giờ khi lần hỏng đầu tiên xảy ra sau 400 giờ, với xác suất $e^{-400 \cdot 3/1000} = e^{-1.2} \approx 0.30$.
:::

::: pitfall pit:cl-rate-or-mean (Cường độ hay kỳ vọng)
Các sách viết phân phối mũ theo hai cách. Sách này và Mathlib (`ProbabilityTheory.expMeasure r`) dùng cường độ $\lambda$, với mật độ $\lambda e^{-\lambda x}$ và kỳ vọng $1/\lambda$. Các sách khác và một số phần mềm dùng kỳ vọng $\theta = 1/\lambda$, với mật độ $\frac1\theta e^{-x/\theta}$. Vì vậy “tham số 2” có thể nghĩa là kỳ vọng $\frac12$ hoặc kỳ vọng 2. Hãy kiểm tra xem người ta muốn nói đến tham số nào trước khi tính.
:::

::: check chk:cl-exponential
1. Cho $X \sim \operatorname{Exp}(2)$. Tìm $\mathbb{P}(X > 1)$, $\mathbb{P}(1 < X \le 2)$ và trung vị của $X$.
2. Một linh kiện có tuổi thọ phân phối mũ với kỳ vọng 4 năm. Nó đã hoạt động được 3 năm. Tìm xác suất để nó hoạt động thêm 2 năm nữa.
3. Ba máy chủ độc lập hỏng sau các thời gian mũ có kỳ vọng 10, 20 và 20 ngày. Tìm phân phối của thời gian đến lần hỏng đầu tiên, và kỳ vọng của nó.
:::
