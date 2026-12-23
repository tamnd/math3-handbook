---
title: "Các mã Hamming"
source: content/D5-coding-theory/03-hamming-golay/02-hgol-hamming.md
source_hash: "9a249d7f"
translator: agent
reviewed_by: ""
---

Ma trận kiểm tra của mã $[7, 4]$ có các cột là mọi vectơ khác không của $\mathbb{F}_2^3$. Ta mở rộng ý tưởng này cho một trường hữu hạn bất kỳ. Một mã có $d \ge 3$ khi không cột nào bằng không và không cột nào là bội của một cột khác (@thm:lcod-columns). Vậy ta có thể lấy một vectơ từ mỗi tập các bội.

## Mỗi đường thẳng một cột

Ta gọi hai vectơ khác không của $\mathbb{F}_q^r$ là tỉ lệ khi vectơ này là bội của vectơ kia. Quan hệ này chia $q^r - 1$ vectơ khác không thành các lớp, mỗi lớp gồm $q - 1$ vectơ. Một lớp là một đường thẳng qua 0 bỏ đi điểm 0. Vậy có $(q^r - 1)/(q - 1)$ lớp.

::: definition def:hgol-hamming (Mã Hamming)
Cho $r \ge 2$, và cho $H$ là một ma trận cỡ $r \times n$ có các cột gồm một vectơ từ mỗi lớp các vectơ khác không tỉ lệ của $\mathbb{F}_q^r$, với $n = (q^r - 1)/(q - 1)$. Mã $\{ x \in \mathbb{F}_q^n : H x^{\mathsf T} = 0 \}$ là **mã Hamming** $\operatorname{Ham}(r, q)$ với độ dư $r$ trên $\mathbb{F}_q$.
:::

::: lean def:hgol-hamming
:::

Định nghĩa còn để lại một lựa chọn: thứ tự của các cột và vectơ được lấy trong mỗi lớp. Một cách chọn khác hoán vị các vị trí và nhân chúng với các vô hướng khác không, nên nó cho một mã tương đương (@def:lcod-equivalent). Với $r = 1$, ma trận sẽ là $[\, a \,]$ với $n = 1$, và mã sẽ là $\{0\}$. Ta loại trường hợp này.

::: theorem thm:hgol-hamming-perfect (Các mã Hamming là hoàn hảo) {lean="none: chứng minh cần số chiều, khoảng cách và phép đếm quả cầu cho ma trận kiểm tra có một cột cho mỗi điểm xạ ảnh; chứng minh dài"}
Cho $r \ge 2$ và $n = (q^r - 1)/(q - 1)$. Mã $\operatorname{Ham}(r, q)$ là một mã $[n, n - r, 3]_q$, và nó hoàn hảo với bán kính 1.
:::

::: proof
*Số chiều.* Các cột của $H$ chứa một bội của mỗi vectơ đơn vị của $\mathbb{F}_q^r$, nên $H$ có hạng $r$, và mã có số chiều $n - r$. Ở đây $n - r \ge 1$, vì $n = 1 + q + \dots + q^{r-1} \ge r + 1$ với $r \ge 2$.

*Khoảng cách.* Không cột nào bằng không và không cột nào là bội của một cột khác, nên $d \ge 3$ theo @thm:lcod-columns. Lấy hai cột $h_1$ và $h_2$. Vectơ $h_1 + h_2$ khác không, và nó không là bội của $h_1$ hay của $h_2$, vì $h_1$ và $h_2$ độc lập. Vậy nó là một bội $a h_j$ của một cột thứ ba. Ba cột $h_1$, $h_2$, $h_j$ phụ thuộc, và $d = 3$.

*Hoàn hảo.* Một quả cầu bán kính 1 có $1 + n(q - 1) = 1 + (q^r - 1) = q^r$ từ. Mã có $q^{n-r}$ từ, và $q^{n-r} \cdot q^r = q^n$. Đây là @eq:hgol-perfect-count với $t = 1$.
:::

| $r$ | $q = 2$ | $q = 3$ | $q = 4$ | $q = 5$ |
| --- | --- | --- | --- | --- |
| 2 | $[3, 1]$ | $[4, 2]$ | $[5, 3]$ | $[6, 4]$ |
| 3 | $[7, 4]$ | $[13, 10]$ | $[21, 18]$ | $[31, 28]$ |
| 4 | $[15, 11]$ | $[40, 36]$ | $[85, 81]$ | $[156, 152]$ |

Mọi mã này đều có $d = 3$. Tốc độ $1 - r/n$ tiến tới 1 khi $r$ tăng, nhưng mã chỉ sửa được một lỗi. Mã $\operatorname{Ham}(2, 2)$ là mã lặp độ dài 3, nên nó cũng là một mã hoàn hảo tầm thường. Mã $\operatorname{Ham}(2, 3)$ là tetracode của @ex:lcod-first, vì nó có ma trận kiểm tra @eq:lcod-tetracode-check.

## Các từ trọng số 3

Với $q = 2$, một từ trọng số 3 là một tập gồm ba cột có tổng bằng 0. Tổng của hai cột bất kỳ là một cột thứ ba. Vậy mỗi cặp vị trí nằm trong đúng một từ trọng số 3. Có $n(n-1)/2$ cặp, và mỗi từ chứa 3 cặp, nên $\operatorname{Ham}(r, 2)$ có $n(n - 1)/6$ từ trọng số 3. Với $n = 7$, số này là 7 (@fig:hgol-lines).

::: figure fig:hgol-lines {fig=d5-hgol-lines width=0.62}
Bảy vectơ khác không của $\mathbb{F}_2^3$ và bảy bộ ba có tổng bằng không, vẽ thành sáu đoạn thẳng và một đường tròn. Mỗi bộ ba cho các vị trí của các chữ số 1 trong một từ trọng số 3 của mã $[7, 4]$.
:::

## Giải mã không cần bảng

Bảng các đại diện lớp kề (@alg:lcod-syndrome-table) có $q^r$ phần tử. Với một mã Hamming, ta không cần lưu bảng này.

::: proposition prop:hgol-hamming-decode (Giải mã một mã Hamming)
Cho $H$ là ma trận kiểm tra của $\operatorname{Ham}(r, q)$ với các cột $h_1, \dots, h_n$. Cho $y \in \mathbb{F}_q^n$ có hội chứng $s = H y^{\mathsf T}$.

1. Nếu $s = 0$ thì $y$ là một từ mã.
2. Nếu $s \ne 0$ thì có đúng một vị trí $j$ và một $a \in \mathbb{F}_q$ với $a \ne 0$ và $s = a h_j$. Từ $y - a e_j$ là từ mã duy nhất có khoảng cách không quá 1 tới $y$.
:::

::: proof
Phần 1 là định nghĩa của mã. Cho $s \ne 0$. Vectơ $s$ nằm trong đúng một lớp, và lớp đó có đúng một cột $h_j$. Vậy $s = a h_j$ với $a \ne 0$, và $a$ duy nhất vì $h_j \ne 0$. Từ $y - a e_j$ có hội chứng $s - a h_j = 0$, nên nó là một từ mã ở khoảng cách 1. Hai từ mã có khoảng cách không quá 1 tới $y$ sẽ có khoảng cách không quá 2 với nhau, trong khi $d = 3$.
:::

::: lean prop:hgol-hamming-decode
:::

Còn phải tìm $j$ từ $s$ mà không cần tìm kiếm. Ta chọn các cột có phần tử khác không cuối cùng bằng 1, và sắp chúng theo số mà chúng biểu diễn trong cơ số $q$, với chữ số thấp nhất ở trên cùng. Với $q = 2$, đây là ma trận của A1. Với $q = 3$ và $r = 2$, các cột là $10$, $01$, $11$ và $21$. Thuật toán dành cho $q$ nguyên tố, khi đó các chữ cái $0, \dots, q - 1$ là các chữ số. Với các trường khác, trước hết hãy đánh số các phần tử.

::: algorithm alg:hgol-hamming (Bộ giải mã của mã Hamming)
Đầu vào: một từ $y \in \mathbb{F}_q^n$, $q$ nguyên tố, với các cột của $H$ được sắp như trên. Đầu ra: từ mã $c$ với $d(y, c) \le 1$.

1. tính $s = H y^{\mathsf T}$, với các thành phần $s_0, \dots, s_{r-1}$ từ trên xuống
2. nếu $s = 0$, trả về $y$
3. gọi $m$ là chỉ số lớn nhất với $s_m \ne 0$, và đặt $a = s_m$
4. đặt $v = \sum_{i < m} (a^{-1} s_i) \, q^i$, với $a^{-1} s_i$ lấy trong $\{0, \dots, q - 1\}$
5. đặt $j = (q^m - 1)/(q - 1) + v + 1$
6. trừ $a$ khỏi $y_j$ và trả về kết quả
:::

Cột $h_j = a^{-1} s$ có phần tử khác không cuối cùng ở chỉ số $m$. Các cột có phần tử khác không cuối cùng ở một chỉ số $i$ nhỏ hơn thì đứng trước, và với mỗi $i$ có $q^i$ cột như vậy. Gộp lại, đó là $1 + q + \dots + q^{m-1} = (q^m - 1)/(q - 1)$ cột. Các phần tử ở trên chỉ số $m$ là các chữ số của $v$, nên có $v$ cột cùng giá trị $m$ đứng trước $h_j$. Điều này chứng minh bước 5. Với $q = 2$, bước này cho $j = 2^m + v$, tức là số mà $s$ biểu diễn trong cơ số hai.

```go file=examples/D5/golay/golay.go region=hamming
m := len(s) - 1
for m >= 0 && s[m] == 0 {
    m--
}
if m < 0 {
    return 0, 0 // the syndrome is zero
}
a = s[m] // the column has a 1 here
b := Inverse(a, p)
j = 1
for i, power := 0, 1; i < m; i, power = i+1, power*p {
    j += power + s[i]*b%p*power
}
return j, a
```

Việc tính hội chứng cần không quá $rn$ phép nhân. Khi đã có hội chứng, đoạn chương trình tìm ra lỗi trong khoảng $r$ bước, và không cần lưu bảng nào.

::: example ex:hgol-ternary-decode (Một lỗi trong một từ tam phân)
Lấy $\operatorname{Ham}(2, 3)$ với các cột $10$, $01$, $11$, $21$ và từ $y = 1111$. Hội chứng là $(1 + 0 + 1 + 2, \ 0 + 1 + 1 + 1) = (1, 0)$. Vậy $m = 0$, $a = 1$, $v = 0$ và $j = 1$. Kết quả là $0111$. Với $r = 3$ và hội chứng $s = 202$, ta có $m = 2$ và $a = 2$, nên $a^{-1} s = 101$ và $v = 1$. Vị trí là $j = 4 + 1 + 1 = 6$, và chữ cái ở đó lớn hơn giá trị đúng 2 đơn vị.
:::

::: pitfall pit:hgol-two-errors (Hai lỗi thành ba lỗi)
Giả sử hai chữ cái của một từ mã $c$ bị đổi. Bộ giải mã trả về một từ mã $c'$ có khoảng cách không quá 1 tới $y$, trong khi $y$ có khoảng cách 2 tới $c$. Vậy $c' \ne c$ và $d(c, c') = 3$. Bộ giải mã không xóa được lỗi nào. Nó còn thêm vào một lỗi.
:::

::: check chk:hgol-hamming
1. Tìm các tham số của $\operatorname{Ham}(2, 7)$ và của $\operatorname{Ham}(5, 2)$, và số từ trong một quả cầu bán kính 1 của mỗi mã.
2. Mã Hamming nhị phân độ dài 15 có bao nhiêu từ trọng số 3?
3. Giải mã $2010$ bằng $\operatorname{Ham}(2, 3)$ với các cột $10$, $01$, $11$, $21$.
:::
