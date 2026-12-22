---
title: "Bổ đề Landau"
source: content/T3-analytic-number-theory/01-dirichlet-series/06-ands-landau.md
source_hash: "6e391cfe"
translator: agent
reviewed_by: ""
---

Một chuỗi lũy thừa có một điểm kỳ dị trên đường tròn bao quanh đĩa hội tụ của nó. Với chuỗi Dirichlet, điều này sai. Chuỗi đan dấu @eq:ands-alternating chỉ hội tụ với $\sigma > 0$. Nhưng hàm $(1 - 2^{1 - s}) \zeta(s)$ của nó chỉnh hình trên toàn mặt phẳng, theo @eq:gz-eta và @thm:gz-functional-equation: không điểm của thừa số thứ nhất tại 1 triệt tiêu cực điểm. Vậy không có điểm nào chặn hàm lại, thế mà chuỗi vẫn phân kỳ với $\sigma < 0$.

@fig:ands-landau so sánh hàm này với $\zeta(\sigma)$, hàm có một cực điểm ở mép nửa mặt phẳng của nó.

::: figure fig:ands-landau {fig=t3-ands-landau width=1}
(a) Hàm $\zeta(\sigma)$ với $\sigma > 1$ thực. Nó không bị chặn gần $\sigma = 1$, hoành độ của chuỗi (nét đứt). (b) Hàm của chuỗi đan dấu. Chuỗi phân kỳ với $\sigma < 0$ (phần đường cong vẽ bằng nét chấm), nhưng hàm trơn tại $0$ và tại $1$.
:::

Năm 1905 Landau chứng minh rằng chính các dấu tạo nên sự khác biệt. Cho $F$ chỉnh hình với $\sigma > \sigma_c$. Ta nói $F$ chính quy tại điểm $\sigma_c$ nếu có một hàm chỉnh hình trên một đĩa quanh $\sigma_c$ mà bằng $F$ trong phần $\sigma > \sigma_c$ của đĩa. Nếu không, $F$ có một điểm kỳ dị tại $\sigma_c$.

::: theorem thm:ands-landau (Bổ đề Landau)
Cho $F(s) = \sum a_n n^{-s}$ có hoành độ hội tụ hữu hạn $\sigma_c$, và giả sử $a_n$ là số thực và $a_n \ge 0$ với mọi $n$ đủ lớn. Khi đó $F$ có một điểm kỳ dị tại điểm thực $s = \sigma_c$.
:::

Kế hoạch: nếu $F$ chính quy tại $\sigma_c$, thì một chuỗi Taylor có tâm ở bên phải hội tụ cả ở một đoạn ngắn bên trái $\sigma_c$. Mọi số hạng của nó đều $\ge 0$, nên ta có thể sắp xếp lại nó thành chuỗi Dirichlet.

::: proof
Tổng của một số hữu hạn số hạng $a_n n^{-s}$ là một hàm chỉnh hình trên $\mathbb{C}$. Bỏ các số hạng này đi, chuỗi vẫn có cùng $\sigma_c$. Vậy ta có thể giả sử $a_n \ge 0$ với mọi $n$.

Giả sử $F$ chính quy tại $\sigma_c$. Khi đó $F$ thác triển thành một hàm chỉnh hình trên tập mở $U$ gồm nửa mặt phẳng $\sigma > \sigma_c$ và một đĩa tâm $\sigma_c$. Đặt $b = \sigma_c + 1$. Đĩa đóng $\lvert s - b \rvert \le 1$ chỉ chạm đường thẳng $\sigma = \sigma_c$ tại $\sigma_c$, nên nó nằm trong $U$. Nó compact, nên có một $\delta > 0$ sao cho đĩa $\lvert s - b \rvert < 1 + 2\delta$ cũng nằm trong $U$. Theo @thm:cif-analytic, chuỗi Taylor tại $b$ hội tụ tới $F$ trong đĩa này. Với @thm:ands-convergence, giá trị của nó tại điểm thực $c = b - 1 - \delta = \sigma_c - \delta$ là
$$ F(c) = \sum_{k = 0}^\infty \frac{F^{(k)}(b)}{k!} (c - b)^k = \sum_{k = 0}^\infty \frac{(b - c)^k}{k!} \sum_{n = 1}^\infty \frac{(\log n)^k a_n}{n^b} . $$ {#eq:ands-landau-taylor}
Các thừa số $(-1)^k$ triệt tiêu nhau, nên mọi số hạng của tổng kép đều $\ge 0$. Với mọi $N$ và $K$ ta có
$$ \sum_{n \le N} \frac{a_n}{n^b} \sum_{k \le K} \frac{(b - c)^k (\log n)^k}{k!} = \sum_{k \le K} \frac{(b - c)^k}{k!} \sum_{n \le N} \frac{(\log n)^k a_n}{n^b} \le F(c) , $$
vì ta chỉ bỏ đi các số hạng $\ge 0$. Cố định $N$ và cho $K \to \infty$. Tổng bên trong ở vế trái tiến tới $e^{(b - c) \log n} = n^{b - c}$, nên $\sum_{n \le N} a_n n^{-c} \le F(c)$ với mỗi $N$. Các tổng riêng có các số hạng $\ge 0$ và bị chặn, nên chuỗi hội tụ tại $c < \sigma_c$. Điều này mâu thuẫn với định nghĩa của $\sigma_c$.
:::

Đây là **bổ đề Landau**.

::: remark rem:ands-landau-use
Trong thực tế, bạn dùng bổ đề ở dạng sau. Cho $a_n \ge 0$ với mọi $n$ đủ lớn, cho chuỗi hội tụ ở đâu đó, và cho $F$ thác triển thành một hàm chỉnh hình tại mỗi điểm của nửa đường thẳng thực $\sigma > \beta$. Khi đó $\sigma_c \le \beta$, nên $F$ chỉnh hình với $\sigma > \beta$, kể cả tại các điểm phức.
:::

## Dạng cho tích phân

Công thức tích phân @eq:ands-integral-formula có các tổng $A(x)$ thay cho các hệ số. Một bổ đề cho các tích phân như vậy còn có ích hơn, vì $A(x)$ có thể giữ một dấu trong khi các $a_n$ thì không. Với $s$ thực, hiểu $\int_1^\infty A(x) x^{-s - 1}\, dx$ là một tích phân Riemann suy rộng. Nếu $A(x)$ giữ một dấu với $x \ge x_0$, thì sự hội tụ tại $s$ kéo theo sự hội tụ tại mọi số thực lớn hơn. Cận dưới đúng của các $s$ thực mà tại đó tích phân hội tụ là hoành độ hội tụ của tích phân.

::: corollary cor:ands-landau-integral (Bổ đề Landau cho tích phân)
Cho $A \colon [1, \infty) \to \mathbb{R}$ khả tích Riemann trên mỗi khoảng bị chặn, và giả sử có một $x_0 \ge 1$ sao cho $A(x) \ge 0$ với mọi $x \ge x_0$, hoặc $A(x) \le 0$ với mọi $x \ge x_0$. Cho tích phân $I(s) = \int_1^\infty A(x) x^{-s - 1}\, dx$ có hoành độ hội tụ hữu hạn $\beta$. Khi đó $I$ chỉnh hình với $\sigma > \beta$, và nó có một điểm kỳ dị tại $s = \beta$.
:::

::: proof
Cho $A(x) \ge 0$ với $x \ge x_0$; nếu không, hãy lấy $-A$. Trên một khoảng bị chặn $[u, v]$, hàm $A$ bị chặn, và $x^{-s} = \sum_k \frac{(-s \log x)^k}{k!}$ hội tụ đều theo $x$. Vậy
$$ \int_u^v \frac{A(x)}{x^{s + 1}}\, dx = \sum_{k = 0}^\infty \frac{(-s)^k}{k!} \int_u^v \frac{A(x) (\log x)^k}{x}\, dx $$
là một chuỗi lũy thừa theo $s$ hội tụ với mọi $s$, và nó là một hàm nguyên. Điều này đúng cho $[1, x_0]$, nơi $A$ có thể nhận cả hai dấu. Vậy ta có thể bỏ phần này đi và viết $I$ cho tích phân từ $x_0$.

Cho $\sigma_1 > \beta$. Với $\sigma \ge \sigma_1$ và $v > u \ge x_0$, tích phân từ $u$ tới $v$ có giá trị tuyệt đối không vượt quá $\int_u^\infty A(x) x^{-\sigma_1 - 1}\, dx$, và đại lượng này tiến tới 0 khi $u \to \infty$. Vậy các hàm nguyên $\int_{x_0}^v A(x) x^{-s - 1}\, dx$ hội tụ đều với $\sigma \ge \sigma_1$. Theo @thm:cif-weierstrass, $I$ chỉnh hình với $\sigma > \beta$, và $I^{(k)}(s) = \int_{x_0}^\infty A(x) (-\log x)^k x^{-s - 1}\, dx$.

Bây giờ giả sử $I$ chính quy tại $\beta$. Như trong chứng minh của @thm:ands-landau, với $b = \beta + 1$ có một $\delta > 0$ sao cho chuỗi Taylor của $I$ tại $b$ hội tụ tại $c = \beta - \delta$. Với mỗi $v > x_0$
$$ \int_{x_0}^v \frac{A(x)}{x^{c + 1}}\, dx = \sum_{k = 0}^\infty \frac{(b - c)^k}{k!} \int_{x_0}^v \frac{A(x) (\log x)^k}{x^{b + 1}}\, dx \le \sum_{k = 0}^\infty \frac{(b - c)^k}{k!}\, (-1)^k I^{(k)}(b) = I(c) , $$
trong đó đẳng thức đầu tiên là chuỗi của hàm mũ cho $x^{b - c}$ trên một khoảng bị chặn, và bất đẳng thức đúng vì $A(x) (\log x)^k \ge 0$. Vậy tích phân trên $[x_0, v]$ bị chặn khi $v \to \infty$, và nó tăng theo $v$. Nó hội tụ tại $c < \beta$, và điều này vô lý.
:::

Chương 7 dùng hệ quả này cho $A(x) = \psi(x) - x \pm c \sqrt x$. Nếu $A(x)$ giữ một dấu với $x$ đủ lớn, thì $\zeta(s)$ không thể có không điểm nào với $\sigma > \frac12$.

::: check chk:ands-landau
1. Hàm $\frac{\zeta(2s)}{\zeta(s)}$ của $\lambda(n)$ chỉnh hình tại $s = 1$. Bổ đề Landau có cho bạn biết điều gì về chuỗi này không?
2. Cho $a_n \ge 0$, và cho $F$ là một hàm nguyên. $\sigma_c$ bằng bao nhiêu?
3. Chứng minh của @thm:ands-landau dùng tính hữu hạn của $\sigma_c$ ở đâu?
:::
