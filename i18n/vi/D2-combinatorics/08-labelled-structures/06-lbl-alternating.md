---
title: Hoán vị luân phiên
source: content/D2-combinatorics/08-labelled-structures/06-lbl-alternating.md
source_hash: "b336bdf3"
translator: agent
reviewed_by: ""
---

Các phép dựng cho đến giờ đặt các phần cạnh nhau mà không có quan hệ nào giữa các nhãn của chúng. Một số đối tượng gán nhãn tách ra tại nhãn lớn nhất của chúng, và các phần ở mỗi bên của nó phải có nhãn nhỏ hơn. Các hoán vị luân phiên là trường hợp kinh điển. Chuỗi của chúng là $\sec x + \tan x$, và một tam giác số, bảng boustrophedon, tính chúng chỉ bằng phép cộng.

## Lên và xuống

::: definition def:lbl-alternating (Hoán vị luân phiên)
Một hoán vị $w = w_1 w_2 \cdots w_n$ của $[n]$ theo ký hiệu một dòng là một **hoán vị luân phiên**, hay lên-xuống, nếu
$$ w_1 < w_2 > w_3 < w_4 > \cdots , $$
tức là $w_i < w_{i+1}$ với $i$ lẻ và $w_i > w_{i+1}$ với $i$ chẵn. **Số zigzag Euler** $E_n$ là số hoán vị luân phiên của $[n]$, với $E_0 = E_1 = 1$.
:::

::: lean def:lbl-alternating
:::

Một hoán vị là xuống-lên nếu $w_1 > w_2 < w_3 > \cdots$. Ánh xạ $w_i \mapsto n + 1 - w_i$ biến các hoán vị lên-xuống thành các hoán vị xuống-lên, nên có $E_n$ hoán vị mỗi loại. Với $n \ge 2$, không hoán vị nào thuộc cả hai loại. Các giá trị đầu tiên là
$$ E_0, \dots, E_{10} = 1, \ 1, \ 1, \ 2, \ 5, \ 16, \ 61, \ 272, \ 1385, \ 7936, \ 50521 . $$
@fig:lbl-alternating vẽ 16 hoán vị luân phiên của $[5]$.

::: figure fig:lbl-alternating {fig=d2-lbl-alternating width=1.0}
16 hoán vị luân phiên của $[5]$, mỗi hoán vị được vẽ thành một đường zigzag qua các điểm $(i, w_i)$. Mỗi đường zigzag đi lên, xuống, lên, xuống. Chúng được tô màu theo vị trí của phần tử lớn nhất 5, là 2 hoặc 4.
:::

## Tách tại nhãn lớn nhất

::: lemma lem:lbl-zigzag-recurrence (Hệ thức truy hồi zigzag) {lean="none: needs a bijection on alternating permutations, long"}
Với $n \ge 1$,
$$ 2 E_{n+1} = \sum_{k=0}^{n} \binom{n}{k} E_k \, E_{n-k} . $$ {#eq:lbl-zigzag-recurrence}
:::

::: proof
Đếm các hoán vị của $[n + 1]$ là lên-xuống hoặc xuống-lên. Với $n \ge 1$, hai loại không giao nhau, nên có $2 E_{n+1}$ hoán vị như vậy. Viết một hoán vị như vậy dưới dạng $w = u \, (n + 1) \, v$, trong đó $u$ có $k$ phần tử và $v$ có $n - k$.

Vì $n + 1$ là phần tử lớn nhất, nó là một đỉnh: $u_k < n + 1 > v_1$. Đọc $v$ từ trái sang phải sau lần đi xuống này. Nó phải đi lên, rồi xuống và cứ thế, nên $v$ là lên-xuống như một từ: $v_1 < v_2 > v_3 < \cdots$. Đọc $u$ từ phải sang trái sau lần đi lên $u_k < n + 1$. Nó phải đi lên từ $u_k$ đến $u_{k-1}$, rồi xuống và cứ thế, nên đảo ngược của $u$ là lên-xuống. Ngược lại, nếu $v$ và đảo ngược của $u$ là lên-xuống, thì $w$ luân phiên.

Chọn tập $k$ phần tử của $u$ theo $\binom{n}{k}$ cách. Nhờ gán nhãn lại, có $E_k$ cách chọn $u$ trên tập này và $E_{n-k}$ cách chọn $v$ trên phần còn lại. Lấy tổng theo $k$.
:::

Chứng minh là một phép tách theo nhãn lớn nhất, và nó dựng một [cây nhị phân giảm]{.idx}: $n + 1$ là gốc, và cùng phép tách đó của $u$ và $v$ cho hai cây con. @exr:lbl-andre biến phép tách thành một song ánh với các cây này.

## Chuỗi $\sec x + \tan x$

Ta dùng các chuỗi hình thức của cosin và sin,
$$ \cos x = \sum_{m \ge 0} (-1)^m \frac{x^{2m}}{(2m)!} , \qquad \sin x = \sum_{m \ge 0} (-1)^m \frac{x^{2m+1}}{(2m+1)!} , $$
và các chuỗi $\sec x = 1/\cos x$ và $\tan x = \sin x/\cos x$, tồn tại vì $\cos x$ có số hạng tự do 1. Lấy từng số hạng, $(\sin x)' = \cos x$ và $(\cos x)' = -\sin x$. Vậy $(\cos^2 x + \sin^2 x)' = 0$, và $\cos^2 x + \sin^2 x = 1$, vì một chuỗi có đạo hàm 0 bằng số hạng tự do của nó. Trong N1, các chuỗi này là các hàm cùng tên.

::: theorem thm:lbl-andre (Định lý André) {lean="none: rests on the zigzag recurrence and the series of `sec` and `tan`"}
Các số zigzag Euler có hàm sinh mũ
$$ \sum_{n \ge 0} E_n \frac{x^n}{n!} = \sec x + \tan x . $$ {#eq:lbl-andre}
Vậy $E_{2m}$ bằng $(2m)!$ lần hệ số của $x^{2m}$ trong $\sec x$, và $E_{2m+1}$ bằng $(2m+1)!$ lần hệ số của $x^{2m+1}$ trong $\tan x$.
:::

::: proof
Đặt $Y(x) = \sum_n E_n x^n/n!$. Hệ số của $x^n/n!$ trong $Y'$ là $E_{n+1}$, và trong $Y^2$ nó là $\sum_k \binom{n}{k} E_k E_{n-k}$ theo @thm:lbl-product. Vậy @eq:lbl-zigzag-recurrence nói rằng $2Y'$ và $Y^2$ khớp nhau ở các số hạng với $n \ge 1$. Với $n = 0$, $2E_1 = 2$ và $E_0^2 = 1$. Vậy
$$ 2 Y' = 1 + Y^2 , \qquad Y(0) = 1 . $$
Hệ số của $x^n$ ở vế trái là $2 (n + 1) y_{n+1}$, và ở vế phải nó chỉ phụ thuộc vào $y_0, \dots, y_n$. Vậy phương trình và $y_0 = 1$ xác định mọi hệ số, và chỉ một chuỗi thỏa mãn chúng.

Đặt $Z = \sec x + \tan x = (1 + \sin x)/\cos x$. Theo quy tắc cho một thương và $\cos^2 x + \sin^2 x = 1$,
$$ Z' = \frac{\cos^2 x + (1 + \sin x) \sin x}{\cos^2 x} = \frac{1 + \sin x}{\cos^2 x} , \qquad 1 + Z^2 = \frac{\cos^2 x + (1 + \sin x)^2}{\cos^2 x} = \frac{2 + 2 \sin x}{\cos^2 x} . $$
Vậy $2Z' = 1 + Z^2$, với $Z(0) = 1$, và $Y = Z$. Chuỗi $\sec x$ chỉ có các lũy thừa chẵn, vì $\cos x$ như vậy, và $\tan x$ chỉ có các lũy thừa lẻ. Điều này cho khẳng định cuối.
:::

Các số $E_{2m}$ là các [số sec]{.idx} $1, 1, 5, 61, 1385$, và các số $E_{2m+1}$ là các [số tan]{.idx} $1, 2, 16, 272, 7936$. Trong `examples/D2/labelled`, hàm `ZigzagSeries` chia $1 + \sin x$ cho $\cos x$ trên các số hữu tỉ, và các hệ số của nó nhân $n!$ là các giá trị ở trên.

## Bảng boustrophedon

Chuỗi cần một phép chia. Một tam giác các phép cộng cho cùng các số, và nó tách $E_n$ theo phần tử đầu tiên.

::: proposition prop:lbl-boustrophedon (Bảng boustrophedon) {lean="none: a long bijection"}
Với $0 \le k \le n$, gọi $T(n, k)$ là số hoán vị xuống-lên của $[n + 1]$ có phần tử đầu tiên là $k + 1$. Khi đó $T(0, 0) = 1$, $T(n, 0) = 0$ với $n \ge 1$, và
$$ T(n, k) = T(n, k - 1) + T(n - 1, n - k) \qquad (1 \le k \le n) . $$ {#eq:lbl-boustrophedon}
Hơn nữa $T(n, n) = E_n$ và $\sum_{k} T(n, k) = E_{n+1}$.
:::

::: proof
Với $n \ge 1$, một hoán vị xuống-lên bắt đầu bằng một lần đi xuống, nên nó không thể bắt đầu bằng 1, và $T(n, 0) = 0$.

Cho $1 \le k \le n$, và cho $w$ là xuống-lên với $w_1 = k + 1$. Trước hết cho $w_2 \ne k$. Đổi chỗ các giá trị $k$ và $k + 1$ trong $w$. Không có giá trị nào khác nằm giữa chúng, và chúng không đứng cạnh nhau, nên mọi phép so sánh giữa các phần tử kề nhau giữ nguyên. Kết quả là xuống-lên và bắt đầu bằng $k$. Mỗi $w'$ xuống-lên với $w'_1 = k$ xuất hiện đúng một lần theo cách này, vì $w'_2 < k$ và do đó $w'_2 \ne k + 1$. Điều này cho số hạng $T(n, k - 1)$.

Bây giờ cho $w_2 = k$. Bỏ $w_1$. Phần còn lại là lên-xuống trên $[n + 1] \setminus \{k + 1\}$ và bắt đầu bằng $k$. Giảm mỗi giá trị lớn hơn $k + 1$ đi 1. Điều này cho một hoán vị lên-xuống của $[n]$ bắt đầu bằng $k$. Áp dụng $w_i \mapsto n + 1 - w_i$, và được một hoán vị xuống-lên của $[n]$ bắt đầu bằng $n + 1 - k$. Mỗi bước đều đảo ngược được, nên có $T(n - 1, n - k)$ hoán vị như vậy.

Với các khẳng định cuối, một hoán vị xuống-lên của $[n + 1]$ bắt đầu bằng $n + 1$ là $n + 1$ theo sau bởi một hoán vị lên-xuống của $[n]$, nên $T(n, n) = E_n$. Tổng theo $k$ đếm mọi hoán vị xuống-lên của $[n + 1]$, có $E_{n+1}$ hoán vị.
:::

Trong @eq:lbl-boustrophedon, hàng $n$ được dựng từ trái sang phải, và mỗi bước cộng thêm một phần tử của hàng $n - 1$ đọc từ phải sang trái. Vậy các hàng được đọc như một [boustrophedon]{.idx}, lối viết cổ trong đó các dòng lần lượt chạy sang trái và sang phải, như @fig:lbl-boustrophedon cho thấy.

::: figure fig:lbl-boustrophedon {fig=d2-lbl-boustrophedon width=0.85}
Tam giác boustrophedon với $n \le 6$, với các hàng chẵn viết từ trái sang phải và các hàng lẻ từ phải sang trái. Mỗi hàng sau hàng đầu bắt đầu bằng 0, và mỗi phần tử sau đó là phần tử trước nó trong hàng cộng với phần tử phía trên nó ở cùng phía. Các mũi tên cho thấy thứ tự các phần tử, và phần tử cuối của mỗi hàng, được tô màu, là $E_n$.
:::

::: algorithm alg:lbl-boustrophedon (Bảng boustrophedon)
1. đầu vào: một số $N \ge 1$
2. $T(0, 0) \gets 1$
3. với $n = 1, \dots, N$:
4. | $T(n, 0) \gets 0$
5. | với $k = 1, \dots, n$: $T(n, k) \gets T(n, k - 1) + T(n - 1, n - k)$
6. trả về $E_n = T(n, n)$ với $n = 0, \dots, N$
:::

Thuật toán dùng khoảng $N^2/2$ phép cộng, không có phép nhân và không có phép chia. Trong `examples/D2/labelled`, mỗi hàng là một slice mới, và hàng phía trên được đọc ngược:

```go file=examples/D2/labelled/labelled.go region=boustrophedon
for n := 1; n < size; n++ {
    row := zeros(n + 1) // row[0] = T(n, 0) = 0
    for k := 1; k <= n; k++ {
        row[k].Add(row[k-1], prev[n-k]) // read the row above backwards
    }
    e[n].Set(row[n])
    prev = row
}
```

Bài kiểm thử so sánh kết quả với các hệ số của $\sec x + \tan x$ với $n \le 12$, và với một danh sách mọi hoán vị với $n \le 8$.

::: check chk:lbl-alternating
1. Liệt kê năm hoán vị luân phiên của $[4]$.
2. Dùng @eq:lbl-zigzag-recurrence với $n = 4$ để tính $E_5$ từ $E_0, \dots, E_4$.
3. Viết các hàng 4 và 5 của bảng boustrophedon, và đọc ra $E_4$, $E_5$ và $E_6$.
:::
