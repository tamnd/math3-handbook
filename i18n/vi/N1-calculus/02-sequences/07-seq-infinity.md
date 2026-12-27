---
title: Dần tới vô cùng
source: content/N1-calculus/02-sequences/07-seq-infinity.md
source_hash: "a12ed0ea"
translator: agent
reviewed_by: ""
---

Một dãy phân kỳ không có giới hạn, nhưng các dãy phân kỳ có những dáng điệu khác nhau. @fig:seq-divergent-gallery vẽ ba dãy như vậy. Dãy $(-1)^n$ bị chặn và nhảy qua lại giữa hai giá trị. Dãy bằng $n$ khi $n$ chẵn và bằng 0 khi $n$ lẻ không bị chặn, nhưng nó trở về 0 hết lần này đến lần khác. Dãy $\sqrt{n}$ vượt qua mọi độ cao và ở luôn phía trên độ cao đó. Chỉ dãy cuối cùng dần tới vô cùng theo nghĩa dưới đây.

::: figure fig:seq-divergent-gallery {fig=n1-divergent-gallery width=1}
Ba dãy phân kỳ với $n = 1$ đến 20. (a) $(-1)^n$ bị chặn và không có giới hạn. (b) Dãy bằng $n$ khi $n$ chẵn và bằng 0 khi $n$ lẻ không bị chặn, nhưng không dần tới vô cùng. (c) $\sqrt{n}$ dần tới vô cùng: với $M = 3$ (đường chấm chấm), mọi số hạng có $n > 9$ đều nằm trên $M$.
:::

## Định nghĩa

::: definition def:tends-to-infinity (Dần tới vô cùng)
Dãy $(a_n)$ **dần tới vô cùng** nếu với mọi $M \in \mathbb{R}$ có một $N$ sao cho $a_n > M$ với mọi $n \ge N$. Ta viết $a_n \to \infty$ hoặc $\lim_{n \to \infty} a_n = \infty$. Dãy dần tới $-\infty$ nếu $-a_n \to \infty$.
:::

::: lean def:tends-to-infinity
:::

Định nghĩa này có cùng dạng với @def:sequence-limit. Dải $\lvert a_n - L \rvert < \varepsilon$ trở thành nửa đường thẳng $a_n > M$, và người thách đấu giờ chọn một độ cao $M$ thay cho một bề rộng $\varepsilon$. Một dãy dần tới vô cùng thì không bị chặn, nên nó phân kỳ theo @prop:convergent-bounded. Ký hiệu $\lim a_n = \infty$ không biến $\infty$ thành một số thực; nó chỉ là một cách nói ngắn gọn để chỉ ra dãy phân kỳ theo kiểu nào.

::: example ex:seq-infinity-proofs (Chứng minh với độ cao)
1. $\sqrt{n} \to \infty$. Cho $M$, lấy $N > M^2$ (và $N \ge 1$). Với $n \ge N$ và $M \ge 0$, ta có $\sqrt{n} \ge \sqrt{N} > M$; với $M < 0$, mọi số hạng đều nằm trên $M$. Với $M = 3$, $N$ nhỏ nhất là 10, như trong hình (c).
2. $(n^2 + 1)/(n + 5) \to \infty$. Với $n \ge 5$ ta có $n + 5 \le 2n$, nên $(n^2 + 1)/(n + 5) > n^2/(2n) = n/2$. Cho $M$, lấy $N > \max(5, 2M)$.
3. $r^n \to \infty$ với $r > 1$. Chứng minh của @prop:geometric-sequence-limit cho $r^n \ge 1 + nh$ với $h = r - 1$, và số này vượt qua $M$ khi $n > M/h$.
:::

::: pitfall pit:seq-unbounded-not-infinity (Không bị chặn khác với dần tới vô cùng)
Một dãy không bị chặn có số hạng nằm trên mỗi $M$, nhưng chỉ một số số hạng. Dần tới vô cùng đòi hỏi mọi số hạng từ một $N$ nào đó trở đi nằm trên $M$. Dãy ở hình (b) của @fig:seq-divergent-gallery có số hạng nằm trên mọi độ cao, nhưng cũng có vô số số hạng bằng 0. Nó không dần tới vô cùng.
:::

## Quy tắc

::: proposition prop:seq-reciprocal-infinity (Nghịch đảo)
1. Nếu $a_n \to \infty$, thì $1/a_n \to 0$.
2. Nếu $a_n \to 0$ và $a_n > 0$ với mọi $n$, thì $1/a_n \to \infty$.
:::

::: proof
1. Cho $\varepsilon > 0$. Lấy $N$ sao cho $a_n > 1/\varepsilon$ với $n \ge N$. Khi đó $0 < 1/a_n < \varepsilon$ với $n \ge N$.
2. Cho $M > 0$. Lấy $N$ sao cho $\lvert a_n \rvert < 1/M$ với $n \ge N$. Khi đó $0 < a_n < 1/M$, nên $1/a_n > M$ với $n \ge N$. Với $M \le 0$, mọi số hạng $1/a_n$ đều nằm trên $M$.
:::

::: lean prop:seq-reciprocal-infinity
:::

Điều kiện $a_n > 0$ ở phần 2 là cần thiết. Dãy $(-1)^n/n$ dần tới 0, nhưng $1/a_n = (-1)^n n$ nhận cả những giá trị dương lớn lẫn những giá trị âm lớn, và nó không dần tới $\infty$ cũng không dần tới $-\infty$.

::: proposition prop:seq-infinity-rules (Quy tắc cho giới hạn vô cùng)
Cho $a_n \to \infty$.

1. Nếu $(b_n)$ bị chặn dưới, thì $a_n + b_n \to \infty$. Đặc biệt, điều này đúng khi $b_n \to \infty$ hoặc khi $(b_n)$ hội tụ.
2. Nếu có $c > 0$ và $N_0$ sao cho $b_n \ge c$ với $n \ge N_0$, thì $a_n b_n \to \infty$. Đặc biệt, điều này đúng khi $b_n \to b > 0$ hoặc $b_n \to \infty$.
3. Nếu $b_n \ge a_n$ với mọi $n$, thì $b_n \to \infty$.
:::

::: proof
1. Cho $b_n \ge K$ với mọi $n$. Cho $M$, lấy $N$ sao cho $a_n > M - K$ với $n \ge N$. Khi đó $a_n + b_n > M$ với $n \ge N$. Một dãy hội tụ thì bị chặn (@prop:convergent-bounded), và một dãy dần tới vô cùng chỉ có hữu hạn số hạng nhỏ hơn 0, nên trong cả hai trường hợp $(b_n)$ bị chặn dưới.
2. Cho $M > 0$, lấy $N \ge N_0$ sao cho $a_n > M/c$ với $n \ge N$. Khi đó $a_n b_n > (M/c) c = M$. Nếu $b_n \to b > 0$, lấy $\varepsilon = b/2$; kể từ một $N_0$ nào đó ta có $b_n > b/2 = c$.
3. Cho $M$, chỉ số $N$ đúng với $(a_n)$ cũng đúng với $(b_n)$.
:::

::: lean prop:seq-infinity-rules
:::

Không có quy tắc nào cho $\infty - \infty$ hay $0 \cdot \infty$. Với $a_n = n$, các hiệu $(n + c) - n = c$, $n^2 - n$ và $n - n^2$ lần lượt dần tới $c$, tới $\infty$ và tới $-\infty$. Các tích $(1/n) \cdot n^2$, $(1/n^2) \cdot n$ và $(c/n) \cdot n$ lần lượt dần tới $\infty$, tới 0 và tới $c$. Những dạng như vậy gọi là dạng vô định: giới hạn của các thành phần không quyết định giới hạn của kết quả.

::: check chk:seq-infinity
1. Chứng minh từ định nghĩa rằng $n^2 - 10n \to \infty$.
2. Cho một ví dụ với $a_n \to \infty$ và $b_n \to \infty$ sao cho $a_n - b_n$ không có giới hạn, hữu hạn hay vô hạn.
3. (Dùng $\sin$ và $\pi$ như ở phổ thông; Chương 16 định nghĩa chúng.) Dãy $n \sin(n\pi/2)$ có dần tới vô cùng không? Nó có bị chặn không?
:::
