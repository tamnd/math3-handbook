---
title: Bài tập
source: content/A1-linear-algebra/03-matrices/exercises.md
source_hash: "768d66ec"
translator: agent
reviewed_by: ""
---

::: exercise exr:products-small {level=1}
Cho $A = \begin{bmatrix} 1 & 2 \\ 0 & -1 \end{bmatrix}$, $B = \begin{bmatrix} 3 & 1 \\ 2 & 0 \end{bmatrix}$ và $C = \begin{bmatrix} 1 & 0 & 2 \\ -1 & 1 & 0 \end{bmatrix}$.

1. Tính $AB$, $BA$ và $A^2$.
2. Tích nào trong hai tích $AC$ và $CA$ được xác định? Hãy tính nó và cho biết cỡ của nó.
3. Tính $A\mathbf{x}$ với $\mathbf{x} = (2, -1)$ như một tổ hợp của các cột của $A$.
:::

::: exercise exr:inverses-small {level=1}
Tìm nghịch đảo của mỗi ma trận sau, hoặc chứng minh rằng nó không có nghịch đảo. Kiểm tra mỗi nghịch đảo tìm được bằng một phép nhân.

1. $\begin{bmatrix} 3 & 1 \\ 5 & 2 \end{bmatrix}$
2. $\begin{bmatrix} 2 & 4 \\ 1 & 2 \end{bmatrix}$
3. $\begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 3 \end{bmatrix}$
4. $\begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}$
:::

::: exercise exr:lu-three {level=1}
1. Tìm phân tích LU của $A = \begin{bmatrix} 2 & 1 & 1 \\ 4 & 3 & 3 \\ 8 & 7 & 9 \end{bmatrix}$.
2. Dùng các nhân tử để giải $A\mathbf{x} = (4, 10, 24)$ bằng hai hệ tam giác.
3. Chứng minh rằng $\begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}$ không có phân tích LU, và tìm một ma trận hoán vị $P$ sao cho $PA$ có phân tích LU.
:::

::: exercise exr:transpose-practice {level=1}
Cho $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \\ 5 & 6 \end{bmatrix}$ và $B = \begin{bmatrix} 1 & 0 & -1 \\ 2 & 1 & 0 \end{bmatrix}$.

1. Tính $(AB)^{\mathsf T}$ và $B^{\mathsf T}A^{\mathsf T}$, rồi kiểm tra rằng chúng bằng nhau.
2. Tính $A^{\mathsf T}A$, rồi kiểm tra rằng nó đối xứng.
3. Tính tích của hai ma trận đối xứng $\begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$ và $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. Tích đó có đối xứng không?
:::

::: exercise exr:powers {level=1}
1. Tính $A^2$ và $A^3$ với $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$. Hãy đoán $A^n$, rồi chứng minh dự đoán của bạn bằng quy nạp.
2. Tính $D^n$ với $D = \begin{bmatrix} 2 & 0 \\ 0 & -1 \end{bmatrix}$.
3. Tính $R^2$ và $R^4$ với phép quay $R = R_{90}$ của @sec:matrices-as-maps, và cho biết chúng làm gì với mặt phẳng.
4. Tìm một ma trận $N \neq 0$ cỡ $2 \times 2$ với $N^2 = 0$.
:::

::: exercise exr:geometric-maps {level=2}
Tìm ma trận của mỗi ánh xạ sau của mặt phẳng từ ảnh của $\mathbf{e}_1$ và $\mathbf{e}_2$.

1. Phép đối xứng qua trục $y$.
2. Phép quay góc $45^\circ$.
3. Phép chiếu lên đường thẳng $y = x$, đưa mỗi điểm tới điểm gần nó nhất trên đường thẳng đó.
4. Phép đối xứng qua đường thẳng $y = x$, tiếp theo là phép quay góc $90^\circ$. Tính ma trận dưới dạng một tích, và gọi tên ánh xạ nhận được.
5. Cho $P$ là ma trận của câu 3. Chứng minh rằng $P^2 = P$, và giải thích điều này bằng hình vẽ.
:::

::: exercise exr:commuting {level=2}
1. Tìm mọi ma trận $B$ cỡ $2 \times 2$ với $AB = BA$, trong đó $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$.
2. Tìm mọi ma trận $B$ cỡ $2 \times 2$ với $DB = BD$, trong đó $D = \begin{bmatrix} 1 & 0 \\ 0 & 2 \end{bmatrix}$.
3. Chứng minh rằng một ma trận cỡ $2 \times 2$ giao hoán với mọi ma trận cỡ $2 \times 2$ là một bội $cI$ của ma trận đơn vị.
:::

::: exercise exr:block-triangular-inverse {level=2}
1. Cho $A$ và $D$ là các ma trận vuông khả nghịch. Dùng @prop:block-product để kiểm tra @eq:block-triangular-inverse: nhân ma trận khối với nghịch đảo được đề xuất theo cả hai thứ tự.
2. Dùng công thức để tìm nghịch đảo của
$$ M = \begin{bmatrix} 1 & 1 & 1 & 0 \\ 0 & 1 & 2 & 1 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \end{bmatrix} . $$
3. Tìm nghịch đảo của một ma trận tam giác dưới theo khối $\begin{bmatrix} A & 0 \\ C & D \end{bmatrix}$ với $A$ và $D$ khả nghịch.
:::

::: exercise exr:counting-walks {level=2}
Xét đồ thị đường có bốn đỉnh và các cạnh $1$-$2$, $2$-$3$ và $3$-$4$.

1. Viết ma trận kề $A$ của nó, rồi tính $A^2$ và $A^3$.
2. Liệt kê các đường đi độ dài 3 từ đỉnh 1 tới đỉnh 2, rồi so sánh với $A^3$.
3. Chứng minh rằng với mọi đồ thị, $(A^2)_{ii}$ là bậc của đỉnh $i$.
4. Giải thích vì sao với đồ thị đường này, $(A^k)_{ij} = 0$ khi $k + i + j$ lẻ.
:::

::: exercise exr:translation-trick {level=2}
Viết điểm $(x, y)$ của mặt phẳng thành vectơ $(x, y, 1)$ của $\mathbb{R}^3$. Với các số $a$ và $b$, đặt
$$ T(a, b) = \begin{bmatrix} 1 & 0 & a \\ 0 & 1 & b \\ 0 & 0 & 1 \end{bmatrix} . $$

1. Chứng minh rằng $T(a, b)$ đưa $(x, y, 1)$ tới $(x + a, y + b, 1)$, nên nó dời mặt phẳng theo vectơ $(a, b)$.
2. Chứng minh rằng $T(a, b)T(c, d) = T(a + c, b + d)$, và tìm nghịch đảo của $T(a, b)$.
3. Với ma trận $M$ cỡ $2 \times 2$, gọi $\hat M$ là ma trận khối cỡ $3 \times 3$ $\begin{bmatrix} M & \mathbf{0} \\ \mathbf{0}^{\mathsf T} & 1 \end{bmatrix}$. Chứng minh rằng $\hat M$ tác động lên $(x, y)$ như $M$ và giữ thành phần cuối bằng 1.
4. Phép quay góc $90^\circ$ quanh điểm $(1, 0)$ là “dời $(1, 0)$ về gốc tọa độ, quay, rồi dời trở lại”. Viết ma trận của nó thành tích của ba ma trận, tính tích đó, và kiểm tra rằng nó giữ nguyên $(1, 0)$.
:::

::: exercise exr:symmetric-split {level=2}
1. Cho $A$ là một ma trận vuông. Chứng minh rằng $S = \tfrac12 (A + A^{\mathsf T})$ đối xứng, $K = \tfrac12 (A - A^{\mathsf T})$ phản đối xứng, và $A = S + K$.
2. Chứng minh rằng cách tách này là duy nhất: nếu $A = S' + K'$ với $S'$ đối xứng và $K'$ phản đối xứng thì $S' = S$ và $K' = K$.
3. Tách $\begin{bmatrix} 1 & 2 \\ 4 & 3 \end{bmatrix}$ theo cách này.
4. Chứng minh rằng $\mathbf{x}^{\mathsf T}K\mathbf{x} = 0$ với mọi ma trận phản đối xứng $K$ và mọi vectơ $\mathbf{x}$. Suy ra $\mathbf{x}^{\mathsf T}A\mathbf{x} = \mathbf{x}^{\mathsf T}S\mathbf{x}$.
:::

::: exercise exr:one-sided-inverse-proof {level=3 lean=true}
Chứng minh @thm:one-sided-inverse từ @cor:more-unknowns, không dùng dạng bậc thang rút gọn. Cho $A$ và $B$ là các ma trận cỡ $n \times n$ với $AB = I$.

1. Chứng minh rằng $B\mathbf{x} = \mathbf{0}$ chỉ khi $\mathbf{x} = \mathbf{0}$.
2. Cho $\mathbf{y}$ là một vectơ của $\mathbb{R}^n$. Áp dụng @cor:more-unknowns cho ma trận $[\,B \;\, \mathbf{y}\,]$ cỡ $n \times (n + 1)$, và chứng minh rằng $\mathbf{y} = B\mathbf{z}$ với một $\mathbf{z}$ nào đó.
3. Suy ra $BA\mathbf{y} = \mathbf{y}$ với mọi $\mathbf{y}$, nên $BA = I$.
:::

::: exercise exr:nilpotent {level=3}
Ma trận vuông $N$ là lũy linh khi $N^k = 0$ với một $k \geq 1$ nào đó.

1. Chứng minh rằng $(I - N)(I + N + N^2 + \dots + N^{k-1}) = I$ khi $N^k = 0$. Do đó $I - N$ khả nghịch.
2. Tìm $(I - N)^{-1}$ với $N = \begin{bmatrix} 0 & 1 & 2 \\ 0 & 0 & 3 \\ 0 & 0 & 0 \end{bmatrix}$.
3. Chứng minh rằng mọi ma trận tam giác trên cỡ $n \times n$ có đường chéo bằng không đều thỏa mãn $N^n = 0$.
4. Chứng minh rằng một ma trận lũy linh không bao giờ khả nghịch.
:::

::: exercise exr:second-difference-lu {level=3}
Cho $K_n$ là ma trận sai phân cấp hai cỡ $n \times n$ của @sec:lu, với 2 trên đường chéo và $-1$ ở hai bên đường chéo.

1. Chứng minh bằng quy nạp theo $k$ rằng phép khử trên $K_n$ không cần đổi chỗ hàng, phần tử trụ thứ $k$ là $\tfrac{k+1}{k}$, và hệ số nhân ở hàng $k + 1$ là $-\tfrac{k}{k+1}$.
2. Suy ra $L$ và $U$ có mẫu hình như trong @fig:lu-pattern, và tích các phần tử trụ bằng $n + 1$.
3. Kiểm tra rằng nghịch đảo của $K_3$ là $\tfrac14 \begin{bmatrix} 3 & 2 & 1 \\ 2 & 4 & 2 \\ 1 & 2 & 3 \end{bmatrix}$, và nó không có phần tử nào bằng không.
:::

::: exercise exr:triangular-products {level=3}
1. Chứng minh rằng tích của hai ma trận tam giác dưới cỡ $n \times n$ là tam giác dưới, và tích của hai ma trận tam giác dưới đơn vị là tam giác dưới đơn vị.
2. Chứng minh rằng một ma trận tam giác dưới đơn vị thì khả nghịch, và nghịch đảo của nó là tam giác dưới đơn vị.
3. Chứng minh các sự kiện tương tự cho các ma trận tam giác trên có các phần tử trên đường chéo khác không.
4. Chứng minh rằng một ma trận vừa là tam giác dưới đơn vị vừa là tam giác trên thì bằng $I$. Cùng với các câu 1 đến 3, điều này hoàn tất chứng minh tính duy nhất trong @thm:lu.
:::

::: exercise exr:trace-ab {level=3}
Vết $\operatorname{tr} A$ của ma trận vuông $A$ là tổng các phần tử trên đường chéo của nó.

1. Chứng minh rằng $\operatorname{tr}(AB) = \operatorname{tr}(BA)$ với ma trận $A$ cỡ $m \times n$ và ma trận $B$ cỡ $n \times m$, kể cả khi $AB$ và $BA$ có cỡ khác nhau.
2. Chứng minh rằng không có hai ma trận cỡ $n \times n$ nào thỏa mãn $AB - BA = I$.
3. Tìm các ma trận $A$, $B$, $C$ cỡ $2 \times 2$ với $\operatorname{tr}(ABC) \neq \operatorname{tr}(ACB)$. Như vậy vết không cho phép thay đổi thứ tự tùy ý.
:::

::: exercise exr:strassen {level=4 compute=true source=strassen1969}
Năm 1969, Volker Strassen phát hiện rằng có thể nhân hai ma trận cỡ $2 \times 2$ bằng 7 phép nhân thay vì 8 [@strassen1969]. Cho $A$ và $B$ cỡ $2 \times 2$, và đặt
$$ \begin{aligned} M_1 &= (a_{11} + a_{22})(b_{11} + b_{22}), & M_2 &= (a_{21} + a_{22})\,b_{11}, & M_3 &= a_{11}(b_{12} - b_{22}), \\ M_4 &= a_{22}(b_{21} - b_{11}), & M_5 &= (a_{11} + a_{12})\,b_{22}, & M_6 &= (a_{21} - a_{11})(b_{11} + b_{12}), \\ M_7 &= (a_{12} - a_{22})(b_{21} + b_{22}) . \end{aligned} $$

1. Chứng minh rằng $AB = \begin{bmatrix} M_1 + M_4 - M_5 + M_7 & M_3 + M_5 \\ M_2 + M_4 & M_1 - M_2 + M_3 + M_6 \end{bmatrix}$. Kiểm tra rằng chứng minh không hề dùng $xy = yx$, nên các công thức vẫn đúng khi các phần tử là những khối vuông cùng cỡ.
2. Với $n = 2^k$, áp dụng các công thức cho các khối cỡ $n/2$, rồi lại áp dụng bên trong mỗi tích khối. Chứng minh rằng khi đó tích của hai ma trận cỡ $n \times n$ cần $7^k = n^{\log_2 7}$ phép nhân số, trong đó $\log_2 7 \approx 2.807$.
3. Mỗi bước còn thực hiện 18 phép cộng khối. Chứng minh rằng tổng số phép tính không vượt quá một hằng số nhân với $n^{\log_2 7}$.
4. Viết một chương trình dùng các công thức cho các khối lớn và dùng @alg:matrix-product khi cỡ nhỏ hơn $s$. Bằng thực nghiệm, hãy tìm $s$ tốt nhất trên máy tính của bạn, và giá trị $n$ mà từ đó chương trình chạy nhanh hơn @alg:matrix-product. Đo thêm sai số lớn nhất so với tích thông thường khi các phần tử là ngẫu nhiên.
:::

::: exercise exr:band-lu-count {level=4 source=golubvanloan2013}
Ma trận $A$ cỡ $n \times n$ có độ rộng băng $w$ khi $a_{ij} = 0$ với $|i - j| > w$. Giả sử phép khử trên $A$ không cần đổi chỗ hàng.

1. Chứng minh rằng $L$ và $U$ giữ nguyên băng: $l_{ij} = 0$ với $i - j > w$ và $u_{ij} = 0$ với $j - i > w$.
2. Đếm số phép tính của phép khử trong @alg:lu khi nó bỏ qua các phần tử nằm ngoài băng. Chứng minh rằng số phép tính vào khoảng $2nw^2$ khi $w$ nhỏ so với $n$. Với trường hợp ba đường chéo $w = 1$, chứng minh rằng phép phân tích và hai lần giải hệ tam giác tổng cộng tốn khoảng $8n$ phép tính.
3. Bây giờ cho phép đổi chỗ hàng để chọn trụ một phần. Bằng một ví dụ với $w = 1$, chứng minh rằng $U$ có thể có hai đường chéo khác không phía trên đường chéo chính. Giải thích vì sao nó không bao giờ có nhiều hơn $2w$ đường chéo như vậy.

Golub và Van Loan trình bày ma trận băng và các phép đếm này trong [@golubvanloan2013, Section 4.3].
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao $AB$ và $BA$ thường khác nhau, bằng hai ánh xạ của mặt phẳng: một phép quay và một phép trượt. Thực hiện cả hai thứ tự trên hình vẽ một ngôi nhà trên giấy kẻ ô.
- Cùng một người bạn thảo luận vì sao nghịch đảo của một tích đảo ngược thứ tự, $(AB)^{-1} = B^{-1}A^{-1}$. Bạn đi tất rồi mới đi giày; vậy khi cởi thì bạn cởi theo thứ tự nào?
- Hãy dạy cho ai đó ý tưởng rằng một ma trận di chuyển mọi điểm của mặt phẳng. Vẽ một lưới và một hình nhỏ, để người đó chọn một ma trận cỡ $2 \times 2$, rồi cùng nhau vẽ hình sau ánh xạ.
- Một dự án nhỏ: lấy một nhóm bạn và ghi lại ai quen ai dưới dạng một ma trận kề. Tính $A^2$ và $A^3$ bằng một chương trình, rồi tìm hai người có nhiều bạn chung nhất. Trình bày kết quả cho cả nhóm, không ghi tên nếu mọi người muốn vậy.
