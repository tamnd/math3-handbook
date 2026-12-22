---
title: "Bất đẳng thức Sobolev"
source: content/N11-elliptic-equations/02-sobolev-embeddings/02-esm-sobolev.md
source_hash: "e0d3bf60"
translator: agent
reviewed_by: ""
---

Đạo hàm theo hướng của trục $i$ kiểm soát $u$ trên mỗi đường thẳng song song với trục này. Với $u \in C_c^1(\mathbb{R}^n)$ và $x \in \mathbb{R}^n$, các tích phân từ bên trái và từ bên phải cho
$$ 2 |u(x)| \le \int_{-\infty}^\infty |\partial_i u| \, dx_i , \qquad i = 1, \dots, n . $$ {#eq:esm-lines}
Vế phải không phụ thuộc vào $x_i$. Vậy $|u|$ có $n$ cận, và mỗi cận không phụ thuộc vào một tọa độ. Bổ đề tiếp theo cho biết cách ghép những cận như vậy.

## Thể tích và hình chiếu

Với $x \in \mathbb{R}^n$, gọi $\hat x_i \in \mathbb{R}^{n-1}$ là điểm $x$ khi bỏ đi tọa độ $x_i$.

::: lemma lem:esm-loomis-whitney (Bất đẳng thức Loomis-Whitney)
Cho $n \ge 2$, và cho $f_1, \dots, f_n \colon \mathbb{R}^{n-1} \to [0, \infty]$ đo được. Với quy ước $0 \cdot \infty = 0$,
$$ \int_{\mathbb{R}^n} \prod_{i=1}^n f_i(\hat x_i) \, dx \le \prod_{i=1}^n \Big( \int_{\mathbb{R}^{n-1}} f_i^{\,n-1} \, dy \Big)^{1/(n-1)} . $$ {#eq:esm-loomis-whitney}
Đây là **bất đẳng thức Loomis-Whitney**.
:::

::: proof
Ta quy nạp theo $n$. Với $n = 2$, cả hai vế đều là $\int f_1 \, dy \int f_2 \, dy$ theo định lý Tonelli.

*Bước từ $n$ tới $n + 1$.* Ta cố định tọa độ cuối $t = x_{n+1}$, dùng bổ đề cho $n$, rồi lấy tích phân theo $t$. Viết $x = (x', t)$ với $x' \in \mathbb{R}^n$. Khi đó $f_{n+1}$ là một hàm của $x'$, và với $i \le n$, hàm $f_i(\hat x_i)$ phụ thuộc vào $\hat x'_i$ và $t$. Gọi $F(t)$ là tích phân theo $x' \in \mathbb{R}^n$ của tích các hàm này. Theo bất đẳng thức Hölder với các số mũ $n$ và $n' = \frac{n}{n-1}$
$$ F(t) \le \lVert f_{n+1} \rVert_{L^n(\mathbb{R}^n)} \Big( \int_{\mathbb{R}^n} \prod_{i=1}^n f_i(\hat x'_i, t)^{n'} \, dx' \Big)^{1/n'} . $$
Bổ đề cho $n$ và các hàm $f_i(\cdot, t)^{n'}$ áp dụng được cho tích phân cuối. Vì $n' (n - 1) = n$ và $\frac{1}{n'} \cdot \frac{1}{n-1} = \frac1n$, kết quả là
$$ F(t) \le \lVert f_{n+1} \rVert_{L^n(\mathbb{R}^n)} \prod_{i=1}^n h_i(t)^{1/n} , \qquad h_i(t) = \int_{\mathbb{R}^{n-1}} f_i(y, t)^n \, dy . $$
Bây giờ lấy tích phân theo $t$. Bất đẳng thức Hölder cho $n$ thừa số, mỗi thừa số với số mũ $n$, được suy ra từ trường hợp hai thừa số bằng quy nạp. Nó cho
$$ \int_{\mathbb{R}} \prod_{i=1}^n h_i^{1/n} \, dt \le \prod_{i=1}^n \Big( \int_{\mathbb{R}} h_i \, dt \Big)^{1/n} = \prod_{i=1}^n \lVert f_i \rVert_{L^n(\mathbb{R}^n)} . $$
Đây là @eq:esm-loomis-whitney cho $n + 1$.
:::

Bổ đề này có một ý nghĩa hình học. Cho $E \subset \mathbb{R}^n$ mở và bị chặn, và gọi $E_i$ là *hình chiếu*, hay cái bóng, của nó theo hướng $i$, tức là tập mọi $\hat x_i$ với $x \in E$. Nếu $f_i$ bằng $1$ trên $E_i$ và bằng $0$ ở nơi khác thì tích ít nhất là $1$ trên $E$. Vậy
$$ |E|^{n-1} \le |E_1| \, |E_2| \cdots |E_n| . $$ {#eq:esm-shadows}
Một vật có các hình chiếu nhỏ thì có thể tích nhỏ, như trong @fig:esm-loomis-whitney.

::: figure fig:esm-loomis-whitney {fig=n11-esm-loomis-whitney width=0.75}
Một vật $E$ trong $\mathbb{R}^3$ làm từ bốn hình lập phương đơn vị, và ba hình chiếu của nó trên các bức tường và trên sàn. Mỗi hình chiếu có diện tích $3$. @eq:esm-shadows trở thành $4^2 = 16 \le 3 \cdot 3 \cdot 3 = 27$.
:::

## Bất đẳng thức

::: theorem thm:esm-sobolev (Bất đẳng thức Gagliardo-Nirenberg-Sobolev)
Cho $n \ge 2$ và $1 \le p < n$. Mỗi $u \in W^{1,p}(\mathbb{R}^n)$ đều thuộc $L^{p^*}(\mathbb{R}^n)$, và
$$ \lVert u \rVert_{L^{p^*}(\mathbb{R}^n)} \le K_{n,p} \, \lVert \nabla u \rVert_{L^p(\mathbb{R}^n)} , \qquad K_{n,p} = \frac{1}{2 \sqrt n} \cdot \frac{p (n - 1)}{n - p} . $$ {#eq:esm-sobolev}
Đây là **bất đẳng thức Gagliardo-Nirenberg-Sobolev**.
:::

::: proof
Kế hoạch: với $p = 1$ và $u \in C_c^1(\mathbb{R}^n)$, bổ đề ghép các cận @eq:esm-lines lại. Với $p > 1$, ta dùng trường hợp $p = 1$ cho một lũy thừa của $|u|$. Sau đó ta lấy giới hạn.

*Trường hợp $p = 1$, $u \in C_c^1(\mathbb{R}^n)$.* Ở đây $1^* = \frac{n}{n-1}$. Đặt $g_i(\hat x_i) = \frac12 \int_{\mathbb{R}} |\partial_i u| \, dx_i$. Theo @eq:esm-lines, $|u|^n \le \prod_i g_i$, nên $|u|^{n/(n-1)} \le \prod_i g_i^{1/(n-1)}$. Bổ đề với $f_i = g_i^{1/(n-1)}$ cho
$$ \int_{\mathbb{R}^n} |u|^{n/(n-1)} \, dx \le \prod_{i=1}^n \Big( \int_{\mathbb{R}^{n-1}} g_i \, dy \Big)^{1/(n-1)} = \prod_{i=1}^n \Big( \frac12 \lVert \partial_i u \rVert_{L^1} \Big)^{1/(n-1)} . $$
Ta nâng bất đẳng thức này lên lũy thừa $\frac{n-1}{n}$. Trung bình nhân không vượt quá trung bình cộng, và $\sum_i |\partial_i u| \le \sqrt n \, |\nabla u|$. Vậy
$$ \lVert u \rVert_{L^{n/(n-1)}} \le \frac12 \prod_{i=1}^n \lVert \partial_i u \rVert_{L^1}^{1/n} \le \frac{1}{2n} \sum_{i=1}^n \lVert \partial_i u \rVert_{L^1} \le \frac{1}{2 \sqrt n} \, \lVert \nabla u \rVert_{L^1} . $$

*Trường hợp $1 < p < n$, $u \in C_c^\infty(\mathbb{R}^n)$, $u \ne 0$.* Đặt $s = \frac{p(n-1)}{n-p}$. Khi đó $s > 1$, nên $|t|^s$ thuộc lớp $C^1$, và $v = |u|^s$ thuộc $C_c^1(\mathbb{R}^n)$ với $|\nabla v| = s |u|^{s-1} |\nabla u|$. Áp dụng trường hợp thứ nhất cho $v$ rồi dùng bất đẳng thức Hölder, ta được
$$ \Big( \int |u|^{sn/(n-1)} \, dx \Big)^{(n-1)/n} \le \frac{s}{2 \sqrt n} \int |u|^{s-1} |\nabla u| \, dx \le \frac{s}{2 \sqrt n} \Big( \int |u|^{(s-1) p'} \, dx \Big)^{1/p'} \lVert \nabla u \rVert_{L^p} . $$
Ta đã chọn $s$ sao cho cả hai số mũ của $|u|$ đều bằng $p^*$. Thật vậy, $\frac{sn}{n-1} = \frac{np}{n-p} = p^*$. Ngoài ra $s - 1 = \frac{n(p-1)}{n-p}$, nên $(s - 1) p' = \frac{np}{n-p} = p^*$. Bất đẳng thức trở thành $\lVert u \rVert_{L^{p^*}}^s \le \frac{s}{2\sqrt n} \lVert u \rVert_{L^{p^*}}^{s-1} \lVert \nabla u \rVert_{L^p}$. Vì $0 < \lVert u \rVert_{L^{p^*}} < \infty$, ta có thể chia cho lũy thừa $s - 1$ của nó.

*Lấy giới hạn.* Cho $u \in W^{1,p}(\mathbb{R}^n)$, và lấy các hàm thử $u_j \to u$ trong $W^{1,p}(\mathbb{R}^n)$ (@prop:esb-local-approximation). Bất đẳng thức cho $u_j - u_k$ chứng tỏ $(u_j)$ là một dãy Cauchy trong $L^{p^*}$. Một dãy con hội tụ hầu khắp nơi tới giới hạn của nó trong $L^{p^*}$ và tới $u$, nên hai giới hạn trùng nhau. Bây giờ cho $j \to \infty$ trong bất đẳng thức cho $u_j$.
:::

Bước với $|u|^s$ là mẹo đáng nhớ. Một lũy thừa của $u$ là một hàm mới, và bất đẳng thức dễ cho hàm mới này là một bất đẳng thức mạnh hơn cho $u$. Bất đẳng thức Trudinger trong @sec:esm-limit và phương pháp Moser trong Chương 9 dùng cùng ý tưởng này nhiều lần liên tiếp. Lũy thừa này cũng cho thấy điều gì xảy ra tại $p = n$: ở đó $s = \infty$, và $K_{n,p}$ tiến tới $\infty$ khi $p \to n$.

Hằng số $K_{n,p}$ được cho tường minh, nhưng nó không phải là hằng số tốt nhất. Với $n = 3$ và $p = 2$, nó là $\frac{2}{\sqrt 3} = 1.155$. @sec:esm-best-constant tìm ra hằng số tốt nhất $0.427$.

## Các số mũ ở giữa

Một hàm thuộc $L^a \cap L^b$ thì thuộc mọi không gian ở giữa. Cho $1 \le a < q < b \le \infty$ và $\frac1q = \frac\theta a + \frac{1-\theta}{b}$ với $0 < \theta < 1$. Khi đó
$$ \lVert u \rVert_{L^q} \le \lVert u \rVert_{L^a}^\theta \, \lVert u \rVert_{L^b}^{1-\theta} . $$ {#eq:esm-between}
Với $b < \infty$, đây là bất đẳng thức Hölder cho $|u|^q = |u|^{\theta q} |u|^{(1-\theta) q}$ với các số mũ $\frac{a}{\theta q}$ và $\frac{b}{(1-\theta) q}$, có tổng các nghịch đảo bằng $1$. Với $b = \infty$, ta có $|u|^q \le |u|^a \, \lVert u \rVert_{L^\infty}^{q-a}$ hầu khắp nơi.

Vậy $W^{1,p}(\mathbb{R}^n) \subset L^q(\mathbb{R}^n)$ với mọi $p \le q \le p^*$, và đây là tất cả các số mũ mà phép thay đổi tỉ lệ cho phép.

::: example ex:esm-h1-space (Giữa năng lượng và khối lượng)
Cho $n = 3$, $p = 2$ và $q = 4$. Từ $\frac14 = \frac\theta2 + \frac{1-\theta}{6}$ ta được $\theta = \frac14$. Vậy với $u \in H^1(\mathbb{R}^3)$
$$ \lVert u \rVert_{L^4} \le \lVert u \rVert_{L^2}^{1/4} \lVert u \rVert_{L^6}^{3/4} \le K_{3,2}^{3/4} \, \lVert u \rVert_{L^2}^{1/4} \lVert \nabla u \rVert_{L^2}^{3/4} . $$
Trong mặt phẳng, các số mũ tương ứng là $\frac12$ và $\frac12$ theo @eq:esb-ladyzhenskaya. Với các phương trình Navier-Stokes, các số mũ trong mặt phẳng đủ tốt để chứng minh rằng nghiệm yếu là duy nhất, còn các số mũ trong không gian ba chiều không đủ cho chứng minh này.
:::

::: check chk:esm-sobolev
Trong chứng minh khi $p > 1$, ta chia cho $\lVert u \rVert_{L^{p^*}}^{s-1}$. Vì sao số này hữu hạn? Chứng minh sẽ hỏng ở đâu với hàm hằng $u = 1$?
:::
