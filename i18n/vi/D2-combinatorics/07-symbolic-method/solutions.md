---
title: Lời giải
source: content/D2-combinatorics/07-symbolic-method/solutions.md
source_hash: "f11ffcad"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:smb-classes
1. Có $2^n$ đối tượng cỡ $n$, nên $A(x) = \sum_n 2^n x^n = 1/(1 - 2x)$.
2. Chuỗi của $\mathcal{A} \times \mathcal{A}$ là $1/(1 - 2x)^2$, với hệ số $(n + 1) 2^n$, nên có $6 \cdot 32 = 192$ cặp cỡ 5.
3. Không. Có vô hạn từ có kích thước 1, nên tập các đối tượng cỡ 1 không hữu hạn.
:::

::: answer chk:smb-sequence
1. Theo @eq:smb-compositions, chuỗi là $1/(1 - x - x^3)$, với các hệ số $1, 1, 1, 2, 3, 4, 6$, nên có 6. Chúng là $3 + 3$, 4 thứ tự của $3 + 1 + 1 + 1$, và $1 + 1 + 1 + 1 + 1 + 1$.
2. $\binom{6}{2} = 15$.
3. Một từ như vậy là một dãy các khối $b$ và $aa$, nên lớp là $\operatorname{SEQ}(\mathcal{Z} + \mathcal{Z}^2)$, với chuỗi $1/(1 - x - x^2)$.
:::

::: answer chk:smb-multiset
1. $\sigma(1), \dots, \sigma(5)$ là $1, 3, 4, 7, 6$, nên $5 p(5) = 1 \cdot 5 + 3 \cdot 3 + 4 \cdot 2 + 7 \cdot 1 + 6 \cdot 1 = 35$ và $p(5) = 7$.
2. $\operatorname{MSET}(\mathcal{B})$ có chuỗi $1/(1 - x)^2$, nên nó có 4 đối tượng cỡ 3: $aaa$, $aab$, $abb$ và $bbb$. $\operatorname{PSET}(\mathcal{B})$ có chuỗi $(1 + x)^2$, không có đối tượng cỡ 3.
3. $\frac14 (2^4 + 2^2 + 2 \cdot 2) = 6$: 0000, 0001, 0011, 0101, 0111 và 1111.
:::

::: answer chk:smb-recursive
1. $M_5 = M_4 + \sum_{k=0}^{3} M_k M_{3-k} = 9 + (4 + 2 + 2 + 4) = 21$.
2. $\binom{4}{0} C_0 + \binom{4}{2} C_1 + \binom{4}{4} C_2 = 1 + 6 + 2 = 9$.
3. Bỏ cặp ngoặc ngoài cùng: $abcd$; $(ab)cd$, $a(bc)d$ và $ab(cd)$; $(abc)d$ và $a(bcd)$; $((ab)c)d$, $(a(bc))d$, $a((bc)d)$, $a(b(cd))$ và $(ab)(cd)$.
:::

::: answer chk:smb-parameters
1. Một chữ cái là $u x$, $x$ hoặc $x$, nên chuỗi là $1/(1 - (2 + u) x)$. Khi đó $A_u(x, 1) = x/(1 - 3x)^2$, với hệ số $n 3^{n-1}$, và trung bình là $n/3$.
2. $N(5, k) = 1, 10, 20, 10, 1$, với tổng $42 = C_5$.
3. $C(x, -1) = 1/(1 + x/(1 - x)) = 1 - x$. Hệ số của $x^n$ của nó là số hợp thành của $n$ có số phần chẵn trừ đi số hợp thành có số phần lẻ, bằng 0 với $n \ge 2$.
:::

::: answer chk:smb-trees
1. $c_4 = 1 + 2 \cdot 1 + 4 \cdot 4 = 19$, và $4 h_5 = c_1 h_4 + c_2 h_3 + c_3 h_2 + c_4 h_1 = 4 + 6 + 7 + 19 = 36$.
2. Các cây là đường đi, hình sao có bốn lá, và cây có một đỉnh bậc 3 với một nhánh dài hơn. Khi đó $f_5 = 9 - \frac12 (4 + 2 + 2 + 4) = 3$.
3. Một: gốc có các con là một lá và một đường đi hai đỉnh.
:::

## Bài tập

::: solution exr:smb-words-compositions
1. Các phần là $\operatorname{SEQ}_{\ge 3}(\mathcal{Z})$, với chuỗi $x^3/(1 - x)$, nên chuỗi là $1/(1 - x^3/(1 - x)) = (1 - x)/(1 - x - x^3)$. Các số đếm với $n = 0, \dots, 10$ là $1, 0, 0, 1, 1, 1, 2, 3, 4, 6, 9$.
2. $\binom{9}{3} = 84$.
3. Lớp là $\mathcal{E} + (\mathcal{Z} + \mathcal{Z}) \times \operatorname{SEQ}(\mathcal{Z} + \mathcal{Z} + \mathcal{Z})$, với chuỗi $1 + 2x/(1 - 3x) = (1 - x)/(1 - 3x)$, nên có $2 \cdot 3^{n-1}$ từ độ dài $n \ge 1$.
:::

::: solution exr:smb-motzkin-first
1. $HHH$, $HUD$, $UDH$ và $UHD$.
2. $\binom{6}{0} C_0 + \binom{6}{2} C_1 + \binom{6}{4} C_2 + \binom{6}{6} C_3 = 1 + 15 + 30 + 5 = 51$.
3. Đường đi 4 đỉnh; gốc có hai con, con bên trái hoặc con bên phải có một con; và gốc có một con, con này có hai con. Đó là $4 = M_3$ cây.
:::

::: solution exr:smb-parts-one-two
1. Lớp là $\operatorname{SEQ}(\mathcal{Z} + u \mathcal{Z}^2)$, với dấu $u$ trên mỗi phần 2, nên chuỗi là $1/(1 - x - u x^2)$.
2. Một hợp thành có $k$ phần 2 có $n - 2k$ phần 1, nên tổng cộng $n - k$ phần, và nó là một cách chọn vị trí của $k$ số 2 trong số đó. Đặt $u = 1$ cho $\sum_k \binom{n-k}{k} = [x^n] \, 1/(1 - x - x^2) = F_{n+1}$.
:::

::: solution exr:smb-odd-parts
1. Đặt $G = 1/(1 - x - x^2) = \sum_n F_{n+1} x^n$. Hệ số của $x^n$ trong $(1 - x^2) G$ là $F_{n+1} - F_{n-1} = F_n$ với $n \ge 2$, và $F_2 = F_1$ với $n = 1$.
2. $5$, $3 + 1 + 1$, $1 + 3 + 1$, $1 + 1 + 3$ và $1 + 1 + 1 + 1 + 1$, tổng cộng năm.
3. Thay phần đầu tiên $2j + 1$ bằng $j$ phần 2, và mỗi phần sau $2j + 1$ bằng một phần 1 theo sau là $j$ phần 2. Tổng giảm đi 1. Để đảo ngược, cắt hợp thành của $n - 1$ trước mỗi phần 1.
:::

::: solution exr:smb-degree-023
1. Một cây là một gốc không có cây con, có hai, hoặc có ba, nên $\mathcal{T} = \mathcal{Z} \times (\mathcal{E} + \mathcal{T}^2 + \mathcal{T}^3)$.
2. $t_1, \dots, t_9 = 1, 0, 1, 1, 2, 5, 8, 21, 42$.
3. Hai cây có gốc với hai con: một lá và cây gồm một gốc với ba lá, theo hai thứ tự. Ba cây có gốc với ba con: hai lá và cây gồm một gốc với hai lá, ở ba vị trí.
:::

::: solution exr:smb-narayana-bgf
1. Một cây phẳng là một đỉnh đơn, là một lá và cho $xu$, hoặc một gốc với một dãy khác rỗng các cây con, cho $x P/(1 - P)$. Khi đó gốc không phải là lá, và các lá là các lá của các cây con.
2. Các hệ số là $u + 3u^2 + u^3$ và $u + 6u^2 + 6u^3 + u^4$, các hàng $N(3, k)$ và $N(4, k)$ của @eq:smb-narayana.
:::

::: solution exr:smb-mean-leaves
1. Vì $N(n, k) = N(n, n + 1 - k)$, số lá $k$ và $n + 1 - k$ có cùng phân phối, nên trung bình của chúng bằng nhau và có tổng $n + 1$.
2. Lấy đạo hàm cho $P_u = x + x P_u/(1 - P)^2$ tại $u = 1$. Vì $1 - P = x/P$ và $P^2 = P - x$, điều này là $P_u = x^2/(2x - P)$. Bây giờ $2x - P = \sqrt{1 - 4x} \, P$, nên $P_u = x(1 - P)/\sqrt{1 - 4x} = x \bigl( 1/\sqrt{1 - 4x} + 1 \bigr)/2$. Hệ số của $x^{n+1}$ của nó là $\binom{2n}{n}/2$, và chia cho $C_n$ cho $(n + 1)/2$.
:::

::: solution exr:smb-distinct-pset
1. Chúng là $\operatorname{PSET}$ của lớp các số nguyên lẻ, với chuỗi $\prod_{k \ge 0} (1 + x^{2k+1})$.
2. Với $n = 0, \dots, 15$: $1, 1, 0, 1, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 4$.
3. Các số đếm trùng nhau. Các móc của một phân hoạch tự liên hợp, tính từ đường chéo, có các độ dài lẻ phân biệt, và đây là một song ánh.
:::

::: solution exr:smb-necklace-prime
1. Lớp là $\operatorname{CYC}(q \mathcal{Z})$. Các ước của $p$ là 1 và $p$, với $\varphi(1) = 1$ và $\varphi(p) = p - 1$, nên số đếm là $\frac{1}{p} \bigl( q^p + (p - 1) q \bigr)$.
2. Số đếm là một số nguyên, nên $p$ chia hết $q^p - q$.
3. Một từ bằng một phép quay khác của chính nó có một chu kỳ chia hết $p$, nên nó là một trong $q$ từ hằng. $q^p - q$ từ còn lại chia thành các lớp gồm $p$ phép quay khác nhau.
:::

::: solution exr:smb-cyclic-compositions
1. Lớp là $\operatorname{CYC}(\mathcal{I})$ với $I(x) = x/(1 - x)$. Trong @eq:smb-cycle, $\log \frac{1}{1 - I(x^d)}$ có hệ số $(2^{m} - 1)/m$ tại $x^{dm}$, vì $1/(1 - I(x)) = (1 - x)/(1 - 2x)$ và $\log \frac{1 - x}{1 - 2x} = \sum_m (2^m - 1) x^m/m$. Gom các số hạng với $d m = n$ cho công thức.
2. Với 4: $4$, $3 + 1$, $2 + 2$, $2 + 1 + 1$, $1 + 1 + 1 + 1$. Với 5: $5$, $4 + 1$, $3 + 2$, $3 + 1 + 1$, $2 + 2 + 1$, $2 + 1 + 1 + 1$, $1 + 1 + 1 + 1 + 1$. Các số đếm với $n \le 10$ là $1, 2, 3, 5, 7, 13, 19, 35, 59, 107$.
:::

::: hint exr:smb-powerset-proof
Lấy lôgarit của một tích hữu hạn $\prod_{n \le N} (1 + x^n)^{b_n}$ và khai triển $\log(1 + x^n)$. Đổi thứ tự hai tổng cho $\sum_k (-1)^{k-1} B_N(x^k)/k$, và các số hạng bậc nhiều nhất $N$ không phụ thuộc vào các $b_n$ sau đó.
:::

::: hint exr:smb-parts-variance
$C_{uu}(x, 1) = 2x^2 (1 - x)/(1 - 2x)^3$, nên $\mathbb{E} \bigl( \chi (\chi - 1) \bigr) = (n - 1)(n + 2)/4$. Không dùng chuỗi: mỗi khe trong $n - 1$ khe là một nhát cắt với xác suất $1/2$, độc lập, và số phần nhiều hơn số nhát cắt một.
:::

::: hint exr:smb-schroeder-paths
Quay mặt phẳng một góc $45°$: các bước $(1, 0)$, $(0, 1)$ và $(1, 1)$ trở thành $U$, $D$ và $F$. Một đường có $k$ bước lên có $n - k$ bước nằm ngang và tổng cộng $n + k$ bước. Các giá trị là $1, 2, 6, 22, 90, 394, 1806, 8558, 41586$.
:::

::: hint exr:smb-otter-small
$f_6 = 20 - \frac12 (30 - 2) = 6$ và $f_7 = 48 - \frac12 \cdot 74 = 11$. Một ankan không có đỉnh nào bậc trên 4, và hình sao có năm lá là cây đầu tiên không thỏa mãn.
:::

::: hint exr:smb-motzkin-paper
Điểm 1 không nằm trên dây cung nào, hoặc nó được nối với một điểm $k$, và dây cung chia các điểm còn lại thành $k - 2$ điểm bên trong và $n - k$ điểm bên ngoài. Điều này cho $M = 1 + xM + x^2 M^2$. Với các đường, đọc các điểm theo thứ tự: một điểm tự do là $H$, đầu thứ nhất của một dây cung là $U$ và đầu thứ hai là $D$.
:::

::: hint exr:smb-cayley-trees
Một cây có $n$ đỉnh có $n - 1$ cạnh, nên số cây có $r$ nhánh của Cayley là $h_{r+1}$. Chia @eq:smb-rooted-trees cho $x$.
:::

::: hint exr:smb-otter
Với một cây, số loại đỉnh trừ số loại cạnh cộng số cạnh đối xứng bằng 1, và một cây có nhiều nhất một cạnh đối xứng. Lấy tổng trên các cây có $n$ đỉnh, các đỉnh cho $h_n$, các cạnh cho các cặp không thứ tự gồm hai cây có gốc, $\frac12 (H^2 + H(x^2))$, và các cạnh đối xứng cho $H(x^2)$.
:::

::: hint exr:smb-flajolet
Phép trỏ cho $x \, \frac{d}{dx} A(x)$, và phép thế cho $A(B(x))$. Các cây phẳng có trỏ có chuỗi $x P'(x)$, nên có $n C_{n-1}$ cây như vậy, sáu cây với $n = 3$.
:::
