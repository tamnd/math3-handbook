---
title: "Phép thử của Blum, Luby và Rubinfeld"
source: content/D9-boolean-functions/05-testing-and-learning/02-tlrn-blr.md
source_hash: "53229056"
translator: agent
reviewed_by: ""
---

Lấy $\mathrm{Maj}_3$ và chọn ngẫu nhiên $x$ và $y$. Phép thử chấp nhận khi $\mathrm{Maj}_3(x) \, \mathrm{Maj}_3(y) \, \mathrm{Maj}_3(xy) = 1$. Đếm trên $64$ cặp, ta được $40$ cặp được chấp nhận, tức là xác suất $\frac{5}{8}$. Các hàm chẵn lẻ gần $\mathrm{Maj}_3$ nhất là ba hàm độc tài, và mỗi hàm này khác $\mathrm{Maj}_3$ tại $2$ trong $8$ điểm. Vậy phép thử bác bỏ với xác suất $\frac{3}{8}$, và khoảng cách tới hàm chẵn lẻ gần nhất là $\frac{1}{4}$. Mục này chỉ ra rằng xác suất bác bỏ luôn ít nhất bằng khoảng cách tới các hàm chẵn lẻ.

## Khoảng cách

::: definition def:tlrn-distance (Khoảng cách giữa hai hàm) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $f, g \colon \{-1, 1\}^n \to \{-1, 1\}$. *Khoảng cách* giữa $f$ và $g$ là

$$ \operatorname{dist}(f, g) = \Pr_x [f(x) \ne g(x)] , $$

tức là tỉ lệ các điểm mà tại đó hai hàm khác nhau. Với một tập khác rỗng $\mathcal{C}$ gồm các hàm như vậy, $\operatorname{dist}(f, \mathcal{C})$ là khoảng cách nhỏ nhất từ $f$ tới một phần tử của $\mathcal{C}$. Với $\varepsilon \ge 0$, hàm $f$ là *$\varepsilon$-gần* $g$ khi $\operatorname{dist}(f, g) \le \varepsilon$, và là *$\varepsilon$-xa* $g$ trong trường hợp còn lại. Các từ này cũng dùng cho $\mathcal{C}$.
:::

Khoảng cách là khoảng cách Hamming của hai bảng chia cho $2^n$. Nó thỏa bất đẳng thức tam giác, vì tại một điểm có $f \ne h$ thì $f \ne g$ hoặc $g \ne h$.

::: proposition prop:tlrn-distance (Hệ số và khoảng cách) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ và $S \subseteq [n]$. Khi đó

$$ \hat{f}(S) = 1 - 2 \operatorname{dist}(f, \chi_S) . $$ {#eq:tlrn-distance}

Vậy hàm chẵn lẻ gần $f$ nhất là một hàm $\chi_S$ có hệ số lớn nhất, và $\operatorname{dist}(f, \{\chi_S\}) = \frac{1}{2}(1 - \max_S \hat{f}(S))$.
:::

::: proof
Theo định nghĩa của hệ số, $\hat{f}(S) = \langle f, \chi_S \rangle$. Với hai hàm Boole, @prop:wcub-distance cho $\langle f, g \rangle = 1 - 2 \Pr[f \ne g]$. Lấy $g = \chi_S$. Khẳng định thứ hai suy ra từ đó, vì $1 - 2t$ giảm theo $t$.
:::

Công thức này cần các giá trị $-1$ và $1$. Với một hàm $f$ có các giá trị $0$ và $1$, trước tiên ta phải chuyển sang $1 - 2f$. Hàm $-\chi_S$ có $\operatorname{dist}(f, -\chi_S) = \frac{1}{2}(1 + \hat{f}(S))$. Vậy một hệ số âm có giá trị tuyệt đối lớn cho biết $f$ gần một hàm chẵn lẻ đổi dấu, và hàm này không phải là một hàm chẵn lẻ. Với $n = 1$, các hàm chẵn lẻ là $1$ và $x_1$, và các hàm chẵn lẻ đổi dấu là $-1$ và $-x_1$; bốn hàm này là tất cả các hàm của một bit.

## Phép thử

::: definition def:tlrn-blr (Phép thử của Blum, Luby và Rubinfeld) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
**Phép thử BLR** truy cập một hàm $f \colon \{-1, 1\}^n \to \{-1, 1\}$ qua các giá trị của nó. Nó chọn $x$ và $y$ độc lập và theo phân phối đều từ $\{-1, 1\}^n$, đọc $f(x)$, $f(y)$ và $f(xy)$, và chấp nhận khi $f(x) f(y) f(xy) = 1$. Trong trường hợp còn lại, nó bác bỏ.
:::

Lựa chọn ngẫu nhiên này dùng $2n$ bit ngẫu nhiên cân đối. Phép thử đặt $3$ câu hỏi, và ngoài các câu hỏi đó nó tính $xy$ bằng $n$ phép nhân dấu. Viết theo bit, trong đó dấu $-1$ ứng với bit $1$ và phép nhân trở thành phép cộng modulo $2$, phép thử kiểm tra $f(x) + f(y) = f(x + y)$. Một hàm chẵn lẻ là một ánh xạ tuyến tính từ $\mathbb{F}_2^n$ tới $\mathbb{F}_2$, nên phép thử này còn được gọi là phép thử tính tuyến tính.

::: lemma lem:tlrn-blr-acceptance (Xác suất chấp nhận của phép thử BLR) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Với mỗi $f \colon \{-1, 1\}^n \to \{-1, 1\}$,

$$ \Pr[\text{phép thử BLR chấp nhận } f] = \frac{1}{2} + \frac{1}{2} \sum_{S \subseteq [n]} \hat{f}(S)^3 . $$ {#eq:tlrn-blr-acceptance}
:::

::: proof
Tích $f(x) f(y) f(xy)$ bằng $1$ hoặc $-1$, nên hàm chỉ thị của việc chấp nhận là $\frac{1}{2}(1 + f(x) f(y) f(xy))$. Trung bình của nó là xác suất chấp nhận, và ta cần $\mathbb{E}_{x, y}[f(x) f(y) f(xy)]$. Cố định $x$ và lấy trung bình theo $y$ trước. Theo định nghĩa của tích chập (@def:wcub-convolution), $\mathbb{E}_y[f(y) f(xy)] = (f * f)(x)$. Vậy trung bình là $\mathbb{E}_x[f(x) (f * f)(x)] = \langle f, f * f \rangle$. Theo @prop:wcub-convolution, $f * f$ có các hệ số $\hat{f}(S)^2$. Sau đó đẳng thức Plancherel (@thm:wcub-parseval) cho $\langle f, f * f \rangle = \sum_S \hat{f}(S) \hat{f}(S)^2$.
:::

Với $\mathrm{Maj}_3$, các hệ số là $\frac{1}{2}$ tại ba tập một phần tử và $-\frac{1}{2}$ tại $\{1, 2, 3\}$. Vậy $\sum_S \hat{f}(S)^3 = \frac{3}{8} - \frac{1}{8} = \frac{1}{4}$, và xác suất chấp nhận là $\frac{1}{2} + \frac{1}{8} = \frac{5}{8}$, đúng như phép đếm đã cho. Hàm hằng $-1$ chỉ có một hệ số $\hat{f}(\emptyset) = -1$, và công thức cho $0$: tích của ba giá trị $-1$ luôn bằng $-1$. Chương trình trong examples/D9/learn đếm các cặp được chấp nhận với mọi hàm trên nhiều nhất là $3$ bit, và so sánh số đếm được với @eq:tlrn-blr-acceptance.

```go file=examples/D9/learn/learn.go region=blr
var acc int64
for x := range v {
    for y := range v {
        if v[x]*v[y]*v[x^y] == 1 {
            acc++
        }
    }
}
```

::: theorem thm:tlrn-blr (Blum, Luby và Rubinfeld) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ và $0 \le \delta \le 1$. Nếu phép thử BLR chấp nhận $f$ với xác suất ít nhất là $1 - \delta$, thì $f$ là $\delta$-gần một hàm chẵn lẻ $\chi_S$ nào đó. Nói cách khác,

$$ \Pr[\text{phép thử BLR bác bỏ } f] \ge \operatorname{dist}(f, \{\chi_S : S \subseteq [n]\}) . $$
:::

::: proof
Theo @lem:tlrn-blr-acceptance, $\sum_S \hat{f}(S)^3 \ge 1 - 2\delta$. Với mỗi $S$, $\hat{f}(S)^3 = \hat{f}(S) \cdot \hat{f}(S)^2 \le M \hat{f}(S)^2$, trong đó $M = \max_S \hat{f}(S)$, vì $\hat{f}(S)^2 \ge 0$. Cùng với đẳng thức Parseval $\sum_S \hat{f}(S)^2 = 1$,

$$ 1 - 2\delta \le \sum_S \hat{f}(S)^3 \le M \sum_S \hat{f}(S)^2 = M . $$

Lấy $S$ có $\hat{f}(S) = M$. Theo @prop:tlrn-distance, $\operatorname{dist}(f, \chi_S) = \frac{1}{2}(1 - M) \le \delta$.
:::

Chứng minh không cần chia trường hợp. Với $\delta \ge \frac{1}{2}$, khẳng định là yếu nhưng vẫn đúng. Cận này không chặt với các khoảng cách nhỏ: một hàm có khoảng cách $\eta$ tới một hàm chẵn lẻ bị bác bỏ với xác suất ít nhất là $3\eta - 6\eta^2$ (@exr:tlrn-pairwise). @fig:tlrn-cubes cho thấy vì sao chứng minh có tác dụng với một hàm gần một hàm chẵn lẻ. Tổng các bình phương bằng $1$, và các lập phương là các bình phương nhân với các hệ số. Chỉ có một hệ số lớn, nên chỉ có một lập phương lớn.

::: figure fig:tlrn-cubes {fig=d9-tlrn-cubes width=0.8}
Các hệ số của một hàm $f$ trên $5$ bit; hàm này trùng với $\chi_{\{1, 2\}}$, trừ tại bốn điểm. Mỗi cặp cột thuộc về một tập $S$, và các cặp được xếp theo $\hat{f}(S)$: cột nhạt là $\hat{f}(S)^2$ và cột đậm là $\hat{f}(S)^3$. Tập $\{1, 2\}$ có $\hat{f} = \frac{3}{4}$. Các hệ số khác có giá trị tuyệt đối nhiều nhất là $\frac{1}{4}$, nên lập phương của chúng nhỏ.
:::

## Thuật ngữ về phép thử

Một tính chất là một tập $\mathcal{P}$ gồm các hàm, ở đây là các hàm chẵn lẻ. Một bộ thử cho $\mathcal{P}$ với khoảng cách $\varepsilon$ đọc một vài giá trị của $f$, chọn một cách ngẫu nhiên, và chấp nhận mỗi phần tử của $\mathcal{P}$ với xác suất $1$. Nó bác bỏ mỗi hàm $\varepsilon$-xa $\mathcal{P}$ với xác suất ít nhất là $\frac{2}{3}$.

Phép thử BLR, lặp lại $\lceil \ln 3 / \varepsilon \rceil$ lần với $x$ và $y$ mới, là một bộ thử như vậy, và nó đọc $3 \lceil \ln 3 / \varepsilon \rceil$ giá trị (@exr:tlrn-repeat). Với $\varepsilon = 0.01$, đó là $110$ lần thử và $330$ giá trị, với mọi $n$.

::: check chk:tlrn-blr

1. Tính xác suất chấp nhận của $x_1 x_2$ và của $-x_1$ bằng @eq:tlrn-blr-acceptance.
2. Một hàm qua phép thử BLR với xác suất $0.9$. @thm:tlrn-blr nói gì về hàm đó?
3. Cho $f = \chi_{\{1\}}$ trên $2$ bit, với giá trị tại một điểm bị đổi. Tìm $\operatorname{dist}(f, \{\chi_S\})$ và hệ số lớn nhất.
:::
