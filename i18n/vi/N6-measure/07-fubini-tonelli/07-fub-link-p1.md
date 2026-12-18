---
title: "Liên kết: tính độc lập và tích vô hạn"
source: content/N6-measure/07-fubini-tonelli/07-fub-link-p1.md
source_hash: "50f89c60"
translator: agent
reviewed_by: ""
---

P1 đã dùng các dãy biến ngẫu nhiên độc lập từ chương thứ hai của nó trở đi, và đã hứa rằng chúng tồn tại. Mục này dựng chúng trên $[0, 1)$ với độ đo Lebesgue, từ các chữ số nhị phân của một số. Các chương sau không phụ thuộc vào mục này.

## Tính độc lập như một tích {#sec:fub-probability link=P1}

### Phân phối đồng thời của các biến độc lập

Cho $X_1, \dots, X_n$ là các biến ngẫu nhiên với các phân phối $\mu_1, \dots, \mu_n$ (@def:distribution). Phân phối của vectơ ngẫu nhiên $(X_1, \dots, X_n)$ (@def:random-vector) là độ đo $B \mapsto \mathbb{P}((X_1, \dots, X_n) \in B)$ trên $\mathcal{B}(\mathbb{R}^n)$. Theo @def:independent-random-variables, các biến độc lập đúng khi phân phối này cho mỗi hộp $B_1 \times \cdots \times B_n$ của các tập Borel giá trị $\mu_1(B_1) \cdots \mu_n(B_n)$. Độ đo tích $\mu_1 \otimes \cdots \otimes \mu_n$, dựng từng thừa số một, cũng làm như vậy. Các hộp này tạo thành một π-hệ sinh ra $\mathcal{B}(\mathbb{R}^n)$ (@prop:fub-borel-plane). Vậy theo @thm:salg-uniqueness, $X_1, \dots, X_n$ độc lập khi và chỉ khi phân phối đồng thời của chúng là $\mu_1 \otimes \cdots \otimes \mu_n$.

Khi đó các định lý Tonelli và Fubini tính được kỳ vọng. Với $X$ và $Y$ độc lập và các hàm Borel $g, h \ge 0$, phép đổi biến của @prop:lint-translation và định lý Tonelli cho
$$ \mathbb{E}[g(X) h(Y)] = \int\!\!\int g(x) h(y) \, d\mu_X(x) \, d\mu_Y(y) = \mathbb{E}[g(X)] \, \mathbb{E}[h(Y)] . $$
Đây lại là @thm:expectation-product-independent, với một chứng minh không cần các hàm làm tròn như trong P1.

### Các chữ số nhị phân độc lập

Với $x \in [0, 1)$, cho $d_k(x) = \lfloor 2^k x \rfloor - 2 \lfloor 2^{k-1} x \rfloor$ là chữ số nhị phân thứ $k$ của nó, sao cho $x = \sum_k d_k(x) 2^{-k}$. Đây là khai triển không kết thúc bằng $1, 1, 1, \dots$. @fig:fub-binary-digits vẽ ba chữ số đầu.

::: figure fig:fub-binary-digits {fig=n6-fub-binary-digits width=0.95}
Các chữ số $d_1$, $d_2$ và $d_3$ như các hàm trên $[0, 1)$. Chữ số $d_k$ lần lượt bằng $0$ và $1$ trên các khoảng có độ dài $2^{-k}$. Tập mà $d_1 = a_1$, $d_2 = a_2$ và $d_3 = a_3$ là một khoảng có độ dài $\frac18$, với mỗi cách chọn ba chữ số.
:::

::: theorem thm:fub-binary-digits (Các chữ số là những đồng xu cân đối)
Theo độ đo Lebesgue $m$ trên $[0, 1)$, các chữ số $d_1, d_2, \dots$ là các biến ngẫu nhiên độc lập, và $m\{d_k = 1\} = \frac12$ với mọi $k$.
:::

::: proof
Với các chữ số $a_1, \dots, a_n \in \{0, 1\}$, tập $\{d_1 = a_1, \dots, d_n = a_n\}$ là khoảng $[s, s + 2^{-n})$ với $s = \sum_{k \le n} a_k 2^{-k}$. Vậy độ đo của nó là $2^{-n}$. Cộng theo các chữ số $a_k$ mà ta không cố định, ta được $m\{d_k = a\} = \frac12$, và với mọi $k_1 < \dots < k_j \le n$
$$ m\{d_{k_1} = a_{k_1}, \dots, d_{k_j} = a_{k_j}\} = 2^{n - j} \cdot 2^{-n} = 2^{-j} = \prod_{i \le j} m\{d_{k_i} = a_{k_i}\} . $$
Với các biến nhận giá trị trong $\{0, 1\}$, đây chính là tính độc lập.
:::

Vậy độ đo Lebesgue trên $[0, 1)$ là một mô hình của việc tung một đồng xu cân đối vô hạn lần. Ánh xạ $x \mapsto (d_1(x), d_2(x), \dots)$ mang $m$ tới xác suất của @thm:cp-coin-tossing với $p = \frac12$.

### Vô hạn biến độc lập

Để có nhiều số đều từ một số, hãy chia các chữ số của nó. Mỗi $r \ge 1$ viết được đúng một cách dưới dạng $r = 2^i (2j + 1)$ với một cặp $i, j \ge 0$. Giao chữ số $d_r$ cho số $U_i$, làm chữ số thứ $j + 1$ của nó:
$$ U_i = \sum_{j \ge 0} d_{2^i (2j + 1)} \, 2^{-(j + 1)}, \qquad i = 0, 1, 2, \dots $$
Vậy $U_0$ nhận các chữ số $d_1, d_3, d_5, \dots$, $U_1$ nhận $d_2, d_6, d_{10}, \dots$, và $U_2$ nhận $d_4, d_{12}, d_{20}, \dots$.

::: algorithm alg:fub-digits (Các số đều độc lập từ các chữ số của một số)
1. cho các chữ số $d_1, d_2, \dots$, một số $k$ kết quả và một số $b$ chữ số cho mỗi kết quả
2. với $i = 0, \dots, k - 1$
3. | đặt $U_i = \sum_{j < b} d_{2^i (2j + 1)} 2^{-(j + 1)}$
4. trả về $U_0, \dots, U_{k-1}$
:::

```go file=examples/N6/fubini/fubini.go region=digits
u := make([]float64, k)
for i := 0; i < k; i++ {
    w := 0.5
    for j := 0; j < b; j++ {
        r := (1 << i) * (2*j + 1) // the digit d_r goes to U_i
        u[i] += float64(d[r-1]) * w
        w /= 2
    }
}
return u
```

Các bài kiểm thử của gói kiểm tra rằng mỗi chữ số được dùng nhiều nhất một lần. Trên $20\,000$ dòng chữ số ngẫu nhiên, chúng còn kiểm tra rằng $U_0, \dots, U_3$ có trung bình cách $\frac12$ không quá $0.01$, mômen bậc hai cách $\frac13$ không quá $0.01$, và hệ số tương quan dưới $0.03$.

::: proposition prop:fub-independent-sequences
Cho $F_1, F_2, \dots$ là các hàm phân phối. Trên $([0, 1), \mathcal{B}, m)$ có các biến ngẫu nhiên độc lập $X_1, X_2, \dots$ sao cho $X_i$ có hàm phân phối $F_i$.
:::

::: proof
Mỗi $U_i$ là giới hạn của các hàm bậc thang, nên nó đo được. Cố định $n$ và các khoảng dyadic $I_0, \dots, I_n$ có độ dài $2^{-b}$. Ngoài một tập không, $U_i \in I_i$ nói chính xác $b$ chữ số đầu của $U_i$ nhận những giá trị nào. Tập không là nơi các chữ số của một $U_i$ nào đó kết thúc bằng $1, 1, 1, \dots$. Đây là $n + 1$ điều kiện trên $(n + 1) b$ chữ số khác nhau. Theo @thm:fub-binary-digits,
$$ m\{U_0 \in I_0, \dots, U_n \in I_n\} = 2^{-(n + 1) b} = m(I_0) \cdots m(I_n) . $$
Các hộp $I_0 \times \cdots \times I_n$ của các khoảng dyadic, cùng với tập rỗng, tạo thành một π-hệ sinh ra các tập Borel của $[0, 1)^{n+1}$. Vậy theo @thm:salg-uniqueness phân phối đồng thời của $U_0, \dots, U_n$ là $m \otimes \cdots \otimes m$. Mỗi $U_i$ có phân phối đều, và $U_0, U_1, \dots$ độc lập. Cuối cùng, cho $G_i$ là hàm phân vị của $F_i$, và đặt $X_i = G_i(U_{i-1})$, với $X_i = 0$ trên tập không mà ở đó $U_{i-1} \notin (0, 1)$. Khi đó $X_i$ có phân phối $F_i$ theo @prop:omeas-quantile. Các $X_i$ độc lập, vì $\{X_i \in B\} = \{U_{i-1} \in G_i^{-1}(B)\}$ và $G_i^{-1}(B)$ là một tập Borel.
:::

Cho mỗi $F_i$ là hàm phân phối của một đồng xu với $\mathbb{P}(1) = p$. Ánh xạ $x \mapsto (X_1(x), X_2(x), \dots)$ mang $m$ tới một xác suất trên $\{0, 1\}^{\mathbb{N}_{\ge 1}}$ với các giá trị của @thm:cp-coin-tossing. Vậy mô hình tung đồng xu vô hạn lần tồn tại với mỗi $p$. Tính duy nhất của nó suy ra từ @thm:salg-uniqueness, vì các tập $[a_1 \dots a_n]$ cùng với tập rỗng tạo thành một π-hệ.

### Công thức đuôi

::: proposition prop:fub-tail-formula
Cho $X \ge 0$ là một biến ngẫu nhiên. Khi đó, trong $[0, \infty]$,
$$ \mathbb{E}[X] = \int_0^\infty \mathbb{P}(X > t) \, dt . $$
:::

::: proof
Đây là công thức bánh nhiều tầng @eq:fub-layer-cake cho độ đo hữu hạn $\mathbb{P}$.
:::

Chương 6 đã chứng minh phần 1 của @prop:tail-formula. Bây giờ phần 2 đúng với mọi $X \ge 0$, dù có mật độ hay không.

::: check chk:fub-link-p1
1. Những chữ số nào của $x$ tạo thành $U_3$? Tìm ba chữ số đầu.
2. Cho $x = 0.1011\,0110\ldots$ trong hệ nhị phân. Tìm hai chữ số đầu của $U_0$ và của $U_1$.
3. Cho $X$ có phân phối đều trên $\{1, 2, 3\}$. Kiểm tra @prop:fub-tail-formula.
:::
