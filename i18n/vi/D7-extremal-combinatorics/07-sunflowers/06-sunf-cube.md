---
title: "Hoa hướng dương trong hình lập phương"
source: content/D7-extremal-combinatorics/07-sunflowers/06-sunf-cube.md
source_hash: "bcedb98d"
translator: agent
reviewed_by: ""
---

## Mọi kích thước cùng một lúc

Bây giờ các thành viên có thể có kích thước bất kỳ, nhưng tập nền là $[n]$. Ta có thể chọn bao nhiêu tập con của $[n]$ mà không có hoa hướng dương có $r$ cánh hoa? Lấy cả $2^n$ tập con là quá nhiều khi $n \ge r - 1$, vì $\emptyset, \{1\}, \dots, \{r-1\}$ tạo thành một hoa hướng dương. Với $r = 3$ và $n = 1, 2, 3, 4$, các họ lớn nhất có 2, 3, 5 và 8 thành viên, theo một phép tìm kiếm đầy đủ.

::: example ex:sunf-cube-lower (Một cận dưới)
Cho $n = 3q$, và chia $[n]$ thành $q$ khối, mỗi khối có ba điểm. Lấy mọi tập chứa đúng hai điểm của mỗi khối. Trong một khối, đó là ba cặp, và chúng không chứa hoa hướng dương có ba cánh hoa. Theo @prop:sunf-product, tích của $q$ họ này cũng không chứa hoa hướng dương như vậy. Tích có $3^q = 3^{n/3}$ thành viên, và $3^{1/3} = 1.442\ldots$ Vậy họ lớn nhất có ít nhất $1.442^n$ thành viên với những $n$ này.
:::

P. Erdős và E. Szemerédi phỏng đoán rằng với mỗi $r \ge 3$ có một hằng số $c_r < 2$ có tính chất sau [@erdosszemeredi1978]. Với mọi $n$ đủ lớn, một họ các tập con của $[n]$ không chứa hoa hướng dương có $r$ cánh hoa có không quá $c_r^n$ thành viên. Hai ông chứng minh rằng điều này sẽ suy ra từ giả thuyết hoa hướng dương. Mệnh đề tiếp theo là một dạng của bước suy ra này với các số tường minh.

::: proposition prop:sunf-cube (Từ các họ đều đến hình lập phương)
Cho $r \ge 2$ và $C \ge 1$ sao cho với mỗi $w \ge 1$, mọi họ gồm nhiều hơn $C^w$ tập $w$ phần tử phân biệt đều chứa một hoa hướng dương có $r$ cánh hoa. Cho $n \ge 1$, và cho $\mathcal{F}$ là một họ các tập con của $[n]$ không chứa hoa hướng dương có $r$ cánh hoa. Khi đó
$$ \lvert \mathcal{F} \rvert \le 4 \cdot 2^{(1-c)n} , \qquad c = \min \Big( \frac{1}{6C}, \; 0.08 \Big) . $$ {#eq:sunf-cube}
:::

::: proof
Kế hoạch: với các kích thước $a$ ở giữa, ta đếm các cặp gồm một thành viên $A$ và một tập con của $A$ có $a - w$ điểm. Họ liên kết của tập con này là một họ $w$-đều không chứa hoa hướng dương, nên nó nhỏ. Các kích thước khác cho tổng cộng ít tập.

*Bước 1, các kích thước ở giữa.* Cho $\frac n3 \le a \le \frac{2n}{3}$, và gọi $\mathcal{F}_a$ là họ gồm các thành viên của $\mathcal{F}$ có $a$ điểm. Đặt $w = \lfloor \frac{n}{6C} \rfloor$. Khi đó $w \le \frac n6 \le a$. Trước hết giả sử $w \ge 1$. Ta đếm các cặp $(S, A)$ với $S \subseteq A \in \mathcal{F}_a$ và $\lvert S \rvert = a - w$. Mỗi $A$ thuộc $\binom aw$ cặp. Với mỗi $S$, các tập $A \setminus S$ tạo thành một họ $w$-đều không chứa hoa hướng dương có $r$ cánh hoa, nên có không quá $C^w$ tập như vậy. Do đó
$$ \lvert \mathcal{F}_a \rvert \binom aw \le \binom{n}{a-w} \, C^w . $$
Cùng phép đếm đó cho mọi tập $a$ phần tử trong $[n]$ cho $\binom na \binom aw = \binom{n}{a-w} \binom{n-a+w}{w}$, vì mỗi $S$ nằm trong $\binom{n-a+w}{w}$ tập có $a$ điểm. Chia hai vế, ta được
$$ \lvert \mathcal{F}_a \rvert \le \binom na \, \frac{C^w}{\binom{n-a+w}{w}} . $$ {#eq:sunf-cube-level}
Hệ số nhị thức ở mẫu là tích của các số $\frac{n-a+i}{i}$ với $i = 1, \dots, w$. Thừa số nhỏ nhất là thừa số cuối cùng, và $n - a \ge \frac n3 \ge 2Cw$. Vậy
$$ \binom{n-a+w}{w} \ge \Big( \frac{n-a+w}{w} \Big)^w \ge (2C)^w , $$
và $\lvert \mathcal{F}_a \rvert \le 2^{-w} \binom na$. Với $w = 0$, điều này cũng đúng. Tổng trên mọi $a$ ở giữa không quá $2^{n-w}$. Vì $w > \frac{n}{6C} - 1$, tổng này không quá $2 \cdot 2^{(1-c)n}$.

*Bước 2, các kích thước ở hai phía.* Với $a \le \frac n3$, ta có $1 \le 2^{n/3 - a}$. Vậy
$$ \sum_{0 \le a \le n/3} \binom na \le \sum_{a=0}^{n} \binom na \, 2^{n/3 - a} = 2^{n/3} \Big( \frac 32 \Big)^n = 2^{\beta n} , \qquad \beta = \log_2 3 - \frac 23 = 0.9182\ldots $$
Các kích thước $a \ge \frac{2n}{3}$ cho cùng kết quả, vì $\binom na = \binom{n}{n-a}$. Tổng cộng có không quá $2 \cdot 2^{\beta n} \le 2 \cdot 2^{(1-c)n}$ tập, vì $1 - c \ge 0.92 > \beta$. Tổng của hai bước là @eq:sunf-cube.
:::

Chứng minh chỉ dùng giả thiết cho một $w$, và số $w$ này không quá $n$. Vì vậy ta có thể thay vào đó cận mà ta đã có.

::: corollary cor:sunf-cube-log (Một cận không cần giả thuyết nào)
Cho $r \ge 2$ và $n \ge 1$. Một họ các tập con của $[n]$ không chứa hoa hướng dương có $r$ cánh hoa có không quá
$$ 4 \cdot 2^{\, n - n / (192 \, r (\lfloor \log_2 n \rfloor + 1))} $$
thành viên.
:::

::: proof
Đặt $C = 32 r (\lfloor \log_2 n \rfloor + 1)$. Với $1 \le w \le n$, mọi họ gồm nhiều hơn $C^w$ tập $w$ phần tử phân biệt đều chứa một hoa hướng dương có $r$ cánh hoa, theo @thm:sunf-log-bound. Chứng minh của @prop:sunf-cube chỉ cần điều này với $w = \lfloor \frac{n}{6C} \rfloor \le n$. Ở đây $\frac{1}{6C} \le \frac{1}{384} < 0.08$, nên $c = \frac{1}{6C}$.
:::

Vậy tỉ phần của các tập được chọn trong tất cả $2^n$ tập con tiến đến 0 nhanh hơn mỗi lũy thừa của $\frac 1n$, nhưng cận này không nhỏ theo hàm mũ. Với $n$ nhỏ, nó không nói gì: nó nhỏ hơn $2^n$ chỉ khi $n > 384 \, r \, (\lfloor \log_2 n \rfloor + 1)$, và với $r = 3$ điều này sai với mọi $n \le 16128$.

::: pitfall pit:sunf-cube-uniform (Một cận cho các họ đều tự nó chưa đủ)
Ta có thể thử cộng các cận $f_r(a) \le C^a$ trên mọi kích thước $a \le n$. Tổng vào khoảng $C^n$, và với $C \ge 2$ nó không tốt hơn $2^n$. Chứng minh chỉ dùng cận cho kích thước nhỏ $w$ của các họ liên kết, khi đó $C^w$ nhỏ so với $\binom{n-a+w}{w}$.
:::

## Ba cánh hoa và nhiều hơn

Với ba cánh hoa, giả thuyết là một định lý. Năm 2017, E. Naslund và W. Sawin chứng minh bằng phương pháp đa thức rằng một họ như vậy có không quá $3(n+1) \sum_{k \le n/3} \binom nk$ thành viên [@naslundsawin2017]. Số này không quá $(1.89 + o(1))^n$. Chương 9 trình bày chứng minh (@thm:capm-naslund-sawin). Chứng minh đó hoàn toàn không dùng hoa hướng dương trong các họ đều, và nó không dùng được cho $r \ge 4$.

Một bản thảo của M. Bucić, F. He và H. Lee, đề ngày 19 tháng 10 năm 2026, tuyên bố một chứng minh của giả thuyết Erdős và Szemerédi với mọi $r \ge 3$ [@bucichelee2026]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó.

::: check chk:sunf-cube
1. Tìm một họ gồm ba tập con của $[2]$ không chứa hoa hướng dương có ba cánh hoa, và chứng minh rằng lấy cả bốn tập con thì không được.
2. Trong @prop:sunf-cube, cho $C = 10$. Cận là gì, và với những $n$ nào thì nó nhỏ hơn $2^n$?
3. Bước nào trong chứng minh của @prop:sunf-cube cần việc mọi tập của họ đang xét có cùng kích thước?
:::
