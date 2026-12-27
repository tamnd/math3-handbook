---
title: Ngoại suy Richardson và phương pháp Romberg
source: content/N1-calculus/13-numerical/06-num-richardson.md
source_hash: "af2f008c"
translator: agent
reviewed_by: ""
---

Trong bảng của @sec:num-quadrature, mỗi sai số của công thức hình thang gần bằng một phần tư sai số trước nó. Một sai số tuân theo một quy luật đã biết thì có thể ước lượng và loại bỏ.

::: proposition prop:num-trapezoid-expansion (Số hạng chính của sai số công thức hình thang)
Cho $f$ có đạo hàm đến cấp bốn trên $[a, b]$, với $\lvert f^{(4)}(x) \rvert \le M_4$ với mọi $x$. Khi đó
$$ \Bigl\lvert T_n(f) - \int_a^b f - \frac{h^2}{12} \bigl( f'(b) - f'(a) \bigr) \Bigr\rvert \le \frac{(b - a) h^4}{288} M_4 . $$ {#eq:num-trapezoid-expansion}
:::

::: proof
Lấy một đoạn con $[c, d]$ có trung điểm $\bar t$, và gọi $w$ là trọng số của @lem:num-trapezoid-panel. Đặt $v = -w - h^2/12$. Khi đó $\int_c^d v = h^3/12 - h^3/12 = 0$, và bổ đề cho
$$ \frac{h}{2} \bigl( f(c) + f(d) \bigr) - \int_c^d f = -\int_c^d w f'' = \frac{h^2}{12} \int_c^d f'' + \int_c^d v f'' . $$
Với $s = t - \bar t$, ta có $v = h^2/24 - s^2/2$, nên $v$ là hàm chẵn theo $s$ và $\lvert v \rvert \le h^2/12$ trên đoạn con. Theo @thm:taylor-lagrange áp dụng cho $f''$, $f''(t) = f''(\bar t) + f'''(\bar t) s + R(t)$ với $\lvert R(t) \rvert \le M_4 s^2/2$. Số hạng hằng cho $f''(\bar t) \int v = 0$, và số hạng $f'''(\bar t) s$ cho 0 vì $v s$ là hàm lẻ theo $s$. Vậy
$$ \Bigl\lvert \int_c^d v f'' \Bigr\rvert = \Bigl\lvert \int_c^d v R \Bigr\rvert \le \frac{h^2}{12} \cdot \frac{M_4}{2} \int_{-h/2}^{h/2} s^2\,ds = \frac{M_4 h^5}{288} . $$
Cộng trên $n$ đoạn con. Theo @thm:ftc-second, các số hạng $\tfrac{h^2}{12} \int f''$ cộng lại thành $\tfrac{h^2}{12} \int_a^b f'' = \tfrac{h^2}{12} (f'(b) - f'(a))$, và các phần dư cộng lại không quá $n M_4 h^5/288 = (b - a) h^4 M_4/288$.
:::

::: lean prop:num-trapezoid-expansion
:::

Vậy $T_n(f) = \int_a^b f + c h^2 + O(h^4)$ với hằng số $c = (f'(b) - f'(a))/12$, không phụ thuộc vào $n$. Với $1/x$ trên $[1, 2]$, $c = (-\tfrac14 + 1)/12 = \tfrac1{16}$. Các hiệu $T_n - \ln 2 - h^2/16$ là $-4.4 \cdot 10^{-4}$, $-3.0 \cdot 10^{-5}$, $-1.9 \cdot 10^{-6}$ với $n = 2, 4, 8$. Công thức đã hiệu chỉnh $T_n - h^2 (f'(b) - f'(a))/12$ có sai số $O(h^4)$, nhưng nó cần $f'$.

Cách thứ hai để loại bỏ số hạng $h^2$ không cần đạo hàm. Viết $I = \int_a^b f$. Vì $T_n = I + c h^2 + O(h^4)$ và $T_{2n} = I + c h^2/4 + O(h^4)$, tổ hợp
$$ \frac{4 T_{2n} - T_n}{3} = I + O(h^4) $$ {#eq:num-richardson-trapezoid}
loại bỏ $c$ mà không cần biết nó. Đó là **ngoại suy Richardson**. Quy tắc tổng quát: nếu một đại lượng $A(h)$ tính với bước $h$ thỏa mãn $A(h) = A + c h^p + O(h^q)$ với $q > p$, thì
$$ \frac{2^p A(h/2) - A(h)}{2^p - 1} = A + O(h^q) . $$ {#eq:num-richardson}
Ta tính tại hai giá trị của $h$ và ngoại suy tới giới hạn $h = 0$ theo quy luật đã biết.

Với công thức hình thang, @eq:num-richardson-trapezoid cho một công thức đã biết. Với $2n$ đoạn con có độ rộng $h' = h/2$,
$$ 4 T_{2n} - T_n = h' \bigl( 2 f_0 + 4 f_1 + 4 f_2 + \cdots + 2 f_{2n} \bigr) - h' \bigl( f_0 + 2 f_2 + 2 f_4 + \cdots + f_{2n} \bigr) , $$
và sau khi chia cho 3, đây là $S_{2n}$ của @eq:num-simpson. Công thức Simpson là ngoại suy Richardson của công thức hình thang.

Với $f$ trơn, sai số của $T_n$ có thêm các số hạng cùng loại: $T_n = I + c_1 h^2 + c_2 h^4 + c_3 h^6 + \cdots$, với các $c_j$ không phụ thuộc vào $n$. Đó là công thức Euler-Maclaurin [@suli2003], và @prop:num-trapezoid-expansion là bước đầu tiên của nó. Mỗi bước Richardson loại bỏ thêm một số hạng. Sắp xếp thành một bảng, các bước này cho **phương pháp Romberg**:
$$ R(k, 0) = T_{2^k}(f) , \qquad R(k, j) = R(k, j-1) + \frac{R(k, j-1) - R(k-1, j-1)}{4^j - 1} \quad (1 \le j \le k) . $$ {#eq:num-romberg}
Cột $j = 1$ là công thức Simpson, và cột $j$ loại bỏ số hạng $c_j h^{2j}$.

::: algorithm alg:romberg (Phương pháp Romberg)
1. cho $f$, một khoảng $[a, b]$ và một số dòng $m$
2. đặt $h = b - a$ và $R(0, 0) = h (f(a) + f(b))/2$
3. với $k = 1, \ldots, m$
4. | đặt $h = h/2$ và $R(k, 0) = R(k-1, 0)/2 + h \sum f(a + ih)$ lấy trên các $i$ lẻ với $0 < i < 2^k$
5. | với $j = 1, \ldots, k$
6. | | đặt $R(k, j) = R(k, j-1) + (R(k, j-1) - R(k-1, j-1))/(4^j - 1)$
7. trả về bảng $R$
:::

::: lean alg:romberg
:::

Dòng 4 dùng lại các giá trị của $T_{2^{k-1}}$, nên mỗi dòng của bảng chỉ tốn các giá trị mới của $f$ tại các trung điểm.

```go file=examples/N1/quadrature/quadrature.go region=romberg
R := make([][]float64, m+1)
h := b - a
R[0] = []float64{h * (f(a) + f(b)) / 2}
for k := 1; k <= m; k++ {
    h /= 2
    mid := 0.0 // the new points a + h, a + 3h, ..., b - h
    for i := 1; i < 1<<k; i += 2 {
        mid += f(a + float64(i)*h)
    }
    R[k] = make([]float64, k+1)
    R[k][0] = R[k-1][0]/2 + h*mid // T_{2n} = T_n/2 + h * (new values)
    p := 1.0
    for j := 1; j <= k; j++ {
        p *= 4
        R[k][j] = R[k][j-1] + (R[k][j-1]-R[k-1][j-1])/(p-1)
    }
}
return R
```

Với $\int_1^2 dx/x$, phép thử in ra các dòng $k = 0$ đến 4:

```text
0  0.7500000000
1  0.7083333333  0.6944444444
2  0.6970238095  0.6932539683  0.6931746032
3  0.6941218504  0.6931545307  0.6931479015  0.6931474776
4  0.6933912022  0.6931476528  0.6931471943  0.6931471831  0.6931471819
```

Phần tử cuối có sai số $1.3 \cdot 10^{-9}$, từ 17 giá trị của $f$ mà $T_{16}$ dùng, trong khi $T_{16}$ có sai số $2.4 \cdot 10^{-4}$. @fig:num-romberg cho thấy thêm một dòng.

::: figure fig:num-romberg {fig=n1-romberg-table width=0.75}
Bảng Romberg cho $\int_1^2 dx/x$, các dòng $k = 0$ đến 5, với số chữ số thập phân đúng trong mỗi phần tử; các ô sẫm hơn có nhiều chữ số hơn. Cột đầu tiên là công thức hình thang, với $1.2$ chữ số cho $T_1$ và $4.2$ cho $T_{32}$. Cột thứ hai là công thức Simpson. Phần tử cuối $R(5, 5)$ có $11.6$ chữ số từ 33 giá trị của $f$.
:::

Dọc theo một dòng, phần thu thêm giảm dần: ở dòng 5, số chữ số là $4.2, 7.5, 9.6, 10.9, 11.4, 11.6$. Các cột sau dùng các dòng đầu, chẳng hạn $T_1$ với $h = 1$, nơi các số hạng $c_j h^{2j}$ không nhỏ.

::: pitfall pit:num-extrapolation (Ngoại suy cần quy luật của sai số)
@eq:num-richardson chỉ loại bỏ số hạng $c h^p$ nếu sai số có dạng này. Với $\int_0^1 \sqrt x\,dx$, sai số của $T_n$ hành xử như $h^{1.5}$, và bước với hệ số 4 loại bỏ sai số hạng. Một phép kiểm tra sẽ giúp ích: nếu các tỉ số $(A(h) - A(h/2))/(A(h/2) - A(h/4))$ gần $2^p$, quy luật đúng với lũy thừa $p$; nếu không, đừng ngoại suy với $p$.
:::

::: check chk:num-richardson
1. Từ $T_1 = 0.75$ và $T_2 = 17/24$ cho $\int_1^2 dx/x$, tính $(4T_2 - T_1)/3$ dưới dạng phân số và so sánh với $S_2$.
2. Một phương pháp có $A(h) = A + c h + O(h^2)$. Tổ hợp nào của $A(h)$ và $A(h/2)$ có sai số $O(h^2)$?
3. Dùng @eq:num-trapezoid-expansion để tính giá trị đã hiệu chỉnh $T_2 - h^2/16$ cho $\int_1^2 dx/x$, và sai số của nó.
:::
