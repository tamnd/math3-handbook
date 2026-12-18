---
title: Hàm zeta
source: content/N10-dynamical-systems/08-symbolic-dynamics/07-symb-zeta.md
source_hash: "1f77bac2"
translator: agent
reviewed_by: ""
---

Các số $N_n$ các điểm với $f^n(x) = x$ tạo thành một dãy, mỗi $n$ một số. Artin và Mazur gói dãy này vào một chuỗi lũy thừa, như hàm zeta của Riemann gói các số nguyên tố. Với một dịch con kiểu hữu hạn, chuỗi này là nghịch đảo của một đa thức, nên hữu hạn số quyết định mọi số lượng.

## Hàm zeta của một ánh xạ

::: definition def:symb-zeta (Hàm zeta)
Cho $f$ là một ánh xạ có hữu hạn điểm $x$ với $f^n(x) = x$ với mỗi $n \ge 1$, và gọi $N_n$ là số các điểm đó. **Hàm zeta Artin-Mazur** của $f$ là chuỗi lũy thừa
$$ \zeta_f(t) = \exp \Big( \sum_{n = 1}^{\infty} \frac{N_n}{n}\, t^n \Big) . $$ {#eq:symb-zeta}
:::

Chuỗi này là một chuỗi lũy thừa hình thức theo $t$, và nó hội tụ gần $0$ khi $N_n$ tăng nhiều nhất theo cấp mũ. Với phép dịch đầy đủ trên $N$ ký hiệu, $N_n = N^n$ theo @thm:symb-shift, và
$$ \zeta(t) = \exp \Big( \sum_{n \ge 1} \frac{(Nt)^n}{n} \Big) = \exp\big( -\log(1 - Nt) \big) = \frac{1}{1 - Nt} \qquad \Big( |t| < \frac1N \Big) . $$
Cùng phép tính đó với các quỹ đạo thay cho các điểm cho một tích. Gọi $O_d$ là số quỹ đạo tuần hoàn có chu kỳ nguyên tố $d$. Một điểm với $f^n(x) = x$ có một chu kỳ nguyên tố $d$ chia hết $n$, theo @lem:orb-prime-period, nên $N_n = \sum_{d \mid n} d\, O_d$, chính là @eq:orb-divisor-sum đếm theo quỹ đạo. Khi đó
$$ \sum_{n \ge 1} \frac{N_n}{n} t^n = \sum_{d \ge 1} O_d \sum_{k \ge 1} \frac{d\, t^{dk}}{dk} = - \sum_{d \ge 1} O_d \log(1 - t^d) , $$
và do đó
$$ \zeta_f(t) = \prod_{\gamma} \frac{1}{1 - t^{|\gamma|}} , $$ {#eq:symb-euler}
một tích trên các quỹ đạo tuần hoàn $\gamma$ của $f$, với $|\gamma|$ là số điểm của $\gamma$. Đây là tương tự của tích Euler của hàm zeta Riemann trên các số nguyên tố, với các quỹ đạo tuần hoàn thay cho các số nguyên tố.

## Dịch con kiểu hữu hạn

::: theorem thm:symb-zeta (Bowen và Lanford)
Cho $A$ là một ma trận gồm các số $0$ và $1$, với $\lambda$ là độ lớn lớn nhất của một giá trị riêng. Hàm zeta của phép dịch của $\Sigma_A$ là
$$ \zeta(t) = \frac{1}{\det(I - tA)} $$ {#eq:symb-zeta-det}
với $|t| < 1/\lambda$, và dưới dạng chuỗi lũy thừa hình thức. Nói riêng, nó là nghịch đảo của một đa thức bậc không quá $N$.
:::

::: proof
Cho $\lambda_1, \ldots, \lambda_N$ là các giá trị riêng phức của $A$, tính cả bội. Khi đó $\operatorname{tr} A^n = \sum_k \lambda_k^n$, vì các giá trị riêng của $A^n$ là các số $\lambda_k^n$, và $\det(I - tA) = \prod_k (1 - \lambda_k t)$. Theo @thm:symb-trace, với $|t| < 1/\lambda$,
$$ \sum_{n \ge 1} \frac{\operatorname{tr} A^n}{n} t^n = \sum_{k = 1}^{N} \sum_{n \ge 1} \frac{(\lambda_k t)^n}{n} = - \sum_{k = 1}^{N} \log(1 - \lambda_k t) , $$
với nhánh chính của lôgarit, vì $|\lambda_k t| < 1$. Lấy hàm mũ ta được $\prod_k (1 - \lambda_k t)^{-1} = 1/\det(I - tA)$. Hai chuỗi lũy thừa trùng nhau trên một đĩa tâm $0$ có cùng các hệ số, nên đẳng thức cũng đúng cho các chuỗi hình thức.
:::

Với phép dịch tỉ lệ vàng, $\det(I - tA) = 1 - t - t^2$, và
$$ \zeta(t) = \frac{1}{1 - t - t^2} = 1 + t + 2t^2 + 3t^3 + 5t^4 + 8t^5 + \cdots , $$
với các số Fibonacci là các hệ số. Theo @eq:symb-euler, các hệ số cũng đếm số cách viết $n$ thành tổng độ dài của các quỹ đạo tuần hoàn, có lặp lại. Phép dịch tỉ lệ vàng có một quỹ đạo độ dài $1$, một quỹ đạo độ dài $2$ và một quỹ đạo độ dài $3$, và $3 = 1 + 1 + 1 = 1 + 2 = 3$ theo ba cách. Với ma trận $B$ của @eq:symb-matrix-b, $\det(I - tB) = 1 - t - t^3$, và các hệ số của $1/(1 - t - t^3)$ là $1, 1, 1, 2, 3, 4, 6, 9, \ldots$. @fig:symb-zeta so sánh các số đếm với các vết.

::: figure fig:symb-zeta {fig=n10-symb-zeta panels=1 width=0.8}
Số $N_n$ các điểm với $\sigma^n(s) = s$ trong phép dịch của ma trận $B$ của @eq:symb-matrix-b, với $n = 1, \ldots, 12$. Các cột là $\operatorname{tr} B^n = 1, 1, 4, 5, 6, 10, 15, 21, 31, 46, 67, 98$, và các chấm rỗng là các số đếm của một phép tìm kiếm trên mọi từ trong $3^n$ từ. Chúng thỏa mãn $N_n = N_{n-1} + N_{n-3}$, và $\exp(\sum N_n t^n/n) = 1/(1 - t - t^3)$ tới $t^{12}$, trong số học chính xác. Đường cong nét đứt là $\lambda^n$ với $\lambda = 1.4656$.
:::

Định lý cho các số $N_n$ từ $N$ hệ số của $\det(I - tA)$, qua đạo hàm lôgarit: $\sum_{n \ge 1} N_n t^{n-1} = -\frac{d}{dt} \log \det(I - tA)$. Hàm `Zeta` của gói `shift` đi theo chiều ngược lại. Nó tìm các hệ số của $\det(I - tA)$ từ $N$ vết đầu tiên bằng các đẳng thức Newton, và nghịch đảo đa thức như một chuỗi lũy thừa.

Với một phân hoạch Markov, hàm zeta của dịch con và hàm zeta của ánh xạ khác nhau trên tập nhỏ nơi phép mã hóa không phải là đơn ánh. Với ánh xạ lều với phân hoạch @eq:symb-tent-matrix, $\det(I - tM) = (1 - 2t)(1 + t)$, trong khi bản thân ánh xạ lều có $N_n = 2^n$ và $\zeta_T(t) = 1/(1 - 2t)$. Thừa số $1/(1 + t)$ là phần đóng góp của điểm bất động $\frac23$, được mã hóa bởi quỹ đạo $\{ \overline{23}, \overline{32} \}$ độ dài $2$ thay cho một quỹ đạo độ dài $1$. Theo @eq:symb-euler, nó thay $1/(1 - t)$ bằng $1/(1 - t^2)$, và $(1 - t)/(1 - t^2) = 1/(1 + t)$.

::: check chk:symb-zeta
1. Tìm hàm zeta của phép dịch của $\Sigma_A$ với $A = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$, từ định nghĩa và từ @eq:symb-zeta-det.
2. Một ánh xạ có $\zeta_f(t) = 1/(1 - 3t)$. Nó có bao nhiêu điểm có chu kỳ nguyên tố $2$?
3. Tìm ba hệ số đầu tiên của $1/(1 - t - t^3)$, và các quỹ đạo của phép dịch của $B$ mà @eq:symb-euler dùng cho chúng.
:::
