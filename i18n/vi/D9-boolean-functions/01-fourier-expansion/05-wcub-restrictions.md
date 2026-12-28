---
title: "Trung bình, tích chập và hạn chế"
source: content/D9-boolean-functions/01-fourier-expansion/05-wcub-restrictions.md
source_hash: "77a71acd"
translator: agent
reviewed_by: ""
---

Ba phép toán trên các hàm xuất hiện trong mọi chương sau: lấy trung bình theo một số tọa độ, lấy trung bình theo các phép tịnh tiến, và cố định một số tọa độ. Mỗi phép toán tác động lên các hệ số Fourier theo một cách ngắn gọn.

## Tích chập

::: definition def:wcub-convolution (Tích chập trên hình lập phương Boole) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Với $f, g \colon \{-1, 1\}^n \to \mathbb{R}$, **tích chập trên hình lập phương Boole** $f \ast g$ là hàm

$$ (f \ast g)(x) = \mathbb{E}_y\big[ f(y) \, g(x y) \big] , $$

trong đó $y$ là một điểm ngẫu nhiên đều.
:::

Điểm $xy$ chạy khắp hình lập phương khi $y$ chạy khắp hình lập phương, vì $y \mapsto xy$ là một song ánh với nghịch đảo $z \mapsto xz$. Vậy $f \ast g = g \ast f$: đặt $z = xy$, khi đó $y = xz$, và $(f \ast g)(x) = \mathbb{E}_z[f(xz) g(z)]$.

::: proposition prop:wcub-convolution (Các hệ số của một tích chập) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Với mọi $f, g \colon \{-1, 1\}^n \to \mathbb{R}$ và $S \subseteq [n]$, $\widehat{f \ast g}(S) = \hat{f}(S) \, \hat{g}(S)$.
:::

::: proof
Với hai điểm $x$ và $y$ độc lập và có phân phối đều, điểm $z = xy$ có phân phối đều và độc lập với $y$. Thật vậy, với $y$ cố định, ánh xạ $x \mapsto xy$ là một song ánh của hình lập phương. Ngoài ra $x = yz$, và $\chi_S(yz) = \chi_S(y) \chi_S(z)$, vì mỗi $\chi_S$ là một tích các tọa độ. Vậy

$$ \widehat{f \ast g}(S) = \mathbb{E}_x \mathbb{E}_y\big[ f(y) g(xy) \chi_S(x) \big] = \mathbb{E}_y \mathbb{E}_z\big[ f(y) \chi_S(y) \, g(z) \chi_S(z) \big] = \hat{f}(S) \, \hat{g}(S) , $$

trong đó bước cuối dùng tính độc lập của $y$ và $z$.
:::

Hai trường hợp đặc biệt rất có ích. Thứ nhất, $f \ast \chi_S = \hat{f}(S) \chi_S$, vì $\chi_S$ có hệ số duy nhất khác không là 1 tại $S$. Thứ hai, tại điểm $\boldsymbol{1} = (1, \dots, 1)$ ta được $(f \ast g)(\boldsymbol{1}) = \mathbb{E}[f g] = \langle f, g \rangle$. Với một hàm Boole $f$, giá trị $(f \ast f)(x) = \mathbb{E}_y[f(y) f(xy)]$ là $1 - 2 \Pr_y[f(y) \ne f(xy)]$. Chương 5 dựng một phép thử cho các đặc trưng từ số này.

## Trung bình theo một số tọa độ

Với một tập $I \subseteq [n]$ và một hàm $f$, cho $\mathbb{E}_I f$ là hàm

$$ (\mathbb{E}_I f)(x) = \mathbb{E}_{y}\big[ f(x') \big] , \qquad x'_i = y_i \text{ với } i \in I , \quad x'_i = x_i \text{ với } i \notin I , $$

với $y$ có phân phối đều. Nó thay các tọa độ trong $I$ bằng các dấu ngẫu nhiên mới rồi lấy trung bình. Với một tọa độ, ta viết $\mathbb{E}_i = \mathbb{E}_{\{i\}}$, nên $(\mathbb{E}_i f)(x) = \frac{1}{2} \big( f(x^{i \to 1}) + f(x^{i \to -1}) \big)$.

::: proposition prop:wcub-averaging (Trung bình theo $I$ bỏ đi các tập giao với $I$) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Với $f \colon \{-1, 1\}^n \to \mathbb{R}$ và $I \subseteq [n]$,

$$ \mathbb{E}_I f = \sum_{S \cap I = \emptyset} \hat{f}(S) \, \chi_S . $$
:::

::: proof
Ánh xạ $f \mapsto \mathbb{E}_I f$ là tuyến tính, nên theo @thm:wcub-expansion chỉ cần tìm $\mathbb{E}_I \chi_S$. Viết $\chi_S(x') = \chi_{S \setminus I}(x) \prod_{i \in S \cap I} y_i$, vì $x'$ trùng với $x$ ở ngoài $I$ và trùng với $y$ trên $I$. Thừa số thứ nhất không phụ thuộc vào $y$. Theo @lem:wcub-characters, trung bình của thừa số thứ hai là $1$ nếu $S \cap I = \emptyset$ và là $0$ trong trường hợp ngược lại. Vậy $\mathbb{E}_I \chi_S = \chi_S$ khi $S \cap I = \emptyset$, và $\mathbb{E}_I \chi_S = 0$ trong trường hợp ngược lại.
:::

Vậy $\mathbb{E}_I f$ không phụ thuộc vào các tọa độ trong $I$. Với $I = [n]$, mệnh đề nói rằng $\mathbb{E}_{[n]} f$ là hằng số $\hat{f}(\emptyset) = \mathbb{E}[f]$.

## Hạn chế

Cho $J \subseteq [n]$ là một tập các tọa độ *tự do*, và cho $\bar{J} = [n] \setminus J$ là tập các tọa độ còn lại. Một điểm của hình lập phương là một cặp $(y, z)$ với $y \in \{-1, 1\}^J$ và $z \in \{-1, 1\}^{\bar{J}}$. Với một $z$ cố định, *hạn chế* $f_z \colon \{-1, 1\}^J \to \mathbb{R}$ là hàm $f_z(y) = f(y, z)$. Nó là một hàm trên một hình lập phương nhỏ hơn, nên nó có các hệ số riêng $\hat{f}_z(S)$ với $S \subseteq J$. Khi $z$ là một điểm ngẫu nhiên đều của $\{-1, 1\}^{\bar{J}}$, hàm $f_z$ là một **hạn chế ngẫu nhiên** của $f$.

::: proposition prop:wcub-restriction (Các hệ số của một hạn chế) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \mathbb{R}$, cho $J \subseteq [n]$, và cho $S \subseteq J$. Với mỗi $z \in \{-1, 1\}^{\bar{J}}$,

$$ \hat{f}_z(S) = \sum_{T \subseteq \bar{J}} \hat{f}(S \cup T) \, \chi_T(z) . $$ {#eq:wcub-restriction}

Với $z$ ngẫu nhiên đều,

$$ \mathbb{E}_z\big[ \hat{f}_z(S) \big] = \hat{f}(S) , \qquad \mathbb{E}_z\big[ \hat{f}_z(S)^2 \big] = \sum_{T \subseteq \bar{J}} \hat{f}(S \cup T)^2 . $$
:::

::: proof
Kế hoạch: tách mỗi tập của khai triển thành phần nằm trong $J$ và phần nằm ngoài $J$. Sau đó đọc kết quả một lần như một hàm của $y$ và một lần như một hàm của $z$.

Mỗi $U \subseteq [n]$ là $S \cup T$ với $S = U \cap J$ và $T = U \cap \bar{J}$, và $\chi_U(y, z) = \chi_S(y) \chi_T(z)$. Vậy khai triển của $f$ cho

$$ f_z(y) = \sum_{S \subseteq J} \Big( \sum_{T \subseteq \bar{J}} \hat{f}(S \cup T) \chi_T(z) \Big) \chi_S(y) . $$

Đây là một đa thức đa tuyến tính của $y$. Theo tính duy nhất trong @thm:wcub-expansion, các tổng bên trong là các hệ số $\hat{f}_z(S)$. Điều này chứng minh @eq:wcub-restriction.

Bây giờ cố định $S$ và xem $g(z) = \hat{f}_z(S)$ như một hàm trên $\{-1, 1\}^{\bar{J}}$. Theo @eq:wcub-restriction và tính duy nhất của khai triển, $g$ có các hệ số $\hat{g}(T) = \hat{f}(S \cup T)$. Khi đó $\mathbb{E}[g] = \hat{g}(\emptyset) = \hat{f}(S)$ theo @prop:wcub-mean-variance, và $\mathbb{E}[g^2] = \sum_T \hat{f}(S \cup T)^2$ theo @thm:wcub-parseval.
:::

Với $S = \emptyset$, công thức thứ nhất nói rằng $\mathbb{E}_z[\mathbb{E}[f_z]] = \mathbb{E}[f]$, trung bình của các trung bình trên các mảnh. Công thức thứ hai nói rằng, tính trung bình, một hạn chế ngẫu nhiên giữ lại trọng lượng của mọi tập có phần giao với $J$ đúng bằng $S$.

::: example ex:wcub-selector (Bit thứ nhất chọn)
Cho $f(x) = x_2$ khi $x_1 = 1$ và $f(x) = x_3$ khi $x_1 = -1$. Với các thừa số $\frac{1 + x_1}{2}$ và $\frac{1 - x_1}{2}$, là các hàm chỉ thị của $x_1 = 1$ và $x_1 = -1$,

$$ f(x) = \frac{1 + x_1}{2} x_2 + \frac{1 - x_1}{2} x_3 = \frac{1}{2} x_2 + \frac{1}{2} x_3 + \frac{1}{2} x_1 x_2 - \frac{1}{2} x_1 x_3 . $$

Lấy $J = \{2, 3\}$, nên $z$ là giá trị của $x_1$. Theo @eq:wcub-restriction, $\hat{f}_z(\{2\}) = \hat{f}(\{2\}) + \hat{f}(\{1, 2\}) z = \frac{1 + z}{2}$ và $\hat{f}_z(\{3\}) = \frac{1 - z}{2}$, còn các hệ số tại $\emptyset$ và $\{2, 3\}$ là $0$. Với $z = 1$ hạn chế là $x_2$, và với $z = -1$ hạn chế là $x_3$, đúng như định nghĩa của $f$. Trung bình của $\hat{f}_z(\{2\})^2$ theo $z$ là $\frac{1}{2}(1 + 0) = \frac{1}{2}$, và $\hat{f}(\{2\})^2 + \hat{f}(\{1, 2\})^2 = \frac{1}{4} + \frac{1}{4}$ cho cùng kết quả. @fig:wcub-restriction cho thấy hai mặt này.
:::

::: figure fig:wcub-restriction {fig=d9-wcub-restriction width=0.85}
Hàm của @ex:wcub-selector trên hình lập phương $\{-1, 1\}^3$, cắt thành hai mặt $x_1 = 1$ và $x_1 = -1$. Mỗi đỉnh ghi dấu của $x_2$ và $x_3$, và một đỉnh tô kín có giá trị $-1$. Trên mặt $x_1 = 1$ hàm này là $x_2$, và trên mặt $x_1 = -1$ nó là $x_3$. Phía dưới mỗi mặt là khai triển của hạn chế trên mặt đó.
:::

Chương trình trong examples/D9/walsh lưu một điểm dưới dạng một số có bit $j$ bằng 1 khi $x_{j+1} = -1$, và lưu một tập các tọa độ theo cùng cách đó. Bảng `v` chứa các giá trị của $f$ theo thứ tự này. Tập `fixed` là $\bar{J}$, `z` chứa các dấu cố định, và `free` liệt kê các tọa độ tự do. Với mỗi điểm `y` của hình lập phương nhỏ, vòng lặp dựng điểm của hình lập phương lớn và đọc giá trị của $f$ tại đó.

```go file=examples/D9/walsh/walsh.go region=restriction
r := make([]int64, 1<<len(free))
for y := range r {
    x := z & fixed
    for i, j := range free {
        if y&(1<<i) != 0 {
            x |= 1 << j
        }
    }
    r[y] = v[x]
}
```

::: check chk:wcub-restrictions

1. Tính $\mathrm{Maj}_3 \ast \mathrm{Maj}_3$ từ các hệ số.
2. Tìm $\mathbb{E}_{\{3\}} \mathrm{Maj}_3$ dưới dạng một đa thức, và cho biết các giá trị của nó.
3. Cố định $x_3 = -1$ trong $\mathrm{Maj}_3$. Hàm nào của $x_1$ và $x_2$ còn lại? Kiểm tra các hệ số của nó bằng @eq:wcub-restriction.
:::
