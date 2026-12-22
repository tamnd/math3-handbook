---
title: Bài tập
source: content/D1-discrete-mathematics/06-recurrence-relations/exercises.md
source_hash: "3e732e47"
translator: agent
reviewed_by: ""
---

::: exercise exr:rec-solve-distinct {level=1}
Giải mỗi hệ thức truy hồi với $n \ge 2$ và các giá trị ban đầu đã cho, rồi kiểm tra công thức của bạn với $a_2$ và $a_3$.

1. $a_n = 5a_{n-1} - 6a_{n-2}$, với $a_0 = 1$ và $a_1 = 4$.
2. $a_n = a_{n-1} + 2a_{n-2}$, với $a_0 = 2$ và $a_1 = 1$.
3. $a_n = 9a_{n-2}$, với $a_0 = 0$ và $a_1 = 6$.
:::

::: exercise exr:rec-characteristic {level=1}
Viết ra đa thức đặc trưng của mỗi hệ thức truy hồi, tìm các nghiệm của nó cùng với bội của chúng, và viết dạng của mọi nghiệm mà @thm:repeated-roots-solution cho.

1. $a_n = 2a_{n-1} + 3a_{n-2}$.
2. $a_n = 6a_{n-1} - 11a_{n-2} + 6a_{n-3}$. (Gợi ý: 1 là một nghiệm.)
3. $a_n = 2a_{n-1} - a_{n-2}$.
4. $a_n = a_{n-1} + a_{n-2} - a_{n-3}$.
:::

::: exercise exr:rec-first-order {level=1}
Giải mỗi hệ thức truy hồi với $n \ge 1$ bằng @thm:inhomogeneous-solution, và kiểm tra ba số hạng đầu.

1. $a_n = 3a_{n-1} + 2$, với $a_0 = 0$.
2. $a_n = a_{n-1} + 2n - 1$, với $a_0 = 0$.
3. $a_n = -a_{n-1} + 4$, với $a_0 = 1$.
:::

::: exercise exr:rec-hanoi-count {level=1}
Đánh số các đĩa của tháp Hà Nội là $1, \dots, n$ từ nhỏ nhất đến lớn nhất, và theo dõi lời giải của @prop:hanoi-moves.

1. Chứng tỏ rằng đĩa $n$ di chuyển một lần và đĩa $n - 1$ di chuyển hai lần. Đĩa $j$ di chuyển bao nhiêu lần? Kiểm tra rằng tổng các số lần này bằng $2^n - 1$.
2. Lời giải cần bao nhiêu bước với 10 đĩa, và đĩa nhỏ nhất di chuyển bao nhiêu lần?
3. Đĩa nhỏ nhất di chuyển ở những bước nào? So sánh với @fig:rec-hanoi.
:::

::: exercise exr:rec-domino-strip {level=2}
Cho $d_n$ là số cách lát một dải $2 \times n$ ô bằng quân domino, như trong @fig:rec-dominoes, với $d_0 = 1$.

1. Chứng tỏ rằng $d_n = d_{n-1} + d_{n-2}$ với $n \ge 2$, và suy ra $d_n = F_{n+1}$. (Hãy xét các ô của cột đầu tiên.)
2. Tìm một song ánh giữa các cách lát dải $2 \times n$ bằng quân domino và các cách lát dải $1 \times n$ bằng ô vuông và quân domino của @prop:rec-square-domino.
:::

::: exercise exr:rec-no-adjacent-ones {level=2}
Cho $w_n$ là số [[word|từ]] độ dài $n$ trên $\{0, 1\}$ không có hai chữ số 1 nào đứng cạnh nhau. Chẳng hạn $w_3 = 5$: 000, 001, 010, 100 và 101.

1. Chứng tỏ rằng $w_n = w_{n-1} + w_{n-2}$ với $n \ge 2$, và $w_n = F_{n+2}$.
2. Suy ra số tập con của $[n]$ không chứa hai số liên tiếp. Có bao nhiêu tập con như vậy của $[10]$?
3. Tìm số từ độ dài $n$ trên $\{0, 1, 2\}$ trong đó không có hai chữ cái khác không nào đứng cạnh nhau, bằng cách lập và giải một hệ thức truy hồi.
:::

::: exercise exr:rec-hanoi-adjacent {level=2}
Trong một biến thể của tháp Hà Nội, các cọc đứng thành một hàng. Một đĩa chỉ được di chuyển giữa hai cọc kề nhau: từ cọc 1 sang cọc 2, từ cọc 2 sang cọc 3, hoặc ngược lại. Tháp phải đi từ cọc 1 sang cọc 3.

1. Chứng tỏ rằng số bước ít nhất $a_n$ tuân theo $a_n = 3a_{n-1} + 2$, với $a_0 = 0$.
2. Giải hệ thức truy hồi này.
3. Chứng tỏ rằng lời giải này đi qua mọi cách xếp $n$ đĩa trên ba cọc mà không có đĩa nào nằm trên một đĩa nhỏ hơn. (Có $3^n$ cách xếp như vậy.)
:::

::: exercise exr:rec-inhomogeneous {level=2}
Dùng @prop:rec-particular để tìm một nghiệm riêng, rồi giải mỗi hệ thức truy hồi với $n \ge 1$.

1. $a_n = 2a_{n-1} + n$, với $a_0 = 0$.
2. $a_n = 2a_{n-1} + 2^n$, với $a_0 = 1$.
3. $a_n = 4a_{n-1} - 4a_{n-2} + 2^n$, với $n \ge 2$, với $a_0 = a_1 = 0$.
:::

::: exercise exr:rec-divide-conquer {level=2}
Một thuật toán nhân hai số có $n$ chữ số bằng ba phép nhân các số có $n/2$ chữ số, cùng một số phép cộng. Cho $K(n)$ là số bước, với $n$ là một lũy thừa của 2, với
$$ K(n) = 3K(n/2) + n , \qquad K(1) = 1 . $$
Đặt $n = 2^j$ và giải hệ thức truy hồi cho $k_j = K(2^j)$. Viết đáp số theo $n$, với $3^j = n^{\log_2 3}$, và so sánh nó với $n^2$ bước của phương pháp nhân học ở trường.
:::

::: exercise exr:rec-fibonacci-compute {level=2 compute=true}
Viết một chương trình tính $F_n$ theo ba cách: bằng vòng lặp của @alg:fib-iter với số nguyên 64 bit, bằng @alg:fast-doubling với số nguyên lớn, và bằng @prop:rec-fib-nearest với số dấu phẩy động độ chính xác kép.

1. Tìm $n$ nhỏ nhất mà giá trị dấu phẩy động sai, và $n$ nhỏ nhất mà vòng lặp 64 bit bị tràn số.
2. So sánh thời gian chạy của vòng lặp với số nguyên lớn và của phương pháp nhân đôi nhanh với $n = 10^4$, $10^5$ và $10^6$.
3. Kiểm tra đẳng thức Cassini $F_{n+1} F_{n-1} - F_n^2 = (-1)^n$ với $n \le 1000$.
:::

::: exercise exr:rec-binet-lean {level=2 lean=true}
Trong Lean với Mathlib, `Real.goldenRatio` là $\phi$ và `Real.goldenConj` là $\psi$; các ký hiệu `φ` và `ψ` dùng được sau `open scoped goldenRatio`. Định lý `Real.goldenRatio_sq` nói rằng `φ ^ 2 = φ + 1`, và `Real.coe_fib_eq` nói rằng với mỗi `n : ℕ`, `(Nat.fib n : ℝ) = (φ ^ n - ψ ^ n) / √5`.

1. Phát biểu @thm:binet với $n = 10$ trong Lean, và chứng minh nó từ `Real.coe_fib_eq`.
2. Chứng minh `φ ^ 3 = 2 * φ + 1` từ `Real.goldenRatio_sq` bằng `ring` hoặc `linear_combination`.
3. Dùng `Nat.fib_add_two` để chứng minh `Nat.fib 12 = 144` từng bước một, và so sánh với `decide`.
:::

::: lean exr:rec-binet-lean
:::

::: exercise exr:rec-repeated-root {level=3}
1. Giải $a_n = 4a_{n-1} - 4a_{n-2}$ với $a_0 = 1$ và $a_1 = 4$.
2. Cho $s_n = 0^2 + 1^2 + \dots + n^2$. Chứng tỏ rằng $(s_n)$ tuân theo đa thức $(x - 1)^4$, theo nghĩa của Mục 3. Suy ra $s_n$ là một đa thức theo $n$ bậc không quá 3, và tìm nó từ $s_0, s_1, s_2, s_3$.
3. Tổng quát hơn, chứng tỏ rằng $n^j r^n$ tuân theo $(x - r)^m$ mỗi khi $j < m$, mà không dùng @thm:repeated-roots-solution: hãy dùng @lem:rec-peel và @lem:rec-step.
:::

::: exercise exr:rec-binet-identities {level=3}
Dùng @thm:binet và @eq:rec-phi-facts để chứng minh, với mọi $n \ge 1$:

1. Đẳng thức Cassini $F_{n+1} F_{n-1} - F_n^2 = (-1)^n$.
2. $F_n^2 + F_{n+1}^2 = F_{2n+1}$.
3. Cho $L_n = \phi^n + \psi^n$. Chứng tỏ rằng $L_0 = 2$, $L_1 = 1$ và $L_n = L_{n-1} + L_{n-2}$, nên mỗi $L_n$ là một số nguyên. Đây là các số Lucas. Sau đó chứng minh $L_n = F_{n-1} + F_{n+1}$ và $F_{2n} = F_n L_n$.
:::

::: exercise exr:rec-fibonacci-gcd {level=3}
1. Chứng tỏ rằng $\gcd(F_n, F_{n+1}) = 1$ với mọi $n \ge 0$.
2. Dùng @prop:rec-doubling để chứng tỏ rằng $F_m$ chia hết $F_{km}$ với mọi $k, m \ge 1$.
3. Chứng tỏ rằng $\gcd(F_m, F_n) = F_{\gcd(m, n)}$. (Gợi ý: chứng tỏ rằng $\gcd(F_{m+n}, F_m) = \gcd(F_n, F_m)$, rồi theo các bước của thuật toán Euclid trên $m$ và $n$.)
:::

::: exercise exr:rec-regions-space {level=3}
1. Vẽ $n$ đường tròn trong mặt phẳng sao cho mỗi hai đường tròn cắt nhau tại hai điểm và không có ba đường tròn nào đi qua cùng một điểm. Lập một hệ thức truy hồi cho số miền, và chứng tỏ rằng nó bằng $n^2 - n + 2$ với $n \ge 1$.
2. Các mặt phẳng trong không gian ở vị trí tổng quát khi mỗi ba mặt phẳng cắt nhau tại một điểm, không có bốn mặt phẳng nào cắt nhau tại một điểm, và không có hai mặt phẳng nào song song. Chứng tỏ rằng $n$ mặt phẳng như vậy cắt không gian thành $P_n = P_{n-1} + L_{n-1}$ miền, trong đó $L_{n-1}$ là số đếm của @prop:lines-regions. Suy ra $P_n = \frac{n^3 + 5n + 6}{6}$.
:::

::: exercise exr:rec-squaring-lucas {level=3}
Cho $a_0 = 3$ và $a_{n+1} = a_n^2 - 2$.

1. Tính $a_1$, $a_2$ và $a_3$.
2. Cho $x = \phi^2$. Chứng tỏ rằng $x + 1/x = 3$, và chứng minh bằng quy nạp rằng $a_n = x^{2^n} + x^{-2^n}$.
3. Suy ra $a_n = L_{2^{n+1}}$, với các số Lucas của @exr:rec-binet-identities, và chứng tỏ rằng $a_n$ là số nguyên gần $\phi^{2^{n+1}}$ nhất.
:::

::: exercise exr:rec-pisano {level=4 source=wall1960}
Cho $m \ge 2$. Bài tập này nghiên cứu số dư của các số Fibonacci khi chia cho $m$, như D. D. Wall đã làm năm 1960 [@wall1960].

1. Chứng tỏ rằng các cặp $(F_n \bmod m, F_{n+1} \bmod m)$ với $n \ge 0$ nhận không quá $m^2$ giá trị, nên có hai cặp bằng nhau. Dùng quy tắc theo chiều ngược lại, $F_{n-1} = F_{n+1} - F_n$, để chứng tỏ rằng dãy $(F_n \bmod m)$ tuần hoàn ngay từ đầu: có một $p \ge 1$ với $F_{n+p} \equiv F_n \pmod m$ với mọi $n$. Cho $\pi(m)$ là $p$ nhỏ nhất như vậy.
2. Chứng tỏ rằng $\pi(2) = 3$ và $\pi(5) = 20$.
3. Chứng tỏ rằng $\pi(10)$ là bội chung nhỏ nhất của $\pi(2)$ và $\pi(5)$, và suy ra $\pi(10) = 60$. Vậy chữ số cuối của các số Fibonacci lặp lại với chu kỳ 60.
4. Chứng tỏ rằng $F_{\pi(m)} \equiv 0$ và $F_{\pi(m)+1} \equiv 1 \pmod m$, và $\pi(m) \le m^2$.
:::

## Cùng trao đổi

- Trong mỗi bài toán của Mục 1, ta cắt một đối tượng cỡ $n$ thành một đối tượng nhỏ hơn và một phần nhỏ. Cùng với một người bạn, hãy chọn một bài toán đếm của Chương 1 hoặc Chương 2 và tìm một cách cắt như vậy cho nó.
- Công thức Binet chứa căn bậc hai của 5, nhưng giá trị của nó luôn là một số nguyên. Hãy thảo luận vì sao điều này không mâu thuẫn, và $\psi^n$ đóng vai trò gì trong đó.
- Các định lý của Mục 2 và Mục 3 đưa một câu hỏi về các dãy vô hạn về một câu hỏi về một đa thức bậc $k$. Hãy thảo luận phần nào của công việc vẫn còn khó trong thực hành.
- Khi nào một công thức cho $F_n$ có ích hơn một chương trình nhanh, và khi nào thì ngược lại? Hãy dùng kết quả của chương trình Go ở Mục 5.
- Một phỏng đoán từ các số hạng đầu có thể sai, như trong @pit:rec-guess. Hãy thảo luận điều gì khiến bạn tin một phỏng đoán, và điều gì khiến bạn chứng minh nó.
