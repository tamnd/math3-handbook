---
title: Bài tập
source: content/D2-combinatorics/03-permutation-statistics/exercises.md
source_hash: "6a046f57"
translator: agent
reviewed_by: ""
---

::: exercise exr:pst-small-stats {level=1}
Tìm $\operatorname{inv}$, $\operatorname{des}$, $\operatorname{maj}$, $\operatorname{exc}$, $\operatorname{cyc}$ và $\operatorname{rec}$ của các hoán vị $31524$, $2413$ và $54321$.
:::

::: exercise exr:pst-lehmer-codes {level=1}
1. Tìm mã Lehmer của $3412$ và của $54321$.
2. Chạy @alg:pst-lehmer trên các mã $(1, 2, 0, 0)$ và $(3, 1, 1, 0, 0)$, và kiểm tra số nghịch thế của các kết quả bằng @eq:pst-inv-code.
:::

::: exercise exr:pst-eulerian-five {level=1}
1. Tính hàng 5 của tam giác Euler và kiểm tra rằng tổng của nó bằng $5!$.
2. Một hoán vị có đúng một điểm giảm thì tăng đến một vị trí $k$ nào đó và tăng từ vị trí $k + 1$ trở đi. Chứng minh rằng nó được xác định bởi tập $k$ giá trị đầu tiên, và suy ra $A(n, 2) = 2^n - n - 1$.
:::

::: exercise exr:pst-distributions {level=1 compute=true}
Dùng `Distribution` của `examples/D2/permstat` để in các phân phối của $\operatorname{inv}$, $\operatorname{maj}$ và $\operatorname{des}$ trên $S_5$ và $S_6$. So sánh hai phân phối đầu với @eq:pst-inversion-gf và phân phối thứ ba với @fig:pst-eulerian-triangle.
:::

::: exercise exr:pst-inverse-inversions {level=2 lean=true}
Chứng minh rằng $\operatorname{inv}(w^{-1}) = \operatorname{inv}(w)$ với mỗi hoán vị $w$, bằng một song ánh giữa các nghịch thế của $w$ và các nghịch thế của $w^{-1}$. Ánh xạ $w \mapsto w^{-1}$ làm gì với đồ thị điểm của $w$ trong @fig:pst-inversion-diagram?
:::

::: lean exr:pst-inverse-inversions
:::

::: exercise exr:pst-average-inversions {level=2}
Chứng minh theo hai cách rằng trung bình của $\operatorname{inv}(w)$ trên $w \in S_n$ là $n (n - 1)/4$.

1. Ghép mỗi $w$ với hoán vị có các giá trị $w_i$ và $w_j$ được đổi chỗ, với một cặp vị trí cố định $i < j$.
2. Lấy đạo hàm của @eq:pst-inversion-gf tại $q = 1$, như trong @sec:pst-statistics.
:::

::: exercise exr:pst-sign-sum {level=2 lean=true}
Thay $q = -1$ vào @eq:pst-inversion-gf và @eq:pst-macmahon. Suy ra rằng với $n \ge 2$ số hoán vị chẵn của $[n]$ bằng số hoán vị lẻ, và số hoán vị có chỉ số chính chẵn bằng số hoán vị có chỉ số chính lẻ.
:::

::: lean exr:pst-sign-sum
:::

::: exercise exr:pst-des-gf {level=2 compute=true}
Chứng minh rằng @eq:pst-eulerian-rec tương đương với
$$ A_n(x) = n x \, A_{n-1}(x) + x (1 - x) \, A_{n-1}'(x) \qquad (n \ge 2) . $$
Tính $A_4(x)$ từ $A_3(x) = x + 4x^2 + x^3$ theo cách này, và kiểm tra $A_n(x)$ với $n \le 10$ so với `EulerianRow` bằng các đa thức của `examples/D2/poly`.
:::

::: exercise exr:pst-squares {level=2}
1. Dùng @thm:pst-eulerian-gf để viết $\sum_m m^2 x^m$ và $\sum_m m^3 x^m$ thành phân thức, và kiểm tra hệ số của $x^3$ trong phân thức thứ hai.
2. Nhân phân thức thứ nhất với $1/(1 - x)$ và dùng @prop:gf-negative-powers để chứng minh $1^2 + 2^2 + \dots + m^2 = \binom{m+2}{3} + \binom{m+1}{3}$.
:::

::: exercise exr:pst-avoiders-four {level=2}
1. Liệt kê 14 hoán vị của $[4]$ tránh $132$.
2. Tìm đường Dyck của $3412$ qua song ánh sau @thm:pst-avoid-132.
:::

::: exercise exr:pst-last-letter {level=3}
Chứng minh rằng $\operatorname{inv}$ và $\operatorname{maj}$ cùng phân phối trên tập các $w \in S_n$ với $w_n = k$, với mỗi $k \in [n]$. Tìm đa thức chung với $k = n$.
:::

::: exercise exr:pst-foata-inverse {level=3}
1. Tính $F^{-1}(2143)$ và $F^{-1}(534126)$ theo các bước trong chứng minh của @thm:pst-foata, và kiểm tra $\operatorname{maj}(F^{-1}(u)) = \operatorname{inv}(u)$.
2. Chứng minh rằng một bước lùi hoàn tác một bước tiến của @alg:pst-foata, bằng cách kiểm tra rằng nó tìm ra cùng các khối.
:::

::: exercise exr:pst-worpitzky-induction {level=3}
Chứng minh @thm:pst-worpitzky bằng quy nạp theo $n$ từ @eq:pst-eulerian-rec, không dùng phép đếm các từ. Dùng đẳng thức
$$ x \binom{x + k - 1}{n - 1} = k \binom{x + k - 1}{n} + (n - k) \binom{x + k}{n} . $$
:::

::: exercise exr:pst-k-excedances {level=3}
Gọi $E(n, k)$ là số các $w \in S_n$ với $\operatorname{exc}(w) = k - 1$. Chứng minh trực tiếp rằng $E(n, k)$ thỏa mãn @eq:pst-eulerian-rec, bằng cách chèn $n$ vào các chu trình của một hoán vị của $[n - 1]$, như trong chứng minh của @thm:stirling-first-recurrence. Điều này cho một chứng minh thứ hai rằng $E(n, k) = A(n, k)$.
:::

::: exercise exr:pst-maj-q-binomial {level=4 source=macmahon1917}
Gọi $W(n, k)$ là tập các từ gồm $k$ số một và $n - k$ số không. Một nghịch thế của một từ $u$ là một cặp $i < j$ với $u_i > u_j$, và các điểm giảm cùng chỉ số chính của nó được định nghĩa như với hoán vị. Viết $[m]_q! = \prod_{j=1}^{m} (1 + q + \dots + q^{j-1})$.

1. Chứng minh rằng $\sum_{u \in W(n, k)} q^{\operatorname{inv}(u)} = [n]_q! / ([k]_q! \, [n - k]_q!)$.
2. Chứng minh rằng $\operatorname{maj}$ có cùng đa thức trên $W(n, k)$.

Chương 4 nghiên cứu các đa thức này, tức các hệ số nhị thức Gauss.
:::

::: exercise exr:pst-foata-words {level=4 source=foata1968}
Mở rộng @alg:pst-foata cho các từ có chữ lặp: ở bước 5 và 6, một chữ bằng $x$ được tính là nhỏ hơn $x$. Chứng minh rằng ánh xạ này là một song ánh trên các hoán vị lặp của một từ bất kỳ với $\operatorname{inv}(F(u)) = \operatorname{maj}(u)$. Kiểm tra bằng tay rằng $\operatorname{inv}$ và $\operatorname{maj}$ đều có phân phối $1, 1, 2, 1, 1$ trên sáu hoán vị lặp của $1122$.
:::

::: exercise exr:pst-avoid-1342 {level=4 compute=true source=bona1997}
1. Dùng `Contains` để đếm các hoán vị tránh $1342$ trong $S_n$ với $n \le 8$.
2. Chứng minh rằng mọi hoán vị tránh $132$ đều tránh $1342$, nên $|\operatorname{Av}_n(1342)| \ge C_n$.
3. Bóna chứng minh rằng $|\operatorname{Av}_n(1342)|^{1/n} \to 8$. Tính tỉ số của các số đếm liên tiếp trong phần 1. Chúng có gần 8 không?
:::

::: exercise exr:pst-simion-schmidt {level=4 source=simion1985}
Một cực tiểu từ trái sang phải của $w$ là một phần tử nhỏ hơn mọi phần tử đứng trước nó. Chứng minh rằng một hoán vị trong $\operatorname{Av}_n(123)$, và cả một hoán vị trong $\operatorname{Av}_n(132)$, được xác định bởi vị trí và giá trị của các cực tiểu từ trái sang phải của nó. Suy ra một song ánh từ $\operatorname{Av}_n(123)$ đến $\operatorname{Av}_n(132)$, và do đó $|\operatorname{Av}_n(123)| = C_n$.
:::
