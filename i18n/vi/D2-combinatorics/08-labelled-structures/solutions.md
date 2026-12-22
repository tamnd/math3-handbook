---
title: Lời giải
source: content/D2-combinatorics/08-labelled-structures/solutions.md
source_hash: "f0706562"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lbl-classes
1. Số phép đối hợp của $[0], [1], [2], [3]$ là $1, 1, 2, 4$, nên chuỗi bắt đầu bằng $1 + x + x^2 + \frac23 x^3$.
2. Các đối xứng đổi chỗ hai đầu của cạnh và đổi chỗ hai đỉnh còn lại, nên $s = 4$, và có $24/4 = 6$ đồ thị, mỗi đồ thị ứng với một cặp.
3. Từ được gán nhãn lại là $4 9 3 8$, và phép rút gọn của $9 3 8 4$ là $4 1 3 2$.
:::

::: answer chk:lbl-constructions
1. Theo @eq:lbl-product có $\binom{5}{1} \cdot 1 \cdot 3! = 30$. Mỗi đối tượng là một nhãn đơn cùng với một hoán vị vòng của bốn nhãn còn lại.
2. Các hệ số của $1/(2 - \exp x)$ cho 75. Các số toàn ánh là $1, 14, 36, 24$, với tổng 75.
3. Chúng tạo thành $\operatorname{SET}_2(\operatorname{CYC}(\mathcal{Z}))$, với chuỗi $\frac12 \bigl( \log \frac{1}{1 - x} \bigr)^2$. Hệ số của $x^4$ là $\frac12 \bigl( \frac23 + \frac14 \bigr) = \frac{11}{24}$, nên có 11: 8 hoán vị có một 3-chu trình và một điểm bất động, và 3 hoán vị có hai 2-chu trình.
:::

::: answer chk:lbl-exponential
1. $c_5 = 1024 - (1 \cdot 1 \cdot 64 + 4 \cdot 1 \cdot 8 + 6 \cdot 4 \cdot 2 + 4 \cdot 38 \cdot 1) = 1024 - 296 = 728$.
2. Với $c_1, c_2, c_3, c_4 = 1, 1, 3, 16$: $g_2 = 2$, $g_3 = 2 + 2 + 3 = 7$ và $g_4 = 7 + 6 + 9 + 16 = 38$.
3. Hệ số của $u^2$ trong @eq:lbl-exp-bivariate là $\frac12 C(x)^2$, trong đó $C(x)$ là chuỗi @eq:lbl-connected.
:::

::: answer chk:lbl-restricted
1. $t_7 = 76 + 6 \cdot 26 = 232$ và $t_8 = 232 + 7 \cdot 76 = 764$.
2. Chuỗi là $\exp(x^2/2)$, và hệ số của $x^6/6!$ là $6!/(2^3 \cdot 3!) = 15$.
3. Tích là $u^4 + 6u^3 + 11u^2 + 6u$, nên $c(4, 2) = 11$.
:::

::: answer chk:lbl-trees
1. Hệ số của $x^3$ trong $\exp T$ là $\frac32 + 1 + \frac16 = \frac83$, nên $t_4 = 4! \cdot \frac83 = 64 = 4^3$.
2. Các điểm tuần hoàn là 1, 2, 3, tạo thành một 3-chu trình, và điểm bất động 6. Cây của 1 chứa 4 và 5, với 4 là con của 1 và 5 là con của 4. Các cây của 2, 3 và 6 là các đỉnh đơn.
3. Một rừng gồm ba đỉnh đơn. Sáu rừng có một cạnh, với 3 cách chọn cạnh và 2 cách chọn gốc của nó, và một đỉnh đơn. Chín rừng là các cây có gốc. Tổng cộng là $16 = 4^2$.
:::

::: answer chk:lbl-alternating
1. 1324, 1423, 2314, 2413 và 3412.
2. $2 E_5 = 5 + 4 \cdot 2 + 6 \cdot 1 + 4 \cdot 2 + 5 = 32$, nên $E_5 = 16$.
3. Hàng 4 là $0, 2, 4, 5, 5$ và hàng 5 là $0, 5, 10, 14, 16, 16$. Vậy $E_4 = 5$, $E_5 = 16$, và $E_6 = 61$ là tổng của hàng 5.
:::

## Bài tập

::: solution exr:lbl-small-egf
1. Các bình cỡ ít nhất 2 có chuỗi $\exp x - 1 - x$. Số hoán vị vòng độ dài $2m$ là $(2m - 1)!$, nên chuỗi của chúng là $\sum_m x^{2m}/(2m) = \frac12 \log \frac{1}{1 - x^2}$.
2. Một hàm $f$ chia $[n]$ thành dãy các tập $f^{-1}(1), \dots, f^{-1}(m)$, một số có thể rỗng, không có cấu trúc trên mỗi tập. Vậy các hàm tạo thành $\operatorname{SEQ}_m(\mathcal{U}) = \mathcal{U} \star \dots \star \mathcal{U}$, với chuỗi $(\exp x)^m = \exp(mx)$ theo @lem:smb-exp-log. Các hệ số $m^n$ của nó khớp với số các hàm.
3. Đó là $\mathcal{Z} \star \mathcal{U}$: một nhãn được đánh dấu và bình các nhãn còn lại. Có $n! \, [x^n] \, x \exp x = n$ đối tượng cỡ $n$, mỗi đối tượng ứng với một cách chọn nhãn được đánh dấu.
:::

::: solution exr:lbl-involutions-small
1. Ánh xạ đồng nhất; sáu phép chuyển vị $(12), (13), (14), (23), (24), (34)$; và ba tích $(12)(34)$, $(13)(24)$, $(14)(23)$.
2. Các giá trị là $1, 1, 2, 4, 10, 26, 76$. Với $n = 6$, tổng là $1 + 15 + 45 + 15 = 76$, và $t_5 + 5 t_4 = 26 + 50 = 76$.
:::

::: solution exr:lbl-connected-small
1. Ba đường đi, với đỉnh giữa là 1, 2 hoặc 3, và tam giác.
2. Đường đi có $s = 2$ và cho 12 đồ thị. Hình sao có $s = 6$ và cho 4, và chu trình có $s = 8$ và cho 3. Tam giác có đuôi có $s = 2$ và cho 12, chu trình có một dây cung có $s = 4$ và cho 6, và đồ thị đầy đủ có $s = 24$ và cho 1. Tổng là 38.
3. Tỉ lệ khoảng $0.98045$ với $n = 10$ và $0.99414$ với $n = 12$, gần với $1 - n/2^{n-1}$.
:::

::: solution exr:lbl-cycles-three
1. $A = \exp(x + x^2/2 + x^3/3)$, nên $A' = (1 + x + x^2) A$ theo @lem:smb-exp-log. Hệ số của $x^n/n!$ cho hệ thức truy hồi.
2. $1, 1, 2, 6, 18, 66, 276, 1212$.
3. Một hoán vị của $[5]$ có một 4-chu trình có một điểm bất động, nên có $5 \cdot 3! = 30$ hoán vị như vậy, và có $4! = 24$ chu trình độ dài năm. Vậy $a_5 = 120 - 30 - 24 = 66$.
:::

::: solution exr:lbl-blocks-two-three
1. $\exp(x^2/2 + x^3/6)$, theo @prop:lbl-restricted-blocks.
2. $1, 0, 1, 1, 3, 10, 25, 105, 385, 1540$ với $n = 0, \dots, 9$.
3. Có $6!/(2^3 \cdot 3!) = 15$ phân hoạch thành ba cặp và $\frac12 \binom{6}{3} = 10$ phân hoạch thành hai bộ ba, nên 25.
:::

::: solution exr:lbl-no-fixed-maps
1. Mỗi $i$ có $n - 1$ cách chọn $f(i) \ne i$, nên có $(n - 1)^n$.
2. Một điểm bất động là một chu trình độ dài 1 trong tập các chu trình cây. Các chu trình độ dài 1 tạo thành $\operatorname{CYC}_1(\mathcal{T})$, với chuỗi $T$. Vậy các ánh xạ không có điểm bất động tạo thành $\operatorname{SET}$ của các chu trình còn lại, với chuỗi $\exp \bigl( \log \frac{1}{1 - T} - T \bigr) = \exp(-T)/(1 - T)$.
3. Với $T = x + x^2 + \frac32 x^3 + \dots$, ta được $\exp(-T) = 1 - x - \frac12 x^2 - \frac23 x^3 + \dots$ và $1/(1 - T) = 1 + x + 2x^2 + \frac92 x^3 + \dots$. Tích là $1 + 0 \cdot x + \frac12 x^2 + \frac43 x^3 + \dots$, cho $0, 1, 8$ với $n = 1, 2, 3$.
:::

::: solution exr:lbl-zigzag-eight
1. Các hàng 6 đến 8 là $0, 16, 32, 46, 56, 61, 61$, rồi $0, 61, 122, 178, 224, 256, 272, 272$, rồi $0, 272, 544, 800, 1024, 1202, 1324, 1385, 1385$. Vậy $E_7 = 272$, $E_8 = 1385$, và $E_9 = 7936$ là tổng của hàng 8.
2. $2 E_8 = 2 (E_0 E_7 + 7 E_1 E_6 + 21 E_2 E_5 + 35 E_3 E_4) = 2 (272 + 427 + 336 + 350) = 2 \cdot 1385$.
3. Tỉ số của $E_n/n!$ và $2 (2/\pi)^{n+1}$ là $1.0014$ với $n = 5$ và khoảng $1 - 6 \cdot 10^{-6}$ với $n = 10$. Nó tiến tới 1 rất nhanh. Chương 11 giải thích điều này bằng cực điểm của $\sec x + \tan x$ tại $x = \pi/2$.
:::

::: solution exr:lbl-fubini
1. Từ $(2 - \exp x) A = 1$ ta được $2A = 1 + \exp x \cdot A$. Với $n \ge 1$, hệ số của $x^n/n!$ cho $2 a_n = \sum_{k=0}^{n} \binom{n}{k} a_{n-k}$, và số hạng với $k = 0$ là $a_n$. Trừ nó đi để được khẳng định. Bằng lời, khối đầu tiên là một tập khác rỗng gồm $k$ nhãn, và các khối còn lại tạo thành một phân hoạch tập hợp có thứ tự của phần còn lại.
2. $1, 1, 3, 13, 75, 541, 4683$.
3. Một phân hoạch tập hợp có thứ tự thành $k$ khối là một phân hoạch tập hợp thành $k$ khối cùng với một thứ tự trên các khối của nó, và có $k!$ thứ tự.
:::

::: solution exr:lbl-rooted-forests
1. Trên $[2]$: hai đỉnh đơn, và cạnh với gốc 1 hoặc gốc 2, nên $3 = 3^1$. Trên $[3]$ có 16, như trong @chk:lbl-trees.
2. Nối đỉnh mới $n + 1$ với gốc của mỗi cây của rừng, và lấy $n + 1$ làm gốc. Bỏ gốc $n + 1$ đảo ngược việc này. Đổi chỗ các nhãn $r$ và $n + 1$ là một song ánh từ các cây có gốc $r$ đến các cây có gốc $n + 1$, nên mỗi gốc trong $n + 1$ gốc có cùng số cây.
:::

::: solution exr:lbl-even-cycles
1. Đặt $L = \sum_{m \ge 1} x^{2m}/(2m)$. Khi đó $L' = x/(1 - x^2)$, nên $B' = L' B$. Ngoài ra $2L = \log \frac{1}{1 - x^2}$, nên $B^2 = \exp(2L) = 1/(1 - x^2)$ theo @lem:smb-exp-log.
2. Các hệ số của $x^n/n!$ trong $(1 - x^2) B' = x B$ cho $b_{n+1} - n (n - 1) b_{n-1} = n \, b_{n-1}$, tức là $b_{n+1} = n^2 b_{n-1}$. Với $b_0 = 1$ và $b_1 = 0$, điều này cho các khẳng định.
3. Với $n = 4$: 6 chu trình độ dài bốn và 3 cặp 2-chu trình cho 9 hoán vị có chu trình chẵn. Ánh xạ đồng nhất và 8 hoán vị có một 3-chu trình cho 9 hoán vị có chu trình lẻ.
:::

::: hint exr:lbl-exp-formula-proof
Với phần 2, lấy đạo hàm của $\exp C$, như trong chứng minh của định lý, và dùng quy nạp theo $n$. Trong phần 3 chỉ có $c_1$ khác 0: các đối tượng với $g_n = 1$ là các bình, và các phần liên thông của chúng là các nhãn đơn.
:::

::: hint exr:lbl-dobinski-polynomial
Trong phần 1, hệ số của $u^k x^n/n!$ là $S(n, k)$, và chuỗi thứ hai của tích Cauchy trở thành $\sum_i (-u)^i/i!$, với tổng $e^{-u}$. Trong phần 3, đạo hàm bằng $u \exp x$ nhân với chuỗi.
:::

::: hint exr:lbl-connected-mappings
Các giá trị là $1, 3, 17, 142, 1569$. Một ánh xạ liên thông có $k$ điểm tuần hoàn là một cách chọn $k$ điểm, một chu trình trên chúng và một rừng có gốc trên $[n]$ với $k$ gốc này. Dùng số $k \, n^{n-k-1}$ các rừng có gốc trên $[n]$ với $k$ gốc cho trước.
:::

::: hint exr:lbl-mean-cycles
Đạo hàm của $u^{\overline{n}} = \prod_{j=0}^{n-1} (u + j)$ theo $u$ là $u^{\overline{n}} \sum_j 1/(u + j)$. Với phần 3, một tập cho trước gồm $k$ nhãn là một chu trình của $\sigma$ với xác suất $(k - 1)! \, (n - k)!/n!$, và có $\binom{n}{k}$ tập như vậy.
:::

::: hint exr:lbl-andre
Trong phần 1, tìm một phương trình vi phân cho chuỗi, như trong chứng minh của @thm:lbl-andre. Trong phần 2, nhãn lớn nhất là gốc, và các phần bên trái và bên phải của nó cho hai cây con. Trong phần 3, một phần tử có con trái đúng khi phần tử kề bên trái của nó nhỏ hơn, và có con phải đúng khi phần tử kề bên phải của nó nhỏ hơn.
:::

::: hint exr:lbl-riddell
Trọng số $y^e$ có tính nhân qua các thành phần, nên chứng minh của @thm:lbl-exponential-formula vẫn đúng với trọng số. Trên $[4]$, các đồ thị liên thông có 3, 4, 5 và 6 cạnh theo $16, 15, 6, 1$ cách.
:::

::: hint exr:lbl-gilbert
Khi cho phép khuyên, có $2^{\binom{n}{2} + n}$ đồ thị trên $[n]$. Số đồ thị liên thông trên $[1], [2], [3]$ là $2, 4, 32$: các khuyên có thể chọn tự do trên một đồ thị đơn liên thông.
:::

::: hint exr:lbl-joyal
Một loài gửi mỗi tập hữu hạn $U$ thành một tập hữu hạn $F[U]$, và mỗi song ánh $U \to V$ thành một song ánh $F[U] \to F[V]$, theo cách tương thích với phép hợp. Với phần 3, điểm thêm vào cắt một chu trình thành một dãy bắt đầu sau nó.
:::
