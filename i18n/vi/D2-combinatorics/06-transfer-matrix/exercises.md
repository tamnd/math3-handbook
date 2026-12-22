---
title: Bài tập
source: content/D2-combinatorics/06-transfer-matrix/exercises.md
source_hash: "80e5812f"
translator: agent
reviewed_by: ""
---

::: exercise exr:tfm-state-matrices {level=1}
1. Viết ma trận chuyển của các từ trên 0 và 1 không chứa khối 00, và đếm các từ độ dài 3.
2. Viết ma trận chuyển của các từ trên $a$, $b$ và $c$ trong đó $a$ không bao giờ đứng ngay trước $b$, với chữ cái cuối làm trạng thái. Đếm các từ độ dài 3 bằng ma trận, và đếm lại bằng cách bỏ đi các từ chứa $ab$.
:::

::: exercise exr:tfm-pay-twenty {level=1 compute=true}
1. Tìm số cách trả 20 bằng các đồng xu 1, 2 và 5 từ @eq:tfm-coins, bằng cách đếm các cách dùng $j$ đồng xu 5 với $j = 0, \dots, 4$.
2. So sánh với số nguyên gần $(n + 4)^2/20$ nhất, như trong @sec:tfm-rational.
:::

::: exercise exr:tfm-domino-two-six {level=1}
1. Dải $2 \times 6$ có bao nhiêu phép lát domino?
2. Có bao nhiêu phép lát trong số đó có đúng hai quân domino dựng đứng?
3. Viết hành trình trạng thái của phép lát có hai quân domino nằm ngang ở bên trái và các quân còn lại dựng đứng.
:::

::: exercise exr:tfm-no-three-ones {level=2 lean=true}
Gọi $b_n$ là số từ độ dài $n$ trên 0 và 1 không có ba số một kề nhau.

1. Dùng các trạng thái 0, 1 và 2, số các số một ở cuối từ, để viết một ma trận chuyển.
2. Chứng tỏ rằng $\sum_n b_n x^n = (1 + x + x^2)/(1 - x - x^2 - x^3)$, và tính $b_n$ với $n \le 7$.
:::

::: exercise exr:tfm-cyclic-words {level=2}
Một từ vòng độ dài $n$ là một từ $a_1 \cdots a_n$ trong đó $a_n$ cũng được coi là kề với $a_1$.

1. Chứng tỏ rằng số từ vòng độ dài $n$ trên 0 và 1 không có hai số một kề nhau là $\operatorname{tr}(A^n)$ với ma trận của @fig:tfm-state-graph.
2. Dùng @thm:tfm-cycle-trace để chứng tỏ rằng số này là số Lucas $L_n = \varphi^n + (-1/\varphi)^n$, với $L_1 = 1$ và $L_2 = 3$.
:::

::: exercise exr:tfm-multiples-of-three {level=2 lean=true}
Đọc một từ trên 0 và 1 như một số trong cơ số 2, với chữ cái đầu là chữ số cao nhất.

1. Dựng một ôtômat hữu hạn với các trạng thái 0, 1 và 2, số dư modulo 3 của số đã đọc đến lúc đó, chấp nhận các bội của 3.
2. Chứng tỏ rằng số từ độ dài $n$ mà nó chấp nhận là $(2^n + 2)/3$ với $n$ chẵn và $(2^n + 1)/3$ với $n$ lẻ.
:::

::: lean exr:tfm-multiples-of-three
:::

::: exercise exr:tfm-short-patterns {level=2}
1. Tìm các đa thức tương quan của 010 và 011.
2. Tìm các hàm sinh của các từ nhị phân tránh mỗi mẫu, và tám hệ số đầu của chúng.
3. Chứng tỏ rằng số từ độ dài $n$ tránh 011 là $F_{n+3} - 1$.
:::

::: exercise exr:tfm-path-walks {level=2}
Cho $A$ là ma trận kề của đường đi có các đỉnh 1, 2 và 3.

1. Tính $\det(I - xA)$ và phần tử $(1, 3)$ của $(I - xA)^{-1}$ theo @prop:tfm-cramer-entries.
2. Suy ra số hành trình độ dài $n$ từ 1 đến 3.
:::

::: exercise exr:tfm-kasteleyn-small {level=2 compute=true}
1. Tính @eq:tfm-kasteleyn cho các bảng $3 \times 4$ và $4 \times 4$.
2. Chạy `Domino` của `examples/D2/transfer` cho cùng các bảng đó và cho bảng $6 \times 6$, và so sánh với @eq:tfm-kasteleyn.
:::

::: exercise exr:tfm-converse {level=3}
Cho $f$ là một tựa đa thức chu kỳ $N$ và bậc $d$.

1. Chứng tỏ rằng $\sum_n n^j y^n$ là một thương của các đa thức với mẫu số $(1 - y)^{j+1}$.
2. Đặt $y = x^N$ và suy ra rằng $\sum_n f(n) x^n = P(x)/(1 - x^N)^{d+1}$ với $\deg P < N(d + 1)$.
:::

::: exercise exr:tfm-domino-three-formula {level=3 compute=true}
1. Dùng @eq:tfm-domino-3n để chứng tỏ rằng số phép lát của dải $3 \times 2k$ là
$$ t_{2k} = \frac{(3 + \sqrt 3)(2 + \sqrt 3)^k + (3 - \sqrt 3)(2 - \sqrt 3)^k}{6} . $$
2. Suy ra rằng $t_{2k}$ là số nguyên gần $(3 + \sqrt 3)(2 + \sqrt 3)^k / 6$ nhất, và kiểm tra điều này với $k \le 5$.
:::

::: exercise exr:tfm-waiting-bounds {level=3}
1. Chứng tỏ rằng thời gian chờ trung bình của @prop:tfm-waiting-time cho một mẫu nhị phân độ dài $k$ nằm giữa $2^k$ và $2^{k+1} - 2$.
2. Những mẫu nào đạt mỗi cận?
3. Liệt kê thời gian chờ của tám mẫu độ dài 3, và tìm số chẵn nằm giữa hai cận mà không được đạt.
:::

::: exercise exr:tfm-frobenius {level=3}
Cho $a$ và $b$ là các số nguyên dương với $\gcd(a, b) = 1$.

1. Chứng tỏ rằng mỗi số nguyên $n$ viết được thành $n = ia + jb$ với $0 \le i < b$ theo đúng một cách.
2. Suy ra rằng $n$ trả được bằng các đồng xu $a$ và $b$ đúng khi $j \ge 0$ trong cách viết đó.
3. Chứng tỏ rằng $ab - a - b$ không trả được và mọi số nguyên lớn hơn đều trả được.
:::

::: exercise exr:tfm-penney-replies {level=3 compute=true}
1. Dùng @cor:tfm-penney để tìm tỉ lệ cược của nước đáp $\bar b a b$ chống lại mỗi mẫu $abc$ độ dài 3.
2. Chứng tỏ rằng không mẫu độ dài 3 nào thắng mọi mẫu khác, và tỉ lệ cược của nước đáp tốt nhất luôn ít nhất là $2 : 1$.
:::

::: exercise exr:tfm-overlaps {level=4 source=guibasodlyzko1981}
Guibas và Odlyzko đã so sánh số từ tránh hai mẫu cùng độ dài.

1. Chứng tỏ rằng hai mẫu có cùng đa thức tương quan được tránh bởi cùng số từ ở mỗi độ dài.
2. Đọc đa thức tương quan $c_w$ tại $x = 1/2$ như một số nhị phân. Chứng tỏ rằng nếu $c_u(1/2) > c_v(1/2)$, thì với $n$ lớn có nhiều từ độ dài $n$ tránh $u$ hơn tránh $v$.
:::

::: exercise exr:tfm-kasteleyn-entropy {level=4 source=kasteleyn1961}
Gọi $T_n$ là số phép lát domino của bảng $2n \times 2n$.

1. Viết $\log T_n$ từ @eq:tfm-kasteleyn thành một tổng kép, và chứng tỏ rằng $(\log T_n)/(4n^2)$ dần tới $\frac{1}{\pi^2} \int_0^{\pi/2} \int_0^{\pi/2} \log(4 \cos^2 s + 4 \cos^2 t) \, ds \, dt$.
2. Dùng giá trị $G/\pi$ của tích phân, với hằng số Catalan $G$, để so sánh $T_4^{1/64}$ với $e^{G/\pi}$.
:::

::: exercise exr:tfm-cospectral {level=4 source=stanley2012}
1. Chứng tỏ rằng hai đồ thị có các ma trận kề cùng đa thức đặc trưng thì có cùng số hành trình đóng ở mỗi độ dài.
2. Chứng tỏ rằng hình sao $K_{1,4}$ và chu trình $C_4$ thêm một đỉnh cô lập có cùng đa thức đặc trưng, dù chúng không đẳng cấu.
3. Chúng có cùng tổng số hành trình độ dài $n$ không?
:::
