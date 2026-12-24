---
title: "Bài tập"
source: content/D7-extremal-combinatorics/09-polynomial-method/exercises.md
source_hash: "f0414d9c"
translator: agent
reviewed_by: ""
---

::: exercise exr:capm-third-card {level=1}
Các lá bài là 81 điểm của $\mathbb{F}_3^4$.

1. Lá bài nào tạo thành một đường thẳng cùng với $(0, 1, 2, 1)$ và $(2, 1, 0, 0)$?
2. Có bao nhiêu đường thẳng chứa một lá bài cho trước?
3. Khi kết thúc một ván chơi, 78 lá bài đã được lấy đi thành 26 đường thẳng. Chứng minh rằng ba lá bài cuối cùng tạo thành một đường thẳng. (Tổng của tất cả 81 điểm là bao nhiêu?)
:::

::: exercise exr:capm-bowl {level=1}
Chứng minh rằng chín điểm $(a, b, a^2 + b^2)$ với $a, b \in \mathbb{F}_3$ là một tập mũ trong $\mathbb{F}_3^3$. (Với ba phần tử có tổng bằng 0, tổng các bình phương của chúng là bao nhiêu?)
:::

::: exercise exr:capm-m-three {level=1}
Liệt kê mọi đơn thức của $x_1, x_2, x_3$ với các số mũ không vượt quá 2 và bậc toàn phần không vượt quá 2, và suy ra rằng $M(3) = 10$. Trong 27 đơn thức có các số mũ không vượt quá 2, có bao nhiêu đơn thức có bậc đúng bằng 3?
:::

::: exercise exr:capm-product-rank {level=1}
Cho $u, v, w$ là các hàm lần lượt trên các tập hữu hạn $A$, $B$ và $C$ với giá trị trong một trường $F$, và đặt $T(x, y, z) = u(x) \, v(y) \, w(z)$. Hạng lát của $T$ là bao nhiêu? Cho một ví dụ về một hàm có hạng lát 1 mà không có dạng này.
:::

::: exercise exr:capm-all-functions {level=2}
Cho $p$ là một số nguyên tố và $n \ge 1$.

1. Với $a \in \mathbb{F}_p^n$, tìm một đa thức có các số mũ không vượt quá $p - 1$, bằng 1 tại $a$ và bằng 0 tại mọi điểm khác.
2. Chứng minh rằng mỗi hàm $\mathbb{F}_p^n \to \mathbb{F}_p$ được cho bởi đúng một đa thức có các số mũ không vượt quá $p - 1$.
3. Cho $g : \mathbb{F}_p^n \to \mathbb{F}_p$ bằng 0 tại mọi điểm trừ một điểm. Bậc toàn phần của đa thức ứng với $g$ là bao nhiêu?
:::

::: exercise exr:capm-cauchy-davenport {level=2}
Cho $p$ là một số nguyên tố, và cho $A, B \subseteq \mathbb{F}_p$ khác rỗng. Gọi $A + B$ là tập mọi tổng $a + b$ với $a \in A$ và $b \in B$. Chứng minh rằng
$$ \lvert A + B \rvert \ge \min(p, \; \lvert A \rvert + \lvert B \rvert - 1) . $$

1. Trước hết, cho $\lvert A \rvert + \lvert B \rvert > p$. Chứng minh rằng $A + B = \mathbb{F}_p$.
2. Bây giờ cho $\lvert A \rvert + \lvert B \rvert \le p$. Giả sử $A + B$ nằm trong một tập $C$ có $\lvert A \rvert + \lvert B \rvert - 2$ phần tử, và xét $\prod_{c \in C} (x + y - c)$.
:::

::: exercise exr:capm-double-cover {level=2}
Cho $n \ge 1$. Xét $m$ siêu phẳng trong $\mathbb{R}^n$, trong đó cùng một siêu phẳng có thể xuất hiện nhiều hơn một lần. Giả sử mỗi đỉnh khác 0 của $\{0, 1\}^n$ được phủ ít nhất hai lần, và không siêu phẳng nào chứa 0. Chứng minh rằng $m \ge n + 1$, và có thể đạt được $m = n + 1$.
:::

::: exercise exr:capm-permutation {level=2}
Cho $p$ là một số nguyên tố và $1 \le k < p$. Cho $a_1, \dots, a_k \in \mathbb{F}_p$ là các phần tử bất kỳ, và cho $b_1, \dots, b_k \in \mathbb{F}_p$ đôi một khác nhau. Chứng minh rằng có một hoán vị $\sigma$ của $\{1, \dots, k\}$ sao cho các tổng $a_1 + b_{\sigma(1)}, \dots, a_k + b_{\sigma(k)}$ đôi một khác nhau [@alon2000].

1. Viết khẳng định này thành một điều kiện cho $f = \prod_{i < j} (x_i - x_j)(a_i + x_i - a_j - x_j)$ trên lưới $\{b_1, \dots, b_k\}^k$.
2. Dùng $\prod_{i < j} (x_j - x_i) = \sum_{\pi} \operatorname{sgn}(\pi) \, x_1^{\pi(1)} \cdots x_k^{\pi(k)}$, trong đó $\pi$ chạy qua các song ánh từ $\{1, \dots, k\}$ đến $\{0, \dots, k-1\}$, để tìm hệ số của $x_1^{k-1} \cdots x_k^{k-1}$ trong $f$.
:::

::: exercise exr:capm-line-counts {level=2}
Cho $A \subseteq \mathbb{F}_3^n$ là một tập mũ có $s$ điểm.

1. Có bao nhiêu đường thẳng của $\mathbb{F}_3^n$ có đúng hai điểm, đúng một điểm và không có điểm nào trong $A$?
2. So sánh các số này cho tập mũ tích $\{0, 1\}^2 \times \{0, 1\}^2$ và cho tập mũ có 20 điểm trong không gian 4 chiều.
3. Một tập mũ được gọi là *đầy đủ* nếu ta không thể thêm điểm nào vào nó. Chứng minh rằng tích của hai tập mũ đầy đủ là đầy đủ. Suy ra rằng $\{0, 1\}^n$ là một tập mũ đầy đủ với mỗi $n \ge 1$, mặc dù tập này không phải là một tập mũ lớn nhất với $n \ge 3$.
:::

::: exercise exr:capm-matrix-rank {level=2}
Cho $M : A \times B \to F$ là một ma trận, với các tập hữu hạn $A$ và $B$.

1. Chứng minh rằng hạng của $M$ là số $r$ nhỏ nhất sao cho $M(x, y)$ là tổng của $r$ tích $u(x) \, g(y)$. Vậy hạng chính là hạng lát cho hai biến.
2. Cho $C$ là một tập hữu hạn khác rỗng, và đặt $T(x, y, z) = M(x, y)$ trên $A \times B \times C$. Hạng lát của $T$ là bao nhiêu?
:::

::: exercise exr:capm-diagonal-k {level=2}
Cho $k \ge 2$. Với các hàm $k$ biến trên $A^k$, một lát là tích của một hàm theo một biến và một hàm theo $k - 1$ biến còn lại. Cho $T : A^k \to F$ khác 0 đúng tại các điểm $(x, x, \dots, x)$. Chứng minh bằng quy nạp theo $k$ rằng hạng lát của $T$ là $\lvert A \rvert$.
:::

::: exercise exr:capm-field-five {level=2}
Cho $A \subseteq \mathbb{F}_5^n$ không chứa ba điểm khác nhau $x, y, z$ với $x + z = 2y$. Gọi $M_5(n)$ là số các $\alpha \in \{0, 1, 2, 3, 4\}^n$ với $\alpha_1 + \dots + \alpha_n \le \frac{4n}{3}$.

1. Chứng minh rằng $\lvert A \rvert \le 3 M_5(n)$.
2. Tính $M_5(4)$ bằng tay, và so sánh cận này với $5^4$.
:::

::: exercise exr:capm-optimum {level=3}
Đặt $\varphi(u) = u^{-2/3} (1 + u + u^2)$ với $0 < u \le 1$.

1. Chứng minh rằng $\varphi$ đạt giá trị nhỏ nhất tại nghiệm dương $u_0$ của $4u^2 + u - 2 = 0$.
2. Chứng minh rằng $\varphi(u_0) = \frac 38 \big( 207 + 33 \sqrt{33} \big)^{1/3}$. (Dùng phương trình của $u_0$ để viết $\varphi(u_0)^3$ mà không có các lũy thừa bậc cao của $u_0$.)
:::

::: exercise exr:capm-other-equations {level=3}
Cho $p$ là một số nguyên tố và $n \ge 1$.

1. Cho $p \ge 5$. Tìm một tập gồm $p^{n-1}$ điểm trong $\mathbb{F}_p^n$ không chứa các điểm $x, y, z$ nào, khác nhau hay không, với $x + y + z = 0$. Bước nào trong chứng minh của @thm:capm-ellenberg-gijswijt không còn đúng với phương trình này?
2. Cho $a, b, c \in \mathbb{F}_p$ khác 0 với $a + b + c = 0$. Cho $A \subseteq \mathbb{F}_p^n$ không chứa ba điểm khác nhau nào với $ax + by + cz = 0$. Chứng minh rằng có một số $\theta_p < p$, chỉ phụ thuộc vào $p$, với $\lvert A \rvert \le 3 \, \theta_p^n$.
:::

::: exercise exr:capm-more-values {level=3}
Cho $D \ge 3$. Ta gọi ba vectơ khác nhau trong $\{0, 1, \dots, D-1\}^n$ là một hoa hướng dương nếu tại mỗi tọa độ, ba giá trị của chúng bằng nhau cả ba hoặc đôi một khác nhau. Cho $\mathcal{F} \subseteq \{0, 1, \dots, D-1\}^n$ không chứa hoa hướng dương nào.

1. Cho $D = 3$. Chứng minh rằng $\lvert \mathcal{F} \rvert \le 3 M(n)$.
2. Chứng minh với mọi $D \ge 3$ rằng $\lvert \mathcal{F} \rvert \le \big( \frac D3 \cdot 2.7552 \big)^n$. (Tại mỗi tọa độ, chọn ngẫu nhiên ba trong $D$ giá trị.)
3. Kết quả này cho cận nào với $D = 4$, và tại sao nó tốt hơn cận tầm thường với mọi $D$?
:::

::: exercise exr:capm-olson {level=3}
Cho $q_1, \dots, q_r$ là các lũy thừa của cùng một số nguyên tố $p$ với $q_i \ge 2$, đặt $G = \mathbb{Z}_{q_1} \times \dots \times \mathbb{Z}_{q_r}$, và cho $m > \sum_{i=1}^{r} (q_i - 1)$. Bài tập này chứng minh một định lý của J. Olson [@olson1969]: trong $m$ phần tử bất kỳ $g_1, \dots, g_m$ của $G$, có lặp lại hay không, luôn có một hoặc nhiều phần tử với tổng bằng 0.

1. Cho $q$ là một lũy thừa của $p$. Chứng minh rằng với các số nguyên $s \ge 1$, số $\binom{s-1}{q-1}$ đồng dư với 1 modulo $p$ nếu $q$ chia hết $s$, và đồng dư với 0 modulo $p$ nếu không. (Dùng $(1 + t)^q \equiv 1 + t^q$ modulo $p$.)
2. Cho $a_1, \dots, a_m \ge 1$ là các số nguyên. Tìm một đa thức $P \in \mathbb{F}_p[x_1, \dots, x_m]$ có bậc toàn phần không vượt quá $q - 1$, bằng 1 tại các điểm $x \in \{0, 1\}^m$ với $\sum_j a_j x_j \equiv 0$ modulo $q$, và bằng 0 tại mọi điểm khác của $\{0, 1\}^m$. (Xét hệ số của $t^k$ trong $\prod_j \big( 1 + x_j ((1 + t)^{a_j} - 1) \big)$.)
3. Chứng minh định lý bằng @thm:capm-nullstellensatz.
4. Cho $q$ là một lũy thừa của một số nguyên tố. Chứng minh rằng một đồ thị hữu hạn không có khuyên, có bậc trung bình lớn hơn $2q - 2$ và bậc lớn nhất không vượt quá $2q - 1$, chứa một đồ thị con chính quy bậc $q$.
:::

::: exercise exr:capm-dimension-four {level=4 source=davismaclagan2003}
Chứng minh rằng một tập mũ trong $\mathbb{F}_3^4$ có không quá 20 điểm. Giả sử $A$ là một tập mũ với 21 điểm. Không gian này có 40 lớp, mỗi lớp gồm ba siêu phẳng song song. Với mỗi lớp, gọi $P$ là số cặp điểm của $A$ nằm trong cùng một siêu phẳng của lớp, và $T$ là số bộ ba như vậy.

1. Chứng minh rằng tổng của $P$ trên mọi lớp là $13 \binom{21}{2} = 2730$, và tổng của $T$ là $4 \binom{21}{3} = 5320$.
2. Ba siêu phẳng của một lớp có thể có những số điểm nào? Tính $3T - 16P$ trong mọi trường hợp.
3. Suy ra rằng mỗi lớp có các số $9, 9, 3$ hoặc $7, 7, 7$, và tìm một mâu thuẫn.
:::

::: exercise exr:capm-compute-m {level=2 compute=true}
Viết một chương trình cho $M(n)$ với các số nguyên chính xác.

1. Tìm mọi chữ số của $M(100)$, và kiểm tra căn của số này trong bảng của @sec:capm-computing.
2. Với những $n$ nào thỏa mãn $2 \le n \le 100$, số $M(n)^{1/n}$ nhỏ hơn $M(n-1)^{1/(n-1)}$? Giải thích quy luật này.
3. Số $n$ lớn nhất mà $3M(n)$ lớn hơn một phần trăm của $3^n$ là bao nhiêu?
:::

::: exercise exr:capm-lean {level=2 lean=true}
Phát biểu và chứng minh trong Lean với Mathlib: mỗi tập 5 điểm của mặt phẳng trên trường `ZMod 3` chứa ba điểm khác nhau với tổng bằng 0. Mặt phẳng chỉ có $2^9 = 512$ tập con, và 126 tập trong số đó có 5 điểm, nên nhân (kernel) của Lean có thể kiểm tra đầy đủ.
:::

## Cùng trao đổi

- Chứng minh cho các tập mũ không bao giờ xét hình dạng của một tập mũ. Chứng minh chỉ dùng một điều: phương trình $x + y + z = 0$ không có nghiệm nào trong tập đó ngoài các nghiệm tầm thường. Đây là điểm mạnh hay điểm yếu của phương pháp?
- *Dạy lại cho người khác.* Đưa cho một nhóm 27 lá bài có cùng kiểu tô. Để họ tìm tập lớn nhất không chứa đường thẳng mà họ có thể tìm được. Sau đó trình bày phép đếm các cặp trong các mặt phẳng từ @prop:capm-small-caps với tập tốt nhất của họ, và để họ tìm xem 10 lá bài sẽ gặp trở ngại ở chỗ nào.
- Dự án nhỏ: Viết một chương trình tìm các tập mũ lớn trong không gian 5 chiều có dùng một nhóm đối xứng. Chọn một nhóm các ánh xạ tuyến tính, và chỉ dựng các tập mũ từ những quỹ đạo trọn vẹn. Bạn đến gần 45 được bao nhiêu, và phép tìm kiếm nhanh hơn bao nhiêu?
