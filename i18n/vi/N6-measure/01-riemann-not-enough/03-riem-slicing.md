---
title: Cắt miền giá trị
source: content/N6-measure/01-riemann-not-enough/03-riem-slicing.md
source_hash: "93d88ef4"
translator: agent
reviewed_by: ""
---

Ý tưởng của Lebesgue là cắt miền giá trị của một hàm thay cho miền xác định của nó, như ở khung bên phải của @fig:riem-opening. Trước hết ta tính một trường hợp nhỏ.

## Một ví dụ tính toán

Cho $f$ trên $[0, 4]$ là hàm bậc thang nhận các giá trị $2$, $1$, $3$, $1$ trên các mảnh $[0, 1)$, $[1, 2)$, $[2, 3)$, $[3, 4]$. Tổng Riemann trên các mảnh này đi từ trái sang phải và cộng giá trị nhân độ dài:
$$ 2 \cdot 1 + 1 \cdot 1 + 3 \cdot 1 + 1 \cdot 1 = 7 . $$
Lebesgue thì đi qua các giá trị. Giá trị $1$ được nhận trên $\{f = 1\} = [1, 2) \cup [3, 4]$, có độ dài $2$. Giá trị $2$ được nhận trên $[0, 1)$ và giá trị $3$ trên $[2, 3)$, mỗi tập có độ dài $1$. Vậy
$$ 1 \cdot 2 + 2 \cdot 1 + 3 \cdot 1 = 7 . $$
Hai tổng chứa cùng các tích, được nhóm theo vị trí với Riemann và theo giá trị với Lebesgue. Nhóm theo giá trị cần độ dài của một tập như $\{f = 1\}$, và tập đó không nhất thiết là một khoảng.

## Tổng Lebesgue

Với các hàm khác, ta nhóm theo các khoảng giá trị. Cắt miền giá trị bằng các mức $y_0 < y_1 < \dots < y_m$ với $y_0 \le f < y_m$, và đặt
$$ E_k = \{ x : y_{k-1} \le f(x) < y_k \} , \qquad k = 1, \dots, m . $$ {#eq:riem-level-sets}
Các tập $E_k$ rời nhau và phủ miền xác định. Trong chương này một điểm được xem là một khoảng có độ dài $0$, và độ dài $|E|$ của một hợp hữu hạn $E$ các khoảng là tổng độ dài của các khoảng rời nhau có hợp bằng $E$.

::: definition def:riem-lebesgue-sum (Tổng Lebesgue)
Cho $f$ là một hàm trên $[a, b]$, và cho $y_0 < y_1 < \dots < y_m$ là các mức với $y_0 \le f < y_m$ sao cho mọi tập $E_k$ của @eq:riem-level-sets là một hợp hữu hạn các khoảng. **Tổng Lebesgue** dưới và trên của $f$ ứng với các mức này là
$$ \sum_{k=1}^{m} y_{k-1} \, |E_k| \qquad \text{và} \qquad \sum_{k=1}^{m} y_k \, |E_k| . $$
:::

Hai tổng chênh nhau nhiều nhất $\max_k (y_k - y_{k-1}) \cdot (b - a)$, dù $f$ dao động mạnh đến đâu. Cái giá phải trả là các tập $E_k$ phải có độ dài.

::: proposition prop:riem-slicing-step (Cắt một hàm bậc thang)
Cho $\varphi$ là một hàm bậc thang trên $[a, b]$, và cho $y_0 < \dots < y_m$ là các mức với $y_0 \le \varphi < y_m$. Khi đó mọi $E_k$ là một hợp hữu hạn các khoảng, và
$$ \sum_{k=1}^{m} y_{k-1} \, |E_k| \;\le\; \int_a^b \varphi \;\le\; \sum_{k=1}^{m} y_k \, |E_k| . $$
Nếu mọi giá trị của $\varphi$ đều là một trong các mức, thì tổng Lebesgue dưới bằng $\int_a^b \varphi$.
:::

::: proof
Cho $\varphi = c_i$ trên các mảnh $(x_{i-1}, x_i)$ của một phân hoạch, và gọi $I_k$ là tập các chỉ số $i$ với $y_{k-1} \le c_i < y_k$. Khi đó $E_k$ là hợp của các mảnh với $i \in I_k$ và của một số điểm $x_i$, nên $|E_k| = \sum_{i \in I_k} (x_i - x_{i-1})$. Mỗi $i$ nằm trong đúng một $I_k$, và $y_{k-1} \le c_i < y_k$ với $i \in I_k$; lấy tổng theo $i$ cho hai bất đẳng thức, với dấu bằng ở bên trái khi mọi $c_i$ đều là một mức.
:::

## Cột và lớp

@fig:riem-lebesgue-sum minh họa một tổng Lebesgue dưới theo hai cách: như các cột có chiều cao $y_{k-1}$ trên các tập $E_k$, và như các lớp nằm ngang, lớp giữa $y_{j-1}$ và $y_j$ nằm trên tập $\{f \ge y_j\}$.

::: figure fig:riem-lebesgue-sum {fig=n6-riem-lebesgue-sum width=0.95}
Hàm của @fig:riem-opening với các mức $y_k = k/10$. Bên trái: các cột có chiều cao $y_{k-1}$ trên $E_k$; các cột trên $E_7$, gồm bốn khoảng, có màu nhấn. Bên phải: các lớp có chiều cao $y_j - y_{j-1}$ trên $\{f \ge y_j\}$; lớp trên $\{f \ge 0.7\}$ có màu nhấn. Cả hai đều cho $0.45$, thấp hơn tích phân $\frac12$ một lượng nhỏ hơn bước lưới $0.1$.
:::

Hai hình cho cùng một số. Cho $y_0 = 0 \le f$. Khi đó $y_{k-1} = \sum_{j=1}^{k-1} (y_j - y_{j-1})$, và đổi thứ tự của hai tổng hữu hạn cho
$$ \sum_{k=1}^{m} y_{k-1} \, |E_k| = \sum_{k=1}^{m} \sum_{j=1}^{k-1} (y_j - y_{j-1}) \, |E_k| = \sum_{j=1}^{m-1} (y_j - y_{j-1}) \, |\{ f \ge y_j \}| , $$ {#eq:riem-layer-cake}
vì các tập $E_k$ với $k > j$ hợp thành $\{f \ge y_j\}$. Khi các mức mịn dần, vế phải dần tới công thức bánh nhiều tầng $\int f = \int_0^\infty |\{f > t\}| \, dt$, mà Chương 7 chứng minh cho mọi độ đo.

Chương trình `slices` đo các tập $E_k$ trên một lưới gồm $n$ ô, đưa một ô vào $E_k$ khi giá trị của $f$ tại trung điểm của ô nằm trong $[y_{k-1}, y_k)$.

::: algorithm alg:riem-lebesgue-sum (Một tổng Lebesgue trên lưới)
1. cho $f$ trên $[a, b]$, các mức $y_0 < \dots < y_m$ với $y_0 \le f < y_m$, và một số ô $n$
2. đặt $h = (b - a)/n$ và $s_k = 0$ với $k = 1, \dots, m$
3. với $i = 0, \dots, n - 1$
4. | tìm $k$ với $y_{k-1} \le f(a + (i + \frac12) h) < y_k$, và đặt $s_k = s_k + h$
5. trả về $\sum_{k=1}^{m} y_{k-1} s_k$
:::

Các bước 2 đến 5 là những dòng sau, trong đó `level` tìm $k$ bằng phép chia đôi.

```go file=examples/N6/slices/slices.go region=lebesgue
size := make([]float64, m+1) // size[k] is the length of E_k
h := (b - a) / float64(n)
for i := 0; i < n; i++ {
    v := f(a + (float64(i)+0.5)*h)
    size[level(ys, v)] += h
}
sum := 0.0
for k := 1; k <= m; k++ {
    sum += ys[k-1] * size[k]
}
return sum
```

Với hàm của @fig:riem-lebesgue-sum và $n = 20000$, nó trả về $0.45$ khi $m = 10$, và các phép kiểm thử kiểm tra rằng kết quả cách tổng Riemann không quá $1/m$ với $m = 10$, $100$ và $1000$.

## Những tập mà phép cắt cần

Với một hàm liên tục, các tập $\{f > t\}$ đơn giản. @fig:riem-slices vẽ chúng cho một hàm có bốn cái bướu.

::: figure fig:riem-slices {fig=n6-riem-slices width=1.0}
Một hàm liên tục $g$ trên $[0, 2]$ có bốn cái bướu, và các tập $\{g > t\}$ với $t = 0.3$, $0.5$ và $0.7$, vẽ đậm trên trục. Chúng là hợp của $3$, $4$ và $2$ khoảng mở, với các đầu mút rỗng, và tại mỗi đầu mút đồ thị cắt đường nét đứt $y = t$.
:::

::: proposition prop:riem-level-sets-open (Tập mức của một hàm liên tục)
Cho $f \colon \mathbb{R} \to \mathbb{R}$ liên tục và $t \in \mathbb{R}$. Khi đó $\{f > t\}$ là một [[open-set|tập mở]], và nó là hợp của một họ đếm được các khoảng mở rời nhau.
:::

::: proof
Nếu $f(x) > t$, thì $f > t$ gần $x$ do tính liên tục, nên $\{f > t\}$ mở. Mọi tập con mở của $\mathbb{R}$ là hợp của các khoảng mở rời nhau là các thành phần liên thông của nó (@exr:mtop-open-sets-of-r). Mỗi khoảng chứa một số hữu tỉ, và các thành phần khác nhau chứa các số hữu tỉ khác nhau, nên số thành phần là đếm được.
:::

Vậy với $f$ liên tục, tập $\{f > t\}$ có một độ dài hiển nhiên, là tổng độ dài các khoảng của nó (xem thêm @exr:riem-lebesgue-sums-converge).

Giới hạn phá hủy điều này. Nếu $f_n$ tăng tới $f$, thì $f(x) > t$ đúng khi $f_n(x) > t$ với một $n$ nào đó, nên
$$ \{ f > t \} = \bigcup_{n \ge 1} \{ f_n > t \} . $$ {#eq:riem-union-of-slices}
Với các gai của @sec:riem-limits, $\{f_n > \frac12\} = \{r_1, \dots, r_n\}$ hữu hạn, nhưng $\{D > \frac12\} = \mathbb{Q} \cap [0, 1]$ trù mật và không chứa khoảng nào, nên nó không phải là một hợp hữu hạn các khoảng. Để cắt hàm giới hạn ta cần một độ dài cho các tập như vậy, và @eq:riem-union-of-slices gợi ý lấy giới hạn của độ dài các tập $\{f_n > t\}$. Mục tiếp theo biến điều này thành một danh sách các đòi hỏi.

::: check chk:riem-slicing
1. Tính tổng Lebesgue dưới và trên của hàm bậc thang trong ví dụ tính toán với các mức $0, 2, 4$.
2. Với $f(x) = x$ trên $[0, 1]$ và các mức $0, \frac12, 1, \frac32$, tìm các tập $E_k$, tổng Lebesgue dưới, và cả hai vế của @eq:riem-layer-cake.
3. Tập $\{f \ge t\}$ có mở không khi $f$ liên tục? Viết $\{f \ge t\}$ theo $\{f < t\}$.
:::
