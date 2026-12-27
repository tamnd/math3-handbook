---
title: "Có thể đi ngược lại không?"
source: content/N23-special-functions-asymptotics-approximation/04-tauberian-theorems/01-taub-opening.md
source_hash: "72c7ad77"
translator: agent
reviewed_by: ""
---

## Những giới hạn không phải là tổng

Cho $a_0, a_1, a_2, \dots$ là các số phức với các tổng riêng $s_n = a_0 + \dots + a_n$. Có hai cách cổ điển để gán một giá trị cho $\sum a_n$ khi các tổng riêng không hội tụ. Cách thứ nhất là lấy giới hạn của các [[cesaro-mean|trung bình cộng]]
$$ \sigma_n = \frac{s_0 + s_1 + \dots + s_n}{n + 1} . $$
Nếu $\sigma_n \to s$ thì chuỗi *khả tổng (C, 1)* với tổng $s$. Cách thứ hai là lấy giới hạn của các [[abel-mean|trung bình Abel]] $f(x) = \sum_{n \ge 0} a_n x^n$ khi $x \to 1-$. Ta luôn giả sử rằng chuỗi lũy thừa này hội tụ với $0 \le x < 1$. Nếu $f(x) \to s$ thì chuỗi *khả tổng Abel* với tổng $s$.

Mỗi bước trong dãy suy luận sau là một định lý, với cùng một giá trị $s$:
$$ \sum_{n=0}^\infty a_n = s \quad \Longrightarrow \quad \text{khả tổng (C, 1) với tổng } s \quad \Longrightarrow \quad \text{khả tổng Abel với tổng } s . $$
Bước thứ hai là @prop:fejr-cesaro-abel. Hai bước gộp lại là định lý Abel (@thm:abel). Không bước nào có chiều đảo đúng. Với $a_n = (-1)^n$, các tổng riêng là $1, 0, 1, 0, \dots$, các trung bình $\sigma_n$ tiến tới $\frac12$, và $f(x) = \frac{1}{1 + x} \to \frac12$. Với $a_n = (-1)^n n$, các trung bình Abel tiến tới $-\frac14$, còn các số $\sigma_n$ không hội tụ (@exr:fejr-abel-not-cesaro).

Nhưng một chuỗi dao động vì lý do này phải có các số hạng lớn. @fig:taub-two-ways cho thấy điều mà ta sẽ chứng minh. Nếu các số hạng không quá âm, theo nghĩa là $n a_n \ge -C$ với một hằng số $C$, thì mọi mũi tên đều đảo ngược được. Như vậy một giới hạn của các trung bình Abel, vốn phụ thuộc vào tất cả các số hạng cùng một lúc, lại nói rằng từng tổng riêng có chỉ số lớn đều gần $s$.

::: figure fig:taub-two-ways {fig=n23-taub-two-ways width=0.85}
Sự hội tụ, tính khả tổng theo trung bình cộng và tính khả tổng Abel. Các mũi tên sang phải đúng với mọi chuỗi. Các mũi tên nét đứt sang trái cần một điều kiện. Ở đây các $a_n$ là số thực, và ta giả sử $n a_n \ge -C$ với mọi $n \ge 1$, với cùng một hằng số $C$.
:::

## Các số nguyên tố

Bài toán thứ hai là bài toán của @eq:taub-factorial-mean. Hàm $\psi(x) = \sum_{n \le x} \Lambda(n)$ là một hàm bậc thang khó tính, còn trung bình $\frac1x \sum_{n \le x} \psi(x/n)$ bằng $\ln x - 1$ với một sai số nhỏ. Ta muốn biết độ lớn của $\psi(x)$.

Nếu $\psi(x)/x$ có giới hạn $c$ thì @eq:taub-factorial-mean cho $c = 1$ (@chk:taub-opening). Nhưng giới hạn đó có tồn tại không? Năm 1852, Chebyshev dùng các giai thừa và tìm ra rằng với $x$ lớn, $\psi(x)/x$ luôn ở giữa hai số dương gần 1 [@chebyshev1852]. Kết quả này không trả lời câu hỏi. Những chứng minh đầu tiên cho sự tồn tại của giới hạn ra đời năm 1896, của Hadamard và của de la Vallée Poussin [@hadamard1896; @vallee1896].

## Cả hai trung bình đều là tích chập

Bây giờ ta viết hai bài toán dưới cùng một dạng. Đặt $s(y) = \sum_{0 \le n \le y} a_n$ với $y > 0$. Với $t > 0$ ta có $e^{-n/t} = \frac1t \int_n^\infty e^{-y/t} \, dy$, nên
$$ \sum_{n=0}^\infty a_n e^{-n/t} = \frac1t \int_0^\infty s(y) e^{-y/t} \, dy . $$ {#eq:taub-abel-integral}
Phép đổi thứ tự được phép theo @thm:fub-fubini, vì $\sum |a_n| e^{-n/t} < \infty$ ở bên trong khoảng hội tụ. Vế trái là trung bình Abel $f(e^{-1/t})$. Trọng $\frac1t e^{-y/t}$ chỉ phụ thuộc vào thương $y/t$, nếu không kể thừa số $\frac1t$. Các thương trở thành các hiệu khi ta lấy lôgarit. Ta đặt $t = e^x$ và $y = e^u$, và được
$$ f(e^{-1/t}) = \int_{\mathbb{R}} k(x - u) h(u) \, du = (k * h)(x) , \qquad h(u) = s(e^u) , \quad k(v) = e^{-v} \exp(-e^{-v}) . $$ {#eq:taub-abel-convolution}

Trung bình của $\psi$ có cùng dạng, với một tổng ở vị trí của tích phân. Với $h(u) = e^{-u} \psi(e^u)$ và $x = e^u$,
$$ \frac1x \sum_{n \le x} \psi \Big( \frac xn \Big) = \sum_{n \ge 1} \frac1n \, h(u - \ln n) . $$
Trong @sec:taub-prime, ta lấy tích phân của tổng này thêm một lần nữa, và khi đó ta được một tích chập $k * h$ với $k$ là một hàm.

Vậy trong cả hai bài toán, ta biết giới hạn của $(k * h)(x)$ khi $x \to \infty$, và ta muốn tìm giới hạn của $h$. Có hai trở ngại.

- Nhân có thể làm mất thông tin. Cho $k \in L^1(\mathbb{R})$ có biến đổi $\hat k$ bằng 0 tại một điểm $\xi_0$. Khi đó hàm $h(x) = e^{2\pi i x \xi_0}$ thỏa mãn $k * h = \hat k(\xi_0) h = 0$. Với $\xi_0 \ne 0$, hàm $h$ này không có giới hạn. Với $\xi_0 = 0$, hàm $h$ là hằng số, và $k * h = 0$ không cho ta biết đó là hằng số nào. Định lý Wiener nói rằng một nhân trong $L^1(\mathbb{R})$ chỉ có thể làm mất thông tin về các hàm bị chặn qua các không điểm của $\hat k$, và không có cách nào khác.
- Một trung bình không nhìn thấy một đỉnh hẹp. Ngay cả khi mọi trung bình của $h$ tiến tới $c$, hàm $h$ vẫn có thể có những đỉnh ngày càng hẹp. Vì vậy ta cần một điều kiện đối với $h$, và điều kiện thích hợp nói rằng $h$ không thể đi xuống nhanh.

Chương này xét các chuỗi lũy thừa trước, trong @sec:taub-tauber và @sec:taub-karamata, bằng các đa thức và không dùng biến đổi Fourier. Kết quả là định lý của Hardy và Littlewood (@thm:taub-hardy-littlewood). Tiếp theo là phép chia cho $\hat k$ trong @sec:taub-division và định lý Wiener trong @sec:taub-wiener. Các mục cuối dùng định lý này: một lần nữa cho các chuỗi lũy thừa, rồi cho định lý số nguyên tố, và cho các chuỗi Dirichlet có một cực điểm.

::: check chk:taub-opening
1. Giả sử $\psi(x)/x \to c$ khi $x \to \infty$. Dùng @eq:taub-factorial-mean để chỉ ra rằng $c = 1$.
2. Đặt $h(u) = s(e^u)$. Viết trung bình $\frac1t \int_0^t s(y) \, dy$ dưới dạng $(k * h)(\ln t)$, và cho biết $k$.
3. Đặt $a_n = (-1)^n$ với $n \ge 0$. Với những hằng số $C$ nào thì $n a_n \ge -C$ đúng với mọi $n \ge 1$?
:::
