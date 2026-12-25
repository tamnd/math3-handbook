---
title: "Định lý Akra-Bazzi"
source: content/D12-algorithms/03-divide-conquer/03-dac-akra-bazzi.md
source_hash: "3b17022f"
translator: agent
reviewed_by: ""
---

Trung vị của các trung vị của Chương 2 (@alg:srt-select) thực hiện một lời gọi trên khoảng $n/5$ khóa và một lời gọi trên nhiều nhất khoảng $7n/10$ khóa. Chi phí của nó thỏa $T(n) = T(n/5) + T(7n/10) + n$, nếu bỏ qua việc làm tròn. Hai phần có kích thước khác nhau, nên định lý thợ không áp dụng được. Các mức của cây đệ quy không còn gồm các nút cùng một kích thước, và các lá nằm ở các độ sâu khác nhau. Năm 1998, M. Akra và L. Bazzi đã tìm ra một công thức cho mọi hệ thức truy hồi như vậy [@akra1998].

## Các hệ thức truy hồi

Định lý đơn giản nhất với một hàm của một biến thực $x \ge 1$, khi các kích thước $b_i x$ không cần làm tròn.

::: definition def:dac-akra-bazzi-recurrence (Hệ thức truy hồi Akra-Bazzi)
Cho $k \ge 1$, cho $a_1, \dots, a_k > 0$ và $0 < b_1, \dots, b_k < 1$ là các hằng số, và cho $x_0 \ge 1/b_i$ với mỗi $i$. Cho $g$ là một hàm từ $[1, \infty)$ vào $[0, \infty)$ có [[riemann-integral|tích phân Riemann]] trên mỗi khoảng $[1, x]$. Một hàm $T$ trên $[1, \infty)$ thỏa một hệ thức truy hồi Akra-Bazzi nếu $T$ nằm giữa hai hằng số dương trên $[1, x_0]$ và
$$
T(x) = \sum_{i=1}^{k} a_i T(b_i x) + g(x) \qquad \text{với } x > x_0 .
$$
:::

::: lean def:dac-akra-bazzi-recurrence
:::

Điều kiện $x_0 \ge 1/b_i$ làm cho $b_i x \ge 1$ với $x > x_0$, để hệ thức truy hồi chỉ dùng các giá trị của $T$ trên $[1, \infty)$. Hàm $g$ không được thay đổi quá nhanh, theo nghĩa sau.

::: definition def:dac-polynomial-growth (Tăng trưởng đa thức)
Một hàm $g$ từ $[1, \infty)$ vào $[0, \infty)$ có tăng trưởng đa thức nếu với mỗi $b$ thỏa $0 < b < 1$ có các hằng số $c_1, c_2 > 0$ và $x_1 \ge 1/b$ sao cho
$$
c_1 g(x) \le g(u) \le c_2 g(x) \qquad \text{khi } x \ge x_1 \text{ và } bx \le u \le x .
$$
:::

::: lean def:dac-polynomial-growth
:::

Mỗi hàm $x^c (\log x)^d$ với $c \ge 0$ và $d \ge 0$ có tăng trưởng đa thức, và mỗi hằng số dương cũng vậy. Hàm $2^x$ thì không, vì $2^{x/2}/2^x = 2^{-x/2}$ dần tới 0.

## Số mũ

Hàm $\varphi(p) = \sum_i a_i b_i^p$ liên tục và giảm ngặt, vì mỗi $b_i < 1$. Nó dần tới $\infty$ khi $p \to -\infty$ và dần tới 0 khi $p \to \infty$. Vậy có đúng một số thực $p$ với $\varphi(p) = 1$. @fig:dac-akra-bazzi cho thấy $\varphi$ với ba hệ thức truy hồi.

::: figure fig:dac-akra-bazzi {fig=d12-dac-akra-bazzi width=0.75}
Hàm $\varphi(p) = \sum_i a_i b_i^p$ với ba hệ thức truy hồi, và đường thẳng $\varphi = 1$. Mỗi đường cong đi xuống, và nó cắt đường thẳng tại số mũ của hệ thức truy hồi của nó: $p \approx 0.840$ với $T(n/5) + T(7n/10)$, $p = 1$ với $T(n/3) + T(2n/3)$, và $p = \log_2 3$ với $3T(n/2)$.
:::

Với một phần, $a b^p = 1$ cho $p = \log_{1/b} a$, số mũ của các lá trong định lý thợ. Trong trường hợp tổng quát, $x^p$ là một số đếm có trọng số của các lá của cây đệ quy, và tích phân dưới đây cộng công việc $g$ của mọi mức.

::: theorem thm:dac-akra-bazzi (Định lý Akra-Bazzi) {lean="none: Mathlib chỉ có định lý Akra-Bazzi cho các hệ thức truy hồi trên các số tự nhiên, với một tổng thay cho tích phân"}
Giả sử $T$ thỏa một hệ thức truy hồi Akra-Bazzi (@def:dac-akra-bazzi-recurrence) có hàm $g$ với tăng trưởng đa thức (@def:dac-polynomial-growth), và gọi $p$ là số thực với $\sum_i a_i b_i^p = 1$. Khi đó
$$
T(x) = \Theta\Bigl( x^p \Bigl( 1 + \int_1^x \frac{g(u)}{u^{p+1}} \, du \Bigr) \Bigr) .
$$
:::

Phát biểu này là **định lý Akra-Bazzi** [@akra1998]. Dạng ở đây, với tăng trưởng đa thức, là dạng của [@cormen2022, Section 4.7].

::: proof
Viết $I(x) = \int_1^x g(u) u^{-p-1} \, du$ và $F(x) = x^p (1 + I(x))$. Bước đầu tiên chặn độ lệch của $F$ trong hệ thức truy hồi. Cho $x > x_0$. Khi đó $b_i x \ge 1$ và $I(b_i x) = I(x) - J_i(x)$, trong đó $J_i(x) = \int_{b_i x}^x g(u) u^{-p-1} \, du$. Với $\sum_i a_i b_i^p = 1$,
$$
\sum_{i=1}^{k} a_i F(b_i x) = x^p \sum_{i=1}^{k} a_i b_i^p \bigl( 1 + I(x) - J_i(x) \bigr) = F(x) - E(x) ,
$$
trong đó $E(x) = x^p \sum_i a_i b_i^p J_i(x)$. Đặt $b = \min_i b_i$, và lấy $c_1, c_2$ và $x_1$ cho $b$ này trong @def:dac-polynomial-growth. Ta có thể giả sử $x_0 \ge x_1$. Một $x_0$ lớn hơn vẫn giữ các giả thiết, vì $g$ bị chặn trên các khoảng bị chặn, và do đó hệ thức truy hồi giữ $T$ nằm giữa hai hằng số dương trên $[1, x_1]$. Với $u$ trong $[b_i x, x]$, ta có $c_1 g(x) \le g(u) \le c_2 g(x)$, và $u^{-p-1}$ nằm giữa $x^{-p-1}$ và $(b_i x)^{-p-1}$. Khoảng này có độ dài $(1 - b_i)x$. Vậy $J_i(x)$ nằm giữa hai hằng số dương nhân với $g(x)/x^p$, và có các hằng số $0 < d_1 \le d_2$ với
$$
d_1 g(x) \le E(x) \le d_2 g(x) \qquad \text{với } x > x_0 .
$$

Bây giờ cắt $[1, \infty)$ thành các khoảng $[1, x_0]$, $(x_0, x_0/\beta]$, $(x_0/\beta, x_0/\beta^2]$, v.v., trong đó $\beta = \max_i b_i$. Với $x$ trong một khoảng nào đó sau khoảng đầu tiên, mỗi $b_i x \le \beta x$ nằm trong một khoảng trước đó. Vậy ta có thể chứng minh $c F(x) \le T(x) \le C F(x)$ với mọi $x \ge 1$ bằng quy nạp theo các khoảng. Trên $[1, x_0]$, $T$ nằm giữa hai hằng số dương, và $F$ cũng vậy, vì $1 \le 1 + I(x) \le 1 + I(x_0)$. Vậy các cận đúng trên $[1, x_0]$ với một $c > 0$ đủ nhỏ và một $C$ đủ lớn. Ta cũng lấy $c \le 1/d_2$ và $C \ge 1/d_1$. Với $x > x_0$, phép quy nạp cho
$$
T(x) \le C \sum_{i=1}^{k} a_i F(b_i x) + g(x) = C F(x) - C E(x) + g(x) \le C F(x) - (C d_1 - 1) g(x) \le C F(x) ,
$$
và tương tự $T(x) \ge c F(x) + (1 - c d_2) g(x) \ge c F(x)$.
:::

## Phần nguyên dưới, phần nguyên trên và các thay đổi nhỏ

Một thuật toán gọi chính nó trên các kích thước nguyên, như $\lfloor n/5 \rfloor$ và $\lceil 7n/10 \rceil + 6$. Định lý vẫn đúng với một hàm $T$ trên các số nguyên thỏa
$$
T(n) = \sum_{i=1}^{k} a_i T(b_i n + h_i(n)) + g(n) ,
$$
trong đó $b_i n + h_i(n)$ là một số nguyên nhỏ hơn $n$ và thay đổi $h_i(n)$ là nhỏ. Phần nguyên dưới và phần nguyên trên, với $|h_i(n)| \le 1$, được phép [@cormen2022, Section 4.7]. Thư viện của Lean chứng minh định lý với các thay đổi $h_i(n)$ tăng chậm hơn $n/(\log n)^2$, bao gồm cả các thay đổi bởi một hằng số. Nó dùng một tổng thay cho tích phân, như mục Lean ở cuối chương cho thấy. Chứng minh đi theo chứng minh ở trên, với nhiều cẩn thận hơn cho các thay đổi. Trong thực tế, ta giải hệ thức truy hồi không làm tròn và dùng kết quả cho hệ thức đã làm tròn.

::: check chk:dac-akra-bazzi
1. Tìm $p$ với $T(x) = 4T(x/2) + x$, và với $T(x) = T(x/2) + T(x/2) + 1$.
2. Hàm $g(x) = x^2 \log x$ có tăng trưởng đa thức không? Hàm $g(x) = x^{\log x}$ thì sao?
3. Với $T(x) = T(x/2) + T(x/3) + T(x/6) + x$, $p$ lớn hơn hay nhỏ hơn 1?
:::
