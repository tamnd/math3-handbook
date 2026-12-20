---
title: Miền Euclid
source: content/A4-rings/04-factorization-domains/03-ufd-euclidean.md
source_hash: "4c9abe0e"
translator: agent
reviewed_by: ""
---

F1 đã chứng minh phân tích duy nhất trong $\mathbb{Z}$ từ phép chia có dư: phép chia cho thuật toán Euclid, thuật toán cho đẳng thức Bézout, và đẳng thức Bézout cho bổ đề Euclid. A2 đã chạy cùng chuỗi này trong $F[x]$, với bậc thay cho giá trị tuyệt đối. Mục này đặt tên cho tính chất mà cả hai chứng minh đều dùng.

## Định nghĩa

::: definition def:ufd-euclidean (Miền Euclid)
Một **miền Euclid** là một miền nguyên $R$ cùng với một hàm $\delta : R \setminus \{0\} \to \{0, 1, 2, \dots\}$, gọi là một **hàm Euclid**, có tính chất sau. Với mọi $a$ và $b$ thuộc $R$ với $b \neq 0$, có $q$ và $r$ thuộc $R$ với
$$ a = qb + r , \qquad r = 0 \text{ hoặc } \delta(r) < \delta(b) . $$
:::

::: lean def:ufd-euclidean
:::

Phần tử $q$ là một thương và $r$ là một số dư. Chúng không nhất thiết duy nhất, và các chứng minh dưới đây không bao giờ cần tính duy nhất.

::: example ex:ufd-euclidean (Ba miền Euclid)
1. $\mathbb{Z}$ với $\delta(n) = \lvert n \rvert$, theo @thm:division-algorithm.
2. $F[x]$ trên một trường $F$ với $\delta(f) = \deg f$, theo phép chia có dư (@prop:minp-division).
3. Mọi trường $F$ với $\delta(a) = 0$: chia hết, với $q = ab^{-1}$ và $r = 0$.
:::

Ví dụ mới là vành các số nguyên Gauss, với chuẩn $N(a + bi) = a^2 + b^2$ đóng vai $\delta$. Chuẩn bằng $\lvert z \rvert^2$, bình phương khoảng cách từ $0$ tới $z$ trong mặt phẳng.

::: proposition prop:ufd-gaussian-euclidean (Các số nguyên Gauss tạo thành một miền Euclid)
Với $a$ và $b$ thuộc $\mathbb{Z}[i]$ với $b \neq 0$, có $q$ và $r$ thuộc $\mathbb{Z}[i]$ với $a = qb + r$ và $N(r) \leq \tfrac12 N(b)$. Vậy $\mathbb{Z}[i]$ là một miền Euclid với chuẩn là hàm Euclid.
:::

::: proof
Tính thương $a/b = x + yi$ trong $\mathbb{C}$. Các phần $x$ và $y$ của nó là các số hữu tỉ. Chọn các số nguyên $m$ và $n$ với $\lvert x - m \rvert \leq \tfrac12$ và $\lvert y - n \rvert \leq \tfrac12$, và đặt $q = m + ni$. Khi đó $r = a - qb$ thuộc $\mathbb{Z}[i]$, và
$$ N(r) = \lvert b \rvert^2 \, \Bigl\lvert \frac ab - q \Bigr\rvert^2 \leq N(b) \Bigl( \frac14 + \frac14 \Bigr) = \frac12 N(b) . $$
:::

::: lean prop:ufd-gaussian-euclidean
:::

Nói bằng lời: $q$ là điểm lưới gần $a/b$ nhất, và số dư bằng $b$ nhân với sai số. Sai số nằm trong một hình vuông cạnh 1 quanh $q$, nên độ dài của nó không quá $\sqrt 2 / 2$ (@fig:ufd-division-gaussian).

::: figure fig:ufd-division-gaussian {fig=a4-ufd-division-gaussian width=0.9}
Phép chia $a = 11 + 3i$ cho $b = 1 + 8i$. Trái: thương $a/b \approx 0.54 - 1.31i$ trong mặt phẳng, và điểm lưới gần nhất $q = 1 - i$. Mọi điểm của hình vuông được tô đậm cách $q$ không quá $\sqrt 2/2$. Phải: số dư $r = a - qb = 2 - 4i$ nằm trong đĩa bán kính $\lvert b \rvert / \sqrt 2$, với $N(r) = 20 \leq 65/2$.
:::

## Phép chia trong mã

Gói Go `examples/A4/gaussint` lưu một số nguyên Gauss dưới dạng một cặp tọa độ `int64`. Để tính $a/b$ chính xác, nó nhân với số liên hợp: $a/b = a\bar b / N(b)$, và $a\bar b$ là một số nguyên Gauss $x + yi$. Việc làm tròn $x/N(b)$ và $y/N(b)$ chỉ dùng số học nguyên.

::: algorithm alg:ufd-gaussian-divmod (Phép chia có dư trong Z[i])
1. đặt $n = N(b)$ và $x + yi = a \bar b$
2. gọi $m$ là số nguyên gần $x/n$ nhất, và $k$ là số nguyên gần $y/n$ nhất
3. đặt $q = m + ki$ và $r = a - qb$
4. trả về $q$ và $r$
:::

```go file=examples/A4/gaussint/gaussint.go region=divmod
n := b.Norm()
x := a.Mul(b.Conj())                        // a/b = x/n
q = Int{nearest(x.Re, n), nearest(x.Im, n)} // round each coordinate
r = a.Sub(q.Mul(b))                         // N(r) <= N(b)/2
```

Hàm phụ `nearest(x, n)` trả về $\lfloor (2x + n)/(2n) \rfloor$, số nguyên gần $x/n$ nhất. Các phép thử của gói kiểm tra rằng $a = qb + r$ và $2N(r) \leq N(b)$ với hai mươi nghìn cặp ngẫu nhiên.

## Thuật toán Euclid

Thuật toán Euclid của F1 chạy được trong mọi miền Euclid. Chia $a$ cho $b$, rồi chia $b$ cho số dư, và cứ thế. Các giá trị của $\delta$ trên các số dư tạo thành một dãy số tự nhiên giảm ngặt, nên có một số dư bằng $0$.

::: proposition prop:ufd-euclid-gcd (Thuật toán Euclid trong một miền Euclid)
Cho $R$ là một miền Euclid, và cho $a$ và $b$ là các phần tử của $R$, không đồng thời bằng không. Khi đó số dư khác không cuối cùng $d$ của thuật toán Euclid là một ước chung lớn nhất của $a$ và $b$, và có $s$ và $t$ thuộc $R$ với $sa + tb = d$.
:::

::: proof
Chứng minh của @thm:euclid-algorithm áp dụng nguyên văn. Nếu $a = qb + r$, thì các ước chung của $a$ và $b$ là các ước chung của $b$ và $r$. Vậy mọi cặp của thuật toán có cùng các ước chung, và cặp cuối cùng là $(d, 0)$, có các ước chung là các ước của $d$. Vậy $d$ là một ước chung, và mọi ước chung đều chia hết $d$. Với $s$ và $t$, mỗi số dư bằng $a$ nhân một phần tử cộng $b$ nhân một phần tử, bằng quy nạp dọc theo thuật toán, như trong @thm:bezout.
:::

::: lean prop:ufd-euclid-gcd
:::

::: example ex:ufd-euclid-gaussian (Một ước chung lớn nhất trong Z[i])
Ta tìm $\gcd(11 + 3i, 1 + 8i)$. Các chuẩn là 130 và 65.
$$ \begin{aligned} 11 + 3i &= (1 - i)(1 + 8i) + (2 - 4i), & N(2 - 4i) &= 20, \\ 1 + 8i &= (-1 + i)(2 - 4i) + (-1 + 2i), & N(-1 + 2i) &= 5, \\ 2 - 4i &= (-2)(-1 + 2i) + 0 . \end{aligned} $$
Số dư khác không cuối cùng là $-1 + 2i$, và phần tử liên kết của nó trong góc phần tư thứ nhất là $-i(-1 + 2i) = 2 + i$. Thế ngược lại cho
$$ (1 - i)(11 + 3i) + (1 + 2i)(1 + 8i) = -1 + 2i . $$
Vậy $\gcd(11 + 3i, 1 + 8i) = 2 + i$, và nhân với $-i$ cho đẳng thức Bézout cho $2 + i$. @fig:ufd-euclid-gaussian cho thấy các bước.
:::

::: figure fig:ufd-euclid-gaussian {fig=a4-ufd-euclid-gaussian width=0.9}
Thuật toán Euclid cho $11 + 3i$ và $1 + 8i$ trong mặt phẳng. Các điểm là các số dư $11 + 3i$, $1 + 8i$, $2 - 4i$ và $-1 + 2i$, mỗi điểm được nối với điểm tiếp theo. Các đường tròn đi qua chúng có bán kính $\sqrt{130}$, $\sqrt{65}$, $\sqrt{20}$ và $\sqrt 5$, nên chuẩn giảm ở mỗi bước.
:::

::: algorithm alg:ufd-gaussian-gcd (Thuật toán Euclid mở rộng trong Z[i])
1. đặt $(r_0, s_0, t_0) = (a, 1, 0)$ và $(r_1, s_1, t_1) = (b, 0, 1)$
2. trong khi $r_1 \neq 0$
3. | chia $r_0$ cho $r_1$ bằng @alg:ufd-gaussian-divmod, được $q$ và $r$
4. | thay $(r_0, r_1)$ bằng $(r_1, r)$, $(s_0, s_1)$ bằng $(s_1, s_0 - qs_1)$ và $(t_0, t_1)$ bằng $(t_1, t_0 - qt_1)$
5. nhân $r_0$, $s_0$ và $t_0$ với phần tử khả nghịch đưa $r_0$ vào góc phần tư thứ nhất
6. trả về $d = r_0$, $s = s_0$ và $t = t_0$
:::

```go file=examples/A4/gaussint/gaussint.go region=extgcd
r0, s0, t0 := a, One, Int{}
r1, s1, t1 := b, Int{}, One
for !r1.IsZero() {
    q, r := DivMod(r0, r1) // N(r) < N(r1), so the loop ends
    r0, r1 = r1, r
    s0, s1 = s1, s0.Sub(q.Mul(s1))
    t0, t1 = t1, t0.Sub(q.Mul(t1))
}
```

Ở mỗi lượt $r_0 = s_0 a + t_0 b$ và $r_1 = s_1 a + t_1 b$, nên ở cuối $sa + tb = d$. Theo @prop:ufd-gaussian-euclidean, chuẩn của số dư không quá một nửa chuẩn của số chia. Vậy vòng lặp chạy nhiều nhất khoảng $\log_2 N(b) + 1$ lần, giống như thuật toán Euclid của F1 chạy nhiều nhất khoảng $2\log_2 b$ lần (@prop:div-euclid-halving).

::: check chk:ufd-euclidean
1. Chia $7 + 5i$ cho $2 + 3i$ có dư, và kiểm tra rằng số dư có chuẩn không quá $13/2$.
2. Tìm $\gcd(5, 3 + i)$ trong $\mathbb{Z}[i]$.
3. Số dư của một phép chia trong $\mathbb{Z}[i]$ có duy nhất không? Hãy thử $a = 1$ và $b = 2$.
4. Chứng minh rằng trong một miền Euclid, các phần tử $b \neq 0$ có giá trị $\delta$ nhỏ nhất là các phần tử khả nghịch.
:::
