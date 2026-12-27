---
title: "Bài tập"
source: content/F13-proof-theory/05-provably-total/exercises.md
source_hash: "5ede8b1f"
translator: agent
reviewed_by: ""
---

::: exercise exr:ptot-f-two-six {level=1}
Tính $F_2(6)$ từ định nghĩa, dưới dạng một chuỗi bảy lần áp dụng $F_1$. Sau đó tính $F_{\omega + 1}(0)$ và $F_\omega(1)$.
:::

::: exercise exr:ptot-formulas {level=1}
Chỉ ra $F_1(n) = 2n + 1$ từ định nghĩa. Sau đó chỉ ra bằng quy nạp rằng $F_1^{(k)}(n) = 2^k (n + 1) - 1$ với mọi $k$, và kết luận rằng $F_2(n) = 2^{n + 1}(n + 1) - 1$.
:::

::: exercise exr:ptot-hardy-small {level=1}
Viết ra các bước giới hạn của đường đi cho $H_{\omega \cdot 2}(3)$, và nói điều gì xảy ra giữa các bước ấy. Ta được giá trị nào, và đường đi có bao nhiêu bước?
:::

::: exercise exr:ptot-self-power {level=1}
Đặt $s(n) = n^n$, với $s(0) = 1$. Tìm $\alpha$ nhỏ nhất sao cho $F_\alpha$ trội hơn $s$. Từ $n$ nào trở đi thì $F_\alpha(n) > s(n)$? Với những $n$ nào thì $s(n) > F_2(n)$?
:::

::: exercise exr:ptot-tower {level=2}
Đặt $t(0) = 1$ và $t(n + 1) = 2^{t(n)}$.

1. Chỉ ra rằng $F_3(n) > t(n)$ với mọi $n \ge 0$ trừ đúng một số, và tìm ngoại lệ ấy. Với các số còn lại, hãy chỉ ra cận mạnh hơn $F_3(n) \ge t(n + 1)$.
2. Chỉ ra rằng $t(n) > F_2(n)$ với mọi $n \ge 4$.
:::

::: exercise exr:ptot-composition {level=2}

1. Cho $f$ và $g$ là các hàm toàn phần chứng minh được của một lý thuyết $T$ chứa $\mathsf{PRA}$. Chỉ ra rằng $x \mapsto f(g(x))$ là toàn phần chứng minh được trong $T$.
2. Cho $f$ là một hàm toàn phần chứng minh được trong $\mathsf{PA}$. Chỉ ra rằng hàm $h$ có $h(0) = 1$ và $h(n + 1) = f(h(n))$ là toàn phần chứng minh được trong $\mathsf{PA}$. Bạn dùng quy nạp cho công thức nào?
:::

::: exercise exr:ptot-two-programs {level=2}
Hàm $q(x) = x^2$ là toàn phần chứng minh được trong $\mathsf{PRA}$. Chương trình của @prop:ptot-other-program tính hàm này, và $\mathsf{PA}$ không tin chương trình ấy vì các chứng minh của $0 = 1$. Tìm một chương trình khác cho $q$ mà $\mathsf{PA}$ không chứng minh là toàn phần. Chương trình này không được kiểm tra chứng minh nào.
:::

::: exercise exr:ptot-n-iterations {level=2}
Nhiều cuốn sách lặp lại $n$ lần chứ không phải $n + 1$ lần. Đặt
$$ G_0(n) = n + 1 , \qquad G_{k + 1}(n) = G_k^{(n)}(n) . $$

1. Tìm các công thức cho $G_1$ và $G_2$, và tính $G_3(0)$, $G_3(1)$ và $G_3(2)$. Với $k \le 2$, hai số $G_k(n)$ và $F_k(n)$ khác nhau tại những $k$ nào và những $n \le 2$ nào?
2. Chỉ ra rằng $G_k(n + 1) = F_k(n) + 1$ với mọi $k$ và $n$. Tính $F_3(1)$ từ đó.
3. Tiếp tục các hàm $G$ đến $\omega$. Bạn cần dãy cơ bản nào của $\omega$ để công thức của phần 2 cũng đúng với $\omega$?
:::

::: exercise exr:ptot-other-omega {level=2}
Cho $h \colon \mathbb{N} \to \mathbb{N}$ là một hàm tăng ngặt. Lấy $\omega[n] = h(n)$ làm dãy cơ bản của $\omega$, và gọi $F^h(n) = F_{h(n)}(n)$ là hàm mới tại vị trí $\omega$.

1. Chỉ ra rằng $F^h$ tăng ngặt.
2. Cho $f \colon \mathbb{N} \to \mathbb{N}$ là một hàm bất kỳ. Chỉ ra rằng có một $h$ sao cho $F^h(n) > f(n)$ với mọi $n \ge 1$. Điều gì xảy ra tại $n = 0$?
3. Lấy hàm $F_{\varepsilon_0}$ làm $f$. Chỉ ra rằng có một hàm tính được $h$ cho hàm này. Điều này nói gì về những câu như “hàm này tăng như $F_\omega$”?
:::

::: exercise exr:ptot-hardy-increasing {level=2}

1. Viết chi tiết chứng minh của phần 1 và phần 2 của @lem:ptot-hardy-monotone cho một mã giới hạn $\alpha$. Nói rõ bạn dùng giả thiết quy nạp cho những mã nào.
2. Tìm mọi $n$ có $H_5(n) \le H_\omega(n)$ và mọi $n$ có $H_5(n) < H_\omega(n)$. So sánh với phần 3 của bổ đề.
:::

::: exercise exr:ptot-walk-omega-two {level=2}
Đặt $g(x) = x + 1$.

1. Chỉ ra rằng dãy có kiểm soát dài nhất từ $\omega \cdot 2$ đối với $g$ và $n \ge 1$ có độ dài $3n + 2$.
2. Chỉ ra rằng dãy dài nhất từ $\omega \cdot 3$ có độ dài $7n - 6$ nếu $n \ge 3$.
3. Dùng phần 2 để tìm dãy dài nhất từ $\omega^2$ cho $n = 5$.
:::

::: exercise exr:ptot-slow-function {level=2}
Gọi $f(x)$ là số $y$ nhỏ nhất có $F_{\varepsilon_0}(y) > x$.

1. Tính $f(0)$ và $f(1)$. Có bao nhiêu $x$ sao cho $f(x) = 1$? Chỉ ra rằng $f$ không bị chặn.
2. Chương trình đầu tiên mà người ta viết cho $f$ tính trọn vẹn các giá trị $F_{\varepsilon_0}(0), F_{\varepsilon_0}(1), \dots$, hết giá trị này đến giá trị khác, cho đến khi một giá trị lớn hơn $x$. Nó in ra vị trí của giá trị này. Chỉ ra rằng $\mathsf{PA}$ không chứng minh chương trình này là toàn phần.
:::

::: exercise exr:ptot-controlled-code {level=2 compute=true}
Viết một chương trình tính độ dài của dãy có kiểm soát dài nhất với $g(x) = x + 1$, hoặc dùng hàm `Longest` của `examples/F13/fastgrowing`. Tính các độ dài từ mọi mã có chuẩn nhiều nhất bằng 5, cho $n = 0, 1, 2, 3$ và với giới hạn 5000. Với mỗi $n$, bạn tìm thấy bao nhiêu độ dài khác nhau? Giải thích vì sao mọi mã từ 2 trở đi có cùng một độ dài khi $n = 0$.
:::

::: exercise exr:ptot-lean-values {level=2 lean=true}
Định nghĩa trong Lean các hàm $F_k$ với các số tự nhiên $k$, có $n + 1$ lần lặp, và các hàm $G_k$ của @exr:ptot-n-iterations. Hãy để Lean kiểm tra $F_2(5) = 383$ và $F_3(1) = 2047$. Sau đó chứng minh $F_1(n) = 2n + 1$ và $G_k(n + 1) = F_k(n) + 1$ với mọi $k$ và $n$.
:::

::: exercise exr:ptot-inverse {level=3}
Gọi $f$ là hàm của @exr:ptot-slow-function. Ta chỉ ra rằng $f$ đệ quy nguyên thủy.

1. Cố định một số $c$. Với một mã $a$, gọi $v(a)$ là số có được khi ta viết $c$ vào chỗ của mỗi $\omega$ trong $a$. Giả sử $(a, m)$ chuyển sang $(a', m')$ bằng một bước @eq:ptot-hardy-step, với $a \ne 0$ và $m + 1 < c$. Chỉ ra rằng $v(a') < v(a)$.
2. Chỉ ra rằng quan hệ “$F_{\varepsilon_0}(y) > x$” đệ quy nguyên thủy.
3. Kết luận rằng $f$ đệ quy nguyên thủy. Hàm $f$ có phải là toàn phần chứng minh được trong $\mathsf{PA}$ không? So sánh với @exr:ptot-slow-function.
:::

::: exercise exr:ptot-each-value {level=3}
Với mỗi $n$ cố định, $\mathsf{PA}$ chứng minh rằng $F_{\varepsilon_0}(n)$ tồn tại, tức là chứng minh $\exists i \; \operatorname{cd}(\hat{\omega}^{e_n}, n, i) = 0$ với các số hạng số thay cho $n$ và $e_n$.

1. Đưa ra một chứng minh viết ra toàn bộ phép tính. Chỉ ra rằng nó có nhiều hơn $F_{\varepsilon_0}(n) - n$ dòng, nếu mỗi bước của đường đi cần một dòng.
2. Đưa ra một chứng minh khác, có độ dài là một hàm đệ quy nguyên thủy của $n$.
3. Lý thuyết $\mathsf{PA}$ chứng minh rằng với mỗi $n$ có một chứng minh như vậy. Để đi đến câu $\forall n \, \exists i \; \operatorname{cd}(\hat{\omega}^{e_n}, n, i) = 0$, trong $\mathsf{PA}$ còn thiếu bước nào?
:::

::: exercise exr:ptot-pi-one {level=3}
Cho $B = \forall z \, C(z)$ là một câu đúng, trong đó $C(z)$ là một công thức không có lượng từ của $\mathsf{PRA}$. Cho $T$ là $\mathsf{PA}$ với tiên đề $B$.

1. Chỉ ra rằng $T$ và $\mathsf{PA}$ có cùng các hàm toàn phần chứng minh được. (Hãy nghĩ đến một chương trình tìm kiếm hai thứ.)
2. Có chương trình nào của $F_{\varepsilon_0}$ mà $\mathsf{PA}$ với tiên đề $\mathrm{Con}_{\mathsf{PA}}$ chứng minh là toàn phần không?
3. Đưa ra một chương trình mà $T$ chứng minh là toàn phần còn $\mathsf{PA}$ thì không, với $B = \mathrm{Con}_{\mathsf{PA}}$.
4. Lập luận dùng việc $B$ đúng ở chỗ nào?
:::

::: exercise exr:ptot-one-program {level=3}
Cố định một chương trình $e$ và một đầu vào $x$. Gọi $A$ là câu $\exists s \, \mathrm{Run}(\bar{e}, \bar{x}, s)$ của $\mathsf{PRA}$. Câu này nói rằng “$e$ dừng trên $x$”. Trong $\mathsf{PA}$, câu này được hiểu là bản dịch của nó. Với hai số này, nguyên lý phản xạ nói $\Box_{\mathsf{PA}} A \rightarrow A$, sai khác một phép tương đương trong $\mathsf{PRA}$. Định lý Löb (@thm:ginc-lob) nói rằng nếu $\mathsf{PA} \vdash \Box_{\mathsf{PA}} A \rightarrow A$ thì $\mathsf{PA} \vdash A$.

1. Chỉ ra rằng $\mathsf{PA}$ chứng minh $\Box_{\mathsf{PA}} A \rightarrow A$ khi và chỉ khi $e$ dừng trên $x$.
2. Từ phần 1, suy ra phần 3 của @prop:ptot-beyond-consistency.
:::

::: exercise exr:ptot-totality-consistency {level=4 source=freund2021}
Cho $T$ là $\mathsf{PA}$ với tiên đề $\forall n \, \exists i \; \operatorname{cd}(\hat{\omega}^{e_n}, n, i) = 0$, tiên đề này nói rằng $F_{\varepsilon_0}$ là toàn phần. Mục tiêu là $T \vdash \mathrm{Rfn}_{\mathsf{PA}}$, và do đó $T \vdash \mathrm{Con}_{\mathsf{PA}}$. Trong bài tập này, mọi phép quy nạp phải là phép quy nạp của $\mathsf{PA}$. Không có phép quy nạp nào theo số thứ tự.

1. Với các mã giới hạn $\lambda$ và với mọi số $p$ và $k \le m$, chỉ ra $\lambda[m] \to_p \lambda[k]$.
2. Cho $k \le m$ và $a \to_k b$, và giả sử đường đi Hardy từ $(a, m)$ đến mã 0 trong vòng $i$ bước, với giá trị $y$. Chỉ ra bằng quy nạp theo $i$: *đường đi từ $(b, k)$ đến 0 trong vòng $i$ bước, và giá trị của nó nhiều nhất bằng $y$.*
3. Kết luận rằng $T$ chứng minh $D(a)$ cho mọi mã $a$, bằng một chứng minh chung. Công thức $D$ là công thức của @eq:ptot-ends.
4. Đọc lại chứng minh của @thm:ptot-controlled trong $T$, cho một $g$ cố định và một dãy mã mà một ký hiệu hàm $f$ mô tả. Phép quy nạp nào chỉ ra rằng độ dài nhiều nhất bằng $H_{\hat{\alpha}}(q(n))$? Bạn có thể dùng việc $\mathsf{PA}$ chứng minh @eq:ptot-choice-of-k cho một $g$ cố định và một $k$ thích hợp.
5. Áp dụng điều này cho đường đi sai trong phần 3 của @prop:ptot-reflection.
:::
