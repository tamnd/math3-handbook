---
title: "Khung"
source: content/C6-signal-processing/06-time-frequency/04-tfrq-frames.md
source_hash: "cc9bb0bb"
translator: agent
reviewed_by: ""
---

Biến đổi thời gian ngắn mô tả một bản ghi bằng nhiều số hơn số mẫu của nó. Mục này nghiên cứu các hệ vectơ như vậy trong một không gian Hilbert bất kỳ. Ví dụ nhỏ nhất nằm trong mặt phẳng: ba vectơ đơn vị
$$ \varphi_1 = (1, 0) , \qquad \varphi_2 = \Big( {-\tfrac12}, \tfrac{\sqrt3}{2} \Big) , \qquad \varphi_3 = \Big( {-\tfrac12}, -\tfrac{\sqrt3}{2} \Big) $$ {#eq:tfrq-mercedes}
đôi một tạo với nhau góc $120$ độ. Với $f = (x, y)$, ba tích trong là $x$ và $-\frac x2 \pm \frac{\sqrt3}{2} y$, và tổng các bình phương của chúng là $\frac32 (x^2 + y^2)$. Vậy ba hệ số chứa năng lượng của $f$, sai khác thừa số $\frac32$.

::: definition def:tfrq-frame (Khung)
Cho $\mathcal{H} \neq \{0\}$ là một không gian Hilbert và $I$ là một tập đếm được. Một họ $(\varphi_n)_{n \in I}$ trong $\mathcal{H}$ là một **khung của không gian Hilbert** nếu có các số $0 < A \le B < \infty$ với
$$ A \lVert f \rVert^2 \le \sum_{n \in I} |\langle \varphi_n, f \rangle|^2 \le B \lVert f \rVert^2 \quad \text{với mọi } f \in \mathcal{H} . $$ {#eq:tfrq-frame}
Các số $A$ và $B$ là các cận của khung. Nếu có thể chọn $A = B$, khung là một **khung chặt**.
:::

::: lean def:tfrq-frame
:::

Một cơ sở trực chuẩn là một khung chặt với $A = 1$. Ba vectơ ở trên là một khung chặt với $A = \frac32$. Bảng của @def:tfrq-discrete-stft, với một bản ghi có chu kỳ $L$, chứa các tích trong $\langle \varphi_{m, k}, x \rangle$ với $\varphi_{m, k}[n] = \overline{w[n - mH]} \, e^{2\pi i k (n - mH)/N}$. Với các số $c[n]$ của @sec:tfrq-discrete, các vectơ này có các cận $N \min c$ và $N \max c$. Họ $e_1, \frac12 e_2, \frac13 e_3, \dots$ trong $\ell^2$ không phải là một khung, dù chỉ có $0$ trực giao với tất cả các vectơ của họ: hệ số của $e_n$ có bình phương $\frac{1}{n^2}$, nên không $A > 0$ nào thỏa mãn.

## Toán tử khung

Cho $(\varphi_n)$ là một khung với các cận $A$, $B$. Ánh xạ phân tích $\Phi f = (\langle \varphi_n, f \rangle)_{n \in I}$ đi từ $\mathcal{H}$ vào $\ell^2(I)$, và $\lVert \Phi f \rVert \le \sqrt B \lVert f \rVert$. Với $c \in \ell^2(I)$ có hữu hạn thành phần khác không, $\langle \Phi^* c, f \rangle = \langle c, \Phi f \rangle = \sum_n \overline{c_n} \langle \varphi_n, f \rangle$, nên
$$ \Phi^* c = \sum_{n \in I} c_n \varphi_n , \qquad \Phi^* \Phi f = \sum_{n \in I} \langle \varphi_n, f \rangle \, \varphi_n . $$ {#eq:tfrq-frame-operator}
Vì $\Phi^*$ bị chặn, tổng thứ nhất hội tụ với mọi $c \in \ell^2(I)$, theo thứ tự bất kỳ. Toán tử $\Phi^* \Phi$ là *toán tử khung*. Nó tự liên hợp, và @eq:tfrq-frame nói rằng $A \lVert f \rVert^2 \le \langle f, \Phi^* \Phi f \rangle \le B \lVert f \rVert^2$.

Toán tử khung khả nghịch. Theo bất đẳng thức Cauchy-Schwarz $\lVert \Phi^* \Phi f \rVert \ge A \lVert f \rVert$, nên nó là đơn ánh và ảnh của nó đóng (@thm:bop-closed-range). Một vectơ trực giao với ảnh thì nằm trong hạt nhân của $(\Phi^* \Phi)^* = \Phi^* \Phi$, nên nó bằng $0$. Do đó ảnh là $\mathcal{H}$, và nghịch đảo có chuẩn không quá $\frac1A$.

::: theorem thm:tfrq-dual-frame (Khung đối ngẫu) {lean="none: Mathlib has no frame operator with its inverse and the dual frame in a Hilbert space"}
Cho $(\varphi_n)$ là một khung với các cận $A$, $B$, và cho $\tilde\varphi_n = (\Phi^* \Phi)^{-1} \varphi_n$.

1. $(\tilde\varphi_n)$ là một khung với các cận $\frac1B$, $\frac1A$, và với mọi $f \in \mathcal{H}$
$$ f = \sum_{n \in I} \langle \tilde\varphi_n, f \rangle \, \varphi_n = \sum_{n \in I} \langle \varphi_n, f \rangle \, \tilde\varphi_n . $$ {#eq:tfrq-dual}
2. Nếu $f = \sum_n c_n \varphi_n$ với $c \in \ell^2(I)$ thì
$$ \sum_{n \in I} |c_n|^2 = \sum_{n \in I} |\langle \tilde\varphi_n, f \rangle|^2 + \sum_{n \in I} |c_n - \langle \tilde\varphi_n, f \rangle|^2 . $$ {#eq:tfrq-least}
:::

::: proof
Cho $T = \Phi^* \Phi$. Nghịch đảo của nó tự liên hợp, nên $\langle \tilde\varphi_n, f \rangle = \langle \varphi_n, T^{-1} f \rangle$. Vậy các hệ số $\tilde c = (\langle \tilde\varphi_n, f \rangle)_n$ là $\tilde c = \Phi T^{-1} f$, và $\Phi^* \tilde c = T T^{-1} f = f$, tức là tổng thứ nhất trong @eq:tfrq-dual. Tổng thứ hai là $T^{-1} \Phi^* \Phi f = f$, với $T^{-1}$ được đưa vào trong dấu tổng.

Về các cận, $\lVert \tilde c \rVert^2 = \langle T^{-1} f, \Phi^* \Phi T^{-1} f \rangle = \langle T^{-1} f, f \rangle \le \frac1A \lVert f \rVert^2$. Với cận dưới, đặt $h = T^{-1} f$. Dạng $\langle u, T v \rangle$ là một tích trong, nên bất đẳng thức Cauchy-Schwarz của nó cho
$$ \lVert f \rVert^4 = |\langle f, T h \rangle|^2 \le \langle f, T f \rangle \, \langle h, T h \rangle \le B \lVert f \rVert^2 \, \langle T^{-1} f, f \rangle . $$
Do đó $\lVert \tilde c \rVert^2 \ge \frac1B \lVert f \rVert^2$.

Trong phần 2, $\Phi^*(c - \tilde c) = f - f = 0$. Vậy $\langle c - \tilde c, \Phi u \rangle = 0$ với mọi $u \in \mathcal{H}$, nói riêng với $u = T^{-1} f$, khi đó $\Phi u = \tilde c$. Vậy $c - \tilde c$ và $\tilde c$ trực giao, và @eq:tfrq-least là định lý Pythagore.
:::

Họ $(\tilde\varphi_n)$ là **khung đối ngẫu**. Trong tất cả các bộ hệ số dựng lại $f$, bộ hệ số từ khung đối ngẫu có năng lượng nhỏ nhất. Với một khung chặt $\Phi^* \Phi = A$, nên $\tilde\varphi_n = \frac1A \varphi_n$ và
$$ f = \frac1A \sum_{n \in I} \langle \varphi_n, f \rangle \, \varphi_n . $$ {#eq:tfrq-tight}

::: example ex:tfrq-dual (Đối ngẫu của ba vectơ)
Cho $\varphi_1 = (1, 0)$, $\varphi_2 = (0, 1)$ và $\varphi_3 = (1, 1)$. Tổng các bình phương của các hệ số của $f = (x, y)$ là $x^2 + y^2 + (x + y)^2$, và toán tử khung có ma trận
$$ \Phi^* \Phi = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix} , \qquad (\Phi^* \Phi)^{-1} = \frac13 \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix} . $$
Các trị riêng $1$ và $3$ của nó là các cận tốt nhất của khung. Khung đối ngẫu là
$$ \tilde\varphi_1 = \Big( \frac23, -\frac13 \Big) , \qquad \tilde\varphi_2 = \Big( {-\frac13}, \frac23 \Big) , \qquad \tilde\varphi_3 = \Big( \frac13, \frac13 \Big) . $$
Với $f = (2, 1)$ các hệ số đối ngẫu là $1, 0, 1$, và $1 \cdot \varphi_1 + 1 \cdot \varphi_3 = (2, 1)$. Năng lượng của chúng là $2$. Các hệ số $2, 1, 0$ cũng dựng lại $f$, với năng lượng $5 = 2 + 3$, như trong @eq:tfrq-least. Các cận tốt nhất của khung đối ngẫu là $\frac13$ và $1$ (@fig:tfrq-frames).
:::

::: figure fig:tfrq-frames {fig=c6-tfrq-frames width=0.9}
Bên trái: khung chặt gồm ba vectơ đơn vị đôi một tạo góc $120$ độ. Bên phải: khung $(1, 0)$, $(0, 1)$, $(1, 1)$ (các mũi tên mảnh) và khung đối ngẫu của nó (các mũi tên đậm).
:::

## Giải với toán tử khung

Trong một không gian có số chiều lớn, ta không muốn nghịch đảo $\Phi^* \Phi$. Ta đi từng bước theo hướng của sai số.

::: algorithm alg:tfrq-frame (Giải với toán tử khung)
1. đầu vào: một khung $(\varphi_n)$ với các cận $A$, $B$, một vectơ $h$ và một số $K$
2. đặt $u = 0$
3. lặp lại $K$ lần: thay $u$ bằng $u + \frac{2}{A + B} \big( h - \sum_n \langle \varphi_n, u \rangle \, \varphi_n \big)$
4. trả về $u$ và các số $\langle \varphi_n, u \rangle$
:::

```go file=examples/C6/timefreq/timefreq.go region=frame
for range K {
    r := append([]float64(nil), h...)
    for _, p := range phi {
        q := dot(p, u)
        for i := range r {
            r[i] -= q * p[i]
        }
    }
    for i := range u {
        u[i] += 2 / (a + b) * r[i]
    }
}
for n, p := range phi {
    c[n] = dot(p, u)
}
return u, c
```

::: proposition prop:tfrq-frame-algorithm (Tốc độ) {lean="none: the rate of the frame algorithm needs the frame operator and the spectral bound of a self-adjoint operator between A and B, which Mathlib does not combine in this form"}
Cho $u_K$ là kết quả của @alg:tfrq-frame, và cho $u$ là nghiệm của $\Phi^* \Phi u = h$. Khi đó
$$ \lVert u - u_K \rVert \le \Big( \frac{B - A}{B + A} \Big)^K \lVert u \rVert . $$ {#eq:tfrq-frame-rate}
:::

Mỗi bước nhân sai số với $I - \frac{2}{A + B} \Phi^* \Phi$. Các số $\langle f, (I - \frac{2}{A + B} \Phi^* \Phi) f \rangle$ với các vectơ đơn vị $f$ nằm giữa $-\frac{B - A}{B + A}$ và $\frac{B - A}{B + A}$. @exr:tfrq-frame-algorithm hoàn thành chứng minh.

Thuật toán có hai cách dùng. Nếu biết các hệ số $\langle \varphi_n, f \rangle$, ta lấy $h = \sum_n \langle \varphi_n, f \rangle \varphi_n = \Phi^* \Phi f$, và $u_K$ dần tới $f$. Nếu biết $f$, ta lấy $h = f$. Khi đó $u_K$ dần tới $(\Phi^* \Phi)^{-1} f$, và các số được trả về dần tới các hệ số đối ngẫu $\langle \tilde\varphi_n, f \rangle$. Với @ex:tfrq-dual thừa số là $\frac{3 - 1}{3 + 1} = \frac12$. Với $h = \Phi^* \Phi f = (5, 4)$ chương trình cho $(2.5, 2)$, $(1.5, 0.75)$, $(2.125, 1.25)$, và mỗi sai số bằng một nửa sai số trước đó.

::: check chk:tfrq-frames
1. $(1, 0)$, $(1, 0)$, $(0, 1)$ có phải là một khung của $\mathbb{R}^2$ không? Nó có chặt không?
2. Một khung chặt có $A = 2$. Khung đối ngẫu của nó là gì?
3. Với một khung có các cận $9$ và $11$, cần bao nhiêu bước của @alg:tfrq-frame để sai số giảm với thừa số $10^{-6}$?
:::
