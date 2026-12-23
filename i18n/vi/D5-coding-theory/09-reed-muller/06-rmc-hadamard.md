---
title: "Mã Hadamard và phép biến đổi nhanh"
source: content/D5-coding-theory/09-reed-muller/06-rmc-hadamard.md
source_hash: "0f7c2d38"
translator: agent
reviewed_by: ""
---

Các mã bậc 1 có một cách mô tả thứ hai bằng các ma trận có phần tử 1 và $-1$, và cách mô tả này cho một bộ giải mã nhanh.

## Ma trận có các hàng trực giao

Một ma trận Hadamard cấp $N$ là một ma trận $H$ cỡ $N \times N$ có các phần tử 1 và $-1$ và $H H^{\mathsf T} = N I$. Vậy hai hàng khác nhau bất kỳ trực giao với nhau: chúng trùng nhau tại một nửa số vị trí.

Phép dựng Sylvester nhân đôi cấp của ma trận. Đặt $H_0 = (1)$ và
$$ H_{m+1} = \begin{pmatrix} H_m & H_m \\ H_m & -H_m \end{pmatrix} . $$ {#eq:rmc-sylvester}
Đánh số các hàng và các cột của $H_m$ bằng các điểm của $\mathbb{F}_2^m$ theo thứ tự của ta. Khi đó phần tử ở hàng $a$ và cột $x$ là
$$ (-1)^{a \cdot x} , \qquad a \cdot x = a_1 x_1 + \dots + a_m x_m \in \mathbb{F}_2 . $$ {#eq:rmc-character}
Thật vậy, dấu chỉ đổi trong khối cuối, nơi $a_{m+1} = x_{m+1} = 1$. Hai hàng $a \ne a'$ trùng nhau tại các điểm có $(a - a') \cdot x = 0$. Đó là một nửa số điểm, nên $H_m$ là một ma trận Hadamard cấp $2^m$ (@fig:rmc-hadamard).

::: figure fig:rmc-hadamard {fig=d5-rmc-hadamard width=0.6}
Ma trận Sylvester $H_4$ cấp 16. Một ô được tô đậm là $-1$. Bốn khối của @eq:rmc-sylvester được ngăn cách bởi hai đường dài, và khối cuối là ma trận đối của các khối khác.
:::

Cũng có các cấp khác. Nếu $N \ge 3$ thì $N$ là bội của 4. Để thấy điều này, lấy ba hàng $h, h', h''$. Do tính trực giao, tổng của $(h_j + h'_j)(h_j + h''_j)$ theo $j$ bằng $\sum_j h_j^2 = N$, và mỗi số hạng bằng 0 hoặc 4. Với một số nguyên tố $p$ thỏa $p \equiv 3 \pmod 4$, Paley đã dựng một ma trận Hadamard cấp $p + 1$ từ các bình phương modulo $p$ [@paley1933]. Cấp đầu tiên không phải là lũy thừa của 2 là 12, ứng với $p = 11$.

Viết 0 thay cho 1 và 1 thay cho $-1$. Khi đó các hàng của $H$ và của $-H$ trở thành $2N$ từ nhị phân độ dài $N$. Hai từ khác nhau trong số đó có khoảng cách $N/2$ hoặc $N$. Với $N = 2d$, ta được $4d$ từ độ dài $2d$ với khoảng cách $d$, và @prop:cbd-plotkin-2d nói rằng không thể có nhiều hơn. Vậy $A_2(2d, d) = 4d$ mỗi khi tồn tại một ma trận Hadamard cấp $2d$. Với $N \ge 4$, số $d$ là số chẵn. Đây là dấu bằng mà @ex:cbd-plotkin-equality đã báo trước.

## Mã Hadamard

::: definition def:rmc-hadamard-code (Mã Hadamard)
Cho $m \ge 1$. **Mã Hadamard** số chiều $m$ là mã nhị phân gồm các từ $(a \cdot x)_{x \in \mathbb{F}_2^m}$ với mọi $a \in \mathbb{F}_2^m$.
:::

::: lean def:rmc-hadamard-code
:::

Các từ của nó là các hàng của $H_m$, viết bằng 0 và 1. Đó là một mã $[2^m, m, 2^{m-1}]$, và mọi từ khác không có trọng số $2^{m-1}$. Chữ cái tại $x = 0$ luôn bằng 0. Bỏ chữ cái này đi, với $m \ge 2$, ta được mã đơn hình của Chương 3, mã này đạt dấu bằng trong @thm:cbd-plotkin. Một số sách gọi $\operatorname{RM}(1, m)$ là mã Hadamard, mã này chứa cả các từ bù.

::: proposition prop:rmc-first-order-weights (Các trọng số của mã bậc 1)
Cho $m \ge 1$. Mã $\operatorname{RM}(1, m)$ gồm các từ của $a \cdot x + b$ với $a \in \mathbb{F}_2^m$ và $b \in \mathbb{F}_2$. Nó có một từ trọng số 0, một từ trọng số $2^m$, và $2^{m+1} - 2$ từ trọng số $2^{m-1}$.
:::

::: proof
Một đa thức rút gọn bậc nhiều nhất là 1 có dạng $a_1 x_1 + \dots + a_m x_m + b$. Với $a = 0$, từ là hằng, có trọng số 0 hoặc $2^m$. Giả sử $a_i = 1$. Các điểm chia thành các cặp $x, x + e_i$, và hai giá trị trong mỗi cặp khác nhau. Vậy trọng số là $2^{m-1}$.
:::

::: lean prop:rmc-first-order-weights
:::

Với $m = 5$, các số này là 1, 62 và 1. Các từ là các hàng của $H_m$ và $-H_m$, nên số từ là lớn nhất có thể với độ dài và khoảng cách này.

## Phép biến đổi

Cho $y$ là một từ nhận được. Để tìm từ gần nhất của $\operatorname{RM}(1, m)$, ta đếm số vị trí trùng nhau với mọi từ $a \cdot x$ cùng một lúc.

::: definition def:rmc-wht (Biến đổi Walsh-Hadamard)
Cho $F \colon \mathbb{F}_2^m \to \mathbb{R}$. [Biến đổi Walsh-Hadamard]{.idx} của $F$ là hàm $\widehat{F} \colon \mathbb{F}_2^m \to \mathbb{R}$ với
$$ \widehat{F}(a) = \sum_{x \in \mathbb{F}_2^m} F(x) (-1)^{a \cdot x} . $$ {#eq:rmc-wht}
:::

::: lean def:rmc-wht
:::

Nếu ta viết $F$ thành một cột gồm $2^m$ số thì $\widehat{F} = H_m F$. Ma trận $H_m$ đối xứng, nên $H_m^2 = 2^m I$. Vậy biến đổi của $\widehat{F}$ là $2^m F$, và tổng bình phương tăng lên $2^m$ lần:
$$ \sum_{a} \widehat{F}(a)^2 = F^{\mathsf T} H_m^{\mathsf T} H_m F = 2^m \sum_x F(x)^2 . $$ {#eq:rmc-parseval}

::: proposition prop:rmc-nearest-affine (Từ gần nhất)
Cho $y$ là một từ nhị phân độ dài $2^m$, và đặt $F(x) = (-1)^{y(x)}$. Khoảng cách từ $y$ tới từ của $a \cdot x + b$ là
$$ \tfrac{1}{2} \bigl( 2^m - (-1)^b \, \widehat{F}(a) \bigr) . $$ {#eq:rmc-nearest}
Vậy các từ gần nhất của $\operatorname{RM}(1, m)$ là các từ mà $|\widehat{F}(a)|$ lớn nhất, với $b = 0$ nếu $\widehat{F}(a) > 0$ và $b = 1$ nếu $\widehat{F}(a) < 0$.
:::

::: proof
Số $(-1)^b \widehat{F}(a)$ là tổng của $(-1)^{y(x) + a \cdot x + b}$ trên mọi $x$. Một vị trí mà hai từ trùng nhau đóng góp 1, còn một vị trí mà chúng khác nhau đóng góp $-1$. Nếu chúng khác nhau tại $D$ vị trí thì tổng bằng $2^m - 2D$. Giải ra $D$. Khoảng cách nhỏ nhất khi $(-1)^b \widehat{F}(a)$ lớn nhất. Theo @eq:rmc-parseval, không phải mọi $\widehat{F}(a)$ đều bằng 0, nên giá trị lớn nhất này là $\max |\widehat{F}(a)| > 0$.
:::

::: lean prop:rmc-nearest-affine
:::

Nếu giá trị lớn nhất của $|\widehat{F}(a)|$ đạt tại nhiều $a$ thì có nhiều từ gần nhất, và bộ giải mã phải chọn một từ.

## Phép biến đổi nhanh

Tính trực tiếp @eq:rmc-wht cần $2^m - 1$ phép cộng hoặc phép trừ cho mỗi $a$, nên tổng cộng là $2^m (2^m - 1)$ phép tính. Theo @eq:rmc-sylvester, ta có thể biến đổi hai nửa của $F$ trước rồi kết hợp chúng bằng thêm một tầng.

::: algorithm alg:rmc-fht (Biến đổi Walsh-Hadamard nhanh)
1. đầu vào: một danh sách $F$ gồm $2^m$ số
2. với $i = 1, \dots, m$:
3. | với mỗi điểm $x$ có $x_i = 0$: $(F(x), F(x + e_i)) \leftarrow (F(x) + F(x + e_i), \; F(x) - F(x + e_i))$
4. trả về $F$
:::

```go file=examples/D5/reedmuller/reedmuller.go region=fht
for h := 1; h < len(F); h *= 2 {
    for x := range F {
        if x&h == 0 {
            F[x], F[x+h] = F[x]+F[x+h], F[x]-F[x+h]
            count += 2
        }
    }
}
```

::: theorem thm:rmc-fht (Phép biến đổi nhanh) {lean="none: chứng minh cần một bất biến qua các vòng của phép biến đổi nhanh và một phép đếm số phép toán; chứng minh dài"}
Với một danh sách $F$ gồm $2^m$ số, @alg:rmc-fht trả về $\widehat{F}$. Thuật toán dùng $m 2^m$ phép cộng và phép trừ.
:::

::: proof
Bằng quy nạp theo $i$, sau lượt duyệt cho $x_i$, phần tử tại vị trí $(a_1, \dots, a_i, x_{i+1}, \dots, x_m)$ là
$$ \sum_{x_1, \dots, x_i \in \mathbb{F}_2} F(x_1, \dots, x_m) (-1)^{a_1 x_1 + \dots + a_i x_i} . $$
Trước lượt đầu tiên, đây là $F$. Trong lượt cho $x_i$, hai phần tử của một cặp có $x_i = 0$ và $x_i = 1$ và trùng nhau ở các tọa độ khác. Phần tử mới ứng với $a_i = 0$ là tổng của chúng, và ứng với $a_i = 1$ là hiệu của chúng. Đó là tổng theo $x_i$ với dấu $(-1)^{a_i x_i}$. Với $i = m$, phần tử tại $a$ là $\widehat{F}(a)$.

Mỗi lượt có $2^{m-1}$ cặp, mỗi cặp cần một phép cộng và một phép trừ. Vậy $m$ lượt cần $m 2^m$ phép tính.
:::

@fig:rmc-butterfly cho thấy ba lượt với $m = 3$. Phép biến đổi Fourier nhanh được xây dựng theo cùng cách đó.

::: figure fig:rmc-butterfly {fig=d5-rmc-butterfly width=0.95}
Phép biến đổi nhanh với $m = 3$. Mỗi tầng kết hợp các cặp phần tử. Một đường nét đứt đi vào với dấu trừ. Đầu vào là danh sách $(-1)^{y(x)}$ của từ $y = 00011110$.
:::

::: example ex:rmc-decode (Bảy lỗi trong $\operatorname{RM}(1, 5)$)
Gửi từ của $1 + x_1 + x_3$, và giả sử các chữ cái tại các điểm mang số $1, 6, 11, 14, 19, 24, 30$ bị sai. Phép biến đổi của từ nhận được cần $5 \cdot 32 = 160$ phép tính, so với $32 \cdot 31 = 992$ phép tính cho các tổng trực tiếp. Kết quả nằm trong @fig:rmc-decode. Giá trị tại $a = (1, 0, 1, 0, 0)$ là $-18$, và mọi giá trị khác nằm giữa $-10$ và 10. Vậy $b = 1$, và khoảng cách là $(32 - 18)/2 = 7$. Bộ giải mã trả về $x_1 + x_3 + 1$.

Khi có không quá 7 lỗi, giá trị tại $a$ đã gửi luôn có độ lớn ít nhất là $32 - 14 = 18$, còn các giá trị tại mọi điểm khác có độ lớn nhiều nhất là 14.
:::

::: figure fig:rmc-decode {fig=d5-rmc-decode width=1}
Phép biến đổi của từ nhận được trong @ex:rmc-decode tại 32 điểm $a$, được đánh số như trong @eq:rmc-order. Giá trị tại số 5 là $-18$. Dải tô bóng là khoảng từ $-14$ đến 14, nơi mọi giá trị khác phải nằm khi có 7 lỗi.
:::

Trạm mặt đất thực hiện các bước này bằng phần cứng. Cỗ máy cho phép biến đổi nhanh được gọi là máy Green, theo tên người thiết kế nó [@massey1992]. Bộ thu thực tế không quyết định từng bit trước. Nó dùng các giá trị tín hiệu đo được làm danh sách $F$.

## Một bit từ hai chữ cái

Để tìm một bit $a_i$ của thông điệp trong một từ mã Hadamard, hai chữ cái là đủ:
$$ a \cdot x + a \cdot (x + e_i) = a_i \quad \text{với mọi } x . $$ {#eq:rmc-two-letters}

::: proposition prop:rmc-local (Giải mã cục bộ bằng hai chữ cái)
Cho $m \ge 1$, $a \in \mathbb{F}_2^m$ và $0 \le \delta \le 1$. Cho $y$ khác từ $(a \cdot x)_x$ tại nhiều nhất $\delta 2^m$ vị trí. Chọn $x \in \mathbb{F}_2^m$ một cách đều. Khi đó $y(x) + y(x + e_i) = a_i$ với xác suất ít nhất là $1 - 2 \delta$.
:::

::: proof
Điểm $x$ có phân phối đều, nên $y(x)$ sai với xác suất nhiều nhất là $\delta$. Điểm $x + e_i$ cũng có phân phối đều, nên $y(x + e_i)$ sai với xác suất nhiều nhất là $\delta$. Hai biến cố này không độc lập, nhưng xác suất để một trong hai xảy ra nhiều nhất là tổng $2 \delta$. Nếu không biến cố nào xảy ra thì @eq:rmc-two-letters cho $a_i$.
:::

::: lean prop:rmc-local
:::

Với $\delta < 1/4$, cách này tốt hơn tung đồng xu, và ta có thể lặp lại nó rồi lấy đa số. Số chữ cái phải đọc không phụ thuộc vào $m$. Cái giá phải trả là tốc độ $m/2^m$.

## Sóng trên một nhóm {#sec:rmc-link-n8 link=N8}

N8 nghiên cứu cùng [[walsh-hadamard-transform|phép biến đổi]] này trên nhóm $\mathbb{F}_2^m$ và chứng minh @thm:rmc-fht bằng dạng khối của ma trận (@prop:fagr-walsh). Các dấu $(-1)^{a \cdot x}$ là các sóng của nhóm này.

## Dấu cân bằng {#sec:rmc-link-d4 link=D4}

D4 cũng gọi các ma trận này là [[hadamard-matrix|ma trận Hadamard]] (@def:dsc-hadamard). Ở đó chúng cho các họ tập mà với chúng, mọi cách tô hai màu đều không cân bằng. Việc mọi bội của 4 có phải là cấp của một ma trận như vậy hay không là một câu hỏi mở.

::: check chk:rmc-hadamard
1. Cho $y = 0010$ với $m = 2$. Tính biến đổi của $(-1)^y$. Từ $y$ có bao nhiêu từ gần nhất trong $\operatorname{RM}(1, 2)$?
2. Mã $\operatorname{RM}(1, 6)$ sửa được bao nhiêu lỗi, và khi đó $|\widehat{F}(a)|$ tại $a$ đã gửi ít nhất là bao nhiêu?
3. Một từ của mã Hadamard có 10% chữ cái sai. @prop:rmc-local nói gì?
:::
