---
title: "Phép tạo nếp gợn"
source: content/G9-differential-topology/11-immersions-h-principle/05-hpri-corrugation.md
source_hash: "0a724d67"
translator: agent
reviewed_by: ""
---

Một vòng có trung bình đúng như ta muốn. Làm thế nào để tạo ra một ánh xạ có đạo hàm chạy dọc theo vòng đó? Ta thêm một sóng nhỏ vào ánh xạ, và cho sóng chạy nhanh.

## Một hàm có hai độ dốc

::: example ex:hpri-zigzag (Các độ dốc $1$ và $-1$ ở gần một hàm cho trước)
Cho $f \colon [0, 1] \to \mathbb{R}$ là một hàm thuộc lớp $C^1$ với $|f'| < 1$. Ta tìm một hàm tuyến tính từng khúc $f_N$ ở gần $f$ có độ dốc luôn bằng $1$ hoặc $-1$. Trên mỗi khoảng $[i/N, (i + 1)/N]$, hàm $f$ tăng một lượng $\sigma/N$ với $|\sigma| < 1$, theo định lý giá trị trung bình. Cho $f_N$ bắt đầu tại $f(i/N)$. Nó đi lên với độ dốc $1$ trên phần đầu của khoảng, có độ dài $(1 + \sigma)/2N$, và đi xuống trên phần còn lại, có độ dài $(1 - \sigma)/2N$. Tổng cộng nó tăng một lượng $\sigma/N$, nên $f_N(i/N) = f(i/N)$ với mọi $i$.

Mỗi $x$ có một điểm $i/N$ cách nó không quá $1/2N$. Giữa $x$ và $i/N$, cả hai hàm thay đổi không quá khoảng cách này. Vậy $|f_N - f| \leq 1/N$. Hàm $f_N$ gần $f$ tùy ý, nhưng đạo hàm của nó hoàn toàn không gần $f'$. *Trung bình* của đạo hàm này trên một khoảng ngắn thì gần $f'$.

Ở đây đạo hàm nhảy giữa $1$ và $-1$. Tập $\{1, -1\}$ không liên thông, nên một hàm trơn không thể làm như thế. Trong $\mathbb{R}^2$, đường tròn đơn vị liên thông, và ở đó có thể có các sóng trơn.
:::

## Công thức

Để dùng trong mục tiếp theo, ta cho phép có tham số. Cho $U \subseteq \mathbb{R}^d \times \mathbb{R}^m$ là một tập mở, với các điểm $q = (p, x)$, và cho $f \colon U \to \mathbb{R}^n$ là một ánh xạ trơn. Ta viết $\partial_i$ cho đạo hàm theo hướng của $x_i$. Cố định một hướng $j \in \{1, \dots, m\}$. Với mỗi $q \in U$, cho $\gamma_q$ là một vòng trong $\mathbb{R}^n$ phụ thuộc trơn vào $(q, s)$ và có trung bình
$$ \overline{\gamma_q} = \partial_j f(q) . $$ {#eq:hpri-mean}
Cho $\chi \colon U \to [0, 1]$ là một hàm trơn. Với một số tự nhiên $N$, đặt
$$ f_N(q) = f(q) + \frac{\chi(q)}{N} \, \Gamma(q, N x_j) , \qquad \Gamma(q, u) = \int_0^u \bigl( \gamma_q(s) - \partial_j f(q) \bigr) \, ds . $$ {#eq:hpri-corrugation}
Đây là công thức của Theillière [@theilliere2022]. Ta nói $f_N$ nhận được từ $f$ bằng *phép tạo nếp gợn* theo hướng $j$.

::: proposition prop:hpri-corrugation (Phép tạo nếp gợn) {lean="none: Mathlib có các đạo hàm và các tích phân mà chứng minh dùng, nhưng không có phép tạo nếp gợn; dự án Lean về phép lộn mặt cầu có phép này ở ngoài Mathlib"}
Cho $K \subset U$ là một tập compact. Đặt $c_0 = \max |\chi(q) \Gamma(q, u)|$ và $c_i = \max |\partial_i (\chi \Gamma)(q, u)|$ với $1 \leq i \leq m$, trong đó các giá trị lớn nhất lấy trên $q \in K$ và $u \in [0, 1]$. Khi đó với mọi $q \in K$ và mọi $N \geq 1$

1. ta có $|f_N(q) - f(q)| \leq c_0 / N$;
2. ta có $|\partial_i f_N(q) - \partial_i f(q)| \leq c_i / N$ với mỗi $i \neq j$;
3. ta có $\bigl| \partial_j f_N(q) - \bigl( (1 - \chi(q)) \, \partial_j f(q) + \chi(q) \, \gamma_q(N x_j) \bigr) \bigr| \leq c_j / N$.
:::

::: proof
Hàm dưới dấu tích phân trong @eq:hpri-corrugation có chu kỳ $1$ theo $s$ và có trung bình $0$ theo @eq:hpri-mean. Vậy $\Gamma(q, u + 1) = \Gamma(q, u)$ với mọi $q \in U$, và điều tương tự đúng với các đạo hàm $\partial_i \Gamma$. Do đó các giá trị lớn nhất trên $[0, 1]$ là các cận với mọi $u \in \mathbb{R}$. Từ đó ta có khẳng định thứ nhất. Đạo hàm của $\frac{1}{N} (\chi\Gamma)(q, N x_j)$ theo một hướng $i \neq j$ là $\frac{1}{N} \partial_i(\chi\Gamma)(q, N x_j)$. Từ đó ta có khẳng định thứ hai. Theo hướng $j$, quy tắc dây chuyền cho thêm một số hạng, và trong số hạng này nhân tử $N$ bị triệt tiêu:
$$ \partial_j f_N = \partial_j f + \frac{1}{N} \partial_j(\chi\Gamma)(q, N x_j) + \chi(q) \bigl( \gamma_q(N x_j) - \partial_j f(q) \bigr) . $$
Đây là khẳng định thứ ba.
:::

Vậy ở nơi $\chi = 1$, đạo hàm theo hướng $j$ chạy dọc theo vòng $\gamma_q$, sai khác một sai số cỡ $1/N$. Các đạo hàm khác và bản thân ánh xạ thay đổi ít tùy ý. Ở nơi $\chi = 0$, không có gì thay đổi. Ở nơi $\chi$ nằm giữa $0$ và $1$, đạo hàm ở gần một điểm trên đoạn thẳng nối $\partial_jf(q)$ với một điểm của vòng. Điểm này có thể nằm ngoài tập $\Omega$ các đạo hàm được phép. Ta phải giải quyết khó khăn này trong mục tiếp theo.

Thay cho $f_N$, dạng cũ hơn của phương pháp này lấy giá trị của $f$ tại $x_j = 0$ cộng với $\int_0^{x_j} \gamma_{(\dots, s, \dots)}(Ns) \, ds$. Khi đó các sai số không triệt tiêu sau một chu kỳ, và chúng cộng dồn lại. Trong @eq:hpri-corrugation, hàm bị chặn $\Gamma$ được chia cho $N$, và ta không cần tích phân nào trên một khoảng dài.

## Một đường cong dài trong một ống mảnh

::: example ex:hpri-long-curve (Dài gấp ba lần)
Cho $c \colon S^1 \to \mathbb{R}^2$ là một đường cong đóng chính quy với vectơ tiếp tuyến đơn vị $T(s)$ và vectơ pháp tuyến đơn vị $n(s)$, và cho $\ell > |c'(s)|$ với mọi $s$. Ta tìm một đường cong ở gần $c$ có tốc độ không đổi $\ell$. Đạo hàm phải luôn nằm trên đường tròn bán kính $\ell$. Ta dùng các vòng
$$ \gamma_s(u) = \ell \Bigl( \cos\bigl( \alpha(s) \cos 2\pi u \bigr) T(s) + \sin\bigl( \alpha(s) \cos 2\pi u \bigr) n(s) \Bigr) , $$ {#eq:hpri-bessel-loop}
đong đưa qua lại trên một cung của đường tròn. Thành phần của trung bình theo $n$ bằng $0$, vì khi dịch $u$ đi $1/2$ thì sin đổi dấu. Vậy $\overline{\gamma_s} = \ell J(\alpha(s)) \, T(s)$ với
$$ J(\alpha) = \int_0^1 \cos(\alpha \cos 2\pi u) \, du . $$
Đây là hàm Bessel $J_0$. Ta có $J(0) = 1$, và $J'(\alpha) < 0$ khi $0 < \alpha < \pi$, vì $y \sin(\alpha y) > 0$ khi $0 < |y| \leq 1$. Không điểm đầu tiên của $J$ là $\alpha \approx 2.4048$. Vậy có một hàm trơn $\alpha(s)$ với $J(\alpha(s)) = |c'(s)|/\ell$, và @eq:hpri-mean đúng.

Với đường tròn đơn vị $c(s) = e^{2\pi i s}$, lấy $\ell = 6\pi$. Khi đó $J(\alpha) = 1/3$ và $\alpha \approx 1.8114$. Đường cong $c_N$ sau khi tạo nếp gợn có độ dài gần bằng $6\pi \approx 18.850$, tức là ba lần độ dài của đường tròn. Một chương trình tính độ dài và khoảng cách lớn nhất đến đường tròn:

| $N$ | độ dài của $c_N$ | giá trị lớn nhất của $\lvert c_N - c \rvert$ |
| --- | --- | --- |
| $10$ | 18.870 | 0.370 |
| $30$ | 18.852 | 0.123 |
| $100$ | 18.850 | 0.037 |

Khoảng cách xấp xỉ bằng $3.7/N$. Theo @prop:hpri-corrugation, sai số của độ dài có cỡ không vượt quá $1/N$, và ở đây nó còn nhỏ hơn. @fig:hpri-corrugation cho thấy các đường cong.
:::

::: figure fig:hpri-corrugation {fig=g9-hpri-corrugation width=1.0}
Ba đường cong có độ dài gần bằng nhau ở gần đường tròn đơn vị. Đường tròn này được vẽ bằng nét đứt. (a) $N = 10$. (b) $N = 30$. (c) $N = 100$. Các sóng nhỏ dần, nhưng độ dốc của chúng thì không.
:::

Các đường cong $c_N$ hội tụ đến đường tròn, còn độ dài của chúng không hội tụ đến độ dài của đường tròn. Vậy độ dài của một đường cong không phụ thuộc liên tục vào đường cong theo khoảng cách giữa các điểm. Nó phụ thuộc vào đạo hàm.

::: pitfall pit:hpri-c0 (Gần theo khoảng cách không phải là gần theo đạo hàm)
Trong @prop:hpri-corrugation, các ánh xạ $f_N$ hội tụ đều đến $f$. Đạo hàm theo hướng $j$ không hội tụ, trừ khi các vòng là hằng. Một phát biểu như “$f_N$ gần $f$” phải nói rõ là gần trong tôpô nào. Trong chương này, “gần” được hiểu theo khoảng cách giữa các giá trị.
:::

::: check chk:hpri-corrugation
1. Cho $f = 0$ trên $\mathbb{R}$, $\chi = 1$ và $\gamma(s) = \cos 2\pi s$. Hãy tính $f_N$ và $c_0$.
2. Cho $n = 1$ và giả sử mọi vòng $\gamma_q$ chỉ nhận các giá trị trong $(0, \infty)$. Khi đó @eq:hpri-mean nói gì về $f$?
3. Hàm $f_N$ của @ex:hpri-zigzag nhận được từ các vòng không liên tục. Đó là các vòng nào, và $\Gamma(q, u)$ là gì với $0 \leq u \leq 1$?
:::
