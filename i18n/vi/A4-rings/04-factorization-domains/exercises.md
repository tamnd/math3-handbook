---
title: Bài tập
source: content/A4-rings/04-factorization-domains/exercises.md
source_hash: "1dfa8397"
translator: agent
reviewed_by: ""
---

::: exercise exr:ufd-associates-zi {level=1}
Trong $\mathbb{Z}[i]$:

1. liệt kê bốn phần tử liên kết của $3 + 2i$ và của $4 - i$;
2. xác định những phần tử nào trong $1 + 3i$, $-3 + i$, $3 - i$ và $-1 - 3i$ liên kết với $3 + i$;
3. tìm phần tử liên kết của $-5 - 2i$ có phần thực dương và phần ảo không âm.
:::

::: exercise exr:ufd-3-prime-zi {level=1}
$3$ có phải là một phần tử nguyên tố của $\mathbb{Z}[i]$ không? $5$ thì sao? Hãy dùng chín lớp của $\mathbb{Z}[i]/(3)$ trong @ex:rquo-gaussian-mod-3, và nhân tử $2 + i$ của $5$.
:::

::: exercise exr:ufd-gcd-algorithm {level=1}
Chạy @alg:ufd-gaussian-gcd với $a = 4 + 7i$ và $b = 2 - i$. Viết từng bước chia, tìm $\gcd(a, b)$, và tìm $s$, $t$ thuộc $\mathbb{Z}[i]$ với $sa + tb = \gcd(a, b)$.
:::

::: exercise exr:ufd-sqrt-minus-two {level=2}
Cho $R = \mathbb{Z}[\sqrt{-2}]$ với chuẩn $N(a + b\sqrt{-2}) = a^2 + 2b^2$.

1. Chứng minh rằng với $a$, $b \in R$ với $b \neq 0$, có $q$, $r$ với $a = qb + r$ và $N(r) \leq \tfrac34 N(b)$. Vậy $R$ là miền Euclid.
2. Phân tích $3$, $6$ và $11$ thành các phần tử bất khả quy trong $R$.
3. Chứng minh rằng $\pm 1$ là các phần tử khả nghịch duy nhất, và $1 + \sqrt{-2}$ và $1 - \sqrt{-2}$ không liên kết.
:::

::: exercise exr:ufd-3-sqrt-minus-five {level=2}
Trong $\mathbb{Z}[\sqrt{-5}]$, cho $P$, $Q$ và $Q'$ là các iđêan của @sec:ufd-failure.

1. Chứng minh rằng $3$ bất khả quy và không nguyên tố.
2. Chứng minh rằng $P = \{a + b\sqrt{-5} : a \equiv b \pmod 2\}$ và $Q = \{a + b\sqrt{-5} : a \equiv b \pmod 3\}$, và tìm $Q'$ theo cùng cách. Suy ra rằng các thương có 2, 3 và 3 phần tử.
3. Chứng minh rằng $QQ' = (3)$, $PQ = (1 + \sqrt{-5})$ và $PQ' = (1 - \sqrt{-5})$.
:::

::: exercise exr:ufd-associate-of-prime {level=2}
Cho $R$ là một miền nguyên, cho $p \in R$ và cho $u$ là một phần tử khả nghịch.

1. Chứng minh rằng $up$ bất khả quy nếu $p$ bất khả quy, và $up$ nguyên tố nếu $p$ nguyên tố.
2. Chứng minh lại @prop:ufd-prime-irreducible bằng iđêan: nếu $(p)$ là một iđêan nguyên tố khác không và $(p) \subseteq (a)$, hãy chứng minh rằng $(a) = (p)$ hoặc $(a) = R$.
:::

::: exercise exr:ufd-pid-prime-maximal {level=2}
Cho $R$ là một PID. Chứng minh rằng mọi iđêan nguyên tố khác không của $R$ đều tối đại, và nó bằng $(p)$ với một $p$ bất khả quy. Tìm một miền nguyên không phải PID có một iđêan nguyên tố khác không không tối đại.
:::

::: exercise exr:ufd-lcm {level=2}
Cho $R$ là một UFD, với $a = u \prod p_j^{e_j}$ và $b = v \prod p_j^{f_j}$ như trong @sec:ufd-ufd, cho phép số mũ $0$.

1. Chứng minh rằng $d = \prod p_j^{\min(e_j, f_j)}$ là một ước chung lớn nhất của $a$ và $b$.
2. Một bội chung nhỏ nhất của $a$ và $b$ là một bội chung chia hết mọi bội chung. Chứng minh rằng $m = \prod p_j^{\max(e_j, f_j)}$ là một bội chung nhỏ nhất.
3. Chứng minh rằng $dm \sim ab$.
:::

::: exercise exr:ufd-norm-prime {level=2}
Cho $R = \mathbb{Z}[\sqrt{d}]$ với một số nguyên không có ước chính phương $d < 0$, với chuẩn $N(a + b\sqrt d) = a^2 - db^2$.

1. Chứng minh rằng một phần tử có chuẩn là một số nguyên tố của $\mathbb{Z}$ thì bất khả quy.
2. Chỉ ra bằng một ví dụ trong $\mathbb{Z}[i]$ rằng một phần tử bất khả quy không nhất thiết có chuẩn nguyên tố.
3. Chứng minh rằng một phần tử của $\mathbb{Z}[\sqrt{-5}]$ có chuẩn $4$, $6$ hoặc $9$ thì bất khả quy.
:::

::: exercise exr:ufd-factor-length {level=3}
Cho $R = \mathbb{Z}[\sqrt{-5}]$.

1. Chứng minh rằng một phần tử bất khả quy của $R$ có chuẩn ít nhất là 4.
2. Chứng minh bằng quy nạp theo chuẩn rằng mọi phần tử khác không và không khả nghịch $a$ là một tích các phần tử bất khả quy, và mỗi tích như vậy có nhiều nhất $\log_4 N(a)$ nhân tử.
3. Tìm mọi phân tích của $6$ và của $9$ thành các phần tử bất khả quy, sai khác thứ tự và các phần tử khả nghịch.
:::

::: exercise exr:ufd-gaussian-primes-quotient {level=3}
Cho $\pi$ là một số nguyên tố Gauss.

1. Nếu $N(\pi) = p$ là số nguyên tố, hãy chứng minh rằng ánh xạ $\mathbb{Z} \to \mathbb{Z}[i]/(\pi)$ là toàn ánh với hạt nhân $p\mathbb{Z}$, nên $\mathbb{Z}[i]/(\pi) \cong \mathbb{F}_p$.
2. Nếu $\pi = q$ với $q \equiv 3 \pmod 4$, hãy chứng minh rằng $\mathbb{Z}[i]/(q)$ là một trường có $q^2$ phần tử.
3. Kết luận rằng $\mathbb{Z}[i]/(\pi)$ là một trường có $N(\pi)$ phần tử, với mọi số nguyên tố Gauss $\pi$.
:::

::: exercise exr:ufd-zx-not-pid {level=3}
Vành $\mathbb{Z}[x]$ là một UFD (Chương 5).

1. Chứng minh rằng $1$ là một ước chung lớn nhất của $2$ và $x$ trong $\mathbb{Z}[x]$, và không có $s$, $t$ nào cho $2s + xt = 1$. Vậy @prop:ufd-pid-bezout không đúng trong một UFD.
2. Chứng minh rằng phần tử bất khả quy $x$ sinh ra một iđêan nguyên tố không tối đại.
3. Trong $F[x, y]$ với một trường $F$, chứng minh rằng $\gcd(x, y) = 1$ và $(x, y)$ không phải iđêan chính.
:::

::: exercise exr:ufd-semigroup-ring {level=3}
Cho $R = \mathbb{Z}[x^2, x^3]$, các đa thức trên $\mathbb{Z}$ không có số hạng chứa $x$.

1. Chứng minh rằng các phần tử khả nghịch của $R$ là $\pm 1$, và $x^2$ và $x^3$ bất khả quy trong $R$.
2. Chứng minh rằng $x^6 = x^2 \cdot x^2 \cdot x^2 = x^3 \cdot x^3$ là hai phân tích thành các phần tử bất khả quy với số nhân tử khác nhau.
3. Chứng minh rằng $x^5$ và $x^6$ không có ước chung lớn nhất trong $R$.
:::

::: exercise exr:ufd-eisenstein-integers {level=3}
Cho $\omega = (-1 + \sqrt{-3})/2$ và $R = \mathbb{Z}[\omega] = \{a + b\omega : a, b \in \mathbb{Z}\}$, với $N(a + b\omega) = a^2 - ab + b^2$.

1. Chứng minh rằng $R$ là một vành, $N(\alpha) = \alpha\bar\alpha$, và các phần tử khả nghịch là $\pm 1$, $\pm\omega$, $\pm\omega^2$.
2. Chứng minh rằng mỗi số phức cách một điểm nào đó của $R$ một khoảng nhỏ hơn 1. Suy ra rằng $R$ là miền Euclid với $N$.
3. Chứng minh rằng $3 = -\omega^2 (1 - \omega)^2$, rằng $2$ nguyên tố trong $R$, và rằng $7 = (3 + \omega)(3 + \omega^2)$.
:::

::: exercise exr:ufd-sum-two-squares-n {level=3}
Cho $n \geq 1$ là một số nguyên.

1. Chứng minh rằng $n$ là tổng của hai bình phương khi và chỉ khi $n = N(\alpha)$ với một $\alpha \in \mathbb{Z}[i]$ nào đó.
2. Dùng @thm:ufd-gaussian-primes để chứng minh rằng $n$ là tổng của hai bình phương khi và chỉ khi mỗi số nguyên tố $q \equiv 3 \pmod 4$ chia hết $n$ với số mũ chẵn.
3. Viết $65$ thành tổng của hai bình phương theo hai cách không suy ra nhau bằng đổi thứ tự và đổi dấu, và giải thích hai cách đó bằng các nhân tử của $65$ trong $\mathbb{Z}[i]$.
:::

::: exercise exr:ufd-kummer {level=4 source=kummer1847}
Kummer mô tả một nhân tử nguyên tố lý tưởng bằng một phép thử: một đồng dư cho biết nhân tử nguyên tố lý tưởng có chia hết một số cho trước hay không. Hãy đi theo ý tưởng của ông trong $R = \mathbb{Z}[\sqrt{-5}]$, với $\alpha = a + b\sqrt{-5}$.

1. Nói rằng nguyên tố lý tưởng $\mathfrak p$ chia hết $\alpha$ khi $a \equiv b \pmod 2$, rằng $\mathfrak q$ chia hết $\alpha$ khi $a \equiv b \pmod 3$, và rằng $\mathfrak q'$ chia hết $\alpha$ khi $a \equiv -b \pmod 3$. Chứng minh rằng mỗi phép thử là nguyên tố: nếu nó đúng với $\alpha\beta$, thì nó đúng với $\alpha$ hoặc với $\beta$.
2. Chứng minh rằng không phần tử $\gamma$ nào của $R$ có tính chất “$\gamma \mid \alpha$ khi và chỉ khi $\mathfrak p$ chia hết $\alpha$”. Vậy $\mathfrak p$ là lý tưởng: nó không phải là một phần tử của $R$.
3. Định nghĩa số mũ của $\mathfrak p$ trong $\alpha$ là số $k$ lớn nhất với $\alpha \in P^k$, và tương tự với $\mathfrak q$ và $\mathfrak q'$. Tìm các số mũ trong $2$, $3$, $1 + \sqrt{-5}$ và $1 - \sqrt{-5}$, và chứng minh rằng cả hai phân tích của $6$ đều cho $\mathfrak p^2 \mathfrak q \mathfrak q'$.
4. Chứng minh rằng $P^2$, $Q^2$ và $Q'^2$ là các iđêan chính. Vậy bình phương của mỗi nguyên tố lý tưởng là một phần tử của $R$.
:::

::: exercise exr:ufd-motzkin {level=4 source=motzkin1949}
Cho $\theta = (1 + \sqrt{-19})/2$ và $R = \mathbb{Z}[\theta]$, với $N(a + b\theta) = a^2 + ab + 5b^2$. Hãy đi theo lập luận của Motzkin để chứng minh rằng $R$ không có hàm Euclid nào.

1. Chứng minh rằng $N$ có tính nhân, các phần tử khả nghịch của $R$ là $\pm 1$, và không phần tử nào có chuẩn $2$ hoặc $3$.
2. Giả sử $\delta$ là một hàm Euclid trên $R$. Gọi $u$ là một phần tử khác không và không khả nghịch có giá trị $\delta$ nhỏ nhất. Chứng minh rằng mọi phần tử của $R$ đồng dư modulo $u$ với $0$, $1$ hoặc $-1$.
3. Suy ra rằng $u$ chia hết $2$ hoặc $3$, và từ đó $u$ liên kết với $2$ hoặc với $3$.
4. Chứng minh rằng $R/(2)$ có 4 phần tử và $R/(3)$ có 9 phần tử, và kết luận.
:::

::: exercise exr:ufd-factor-compute {level=2 compute=true}
Dùng gói `gaussint` của @alg:ufd-gaussian-factor.

1. Phân tích $2025 + 1000i$, $10^6 + i$ và $12345 + 6789i$, và kiểm tra mỗi đáp án bằng `Product`.
2. Với $x = 10^3$, $10^4$, $10^5$ và $10^6$, đếm các số nguyên tố Gauss ở dạng chuẩn có chuẩn không quá $x$. So sánh các số đếm với $x / \ln x$.
3. Với mọi số nguyên tố $p \equiv 1 \pmod 4$ nhỏ hơn $10^6$, tính $a$ và $b$ bằng `TwoSquares`, và kiểm tra rằng $a^2 + b^2 = p$. Việc kiểm tra mất bao lâu?
:::

## Cùng trao đổi

- Trong $\mathbb{Z}$ các từ “nguyên tố” và “bất khả quy” có cùng nghĩa, và hầu hết chúng ta học định nghĩa của một số bất khả quy như là định nghĩa của một số nguyên tố. Thảo luận với một người bạn vì sao định nghĩa đại số của một phần tử nguyên tố lại là bổ đề Euclid.
- Chứng minh rằng một PID là một UFD không hề chia có dư. Giải thích cho một người bạn vì sao sự tồn tại của các phân tích cần một lập luận về xích trong một PID, trong khi trong $\mathbb{Z}$ nó chỉ cần quy nạp theo độ lớn của số.
- Sai lầm của Lamé là dùng một tính chất của $\mathbb{Z}$ trong một vành mà ở đó nó không đúng. Hãy bàn về những chỗ khác mà một quy tắc quen thuộc của các số nguyên không còn đúng trong một vành lớn hơn.
- Một dự án nhỏ: vẽ các số nguyên tố Gauss có chuẩn không quá 1000, và tìm các quy luật. So sánh các số nguyên tố trên các trục với các số nguyên tố trên các đường thẳng $b = \pm a$.
