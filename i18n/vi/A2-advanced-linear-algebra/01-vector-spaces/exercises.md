---
title: Bài tập
source: content/A2-advanced-linear-algebra/01-vector-spaces/exercises.md
source_hash: "7ff128cb"
translator: agent
reviewed_by: ""
---

::: exercise exr:fld-arithmetic {level=1}
1. Trong $\mathbb{F}_5$, tính $3 + 4$, $3 \cdot 4$, $3 - 4$ và $2^{-1}$, và giải $3x + 4 = 1$.
2. Viết các nghịch đảo của $1, \dots, 6$ trong $\mathbb{F}_7$.
3. Tính $2^6$ và $3^6$ trong $\mathbb{F}_7$.
:::

::: exercise exr:fld-solve-f5 {level=1}
1. Giải $x + y + z = 0$, $x + 2y + 3z = 1$, $x + 3y + 4z = 2$ trên $\mathbb{F}_5$.
2. Tìm mọi nghiệm của $x + y + z = 1$, $x + 2y = 0$ trên $\mathbb{F}_3$. Có bao nhiêu nghiệm?
3. Giải $2x + 3y = 1$, $4x + y = 3$ trên $\mathbb{Q}$, trên $\mathbb{F}_5$ và trên $\mathbb{F}_7$.
:::

::: exercise exr:fld-plane-design {level=1}
Gọi $q$ là số phần tử của một trường hữu hạn $F$, và xét mặt phẳng $F^2$.

1. Chứng minh rằng mỗi đường thẳng có $q$ điểm.
2. Chứng minh rằng có $q + 1$ đường thẳng đi qua mỗi điểm.
3. Mỗi cặp điểm nằm trên đúng một đường thẳng. Hãy kiểm tra phép đếm này với $q = 3$: số cặp điểm bằng số đường thẳng nhân với số cặp điểm trên mỗi đường thẳng.
:::

::: exercise exr:fld-euclid-inverses {level=2}
1. Chạy @alg:fld-inverse-mod-p bằng tay để tìm nghịch đảo của 17 modulo 101. Viết các số dư và các hệ số $s$ ở mỗi bước.
2. Tìm nghịch đảo của 7 trong $\mathbb{F}_{31}$.
3. Chứng minh rằng vòng lặp của @alg:fld-inverse-mod-p giữ cho $r_i \equiv s_i a \pmod n$ đúng ở mỗi bước.
:::

::: exercise exr:fld-dim-hom {level=2}
1. Tìm $\dim \operatorname{Hom}(\mathbb{R}^2, \mathcal{P}_3)$ và $\dim \operatorname{End}(\mathbb{R}^{2 \times 2})$.
2. Có bao nhiêu ánh xạ tuyến tính từ $\mathbb{F}_2^2$ vào $\mathbb{F}_2^3$?
3. Trong 16 toán tử trên $\mathbb{F}_2^2$, có bao nhiêu toán tử khả nghịch? Đếm số toán tử khả nghịch trên $\mathbb{F}_q^2$ trong trường hợp tổng quát.
:::

::: exercise exr:fld-q-sqrt2-field {level=2}
1. Tìm nghịch đảo của $3 + \sqrt{2}$ trong $\mathbb{Q}(\sqrt{2})$.
2. Chứng minh rằng $1$, $\sqrt{2}$ là một cơ sở của $\mathbb{Q}(\sqrt{2})$ trên $\mathbb{Q}$.
3. Đặt $c = \sqrt[3]{2}$. Chứng minh rằng tập các số $a + bc$ với $a$, $b$ hữu tỉ không đóng với phép nhân: chứng minh rằng $c^2$ không có dạng này. Bạn có thể dùng điều $c$ là số vô tỉ.
:::

::: exercise exr:fld-rank-mod-p {level=2}
Cho $A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 10 \end{bmatrix}$.

1. Tìm $\det A$ và hạng của $A$ trên $\mathbb{Q}$.
2. Với những số nguyên tố $p$ nào thì hạng của $A$ trên $\mathbb{F}_p$ nhỏ hơn? Tìm hạng đó.
3. Giải thích vì sao hạng của một ma trận nguyên trên $\mathbb{F}_p$ không bao giờ lớn hơn hạng của nó trên $\mathbb{Q}$.
:::

::: exercise exr:fld-gaussian-binomial {level=3}
Viết $\binom{n}{k}_q$ cho số @eq:fld-gaussian-binomial.

1. Từ công thức, chứng minh rằng $\binom{n}{k}_q = \binom{n}{n - k}_q$.
2. Gọi $H$ là không gian con $x_n = 0$ của $\mathbb{F}_q^n$. Đếm các không gian con $W$ có số chiều $k$ tùy theo $W \subseteq H$ hay không, và chứng minh rằng $\binom{n}{k}_q = \binom{n - 1}{k}_q + q^{n - k}\binom{n - 1}{k - 1}_q$.
3. Tìm tổng số không gian con của $\mathbb{F}_2^3$, với mọi số chiều.
:::

::: exercise exr:fld-r-over-q {level=3}
1. Chứng minh rằng $1$, $\sqrt{2}$, $\sqrt{3}$ độc lập tuyến tính trên $\mathbb{Q}$.
2. Chứng minh rằng $\ln 2$ và $\ln 3$ độc lập tuyến tính trên $\mathbb{Q}$.
3. Chứng minh rằng các số $\ln p$, với $p$ nguyên tố, lập thành một họ độc lập tuyến tính trên $\mathbb{Q}$, và một lần nữa suy ra rằng $\mathbb{R}$ là vô hạn chiều trên $\mathbb{Q}$.
:::

::: exercise exr:fld-four-elements {level=3}
Đặt $\mathbb{F}_4 = \{0, 1, a, a + 1\}$, trong đó các phần tử cộng với nhau như các vectơ trên $\mathbb{F}_2$ với cơ sở $1$, $a$, và nhân với nhau theo các quy tắc thông thường cùng với $a^2 = a + 1$.

1. Viết bảng nhân, và tìm nghịch đảo của mỗi phần tử khác không.
2. Giải thích vì sao $\mathbb{Z}/4\mathbb{Z}$ không phải là một trường, dù nó cũng có 4 phần tử.
3. Dùng công thức tháp để chỉ ra rằng một trường có 8 phần tử không chứa trường nào có 4 phần tử, và một trường có 16 phần tử không chứa trường nào có 8 phần tử.
:::

::: exercise exr:fld-complements {level=3}
1. Cho $U$ là một không gian con của $V$. Dùng @thm:fld-basis-exists để chứng minh rằng $U$ có một phần bù $W$, với $V = U \oplus W$.
2. Chứng minh rằng một đường thẳng qua gốc tọa độ trong $\mathbb{R}^2$ có vô số phần bù.
3. Một đường thẳng qua gốc tọa độ trong $\mathbb{F}_2^2$ có bao nhiêu phần bù? Trong $\mathbb{F}_q^2$ thì sao?
:::

::: exercise exr:fld-hamel-cauchy {level=4 source=hamel1905}
Một hàm $f \colon \mathbb{R} \to \mathbb{R}$ là cộng tính khi $f(x + y) = f(x) + f(y)$ với mọi $x$, $y$.

1. Chứng minh rằng một hàm cộng tính $f$ có $f(qx) = qf(x)$ với mọi số hữu tỉ $q$, nên nó là $\mathbb{Q}$-tuyến tính.
2. Chứng minh rằng một hàm cộng tính $f$ liên tục thì có dạng $f(x) = cx$ với $c = f(1)$.
3. Cho $(h_i)_{i \in I}$ là một cơ sở Hamel với $h_1 = 1$, và cho $f$ là ánh xạ $\mathbb{Q}$-tuyến tính với $f(h_1) = 1$ và $f(h_i) = 0$ với $i \neq 1$. Chứng minh rằng $f$ cộng tính và không liên tục.
4. Chứng minh rằng một hàm cộng tính liên tục tại một điểm thì liên tục tại mọi điểm. Suy ra rằng hàm $f$ ở phần 3 không liên tục tại bất kỳ điểm nào.
:::

::: exercise exr:fld-dehn {level=4 source=aigner2018}
Bài toán thứ ba của Hilbert hỏi liệu có thể cắt một tứ diện đều thành hữu hạn mảnh đa diện rồi ghép lại thành một hình lập phương có cùng thể tích hay không. Năm 1900, Max Dehn chứng minh rằng câu trả lời là không. Hãy thừa nhận hai sự kiện. Thứ nhất, góc nhị diện $\theta = \arccos(1/3)$ của tứ diện đều không phải là một bội hữu tỉ của $\pi$. Thứ hai, cho $f \colon \mathbb{R} \to \mathbb{Q}$ là $\mathbb{Q}$-tuyến tính với $f(\pi) = 0$, và đặt $D_f(P) = \sum_e \ell(e) f(\theta_e)$, lấy tổng trên các cạnh $e$ của $P$ có độ dài $\ell(e)$ và góc nhị diện $\theta_e$. Khi đó $D_f$ bằng nhau với hai đa diện được cắt thành cùng các mảnh [@aigner2018, Chapter 10].

1. Chứng minh rằng $\pi$ và $\theta$ độc lập tuyến tính trên $\mathbb{Q}$, và dùng @thm:fld-basis-exists và @thm:fld-free-on-basis để tìm một ánh xạ $\mathbb{Q}$-tuyến tính $f$ với $f(\pi) = 0$ và $f(\theta) = 1$.
2. Tìm $D_f$ của một hình lập phương.
3. Tìm $D_f$ của tứ diện đều có cạnh 1, và kết luận.
:::

::: exercise exr:fld-count-subspaces-f2 {level=2 compute=true}
Dùng `CountSubspaces` và `GaussianBinomial` của `examples/A2/field` để lập bảng số không gian con theo từng số chiều của $\mathbb{F}_2^n$ với $n = 1, \dots, 6$. Kiểm tra rằng hai hàm cho cùng kết quả, và tìm tổng số không gian con của $\mathbb{F}_2^n$ với mỗi $n$. Thời gian chạy của phép vét cạn tăng thế nào theo $n$ khi $k = n/2$?
:::

::: exercise exr:fld-lean-zmod5 {level=1 lean=true}
Trong Lean với Mathlib, `ZMod 5` là trường $\mathbb{F}_5$, và chiến thuật `decide` kiểm tra một phát biểu về hữu hạn phần tử của nó bằng cách tính toán. Hãy dùng `decide` để chứng minh rằng $3 \cdot 2 = 1$ và $3 + 4 = 2$ trong `ZMod 5`, rằng mọi phần tử khác không của `ZMod 5` đều có nghịch đảo, rằng có một phần tử khác không của `ZMod 4` không có nghịch đảo, và rằng $a^5 = a$ với mọi $a$ thuộc `ZMod 5`.
:::

::: lean exr:fld-lean-zmod5
:::
