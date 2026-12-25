---
title: Ý tưởng bootstrap
source: content/P2-statistics/09-bootstrap/02-boot-idea.md
source_hash: "26320510"
translator: agent
reviewed_by: ""
---

Cho $X_1, \dots, X_n$ là i.i.d. từ $F$ và cho $\hat\theta = s(X_1, \dots, X_n)$ là một thống kê. Phân phối mẫu của nó phụ thuộc vào $F$, mà ta không biết. Sai số chuẩn, độ chệch và các phân vị của $\hat\theta - \theta$ đều là phiếm hàm của $F$. Bootstrap ước lượng mỗi đại lượng đó bằng giá trị thế vào của nó: cùng đại lượng ấy được tính như thể dữ liệu đến từ $F_n$ (@fig:boot-two-worlds).

::: figure fig:boot-two-worlds {fig=p2-boot-two-worlds width=0.68}
Thế giới thực (trên) và thế giới bootstrap (dưới). Trong thế giới thực, một phân phối chưa biết $F$ cho ra mẫu và ước lượng $\hat\theta$. Trong thế giới bootstrap, phân phối thực nghiệm $F_n$ của dữ liệu đóng vai trò của $F$. Nó cho ra các mẫu bootstrap và các bản lặp $\hat\theta^*$, và ta có thể rút bao nhiêu tùy ý.
:::

## Mẫu bootstrap và phân phối bootstrap

Từ đây trở đi, dữ liệu $x_1, \dots, x_n$ được cố định. Ta viết $P^*$, $E^*$ và $\operatorname{Var}^*$ cho xác suất, kỳ vọng và phương sai của một lần rút từ $F_n$, khi biết dữ liệu.

::: definition def:boot-bootstrap-law (Mẫu bootstrap và phân phối bootstrap)
Một **mẫu bootstrap** là một mẫu $X_1^*, \dots, X_n^*$ i.i.d. từ $F_n$: mỗi $X_j^* = x_{J_j}$, trong đó $J_1, \dots, J_n$ độc lập và có phân phối đều trên $\{1, \dots, n\}$. Giá trị $\hat\theta^* = s(X_1^*, \dots, X_n^*)$ là một bản lặp bootstrap của $\hat\theta$. Phân phối của nó dưới $P^*$ là **phân phối bootstrap** của $\hat\theta$. Phương pháp **bootstrap** ước lượng một tính chất của phân phối mẫu của $\hat\theta$ bằng cùng tính chất đó của phân phối bootstrap.
:::

::: lean def:boot-bootstrap-law
:::

Một mẫu bootstrap còn được gọi là một mẫu lấy lại. Nó được xác định bởi các số đếm $M_i = \#\{j : J_j = i\}$, số bản sao của $x_i$. Vectơ $(M_1, \dots, M_n)$ có phân phối đa thức với $n$ phép thử và các xác suất $\frac1n$, nên một mẫu lấy lại với các số đếm $m_1, \dots, m_n$ có xác suất
$$ \frac{n!}{m_1! \cdots m_n!} \cdot \frac{1}{n^n} . $$ {#eq:boot-multinomial}

::: theorem thm:boot-distinct-resamples (Số mẫu lấy lại phân biệt)
Coi hai mẫu lấy lại là như nhau khi chúng có cùng các số đếm $(m_1, \dots, m_n)$. Khi đó có $\binom{2n - 1}{n}$ mẫu lấy lại phân biệt của $n$ điểm.
:::

::: proof
Một mẫu lấy lại là một vectơ các số nguyên $m_i \ge 0$ với $m_1 + \dots + m_n = n$. Viết nó thành một hàng gồm $n$ ngôi sao và $n - 1$ vạch: $m_1$ ngôi sao, một vạch, $m_2$ ngôi sao, một vạch, và cứ thế. Mỗi vectơ cho một hàng $2n - 1$ ký hiệu, và mỗi hàng có $n$ ngôi sao cho một vectơ. Một hàng được xác định bởi vị trí của $n$ ngôi sao trong $2n - 1$ vị trí, nên có $\binom{2n-1}{n}$ hàng.
:::

::: lean thm:boot-distinct-resamples
:::

Với $n = 3$ có 10 mẫu lấy lại phân biệt, với $n = 10$ có 92378, và với $n = 20$ có khoảng $6.9 \cdot 10^{10}$. Mẫu lấy lại có khả năng nhất là chính dữ liệu, với mọi số đếm bằng 1, nhưng ngay cả nó cũng có xác suất nhỏ: $\frac{n!}{n^n}$, bằng $0.00036$ khi $n = 10$.

::: example ex:boot-three-points (Mọi mẫu lấy lại của ba điểm)
Lấy dữ liệu 1, 2, 6, với $\bar x = 3$ và $\hat\sigma^2 = \frac{4 + 1 + 9}{3} = \frac{14}{3}$. Theo @eq:boot-multinomial, mẫu lấy lại 1, 2, 6 có xác suất $\frac{3!}{27} = \frac{6}{27}$. Một mẫu lấy lại với các số đếm 2, 1, 0 theo một thứ tự nào đó có xác suất $\frac{3}{27}$, và một mẫu lấy lại có một giá trị lặp ba lần có xác suất $\frac{1}{27}$. @fig:boot-exact-n3 cho thấy mười trung bình của các mẫu lấy lại. Phân phối bootstrap của $\bar x^*$ có trung bình
$$ E^* \bar X^* = \tfrac{1}{27}\big( 1 + 2 + 6 \big) + \tfrac{3}{27}\big( \tfrac43 + \tfrac53 + \tfrac83 + \tfrac{10}{3} + \tfrac{13}{3} + \tfrac{14}{3} \big) + \tfrac{6}{27} \cdot 3 = 3 $$
và phương sai $\frac{14}{9} = \frac{\hat\sigma^2}{3}$. Đây không phải là tình cờ: dưới $P^*$, các $X_j^*$ là i.i.d. với trung bình $\bar x$ và phương sai $\hat\sigma^2$, nên $E^* \bar X^* = \bar x$ và $\operatorname{Var}^* \bar X^* = \frac{\hat\sigma^2}{n}$ với mọi tập dữ liệu.
:::

::: figure fig:boot-exact-n3 {fig=p2-boot-exact-n3 width=0.68}
Phân phối bootstrap chính xác của trung bình của dữ liệu 1, 2, 6. Mỗi thanh là một trong 10 mẫu lấy lại phân biệt, được ghi nhãn bằng các giá trị của nó, đặt tại trung bình của nó, với chiều cao $27 P^*$.
:::

Vậy với trung bình, sai số chuẩn bootstrap là $\frac{\hat\sigma}{\sqrt n}$, giá trị thế vào của $\frac{\sigma}{\sqrt n}$ (@prop:boot-plug-in-variance). Với một thống kê như trung vị thì không có công thức, và số mẫu lấy lại quá lớn để liệt kê hết khi $n$ vượt quá khoảng 15.

## Xấp xỉ Monte Carlo

Ta xấp xỉ phân phối bootstrap bằng cách lấy mẫu từ nó, với [[monte-carlo-estimator|phương pháp Monte Carlo]] của P1 (@def:monte-carlo-estimator). Máy tính rút $B$ mẫu bootstrap độc lập và tính các bản lặp $\hat\theta_1^*, \dots, \hat\theta_B^*$. Biểu đồ tần số ghép nhóm của chúng xấp xỉ phân phối bootstrap, như trong @fig:boot-opening. Gói Go của chương này rút một mẫu lấy lại bằng một bộ sinh có hạt giống:

```go file=examples/P2/bootstrap/bootstrap.go region=resample
n := len(x)
xs := make([]float64, n)
for i := range xs {
    xs[i] = x[rng.IntN(n)]
}
return xs
```

Hàm `Replicates` gọi nó $B$ lần và áp dụng thống kê. Khi đó câu trả lời mang hai loại sai số. Sai số thống kê là chênh lệch giữa phân phối bootstrap và phân phối mẫu thật. Nó đến từ $F_n \ne F$, và chỉ có thêm dữ liệu mới làm giảm nó. Sai số Monte Carlo là chênh lệch giữa $B$ bản lặp và phân phối bootstrap. Nó đến từ $B < \infty$, và tính toán nhiều hơn sẽ làm giảm nó.

::: proposition prop:boot-mc-error (Hai loại sai số)
Cố định $x \in \mathbb{R}$. Cho $G_n(x) = P^*(\hat\theta^* - \hat\theta \le x)$, ước lượng bootstrap của $P(\hat\theta - \theta \le x)$, và cho $\hat G_B(x) = \frac1B \#\{b : \hat\theta_b^* - \hat\theta \le x\}$ là ước lượng Monte Carlo của nó. Khi biết dữ liệu,
$$ E\big(\hat G_B(x) \mid \text{dữ liệu}\big) = G_n(x) , \qquad \operatorname{Var}\big(\hat G_B(x) \mid \text{dữ liệu}\big) = \frac{G_n(x)(1 - G_n(x))}{B} \le \frac{1}{4B} . $$
Trên dữ liệu ngẫu nhiên, $\operatorname{Var} \hat G_B(x) = \operatorname{Var} G_n(x) + \frac1B E\big[G_n(x)(1 - G_n(x))\big]$.
:::

::: proof
Khi biết dữ liệu, các hàm chỉ thị $\mathbf{1}\{\hat\theta_b^* - \hat\theta \le x\}$ là các biến Bernoulli độc lập với tham số $G_n(x)$. Vậy $B \hat G_B(x)$ có phân phối nhị thức với $B$ phép thử, điều này cho kỳ vọng và phương sai có điều kiện, và $p(1 - p) \le \frac14$. Công thức phương sai toàn phần (@thm:total-variance) cho
$$ \operatorname{Var} \hat G_B(x) = E\big[\operatorname{Var}(\hat G_B(x) \mid \text{dữ liệu})\big] + \operatorname{Var}\big(E(\hat G_B(x) \mid \text{dữ liệu})\big) , $$
đó chính là công thức cuối.
:::

::: lean prop:boot-mc-error
:::

Số hạng thứ nhất không phụ thuộc vào $B$, và số hạng thứ hai giảm như $\frac1B$. Vậy một khi $B$ lớn so với $n$, lấy thêm mẫu lấy lại không giúp gì: sai số thống kê chiếm ưu thế.

::: pitfall pit:boot-no-new-data (Lấy mẫu lại không tạo ra dữ liệu mới)
Các mẫu bootstrap không chứa thông tin nào ngoài dữ liệu. Phân phối bootstrap của $\hat\theta^*$ có tâm gần $\hat\theta$, không gần $\theta$, nên trung bình của các bản lặp không phải là một ước lượng tốt hơn của $\theta$. Bootstrap ước lượng độ phân tán và hình dạng của sai số $\hat\theta - \theta$, không ước lượng giá trị của $\theta$.
:::

::: check chk:boot-idea
1. Một mẫu gồm 4 giá trị phân biệt có bao nhiêu mẫu lấy lại phân biệt? Xác suất của mẫu lấy lại trùng với dữ liệu là bao nhiêu?
2. Một mẫu lấy lại gồm 10 điểm có các số đếm $(2, 2, 1, 1, 1, 1, 1, 1, 0, 0)$. Xác suất của nó là bao nhiêu?
3. Khi biết dữ liệu, $B$ phải lớn bao nhiêu để độ lệch chuẩn Monte Carlo của $\hat G_B(x)$ không vượt quá 0.005 với mọi $x$?
:::
