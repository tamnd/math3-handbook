---
title: "Bài tập"
source: content/D5-coding-theory/06-cyclic-codes/exercises.md
source_hash: "288668f3"
translator: agent
reviewed_by: ""
---

::: exercise exr:cycc-length-nine {level=1}
Dùng các lớp kề chia đường tròn của 2 modulo 9 để liệt kê các đa thức sinh và số chiều của mọi mã cyclic nhị phân độ dài 9.
:::

::: exercise exr:cycc-sum-zero {level=1}
Chứng tỏ rằng mã gồm mọi từ của $\mathbb{F}_q^n$ có $c_0 + \dots + c_{n-1} = 0$ là mã cyclic với đa thức sinh $x - 1$. Tìm đa thức kiểm tra và mã đối ngẫu của nó. Với những $q$ và $n$ nào thì mã này chứa từ $11 \dots 1$?
:::

::: exercise exr:cycc-other-seven {level=1}
Cho $C$ là mã cyclic nhị phân độ dài 7 với $g = 1 + x^2 + x^3$. Tìm đa thức kiểm tra của nó, một ma trận kiểm tra chẵn lẻ theo @thm:cycc-dual, và từ mã có bốn chữ cái cuối là $1100$.
:::

::: exercise exr:cycc-smallest {level=2}
Cho $c$ là một từ độ dài $n$ trên $\mathbb{F}_q$. Chứng minh rằng mã cyclic nhỏ nhất chứa $c$ có đa thức sinh $\gcd(c(x), x^n - 1)$. Tìm mã cyclic nhị phân nhỏ nhất độ dài 7 chứa $1111000$.
:::

::: exercise exr:cycc-lattice {level=2}
Cho $C_1$ và $C_2$ là các mã cyclic độ dài $n$ trên $\mathbb{F}_q$ với các đa thức sinh $g_1$ và $g_2$. Chứng minh rằng $C_1 \cap C_2$ và $C_1 + C_2$ là mã cyclic, và tìm đa thức sinh của chúng. Với $\gcd(n, q) = 1$, hãy tìm lũy đẳng sinh của $C_1 \cap C_2$.
:::

::: exercise exr:cycc-dual-zeros {level=2}
Cho $\gcd(n, q) = 1$, và cho $C$ là một mã cyclic độ dài $n$ trên $\mathbb{F}_q$ với tập xác định $T$. Chứng minh rằng tập xác định của $C^{\perp}$ là $\{ -j : j \notin T \}$. Suy ra rằng $C \subseteq C^{\perp}$ đúng khi với mỗi $j$, chính nó hoặc số đối $-j$ của nó nằm trong $T$, và rằng không có mã cyclic nào có độ dài này là tự đối ngẫu.
:::

::: exercise exr:cycc-four-codes {level=2}
Cho $n \ge 2$ và $\gcd(n, q) = 1$. Chứng minh rằng có đúng bốn mã cyclic độ dài $n$ trên $\mathbb{F}_q$ khi và chỉ khi $n$ là số nguyên tố và $q$ sinh ra nhóm $(\mathbb{Z}/n\mathbb{Z})^\times$. Với $q = 2$, điều này xảy ra với những số nguyên tố $n < 20$ nào?
:::

::: exercise exr:cycc-crc16 {level=2}
Một phép kiểm tra 16 bit dùng $g = x^{16} + x^{12} + x^5 + 1$ trên $\mathbb{F}_2$. Phép thử `TestCRC` tìm được rằng $x$ có cấp $32767$ modulo $g$.

1. Chứng minh rằng $x + 1$ chia hết $g$. Suy ra rằng mọi số lẻ lỗi đều được phát hiện, trong các khối có độ dài bất kỳ.
2. Chứng minh rằng hai lỗi được phát hiện trong các khối có nhiều nhất $32767$ bit, và hãy cho hai lỗi trong một khối $32768$ bit không được phát hiện.
3. Trong các cụm lỗi độ dài 17 có vị trí đầu tiên cho trước, tỉ lệ không được phát hiện là bao nhiêu?
:::

::: exercise exr:cycc-hamming-q {level=2}
Cho $r \ge 2$ và $n = (q^r - 1)/(q - 1)$ với $\gcd(r, q - 1) = 1$. Cho $\beta$ sinh ra $\mathbb{F}_{q^r}^\times$ và đặt $\alpha = \beta^{q-1}$. Chứng minh rằng $\gcd(n, q - 1) = 1$. Sau đó chứng minh rằng không có hai phần tử nào trong $1, \alpha, \dots, \alpha^{n-1}$ tỉ lệ với nhau trên $\mathbb{F}_q$. Suy ra rằng $\operatorname{Ham}(r, q)$ tương đương với mã cyclic có tập xác định $K_1$.
:::

::: exercise exr:cycc-repeated {level=2}
Cho $n = 2^a$ với $a \ge 1$ và $q = 2$.

1. Liệt kê các mã cyclic nhị phân độ dài $n$, và chứng tỏ rằng trong hai mã bất kỳ, mã này chứa mã kia.
2. Chứng tỏ rằng mã với $g = (1 + x)^{n/2}$ gồm các từ $(u, u)$ với $u \in \mathbb{F}_2^{n/2}$.
3. Chứng minh rằng $f^n = f(1)$ với mọi $f \in R_n$. Suy ra rằng 0 và 1 là các lũy đẳng duy nhất của $R_n$. Những mã cyclic nào có một phần tử $e$ như trong @thm:cycc-idempotent?
:::

::: exercise exr:cycc-idempotent-power {level=3}
Hãy chứng minh @thm:cycc-idempotent mà không dùng thuật toán Euclid. Cho $\gcd(n, q) = 1$, gọi $m$ là cấp của $q$ modulo $n$, và gọi $g$ là đa thức sinh của $C$. Dùng @prop:cycc-crt để chứng tỏ rằng $e = g^{q^m - 1}$, tính trong $R_n$, có mọi tính chất của định lý. Kiểm tra điều này với $n = 7$ và $g = 1 + x + x^3$.
:::

::: exercise exr:cycc-perfect-differences {level=3}
Trong @thm:cycc-square-root, cho $p \equiv 3 \pmod 4$ và giả sử $p = d^2 - d + 1$. Cho $c$ là một từ mã trọng số $d$ và gọi $B$ là tập các vị trí của các chữ số 1 của nó. Chứng minh rằng mọi thặng dư khác không modulo $p$ bằng $i - i'$ với đúng một cặp $(i, i')$ trong $B \times B$.
:::

::: exercise exr:cycc-burst-correct {level=3}
Cho $C$ là một mã cyclic $[n, k]_q$ với $k \ge 1$. Giả sử các cụm lỗi độ dài nhiều nhất $b$ có hội chứng khác 0 và đôi một khác nhau, để $C$ sửa được chúng. Chứng minh rằng $n - k \ge 2b$. Sau đó, hãy kiểm tra bằng chương trình rằng mã cyclic nhị phân độ dài 15 với $g = 1 + x^3 + x^4 + x^5 + x^6$ sửa được mọi cụm lỗi độ dài nhiều nhất 3.
:::

::: exercise exr:cycc-qr-self-dual {level=4 source=huffmanpless2003}
Cho $C$ là một mã thặng dư bậc hai nhị phân có độ dài nguyên tố $p$, với tập xác định $Q$.

1. Cho $p \equiv 7 \pmod 8$. Chứng minh rằng $C^{\perp}$ là mã con gồm các từ có trọng số chẵn của $C$, và mã mở rộng $\widehat{C}$ là tự đối ngẫu.
2. Với cùng $p$ đó, chứng minh rằng mọi trọng số của $\widehat{C}$ đều chia hết cho 4. Suy ra rằng khoảng cách tối thiểu của $C$ đồng dư với 3 modulo 4, và nó ít nhất là 11 khi $p = 47$.
3. Cho $p \equiv 1 \pmod 8$. Chứng minh rằng $C^{\perp}$ là mã con gồm các từ có trọng số chẵn của mã thặng dư bậc hai còn lại.
:::

::: exercise exr:cycc-qr-weights {level=3 compute=true}
Hãy dùng @alg:cycc-qr để tính, với mọi trọng số $w$, số $A_w$ các từ mã có trọng số đó trong một mã thặng dư bậc hai nhị phân độ dài $p = 7$, $17$, $23$ và $31$. Kiểm tra rằng $(p + 1 - 2i) A_{2i-1} = 2i A_{2i}$ với $1 \le i \le (p-1)/2$. Sau đó chứng minh đẳng thức này từ @prop:cycc-gleason-prange.
:::

::: exercise exr:cycc-lean-factor {level=2 lean=true}
Trong Lean 4 với Mathlib, hãy chứng minh rằng $x^7 - 1 = (x + 1)(x^3 + x + 1)(x^3 + x^2 + 1)$ trong `Polynomial (ZMod 2)`. Trước hết hãy chứng tỏ rằng $2 = 0$ trong vành này.
:::
