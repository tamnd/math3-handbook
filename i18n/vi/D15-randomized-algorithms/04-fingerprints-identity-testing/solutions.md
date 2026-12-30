---
title: "Lời giải"
source: content/D15-randomized-algorithms/04-fingerprints-identity-testing/solutions.md
source_hash: "7ae6346d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fing-opening

1. Cả hai số đều nhỏ hơn $2 \cdot 10^6 < 2^{21}$, nên mỗi số cần $21$ bit, và Alice gửi $42$ bit. Bob sai với xác suất nhỏ hơn $n/p < 1000/10^6 = 10^{-3}$.
2. Không. Hai tệp bằng nhau cho cùng một đa thức, nên $A(r) \equiv B(r) \pmod p$ với mọi $r$.
3. Với $r = 2$ cố định, giao thức không có lựa chọn ngẫu nhiên nào, và một số tệp khác nhau luôn qua được. Giá trị $A(2)$ là số mà tệp viết ra trong hệ nhị phân. Vậy tệp viết số $p$ và tệp gồm toàn bit 0 đều cho số dư $0$.
:::

::: answer chk:fing-freivalds

1. Với $r = 0$ ta được $Br = 0$, $A(Br) = 0$ và $Cr = 0$, nên hai vế khớp nhau với mọi $A$, $B$, $C$.
2. Sau $k$ lần chạy, xác suất sai nhiều nhất là $2^{-k}$. Vì $2^{19} = 524288 < 10^6 \le 2^{20}$, ta cần $k = 20$ lần chạy.
3. Dòng 3 tốn $3n^2 = 3 \cdot 10^6$ phép nhân và $3n(n - 1) < 3 \cdot 10^6$ phép cộng. Số phép nhân này ít hơn $10^9$ khoảng $333$ lần.
:::

::: answer chk:fing-fingerprints

1. Vì $2^{19} < 1000003 < 2^{20}$, mỗi số cần $20$ bit. Giao thức gửi $2 \cdot 20 + 1 = 41$ bit. Nó sai với xác suất nhiều nhất $999/1000003 < 10^{-3}$.
2. Cặp trộn $(x, x')$. Nó nằm trong hình chữ nhật $S_\ell$, nên lần chạy của nó kết thúc ở lá $\ell$ với câu trả lời $1$, nhưng $\mathrm{EQ}(x, x') = 0$.
3. Lấy $100$ và $010$. Giá trị $A(1)$ là số các bit 1 trong xâu, bằng $1$ với cả hai xâu, với mọi số nguyên tố $p$.
:::

::: answer chk:fing-pit

1. Các cổng $x$, $y$, $x + y$ rồi $10$ phép bình phương cho $(x + y)^{1024}$, nên $s = 13$ cổng. Bậc là $2^{10}$, và cận là $2^{s-1} = 2^{12}$.
2. Ở đây $t = 2 \cdot 10 + 6 = 26$, $K = 2^{11} = 2048$, và dòng 2 thực hiện nhiều nhất $4t = 104$ lần thử.
3. Không. Câu trả lời “khác không” có nghĩa là $c \bmod q \ne 0$. Khi đó $c = P(a_1, \dots, a_k) \ne 0$, nên $P$ không phải là đa thức không.
:::

::: answer chk:fing-matching-test

1. Ma trận là $\begin{pmatrix} x_{11} & x_{12} \\ x_{21} & x_{22} \end{pmatrix}$, và định thức của nó là $x_{11} x_{22} - x_{12} x_{21}$. Định thức bằng $0$ khi và chỉ khi $x_{11} x_{22} = x_{12} x_{21}$.
2. Phép kiểm tra bỏ sót một cặp ghép hoàn hảo với xác suất nhiều nhất $n/p = 100/1000003 < 10^{-4}$.
3. Bước nói rằng không có hai số hạng nào triệt tiêu nhau. Nếu hai hoán vị trái dấu cho cùng một đơn thức thì các số hạng của chúng có thể có tổng bằng $0$, và đa thức có thể bằng không dù $G$ có một cặp ghép hoàn hảo.
:::

::: answer chk:fing-isolation

1. Ngưỡng là $\alpha_x = \lambda_0 - \lambda_1$. Số $\lambda_0$ là trọng số nhỏ nhất của một tập không chứa $x$, và $\lambda_1$ là trọng số nhỏ nhất của $S \setminus \{x\}$ với một tập $S$ chứa $x$. Cả hai chỉ dùng các trọng số của các phần tử khác $x$.
2. Ta cần $1 - 50/N \ge 0.9$, tức là $N \ge 500$.
3. Các trọng số của $123, 132, 213, 231, 312, 321$ trở thành $18, 24, 18, 27, 21, 24$. Vậy hai cặp ghép $123$ và $213$ hòa nhau với trọng số nhỏ nhất $18$. Đây là ngưỡng $\alpha = 11$ của ví dụ: với trọng số này, cạnh $u_1 v_1$ nhập nhằng.
:::

::: answer chk:fing-mvv

1. Ở đây $B = \begin{pmatrix} 2 & 4 \\ 4 & 2 \end{pmatrix}$, nên $\det B = 4 - 16 = -12 = -2^2 \cdot 3$ và $W = 2$. Các định thức con là $\det B^{(11)} = 2$, $\det B^{(12)} = 4$, $\det B^{(21)} = 4$ và $\det B^{(22)} = 2$. Bốn số là $2 \cdot 2/4 = 1$, $4 \cdot 4/4 = 4$, $4 \cdot 4/4 = 4$ và $2 \cdot 2/4 = 1$. Hai số lẻ đánh dấu cặp ghép $\{u_1 v_1, u_2 v_2\}$ có trọng số $2$.
2. Ở đây $N = 2m = 10^4$, nên $nN + n \log_2 n = 10^6 + 664.4$. Vậy $\det B$ có nhiều nhất $1000665$ bit.
3. Với một cạnh nằm ngoài $M$, mọi số hạng của $\det B'$ có trọng số $W + 1$ trở lên. Vậy thương là một số nguyên chẵn, có thể là $0$. Chỉ các cạnh của $M$ cho một thương lẻ. Phép kiểm tra “số nguyên” sẽ nhận cả các cạnh nằm ngoài $M$.
:::

::: answer chk:fing-known

1. Các trọng số ngẫu nhiên của dòng 1. Họ xây dựng các trọng số cô lập một cặp ghép hoàn hảo mà gần như không dùng bit ngẫu nhiên nào.
2. Hoặc NEXP không có mạch Boole cỡ đa thức, hoặc vĩnh thức không có mạch số học cỡ đa thức.
:::

## Bài tập

::: solution exr:fing-freivalds-two
Ở đây $AB = \begin{pmatrix} 2 & 3 \\ 4 & 7 \end{pmatrix}$, nên $D = AB - C$ chỉ có một phần tử khác không là $1$ tại chỗ $(2, 2)$. Bốn vectơ cho:

1. $r = (0, 0)$: cả hai vế là $(0, 0)$, chấp nhận.
2. $r = (1, 0)$: $Br = (0, 1)$, $A(Br) = (2, 4)$ và $Cr = (2, 4)$, chấp nhận.
3. $r = (0, 1)$: $Br = (1, 1)$, $A(Br) = (3, 7)$ và $Cr = (3, 6)$, bác bỏ.
4. $r = (1, 1)$: $Br = (1, 2)$, $A(Br) = (5, 11)$ và $Cr = (5, 10)$, bác bỏ.

Phép kiểm tra bác bỏ khi và chỉ khi $r_2 = 1$, nên một nửa số vectơ bác bỏ. Định lý nói rằng nhiều nhất một nửa số vectơ chấp nhận. Ở đây đúng một nửa chấp nhận, nên cận đạt được.
:::

::: solution exr:fing-freivalds-sharp
Cho $D = AB - C$ chỉ có một phần tử khác không là $d$ tại chỗ $(i, j)$. Khi đó $Dr$ có tọa độ $d r_j$ tại chỗ $i$ và $0$ tại mọi chỗ khác. Vậy $Dr = 0$ nếu $r_j = 0$. Nếu $r_j = 1$ thì $(Dr)_i = d \ne 0$. Phép kiểm tra chấp nhận khi và chỉ khi $Dr = 0$, nên nó chấp nhận khi và chỉ khi $r_j = 0$, biến cố có xác suất $\frac{1}{2}$. Bài tập trước là một ví dụ.
:::

::: solution exr:fing-ten-seven
Quy tắc Horner đọc các bit $1, 0, 1, 1, 0$ và cho các giá trị $1$, $1 \cdot 3 + 0 = 3$, $3 \cdot 3 + 1 = 10 \equiv 3$, $3 \cdot 3 + 1 = 10 \equiv 3$ và $3 \cdot 3 + 0 = 9 \equiv 2$. Vậy dấu vân tay là $2$.

Các lũy thừa $3^4, 3^3, 3^2, 3, 1$ là $4, 6, 2, 3, 1$ theo môđun $7$. Xâu $10110$ cho $4 + 2 + 3 = 9 \equiv 2$. Xâu $00100$ cho ngay $2$, và quy tắc Horner khớp với điều này: $0, 0, 1, 3, 9 \equiv 2$. Vậy $00100$ có cùng dấu vân tay. Ở đây $A - B = z^4 + z$, và $3$ là một nghiệm theo môđun $7$, vì $81 + 3 = 84 = 12 \cdot 7$.
:::

::: solution exr:fing-edmonds-c6
Ma trận Edmonds và định thức của nó là
$$ E(G) = \begin{pmatrix} x_{11} & 0 & x_{13} \\ x_{21} & x_{22} & 0 \\
    0 & x_{32} & x_{33} \end{pmatrix} , \qquad
   \det E(G) = x_{11} x_{22} x_{33} + x_{13} x_{21} x_{32} . $$

Hai số hạng đến từ hoán vị đồng nhất và từ hoán vị $\sigma = 312$, một chu trình có độ dài $3$, là một hoán vị chẵn. Khi mọi giá trị là $1$, định thức là $2 \ne 0$. Điều này không mâu thuẫn với @pit:fing-all-ones. Ô Lỗi hay gặp đó nói rằng các dấu có thể triệt tiêu nhau, chứ không nói rằng chúng phải triệt tiêu nhau. Ở đây cả hai cặp ghép hoàn hảo có dấu $+1$.
:::

::: solution exr:fing-fooling-le
Lấy $8$ cặp $(x, x)$ với $x \in \{0, \dots, 7\}$. Mỗi cặp có $\mathrm{LE}(x, x) = 1$. Với $x < x'$, cặp trộn $(x', x)$ có $\mathrm{LE}(x', x) = 0$. Giả sử các lần chạy trên $(x, x)$ và $(x', x')$ kết thúc ở cùng một lá. Theo bước 1 của chứng minh @prop:fing-equality-lower, lần chạy trên $(x', x)$ cũng kết thúc ở đó, và cho đầu ra $1$, là sai. Vậy $8$ cặp kết thúc ở $8$ lá khác nhau với câu trả lời $1$. Lần chạy trên $(1, 0)$ kết thúc ở một lá với câu trả lời $0$. Vậy cây có ít nhất $9$ lá, và độ sâu $h$ của nó thỏa mãn $2^h \ge 9$, nên $h \ge 4$.
:::

::: solution exr:fing-freivalds-k
Đặt $D = AB - C$, với một phần tử $d_{ij} \ne 0$. Như trong chứng minh @thm:fing-freivalds, $(Dr)_i = d_{ij} r_j + c$, trong đó $c$ chỉ phụ thuộc vào các $r_k$ với $k \ne j$. Cố định các tọa độ này. Nếu hai giá trị $r_j \ne r_j'$ đều cho $(Dr)_i = 0$ thì $d_{ij}(r_j - r_j') = 0$. Trong các số nguyên, điều này buộc $d_{ij} = 0$ hoặc $r_j = r_j'$, và cả hai đều sai. Vậy nhiều nhất một trong $k$ giá trị của $r_j$ cho $(Dr)_i = 0$, và biến cố này có xác suất nhiều nhất $\frac{1}{k}$ với mọi cách chọn các tọa độ khác. Phép kiểm tra chỉ chấp nhận nếu $Dr = 0$, nên nó chấp nhận với xác suất nhiều nhất $\frac{1}{k}$.
:::

::: solution exr:fing-multisets
Đặt $P(z) = \prod_i (z - a_i)$ và $Q(z) = \prod_i (z - b_i)$ trong $\mathbb{F}_p[z]$. Nếu hai danh sách giống nhau không kể thứ tự thì $P = Q$, nên các giá trị khớp nhau với mọi $r$, và phép kiểm tra không bao giờ sai.

Bây giờ cho hai danh sách khác nhau, ngay cả khi không kể thứ tự. Vì $1 \le a_i, b_i \le U < p$, các số khác nhau của hai danh sách vẫn khác nhau theo môđun $p$. Đa thức monic $P$ có các nghiệm $a_i$, mỗi nghiệm với số bội của nó trong danh sách, và điều tương tự đúng với $Q$. Theo sự phân tích duy nhất ra nhân tử trong $\mathbb{F}_p[z]$, các nhân tử $z - a$ của $P$ và $Q$ cùng với số bội của chúng khác nhau, nên $P \ne Q$. Cả hai là đa thức monic bậc $n$, nên $P - Q$ là một đa thức khác không có bậc nhiều nhất $n - 1$. Nó có nhiều nhất $n - 1$ nghiệm trong $\mathbb{F}_p$, nên phép kiểm tra sai với xác suất nhiều nhất $(n - 1)/p$.
:::

::: solution exr:fing-double-exponent

1. Đặt $g_1 = x$ và $g_i = g_{i-1} \cdot g_{i-1}$ với $2 \le i \le s$. Khi đó $g_i = x^{2^{i-1}}$, nên mạch cỡ $s$ tính $x^{2^{s-1}}$, có bậc đúng bằng $2^{s-1}$.
2. Đặt $g_1 = 1$, $g_2 = g_1 + g_1 = 2$ và $g_i = g_{i-1} \cdot g_{i-1}$ với $3 \le i \le s$. Bằng quy nạp ta có $g_i = 2^{2^{i-2}}$, vì $g_2 = 2^{2^0}$ và phép bình phương nhân đôi số mũ. Vậy $g_s = 2^{2^{s-2}}$, và số này có $2^{s-2} + 1$ bit.
3. Với $s = 6$, các cổng là $1, 2, 4, 16, 256, 65536$. Theo môđun $7$, ta bình phương giá trị trước đó ở mỗi bước: $1$, $2$, $4$, $16 \equiv 2$, $2^2 = 4$, $4^2 = 16 \equiv 2$. Vậy giá trị là $2^{16} \equiv 2 \pmod 7$. Một phép kiểm tra với $q = 7$ làm việc với các số nhỏ này, không bao giờ với $65536$.
:::

::: solution exr:fing-singletons

1. Trọng số nhỏ nhất chỉ đạt được ở một phần tử khi có một phần tử $i$ có một trọng số $k$ nào đó và $m - 1$ phần tử còn lại có trọng số lớn hơn $k$. Với $i$ và $k$ cố định, điều này có xác suất $\frac{1}{N} \bigl(\frac{N - k}{N}\bigr)^{m-1}$. $m$ cách chọn $i$ và các giá trị của $k$ cho các biến cố rời nhau, nên xác suất là $\frac{m}{N^m} \sum_{k=1}^{N} (N - k)^{m-1} = \frac{m}{N^m} \sum_{k=1}^{N-1} k^{m-1}$.
2. Đặt $f(x) = x^{m-1}$, một hàm lồi trên $[0, \infty)$ khi $m \ge 2$. Một hàm lồi nằm dưới mỗi dây cung, nên $\int_{k}^{k+1} f \le \frac{1}{2}(f(k) + f(k + 1))$. Cộng các bất đẳng thức này với $k = 0, \dots, N - 1$, trong đó $f(0) = 0$, ta được $\frac{N^m}{m} \le \sum_{k=1}^{N-1} k^{m-1} + \frac{1}{2} N^{m-1}$. Nhân với $m/N^m$: xác suất ít nhất là $1 - \frac{m}{2N}$. Một hàm lồi cũng nằm trên mỗi tiếp tuyến, nên giá trị tại trung điểm nhiều nhất bằng giá trị trung bình: $f(k) \le \int_{k - 1/2}^{k + 1/2} f$. Cộng các bất đẳng thức này với $k = 1, \dots, N - 1$, ta được $\sum_{k=1}^{N-1} k^{m-1} \le \int_{1/2}^{N - 1/2} f \le \frac{1}{m}(N - \frac{1}{2})^m$. Vậy xác suất nhiều nhất là $\bigl(1 - \frac{1}{2N}\bigr)^m$.
3. Theo phần 2, xác suất hòa nhiều nhất là $\frac{m}{2N}$, và ít nhất là $1 - (1 - y)^m$ với $y = \frac{1}{2N}$. Đặt $g(y) = (1 - y)^m$. Đạo hàm cấp ba của nó là $-m(m - 1)(m - 2)(1 - y)^{m-3} \le 0$ trên $[0, 1]$, nên công thức Taylor cho $g(y) \le 1 - my + \frac{m(m - 1)}{2} y^2$. Vậy trường hợp hòa có xác suất ít nhất
$$ \frac{m}{2N} - \frac{m(m - 1)}{8N^2}
    = \frac{m}{2N} \Bigl(1 - \frac{m - 1}{4N}\Bigr)
    \ge \frac{m}{2N} \cdot \frac{3}{4} = \frac{3m}{8N} , $$
vì $N \ge m - 1$. Bổ đề cô lập cho cận trên $\frac{m}{N}$ của xác suất hòa, gấp đôi cận trên đúng $\frac{m}{2N}$. Với $m = 10$, các giá trị chính xác là $0.425695$ với $N = 10$, $0.231294$ với $N = 20$ và $0.004993$ với $N = 1000$, nằm trong các khoảng $[0.375, 0.5]$, $[0.1875, 0.25]$ và $[0.00375, 0.005]$. Phép thử `TestSingletonTie` của gói Go kiểm tra chúng, và kiểm tra cả hai cận với mọi $2 \le m < 16$ và $m \le N < 120$.
:::

::: solution exr:fing-mvv-exercise
Các cặp ghép $123, 132, 213, 231, 312, 321$ có các trọng số $3, 6, 6, 6, 9, 6$. Vậy $M = \{u_1 v_1, u_2 v_2, u_3 v_3\}$ là cặp ghép duy nhất có trọng số nhỏ nhất, với $W = 3$. Ma trận là $B = \begin{pmatrix} 2 & 4 & 8 \\ 8 & 2 & 4 \\ 4 & 8 & 2 \end{pmatrix}$, và
$$ \det B = 2^3 - 2^6 - 2^6 + 2^6 + 2^9 - 2^6 = 392 = 2^3 \cdot 49 . $$
Các định thức con $\det B^{(ij)}$, theo từng hàng, là
$$ \begin{matrix} -28 & 0 & 56 \\ -56 & -28 & 0 \\
    0 & -56 & -28 \end{matrix} $$
Chẳng hạn $\det B^{(11)} = 2 \cdot 2 - 4 \cdot 8 = -28$. Trên đường chéo, $28 \cdot 2^1 / 2^3 = 7$ là số lẻ. Các ô $(1, 3)$, $(2, 1)$ và $(3, 2)$ cho $56 \cdot 2^3 / 2^3 = 56$, là số chẵn. Ba ô còn lại cho $0$. Vậy dòng 5 trả về $M' = M$, cặp ghép có trọng số nhỏ nhất.
:::

::: solution exr:fing-compute
Hàm `UniqueMinK33Brute` của gói Go trong examples/D15/fingerprint xét cả $N^9$ vectơ. Hàm `UniqueMinK33` đi theo đường tắt. Nó chạy qua $N^6$ bộ trọng số của hai hàng $u_1$ và $u_2$. Nếu $u_3$ lấy $v_j$ thì hai cặp ghép có các trọng số $P_j + c_j$ và $Q_j + c_j$, trong đó $c_j$ là trọng số của $u_3 v_j$, còn $P_j$, $Q_j$ đến từ hai hàng đầu. Cặp ghép có trọng số nhỏ nhất là duy nhất khi và chỉ khi $\min(P_j, Q_j) + c_j$ nhỏ nhất chỉ với một $j$, và $P_j \ne Q_j$ với $j$ này. Số các bộ ba tốt $(c_1, c_2, c_3)$ chỉ phụ thuộc vào các hiệu của ba giá trị nhỏ nhất và vào ba phép so sánh $P_j \ne Q_j$, nên một bảng lưu nó. Phép thử `TestComputeExercise` đối chiếu hai hàm với nhau với $N = 2, 3, 4$, và kiểm tra cách đếm trực tiếp với $N = 9$.

| $N$ | số vectơ có giá trị nhỏ nhất duy nhất | tỷ lệ | cận $1 - 9/N$ |
| --- | --- | --- | --- |
| $9$ | $327958452$ trong $9^9 = 387420489$ | $0.846518$ | $0$ |
| $18$ | $182708082828$ trong $18^9 = 198359290368$ | $0.921097$ | $\frac{1}{2}$ |
| $36$ | $97493075131752$ trong $36^9 = 101559956668416$ | $0.959956$ | $\frac{3}{4}$ |

Xác suất thất bại vào khoảng $0.15$, $0.079$ và $0.040$. Nó giảm một nửa khi $N$ tăng gấp đôi, như cận $m/N$, nhưng nó nhỏ hơn cận này khoảng sáu lần. Với $K_{3,3}$, chỉ $6$ trong $2^9$ tập con các cạnh thuộc họ, và hai cặp ghép chỉ hòa nhau với các trọng số đặc biệt.
:::

::: solution exr:fing-three-matrices
Chọn $r$ đều trong $\{0, 1\}^n$. Tính $u = Cr$, $v = Bu$, $x = Av$ và $y = Dr$, rồi chấp nhận nếu $x = y$. Đó là $4$ tích của một ma trận với một vectơ, nên phép kiểm tra mất $O(n^2)$ bước. Vì $A(B(Cr)) = (ABC)r$, phép kiểm tra luôn chấp nhận nếu $ABC = D$. Cho $ABC \ne D$. Biến cố $A(B(Cr)) = Dr$ là biến cố $(AB)(Cr) = Dr$. Áp dụng @thm:fing-freivalds cho các ma trận $AB$, $C$ và $D$: vì $(AB)C \ne D$, biến cố này có xác suất nhiều nhất $\frac{1}{2}$. Định lý chặn một xác suất, nên việc phép kiểm tra không bao giờ lập ma trận $AB$ không quan trọng.
:::

::: solution exr:fing-tutte-mvv
Viết $B_{ij} = 2^{w(ij)}$ và $B_{ji} = -2^{w(ij)}$ cho một cạnh $ij$ với $i < j$, và $B_{ij} = 0$ ở các chỗ khác. Vậy $B$ phản đối xứng, $B_{ji} = -B_{ij}$.

1. Số hạng của $\sigma$ trong @eq:det-formula là $\operatorname{sgn}(\sigma) \prod_i B_{i\sigma(i)}$. Nó chỉ khác không nếu $i \sigma(i)$ là một cạnh với mọi $i$. Vậy $\sigma$ không có điểm bất động, và mỗi chu trình $(c_1 \, c_2 \, \cdots \, c_\ell)$ đi theo các cạnh $c_1 c_2, \dots, c_\ell c_1$. Một chu trình $(i \, j)$ có độ dài $2$ cho thừa số $B_{ij} B_{ji} = -2^{2w(ij)}$.
2. Cho $\sigma$ có số hạng khác không và có một chu trình có độ dài lẻ. Gọi $v$ là đỉnh nhỏ nhất nằm trên một chu trình lẻ, gọi $C$ là chu trình của nó, có độ dài $\ell \ge 3$, và gọi $\sigma'$ là $\sigma$ với $C$ bị đảo chiều. Khi đó $\sigma' \ne \sigma$, và $\sigma'$ có cùng các độ dài chu trình, nên có cùng dấu. Các chu trình lẻ của nó phủ cùng các đỉnh, nên cùng $v$ và chu trình đã đảo chiều được chọn cho $\sigma'$, và đảo chiều lần nữa cho $\sigma$. Vậy ánh xạ này là một phép đối hợp không có điểm bất động. Các thừa số của $C$ trong $\sigma'$ là $B_{\sigma(i) i} = -B_{i \sigma(i)}$ với $i \in C$, nên tích được nhân với $(-1)^\ell = -1$. Do đó các số hạng của $\sigma$ và $\sigma'$ triệt tiêu nhau, và mọi số hạng có một chu trình lẻ có tổng bằng $0$.
3. Cho mọi chu trình của $\sigma$ có độ dài chẵn. Tách mỗi chu trình $(c_1 \, c_2 \, \cdots \, c_{2k})$ thành các cạnh $c_1 c_2, c_3 c_4, \dots$ và các cạnh $c_2 c_3, \dots, c_{2k} c_1$. Với $k = 1$, cả hai phần là cạnh $c_1 c_2$. Các phần thứ nhất của mọi chu trình tạo thành một cặp ghép hoàn hảo $M_1$, và các phần thứ hai tạo thành một cặp ghép hoàn hảo $M_2$. Mỗi cạnh của $M_1$ và của $M_2$ cho một thừa số $\pm 2^{w(e)}$, nên số hạng là $\pm 2^{w(M_1) + w(M_2)}$.
4. Luôn có $w(M_1) + w(M_2) \ge 2W$. Dấu bằng chỉ xảy ra nếu $w(M_1) = w(M_2) = W$, tức là $M_1 = M_2 = M$. Một chu trình có độ dài $4$ trở lên đưa hai cạnh khác nhau $c_1 c_2$ và $c_2 c_3$ vào $M_1$ và $M_2$. Vậy $M_1 = M_2 = M$ có nghĩa là $\sigma$ là tích $\sigma_M$ của $n/2$ phép chuyển vị ứng với các cạnh của $M$. Số hạng của nó là $(-1)^{n/2} \prod_{ij \in M} \bigl(-2^{2w(ij)}\bigr) = 2^{2W}$. Mọi số hạng còn lại khác là $\pm 2^e$ với $e \ge 2W + 1$.

Vậy $\det B = 2^{2W}(1 + 2k)$ với một số nguyên $k$, và $2^{2W}$ là lũy thừa lớn nhất của $2$ là ước của $\det B$.
:::

::: solution exr:fing-less-equal
Viết $x = x_1 \cdots x_n$ và $y = y_1 \cdots y_n$ với bit cao nhất đứng đầu. Gọi $\ell$ là độ dài của tiền tố chung dài nhất. Nếu $\ell = n$ thì $x = y$. Nếu không, $x_{\ell+1} \ne y_{\ell+1}$, và $x \le y$ khi và chỉ khi $x_{\ell+1} = 0$.

Cả hai người chơi biết một số nguyên tố $p$ với $n^3 < p \le 2n^3$. Nó tồn tại theo định đề Bertrand, mà ta dùng không chứng minh (nó được chứng minh trong T1, Chương 10). Họ giữ các số $lo \le \ell \le hi$, bắt đầu với $lo = 0$ và $hi = n$. Trong mỗi vòng, đặt $k = \lceil (lo + hi)/2 \rceil$. Alice chọn một $r$ mới trong $\mathbb{F}_p$, và gửi $r$ cùng dấu vân tay của $x_1 \cdots x_k$ tại $r$. Bob trả lời $1$ nếu tiền tố $y_1 \cdots y_k$ của anh có cùng dấu vân tay. Khi nhận $1$, họ đặt $lo = k$; khi nhận $0$, họ đặt $hi = k - 1$. Khi $lo = hi$, họ biết $\ell$. Nếu $\ell < n$, Alice gửi $x_{\ell+1}$, và cả hai biết câu trả lời.

Có $n + 1$ giá trị có thể có của $\ell$, và mỗi vòng chia đôi khoảng, nên có $R = \lceil \log_2(n + 1) \rceil$ vòng. Một câu trả lời $0$ luôn đúng. Một câu trả lời $1$ cho hai tiền tố khác nhau có xác suất nhiều nhất $(k - 1)/p < (n - 1)/n^3$ theo @prop:fing-poly-fingerprint, khi biết các vòng trước. Theo cận hợp, giao thức sai với xác suất nhiều nhất $R(n - 1)/n^3$. Với $n = 2$, số này là $2/8 = \frac{1}{4}$. Với $n \ge 3$ ta có $R \le n$, nên nó nhiều nhất là $1/n \le \frac{1}{3}$. Mỗi vòng gửi $2\lceil \log_2 p \rceil + 1 = O(\log n)$ bit, nên chi phí là $O(\log^2 n)$.

Với $n = 10^6$ ta được $R = 20$, vì $2^{19} < 10^6 + 1 \le 2^{20}$. Một số nhỏ hơn $p \le 2 \cdot 10^{18} < 2^{61}$ cần nhiều nhất $61$ bit. Vậy mỗi vòng gửi nhiều nhất $123$ bit, và giao thức gửi nhiều nhất $20 \cdot 123 + 1 = 2461$ bit. Xác suất sai của nó nhiều nhất là $20 \cdot 10^6/10^{18} = 2 \cdot 10^{-11}$.
:::

::: solution exr:fing-private-coins

1. Gọi $\alpha$ là các đồng xu của Alice và $\beta$ là các đồng xu của Bob. Cố định một lá $\ell$. Lần chạy kết thúc ở $\ell$ khi và chỉ khi, tại mỗi nút của đường đi từ gốc tới $\ell$, bit được gửi dẫn tới nút tiếp theo của đường đi. Tại một nút của Alice, đây là một điều kiện về $(x, \alpha)$, và tại một nút của Bob, đây là một điều kiện về $(y, \beta)$. Vậy biến cố là $\{\alpha \in A_\ell(x)\} \cap \{\beta \in B_\ell(y)\}$ với các tập $A_\ell(x)$ và $B_\ell(y)$ nào đó. Các đồng xu của hai người chơi độc lập, nên xác suất của nó là $a_\ell(x) \, b_\ell(y)$ với $a_\ell(x) = \mathbb{P}(\alpha \in A_\ell(x))$ và $b_\ell(y) = \mathbb{P}(\beta \in B_\ell(y))$.
2. Một cây nhị phân có độ sâu $c$ có $L \le 2^c$ lá. Cho $x \ne x'$ có cùng một vectơ làm tròn. Khi đó $|a_\ell(x) - a_\ell(x')| \le \frac{1}{6L}$ với mọi lá, vì cả hai số cách cùng một điểm của lưới không quá $\frac{1}{12L}$. Lấy tổng trên các lá $\ell$ với câu trả lời $1$. Trên $(x', x')$, đầu ra là $1$ với xác suất ít nhất $\frac{2}{3}$, nên
$$ \sum_\ell a_\ell(x) b_\ell(x')
    \ge \sum_\ell a_\ell(x') b_\ell(x') - \sum_\ell \frac{b_\ell(x')}{6L}
   \ge \frac{2}{3} - L \cdot \frac{1}{6L} = \frac{1}{2} . $$
3. Vế trái của công thức này là xác suất để lần chạy trên $(x, x')$ cho đầu ra $1$. Nhưng $\mathrm{EQ}(x, x') = 0$, nên xác suất này nhiều nhất là $\frac{1}{3}$. Đây là một mâu thuẫn. Vậy các đầu vào $x$ khác nhau cho các vectơ làm tròn khác nhau. Mỗi tọa độ nhận một trong $6L + 1$ giá trị $0, \frac{1}{6L}, \dots, 1$, nên $2^n \le (6L + 1)^L$. Với $L \le 2^c$ ta được $6L + 1 \le 7 \cdot 2^c \le 2^{c+3}$, nên $2^n \le 2^{(c+3) 2^c}$ và $n \le 2^c (c + 3)$. Bây giờ giả sử $c < \frac{1}{2} \log_2 n$. Khi đó $n \le 2^c(c + 3) < \sqrt{n} \bigl(\frac{1}{2} \log_2 n + 3\bigr)$. Hàm $\sqrt{n} - \frac{1}{2} \log_2 n - 3$ bằng $16 - 4 - 3 = 9$ tại $n = 256$, và nó tăng khi $n \ge 256$. Vậy $\frac{1}{2} \log_2 n + 3 \le \sqrt{n}$, và vế phải nhiều nhất là $n$. Đây là một mâu thuẫn, nên $c \ge \frac{1}{2} \log_2 n$.

Giao thức của @sec:fing-fingerprints chỉ dùng các đồng xu của Alice, và cô gửi điểm $r$ của mình. Nó tốn $2\lceil \log_2 p \rceil + 1 \le 4 \log_2 n + 5$ bit. Vậy với đồng xu riêng, bậc $\log n$ là đúng.
:::

::: solution exr:fing-lovasz-rank

1. Cho định thức con có các hàng $I$ và các cột $J$, với $|I| = |J| = k$. Theo @eq:det-formula, nó là một tổng các tích có dấu $\prod_{i \in I} x_{i \tau(i)}$ trên các song ánh $\tau : I \to J$, trong đó $x_{ij} = 0$ nếu không có cạnh. Nếu định thức con không phải là đa thức không thì có một tích khác không, và các cạnh $u_i v_{\tau(i)}$ của nó tạo thành một cặp ghép cỡ $k$.
2. Cho $M$ là một cặp ghép cỡ $\nu = \nu(G)$, với các đỉnh $I$ ở bên trái và $J$ ở bên phải. Ma trận con với các hàng $I$ và các cột $J$ là ma trận Edmonds của đồ thị hai phía $G'$ mà $G$ cảm sinh trên $I \cup J$. Đồ thị $G'$ có cặp ghép hoàn hảo $M$, nên theo @prop:fing-edmonds, định thức con này không phải là đa thức không. Hạng của một ma trận trên một trường là số $k$ lớn nhất sao cho có một định thức con $k \times k$ khác không. Điều này suy ra từ @thm:row-rank-column-rank và @thm:det-invertible. Nếu hạng là $k$, lấy $k$ hàng độc lập. Chúng tạo thành một ma trận có hạng $k$, ma trận này có $k$ cột độc lập, và các cột này cho một ma trận con khả nghịch $k \times k$. Ngược lại, các hàng của một định thức con $k \times k$ khác không thì độc lập. Theo phần 1 và phần 2, hạng của $E(G)$ là $\nu$.
3. Mọi định thức con có cỡ lớn hơn $\nu$ là đa thức không theo phần 1, nên nó là $0$ tại mọi giá trị, và hạng của ma trận các giá trị nhiều nhất là $\nu$. Định thức con của phần 2 có bậc $\nu$, và các hệ số của nó là $\pm 1$, nên nó khác không trên $\mathbb{F}_p$. Theo @thm:gmx-schwartz-zippel, nó là $0$ tại các giá trị ngẫu nhiên với xác suất nhiều nhất $\nu/p$. Nếu không, hạng là $\nu$.
4. Tính hạng của ma trận các giá trị bằng phép khử Gauss theo môđun $p$. Các phần tử trụ cho các hàng $I$ và các cột $J$ của một ma trận con khả nghịch $\nu \times \nu$. Định thức con của nó khác không tại các giá trị này, nên nó không phải là đa thức không, và theo phần 1, đồ thị mà $G$ cảm sinh trên $I \cup J$ có một cặp ghép hoàn hảo. Tìm nó bằng phép tìm kiếm của @sec:fing-matching-test: xóa từng cạnh một, và giữ một phép xóa nếu phép kiểm tra ngẫu nhiên vẫn tìm được một định thức khác không. Một giá trị khác không luôn đúng, nên đồ thị giữ được một cặp ghép hoàn hảo. Nếu đồ thị còn lại có nhiều hơn $\nu$ cạnh thì một phép kiểm tra đã sai, và ta bắt đầu lại. Mỗi lần chạy dùng nhiều nhất $\nu^2 + 1$ định thức. Theo phần 3, hạng đúng với xác suất ít nhất $1 - \nu/p$, và khi đó kết quả là một cặp ghép cỡ $\nu(G)$, tức là một cặp ghép lớn nhất.

Phép thử `TestRankIsMatchingNumber` của gói Go so sánh hạng theo môđun $p = 1000003$ với cỡ của cặp ghép lớn nhất trên $1000$ đồ thị hai phía ngẫu nhiên. Mỗi đồ thị có từ $2$ đến $7$ đỉnh ở mỗi phía và có mỗi cạnh với xác suất $0.3$, và hạt giống là PCG $(2026, 7)$. Hai số khớp nhau trên cả $1000$ đồ thị.
:::

::: solution exr:fing-lean
Lấy một chỗ $i$ với $d_i \ne 0$. Trong `ZMod 2`, điều này có nghĩa là $d_i = 1$. Gọi $e$ là vectơ có $1$ tại chỗ $i$ và $0$ ở các chỗ khác. Khi đó $d \cdot (r + e) = d \cdot r + 1$, nên ánh xạ $r \mapsto r + e$ đưa các vectơ với $d \cdot r = 0$ tới các vectơ với $d \cdot r \ne 0$ và ngược lại. Nó là ánh xạ ngược của chính nó, vì $e + e = 0$. Vậy hai tập có cùng cỡ, và chúng cùng nhau chứa cả $2^n$ vectơ. Do đó mỗi tập có $2^{n-1}$ vectơ. Chứng minh dưới đây theo các bước này.

```lean
import Mathlib

open Finset

theorem card_dot_zero (n : ℕ) (d : Fin n → ZMod 2) (hd : d ≠ 0) :
    (univ.filter (fun r : Fin n → ZMod 2 => d ⬝ᵥ r = 0)).card = 2 ^ (n - 1) := by
  obtain ⟨i, hi⟩ : ∃ i, d i ≠ 0 := Function.ne_iff.mp hd
  have hdi : d i = 1 := by
    have h2 : ∀ a : ZMod 2, a ≠ 0 → a = 1 := by decide
    exact h2 _ hi
  set e : Fin n → ZMod 2 := Pi.single i 1 with he
  have hde : d ⬝ᵥ e = 1 := by
    rw [he, dotProduct_single, hdi, mul_one]
  have key : ∀ r, d ⬝ᵥ (r + e) = d ⬝ᵥ r + 1 := by
    intro r
    rw [dotProduct_add, hde]
  have h01 : ∀ a : ZMod 2, a ≠ 0 → a + 1 = 0 := by decide
  have h10 : ∀ a : ZMod 2, a = 0 → a + 1 ≠ 0 := by decide
  have hee : ∀ r : Fin n → ZMod 2, r + e + e = r := by
    intro r
    ext j
    simp only [Pi.add_apply]
    generalize e j = a
    generalize r j = b
    revert a b
    decide
  have hcard : (univ.filter (fun r : Fin n → ZMod 2 => d ⬝ᵥ r = 0)).card
      = (univ.filter (fun r : Fin n → ZMod 2 => ¬ d ⬝ᵥ r = 0)).card := by
    apply Finset.card_nbij' (fun r => r + e) (fun r => r + e)
    · intro r hr
      simp only [coe_filter, mem_univ, true_and, Set.mem_ofPred_eq] at hr ⊢
      rw [key]
      exact h10 _ hr
    · intro r hr
      simp only [coe_filter, mem_univ, true_and, Set.mem_ofPred_eq] at hr ⊢
      rw [key]
      exact h01 _ hr
    · intro r _
      exact hee r
    · intro r _
      exact hee r
  have htot := Finset.card_filter_add_card_filter_not
    (s := (univ : Finset (Fin n → ZMod 2))) (fun r => d ⬝ᵥ r = 0)
  rw [card_univ, Fintype.card_fun, ZMod.card, Fintype.card_fin] at htot
  have hn : n ≠ 0 := by
    rintro rfl
    exact hd (Subsingleton.elim _ _)
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := Nat.exists_eq_succ_of_ne_zero hn
  rw [Nat.add_sub_cancel]
  rw [pow_succ] at htot
  omega
```

Mã nguồn đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
