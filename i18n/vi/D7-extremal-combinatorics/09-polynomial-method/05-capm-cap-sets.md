---
title: "Các tập mũ đều nhỏ"
source: content/D7-extremal-combinatorics/09-polynomial-method/05-capm-cap-sets.md
source_hash: "7cbd50e2"
translator: agent
reviewed_by: ""
---

## Một đa thức nhận ra các đường thẳng

Cho $x, y, z \in \mathbb{F}_3^n$. Trong $\mathbb{F}_3$, số $1 - t^2$ bằng 1 với $t = 0$ và bằng 0 với $t = \pm 1$. Vậy đa thức
$$ T(x, y, z) = \prod_{i=1}^{n} \big( 1 - (x_i + y_i + z_i)^2 \big) $$ {#eq:capm-line-polynomial}
của $3n$ biến bằng 1 nếu $x + y + z = 0$, và bằng 0 nếu không. Trên một tập mũ $A$, phương trình $x + y + z = 0$ chỉ đúng với $x = y = z$, theo @eq:capm-all-equal, và khi đó nó quả thật đúng, vì $3x = 0$. Vậy trên $A \times A \times A$, hàm $T$ khác 0 đúng trên đường chéo. Theo @lem:capm-diagonal, hạng lát của hàm này là $\lvert A \rvert$.

Ta còn phải viết $T$ thành tổng của ít lát. Cách làm đã thấy được với $n = 1$.

::: example ex:capm-one-coordinate (Một tọa độ)
Ta khai triển, với $-2 = 1$ trong $\mathbb{F}_3$:
$$ 1 - (x + y + z)^2 = (1 - y^2 - z^2 + yz) + (xz - x^2) + xy . $$
Biểu thức trong ngoặc thứ nhất không chứa $x$, biểu thức trong ngoặc thứ hai không chứa $y$, và số hạng cuối cùng không chứa $z$. Vậy đây là tổng của ba lát với $u$ là hàm hằng 1. Tại sao làm được như vậy? Mỗi đơn thức có bậc toàn phần không vượt quá 2 theo ba biến. Vậy ít nhất một trong ba biến không có mặt.
:::

Với $n$ tọa độ, ta dùng cùng lập luận đó với các bậc.

::: lemma lem:capm-low-degree (Bậc thấp cho ít lát)
Cho $F$ là một trường, $n \ge 1$, $d \ge 1$ và $D \ge 0$. Cho $P$ là một đa thức trên $F$ của $3n$ biến $x_i, y_i, z_i$ có bậc toàn phần không vượt quá $D$, trong đó mỗi biến chỉ có số mũ không vượt quá $d$. Gọi $N$ là số đơn thức $x_1^{\alpha_1} \cdots x_n^{\alpha_n}$ với mọi $\alpha_i \le d$ và $\alpha_1 + \dots + \alpha_n \le \frac D3$. Khi đó trên mọi tập hữu hạn $A, B, C \subseteq F^n$, hàm $P : A \times B \times C \to F$ có hạng lát không vượt quá $3N$.
:::

::: proof
Ta viết $x^{\alpha} = x_1^{\alpha_1} \cdots x_n^{\alpha_n}$ và $\lvert \alpha \rvert = \alpha_1 + \dots + \alpha_n$. Mỗi đơn thức của $P$ có dạng $x^{\alpha} y^{\beta} z^{\gamma}$ với $\lvert \alpha \rvert + \lvert \beta \rvert + \lvert \gamma \rvert \le D$. Vậy ít nhất một trong ba số $\lvert \alpha \rvert$, $\lvert \beta \rvert$, $\lvert \gamma \rvert$ không vượt quá $\frac D3$. Ta xếp đơn thức vào nhóm thứ nhất nếu $\lvert \alpha \rvert \le \frac D3$, nếu không thì vào nhóm thứ hai nếu $\lvert \beta \rvert \le \frac D3$, và nếu cả hai đều không đúng thì vào nhóm thứ ba, trong đó $\lvert \gamma \rvert \le \frac D3$.

Trong nhóm thứ nhất, ta gom các đơn thức có cùng $\alpha$. Ta được $\sum_{\alpha} x^{\alpha} g_{\alpha}(y, z)$ với không quá $N$ giá trị khác nhau của $\alpha$, tức là một tổng của không quá $N$ lát. Tương tự, mỗi nhóm trong hai nhóm còn lại là tổng của không quá $N$ lát.
:::

@fig:capm-monomials cho thấy một đơn thức với ba khối số mũ của nó. Với $T$, ta có $d = 2$ và $D = 2n$. Thật vậy, mỗi thừa số của @eq:capm-line-polynomial có bậc 2, và biến $x_i$ chỉ có mặt trong một thừa số.

::: figure fig:capm-monomials {fig=d7-capm-monomials width=1}
Một đơn thức của $T(x, y, z)$ với $n = 6$: số ở hàng $x$ và cột $i$ là số mũ của $x_i$, và tương tự với $y$ và $z$. Bậc toàn phần là $5 + 3 + 4 = 12 = 2n$. Hàng được tô có bậc $3 \le \frac{2n}{3} = 4$, nên đơn thức này có thể được xếp vào nhóm của $y$.
:::

## Định lý Ellenberg-Gijswijt

Gọi $M(n)$ là số đơn thức của $n$ biến với các số mũ không vượt quá 2 và bậc toàn phần không vượt quá $\frac{2n}{3}$:
$$ M(n) = \# \Big\{ \alpha \in \{0, 1, 2\}^n : \alpha_1 + \dots + \alpha_n \le \frac{2n}{3} \Big\} . $$ {#eq:capm-mn}
Số $n$ không nhất thiết chia hết cho 3. Bậc là một số nguyên, nên điều kiện này có nghĩa là bậc không vượt quá $\lfloor \frac{2n}{3} \rfloor$.

::: theorem thm:capm-ellenberg-gijswijt (Ellenberg-Gijswijt)
Cho $n \ge 1$, và cho $A \subseteq \mathbb{F}_3^n$ là một tập mũ. Khi đó
$$ \lvert A \rvert \le 3 M(n) \le 3 \cdot 2.7552^n . $$
:::

::: proof
*Bất đẳng thức thứ nhất.* Như ta đã thấy, hàm $T$ của @eq:capm-line-polynomial trên $A \times A \times A$ có hạng lát $\lvert A \rvert$. Theo @lem:capm-low-degree với $d = 2$ và $D = 2n$, hạng lát của hàm này không vượt quá $3 M(n)$.

*Bất đẳng thức thứ hai.* Cho $0 < u \le 1$. Nếu $\lvert \alpha \rvert \le \frac{2n}{3}$, thì $u^{\lvert \alpha \rvert} \ge u^{2n/3}$. Vậy
$$ M(n) \, u^{2n/3} \le \sum_{\alpha \in \{0, 1, 2\}^n} u^{\lvert \alpha \rvert} = (1 + u + u^2)^n , \qquad \text{do đó} \qquad M(n) \le \Big( \frac{1 + u + u^2}{u^{2/3}} \Big)^n . $$ {#eq:capm-chernoff}
Ta chọn $u = t^3$ với $t = \frac{21}{25} = 0.84$. Khi đó $u^{2/3} = t^2 = 0.7056$, và
$$ 1 + t^3 + t^6 = 1.944002031616 < 1.94406912 = 2.7552 \cdot 0.7056 . $$
Đây là các số thập phân đúng, không làm tròn. Vậy $\frac{1 + u + u^2}{u^{2/3}} < 2.7552$, và $M(n) \le 2.7552^n$ với mọi $n \ge 1$.
:::

Bước thứ hai là một cận kiểu Chernoff (@fig:capm-distribution). Bậc trung bình của tất cả $3^n$ đơn thức là $n$. Cận $\frac{2n}{3}$ nhỏ hơn trung bình một tỉ lệ cố định, nên tỉ lệ các đơn thức có bậc thấp như vậy giảm theo hàm mũ khi $n$ tăng.

::: figure fig:capm-distribution {fig=d7-capm-distribution width=1}
Số đơn thức bậc $k$ của 12 biến với các số mũ không vượt quá 2, tính theo nghìn. Đây là các hệ số của $(1 + t + t^2)^{12}$. Các cột tô đặc với $k \le 8$ có tổng $M(12) = 57\,720$. Tổng này là $10.9$ phần trăm của tất cả $3^{12} = 531\,441$ đơn thức.
:::

Cách chọn $u$ tốt nhất trong @eq:capm-chernoff cho cơ số $\frac 38 (207 + 33 \sqrt{33})^{1/3} = 2.75510\ldots$ (@exr:capm-optimum). Trong @sec:capm-constructions, ta sẽ thấy rằng có thể bỏ thừa số 3, nên $c(n) \le 2.7552^n$ với mọi $n$.

::: example ex:capm-small-n (Khi nào cận này cho ta thông tin?)
Với $n$ nhỏ, các số là:

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $3M(n)$ | 3 | 9 | 30 | 45 | 153 | 504 | 822 | 2781 | 9183 | 15579 |
| $3^n$ | 3 | 9 | 27 | 81 | 243 | 729 | 2187 | 6561 | 19683 | 59049 |

Với $n = 2$, các đơn thức có bậc không vượt quá $\lfloor \frac 43 \rfloor = 1$ là $1$, $x_1$ và $x_2$, nên $M(2) = 3$. Với $n \le 3$, cận $3M(n)$ không nhỏ hơn $3^n$. Từ $n = 4$ trở đi, cận này cho ta thông tin: $45 < 81$. Giá trị đúng khi đó là $c(4) = 20$.
:::

@fig:capm-growth so sánh cận này với các giá trị đã biết. Các bước tăng của $3M(n)$ không đều, vì $\lfloor \frac{2n}{3} \rfloor$ không tăng khi đi từ $n = 3q$ đến $n = 3q + 1$.

::: figure fig:capm-growth {fig=d7-capm-growth width=1}
Số điểm trên thang lôgarit. Các đường thẳng: tất cả $3^n$ điểm, và $2^n$ điểm có các tọa độ 0 và 1. Các điểm rỗng: cận $3M(n)$. Các điểm tô đặc: các giá trị lớn nhất $c(n) = 2, 4, 9, 20, 45, 112$ với $n \le 6$.
:::

## Bổ đề của Croot, Lev và Pach

Bước đầu tiên đi tới cận này là một bổ đề về ma trận, trong một bài báo về nhóm $\mathbb{Z}_4^n$ [@crootlevpach2017]. Bổ đề có hai biến thay vì ba, và chứng minh của nó là chứng minh của @lem:capm-low-degree với một nửa thay cho một phần ba.

::: lemma lem:capm-croot-lev-pach (Bổ đề Croot-Lev-Pach)
Cho $F$ là một trường, $n \ge 1$, $d \ge 1$ và $D \ge 0$. Cho $P$ là một đa thức trên $F$ của $n$ biến có bậc toàn phần không vượt quá $D$ và mọi số mũ không vượt quá $d$. Gọi $N$ là số các $\alpha \in \{0, 1, \dots, d\}^n$ với $\lvert \alpha \rvert \le \frac D2$. Khi đó với mỗi tập hữu hạn $A \subseteq F^n$, ma trận có các phần tử $P(a + b)$ với $a, b \in A$ có hạng không vượt quá $2N$.
:::

::: proof
Ta khai triển $P(x + y)$ theo $2n$ biến $x_i$ và $y_i$. Mỗi đơn thức có dạng $x^{\beta} y^{\gamma}$, trong đó $\beta_i + \gamma_i \le d$ với mọi $i$ và $\lvert \beta \rvert + \lvert \gamma \rvert \le D$. Vậy $\lvert \beta \rvert \le \frac D2$ hoặc $\lvert \gamma \rvert \le \frac D2$. Ta gom các đơn thức loại thứ nhất theo $\beta$ và các đơn thức còn lại theo $\gamma$. Ta được một tổng của không quá $2N$ tích $u(x) \, g(y)$.
:::

Đây là **bổ đề Croot-Lev-Pach** (Croot-Lev-Pach lemma). J. Ellenberg và D. Gijswijt dùng bổ đề này như sau [@ellenberggijswijt2017]. Nếu $P(a + b) = 0$ với mọi $a \ne b$ trong $A$, thì ma trận là ma trận đường chéo. Vậy $P(2a) \ne 0$ với không quá $2N$ điểm $a \in A$. Với một tập mũ $A$, các tổng $a + b$ với $a \ne b$ không thuộc $-A$. Hai tác giả lấy một đa thức $P$ bậc thấp bằng 0 ngoài $-A$ và khác 0 tại nhiều điểm của tập này. Chứng minh bằng hạng lát không cần chọn đa thức như vậy.

Croot, Lev và Pach chứng minh: với $n \ge 1$, một tập $A \subseteq \mathbb{Z}_4^n$ không có ba điểm khác nhau $x, y, z$ với $x + z = 2y$ có không quá $4^{\gamma n}$ điểm, với một hằng số $\gamma < 0.927$. Ở đây $4^{0.927} < 3.62$. Ta phát biểu kết quả này mà không chứng minh. Không có trường nào có nhóm cộng là $\mathbb{Z}_4$, nên chứng minh trước hết phải chuyển sang $\mathbb{F}_2^n$.

::: pitfall pit:capm-size-of-field (Điều gì phụ thuộc vào số nguyên tố 3)
Phương trình $x + y + z = 0$ chỉ mô tả các đường thẳng khi $p = 3$. Với một số nguyên tố $p \ge 5$, ba điểm lập thành cấp số cộng thỏa mãn $x - 2y + z = 0$, và đa thức là $\prod_i \big( 1 - (x_i - 2y_i + z_i)^{p-1} \big)$ với các số mũ không vượt quá $p - 1$ và bậc toàn phần $(p-1)n$. Phương pháp vẫn dùng được, với một cách đếm đơn thức khác (@exr:capm-field-five). Trong $\mathbb{F}_2^n$, phương trình $x + y = 2z = 0$ đã cho ngay $x = y$, và câu hỏi không còn nội dung.
:::

::: check chk:capm-cap-sets
1. Tính $M(4)$ bằng các hệ số của $(1 + t + t^2)^4 = 1 + 4t + 10t^2 + \dots$, và kiểm tra rằng $3M(4) = 45$.
2. Chứng minh của @thm:capm-ellenberg-gijswijt dùng giả thiết $A$ là một tập mũ, chứ không chỉ là một tập bất kỳ, ở chỗ nào?
3. Bất đẳng thức thứ hai của định lý cho cận nào với $n = 10$, và cận đó cách $3M(10)$ bao xa?
:::
