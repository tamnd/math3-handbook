---
title: "Nguyên lý Hamilton"
source: content/C8-classical-mechanics/03-variational-principles/04-varp-hamilton.md
source_hash: "d65566ae"
translator: agent
reviewed_by: ""
---

Cho $(Q, L)$ là một hệ Lagrange của Chương 2, với $L$ trơn trên $TQ$, hoặc trên $TQ \times J$ khi nó phụ thuộc vào thời gian. Các chuyển động của nó là các đường cong thỏa mãn các phương trình Lagrange trong mỗi bản đồ. Giờ ta mô tả chúng mà không cần bản đồ nào [@arnold1989, §13], [@marsdenratiu1999, Chapter 8].

## Tác dụng

::: definition def:varp-action (Phiếm hàm tác dụng)
Một **phiếm hàm tác dụng** của $(Q, L)$ cho mỗi đường cong trơn $\gamma \colon [a, b] \to Q$ số
$$ S(\gamma) = \int_a^b L(\gamma(t), \gamma'(t), t) \, dt , $$ {#eq:varp-action}
là tác dụng của nó. Một biến phân của $\gamma$ với hai đầu cố định là một ánh xạ trơn $(-\varepsilon, \varepsilon) \times [a, b] \to Q$, $(s, t) \mapsto \gamma_s(t)$, với $\gamma_0 = \gamma$, $\gamma_s(a) = \gamma(a)$ và $\gamma_s(b) = \gamma(b)$. Đường cong $\gamma$ là dừng đối với $S$ nếu $S(\gamma_s)$ có đạo hàm $0$ tại $s = 0$ với mỗi biến phân ấy.
:::

::: lean def:varp-action
:::

Với một hệ tự nhiên, $L = T - U$. Tác dụng là tích phân của động năng trừ thế năng, không phải của năng lượng toàn phần. Hai đầu và các thời điểm $a$, $b$ được giữ cố định, và các đường cong được biến đổi không cần có năng lượng của $\gamma$.

::: theorem thm:varp-hamilton-principle (Nguyên lý Hamilton) {lean="none: chứng minh ghép các biến phân trong nhiều bản đồ dọc theo một đường cong trên một đa tạp, điều chưa được làm trong Lean"}
Một đường cong trơn $\gamma \colon [a, b] \to Q$ là một chuyển động của $(Q, L)$ khi và chỉ khi nó là dừng đối với tác dụng.
:::

Đây là **nguyên lý Hamilton**. Khi một bản đồ chứa cả đường cong, nó là @thm:varp-euler-lagrange. Chứng minh tổng quát cắt $[a, b]$ thành các mẩu, và bạn làm việc đó trong @exr:varp-hamilton-principle. Phát biểu này không nhắc đến bản đồ nào. Vậy một đường cong thỏa mãn các phương trình Lagrange trong một họ các bản đồ thì thỏa mãn chúng trong mọi bản đồ. Đây là một chứng minh thứ hai của @thm:lagm-coordinate-free.

## Dừng không phải là nhỏ nhất

Với dao động tử $x'' = -x$, Lagrangian là $L = \frac12 v^2 - \frac12 x^2$. Cho $x$ là một chuyển động trên $[0, T]$, và cho $h$ là $C^1$ với $h(0) = h(T) = 0$. Khai triển bình phương và lấy tích phân từng phần với $x'h'$:
$$ S(x + h) = S(x) + \int_0^T (x'h' - xh) \, dt + \tfrac12 I(h) = S(x) + \tfrac12 I(h) , \qquad I(h) = \int_0^T (h'^2 - h^2) \, dt . $$ {#eq:varp-second-variation}
Vậy dấu của $I$ quyết định tác dụng của $x$ có nhỏ nhất hay không.

::: proposition prop:varp-short-minimum (Dao động tử trong thời gian ngắn và dài)
Cho $h$ chạy qua các hàm $C^1$ trên $[0, T]$ có $h(0) = h(T) = 0$.

1. Nếu $T < \pi$, thì $I(h) \ge (1 - T^2/\pi^2)\int_0^T h'^2 \, dt$, và $I(h) > 0$ với $h \ne 0$. Chuyển động là đường cong duy nhất có tác dụng nhỏ nhất.
2. Nếu $T = \pi$, thì $I(h) \ge 0$, với đẳng thức khi và chỉ khi $h = c\sin t$.
3. Nếu $T > \pi$, thì $I$ nhận cả giá trị âm và giá trị dương. Chuyển động không làm cho tác dụng nhỏ nhất, cũng không làm cho nó lớn nhất.
:::

::: lean prop:varp-short-minimum
:::

Chứng minh là @exr:varp-short-minimum. Trường hợp $T = \pi$ còn đặc biệt theo một cách nữa. Mọi chuyển động có $x(0) = 0$ đều có $x(\pi) = 0$. Vậy có vô số chuyển động nối $0$ với $0$ trong thời gian $\pi$, và không chuyển động nào nối $0$ với $1$.

::: example ex:varp-oscillator (Các thời gian 1 và 4)
Với $T$ không phải là bội của $\pi$, chuyển động từ $x(0) = 0$ đến $x(T) = 1$ là $x = \sin t/\sin T$. Tác dụng của nó là $\frac12\int_0^T \cos 2t \, dt/\sin^2 T = \frac12\cot T$, tức là $0.321046$ với $T = 1$ và $0.431846$ với $T = 4$. Lấy $h = \sin(\pi t/T)$. Khi đó
$$ I(h) = \frac{T}{2} \Big( \frac{\pi^2}{T^2} - 1 \Big) . $$ {#eq:varp-second-variation-sine}
Giá trị này là $4.434802$ với $T = 1$ và $-0.766299$ với $T = 4$. Vậy với $T = 4$ đường cong $x + h$ có tác dụng nhỏ hơn, $0.431846 - 0.383150 = 0.048696$, như @fig:varp-action-oscillator cho thấy.
:::

::: figure fig:varp-action-oscillator {fig=c8-varp-action-oscillator width=0.7}
Tác dụng của $x + sh$ với dao động tử, với $x = \sin t/\sin T$ và $h = \sin(\pi t/T)$. Cả hai đồ thị có hệ số góc $0$ tại $s = 0$. Chuyển động có tác dụng nhỏ nhất trong họ với $T = 1$ và lớn nhất với $T = 4$.
:::

::: pitfall pit:varp-least-action (Cái tên tác dụng tối thiểu)
Nguyên lý Hamilton thường được gọi là nguyên lý tác dụng tối thiểu. Tác dụng của một chuyển động là dừng. Với dao động tử, nó nhỏ nhất khi thời gian nhỏ hơn $\pi$, và không nhỏ nhất khi thời gian lớn hơn. Không định lý nào nói rằng tự nhiên tiết kiệm tác dụng.
:::

## Tác dụng rời rạc

Nguyên lý Hamilton cũng cho một phương pháp số. Cho $L = \frac12 v^2 - U(q)$ trên $\mathbb{R}$, và cố định hai đầu $q(0) = q_a$ và $q(T) = q_b$. Với $h = T/n$ và các giá trị $q_0 = q_a, q_1, \dots, q_n = q_b$, tác dụng rời rạc là
$$ S_h(q_1, \dots, q_{n-1}) = \sum_{j=0}^{n-1} \Big( \frac{(q_{j+1} - q_j)^2}{2h} - h\,\frac{U(q_j) + U(q_{j+1})}{2} \Big) . $$ {#eq:varp-discrete-action}
Nó là một hàm của $n - 1$ số, và
$$ \frac{\partial S_h}{\partial q_j} = -\frac{q_{j+1} - 2q_j + q_{j-1}}{h} - h\,U'(q_j) . $$ {#eq:varp-discrete-gradient}
Một không điểm của gradient là nghiệm của $(q_{j+1} - 2q_j + q_{j-1})/h^2 = -U'(q_j)$. Đây là phương trình Newton với đạo hàm cấp hai được thay bằng một tỉ sai phân. Ma trận Hesse của $S_h$ là ba đường chéo, với $2/h - hU''(q_j)$ trên đường chéo và $-1/h$ bên cạnh nó. Phương pháp Newton giải một hệ ba đường chéo trong mỗi vòng, bằng phép khử như trong @alg:bvp-tridiagonal.

::: algorithm alg:varp-discrete-action (Một điểm dừng của tác dụng rời rạc)
1. đầu vào: $U'$, $U''$, hai đầu $q_a$, $q_b$, thời gian $T > 0$, số bước $n \ge 2$, một sai số cho phép $\varepsilon > 0$
2. đặt $h = T/n$ và $q_j = q_a + (q_b - q_a)j/n$ với $0 \le j \le n$
3. lặp lại nhiều nhất $50$ lần:
4. $\quad$ với $j = 1, \dots, n - 1$: đặt $p_j = 2/h - hU''(q_j)$ và $r_j = (q_{j+1} - 2q_j + q_{j-1})/h + hU'(q_j)$; nếu $j > 1$, trừ $1/(h^2 p_{j-1})$ khỏi $p_j$ và cộng $r_{j-1}/(h\,p_{j-1})$ vào $r_j$; nếu $p_j = 0$, dừng lại và báo thất bại
5. $\quad$ đặt $d_n = 0$; với $j = n - 1, \dots, 1$: đặt $d_j = (r_j + d_{j+1}/h)/p_j$ và cộng $d_j$ vào $q_j$
6. $\quad$ nếu $\max_j \lvert d_j \rvert \le \varepsilon$, trả về $q_0, \dots, q_n$
7. báo thất bại
:::

Các số $p_j$ là các trụ của ma trận Hesse. Nếu tất cả đều dương trong vòng cuối cùng, ma trận Hesse xác định dương (@thm:positive-definite-tests), và điểm tìm được gần một cực tiểu địa phương của $S_h$. Hàm `DiscretePath` trả về số các trụ âm cùng với các giá trị. Bước 4 là vòng lặp này, với các mảng `p` và `r`.

```go file=examples/C8/variational/variational.go region=newton
neg := 0
for j := 1; j < n; j++ {
    p[j] = 2/h - h*d2U(q[j])
    r[j] = (q[j+1]-2*q[j]+q[j-1])/h + h*dU(q[j])
    if j > 1 {
        p[j] -= 1 / (h * h * p[j-1])
        r[j] += r[j-1] / (h * p[j-1])
    }
    if p[j] == 0 {
        return nil, 0, ErrPivot
    }
    if p[j] < 0 {
        neg++
    }
}
```

::: example ex:varp-discrete (Dao động tử từ 0 đến 1)
Với $U = \frac12 q^2$, $q_a = 0$ và $q_b = 1$, sai số lớn nhất so với $\sin t/\sin T$ như sau.

| $T$ | $n$ | Sai số lớn nhất | Số trụ âm |
| --- | --- | --- | --- |
| $1$ | $10$ | $6.58 \cdot 10^{-5}$ | $0$ |
| $1$ | $200$ | $1.65 \cdot 10^{-7}$ | $0$ |
| $4$ | $10$ | $3.58 \cdot 10^{-2}$ | $1$ |
| $4$ | $200$ | $9.05 \cdot 10^{-5}$ | $1$ |

Với số bước gấp $20$ lần, sai số giảm khoảng $400$ lần. Với $T = 4$ phương pháp tìm ra chuyển động, vốn không phải là một cực tiểu của tác dụng. Một phương pháp chỉ tìm các giá trị nhỏ hơn của $S_h$ sẽ không tìm ra nó. @fig:varp-discrete cho thấy một đường đi rời rạc của con lắc.
:::

::: figure fig:varp-discrete {fig=c8-varp-discrete width=0.7}
Con lắc $q'' = -\sin q$ với $q(0) = 0$ và $q(2) = 1$. Các chấm là điểm dừng của tác dụng rời rạc với $n = 10$, và đường cong là chuyển động chính xác. Đoạn nét đứt là giá trị đoán đầu tiên của bước 2.
:::

::: check chk:varp-hamilton
1. Một chất điểm tự do có khối lượng $m$ trên đường thẳng đi từ $0$ đến $d$ trong thời gian $T$. Tìm tác dụng của chuyển động của nó, và chứng tỏ rằng đó là tác dụng nhỏ nhất.
2. Dao động tử có thể đứng yên tại $x = 0$ trong thời gian $T = 4$. Hãy cho một đường cong có cùng hai đầu và tác dụng nhỏ hơn, và một đường cong có tác dụng lớn hơn.
3. Tác dụng thay đổi thế nào khi cộng một hằng số $c$ vào $U$? Khi đó những đường cong nào là dừng?
:::
