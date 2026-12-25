---
title: "Nhiều chỗ"
source: content/T8-diophantine-approximation/08-roth/08-drot-places.md
source_hash: "fef5eca9"
translator: agent
reviewed_by: ""
---

Chứng minh của định lý Roth đã dùng một chỗ, đó là giá trị tuyệt đối thực. Nếu các mẫu số là lũy thừa của $2$, thì giá trị tuyệt đối $2$-adic cho thêm thông tin, và cùng chứng minh đó cho một số mũ nhỏ hơn.

## Định lý Ridout

::: theorem thm:drot-ridout (Ridout) {lean="none: rests on Roth's method, which is not in Mathlib"}
Cho $\alpha \neq 0$ là một số đại số thực, hữu tỉ hoặc không. Cho $S$ và $T$ là các tập hữu hạn rời nhau gồm các số nguyên tố, cho $0 \leq \mu, \nu \leq 1$, và cho $c > 0$ và $\varepsilon > 0$. Xét các cặp số nguyên $(p, q)$ với $q \geq 1$ và $p/q \neq \alpha$ có dạng $p = p^*p'$ và $q = q^*q'$. Ở đây $p'$ và $q'$ là các số nguyên dương, các ước nguyên tố của $p'$ thuộc $S$ và các ước nguyên tố của $q'$ thuộc $T$. Cho $0 < \lvert p^*\rvert \leq c\lvert p\rvert^\mu$ và $0 < q^* \leq cq^\nu$. Chỉ có hữu hạn cặp như vậy thỏa mãn
$$ \Bigl\lvert\alpha - \frac pq\Bigr\rvert < \frac1{q^{\mu + \nu + \varepsilon}} . $$
:::

Đây là **định lý Ridout** [@ridout1957]. Với $S = T = \emptyset$ và $\mu = \nu = 1$, nó chứa định lý Roth. Với $\mu = 1$ và $\nu = 0$, nó nói rằng: nếu mọi ước nguyên tố của $q$ thuộc $T$, thì số mũ $2 + \varepsilon$ giảm xuống $1 + \varepsilon$. Không thể xuống dưới $1$, vì $\lvert\alpha - p/q\rvert \leq 1/(2q)$ với $p$ gần nhất. Ta không chứng minh định lý này. Chứng minh của nó là chứng minh của Mục 8.7, với hai thay đổi. Trong @prop:drot-index-at-fractions, ta dùng thêm các giá trị tuyệt đối $\lvert P(r)\rvert_\ell$ với $\ell \in S \cup T$. Công thức tích thay cho sự kiện một số nguyên khác không có giá trị tuyệt đối ít nhất $1$.

## Hai hệ quả

::: corollary cor:drot-lacunary (Các tổng với số mũ tăng nhanh) {lean="none: rests on Ridout's theorem"}
Cho $c > 1$ là số thực. Khi đó $\sum_{k\geq1}2^{-\lfloor c^k\rfloor}$ là siêu việt.
:::

::: proof
Gọi $\alpha$ là tổng này và đặt $n_k = \lfloor c^k\rfloor$. Khi đó $n_{k+1}/n_k \to c$, và $n_{k+1} - n_k \to \infty$. Cố định $\varepsilon$ với $0 < \varepsilon < c - 1$, và chọn $K_0$ sao cho $n_{k+1} > n_k$ với $k \geq K_0$ và $n_{K+1} - 1 > (1 + \varepsilon)n_K$ với $K \geq K_0$. Với $K \geq K_0$, đặt $q = 2^{n_K}$ và $p = q\sum_{k\leq K}2^{-n_k}$, một số nguyên. Khi đó
$$ 0 < \alpha - \frac pq = \sum_{k>K}2^{-n_k} < 2\cdot2^{-n_{K+1}} < 2^{-(1+\varepsilon)n_K} = q^{-1-\varepsilon} . $$
Vậy $p/q \neq \alpha$, và các cặp $(p, q)$ với $K \geq K_0$ là khác nhau. Lấy $S = \emptyset$, $T = \{2\}$, $\mu = 1$, $\nu = 0$, hằng số $1$, $p^* = p$, $p' = 1$, $q^* = 1$, $q' = q$. Nếu $\alpha$ là số đại số, thì vô hạn cặp này sẽ mâu thuẫn với @thm:drot-ridout.
:::

Định lý Roth chỉ cho điều này với $c > 2$, vì sai số vào khoảng $q^{-c}$ (@exr:drot-ten-power). Kết quả tiếp theo là của Mahler [@mahler1957] (@fig:drot-powers).

::: corollary cor:drot-mahler (Các lũy thừa của 3/2) {lean="none: rests on Ridout's theorem"}
Gọi $\lVert x\rVert$ là khoảng cách từ $x$ đến số nguyên gần nhất. Với mỗi $\varepsilon > 0$, $\lVert(3/2)^n\rVert > e^{-\varepsilon n}$ với mọi $n$ đủ lớn.
:::

::: proof
Cho $n \geq 1$ và cho $k \geq 1$ là một số nguyên gần $(3/2)^n$ nhất. Đặt $p = 2^nk$ và $q = 3^n$. Khi đó
$$ \Bigl\lvert1 - \frac pq\Bigr\rvert = \frac{2^n}{3^n}\Bigl\lvert\Bigl(\frac32\Bigr)^n - k\Bigr\rvert = \Bigl(\frac23\Bigr)^n\Bigl\lVert\Bigl(\frac32\Bigr)^n\Bigr\rVert , $$
và $p \neq q$, vì $p$ chẵn và $q$ lẻ. Lấy $\alpha = 1$, $S = \{2\}$, $T = \{3\}$, $p' = 2^n$, $p^* = k$, $q' = q$, $q^* = 1$, $\nu = 0$ và $\mu = \log(3/2)/\log3$, để $q^\mu = (3/2)^n$. Khi đó $k \leq (3/2)^n + \frac12 \leq 2q^\mu$, và $p \geq 2^n((3/2)^n - \frac12) \geq q/2$ cho $q^\mu \leq 2p^\mu$. Vậy $0 < p^* \leq 4p^\mu$. Đặt $\varepsilon' = \varepsilon/\log3$. Nếu $\lVert(3/2)^n\rVert \leq e^{-\varepsilon n} = 3^{-\varepsilon'n}$, thì $\lvert1 - p/q\rvert \leq (2/3)^n3^{-\varepsilon'n} = q^{-\mu-\varepsilon'}$. Theo @thm:drot-ridout với $c = 4$ và $\varepsilon'/2$ thay cho $\varepsilon$, chỉ có hữu hạn $n$ như vậy.
:::

::: figure fig:drot-powers {fig=t8-drot-powers width=0.9}
Khoảng cách $\lVert(3/2)^n\rVert$ với $1 \leq n \leq 200$ trên thang lôgarit, cùng với các đường cong $(3/4)^n$ và $2^{-n}$. Giá trị nhỏ nhất là $0.0045$ tại $n = 163$. Các điểm chỉ nằm dưới $(3/4)^n$ với $n = 1, 2, 3, 4, 7$.
:::

Hệ quả này không hữu hiệu: nó không nói cận đúng kể từ $n$ nào.

::: remark rem:drot-waring (Bài toán Waring)
Gọi $g(k)$ là số của @sec:sqs-three-waring, tức là số $s$ nhỏ nhất sao cho mỗi số nguyên dương là một tổng của $s$ lũy thừa bậc $k$. Đặt $N = 2^k\lfloor(3/2)^k\rfloor - 1$. Vì $N < 3^k$, ta chỉ dùng được $1$ và $2^k$, và do đó $g(k) \geq 2^k + \lfloor(3/2)^k\rfloor - 2$. Người ta biết rằng đẳng thức xảy ra mỗi khi phần lẻ của $(3/2)^k$ không quá $1 - (3/4)^k$ [@hardy2008, Chapter 21]. Theo @cor:drot-mahler với $\varepsilon < \log\frac43$, điều kiện này đúng với mọi $k$ đủ lớn. Một phép tính bằng máy xác nhận nó với $2 \leq k \leq 200$.
:::

## Định lý Lang

Cho $K$ là một trường số. Với mỗi chỗ $v$ của $K$, gọi $\lvert\cdot\rvert_v$ là giá trị tuyệt đối mở rộng giá trị tuyệt đối thông thường trên $\mathbb{Q}$, nâng lên lũy thừa $[K_v : \mathbb{Q}_v]/[K : \mathbb{Q}]$. Khi đó tích của mọi $\lvert x\rvert_v$ là $1$ với $x \in K^\times$. Độ cao tuyệt đối là $H(x) = \prod_v\max(1, \lvert x\rvert_v)$.

::: theorem thm:drot-lang (Lang) {lean="none: rests on Roth's method, which is not in Mathlib"}
Cho $S$ là một tập hữu hạn các chỗ của $K$, và với mỗi $v \in S$, cho $\alpha_v \in K_v$ là đại số trên $K$. Với mỗi $\varepsilon > 0$, chỉ có hữu hạn $x \in K$ thỏa mãn
$$ \prod_{v\in S}\min\bigl(1, \lvert x - \alpha_v\rvert_v\bigr) < H(x)^{-2-\varepsilon} . $$
:::

Ta cũng không chứng minh định lý này [@lang1960; @bombierigubler2006, Chapter 6]. Với $K = \mathbb{Q}$, $S = \{\infty\}$ và $x = p/q$ là phân số tối giản với $q \geq \lvert p\rvert$, ta có $H(x) = q$, và định lý là định lý Roth. Ba chỗ trong chứng minh thay đổi. Bổ đề Siegel được dùng trên $K$ (@cor:dgsc-siegel-number-field). Công thức tích thay cho sự kiện một số nguyên khác không có giá trị tuyệt đối ít nhất $1$. Bổ đề Gauss được áp dụng tại mỗi chỗ, với độ cao của các đa thức.

::: check chk:drot-places
1. Các $\mu$, $\nu$, $S$ và $T$ nào cho định lý Roth từ @thm:drot-ridout, và các giá trị nào cho số mũ $1 + \varepsilon$ với các mẫu số $10^n$?
2. Kiểm tra bất đẳng thức của @cor:drot-mahler với $\varepsilon = \frac1{10}$ tại $n = 163$, điểm thấp nhất của @fig:drot-powers.
3. Với $c$ nào thì định lý Roth chứng minh được @cor:drot-lacunary mà không cần định lý Ridout?
:::
