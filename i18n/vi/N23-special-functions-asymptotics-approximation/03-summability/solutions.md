---
title: "Lời giải"
source: content/N23-special-functions-asymptotics-approximation/03-summability/solutions.md
source_hash: "10b18a95"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:smby-opening
1. Gọi $S$ là tổng. Chuỗi bỏ đi số hạng đầu tiên bằng $-2$ lần chuỗi ban đầu, nên $S - 1 = -2S$ và $S = \frac13$.
2. Bỏ số hạng đầu tiên, ta được chính chuỗi đó. Vậy một tổng $S$ sẽ phải thỏa mãn $S - 1 = S$.
3. Các tổng riêng là $1, 0, 0, 1, 0, 0, \dots$, và các trung bình của chúng tiến tới $\frac13$. Vậy các số không ở những vị trí khác cho một giá trị thứ ba.
:::

::: answer chk:smby-matrix
1. Với mọi $c$. Các tổng tuyệt đối của hàng là $|c| + |1 - c|$, mỗi cột có nhiều nhất hai phần tử khác 0, và các tổng hàng bằng 1.
2. Điều kiện 1 đúng, với $C = 2$. Điều kiện 2 không đúng ở cột 0, và dãy $1, 0, 0, \dots$ hội tụ về 0 nhưng có $t_n = 1$ với $n \ge 1$. Điều kiện 3 không đúng, vì các tổng hàng bằng 2, và dãy hằng $1$ có $t_n = 2$.
3. Bất đẳng thức thứ nhất là $\frac{k_{j-1} + 1}{n_j + 1} \le \frac18$. Nếu ta lấy $k_j = n_j$ thì khối $j$ dài ít nhất gấp 7 lần tất cả các khối trước nó cộng lại. Bất đẳng thức thứ ba cho phép $k_j + 1 \ge \frac78 (n_j + 1)$, và khi đó thừa số này ít nhất là 6.
:::

::: answer chk:smby-cesaro-order
1. Các số là $1, \frac32, \frac{15}{8}, \frac{35}{16}$. Đối với tích chập, $A_n^{-1/2} = 1, \frac12, \frac38$ với $n = 0, 1, 2$. Tổng là $\frac38 + \frac12 \cdot \frac12 + \frac38 = 1 = A_2^0$.
2. Chuỗi này khả tổng $(C, 1)$ với cùng tổng đó. Vậy $a_n = o(n)$.
3. Với $k > -1$, mọi $A_n^k$ đều dương, nên các trọng số $w_n(x)$ dương, và các giá trị tuyệt đối của chúng có tổng 1. Ngoài ra, để có $(1 - x)^{k+1} \to 0$ ta cần $k + 1 > 0$. Đây là lý do vì sao mỗi trọng số tiến tới 0.
:::

::: answer chk:smby-abel
1. Các số hạng là $(-1)^{n-1} (3n - 2)$. Tổng là $3 \cdot \frac14 - 2 \cdot \frac12 = -\frac14$.
2. Tổng là $h_2(1) = 0$. Trong @eq:smby-abel-powers, số này là $(2^3 - 1) \frac{B_3}{3} = 0$.
3. Với $\operatorname{Re} s \le 0$ và $x \ne 0$, tích phân với $h_0$ không hội tụ tại $t = 0$, vì $h_0(x) \ne 0$ và $t^{s-1}$ không khả tích ở gần điểm đó. Thừa số $t^{s+m-1}$ khả tích khi $\operatorname{Re} s + m > 0$. Ta lấy $\operatorname{Re} s + m > 1$, vì khi đó hàm dưới dấu tích phân cũng bị chặn.
:::

::: answer chk:smby-borel
1. Ở đây $a(t) = \sum \frac{(-t)^n}{n!} + \sum \frac{n (-t)^n}{n!} = (1 - t) e^{-t}$. Tổng Borel là $\int_0^\infty (1 - t) e^{-2t} \, dt = \frac12 - \frac14 = \frac14$, bằng tổng Abel.
2. Ta có $\operatorname{Re} i = 0 < 1$, nên chuỗi thứ nhất có tổng Borel $\frac{1}{1 - i} = \frac{1 + i}{2}$. Chuỗi thứ hai có $\operatorname{Re} z = 1$, và không có tổng Borel.
3. Theo @eq:smby-borel-forms, đại lượng này là $\sin(e^T) + I(T)$. Tích phân $I(T)$ hội tụ còn $\sin(e^T)$ không có giới hạn, nên tổng của hai số hạng này không có giới hạn.
:::

::: answer chk:smby-euler
1. Các hàng là $0, 1, \frac12, \frac56$, rồi $\frac12, \frac34, \frac23$, rồi $\frac58, \frac{17}{24}$, rồi $\frac23$. Các số đầu tiên của các hàng là $E_0 = 0$, $E_1 = \frac12$, $E_2 = \frac58$ và $E_3 = \frac23$.
2. Điều kiện $|z + 1| < 2$ có nghĩa là $-3 < z < 1$. Vậy $\sum (-4)^n$ không khả tổng $(E, 1)$. Chuỗi này khả tổng $(E, 2)$, vì $|-4 + 2| = 2 < 3$.
3. Với $c_k = (-x)^k$, các số hạng là $b_m = \frac23 \big( \frac{1 - 2x}{3} \big)^m$, và $1 - \frac{1 - 2x}{3} = \frac23 (1 + x)$. Vậy sai số là $\int_0^1 \frac{w(x)}{1 + x} \big( \frac{1 - 2x}{3} \big)^n \, dx$. Giá trị tuyệt đối của sai số không vượt quá $3^{-n} a_0$, vì $|1 - 2x| \le 1$ trên $[0, 1]$. Với $n$ lẻ, sai số không nhất thiết $\ge 0$.
:::

::: answer chk:smby-kernel
1. Hàm $\cos t$ không có biến phân bị chặn trên $[0, \infty)$, và không tiến tới 0. Hàm thứ hai không liên tục tại 0. Hàm này gán cho mỗi chuỗi tổng $a_0$.
2. “Có”, hàm này giảm từ 1 về 0. Tổng là $1 - 0.36788 + 0.01832 - 0.00012 = 0.650$.
3. Trung bình này là $\frac{1}{N + 1} \sum_{n=0}^{N} s_n$, vì $a_n$ xuất hiện trong $s_n, \dots, s_N$, tức là $N + 1 - n$ lần.
:::

::: answer chk:smby-norlund
1. Với $n \ge 1$, đó là các trung bình của hai số kề nhau $\frac{s_{n-1} + s_n}{2}$. Chúng cho $\frac12$, giống như $(C, 1)$, và đúng như @thm:smby-norlund-consistent đòi hỏi.
2. “Không”. Ta có $P_n = n! \big( 1 + \frac1n + \frac{1}{n(n-1)} + \cdots \big)$, và $\frac{p_n}{P_n} \to 1$.
3. Ta được $r_n = n + 1$ và $R_n = \frac{(n + 1)(n + 2)}{2}$. Đây là phương pháp $(C, 2)$.
:::

::: answer chk:smby-cutoff
1. Công thức Euler-Maclaurin cho $N \int_0^\infty \eta \, dx - \frac12 + O(\frac1N)$, vì tổng bắt đầu từ $n = 1$ và thiếu một nửa của $\eta(0) = 1$. Ngoài ra $\zeta(0) = -\frac12$.
2. “Có”. Với $0 < x < 1$ ta có $\sum_{n \ge 0} a_n x^n - a_0 = x \sum_{n \ge 0} a_{n+1} x^n$, và một vế hội tụ khi và chỉ khi vế kia hội tụ. Khi $x \to 1-$, thừa số $x$ tiến tới 1. Vậy một chuỗi có tổng Abel $s$ khi và chỉ khi chuỗi kia có tổng $s - a_0$.
3. Bỏ số hạng đầu tiên, ta được chuỗi $-2 + 3 - 4 + \cdots$. Một tổ hợp của hai chuỗi cho $1 - 1 + 1 - \cdots$, sai khác một dấu, và chuỗi này có tổng $\frac12$. Không có mâu thuẫn nào.
:::

::: answer chk:smby-link-ergodic
1. Quỹ đạo là $0, \frac13, \frac23, 0, \dots$ với các giá trị $1, 1, 0, 1, \dots$ Vậy giới hạn là $\frac23$, còn $\int f = \frac12$. Phép quay với góc $\frac13$ không ergodic.
2. “Không”. Gọi $b_n$ là dãy của @exr:smby-doubling-blocks, và đặt $s_{2n} = b_n$ và $s_{2n+1} = 1 - b_n$. Khi đó $s_{2n} + s_{2n+1} = 1$, nên các trung bình của $(s_n)$ tiến tới $\frac12$, nhưng các trung bình của $(b_n)$ không có giới hạn.
:::

## Bài tập

::: solution exr:smby-odd-numbers
1. Chuỗi này là $2x \cdot \sum_{n \ge 1} n (-1)^n x^{n-1} + \sum_{n \ge 0} (-x)^n = -\frac{2x}{(1 + x)^2} + \frac{1}{1 + x} = \frac{1 - x}{(1 + x)^2}$. Giới hạn khi $x \to 1-$ là 0.
2. Bằng quy nạp ta được $s_n = (-1)^n (n + 1)$. Đây là các số hạng của @ex:smby-alternating, nên $s_0 + \dots + s_n$ bằng $\frac n2 + 1$ với $n$ chẵn và bằng $-\frac{n + 1}{2}$ với $n$ lẻ. Các trung bình cấp 1 có các điểm giới hạn $\frac12$ và $-\frac12$. Chuỗi không khả tổng $(C, 1)$. Điều này cũng suy ra từ @prop:smby-cesaro-growth, vì $2n + 1$ không phải là $o(n)$.
:::

::: solution exr:smby-negative-entries
1. Các phần tử là $a_{nk} = \frac{2}{n + 1}$ với $k < n$, $a_{nn} = \frac{2}{n + 1} - 1$ và $a_{nk} = 0$ với $k > n$. Các tổng tuyệt đối của hàng không vượt quá $2 + 1 = 3$. Mỗi cột tiến tới 0. Các tổng hàng là $2 - 1 = 1$. Theo @thm:smby-silverman-toeplitz, ma trận này chính quy.
2. Trong các số $s_0, \dots, s_n$ có nhiều nhất $\log_2 n + 1$ số bằng 1 (với $n \ge 1$), nên $\sigma_n \to 0$. Với $n = 2^j$ ta được $t_n = 2 \sigma_n - 1 \to -1$. Vì $\sigma_n \ge 0$ và $s_n \le 1$, không có $t_n$ nào nhỏ hơn $-1$. Vậy $\liminf t_n = -1$, mặc dù $\liminf s_k = 0$. Các phần tử trên đường chéo là số âm với $n \ge 2$.
:::

::: solution exr:smby-first-mean
1. Ta có $A_n^1 = n + 1$ và $\frac{A_{n-j}^1}{A_n^1} = \frac{n + 1 - j}{n + 1}$. Đây là công thức thứ nhất. Số hạng $a_j$ xuất hiện trong $s_j, \dots, s_n$, tức là trong $n + 1 - j$ số của các tổng riêng $\sigma_0^0, \dots, \sigma_n^0$. Vậy trung bình của các tổng riêng này có cùng các hệ số đó.
2. Ta có $\sigma_n^0 = 2 - 2^{-n}$, và $\sigma_n^1 = \frac{1}{n + 1} \sum_{j \le n} (2 - 2^{-j}) = 2 - \frac{2 - 2^{-n}}{n + 1}$. Với $n = 9$, các sai số là $2^{-9} = 0.00195$ và $\frac{2 - 2^{-9}}{10} = 0.19980$. Các tổng riêng đầu tiên còn ảnh hưởng rất lâu đến trung bình.
:::

::: solution exr:smby-product
1. Đặt $u = Bs$ và $t = Au$. Mọi tổng đều hữu hạn, nên $t_n = \sum_j a_{nj} \sum_k b_{jk} s_k = \sum_k \big( \sum_j a_{nj} b_{jk} \big) s_k$. Hàng $n$ của $AB$ cũng hữu hạn, vì chỉ có hữu hạn hàng của $B$ xuất hiện trong đó. Nếu $s_k \to s$ thì $u_j \to s$ và $t_n \to s$. Vậy $AB$ chính quy.
2. Nếu $u = Bs$ tiến tới $s$ thì $Au$ tiến tới $s$, vì $A$ chính quy.
3. Ma trận $AB$ lấy các trung bình $\sigma_{2n} = \frac{n + 1}{2n + 1} \to \frac12$. Ma trận $BA$ lấy các trung bình của $s_0, s_2, s_4, \dots$, tất cả các số này đều bằng 1, và cho 1. Vậy thứ tự là quan trọng.
:::

::: solution exr:smby-weighted-mean
1. Các phần tử $a_{nk} = \frac{p_k}{P_n}$ với $k \le n$ đều $\ge 0$ và có tổng hàng 1. Vậy phương pháp chính quy khi và chỉ khi mỗi cột tiến tới 0. Cột 0 là $\frac{p_0}{P_n}$ với $p_0 > 0$, nên $P_n \to \infty$ là điều kiện cần. Nếu $P_n \to \infty$ thì $\frac{p_k}{P_n} \to 0$ với mỗi $k$. Với $p_n = 2^n$, các trung bình có trọng số là chính quy còn các trung bình Nörlund thì không. Với $p_n = 2^{-n}$ thì ngược lại.
2. Viết $s_k = (k + 1) \sigma_k - k \sigma_{k-1}$. Khi đó
$$ \sum_{k=0}^{n} \frac{s_k}{k + 1} = \sum_{k=0}^{n} \sigma_k - \sum_{k=0}^{n-1} \frac{k + 1}{k + 2} \sigma_k = \sigma_n + \sum_{k=0}^{n-1} \frac{\sigma_k}{k + 2} . $$
Sau khi chia cho $P_n$, đây là một trung bình của $\sigma_0, \dots, \sigma_n$ với các trọng số $\ge 0$. Dãy có mọi $s_k = 1$ cho thấy các trọng số có tổng 1. Mỗi cột tiến tới 0, vì $P_n \to \infty$. Vậy ma trận chính quy, và các trung bình tiến tới $s$.
:::

::: solution exr:smby-cosines
1. Đặt $z = e^{i\theta} \ne 1$. Với $0 \le x < 1$, tổng $\sum z^n x^n = \frac{1}{1 - xz}$ tiến tới $\frac{1}{1 - z}$. Ta có $\frac{1}{1 - z} = \frac{1 - \cos\theta + i \sin\theta}{2 - 2 \cos\theta} = \frac12 + \frac i2 \cot \frac\theta2$. Số hạng với $n = 0$ là 1. Vậy các tổng Abel là $\sum_{n \ge 1} \cos n\theta = -\frac12$ và $\sum_{n \ge 1} \sin n\theta = \frac12 \cot \frac\theta2$.
2. Ta có $s_n = \frac{1 - z^{n+1}}{1 - z}$, nên
$$ \sigma_n = \frac{1}{1 - z} - \frac{1}{n + 1} \cdot \frac{z + z^2 + \dots + z^{n+1}}{1 - z} = \frac{1}{1 - z} - \frac{z (1 - z^{n+1})}{(n + 1)(1 - z)^2} . $$
Vì $|1 - z^{n+1}| \le 2$, ta được cận đã nêu.
3. Với $\theta = 0$, mọi số hạng của chuỗi côsin đều bằng 1. Chuỗi này không khả tổng theo phương pháp Abel, xem @pit:smby-abel-positive. Chuỗi sin có mọi số hạng bằng 0 và có tổng 0.
:::

::: solution exr:smby-doubling-blocks
1. Khối có số thứ tự $m$ gồm $2^m$ chỉ số $2^m, \dots, 2^{m+1} - 1$. Với $m = 2j$, có $1 + 4 + \dots + 4^j = \frac{4^{j+1} - 1}{3}$ số một cho đến $n = 2^{m+1} - 1$, nên $\sigma_n = \frac{4^{j+1} - 1}{3 \cdot 2 \cdot 4^j} \to \frac23$. Với $m = 2j + 1$, số lượng các số một vẫn như vậy và $n + 1 = 4^{j+1}$, nên $\sigma_n \to \frac13$.
2. Trong một khối gồm các số một, các trung bình tăng, và trong một khối gồm các số không, chúng giảm hoặc vẫn bằng 0. Vậy với $n$ lớn, các trung bình nằm giữa hai số tiến tới $\frac13$ và $\frac23$, và không thể có điểm giới hạn nào khác. Vì $|\sigma_n - \sigma_{n-1}| \le \frac{1}{n + 1}$, các bước tiến tới 0. Các trung bình đi từ gần $\frac13$ đến gần $\frac23$ vô hạn lần, nên chúng đến gần tùy ý mỗi số ở giữa hai số này, hết lần này đến lần khác.
3. Tổng của $\frac{1}{k + 1}$ trên khối $m$ là $\ln 2 + O(2^{-m})$. Vậy cho đến cuối khối $M$ ta có $\sum \frac{s_k}{k + 1} = \frac M2 \ln 2 + O(1)$ và $P_n = M \ln 2 + O(1)$. Bên trong một khối, cả hai tổng thay đổi nhiều nhất 1. Vậy thương tiến tới $\frac12$.
:::

::: solution exr:smby-abel-not-cesaro
1. Hàm này chỉnh hình trên $\mathbb{C} \setminus \{-1\}$, nên chuỗi lũy thừa của nó hội tụ với $|x| < 1$, và $f(x) \to f(1) = e^{1/2}$ khi $x \to 1-$.
2. Ta có $(n + 1)^K \le K! \, A_n^K$, vì $A_n^K = \frac{(n + 1)(n + 2) \cdots (n + K)}{K!}$. Vậy @eq:smby-generating cho $|f(x)| \le \sum |a_n| |x|^n \le C K! \, (1 - |x|)^{-K-1}$. Với $x = -1 + \delta$ trong đó $0 < \delta < 1$, bất đẳng thức này nói rằng $e^{1/\delta} \le C K! \, \delta^{-K-1}$. Điều đó sai với $\delta$ nhỏ, vì hàm mũ tăng nhanh hơn mỗi lũy thừa của $\frac1\delta$.
3. Nếu $\sum a_n$ khả tổng $(C, k)$ thì chuỗi này khả tổng $(C, K)$ với mỗi số nguyên $K \ge \max(k, 0)$ theo @thm:smby-cesaro-inclusion. Khi đó $a_n = o(n^K)$ theo @prop:smby-cesaro-growth, và $|a_n| \le C (n + 1)^K$ với mọi $n$, với một số $C$ nào đó. Bước 2 loại trừ khả năng này.
:::

::: solution exr:smby-cauchy-product
1. Số $C_0 + \dots + C_n$ là hệ số của $x^n$ trong $\frac{1}{(1 - x)^2} \sum c_k x^k = \frac{\sum a_k x^k}{1 - x} \cdot \frac{\sum b_k x^k}{1 - x}$, hiểu như một đẳng thức giữa các chuỗi lũy thừa hình thức. Hai thừa số có các hệ số $A_j$ và $B_j$.
2. Viết $A_j = A + \alpha_j$ với $\alpha_j \to 0$, và giả sử $|B_j| \le H$. Khi đó
$$ \frac{C_0 + \dots + C_n}{n + 1} = A \cdot \frac{B_0 + \dots + B_n}{n + 1} + \frac{1}{n + 1} \sum_{j=0}^{n} \alpha_j B_{n-j} . $$
Phần thứ nhất tiến tới $AB$, vì các trung bình Cesàro là chính quy. Phần thứ hai có giá trị tuyệt đối không vượt quá $\frac{H}{n + 1} \sum_{j \le n} |\alpha_j|$, và cận này tiến tới 0 với cùng lý do. Nếu $\sum c_n$ hội tụ thì tổng của chuỗi cũng là tổng $(C, 1)$ của nó, nên tổng này là $AB$.
3. Thừa số là $\sum_{n \ge 1} (-1)^{n-1} n^{-1/2} = 0.6048986$ theo @ex:smby-abel-half. Bình phương của số này là $0.3659$.
:::

::: solution exr:smby-lambert
1. Gọi $p_1, \dots, p_r$ là các ước nguyên tố khác nhau của $m$, với $r \ge 1$. Các ước $d$ có $\mu(d) \ne 0$ là các tích của một số trong các số nguyên tố này. Có $\binom rj$ tích gồm $j$ số nguyên tố, nên tổng là $\sum_j \binom rj (-1)^j = (1 - 1)^r = 0$.
2. Đặt $x = e^{-\varepsilon}$ và $a_n = \frac{\mu(n)}{n}$. Với $\varphi(t) = \frac{t}{e^t - 1}$, trung bình là $\sum a_n \varphi(n \varepsilon) = \varepsilon \sum_{n \ge 1} \mu(n) \frac{x^n}{1 - x^n}$. Ta khai triển $\frac{x^n}{1 - x^n} = \sum_{j \ge 1} x^{nj}$. Chuỗi kép hội tụ tuyệt đối, vì $\sum_n \frac{x^n}{1 - x^n} \le \frac{1}{1 - x} \sum_n x^n < \infty$. Ta gom các số hạng có $nj = m$ như trong @eq:smby-lambert-series, và theo bước 1, chỉ còn lại số hạng với $m = 1$. Vậy trung bình là $\varepsilon x = \varepsilon e^{-\varepsilon}$. Trung bình này tiến tới 0, và đó là tổng theo phương pháp Lambert.
3. Theo @thm:smby-cutoff-regular, tổng sẽ bằng 0. Phát biểu rằng chuỗi hội tụ là một dạng của định lý số nguyên tố, và không suy ra được từ phép tính này.
:::

::: solution exr:smby-log-means
1. Với $n \le x \le n + 1$ ta có $|x^{-1+it} - n^{-1+it}| \le \int_n^{n+1} |{-1} + it| \, u^{-2} \, du \le |{-1} + it| \, n^{-2}$. Vậy $\sum_{n \le N} n^{-1+it}$ khác $\int_1^{N+1} x^{-1+it} \, dx = \frac{(N + 1)^{it} - 1}{it}$ nhiều nhất $|{-1} + it| \sum n^{-2}$. Tích phân có giá trị tuyệt đối không vượt quá $\frac{2}{|t|}$. Vậy các tổng bị chặn.
2. Một số bị chặn chia cho $\ln N$ tiến tới 0.
3. Với $n \le x \le n + 1$ ta có $|x^{it} - n^{it}| \le \frac{|t|}{n}$. Vậy $\sum_{n \le N} n^{it}$ bằng $\int_1^N x^{it} \, dx + O(\ln N) = \frac{N^{1+it}}{1 + it} + O(\ln N)$ với $N \ge 2$. Chia cho $N$, ta được công thức. Các số $N^{it} = e^{it \ln N}$ nằm trên đường tròn đơn vị. Các góc $t \ln N$ của chúng không bị chặn, và các bước của góc tiến tới 0, nên mỗi điểm của đường tròn là một điểm giới hạn. Các trung bình không có giới hạn.
:::

::: hint exr:smby-euler-composition
So sánh hệ số của $s_j$ ở hai vế, và dùng $\binom nk \binom kj = \binom nj \binom{n - j}{k - j}$.
:::

::: solution exr:smby-euler-composition
1. Hệ số của $s_j$ trong trung bình $(E, q)$ có chỉ số $n$ của các trung bình $(E, r)$ là
$$ \sum_{k=j}^{n} \frac{1}{(1 + q)^n} \binom nk q^{n-k} \frac{1}{(1 + r)^k} \binom kj r^{k-j} = \frac{\binom nj}{(1 + q)^n (1 + r)^j} \sum_{k=j}^{n} \binom{n-j}{k-j} q^{n-k} \Big( \frac{r}{1 + r} \Big)^{k-j} . $$
Tổng cuối cùng là $\big( q + \frac{r}{1 + r} \big)^{n-j} = \frac{(q + qr + r)^{n-j}}{(1 + r)^{n-j}}$ theo định lý nhị thức. Với $Q = q + r + qr$ ta có $1 + Q = (1 + q)(1 + r)$. Vậy hệ số là $\frac{1}{(1 + Q)^n} \binom nj Q^{n-j}$, đúng như ta muốn.
2. Đặt $p = \frac{r - q}{1 + q} > 0$. Khi đó $p + q + pq = r$. Vậy các trung bình $(E, r)$ là các trung bình $(E, p)$ của các trung bình $(E, q)$. Phương pháp $(E, p)$ chính quy, nên nếu các trung bình $(E, q)$ tiến tới $s$ thì các trung bình $(E, r)$ cũng tiến tới $s$.
3. Ta được $Q = 1 + 1 + 1 = 3$. Đối với chuỗi hình học, một bước với $(E, 1)$ biến $z^k$ thành $\big( \frac{z + 1}{2} \big)^n$, và hai bước cho $\frac12 \big( \frac{z + 1}{2} + 1 \big) = \frac{z + 3}{4}$. Điều kiện là $|z + 3| < 4$, tức là đĩa của $(E, 3)$.
:::

::: solution exr:smby-euler-borel
1. Thay $t_k = (1 + q)^{-k} \sum_j \binom kj q^{k-j} s_j$ vào vế phải. Hệ số của $s_j$ là $\binom nj \sum_{k=j}^{n} \binom{n-j}{k-j} (-q)^{n-k} q^{k-j} = \binom nj (q - q)^{n-j}$. Hệ số này bằng 1 với $j = n$ và bằng 0 với $j < n$. Vậy công thức đúng. Các trung bình hội tụ, nên $|t_k| \le H$ với mọi $k$, và $|s_n| \le H (1 + 2q)^n$. Khi đó $|a_n| \le |s_n| + |s_{n-1}| \le 2H (1 + 2q)^n$, với $s_{-1} = 0$. Vậy $\sum \frac{|a_n| t^n}{n!} \le 2H e^{(1 + 2q) t} < \infty$.
2. Mọi chuỗi đều hội tụ tuyệt đối, theo các cận ở bước 1. Ta nhân hai chuỗi trong số đó bằng @thm:cauchy-product:
$$ e^{qu} \sum_{n=0}^{\infty} \frac{s_n u^n}{n!} = \sum_{n=0}^{\infty} \frac{u^n}{n!} \sum_{k=0}^{n} \binom nk q^{n-k} s_k = \sum_{n=0}^{\infty} \frac{((1 + q) u)^n}{n!} t_n . $$
Nhân với $e^{-(1+q) u}$.
3. Vế phải ở bước 2 là trung bình của $(t_n)$ với các trọng số Poisson có tham số $T = (1 + q) u$. Trong chứng minh của @thm:smby-borel-regular ta đã thấy rằng các trung bình như vậy tiến tới $s$ nếu $t_n \to s$. Vậy $e^{-u} S(u) \to s$, và dạng mũ của phương pháp Borel cho tổng $s$. Theo điểm thứ nhất sau @eq:smby-borel-forms, chuỗi khả tổng Borel với tổng $s$.
4. Theo bước 1, một chuỗi có các số hạng tăng nhanh hơn mỗi $R^n$ thì không khả tổng $(E, q)$. Lấy $a(t) = e^{-t^2}$, tức là $a_{2m} = (-1)^m \frac{(2m)!}{m!}$ và $a_{2m+1} = 0$. Khi đó $\int_0^\infty e^{-t} e^{-t^2} \, dt$ hội tụ, và $|a_{2m}| \ge m!$.
:::

::: solution exr:smby-holder-means
Đặt $S_n^1 = (n + 1) \sigma_n$ và $S_n^2 = \sum_{m \le n} S_m^1 = \frac{(n + 1)(n + 2)}{2} \sigma_n^2$.

1. Đặt $D_m = \sigma_0 + \dots + \sigma_m = (m + 1) h_m$. Phép lấy tổng từng phần cho
$$ S_n^2 = \sum_{m=0}^{n} (m + 1) (D_m - D_{m-1}) = (n + 1) D_n - \sum_{m=0}^{n-1} D_m , \qquad D_{-1} = 0 . $$
Chia cho $\frac{(n + 1)(n + 2)}{2}$.
2. Ta có $\sigma_m = \frac{S_m^2 - S_{m-1}^2}{m + 1}$ với $S_{-1}^2 = 0$. Phép lấy tổng từng phần cho
$$ (n + 1) h_n = \sum_{m=0}^{n} \sigma_m = \frac{S_n^2}{n + 1} + \sum_{m=0}^{n-1} S_m^2 \Big( \frac{1}{m + 1} - \frac{1}{m + 2} \Big) = \frac{n + 2}{2} \sigma_n^2 + \frac12 \sum_{m=0}^{n-1} \sigma_m^2 . $$
3. Giả sử $\sigma_n^2 \to s$. Ở bước 2, phần thứ nhất tiến tới $\frac s2$. Phần thứ hai bằng $\frac{n}{2(n + 1)}$ nhân với trung bình của $\sigma_0^2, \dots, \sigma_{n-1}^2$, nên phần này cũng tiến tới $\frac s2$. Do đó $h_n \to s$. Bây giờ giả sử $h_n \to s$. Ở bước 1, phần thứ nhất tiến tới $2s$. Các số $m + 1$ với $0 \le m \le n - 1$ có tổng $\frac{n(n + 1)}{2}$. Vậy phần thứ hai bằng $-\frac{n}{n + 2}$ nhân với một trung bình có trọng số của $h_0, \dots, h_{n-1}$ với các trọng số $m + 1$. Phần này tiến tới $-s$ theo @exr:smby-weighted-mean. Do đó $\sigma_n^2 \to 2s - s = s$.
:::

::: solution exr:smby-tauberian-needed
1. Các giá trị $1$ và $-1$ xuất hiện vô hạn lần. Số $m$ ứng với $2m + 1$ chỉ số $m^2 \le n < (m + 1)^2$. Đặt $M = \lfloor \sqrt n \rfloor$. Các khối đầy đủ trước $M^2$ có tổng $\sum_{m < M} (-1)^m (2m + 1) = (-1)^{M-1} M$ (@exr:smby-odd-numbers), và khối cuối cùng đóng góp nhiều nhất $2M + 1$ theo giá trị tuyệt đối. Vậy $|s_0 + \dots + s_n| \le 3M + 1$ và $n + 1 > M^2$. Các trung bình tiến tới 0.
2. Với $n = m^2$ trong đó $m \ge 1$, dấu thay đổi, nên $|a_n| = 2$ và $n |a_n| = 2m^2$.
:::

::: hint exr:smby-mazur-orlicz
Ở bước 2, hàng $n$ nhìn thấy bước nhảy tại $\kappa_j$ theo một trong ba cách. Trọng số của hàng nằm gần như hoàn toàn bên phải $\kappa_j$, hoặc gần như hoàn toàn bên trái, hoặc trải ra ở cả hai phía. Hãy chọn các $\kappa_j$ cách xa nhau đến mức mỗi hàng trải ra ở cả hai phía với nhiều nhất một $j$.
:::

::: solution exr:smby-mazur-orlicz
1. Giả sử $A$ lấy được tổng của dãy bị chặn và phân kỳ $(x_k')$ với tổng $s$, và đặt $x_k = x_k' - s$. Dãy này bị chặn và phân kỳ. Vì các tổng hàng tiến tới 1, ta có $z_n \to s - s \cdot 1 = 0$. Dãy $(x_k)$ không tiến tới 0. Vậy có một $\delta > 0$ thỏa mãn $|x_k| \ge \delta$ với vô hạn giá trị $k$.
2. Đặt $\varepsilon' = \frac\varepsilon4$, và chọn một số nguyên $m \ge \frac{2 C H}{\varepsilon}$. Đối với dãy bằng $x_k$ khi $k > \kappa$ và bằng 0 khi $k \le \kappa$, dãy biến đổi là
$$ g_n(\kappa) = \sum_{k > \kappa} a_{nk} x_k = z_n - \sum_{k \le \kappa} a_{nk} x_k , \qquad \text{nên} \quad \sum_{k=0}^{\infty} a_{nk} v_k x_k = \frac1m \sum_{j=1}^{m} g_n(\kappa_j) . $$
Đặt $\kappa_1 = K$. Khi đã chọn $\kappa_j$, hãy chọn $N_j$ (lớn hơn $N_{j-1}$) sao cho $|z_n| \le \varepsilon'$ và $H \sum_{k \le \kappa_j} |a_{nk}| \le \varepsilon'$ với mọi $n > N_j$. Điều này làm được, vì mỗi cột tiến tới 0. Sau đó chọn $\kappa_{j+1} > \kappa_j$ sao cho $H \sum_{k > \kappa_{j+1}} |a_{nk}| \le \varepsilon'$ với hữu hạn hàng $n \le N_j$.

    Cố định một hàng $n$. Nếu $n > N_j$ thì công thức thứ hai của $g_n$ cho $|g_n(\kappa_j)| \le 2 \varepsilon'$. Nếu $j \ge 2$ và $n \le N_{j-1}$ thì công thức thứ nhất cho $|g_n(\kappa_j)| \le \varepsilon'$. Vì các $N_j$ tăng, nên còn lại nhiều nhất một $j$, đó là $j$ có $N_{j-1} < n \le N_j$ (hoặc $n \le N_1$ với $j = 1$). Với $j$ này, $|g_n(\kappa_j)| \le CH$. Vậy trung bình theo $j$ không vượt quá $\frac{CH}{m} + 2 \varepsilon' \le \frac\varepsilon2 + \frac\varepsilon2 = \varepsilon$.
3. Chọn $K_i \ge i$ đủ lớn để $\sum_{k > K_i} |a_{nk}| \le 2^{-i}$ với các hàng $n \le i$, và gọi $v^{(i)}$ là dãy ở bước 2 với $\varepsilon = 2^{-i}$ và $K = K_i$. Dãy này bằng 0 với $k \le K_i$, có các giá trị trong $[0, 1]$, và bằng 1 với mọi $k$ đủ lớn. Vậy $u_k = \sum_i v_k^{(i)}$ là một tổng hữu hạn với mỗi $k$, và $u_k \to \infty$. Với vô hạn giá trị $k$ ta có $|y_k| \ge \delta u_k$, nên $(y_k)$ không bị chặn. Với $n$ cố định, ta dùng định lý Tonelli cho tổng:
$$ \sum_{k=0}^{\infty} |a_{nk}| u_k = \sum_{i=1}^{\infty} \sum_{k=0}^{\infty} |a_{nk}| v_k^{(i)} \le \sum_{i < n} C + \sum_{i \ge \max(n, 1)} 2^{-i} < \infty . $$
4. Theo cận cuối cùng, ta có thể đổi thứ tự các tổng, và $\sum_k a_{nk} y_k = \sum_{i \ge 1} G_n^{(i)}$ với $G_n^{(i)} = \sum_k a_{nk} v_k^{(i)} x_k$. Theo bước 2, $|G_n^{(i)}| \le 2^{-i}$ với mọi $n$. Với $i$ cố định, dãy $v^{(i)} x$ chỉ khác $x$ ở hữu hạn vị trí. Vậy $G_n^{(i)} - z_n$ là một tổ hợp của hữu hạn cột, và $G_n^{(i)} \to 0$ khi $n \to \infty$. Chuỗi theo $i$ hội tụ đều theo $n$ (@prop:nsp-m-test), nên ta có thể lấy giới hạn từng số hạng, và $\sum_k a_{nk} y_k \to 0$.
:::

::: solution exr:smby-zeta-3
1. Với $u = x^2$, tích phân là $\frac12 \int_0^1 u (1 - u)^7 \, du = \frac12 \mathrm{B}(2, 8) = \frac12 \cdot \frac{1! \, 7!}{9!} = \frac{1}{144}$.
2. Trên $[0, N]$, hàm $f(x) = x^3 (1 - \frac{x^2}{N^2})^7$ là một đa thức, $f(x) = x^3 - \frac{7 x^5}{N^2} + \cdots$ Ta dùng công thức Euler-Maclaurin trên đoạn này. Tại $x = N$, mọi đạo hàm đến cấp 6 đều bằng 0. Tại $x = 0$ ta có $f(0) = f'(0) = 0$, $f'''(0) = 6$ và $f^{(5)}(0) = -\frac{840}{N^2}$. Vậy các số hạng với $B_4$ và $B_6$ là
$$ -\frac{B_4}{4!} \cdot 6 = \frac{1}{120} , \qquad -\frac{B_6}{6!} \cdot \Big( -\frac{840}{N^2} \Big) = \frac{1}{42 \cdot 720} \cdot \frac{840}{N^2} = \frac{1}{36 N^2} . $$
Số hạng với $B_8$ và số hạng dư chứa $f^{(7)}$ tại hai đầu mút và $\int_0^N |f^{(8)}| \, dx$. Vì $f(x) = N^3 g(\frac xN)$ với một đa thức $g$ cố định, cả hai đều là $O(N^{-4})$. Hằng số xuất phát từ $B_4$ theo cùng cách như $\zeta(-3) = -\frac{B_4}{4} = \frac{1}{120}$ trong @prop:gz-zeta-bernoulli.
3. Các giá trị là $r_{10} = 0.0086562$, $r_{20} = 0.0084064$ và $r_{40} = 0.0083509$. Các tổ hợp là $0.0083231$ từ hai số đầu và $0.0083324$ từ hai số cuối. Giá trị $\frac{1}{120}$ là $0.0083333$.
:::

::: solution exr:smby-lean
Định lý của Mathlib cho giới hạn của $\frac1n \sum_{k < n} s_k$. Ta hợp định lý này với ánh xạ $n \mapsto n + 1$, ánh xạ này tiến tới vô cùng.

```lean
import Mathlib.Analysis.Asymptotics.SpecificAsymptotics

open Filter Topology

theorem mean_tendsto (s : ℕ → ℝ) (l : ℝ) (h : Tendsto s atTop (𝓝 l)) :
    Tendsto (fun n : ℕ => 1 / ((n : ℝ) + 1) * ∑ k ∈ Finset.range (n + 1), s k)
      atTop (𝓝 l) := by
  have h1 := h.cesaro.comp (tendsto_add_atTop_nat 1)
  refine h1.congr fun n => ?_
  simp [one_div]
```
:::
