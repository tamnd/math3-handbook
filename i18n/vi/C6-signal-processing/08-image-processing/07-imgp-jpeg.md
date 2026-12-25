---
title: "Nén một bức ảnh"
source: content/C6-signal-processing/08-image-processing/07-imgp-jpeg.md
source_hash: "90b76389"
translator: agent
reviewed_by: ""
---

Một bức ảnh có $4000 \times 3000$ điểm ảnh, mỗi điểm ảnh ba byte, có $36$ triệu byte. Tệp từ một máy ảnh thường nhỏ hơn mười lần. **Mã hóa bằng biến đổi** làm được việc này trong ba bước: viết mỗi khối điểm ảnh trong một cơ sở trực chuẩn thích hợp, làm tròn các hệ số, và lưu các số đã làm tròn bằng một mã. JPEG dùng các khối gồm $8 \times 8$ điểm ảnh.

## Một cơ sở gồm các côsin

::: proposition prop:imgp-dct (Các côsin chéo hóa hiệu bậc hai)
Cho $N \ge 2$, và cho $T$ là ma trận $N \times N$ của ánh xạ
$$ (Tx)[n] = 2x[n] - x[n-1] - x[n+1] , \qquad x[-1] = x[0] , \quad x[N] = x[N-1] . $$ {#eq:imgp-second-difference}
Cho $\alpha_0 = \sqrt{1/N}$ và $\alpha_k = \sqrt{2/N}$ với $k \ge 1$. Với $0 \le k < N$, vectơ
$$ c_k[n] = \alpha_k \cos \Big( \frac{\pi k}{N} \Big( n + \frac12 \Big) \Big) , \qquad 0 \le n < N , $$ {#eq:imgp-cosines}
là một vectơ riêng của $T$ với trị riêng $2 - 2 \cos \frac{\pi k}{N}$. Các vectơ $c_0, \dots, c_{N-1}$ là một cơ sở trực chuẩn của $\mathbb{R}^N$.
:::

::: lean prop:imgp-dct
:::

Quy tắc ở hai đầu lấy đối xứng gương của hàng, và các côsin có phép đối xứng này. Các trị riêng khác nhau từng đôi và $T$ đối xứng, nên các vectơ trực giao với nhau (@exr:imgp-dct).

Ánh xạ từ $x$ đến các số $\langle c_k, x \rangle$ là **biến đổi côsin rời rạc loại II**. [[discrete-cosine-transform|Biến đổi côsin rời rạc]] của C1, Chương 5, là loại I: nó lấy mẫu các côsin tại các điểm $\frac{\pi j}{n}$ kể cả hai đầu, và lấy một nửa các số hạng ở hai đầu.

Cho $C$ là ma trận có các hàng $c_0, \dots, c_7$. Một khối $F$ gồm $8 \times 8$ điểm ảnh có các hệ số $Y = C F C^{\mathsf T}$, và $F = C^{\mathsf T} Y C$. Vậy $F$ là tổng của $64$ khối $c_k c_l^{\mathsf T}$ trong @fig:imgp-cosines với các trọng số $Y[k, l]$.

::: figure fig:imgp-cosines {fig=c6-imgp-cosines width=0.62}
$64$ khối $c_k c_l^{\mathsf T}$, với $k$ từ trên xuống dưới và $l$ từ trái sang phải. Màu trắng là giá trị lớn nhất của một khối và màu đen là số đối của nó.
:::

## Cơ sở nào là tốt nhất?

Ta muốn phần lớn năng lượng của một khối ngẫu nhiên nằm trong ít hệ số.

::: theorem thm:imgp-karhunen-loeve (Cơ sở tốt nhất tính theo trung bình) {lean="none: the best basis on average needs the Ky Fan maximum principle for the eigenvalues of a covariance matrix, which Mathlib does not have"}
Cho $X$ là một vectơ ngẫu nhiên trong $\mathbb{R}^N$ có kỳ vọng $0$ và mômen cấp hai hữu hạn. Cho ma trận hiệp phương sai $\Sigma$ của nó có các trị riêng $\lambda_1 \ge \dots \ge \lambda_N$ với các vectơ riêng trực chuẩn $e_1, \dots, e_N$. Với mọi cơ sở trực chuẩn $g_1, \dots, g_N$ và mọi $k \le N$,
$$ \sum_{i=1}^{k} \mathbb{E} \langle g_i, X \rangle^2 \le \lambda_1 + \dots + \lambda_k , $$ {#eq:imgp-kl}
với dấu bằng cho mọi $k$ nếu $g_i = e_i$ với mọi $i$.
:::

::: proof
Ta có $\mathbb{E} \langle g, X \rangle^2 = g^{\mathsf T} \Sigma g = \sum_j \lambda_j \langle g, e_j \rangle^2$. Vậy vế trái là $\sum_j \lambda_j w_j$ với $w_j = \sum_{i \le k} \langle g_i, e_j \rangle^2$. Theo bất đẳng thức Bessel, $0 \le w_j \le 1$, và $\sum_j w_j = \sum_{i \le k} \lVert g_i \rVert^2 = k$. Do đó
$$ \sum_{j \le k} \lambda_j - \sum_{j} \lambda_j w_j = \sum_{j \le k} \lambda_j (1 - w_j) - \sum_{j > k} \lambda_j w_j \ge \lambda_k \Big( k - \sum_j w_j \Big) = 0 . $$
Với $g_i = e_i$, vế trái của @eq:imgp-kl là $\sum_{i \le k} \lambda_i$.
:::

Các hệ số trong một cơ sở gồm các vectơ riêng là **biến đổi Karhunen-Loève** của $X$. Chúng không tương quan với nhau. Tệp phải lưu cả cơ sở, vì cơ sở này phụ thuộc vào $\Sigma$. Các côsin thì cố định, và với các bức ảnh chúng gần tốt bằng.

Để làm mô hình cho một hàng gồm $8$ điểm ảnh, lấy $\Sigma[j, k] = \rho^{|j-k|}$ với $\rho = 0.95$. Hai trị riêng lớn nhất chứa $95.07$ phần trăm năng lượng, và hai côsin đầu tiên chứa $95.00$ phần trăm. Ta cũng có thể so sánh các cơ sở qua kích thước của tệp. Giả sử một cơ sở có các hệ số với phương sai $v_1, \dots, v_N > 0$, và mọi hệ số được làm tròn đến các bội của cùng một bước nhỏ. Khi đó một hệ số có độ lệch chuẩn gấp đôi cần thêm khoảng một bit. Vậy số bit trung bình phụ thuộc vào tích $v_1 \cdots v_N$. *Độ lợi mã hóa* của cơ sở là
$$ \frac{\frac1N (v_1 + \dots + v_N)}{(v_1 \cdots v_N)^{1/N}} . $$ {#eq:imgp-coding-gain}
Tử số là $\frac1N \operatorname{tr} \Sigma$ với mọi cơ sở. Với các vectơ riêng $e_j$, ta có $v_i = \sum_j \lambda_j \langle g_i, e_j \rangle^2$, một trung bình của các $\lambda_j$ với các trọng số có tổng $1$. Hàm lôgarit lõm, nên $\log v_i \ge \sum_j \langle g_i, e_j \rangle^2 \log \lambda_j$. Lấy tổng theo $i$, ta được $v_1 \cdots v_N \ge \lambda_1 \cdots \lambda_N = \det \Sigma$, với dấu bằng cho các vectơ riêng.

Độ lợi này là một tỉ số của các phương sai, tức là của các công suất, nên tính bằng đêxiben nó là $10 \log_{10}$ của tỉ số. Với $\rho = 0.95$ và $N = 8$, độ lợi tốt nhất là $(1 - \rho^2)^{-7/8} = 7.67$, hay $8.846$ dB. Các côsin có $8.826$ dB, và bản thân các điểm ảnh có $0$ dB.

## Một khối

::: algorithm alg:imgp-jpeg (Một khối của JPEG, đi và về)
Đầu vào: một khối `f` gồm $8 \times 8$ mức xám từ $0$ đến $255$, và một số `scale`. `Table` chứa các bước mà chuẩn JPEG đưa ra làm ví dụ [@wallace1992]. Chúng nằm giữa $10$ và $121$ và lớn hơn ở các tần số cao.

```go file=examples/C6/imaging/jpeg.go region=jpeg
c := Cosines(8)
step := func(k, l int) float64 { return math.Max(1, math.Round(scale*Table[k][l])) }
y := Mul(Mul(c, New(8, 8, func(i, j int) float64 { return f[i][j] - 128 })), T(c))
q = New(8, 8, func(k, l int) float64 { return math.Round(y[k][l] / step(k, l)) })
z := New(8, 8, func(k, l int) float64 { return q[k][l] * step(k, l) })
g = Mul(Mul(T(c), z), c)
g = New(8, 8, func(i, j int) float64 { return math.Max(0, math.Min(255, math.Round(g[i][j]+128))) })
```
:::

Các số đã làm tròn `q` được ghi vào tệp, và các dòng cuối dựng lại khối `g`. Các côsin nhanh có bước lớn, vì mắt nhìn các chi tiết nhỏ kém hơn.

::: example ex:imgp-block (Một đoạn dốc)
Cho mọi hàng của một khối là $100, 108, 116, 124, 132, 140, 148, 156$. Sau khi trừ $128$, hàng này là lẻ đối với điểm giữa của nó, nên chỉ có các côsin lẻ xuất hiện. Mọi hàng bằng nhau, nên chỉ có hàng đầu của $Y$ khác $0$. Hàng đó là
$$ (0, \; -145.77, \; 0, \; -15.24, \; 0, \; -4.55, \; 0, \; -1.15) . $$
Các bước ở hàng đầu của bảng là $16, 11, 10, 16, 24, 40, 51, 61$. Làm tròn các thương ta được $(0, -13, 0, -1, 0, 0, 0, 0)$. Chương trình đọc tệp nhân chúng với các bước và có $-143$ và $-16$. Mỗi hàng của khối dựng lại là
$$ 101, \; 108, \; 117, \; 125, \; 131, \; 139, \; 148, \; 155 , $$
và không điểm ảnh nào sai lệch quá $1$.
:::

@fig:imgp-jpeg áp dụng thuật toán cho mọi khối của một bức ảnh.

::: figure fig:imgp-jpeg {fig=c6-imgp-jpeg width=0.95}
Từ trái sang phải: một bức ảnh có $96 \times 96$ điểm ảnh, và chính bức ảnh đó sau @alg:imgp-jpeg với các tỉ lệ $0.4$, $2$ và $8$.
:::

Trong $9216$ hệ số có $1370$, $745$ và $336$ hệ số khác $0$. Căn của sai số bình phương trung bình là $3.05$, $7.05$ và $13.04$ mức xám. Ở tỉ lệ $8$, các gợn sóng lấp đầy mỗi khối có một cạnh. Các sóng con của @sec:wvlt-image tránh được các khối.

::: check chk:imgp-jpeg
1. Mọi điểm ảnh của một khối có giá trị $140$. $Y$ là gì, và tệp chứa gì với tỉ lệ $1$?
2. Một hệ số có bước $24$. Sau khi làm tròn, sai số của nó lớn nhất có thể là bao nhiêu?
3. Phương sai của hai hệ số là $9$ và $1$. Độ lợi mã hóa là bao nhiêu?
:::
