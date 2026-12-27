---
title: "Phương pháp Euler như một công cụ tăng tốc"
source: content/N23-special-functions-asymptotics-approximation/03-summability/06-smby-euler.md
source_hash: "f8cf96b9"
translator: agent
reviewed_by: ""
---

## Trung bình với trọng số nhị thức

::: definition def:smby-euler (Các trung bình Euler) {lean="none: Mathlib không có phép lấy tổng Euler"}
Cho $q > 0$ là một số thực. Các trung bình $(E, q)$ của chuỗi $\sum a_n$ có các tổng riêng $s_n$ là
$$ t_n = \frac{1}{(1 + q)^n} \sum_{k=0}^{n} \binom nk q^{n-k} s_k . $$ {#eq:smby-euler-means}
Nếu $t_n \to s$ thì chuỗi *khả tổng $(E, q)$*, và $s$ là **tổng Euler** của nó.
:::

Tên gọi này còn có một cách dùng thứ hai không liên quan gì đến cách dùng ở đây: lý thuyết số gọi các chuỗi như $\sum_n \frac{1}{n^2} (1 + \frac12 + \dots + \frac1n)$ là các tổng Euler.

Các trung bình này là chính quy với mỗi $q > 0$. Các trọng số đều $\ge 0$, và tổng của chúng là $(1 + q)^{-n} (1 + q)^n = 1$. Trong cột $k$, trọng số không vượt quá $n^k q^{-k} \big( \frac{q}{1 + q} \big)^n$, và biểu thức này tiến tới 0. Vậy ta áp dụng được @thm:smby-silverman-toeplitz. Các trọng số là các trọng số của phân phối nhị thức với $n$ phép thử và xác suất $\frac{1}{1 + q}$. Phần lớn trọng số nằm gần $k = \frac{n}{1 + q}$, nên khi $q$ lớn, trung bình chủ yếu dựa vào các tổng riêng ở đầu dãy.

::: proposition prop:smby-euler-geometric (Các trung bình Euler của chuỗi hình học) {lean="none: Mathlib không có phép lấy tổng Euler"}
Cho $q > 0$. Chuỗi $\sum_{n \ge 0} z^n$ khả tổng $(E, q)$ khi và chỉ khi $|z + q| < 1 + q$, và khi đó tổng của nó là $\frac{1}{1 - z}$.
:::

::: proof
Cho $z \ne 1$. Khi đó $s_k = \frac{1 - z^{k+1}}{1 - z}$, và định lý nhị thức cho
$$ t_n = \frac{1}{1 - z} \Big( 1 - z \Big( \frac{z + q}{1 + q} \Big)^n \Big) . $$ {#eq:smby-euler-geometric}
Đặt $r = \frac{z + q}{1 + q}$. Nếu $|r| < 1$ thì $t_n \to \frac{1}{1 - z}$. Nếu $|r| \ge 1$ thì $z \ne 0$, và $r \ne 1$ vì $z \ne 1$. Vậy $r^n$ không có giới hạn, nên $t_n$ cũng không có giới hạn.

Điểm $z = 1$ nằm trên biên của đĩa $|z + q| < 1 + q$. Tại điểm này, $s_k = k + 1$ và $t_n = 1 + \frac{n}{1 + q} \to \infty$.
:::

Đĩa này có tâm $-q$, và biên của nó đi qua 1. Khi $q \to 0$, ta được đĩa đơn vị, và khi $q$ tăng, các đĩa lớn dần. Ta có $|z + q| < 1 + q$ khi và chỉ khi $|z|^2 - 1 < 2q \, (1 - \operatorname{Re} z)$. Vậy mỗi $z$ với $\operatorname{Re} z < 1$ thuộc đĩa này với mọi $q$ đủ lớn, và hợp của các đĩa là nửa mặt phẳng của Borel. Thật ra, mỗi chuỗi khả tổng $(E, q)$ đều khả tổng Borel với cùng tổng (@exr:smby-euler-borel).

Với $z = -2$ và $q = 1$, ta có $r = -\frac12$, và các trung bình $t_n = \frac13 + \frac23 (-\frac12)^n$ là $1, 0, \frac12, \frac14, \dots$ Với $q = 2$, ta có $r = 0$, và mọi trung bình với $n \ge 1$ bằng đúng $\frac13$.

## Từ các tổng riêng đến các số hạng

Euler không lấy trung bình của các tổng riêng. Ông đổi các số hạng của một chuỗi thành các số hạng mới. Cho $\sum c_n$ là một chuỗi, và đặt
$$ b_n = \frac{1}{(1 + q)^{n+1}} \sum_{k=0}^{n} \binom nk q^{n-k} c_k , \qquad n \ge 0 . $$ {#eq:smby-euler-transform}
Chuỗi $\sum b_n$ là *biến đổi Euler* của $\sum c_n$ với tham số $q$. Các tổng riêng của nó là gì? Ta dời các tổng riêng đi một vị trí: đặt $u_0 = 0$ và $u_k = c_0 + \dots + c_{k-1}$ với $k \ge 1$, và đặt
$$ T_n = \frac{1}{(1 + q)^n} \sum_{k=0}^{n} \binom nk q^{n-k} u_k . $$
Quy tắc Pascal $\binom{n+1}{k} = \binom nk + \binom{n}{k-1}$ cho
$$ T_{n+1} = \frac{1}{(1 + q)^{n+1}} \sum_{k=0}^{n} \binom nk q^{n-k} \big( q \, u_k + u_{k+1} \big) . $$
Ta trừ đi $T_n = \frac{1}{(1 + q)^{n+1}} \sum_k \binom nk q^{n-k} (1 + q) u_k$ và dùng $u_{k+1} - u_k = c_k$. Kết quả là $T_{n+1} - T_n = b_n$. Vì $T_0 = 0$,
$$ b_0 + b_1 + \dots + b_{n-1} = T_n . $$ {#eq:smby-euler-partial}
Vậy các tổng riêng của biến đổi Euler là các trung bình $(E, q)$ của dãy các tổng riêng có thêm một số không ở đầu.

Số không này không làm thay đổi giới hạn. Các trung bình $(E, q)$ của $c_0, c_0 + c_1, \dots$, ký hiệu là $t_n$, bằng $(1 + q)^{-n} \sum_k \binom nk q^{n-k} u_{k+1}$. Theo công thức của $T_{n+1}$, ta có
$$ t_n = (1 + q) \, T_{n+1} - q \, T_n . $$
Nếu $T_n \to s$ thì $t_n \to s$. Ngược lại, $T_{n+1} = \frac{q}{1 + q} T_n + \frac{1}{1 + q} t_n$. Vậy $T_n$ là một tổng của các $t_j$ với các trọng số $\frac{1}{1 + q} \big( \frac{q}{1 + q} \big)^{n-1-j}$, $0 \le j \le n - 1$. Ma trận này là chính quy, và $t_n \to s$ cho $T_n \to s$.

## Một cận sai số cho chuỗi đan dấu

Bây giờ cho $q = 1$ và $c_k = (-1)^k a_k$. Biến đổi Euler có các số hạng $b_m = 2^{-m-1} \delta_m$ với các sai phân
$$ \delta_m = \sum_{k=0}^{m} (-1)^k \binom mk a_k . $$ {#eq:smby-differences}
Vậy $\delta_0 = a_0$, $\delta_1 = a_0 - a_1$ và $\delta_2 = a_0 - 2 a_1 + a_2$. Với một dãy giảm chậm như $a_k = \frac{1}{k + 1}$, các số này nhỏ, và các thừa số $2^{-m-1}$ còn làm cho các số hạng nhỏ hơn nữa. Định lý tiếp theo biến nhận xét này thành một cận. Định lý dành cho các dãy có dạng $a_k = \int_0^1 x^k w(x) \, dx$ với $w \ge 0$. Với $\frac{1}{k + 1}$ ta lấy $w = 1$, và với $\frac{1}{2k + 1}$ ta lấy $w(x) = \frac{1}{2 \sqrt x}$.

::: theorem thm:smby-euler-acceleration (Biến đổi Euler của một chuỗi đan dấu) {lean="none: Mathlib không có biến đổi Euler của một chuỗi"}
Cho $w \ge 0$ khả tích trên $(0, 1)$, và cho $a_k = \int_0^1 x^k w(x) \, dx$ với $k \ge 0$. Khi đó $\sum (-1)^k a_k$ hội tụ. Với tổng $s$ của chuỗi này và $E_n = \sum_{m=0}^{n-1} 2^{-m-1} \delta_m$,
$$ 0 \le s - E_n \le \frac{a_0}{2^n} , \qquad n \ge 0 . $$ {#eq:smby-euler-bound}
Số $E_n$ chỉ dùng $a_0, \dots, a_{n-1}$.
:::

::: proof
Với $0 \le x \le 1$, ta có $\sum_{k < n} (-1)^k x^k = \frac{1 - (-x)^n}{1 + x}$. Ta nhân với $w$ rồi lấy tích phân:
$$ \Big| \sum_{k=0}^{n-1} (-1)^k a_k - \int_0^1 \frac{w(x)}{1 + x} \, dx \Big| \le \int_0^1 x^n w(x) \, dx = a_n . $$
Trên $(0, 1)$, các hàm $x^n w(x)$ tiến tới 0 và không vượt quá $w$. Vậy $a_n \to 0$ theo định lý hội tụ bị trội (@thm:mct-dominated). Chuỗi hội tụ, và $s = \int_0^1 \frac{w(x)}{1 + x} \, dx$.

Theo định lý nhị thức, $\delta_m = \int_0^1 (1 - x)^m w(x) \, dx$. Ta cộng chuỗi hình học hữu hạn có công bội $\frac{1 - x}{2}$. Vì $1 - \frac{1 - x}{2} = \frac{1 + x}{2}$,
$$ E_n = \int_0^1 w(x) \sum_{m=0}^{n-1} \frac{(1 - x)^m}{2^{m+1}} \, dx = \int_0^1 \frac{w(x)}{1 + x} \Big( 1 - \Big( \frac{1 - x}{2} \Big)^n \Big) \, dx . $$
Do đó
$$ s - E_n = \int_0^1 \frac{w(x)}{1 + x} \Big( \frac{1 - x}{2} \Big)^n \, dx . $$ {#eq:smby-euler-error}
Với $0 < x < 1$, thừa số đứng cùng $w(x)$ nằm giữa 0 và $2^{-n}$. Từ đó có @eq:smby-euler-bound.
:::

::: example ex:smby-ln2 (Các số ln 2 và π/4 từ mười một số hạng)
Lấy $a_k = \frac{1}{k + 1}$ và $s = \ln 2 = 0.6931471806$. Bảng sau so sánh tổng riêng của $n$ số hạng với $E_n$. Mọi sai số đều là $s$ trừ đi giá trị xấp xỉ, như trong Chương 2.

| $n$ | Sai số của tổng riêng | Sai số của $E_n$ | Cận $2^{-n}$ |
| --- | --- | --- | --- |
| 1 | $-0.307$ | $0.193$ | $0.5$ |
| 2 | $0.193$ | $0.0681$ | $0.25$ |
| 5 | $-0.0902$ | $4.61 \cdot 10^{-3}$ | $3.1 \cdot 10^{-2}$ |
| 8 | $0.0586$ | $3.97 \cdot 10^{-4}$ | $3.9 \cdot 10^{-3}$ |
| 11 | $-0.0434$ | $3.79 \cdot 10^{-5}$ | $4.9 \cdot 10^{-4}$ |
| 20 | $0.0244$ | $4.35 \cdot 10^{-8}$ | $9.5 \cdot 10^{-7}$ |

Tổng riêng của mười một số hạng là $0.7365$. Chính mười một số đó cho $E_{11} = 0.6931092$. Với $\frac\pi4 = 1 - \frac13 + \frac15 - \cdots$, tổng riêng của mười một số hạng có sai số $-0.0227$, còn sai số của $E_{11}$ là $1.22 \cdot 10^{-4}$. @fig:smby-euler cho thấy các sai số đối với $\ln 2$ đến 25 số hạng.
:::

::: figure fig:smby-euler {fig=n23-smby-euler width=0.85}
Các sai số đối với $\ln 2 = 1 - \frac12 + \frac13 - \cdots$ trên thang lôgarit, theo số lượng số hạng $n$, $1 \le n \le 25$. Các vòng tròn: các tổng riêng. Các chấm: biến đổi Euler $E_n$. Đường nét đứt là cận $2^{-n}$.
:::

Một chương trình không cần đến các hệ số nhị thức. Có thể tính các số $T_n$ từ các tổng riêng bằng cách lặp lại việc lấy trung bình của hai số kề nhau: viết $u_0 = 0, u_1, \dots, u_n$ thành một hàng, rồi thay hàng này bằng $n$ trung bình $\frac{u_k + u_{k+1}}{2}$. Sau $n$ lượt chỉ còn lại một số, và đó là $T_n = E_n$.

```go file=examples/N23/summability/euler.go region=euler
u := make([]float64, len(c)+1) // the partial sums, u[0] = 0
for k, x := range c {
    u[k+1] = u[k] + x
}
for n := len(c); n > 0; n-- {
    for k := 0; k < n; k++ {
        u[k] = (u[k] + u[k+1]) / 2
    }
}
return u[0]
```

::: pitfall pit:smby-euler-slow (Biến đổi Euler có thể làm chậm một chuỗi)
Lợi ích của biến đổi này đến từ các dấu xen kẽ. Với $c_k = z^k$, các số hạng của biến đổi là $b_n = \frac{1}{1 + q} \big( \frac{z + q}{1 + q} \big)^n$. Lấy $q = 1$. Với $z = -1$, công bội là 0, và một số hạng là đủ. Với $z = \frac12$, công bội là $\frac34$, nên biến đổi của $1 + \frac12 + \frac14 + \cdots$ hội tụ chậm hơn chính chuỗi đó.
:::

::: check chk:smby-euler
1. Tính $E_1, E_2, E_3$ cho $\ln 2$ từ các tổng riêng $0, 1, \frac12, \frac56$ bằng cách lấy trung bình của hai số kề nhau.
2. Với những $z$ nào trên đường thẳng thực thì $\sum z^n$ khả tổng $(E, 1)$? Chuỗi $\sum (-4)^n$ có khả tổng $(E, 1)$, $(E, 2)$ không?
3. Dùng biến đổi Euler với $q = \frac12$ trong @thm:smby-euler-acceleration. Chỉ ra rằng thừa số $\frac{1 - x}{2}$ trong @eq:smby-euler-error trở thành $\frac{1 - 2x}{3}$, và nêu cận mới.
:::
