---
title: Ba kiểu hội tụ
source: content/P1-probability/10-laws-of-large-numbers/01-lln-modes.md
source_hash: "39803435"
translator: agent
reviewed_by: ""
---

Một dãy số $a_n$ hội tụ về $a$ khi $|a_n - a|$ trở nên nhỏ và giữ nguyên nhỏ. Một dãy biến ngẫu nhiên $X_n$ là một dãy hàm trên $\Omega$, và với mỗi kết quả $\omega$ ta được một dãy số $X_n(\omega)$. Ta có thể đòi hỏi $X_n(\omega) \to X(\omega)$ với mọi $\omega$. Với việc tung đồng xu, đòi hỏi này quá nhiều. Kết quả “toàn mặt sấp” nằm trong $\Omega$, và với nó tỉ lệ mặt ngửa bằng 0 với mọi $n$. Vậy tỉ lệ mặt ngửa không hội tụ về $\frac12$ tại mọi kết quả. Nó hội tụ tại hầu hết các kết quả, theo một nghĩa mà ta phải làm cho chính xác. Lý thuyết xác suất dùng ba kiểu hội tụ, và mục này định nghĩa chúng.

## Hội tụ theo xác suất

Kiểu thứ nhất đòi hỏi một sai số lớn là ít có khả năng xảy ra với mỗi $n$ lớn.

::: definition def:convergence-in-probability (Hội tụ theo xác suất)
Cho $X, X_1, X_2, \ldots$ là các biến ngẫu nhiên trên cùng một không gian xác suất. Dãy **hội tụ theo xác suất** về $X$ khi với mọi $\varepsilon > 0$,
$$ \mathbb{P}(|X_n - X| > \varepsilon) \to 0 \quad \text{khi } n \to \infty . $$
Ta viết $X_n \xrightarrow{\mathbb{P}} X$.
:::

::: lean def:convergence-in-probability
:::

Cho $X_n$ có phân phối đều trên $[0, \frac1n]$. Khi đó $\mathbb{P}(|X_n - 0| > \varepsilon) = 0$ ngay khi $\frac1n \le \varepsilon$, nên $X_n \xrightarrow{\mathbb{P}} 0$. Cho $X_n$ bằng $n$ với xác suất $\frac1n$ và bằng 0 trong trường hợp khác. Khi đó $\mathbb{P}(|X_n| > \varepsilon) \le \frac1n$, nên lại có $X_n \xrightarrow{\mathbb{P}} 0$, mặc dù $\mathbb{E}[X_n] = 1$ với mọi $n$. Hội tụ theo xác suất không nói gì về các kỳ vọng: một giá trị lớn với xác suất nhỏ không ảnh hưởng đến nó.

## Hội tụ hầu chắc chắn

Kiểu thứ hai xét cả dãy $X_1(\omega), X_2(\omega), \ldots$ với một kết quả.

::: definition def:almost-sure-convergence (Hội tụ hầu chắc chắn)
Cho $X, X_1, X_2, \ldots$ là các biến ngẫu nhiên trên cùng một không gian xác suất. Dãy **hội tụ hầu chắc chắn** về $X$ khi
$$ \mathbb{P}\big(\{\omega : X_n(\omega) \to X(\omega)\}\big) = 1 . $$
Ta viết $X_n \to X$ h.c.c., hoặc $X_n \xrightarrow{\text{h.c.c.}} X$.
:::

::: lean def:almost-sure-convergence
:::

Tập trong định nghĩa là một biến cố. Theo định nghĩa của giới hạn, $X_n(\omega) \to X(\omega)$ khi với mọi $k \ge 1$ có một $N$ sao cho $|X_n(\omega) - X(\omega)| \le \frac1k$ với mọi $n \ge N$. Vậy
$$ \{X_n \to X\} = \bigcap_{k \ge 1} \bigcup_{N \ge 1} \bigcap_{n \ge N} \Big\{ |X_n - X| \le \tfrac1k \Big\} , $$
và hợp và giao đếm được của các biến cố là biến cố (@def:sigma-algebra). Phần bù của nó là biến cố dãy không hội tụ về $X$.

Với việc tung đồng xu, luật mạnh của @sec:lln-strong-law nói rằng tỉ lệ mặt ngửa hội tụ hầu chắc chắn về $\frac12$. Kết quả “toàn mặt sấp” nằm trong tập ngoại lệ, và nhiều kết quả khác cũng vậy, chẳng hạn mọi dãy chỉ có mặt ngửa tại các vị trí $1, 4, 9, 16, \ldots$. Nhưng tập ngoại lệ có xác suất 0.

## Hội tụ theo phân phối

Kiểu thứ ba chỉ so sánh các phân phối. Nó không cần các biến nằm trên cùng một không gian xác suất.

::: definition def:convergence-in-distribution (Hội tụ theo phân phối)
Cho $X, X_1, X_2, \ldots$ là các biến ngẫu nhiên với các hàm phân phối $F, F_1, F_2, \ldots$. Dãy **hội tụ theo phân phối** về $X$ khi
$$ F_n(x) \to F(x) \quad \text{với mọi } x \text{ mà tại đó } F \text{ liên tục.} $$
Ta viết $X_n \xrightarrow{d} X$.
:::

::: lean def:convergence-in-distribution
:::

Vì sao chỉ tại các điểm liên tục? Cho $X_n = \frac1n$ và $X = 0$, là các hằng số. Mọi khái niệm hội tụ hợp lý đều phải cho $X_n \to X$. Nhưng $F_n(0) = \mathbb{P}(\frac1n \le 0) = 0$ với mọi $n$, trong khi $F(0) = 1$. Điểm 0 là một bước nhảy của $F$, và định nghĩa bỏ qua nó. Tại mọi $x \ne 0$, ta có $F_n(x) \to F(x)$. Chương 11 nghiên cứu sâu hội tụ theo phân phối, vì định lý giới hạn trung tâm là một khẳng định thuộc loại này.

## Quan hệ giữa ba kiểu hội tụ

::: proposition prop:as-implies-probability (Hầu chắc chắn kéo theo theo xác suất)
Nếu $X_n \to X$ hầu chắc chắn thì $X_n \xrightarrow{\mathbb{P}} X$.
:::

::: proof
Cố định $\varepsilon > 0$ và cho $A_N = \bigcup_{n \ge N} \{|X_n - X| > \varepsilon\}$, biến cố có một sai số nào đó sau thời điểm $N$ lớn hơn $\varepsilon$. Các biến cố $A_N$ giảm dần. Nếu $\omega$ nằm trong mọi $A_N$ thì $|X_n(\omega) - X(\omega)| > \varepsilon$ với vô hạn $n$, và $X_n(\omega) \not\to X(\omega)$. Vậy $\bigcap_N A_N \subseteq \{X_n \not\to X\}$, một biến cố có xác suất 0. Theo tính liên tục từ trên của xác suất (@thm:continuity-of-probability), $\mathbb{P}(A_N) \to \mathbb{P}(\bigcap_N A_N) = 0$. Vì $\{|X_N - X| > \varepsilon\} \subseteq A_N$, ta cũng có $\mathbb{P}(|X_N - X| > \varepsilon) \to 0$.
:::

::: lean prop:as-implies-probability
:::

::: proposition prop:lln-probability-implies-distribution (Theo xác suất kéo theo theo phân phối)
Nếu $X_n \xrightarrow{\mathbb{P}} X$ thì $X_n \xrightarrow{d} X$.
:::

::: proof
Cho $F_n$ và $F$ là các hàm phân phối, cho $x$ là một điểm liên tục của $F$, và cho $\varepsilon > 0$. Nếu $X_n \le x$ thì $X \le x + \varepsilon$ hoặc $|X_n - X| > \varepsilon$. Vậy
$$ F_n(x) \le F(x + \varepsilon) + \mathbb{P}(|X_n - X| > \varepsilon) . $$
Tương tự, nếu $X \le x - \varepsilon$ thì $X_n \le x$ hoặc $|X_n - X| > \varepsilon$, nên $F(x - \varepsilon) \le F_n(x) + \mathbb{P}(|X_n - X| > \varepsilon)$. Cho $n \to \infty$. Xác suất của một sai số lớn tiến tới 0, và
$$ F(x - \varepsilon) \le \liminf_n F_n(x) \le \limsup_n F_n(x) \le F(x + \varepsilon) . $$
Bây giờ cho $\varepsilon \to 0$. Vì $F$ liên tục tại $x$, cả hai đầu đều tiến tới $F(x)$, và do đó $F_n(x) \to F(x)$.
:::

::: lean prop:lln-probability-implies-distribution
:::

Các chiều ngược lại sai. @fig:lln-modes cho thấy các phép kéo theo và các ví dụ chặn đường quay lại.

::: figure fig:lln-modes {fig=p1-modes-of-convergence width=0.9}
Ba kiểu hội tụ. Một mũi tên liền là một phép kéo theo. Một mũi tên bị gạch chéo là một phép kéo theo không đúng, kèm theo ví dụ cho thấy điều đó. Mũi tên nét đứt đúng dưới điều kiện bổ sung ghi trên nhãn của nó, điều mà @lem:lln-fast-convergence chứng minh.
:::

::: example ex:lln-typewriter (Máy đánh chữ: theo xác suất nhưng không hầu chắc chắn)
Cho $\Omega = [0, 1]$ với xác suất đều. Cắt $[0, 1]$ thành 2 nửa, rồi thành 4 phần tư, rồi thành 8 phần tám, và cứ thế, và liệt kê các mảnh theo thứ tự này: $[0, \frac12], [\frac12, 1], [0, \frac14], [\frac14, \frac12], \ldots$. Cho $X_n$ là hàm chỉ thị của mảnh thứ $n$. @fig:lln-typewriter cho thấy các mảnh đầu tiên. Mảnh thứ $n$ có độ dài $2^{-k}$, trong đó $2^k \le n + 1 < 2^{k+1}$. Vậy $\mathbb{P}(X_n > \varepsilon) \le 2^{-k} \to 0$ với mọi $\varepsilon \in (0, 1)$, và $X_n \xrightarrow{\mathbb{P}} 0$.

Nhưng mỗi $\omega \in [0, 1]$ nằm trong ít nhất một mảnh của mỗi thế hệ. Vậy $X_n(\omega) = 1$ với vô hạn $n$, và $X_n(\omega) = 0$ với vô hạn $n$, vì mỗi thế hệ từ thế hệ thứ hai trở đi có những mảnh không chứa $\omega$. Dãy $X_n(\omega)$ không hội tụ với bất kỳ $\omega$ nào. Một khối có độ dài nhỏ quét qua khoảng hết lần này đến lần khác, giống như đầu của một chiếc máy đánh chữ, và nó chạm vào mọi điểm ở mỗi lượt quét.
:::

::: figure fig:lln-typewriter {fig=p1-typewriter width=1}
Dãy máy đánh chữ. Mỗi hàng là một $X_n$: thanh màu nhấn là tập nơi $X_n = 1$. Các thanh ngắn dần, nên $\mathbb{P}(X_n = 1) \to 0$. Nhưng mỗi thế hệ quét qua toàn bộ $[0, 1]$, nên đường thẳng đứng màu xám tại $\omega = 0.6$ gặp một thanh trong mỗi thế hệ, và $X_n(0.6)$ không hội tụ.
:::

::: example ex:lln-flip (Theo phân phối nhưng không theo xác suất)
Cho $X$ bằng 0 hoặc 1, mỗi giá trị với xác suất $\frac12$, và cho $X_n = 1 - X$ với mọi $n$. Khi đó $X_n$ có cùng phân phối với $X$, nên $F_n = F$ và $X_n \xrightarrow{d} X$. Nhưng $|X_n - X| = 1$ tại mọi kết quả, nên $X_n$ không hội tụ theo xác suất về $X$. Hội tụ theo phân phối chỉ nhìn thấy các phân phối, không nhìn thấy các giá trị tại mỗi kết quả.
:::

Có một đường quay lại từ hội tụ theo xác suất. Nếu xác suất của một sai số lớn tiến tới 0 đủ nhanh để tổng của chúng hữu hạn thì sự hội tụ là hầu chắc chắn. Đây là công cụ cho luật mạnh.

::: lemma lem:lln-fast-convergence (Hội tụ nhanh theo xác suất)
Cho $X, X_1, X_2, \ldots$ là các biến ngẫu nhiên trên cùng một không gian xác suất. Nếu $\sum_n \mathbb{P}(|X_n - X| > \varepsilon) < \infty$ với mọi $\varepsilon > 0$ thì $X_n \to X$ hầu chắc chắn.
:::

::: proof
Cố định $k \ge 1$, và cho $B_k$ là biến cố $|X_n - X| > \frac1k$ với vô hạn $n$. Theo bổ đề thứ nhất của Borel và Cantelli (@thm:borel-cantelli-first), $\mathbb{P}(B_k) = 0$. Cho $B = \bigcup_k B_k$. Theo cận hợp (@thm:union-bound), $\mathbb{P}(B) \le \sum_k \mathbb{P}(B_k) = 0$. Nếu $\omega \notin B$ thì với mỗi $k$ chỉ có hữu hạn $n$ thỏa mãn $|X_n(\omega) - X(\omega)| > \frac1k$. Vậy $X_n(\omega) \to X(\omega)$, và điều này đúng bên ngoài một biến cố có xác suất 0.
:::

::: lean lem:lln-fast-convergence
:::

::: pitfall pit:lln-same-space (Hai biến trên cùng một không gian)
Hội tụ theo xác suất và hội tụ hầu chắc chắn so sánh các giá trị $X_n(\omega)$ và $X(\omega)$ tại cùng một kết quả, nên mọi biến phải nằm trên cùng một không gian xác suất. Hội tụ theo phân phối chỉ so sánh các hàm phân phối. “Số mặt ngửa trong $n$ lần tung, sau khi chuẩn hóa, hội tụ theo phân phối về một biến chuẩn” là có nghĩa. “Nó hội tụ theo xác suất về một biến chuẩn” thì không, chừng nào ta chưa nói đó là biến chuẩn nào, trên không gian nào.
:::

::: check chk:lln-modes
1. Cho $X_n$ có phân phối đều trên $[-\frac1n, \frac1n]$. $X_n$ có hội tụ theo xác suất không? Về giới hạn nào?
2. Cho $X_n = X + \frac{1}{n}$ với một biến ngẫu nhiên $X$. Hãy chứng tỏ rằng $X_n \to X$ hầu chắc chắn.
3. Trong @ex:lln-typewriter, hãy tìm mọi $n$ với $X_n(0.6) = 1$ trong 14 biến đầu tiên.
:::
