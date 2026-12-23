---
title: "Bổ đề của Johnson và Lindenstrauss"
source: content/C5-data-analysis/10-random-projections/04-jll-lemma.md
source_hash: "b16b4034"
translator: agent
reviewed_by: ""
---

Cận @eq:jll-one-vector đúng cho một vectơ cố định. Một tập $n$ điểm có $n(n - 1)/2$ hiệu, và cận hợp giữ được tất cả chúng, vì đuôi giảm theo hàm mũ của $k$.

## Bổ đề

::: theorem thm:jll-lemma (Johnson và Lindenstrauss) {lean="none: the proof rests on the tail bound thm:jll-chi-squared, and Mathlib has no chi-squared law"}
Cho $0 < \varepsilon < 1$ và $n \ge 2$, cho $x_1, \dots, x_n \in \mathbb{R}^d$, và cho $k$ là một số nguyên với
$$ k \ge \frac{4 \ln n}{\varepsilon^2/2 - \varepsilon^3/3} . $$ {#eq:jll-bound}
Cho $f$ là một phép chiếu ngẫu nhiên Gauss có $k$ hàng. Khi đó với xác suất ít nhất $1/n$, ánh xạ $f$ thỏa @eq:jll-keep với mọi $i$ và $j$. Đặc biệt, có một ánh xạ tuyến tính từ $\mathbb{R}^d$ vào $\mathbb{R}^k$ giữ mọi bình phương khoảng cách của $n$ điểm trong phạm vi các thừa số $1 - \varepsilon$ và $1 + \varepsilon$.
:::

::: proof
Lấy một cặp $i < j$. Nếu $x_i = x_j$, cả hai vế của @eq:jll-keep đều bằng 0, và cặp này không thể thất bại. Ngược lại, đặt $v = x_i - x_j \ne 0$. Vì $f$ tuyến tính, $f(x_i) - f(x_j) = f(v)$. Theo @eq:jll-one-vector và @eq:jll-bound, cặp này thất bại với xác suất không quá
$$ 2 e^{-k (\varepsilon^2/2 - \varepsilon^3/3)/2} \le 2 e^{-2 \ln n} = \frac{2}{n^2} . $$
Có $n(n - 1)/2$ cặp. Theo cận hợp (@thm:union-bound), có một cặp thất bại với xác suất không quá
$$ \frac{n(n - 1)}{2} \cdot \frac{2}{n^2} = 1 - \frac{1}{n} . $$
Vậy mọi cặp đều đúng với xác suất ít nhất $1/n$. Xác suất này dương, nên có một giá trị của $G$ cho một ánh xạ có tính chất trên.
:::

Đây là **bổ đề Johnson-Lindenstrauss**. W. Johnson và J. Lindenstrauss chứng minh nó năm 1984 cho phép chiếu lên một không gian con ngẫu nhiên [@johnson1984]. S. Dasgupta và A. Gupta tìm ra hằng số của @eq:jll-bound cho một phép chiếu như vậy [@dasgupta2003], và chứng minh bằng ma trận Gauss ở đây cho cùng hằng số đó. Số chiều $d$ không xuất hiện trong @eq:jll-bound.

## Số hàng

Với các ảnh bitmap, $n = 1797$. Với $\varepsilon = 0.5$ mẫu số của @eq:jll-bound là $\frac18 - \frac1{24} = \frac1{12}$, và vế phải là $48 \ln 1797 = 359.706$, nên 360 hàng là đủ. Với $\varepsilon = 1$ vế phải là 179.853, nên với $k \le 179$ bổ đề không cho gì. Giải @eq:jll-bound theo $\varepsilon$ cho đường cong nét đứt của @fig:jll-distortion, với $\varepsilon = 0.4997$ tại $k = 360$ và $0.4664$ tại $k = 400$.

Số hàng tăng theo $\ln n$ và theo $\varepsilon^{-2}$. Với $n = 10^6$ và $\varepsilon = 0.1$, @eq:jll-bound đòi 11842 hàng. Vậy bổ đề có ích khi $d$ lớn hơn nhiều so với $\varepsilon^{-2} \ln n$, và không có ích cho 64 số đếm của Chương 1.

## Xác suất thành công

Bổ đề hứa xác suất $1/n$, tức là $1/1797$ với các ảnh bitmap. Để nâng nó lên, hãy rút lại và kiểm tra mỗi lần rút bằng mọi khoảng cách sau phép chiếu: $T$ lần rút độc lập cùng thất bại với xác suất không quá $(1 - 1/n)^T \le e^{-T/n}$. Thêm hàng cũng nâng nó lên (@exr:jll-beta). Trong thực tế một lần rút thường thành công, như trong @fig:jll-distortion.

## Không ánh xạ nào làm tốt hơn nhiều

Một ánh xạ được phép nhìn vào các điểm, và không cần tuyến tính, có thể dùng ít hàng hơn không? K. Larsen và J. Nelson đã chứng minh rằng không thể, sai khác một thừa số hằng [@larsen2017].

::: proposition prop:jll-lower-bound (Larsen và Nelson) {lean="none: the proof of Larsen and Nelson is an encoding argument over a large family of point sets, and Mathlib has no lower bounds of this kind for embeddings"}
Có một hằng số $c > 0$ với tính chất sau. Cho $n, d \ge 2$ là các số nguyên, và cho $\min\{n, d\}^{-0.4999} < \varepsilon < 1$. Khi đó có một tập $n$ điểm trong $\mathbb{R}^d$ sao cho mọi ánh xạ $f$ từ tập đó vào $\mathbb{R}^m$ thỏa @eq:jll-keep đều có $m \ge c \, \varepsilon^{-2} \ln n$.
:::

## Các ánh xạ nhanh hơn

Một ánh xạ Gauss tốn $kd$ phép nhân cho mỗi điểm, và các dấu thưa của @prop:jll-signs tốn một phần ba số đó. Phép biến đổi nhanh của N. Ailon và B. Chazelle nhân $x$ với các dấu ngẫu nhiên, rồi với một ma trận Hadamard trong khoảng $d \log_2 d$ phép toán, và sau đó với một ma trận ngẫu nhiên thưa [@ailon2009]. Hai bước đầu trải khối lượng của $x$ ra mọi tọa độ của nó, và sau đó một ma trận thưa là đủ.

::: check chk:jll-lemma
1. Vì sao các cặp có $x_i = x_j$ không được tính trong cận hợp? Chứng minh dùng tính tuyến tính của $f$ ở đâu?
2. Nếu $n$ được bình phương, vế phải của @eq:jll-bound thay đổi thế nào? Nếu $\varepsilon$ đi từ 0.5 xuống 0.25 thì sao?
3. Với những $n$ nào thì bổ đề với $\varepsilon = 0.5$ cho ít hàng hơn $d = 1024$?
:::
