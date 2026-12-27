---
title: "Các tích phân Mellin và Barnes"
source: content/N23-special-functions-asymptotics-approximation/07-hypergeometric-functions/08-hygf-barnes.md
source_hash: "726b0684"
translator: agent
reviewed_by: ""
---

## Tích phân Barnes

Tích phân Euler cần các điều kiện về tham số. Có một tích phân khác cho $F$ hầu như không cần điều kiện nào. Hàm dưới dấu tích phân này là một tích các hàm gamma, và đường lấy tích phân là một đường thẳng đứng. Các cực điểm của các hàm gamma cho các số hạng của chuỗi dưới dạng thặng dư. Lấy một thương mà tử số và mẫu số là các tích hàm gamma, rồi nhân với $x^s$. Tích phân của hàm này dọc theo một đường như vậy là một **tích phân Mellin-Barnes**.

Giả sử không số nào trong các số $a$, $b$, $c$ thuộc $\{0, -1, -2, \dots\}$, và đặt
$$ \Phi(s) = \frac{\Gamma(a + s) \, \Gamma(b + s) \, \Gamma(-s)}{\Gamma(c + s)} \, (-z)^s , \qquad z \in \mathbb{C} \setminus [0, \infty) . $$ {#eq:hygf-barnes-integrand}
Các cực điểm của $\Gamma(a + s) \Gamma(b + s)$ tạo thành hai hàng $-a - n$ và $-b - n$ với $n \ge 0$, đi về bên trái. Các cực điểm của $\Gamma(-s)$ là $0, 1, 2, \dots$. Không số nào thuộc cả hai tập này. @fig:hygf-poles cho thấy các cực điểm ứng với một cách chọn $a$ và $b$. Đường $L$ đi từ $-i\infty$ đến $i\infty$, sao cho tập thứ nhất ở bên trái đường và tập thứ hai ở bên phải đường.

Chính xác hơn, ta chọn $\delta \in (0, 1)$ sao cho không cực điểm nào có phần thực $-\delta$. Chỉ có hữu hạn cực điểm $p$ của tập thứ nhất thỏa mãn $\operatorname{Re} p > -\delta$. Đường $L$ là đường thẳng $\operatorname{Re} s = -\delta$ theo hướng đi lên, cùng với một đường tròn nhỏ định hướng dương quanh mỗi điểm $p$ này. Theo định lý thặng dư, mọi đường khác tách hai tập và là một đường thẳng đứng ở ngoài một tập bị chặn đều cho cùng một tích phân. Nếu $\operatorname{Re} a > 0$ và $\operatorname{Re} b > 0$ thì chỉ cần đường thẳng, với $\delta$ nhỏ.

::: figure fig:hygf-poles {fig=n23-hygf-poles width=0.85}
Đường Barnes với $a = \frac12 + \frac{3i}{10}$ và $b = -\frac{7}{10} - \frac{3i}{10}$. Các chấm đặc là các cực điểm của $\Gamma(a + s) \Gamma(b + s)$, và các chấm rỗng là các cực điểm của $\Gamma(-s)$. Cực điểm $-b$ ở bên phải số 0, và đường $L$ đi qua phía bên phải cực điểm này. Đường nét đứt là $\operatorname{Re} s = N + \frac12$ với $N = 3$ trong chứng minh.
:::

::: theorem thm:hygf-barnes (Tích phân Barnes) {lean="none: Mathlib không có tích phân nào thuộc loại này"}
Giả sử không số nào trong các số $a$, $b$, $c$ thuộc $\{0, -1, -2, \dots\}$. Tích phân của $\Phi$ dọc theo $L$ hội tụ tuyệt đối với $z \in \mathbb{C} \setminus [0, \infty)$, và
$$ \frac{\Gamma(a) \, \Gamma(b)}{\Gamma(c)} \, F(a, b; c; z) = \frac{1}{2\pi i} \int_L \frac{\Gamma(a + s) \, \Gamma(b + s) \, \Gamma(-s)}{\Gamma(c + s)} \, (-z)^s \, ds . $$ {#eq:hygf-barnes}
:::

::: proof
Với $|z| < 1$, ta dời đường lấy tích phân sang phải qua các cực điểm $0, 1, \dots, N$ và cho $N \to \infty$. Các thặng dư là các số hạng của chuỗi. Với các $z$ khác, ta dùng thác triển chỉnh hình.

*Độ lớn của $\Phi$.* Theo công thức phản xạ, $\Gamma(-s) = -\frac{\pi}{\sin(\pi s) \, \Gamma(1 + s)}$, nên
$$ \Phi(s) = -\frac{\pi}{\sin \pi s} \, Q(s) \, (-z)^s , \qquad Q(s) = \frac{\Gamma(a + s) \, \Gamma(b + s)}{\Gamma(c + s) \, \Gamma(1 + s)} . $$
Theo @cor:eums-ratio, có $r_0$ và $C$ sao cho $|Q(s)| \le C |s|^\kappa$ với $|s| \ge r_0$ và $|\operatorname{Arg} s| \le \frac{3\pi}{4}$, trong đó $\kappa = \operatorname{Re}(a + b - c) - 1$. Đặt $s = \sigma + it$ và $\omega = |\operatorname{Arg}(-z)| < \pi$. Khi đó
$$ |\sin \pi s| \ge \sinh \pi |t| , \qquad |(-z)^s| = |z|^\sigma e^{-t \operatorname{Arg}(-z)} \le |z|^\sigma e^{\omega |t|} . $$
Trên một đường thẳng đứng, với $|t|$ lớn, từ đó ta được
$$ |\Phi(\sigma + it)| \le C_1 \, |z|^\sigma \, |t|^{\kappa} \, e^{-(\pi - \omega) |t|} , $$ {#eq:hygf-barnes-bound}
và có thể chọn cùng một $C_1$ cho mọi $\sigma$ trong một khoảng bị chặn. Vậy tích phân hội tụ tuyệt đối. Với $z$ trong một tập con compact của $\mathbb{C} \setminus [0, \infty)$, cận này là đều, và theo @lem:gmfn-parameter, tích phân dọc theo đường thẳng chỉnh hình theo $z$. Các tích phân dọc theo các đường tròn nhỏ cũng chỉnh hình.

*Dời đường sang phải.* Cho $0 < |z| < 1$, và cho $N \ge 0$ lớn đến mức $\operatorname{Re} p < N + \frac12$ đối với mỗi cực điểm $p$ được bao quanh bởi một đường tròn. Theo @eq:hygf-barnes-bound, các tích phân dọc theo các đoạn nằm ngang giữa $\operatorname{Re} s = -\delta$ và $\operatorname{Re} s = N + \frac12$ tiến tới 0 khi $|t| \to \infty$. Định lý thặng dư cho
$$ \frac{1}{2\pi i} \int_L \Phi(s) \, ds = -\sum_{n=0}^{N} \operatorname{Res}_{s=n} \Phi + \frac{1}{2\pi i} \int_{N + 1/2 - i\infty}^{N + 1/2 + i\infty} \Phi(s) \, ds , $$
vì các đường tròn quanh các cực điểm $p$ khử đúng các thặng dư tại các điểm $p$ này. Thặng dư của $\Gamma$ tại $-n$ là $\frac{(-1)^n}{n!}$ (@prop:gz-gamma-residues), nên thặng dư của $\Gamma(-s)$ tại $s = n$ là $-\frac{(-1)^n}{n!}$, và
$$ -\operatorname{Res}_{s=n} \Phi = \frac{\Gamma(a + n) \, \Gamma(b + n)}{\Gamma(c + n)} \cdot \frac{(-1)^n}{n!} \, (-z)^n = \frac{\Gamma(a) \, \Gamma(b)}{\Gamma(c)} \cdot \frac{(a)_n (b)_n}{(c)_n \, n!} \, z^n . $$

*Phần còn lại tiến tới 0.* Trên đường thẳng $\operatorname{Re} s = N + \frac12$, ta có $|\sin \pi s| = \cosh \pi t \ge \frac12 e^{\pi |t|}$. Vậy với $N$ lớn, tích phân cuối có giá trị tuyệt đối không vượt quá
$$ C_2 \, |z|^{N + 1/2} \int_{-\infty}^{\infty} (N + 1 + |t|)^{|\kappa|} \, e^{-(\pi - \omega) |t|} \, dt \le C_3 \, |z|^{N + 1/2} (N + 1)^{|\kappa|} . $$
Trong bước cuối, ta đã dùng $N + 1 + |t| \le (N + 1)(1 + |t|)$. Cận này tiến tới 0, vì $|z| < 1$.

Ta đã chứng minh @eq:hygf-barnes với $0 < |z| < 1$, $z \notin [0, 1)$. Cả hai vế chỉnh hình trên tập liên thông $\mathbb{C} \setminus [0, \infty)$, và định lý đồng nhất hoàn tất chứng minh.
:::

Với $|z| > 1$, ta có thể dời đường lấy tích phân sang trái. Nếu $a - b$ không phải là số nguyên thì các cực điểm $-a - n$ và $-b - n$ là đơn, và các thặng dư cho hai chuỗi theo $\frac1z$ của @eq:hygf-connection-infinity. Vậy một tích phân chứa cả hai khai triển, và sự nối giữa chúng không cần thêm tính toán nào. Nếu $a - b$ là một số nguyên thì một số cực điểm là kép. Đạo hàm của $(-z)^s$ trong thặng dư là nguồn gốc của lôgarit.

## Bổ đề thứ nhất của Barnes

Định lý tiếp theo là một kết quả tương tự định lý Gauss cho các tích phân.

::: theorem thm:hygf-barnes-lemma (Bổ đề thứ nhất của Barnes) {lean="none: Mathlib không có tích phân nào thuộc loại này"}
Cho $a$, $b$, $c$, $d$ có phần thực dương. Khi đó
$$ \frac{1}{2\pi i} \int_{-i\infty}^{i\infty} \Gamma(a + s) \Gamma(b + s) \Gamma(c - s) \Gamma(d - s) \, ds = \frac{\Gamma(a + c) \, \Gamma(a + d) \, \Gamma(b + c) \, \Gamma(b + d)}{\Gamma(a + b + c + d)} . $$ {#eq:hygf-barnes-lemma}
:::

::: proof
Ta viết một cặp hàm gamma thành một tích phân Beta. Khi đó cặp kia cho một lũy thừa, theo tích phân Barnes. Mọi tích phân theo $s$ đều lấy dọc theo trục ảo.

*Hai hàm gamma.* Cho $x > 0$. Ta dùng @eq:hygf-barnes với các tham số $b + d$, $1$, $1$ và với $z = -x$. Ở đó $F(b + d, 1; 1; -x) = (1 + x)^{-b-d}$. Đường thẳng $\operatorname{Re} s = -\operatorname{Re} d$ tách các cực điểm của $\Gamma(b + d + s)$ khỏi các cực điểm của $\Gamma(-s)$. Các thừa số $\Gamma(1 + s)$ ở tử số và ở mẫu số giản ước nhau, nên các cực điểm của chúng không có ảnh hưởng gì. Ta thay $s$ bằng $s - d$ và được
$$ \frac{1}{2\pi i} \int_{-i\infty}^{i\infty} \Gamma(b + s) \, \Gamma(d - s) \, x^s \, ds = \Gamma(b + d) \, x^d (1 + x)^{-b-d} . $$ {#eq:hygf-barnes-two}

*Hai hàm còn lại.* Với $\operatorname{Re} s = 0$, phép thế $t = \frac{x}{1 + x}$ trong tích phân Beta cho
$$ \Gamma(a + s) \, \Gamma(c - s) = \Gamma(a + c) \int_0^\infty x^{a + s - 1} (1 + x)^{-a-c} \, dx . $$
Ta thay công thức này vào vế trái của @eq:hygf-barnes-lemma. Tích phân kép hội tụ tuyệt đối, vì $|x^s| = 1$ và $|\Gamma(b + s) \Gamma(d - s)|$ khả tích trên trục ảo, theo @cor:eums-vertical. Vậy ta có thể đổi thứ tự lấy tích phân (@thm:fub-fubini), và theo @eq:hygf-barnes-two, vế trái là
$$ \Gamma(a + c) \, \Gamma(b + d) \int_0^\infty x^{a + d - 1} (1 + x)^{-a-b-c-d} \, dx = \Gamma(a + c) \, \Gamma(b + d) \, \frac{\Gamma(a + d) \, \Gamma(b + c)}{\Gamma(a + b + c + d)} . $$
:::

::: example ex:hygf-barnes-integral (Một tích phân của tích bốn hàm gamma)
Cho $a = b = c = d = 1$ và $s = it$. Theo công thức phản xạ, $\Gamma(1 + it) \Gamma(1 - it) = \frac{\pi t}{\sinh \pi t}$. Bổ đề cho $\frac{1}{2\pi} \int (\frac{\pi t}{\sinh \pi t})^2 \, dt = \frac{1}{\Gamma(4)}$, tức là
$$ \int_{-\infty}^{\infty} \Big( \frac{\pi t}{\sinh \pi t} \Big)^2 dt = \frac\pi3 . $$
Khi cả bốn tham số bằng $\frac12$, ta có $\Gamma(\frac12 + it) \Gamma(\frac12 - it) = \frac{\pi}{\cosh \pi t}$. Khi đó bổ đề nói rằng $\int \frac{dt}{\cosh^2 \pi t} = \frac2\pi$. Kết quả này phù hợp với nguyên hàm $\frac1\pi \tanh \pi t$.
:::

::: check chk:hygf-barnes
1. Với $a = 2$ và $b = 3$, số $\delta$ có thể thuộc khoảng nào để đường thẳng $\operatorname{Re} s = -\delta$ tách các cực điểm?
2. Hàm $e^{-x}$ có dạng $\frac{1}{2\pi i} \int \Gamma(-s) \, x^s \, ds$ với $x > 0$. Đường lấy tích phân đi qua đâu, và các thặng dư là gì?
3. Tính $\int_{-\infty}^{\infty} |\Gamma(1 + it)|^2 \, |\Gamma(2 + it)|^2 \, dt$.
:::
