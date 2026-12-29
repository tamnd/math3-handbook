---
title: "Biến đổi nhanh và nguyên lý bất định"
source: content/D9-boolean-functions/01-fourier-expansion/07-wcub-transform.md
source_hash: "88b3bad9"
translator: agent
reviewed_by: ""
---

Công thức $\hat{f}(S) = \mathbb{E}[f \chi_S]$ cần $2^n$ số hạng cho mỗi tập trong $2^n$ tập, nên cần tổng cộng khoảng $4^n$ phép toán. Một thứ tự làm việc tốt hơn chỉ cần $n 2^n$ phép toán. Nửa sau của mục này cho thấy rằng một hàm và các hệ số của nó không thể cùng có ít giá trị khác không.

## Biến đổi nhanh

Với một bảng các giá trị $v(x)$, mỗi điểm $x$ một giá trị, *biến đổi* của nó là bảng các số $\sum_x v(x) \chi_S(x)$, mỗi tập $S$ một số. Với $v = f$, biến đổi là bảng các số $2^n \hat{f}(S)$.

::: proposition prop:wcub-fast-transform (Biến đổi nhanh) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Từ $2^n$ giá trị của $f \colon \{-1, 1\}^n \to \mathbb{R}$, một chương trình có thể tính $2^n$ số $2^n \hat{f}(S)$ bằng $n 2^{n-1}$ phép cộng và $n 2^{n-1}$ phép trừ, tức là tổng cộng $n 2^n$ phép toán.
:::

::: proof
Kế hoạch: xử lý từng tọa độ một. Sau lượt $j$, $j$ tọa độ đầu đã trở thành một tập, còn các tọa độ khác vẫn là một điểm.

Với $0 \le j \le n$, một tập $S \subseteq [j]$ và một điểm $w \in \{-1, 1\}^{n-j}$, đặt

$$ a_j(S, w) = \sum_{u \in \{-1, 1\}^j} f(u, w) \, \chi_S(u) , $$

trong đó $(u, w)$ là điểm có $j$ tọa độ đầu là $u$ và $n - j$ tọa độ cuối là $w$. Khi đó $a_0(\emptyset, w) = f(w)$ là bảng các giá trị, và $a_n(S) = \sum_x f(x) \chi_S(x) = 2^n \hat{f}(S)$ là bảng mà ta muốn có.

Bây giờ cho $j \ge 1$, $S \subseteq [j-1]$ và $w \in \{-1, 1\}^{n-j}$. Tách $u \in \{-1, 1\}^j$ thành $(u', b)$ với $u' \in \{-1, 1\}^{j-1}$ và $b = u_j$. Khi đó $\chi_S(u) = \chi_S(u')$ và $\chi_{S \cup \{j\}}(u) = \chi_S(u') \, b$. Lấy tổng theo $u'$ trước, rồi theo $b \in \{1, -1\}$:

$$ \begin{aligned} a_j(S, w) &= a_{j-1}\big(S, (1, w)\big) + a_{j-1}\big(S, (-1, w)\big) , \\ a_j(S \cup \{j\}, w) &= a_{j-1}\big(S, (1, w)\big) - a_{j-1}\big(S, (-1, w)\big) . \end{aligned} $$

Vậy lượt $j$ thực hiện một phép cộng và một phép trừ cho mỗi cặp $(S, w)$ với $S \subseteq [j-1]$ và $w \in \{-1, 1\}^{n-j}$. Có $2^{j-1} \cdot 2^{n-j} = 2^{n-1}$ cặp như vậy. $n$ lượt thực hiện $n 2^{n-1}$ phép cộng và $n 2^{n-1}$ phép trừ.
:::

Các giá trị nguyên cho các ô nguyên trong mọi lượt, và chỉ phép chia cuối cùng cho $2^n$ mới tạo ra phân số. Biến đổi này cũng là nghịch đảo của chính nó, sai khác thừa số $2^n$. Trong cách mã hóa của @sec:wcub-restrictions, một điểm và một tập đều là các số từ $0$ đến $2^n - 1$, và $\chi_S(x)$ là lũy thừa của $-1$ với số mũ là số bit chung. Vậy $S$ và $x$ có thể đổi chỗ cho nhau, và biến đổi của bảng $2^n \hat{f}(S)$ là bảng $2^n f(x)$.

Chương trình trong examples/D9/walsh thực hiện các lượt tại chỗ. Trong lượt $r$, với bước `h` $= 2^{r-1}$, các ô `v[j]` và `v[j+h]` có các chỉ số chỉ khác nhau ở bit $r - 1$. Trước lượt này, bit đó là tọa độ $x_r$, với bit 0 ứng với $x_r = 1$. Sau lượt này, nó cho biết $r$ có thuộc tập hay không.

```go file=examples/D9/walsh/walsh.go region=transform
for h := 1; h < len(v); h *= 2 {
    for i := 0; i < len(v); i += 2 * h {
        for j := i; j < i+h; j++ {
            a, b := v[j], v[j+h]
            v[j], v[j+h] = a+b, a-b
        }
    }
}
```

::: example ex:wcub-transform-majority (Biến đổi nhanh của hàm đa số của ba bit)
Đánh số các điểm của $\{-1, 1\}^3$ từ $0$ đến $7$, với bit $j$ của số thứ tự bằng 1 khi $x_{j+1} = -1$. Các giá trị của $\mathrm{Maj}_3$ theo thứ tự này nằm ở hàng đầu của bảng. Mỗi lượt cộng và trừ các cặp ô có số thứ tự khác nhau ở đúng một bit. Đó là bit 0 trong lượt 1, bit 1 trong lượt 2 và bit 2 trong lượt 3.

| Ô | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
|---|---|---|---|---|---|---|---|---|
| Giá trị | $1$ | $1$ | $1$ | $-1$ | $1$ | $-1$ | $-1$ | $-1$ |
| Lượt 1 | $2$ | $0$ | $0$ | $2$ | $0$ | $2$ | $-2$ | $0$ |
| Lượt 2 | $2$ | $2$ | $2$ | $-2$ | $-2$ | $2$ | $2$ | $2$ |
| Lượt 3 | $0$ | $4$ | $4$ | $0$ | $4$ | $0$ | $0$ | $-4$ |

Chẳng hạn, lượt 1 biến cặp $(1, -1)$ ở các ô $2$ và $3$ thành $(0, 2)$. Sau lượt 3, ô $s$ chứa $8 \hat{f}(S)$ với $S$ là tập có số thứ tự $s$. Các ô $1$, $2$ và $4$ là các tập $\{1\}$, $\{2\}$ và $\{3\}$, với $\frac{4}{8}$, và ô $7$ là $\{1, 2, 3\}$, với $-\frac{4}{8}$. Ta lại được @eq:wcub-maj3, sau $3 \cdot 8 = 24$ phép toán. @fig:wcub-butterfly vẽ ba lượt này.
:::

::: figure fig:wcub-butterfly {fig=d9-wcub-butterfly width=0.95}
Biến đổi nhanh của @ex:wcub-transform-majority dưới dạng một mạng. Mỗi cột chứa tám ô sau một lượt, và hai đường nằm ngang cùng hai đường bắt chéo nối mỗi cặp: ô trên trở thành $a + b$ và ô dưới trở thành $a - b$. Các cặp của lượt $j$ khác nhau ở bit $j - 1$. Các số nhỏ ở bên trái là số thứ tự của các ô, và cột cuối chứa $8 \hat{f}(S)$.
:::

## Nguyên lý bất định

*Giá* của $f$ là tập $\operatorname{supp} f$ gồm các điểm mà tại đó $f$ khác $0$. Giá của $\hat{f}$ là tập $\operatorname{supp} \hat{f}$ gồm các tập $S$ có $\hat{f}(S) \ne 0$. Một đặc trưng có một tập trong giá của các hệ số và có tất cả $2^n$ điểm trong giá của các giá trị. Hàm chỉ thị của một điểm có dạng ngược lại: một điểm, và theo @eq:wcub-point thì có tất cả $2^n$ tập. Định lý sau nói rằng tích của hai kích thước này không bao giờ nhỏ hơn $2^n$.

::: theorem thm:wcub-uncertainty (Nguyên lý bất định trên hình lập phương Boole) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \mathbb{R}$ là một hàm khác $0$. Khi đó

$$ |\operatorname{supp} f| \cdot |\operatorname{supp} \hat{f}| \ge 2^n . $$
:::

Bất đẳng thức này là **nguyên lý bất định trên hình lập phương Boole**. Nó là một dạng rời rạc của một quy luật của biến đổi Fourier trên đường thẳng: một hàm và biến đổi của nó không thể cùng tập trung trên các tập nhỏ.

::: proof
Đặt $M = \max_x |f(x)|$. Vì $f \ne 0$, ta có $M > 0$. Ta chặn trên $M$ bằng các hệ số, và chặn trên $\lVert f \rVert_2$ bằng $M$.

Tại một điểm $x$ có $|f(x)| = M$, @thm:wcub-expansion và $|\chi_S(x)| = 1$ cho

$$ M = \Big| \sum_{S \in \operatorname{supp} \hat{f}} \hat{f}(S) \chi_S(x) \Big| \le \sum_{S \in \operatorname{supp} \hat{f}} |\hat{f}(S)| \le |\operatorname{supp} \hat{f}|^{1/2} \Big( \sum_S \hat{f}(S)^2 \Big)^{1/2} = |\operatorname{supp} \hat{f}|^{1/2} \, \lVert f \rVert_2 . $$

Bất đẳng thức thứ hai là bất đẳng thức Cauchy-Schwarz cho hai danh sách $(|\hat{f}(S)|)$ và $(1)$ trên giá, và bước cuối là @thm:wcub-parseval. Tiếp theo, $f^2$ bằng $0$ ở ngoài giá của $f$ và nhiều nhất là $M^2$ trên giá đó, nên

$$ \lVert f \rVert_2^2 = 2^{-n} \sum_{x \in \operatorname{supp} f} f(x)^2 \le \frac{|\operatorname{supp} f|}{2^n} \, M^2 . $$

Bình phương cận thứ nhất rồi thay cận thứ hai vào: $M^2 \le |\operatorname{supp} \hat{f}| \cdot |\operatorname{supp} f| \cdot 2^{-n} M^2$. Chia cho $M^2 > 0$.
:::

## Khi nào có dấu bằng

Một *hình lập phương con* là một tập có dạng $C = \{x : x_i = a_i \text{ với } i \in I\}$, với $I \subseteq [n]$ và các dấu cố định $a_i$. Nó có $2^{n - |I|}$ điểm. Hàm chỉ thị của nó là tích của các hàm chỉ thị của các điều kiện $x_i = a_i$:

$$ 1_C(x) = \prod_{i \in I} \frac{1 + a_i x_i}{2} = 2^{-|I|} \sum_{S \subseteq I} \Big( \prod_{i \in S} a_i \Big) \chi_S(x) . $$

Vậy $\operatorname{supp} \widehat{1_C}$ là tập gồm tất cả $2^{|I|}$ tập con của $I$, và $|\operatorname{supp} 1_C| \cdot |\operatorname{supp} \widehat{1_C}| = 2^{n - |I|} \cdot 2^{|I|} = 2^n$. Mỗi hình lập phương con đạt dấu bằng.

Tích của một đặc trưng với hàm chỉ thị của một hình lập phương con cũng đạt dấu bằng. Tích $\chi_T 1_C$ có cùng giá với $1_C$, và các hệ số của nó là các hệ số của $1_C$ được dời từ $S$ đến $S \triangle T$. @sec:wcub-group cho thấy rằng hàm chỉ thị của mỗi không gian con đạt dấu bằng, khi ta đã nhìn hình lập phương như một nhóm. Các bài tập tìm mọi trường hợp dấu bằng.

Định lý không nói gì về một hàm Boole, vì giá của nó là cả hình lập phương. Nhưng một hàm bằng $0$ trên phần lớn hình lập phương phải có nhiều hệ số khác không.

::: check chk:wcub-transform

1. Biến đổi nhanh thực hiện bao nhiêu phép cộng và phép trừ với $n = 10$? Công thức $\sum_x f(x) \chi_S(x)$ cần bao nhiêu phép cộng, nếu mỗi tổng trong $2^{10}$ tổng được tính riêng?
2. Áp dụng hai lượt của biến đổi nhanh cho các giá trị của $\mathrm{AND}_2$, theo thứ tự các điểm $0$, $1$, $2$, $3$. So sánh với @ex:wcub-and-two.
3. Cho $C = \{x \in \{-1, 1\}^4 : x_1 = 1, x_2 = -1\}$. Tìm $|\operatorname{supp} 1_C|$ và $|\operatorname{supp} \widehat{1_C}|$.
:::
