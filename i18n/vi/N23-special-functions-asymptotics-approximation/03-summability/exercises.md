---
title: "Bài tập"
source: content/N23-special-functions-asymptotics-approximation/03-summability/exercises.md
source_hash: "e721513a"
translator: agent
reviewed_by: ""
---

::: exercise exr:smby-odd-numbers {level=1}
Xét chuỗi $1 - 3 + 5 - 7 + \cdots = \sum_{n \ge 0} (-1)^n (2n + 1)$.

1. Chỉ ra rằng $\sum_{n \ge 0} (-1)^n (2n + 1) x^n = \frac{1 - x}{(1 + x)^2}$ với $|x| < 1$, và tìm tổng Abel.
2. Tính các tổng riêng và các trung bình Cesàro cấp 1. Chuỗi này có khả tổng $(C, 1)$ không?
:::

::: exercise exr:smby-negative-entries {level=1}
Đặt $\sigma_n = \frac{s_0 + \dots + s_n}{n + 1}$ và $t_n = 2 \sigma_n - s_n$.

1. Viết ra ma trận của phương pháp này, và chỉ ra rằng ma trận đó chính quy.
2. Đặt $s_k = 1$ nếu $k = 2^j$ với một số nguyên $j \ge 0$, và $s_k = 0$ với mọi $k$ khác. Chỉ ra rằng $\liminf t_n = -1$. Giả thiết nào của @prop:smby-core không được thỏa mãn?
:::

::: exercise exr:smby-first-mean {level=1}
1. Dùng @eq:smby-cesaro-order để chỉ ra rằng $\sigma_n^1 = \sum_{j=0}^{n} \big( 1 - \frac{j}{n + 1} \big) a_j$, và rằng số này là trung bình của $\sigma_0^0, \dots, \sigma_n^0$.
2. Đặt $a_n = 2^{-n}$. Tính $\sigma_n^0$ và $\sigma_n^1$. Sai số của mỗi số lớn bao nhiêu tại $n = 9$?
:::

::: exercise exr:smby-product {level=2}
Cho $A$ và $B$ là các ma trận chính quy có hàng hữu hạn: mỗi hàng chỉ có hữu hạn phần tử khác 0. Gọi $AB$ là ma trận có các phần tử $\sum_j a_{nj} b_{jk}$.

1. Chỉ ra rằng phương pháp của $AB$ là áp dụng $B$ trước rồi đến $A$, và rằng $AB$ chính quy.
2. Chỉ ra rằng phương pháp của $AB$ lấy được tổng của mỗi dãy mà phương pháp của $B$ lấy được tổng, và cho cùng một số.
3. Cho $B$ là ma trận của các trung bình Cesàro và $A$ là ma trận của $t_n = s_{2n}$. Các ma trận $AB$ và $BA$ gán những số nào cho dãy $1, 0, 1, 0, \dots$?
:::

::: exercise exr:smby-weighted-mean {level=2}
Cho $p_0 > 0$, $p_n \ge 0$ với $n \ge 1$, và đặt $P_n = p_0 + \dots + p_n$. Các trung bình có trọng số của $(s_n)$ là $t_n = \frac{1}{P_n} \sum_{k=0}^{n} p_k s_k$.

1. Chỉ ra rằng phương pháp này chính quy khi và chỉ khi $P_n \to \infty$. So sánh điều kiện này với @thm:smby-norlund-regular, và tìm các trọng số mà chỉ một trong hai phương pháp là chính quy.
2. Đặt $p_n = \frac{1}{n + 1}$. Chỉ ra rằng một dãy khả tổng $(C, 1)$ với tổng $s$ có các trung bình có trọng số tiến tới $s$.
:::

::: exercise exr:smby-cosines {level=2}
Cho $\theta$ là một số thực và không phải là bội của $2\pi$.

1. Chỉ ra rằng $\sum_{n \ge 0} e^{in\theta}$ có tổng Abel $\frac{1}{1 - e^{i\theta}}$, và từ đó suy ra các tổng Abel của $\sum_{n \ge 1} \cos n\theta$ và $\sum_{n \ge 1} \sin n\theta$.
2. Chỉ ra rằng chuỗi khả tổng $(C, 1)$, và rằng $\sigma_n$ khác tổng nhiều nhất $\frac{2}{(n + 1) \, |1 - e^{i\theta}|^2}$.
3. Điều gì xảy ra với $\theta = 0$?
:::

::: exercise exr:smby-doubling-blocks {level=2}
Đặt $s_0 = 0$. Với $n \ge 1$, gọi $2^m$ là lũy thừa lớn nhất của 2 không vượt quá $n$, và đặt $s_n = 1$ nếu $m$ chẵn, $s_n = 0$ nếu $m$ lẻ.

1. Tính $\sigma_n$ với $n = 2^{m+1} - 1$, và tìm các giới hạn với $m$ chẵn và với $m$ lẻ.
2. Chỉ ra rằng tập các điểm giới hạn của $(\sigma_n)$ đúng bằng $[\frac13, \frac23]$.
3. Chỉ ra rằng các trung bình lôgarit $\frac{1}{P_n} \sum_{k \le n} \frac{s_k}{k + 1}$ với $P_n = \sum_{k \le n} \frac{1}{k + 1}$ tiến tới $\frac12$.
:::

::: exercise exr:smby-abel-not-cesaro {level=3}
Đặt $f(x) = e^{1/(1 + x)} = \sum_{n \ge 0} a_n x^n$ với $|x| < 1$.

1. Chỉ ra rằng $\sum a_n$ có tổng Abel $\sqrt e$.
2. Giả sử $|a_n| \le C (n + 1)^K$ với mọi $n$, trong đó $K \ge 0$ là một số nguyên. Hãy chặn $|f(x)|$ với $-1 < x < 0$, và tìm ra một mâu thuẫn khi $x \to -1$.
3. Từ đó suy ra rằng $\sum a_n$ không khả tổng $(C, k)$ với bất kỳ giá trị $k > -1$ nào.
:::

::: exercise exr:smby-cauchy-product {level=2}
Cho $\sum a_n = A$ và $\sum b_n = B$ là hai chuỗi hội tụ, và đặt $c_n = \sum_{j \le n} a_j b_{n-j}$ là các số hạng của [[cauchy-product|tích Cauchy]].

1. Gọi $A_n$, $B_n$ và $C_n$ là các tổng riêng của ba chuỗi. Chỉ ra rằng $C_0 + \dots + C_n = \sum_{j=0}^{n} A_j B_{n-j}$.
2. Chỉ ra rằng $\sum c_n$ khả tổng $(C, 1)$ với tổng $AB$. Từ đó suy ra rằng nếu $\sum c_n$ hội tụ thì tổng của chuỗi này là $AB$.
3. Tích của $\sum \frac{(-1)^n}{\sqrt{n + 1}}$ với chính nó phân kỳ (@ex:ser-cauchy-fails). Tìm tổng $(C, 1)$ của tích này đến bốn chữ số thập phân.
:::

::: exercise exr:smby-lambert {level=2}
Đặt $\mu(1) = 1$. Với $n > 1$, đặt $\mu(n) = (-1)^r$ nếu $n$ là tích của $r$ số nguyên tố khác nhau, và $\mu(n) = 0$ nếu $n$ chia hết cho bình phương của một số nguyên tố.

1. Chỉ ra rằng $\sum_{d | m} \mu(d) = 0$ với mỗi số nguyên $m > 1$.
2. Chỉ ra rằng các trung bình của $\sum_{n \ge 1} \frac{\mu(n)}{n}$ với hàm Lambert là $\varepsilon e^{-\varepsilon}$ với mỗi $\varepsilon > 0$. Tổng theo phương pháp Lambert là bao nhiêu?
3. Nếu ta biết rằng chuỗi $\sum \frac{\mu(n)}{n}$ hội tụ thì ta sẽ suy ra được điều gì về chuỗi này?
:::

::: exercise exr:smby-log-means {level=2}
Cho $t \ne 0$ là một số thực, và đặt $s_n = n^{it}$ với $n \ge 1$.

1. Chỉ ra rằng $\sum_{n \le N} n^{-1 + it}$ bị chặn khi $N \to \infty$. Hãy so sánh $n^{-1+it}$ với $\int_n^{n+1} x^{-1+it} \, dx$.
2. Từ đó suy ra rằng các trung bình lôgarit $\frac{1}{\ln N} \sum_{n=1}^{N} \frac{s_n}{n}$ tiến tới 0.
3. Chỉ ra rằng $\frac1N \sum_{n=1}^{N} s_n = \frac{N^{it}}{1 + it} + O \big( \frac{\ln N}{N} \big)$, và rằng các trung bình này không có giới hạn.
:::

::: exercise exr:smby-euler-composition {level=2}
Cho $q, r > 0$.

1. Chỉ ra rằng các trung bình $(E, q)$ của các trung bình $(E, r)$ của một dãy là các trung bình $(E, q + r + qr)$ của dãy đó.
2. Cho $0 < q < r$. Chỉ ra rằng một chuỗi khả tổng $(E, q)$ với tổng $s$ thì khả tổng $(E, r)$ với tổng $s$.
3. Với giá trị $q$ nào thì phương pháp $(E, 1)$, áp dụng hai lần, là phương pháp $(E, q)$? Kiểm tra câu trả lời bằng các đĩa của @prop:smby-euler-geometric.
:::

::: exercise exr:smby-euler-borel {level=3}
Cho $q > 0$, và cho $\sum a_n$ là một chuỗi khả tổng $(E, q)$ với tổng $s$, với các tổng riêng $s_n$ và các trung bình $(E, q)$ là $t_n$.

1. Chỉ ra rằng $s_n = \sum_{k=0}^{n} \binom nk (-q)^{n-k} (1 + q)^k \, t_k$. Từ đó suy ra rằng có các số $C$ và $R$ thỏa mãn $|a_n| \le C R^n$ với mọi $n$, nên $a(t) = \sum \frac{a_n t^n}{n!}$ hội tụ với mọi $t$.
2. Chỉ ra rằng $e^{-u} \sum_{n \ge 0} \frac{s_n u^n}{n!} = e^{-(1+q) u} \sum_{n \ge 0} \frac{t_n \, ((1 + q) u)^n}{n!}$ với $u \ge 0$.
3. Từ đó suy ra rằng $\sum a_n$ khả tổng Borel với tổng $s$.
4. Tìm một chuỗi khả tổng Borel nhưng không khả tổng $(E, q)$ với bất kỳ giá trị $q > 0$ nào.
:::

::: exercise exr:smby-holder-means {level=3}
Gọi $\sigma_n$ là các trung bình Cesàro thông thường của $(s_n)$, và gọi $h_n = \frac{\sigma_0 + \dots + \sigma_n}{n + 1}$ là các trung bình của các trung bình. Đây là phương pháp Hölder cấp 2.

1. Chỉ ra rằng $\sigma_n^2 = \frac{2(n + 1)}{n + 2} h_n - \frac{2}{(n + 1)(n + 2)} \sum_{m=0}^{n-1} (m + 1) h_m$.
2. Chỉ ra rằng $h_n = \frac{n + 2}{2(n + 1)} \sigma_n^2 + \frac{1}{2(n + 1)} \sum_{m=0}^{n-1} \sigma_m^2$.
3. Từ đó suy ra rằng $h_n \to s$ khi và chỉ khi $\sigma_n^2 \to s$.
:::

::: exercise exr:smby-tauberian-needed {level=1}
Đặt $s_n = (-1)^m$ trong đó $m = \lfloor \sqrt n \rfloor$, với $n \ge 0$.

1. Chỉ ra rằng $(s_n)$ bị chặn và phân kỳ, và rằng dãy này khả tổng $(C, 1)$ với tổng 0.
2. Các số hạng của chuỗi là $a_0 = 1$ và $a_n = s_n - s_{n-1}$ với $n \ge 1$. Chỉ ra rằng $n a_n$ không bị chặn. (Chương 4 chứng minh rằng một chuỗi khả tổng $(C, 1)$ hội tụ nếu $n a_n$ bị chặn.)
:::

::: exercise exr:smby-mazur-orlicz {level=4 source=mazurorlicz1954}
Chứng minh định lý sau của Mazur và Orlicz: nếu một ma trận chính quy $A$ lấy được tổng của một dãy bị chặn và phân kỳ thì ma trận đó lấy được tổng của một dãy không bị chặn. Gọi $C$ là một cận của các tổng tuyệt đối của hàng.

1. Chỉ ra rằng có một dãy $(x_k)$ bị chặn và phân kỳ với $z_n = \sum_k a_{nk} x_k \to 0$. Đặt $H = \sup_k |x_k|$, và chỉ ra rằng có một $\delta > 0$ thỏa mãn $|x_k| \ge \delta$ với vô hạn giá trị $k$.
2. Cho $\varepsilon > 0$ và $K \ge 0$. Dựng các số $K \le \kappa_1 < \kappa_2 < \dots < \kappa_m$ sao cho dãy $v_k = \frac1m \cdot \#\{ j : \kappa_j < k \}$ thỏa mãn $\big| \sum_k a_{nk} v_k x_k \big| \le \varepsilon$ với mọi $n \ge 0$.
3. Chọn các dãy như vậy $v^{(1)}, v^{(2)}, \dots$ với $\varepsilon = 2^{-i}$ và với các số $K_i \to \infty$. Đặt $y_k = x_k \sum_{i \ge 1} v_k^{(i)}$. Chỉ ra rằng $(y_k)$ không bị chặn, và rằng có thể chọn các $K_i$ sao cho $\sum_k |a_{nk} y_k| < \infty$ với mỗi $n$.
4. Chỉ ra rằng $\sum_k a_{nk} y_k \to 0$ khi $n \to \infty$.
:::

::: exercise exr:smby-zeta-3 {level=2 compute=true}
Đặt $\eta(x) = (1 - x^2)^7$ với $0 \le x < 1$ và $\eta(x) = 0$ với $x \ge 1$. Với các số nguyên $N \ge 1$, đặt $r_N = \sum_{n \ge 1} n^3 \eta(\frac nN) - N^4 \int_0^\infty x^3 \eta(x) \, dx$.

1. Chỉ ra rằng tích phân bằng $\frac{1}{144}$.
2. Dùng công thức Euler-Maclaurin để chỉ ra rằng $r_N = \frac{1}{120} + \frac{1}{36 N^2} + O(\frac{1}{N^4})$. Vì sao hằng số này là $\zeta(-3)$?
3. Tính $r_N$ với $N = 10, 20, 40$, và loại bỏ số hạng chứa $\frac{1}{N^2}$ bằng tổ hợp $\frac{4 r_{2N} - r_N}{3}$.
:::

::: exercise exr:smby-lean {level=2 lean=true}
Cho $s_n \to s$ là một dãy số thực hội tụ. Chứng minh bằng Lean rằng các trung bình $\frac{1}{n + 1} \sum_{k \le n} s_k$ tiến tới $s$. Định lý `Filter.Tendsto.cesaro` của Mathlib có các trung bình $\frac1n \sum_{k < n} s_k$, nên phải dời chỉ số đi một đơn vị.
:::

## Cùng trao đổi

- Hai người bất đồng về chuỗi $1 - 1 + 1 - 1 + \cdots$. Một người nói rằng chuỗi này không có tổng, còn người kia nói rằng tổng của nó là $\frac12$. Mỗi người phải thêm điều gì vào câu nói của mình để câu đó đúng?
- Bạn thấy đẳng thức $1 + 2 + 3 + \cdots = -\frac{1}{12}$ trong một video. Hãy giải thích trong ba phút đẳng thức này sai ở đâu, và hai phát biểu đúng nào nằm phía sau nó. Hãy dùng @fig:smby-parabola.
- Một phương pháp mạnh hơn lấy được tổng của nhiều chuỗi hơn. Vì sao ta không luôn dùng phương pháp mạnh nhất mà ta biết? Hãy nghĩ đến tốc độ đối với các chuỗi hội tụ (@ex:smby-jump), và đến việc một tổng theo một phương pháp mạnh cho biết gì về các tổng riêng.
