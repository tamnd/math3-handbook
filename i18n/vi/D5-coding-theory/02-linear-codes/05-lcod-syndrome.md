---
title: "Hội chứng và lớp kề"
source: content/D5-coding-theory/02-linear-codes/05-lcod-syndrome.md
source_hash: "9a42cbcd"
translator: agent
reviewed_by: ""
---

Một từ mã $c$ được gửi, và $y = c + e$ đến nơi. Bên nhận biết $y$ và muốn tìm $e$. Ma trận kiểm tra loại bỏ từ mã chưa biết, vì $H c^{\mathsf T} = 0$.

## Hội chứng chỉ thấy lỗi

::: definition def:lcod-syndrome (Hội chứng)
Cho $H$ là một ma trận kiểm tra chẵn lẻ của một mã $[n, k]_q$ $C$. **Hội chứng** của một từ $y \in \mathbb{F}_q^n$ là cột $s(y) = H y^{\mathsf T}$ trong $\mathbb{F}_q^{n-k}$.
:::

::: lean def:lcod-syndrome
:::

Trong văn bản, ta viết một hội chứng thành một hàng, đọc từ trên xuống dưới. Với $y = c + e$ và $c \in C$,
$$ s(y) = H c^{\mathsf T} + H e^{\mathsf T} = s(e) . $$ {#eq:lcod-syndrome-error}
Các lỗi giải thích được $y$ là các từ $e = y - c$ với $c \in C$, và đó là các phần tử của [[coset|lớp kề]] $y + C$, vì $-c$ chạy trên $C$ khi $c$ chạy trên $C$ (@def:quo-coset). Tất cả chúng có cùng hội chứng, và không từ nào khác có hội chứng đó: $s(y) = s(y')$ có nghĩa là $H (y - y')^{\mathsf T} = 0$, tức là $y - y' \in C$. Vậy các hội chứng đặt tên cho các lớp kề.

Các lớp kề là một phân hoạch của $\mathbb{F}_q^n$ thành các tập gồm $q^k$ từ (@prop:cos-cosets-partition). Có $q^n/q^k = q^{n-k}$ lớp kề. Chúng là các phần tử của không gian thương $\mathbb{F}_q^n/C$ có số chiều $n - k$ (@thm:quo-dimension), và mỗi cột của $\mathbb{F}_q^{n-k}$ là hội chứng của đúng một lớp kề.

Với mã Hamming, bạn đã gặp điều này trong @exr:quo-hamming: mỗi lớp kề trong 8 lớp kề của nó chứa đúng một từ có trọng số không quá 1.

## Đại diện lớp kề và bảng chuẩn

Giải mã theo từ mã gần nhất chọn một lỗi có trọng số nhỏ nhất trong lớp kề.

::: definition def:lcod-coset-leader (Đại diện lớp kề)
Một **đại diện lớp kề** của một lớp kề của $C$ là một từ có trọng số nhỏ nhất trong lớp kề đó. Khi một lớp kề có nhiều từ có trọng số nhỏ nhất, ta chọn một từ trong đó và giữ cố định cách chọn. Đại diện của chính $C$ là $0$.
:::

::: lean def:lcod-coset-leader
:::

**Bảng chuẩn** của $C$ là bảng có một hàng cho mỗi lớp kề. Hàng đầu tiên liệt kê các từ mã, với $0$ đứng đầu. Mỗi hàng khác bắt đầu bằng đại diện $e$ của lớp kề tương ứng, và có phần tử $e + c$ ở cột của từ mã $c$. Mỗi từ của $\mathbb{F}_q^n$ xuất hiện đúng một lần. Để giải mã $y$, tìm nó trong bảng rồi đi lên từ mã ở đầu cột của nó: $y = e + c$ được giải mã thành $c$.

::: example ex:lcod-array (Bảng chuẩn của một mã [5,2])
Cho $C$ là mã sinh bởi $10110$ và $01011$. Một ma trận kiểm tra $H$ có các hàng $10100$, $11010$ và $01001$. Các từ mã là $00000$, $10110$, $01011$ và $11101$, nên $d = 3$. Có $2^3 = 8$ lớp kề, mỗi lớp gồm 4 từ (@fig:lcod-cosets). Các từ trọng số 1 có hội chứng là năm cột của $H$, và các cột này khác nhau. Vậy chúng là đại diện của năm lớp kề khác nhau. Cùng với $C$, ta được sáu lớp. Đại diện của hai lớp kề cuối, có các hội chứng $101$ và $111$, có trọng số 2. Lớp kề của $11000$ cũng chứa $00101$, và lớp kề của $01100$ chứa $10001$. Ở đây ta đã phải chọn.
:::

::: figure fig:lcod-cosets {fig=d5-lcod-cosets width=1}
Bảng chuẩn của mã $[5, 2, 3]$ trong @ex:lcod-array. Từ nhận được $11011$ (khung đậm) nằm trong lớp kề của $10000$. Mũi tên dẫn lên từ mã $01011$, ở khoảng cách 1.
:::

## Giải mã bằng hội chứng

Cột đầu tiên của bảng là đủ. Trong giải mã bằng hội chứng, ta lập một bảng chứa một đại diện $e(s)$ cho mỗi hội chứng $s$, và giải mã $y$ thành $D(y) = y - e(s(y))$.

::: theorem thm:lcod-syndrome-decoding (Giải mã bằng hội chứng)
Cho $C$ là một mã $[n, k]_q$ với $k < n$, và cho $e(s)$ là đại diện đã chọn của lớp kề có hội chứng $s$.

1. Với mọi $y \in \mathbb{F}_q^n$, từ $D(y)$ là một từ mã gần $y$ nhất.
2. Nếu $c \in C$ được gửi và lỗi là $e$, thì $D(c + e) = c$ khi và chỉ khi $e$ là một trong các đại diện đã chọn.
3. Nếu $C \neq \{0\}$ có khoảng cách tối thiểu $d$ và $2t + 1 \le d$, thì mọi từ có trọng số không quá $t$ là đại diện duy nhất của lớp kề của nó. Vậy $D$ sửa được $t$ lỗi.
:::

::: proof
Với phần 1, đặt $e = e(s(y))$. Các từ $y$ và $e$ có cùng hội chứng, nên $D(y) = y - e$ thuộc $C$. Với mọi từ mã $c$, từ $y - c$ thuộc lớp kề $y + C$, nên $\operatorname{wt}(y - c) \ge \operatorname{wt}(e)$. Vậy $d(y, c) \ge \operatorname{wt}(e) = d(y, D(y))$.

Với phần 2, hội chứng của $c + e$ là $s(e)$ theo @eq:lcod-syndrome-error. Vậy $D(c + e) = c + e - e(s(e))$, và từ này bằng $c$ khi và chỉ khi $e = e(s(e))$, tức là khi $e$ là đại diện đã chọn của lớp kề của nó.

Với phần 3, cho $\operatorname{wt}(e) \le t$, và cho $e' \neq e$ thuộc lớp kề của $e$. Khi đó $e - e'$ là một từ mã khác không, nên $d \le \operatorname{wt}(e - e') \le \operatorname{wt}(e) + \operatorname{wt}(e')$. Vậy $\operatorname{wt}(e') \ge d - t \ge t + 1 > \operatorname{wt}(e)$, và $e$ là từ duy nhất có trọng số nhỏ nhất. Phần 2 kết thúc chứng minh.
:::

::: lean thm:lcod-syndrome-decoding
:::

::: algorithm alg:lcod-syndrome-table (Bảng các đại diện)
Đầu vào: một ma trận kiểm tra chẵn lẻ $H$ của một mã $[n, k]_q$. Đầu ra: một đại diện $e(s)$ cho mỗi hội chứng $s$.

1. đánh dấu cả $q^{n-k}$ hội chứng là trống
2. với $w = 0, 1, 2, \dots$ cho đến khi không còn hội chứng nào trống
3. | với mỗi từ $e$ trọng số $w$
4. | | tính $s = H e^{\mathsf T}$
5. | | nếu $s$ trống, đặt $e(s) \leftarrow e$ và đánh dấu $s$ là đã điền
6. trả về bảng
:::

::: lean alg:lcod-syndrome-table
:::

Các từ được xét theo thứ tự trọng số, nên từ đầu tiên có hội chứng $s$ có trọng số nhỏ nhất trong lớp kề của nó. Trong `examples/D5/linear`, đây là hàm `SyndromeTable`.

::: example ex:lcod-hamming-decode (Mã Hamming với một bảng)
Với @eq:hamming-matrix, bảng có phần tử $0$ cho hội chứng $000$, và với mỗi hội chứng trong bảy hội chứng còn lại, bảng có từ với đúng một chữ số 1 ở vị trí có cột bằng hội chứng đó. Với $y = 0110111$, hội chứng là $101$, cột thứ năm, nên $D(y) = 0110011$ (@fig:lcod-syndrome). Phép thử của gói chương trình xác nhận rằng cả $16 \cdot 7$ cặp gồm một từ mã và một lỗi đơn đều được giải mã đúng về từ mã đó.
:::

::: figure fig:lcod-syndrome {fig=d5-lcod-syndrome width=1}
Giải mã bằng hội chứng của $y = 0110111$ trong mã Hamming. Bảng có 8 hàng, còn mã có 16 từ.
:::

## Chi phí

Bảng có $q^{n-k}$ phần tử, còn phép tìm kiếm trên mã so sánh $q^k$ từ mã. Mã $[63, 57, 3]$ của @ex:lcod-hamming-columns có $2^{57} \approx 1.4 \cdot 10^{17}$ từ mã và một bảng gồm $2^6 = 64$ đại diện.

Ở tốc độ $1/2$, hai số này bằng nhau. Với một mã $[100, 50]$, cả hai đều là $2^{50} \approx 10^{15}$, và không cách nào dùng được trong thực tế.

::: pitfall pit:lcod-leader-error (Đại diện là một phỏng đoán)
Bộ giải mã tìm lỗi nhẹ nhất phù hợp, không phải lỗi thật. Trong @ex:lcod-array, các lỗi $11000$ và $00101$ có cùng hội chứng. Nếu kênh tạo ra lỗi không nằm trong bảng, bộ giải mã trả về một từ mã sai mà không cảnh báo.
:::

::: check chk:lcod-syndrome
1. Giải mã $11110$ và $00111$ bằng bảng trong @fig:lcod-cosets.
2. Có một mã nhị phân $[23, 12, 7]$ (Chương 3). Nó có bao nhiêu lớp kề? Chứng minh rằng mọi đại diện lớp kề có trọng số không quá 3. Dùng $V_2(23, 3) = 2048$.
3. Các hàng của $H$ được thay bằng các hàng của $BH$ với $B$ khả nghịch. Hội chứng thay đổi thế nào? Bộ giải mã có thay đổi không?
:::
