---
title: "Lời giải"
source: content/D9-boolean-functions/01-fourier-expansion/solutions.md
source_hash: "8cc99996"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wcub-opening

1. Tại $(-1, -1, 1)$, giá trị là $\frac{1}{2}(-1 - 1 + 1 - 1) = -1$. Tại $(-1, -1, -1)$, giá trị là $\frac{1}{2}(-3 + 1) = -1$. Cả hai đều phù hợp với hàm đa số.
2. Đó là hàm chẵn lẻ: nó bằng $-1$ đúng khi một số lẻ các dấu bằng $-1$. Nó chỉ bằng $\mathrm{Maj}_3$ tại $(1, 1, 1)$ và $(-1, -1, -1)$, tức là tại 2 trong 8 đầu vào.
3. Đa thức $x_1$. Nó có một hệ số $1$, nên tổng các bình phương là $1$.
:::

::: answer chk:wcub-cube

1. $\mathrm{OR}_3$ chỉ bằng $1$ tại $(1, 1, 1)$, nên $\mathbb{E}[\mathrm{OR}_3] = \frac{1 - 7}{8} = -\frac{3}{4}$ và $\Pr[\mathrm{OR}_3(x) = -1] = \frac{7}{8}$.
2. Tại các điểm $(1, 1)$, $(1, -1)$, $(-1, 1)$, $(-1, -1)$, các tích $fg$ là $1, -1, -1, 1$, có trung bình $0$. Hai hàm khác nhau tại 2 trong 4 điểm, và $1 - 2 \cdot \frac{1}{2} = 0$.
3. Không. Theo các dấu, $x_1 x_2$ đi từ $1$ tại $(-1, -1)$ đến $-1$ tại $(1, -1)$. Theo các bit, nó là tổng modulo 2, đi từ $1$ tại $(1, 0)$ đến $0$ tại $(1, 1)$. Vậy nó không tăng trong cách mã hóa nào.
:::

::: answer chk:wcub-expansion

1. $\chi_{\{1, 2\}} \chi_{\{2, 3\}} = \chi_{\{1, 3\}} = x_1 x_3$, có trung bình $0$.
2. $x_2 + 3 x_1 x_2$, có bậc 2.
3. $\frac{1 + x_1}{2} \cdot \frac{1 + x_2}{2} = \frac{1}{4} + \frac{1}{4} x_1 + \frac{1}{4} x_2 + \frac{1}{4} x_1 x_2$.
:::

::: answer chk:wcub-parseval

1. $\operatorname{Var}(f) = 1 - \frac{1}{4} = \frac{3}{4}$. Từ $\mathbb{E}[f] = 1 - 2 \Pr[f = -1] = \frac{1}{2}$ ta được $\Pr[f = -1] = \frac{1}{4}$, tức là 2 trong 8 điểm.
2. Không. Số $2^n \hat{f}(S) = \sum_x f(x) \chi_S(x)$ là một số nguyên, nên $\hat{f}(S)$ là số hữu tỉ, còn $\frac{1}{\sqrt{3}}$ thì không.
3. $\operatorname{Cov}(x_1, \mathrm{Maj}_5) = \widehat{\mathrm{Maj}_5}(\{1\}) = \frac{3}{8}$, và $W^{\le 1}[\mathrm{Maj}_5] = 0 + 5 \cdot \frac{9}{64} = \frac{45}{64}$.
:::

::: answer chk:wcub-restrictions

1. Các hệ số là bình phương các hệ số của $\mathrm{Maj}_3$, nên $\mathrm{Maj}_3 \ast \mathrm{Maj}_3 = \frac{1}{4}(x_1 + x_2 + x_3) + \frac{1}{4} x_1 x_2 x_3$.
2. $\mathbb{E}_{\{3\}} \mathrm{Maj}_3 = \frac{1}{2} x_1 + \frac{1}{2} x_2$. Nó bằng $1$ tại $(1, 1)$, bằng $-1$ tại $(-1, -1)$ và bằng $0$ tại hai điểm còn lại.
3. Đa số của $x_1$, $x_2$ và $-1$ chỉ bằng $1$ khi $x_1 = x_2 = 1$, nên đó là $\mathrm{OR}_2$. Với $z = -1$, @eq:wcub-restriction cho $\hat{f}_z(\emptyset) = 0 - \frac{1}{2} = -\frac{1}{2}$, $\hat{f}_z(\{1\}) = \frac{1}{2} + 0 = \frac{1}{2}$, $\hat{f}_z(\{2\}) = \frac{1}{2}$ và $\hat{f}_z(\{1, 2\}) = 0 + \frac{1}{2} = \frac{1}{2}$. Vậy $\mathrm{OR}_2 = -\frac{1}{2} + \frac{1}{2} x_1 + \frac{1}{2} x_2 + \frac{1}{2} x_1 x_2$.
:::

::: answer chk:wcub-catalogue

1. Với $-x_2$: $W^1 = 1$ và mọi trọng lượng khác bằng $0$. Với $\chi_{[n]}$: $W^n = 1$ và mọi trọng lượng khác bằng $0$.
2. Ở đây $m = 3$, $k = 1$ và $j = 0$, nên giá trị là $\frac{1}{1} \cdot \frac{\binom{6}{3}}{2^6} = \frac{20}{64} = \frac{5}{16}$, như trong bảng.
3. Có. Bốn hệ số của nó là $\pm \frac{1}{2} = \pm 2^{-2/2}$. Nó là $\mathrm{IP}_2$.
:::

::: answer chk:wcub-transform

1. $10 \cdot 2^9 = 5120$ phép cộng và $5120$ phép trừ, tức là $10\,240$ phép toán. Mỗi tổng trong $1024$ tổng có $1024$ số hạng và cần $1023$ phép cộng, nên công thức cần $1024 \cdot 1023 = 1\,047\,552$ phép cộng.
2. Các giá trị là $1, 1, 1, -1$. Lượt 1 cho $2, 0, 0, 2$, và lượt 2 cho $2, 2, 2, -2$. Chia cho $4$, ta được $\frac{1}{2}, \frac{1}{2}, \frac{1}{2}, -\frac{1}{2}$ tại $\emptyset$, $\{1\}$, $\{2\}$, $\{1, 2\}$, như trong @ex:wcub-and-two.
3. $|C| = 4$. Theo công thức cho các hình lập phương con, $\widehat{1_C}$ khác không đúng tại 4 tập con của $\{1, 2\}$. Tích là $16 = 2^4$.
:::

::: answer chk:wcub-group

1. $H$ là tập các từ có một số chẵn chữ số một. Nó chứa $000$, và tổng của hai từ như vậy có một số chẵn chữ số một. Một từ $s$ có $s \cdot 110 = s \cdot 101 = 0$ thì có $s_1 = s_2 = s_3$. Vậy $H^{\perp} = \{000, 111\}$, và $4 \cdot 2 = 8$.
2. Công thức cho $\hat{f}(\emptyset) + \hat{f}(\{1, 2, 3\}) = 0 - \frac{1}{2} = -\frac{1}{2}$. Theo các dấu, $H$ gồm $(1, 1, 1)$, $(1, -1, -1)$, $(-1, 1, -1)$ và $(-1, -1, 1)$, với các giá trị $1, -1, -1, -1$ và trung bình $-\frac{1}{2}$.
3. Chứng minh của @prop:wcub-homomorphisms cho $S = \{1, 3\}$, nên $\varphi = \chi_{\{1, 3\}}$, tức là $\varphi(x) = x_1 x_3$.
:::

## Bài tập

::: solution exr:wcub-or-two
Theo @eq:wcub-point, $\mathrm{OR}_2 = -1 + 2 \cdot 1_{\{(1, 1)\}} = -1 + \frac{(1 + x_1)(1 + x_2)}{2} = -\frac{1}{2} + \frac{1}{2} x_1 + \frac{1}{2} x_2 + \frac{1}{2} x_1 x_2$.

Hàm $x \mapsto -\mathrm{AND}_n(-x)$ chỉ bằng $1$ khi $-x = (-1, \dots, -1)$, tức là tại $x = (1, \dots, 1)$. Vậy nó là $\mathrm{OR}_n$. Vì $\chi_S(-x) = (-1)^{|S|} \chi_S(x)$ và $-x$ có phân phối đều, $\widehat{\mathrm{OR}_n}(S) = -(-1)^{|S|} \widehat{\mathrm{AND}_n}(S)$. Cùng với @eq:wcub-and, điều này cho $\widehat{\mathrm{OR}_n}(\emptyset) = 2^{1-n} - 1$ và $\widehat{\mathrm{OR}_n}(S) = 2^{1-n}$ với $S \ne \emptyset$. Với $n = 2$, đây là khai triển ở trên.
:::

::: solution exr:wcub-all-equal
$E = 1_{\{a\}} + 1_{\{-a\}}$ với $a = (1, 1, 1)$. Chỉ các điểm $a$ và $-a$ đóng góp vào trung bình $\mathbb{E}[E \chi_S]$, nên các hệ số là $\frac{1}{8}(\chi_S(a) + \chi_S(-a)) = \frac{1}{8}(1 + (-1)^{|S|})$. Số này là $\frac{1}{4}$ với $|S|$ chẵn và là $0$ với $|S|$ lẻ, nên

$$ E = \frac{1}{4} + \frac{1}{4}(x_1 x_2 + x_1 x_3 + x_2 x_3) . $$

Hàm Boole cần tìm là $1 - 2E = \frac{1}{2} - \frac{1}{2}(x_1 x_2 + x_1 x_3 + x_2 x_3)$. Tại $(1, 1, 1)$ nó bằng $\frac{1}{2} - \frac{3}{2} = -1$, và tại $(1, 1, -1)$ nó bằng $\frac{1}{2} + \frac{1}{2} = 1$.
:::

::: solution exr:wcub-reflection
Điểm $y = -x$ có phân phối đều khi $x$ có phân phối đều, và $\chi_S(-y) = (-1)^{|S|} \chi_S(y)$. Vậy $\hat{g}(S) = \mathbb{E}_x[f(-x) \chi_S(x)] = \mathbb{E}_y[f(y) \chi_S(-y)] = (-1)^{|S|} \hat{f}(S)$.
:::

::: solution exr:wcub-four-means
Trung bình là hệ số tại $\emptyset$, và phương sai là tổng các bình phương còn lại.

1. Trung bình $3$, phương sai $2^2 + 1^2 = 5$.
2. Trung bình $\frac{1}{2}$, phương sai $3 \cdot \frac{1}{4} = \frac{3}{4}$.
3. Trung bình $0$, phương sai $4 \cdot \frac{1}{4} = 1$.
4. Hàm chỉ thị là $\frac{1}{4}(1 + x_1)(1 + x_2)$, nên trung bình là $\frac{1}{4}$ và phương sai là $3 \cdot \frac{1}{16} = \frac{3}{16}$. Điều này phù hợp với $p(1 - p)$ với $p = \frac{1}{4}$.
:::

::: solution exr:wcub-odd
Theo @exr:wcub-reflection, các hệ số của $f(-x)$ là $(-1)^{|S|} \hat{f}(S)$. Nếu $f$ là hàm lẻ, tính duy nhất trong @thm:wcub-expansion cho $(-1)^{|S|} \hat{f}(S) = -\hat{f}(S)$, nên $\hat{f}(S) = 0$ với $|S|$ chẵn. Nếu $f$ là hàm chẵn, thì $(-1)^{|S|} \hat{f}(S) = \hat{f}(S)$, nên $\hat{f}(S) = 0$ với $|S|$ lẻ. Ngược lại, nếu $\hat{f}(S) = 0$ với mọi $|S|$ chẵn, thì $(-1)^{|S|} \hat{f}(S) = -\hat{f}(S)$ với mọi $S$. Vậy $f(-x)$ và $-f(x)$ có cùng các hệ số, và chúng là cùng một hàm.
:::

::: solution exr:wcub-point-indicator
$\widehat{1_{\{a\}}}(S) = \mathbb{E}[1_{\{a\}} \chi_S] = 2^{-n} \chi_S(a)$, vì chỉ điểm $a$ đóng góp. Khai triển là $1_{\{a\}}(x) = 2^{-n} \sum_S \chi_S(a) \chi_S(x)$. Nhân với $2^n$.
:::

::: solution exr:wcub-address
Với một địa chỉ $a \in \{-1, 1\}^2$, hàm chỉ thị của $x = a$ là $\frac{1}{4}(1 + a_1 x_1)(1 + a_2 x_2) = \frac{1}{4} \sum_{T \subseteq \{1, 2\}} \chi_T(a) \chi_T(x)$. Hàm địa chỉ là $\sum_a 1_{\{a\}}(x) \, y_a$, nên

$$ \mathrm{Addr}(x, y) = \sum_{a} \sum_{T \subseteq \{1, 2\}} \frac{\chi_T(a)}{4} \, \chi_T(x) \, y_a . $$

Mỗi số hạng chứa một đặc trưng, trên tập $T$ cùng với tọa độ dữ liệu $y_a$. Các cặp $(a, T)$ khác nhau cho các tập khác nhau, nên theo tính duy nhất của khai triển, đây là các hệ số: có $4 \cdot 4 = 16$ hệ số, mỗi hệ số là $\pm \frac{1}{4}$. Bình phương của chúng có tổng $\frac{16}{16} = 1$, như đẳng thức Parseval đòi hỏi. Tập của cặp $(a, T)$ có $|T| + 1$ phần tử. Với mỗi $a$ có một $T$ có kích thước 0, hai $T$ có kích thước 1 và một $T$ có kích thước 2. Vậy $W^1 = \frac{4}{16} = \frac{1}{4}$, $W^2 = \frac{8}{16} = \frac{1}{2}$ và $W^3 = \frac{1}{4}$, còn các trọng lượng khác bằng $0$.
:::

::: solution exr:wcub-majority-nine
Dòng `w := walsh.Weights(walsh.Coefficients(walsh.Values(9, walsh.Majority(9))))` cho các trọng lượng chẵn bằng $0$ và

$$ \begin{aligned} W^1 &= \tfrac{11025}{16384} \approx 0.6729 , & W^3 &= \tfrac{525}{4096} \approx 0.1282 , & W^5 &= \tfrac{567}{8192} \approx 0.0692 , \\ W^7 &= \tfrac{225}{4096} \approx 0.0549 , & W^9 &= \tfrac{1225}{16384} \approx 0.0748 . \end{aligned} $$

Phép thử `TestMajorityNine` kiểm tra các giá trị này. Trọng lượng $W^1 \approx 0.6729$ lớn hơn $2 / \pi \approx 0.6366$, và hơn không đến $0.04$.
:::

::: solution exr:wcub-one-coefficient
Theo @thm:wcub-parseval, $\sum_T \hat{f}(T)^2 = \mathbb{E}[f^2] = 1$ với một hàm Boole $f$. Nếu $\hat{f}(S)^2 = 1$, thì mọi hệ số khác bằng $0$, và $f = \hat{f}(S) \chi_S = \pm \chi_S$. Nếu các giá trị không phải là các giá trị Boole thì lập luận này hỏng: $1 + x_1$ có $\hat{f}(\emptyset) = 1$ và $\hat{f}(\{1\}) = 1$, và nó nhận các giá trị $2$ và $0$.
:::

::: solution exr:wcub-change-coordinates
Theo định nghĩa, $\hat{g}(s) = 2^{-n} \sum_a f(Aa) (-1)^{s \cdot a}$. Đặt $b = Aa$. Vì $A$ khả nghịch, $b$ chạy khắp $\mathbb{F}_2^n$ khi $a$ chạy khắp $\mathbb{F}_2^n$, và $a = A^{-1} b$. Ngoài ra $s \cdot A^{-1} b = (A^{-1})^{\mathsf{T}} s \cdot b$. Vậy $\hat{g}(s) = 2^{-n} \sum_b f(b) (-1)^{((A^{-1})^{\mathsf{T}} s) \cdot b} = \hat{f}((A^{-1})^{\mathsf{T}} s)$.

Vậy $g$ có cùng các hệ số như $f$, nhưng ở các tập khác, và các trọng lượng $W^k$ có thể thay đổi. Với $n = 2$, $f(a) = (-1)^{a_1}$ và $A$ có các hàng $(1, 1)$ và $(0, 1)$, ta được $g(a) = (-1)^{a_1 + a_2} = \chi_{\{1, 2\}}$. Trọng lượng chuyển từ mức 1 sang mức 2.
:::

::: solution exr:wcub-large-coefficient
Theo @thm:wcub-parseval, $2^n$ số $\hat{f}(S)^2$ có tổng bằng $1$, nên số lớn nhất ít nhất là $2^{-n}$. Nếu số lớn nhất đúng bằng $2^{-n}$, thì tất cả các số đều không quá $2^{-n}$ và có tổng bằng $1$, nên tất cả đều bằng $2^{-n}$, và $f$ là hàm bent. Một hàm bent có $\max_S |\hat{f}(S)| = 2^{-n/2}$ theo định nghĩa.
:::

::: solution exr:wcub-bent-count
Chương trình chạy qua $2^{16}$ bảng giá trị và giữ lại những bảng mà biến đổi chỉ có các ô $\pm 4$, tức là các ô có bình phương $16$.

```go file=examples/D9/walsh/walsh_test.go region=bentcount
count := 0
v := make([]int64, 16)
for m := range 1 << 16 {
    for x := range v {
        v[x] = 1 - 2*int64(m>>x&1)
    }
    Transform(v)
    bent := true
    for _, a := range v {
        bent = bent && a*a == 16
    }
    if bent {
        count++
    }
}
```

Nó tìm được 896 hàm bent trên 4 bit; phép thử `TestBentFourBits` kiểm tra số này. Trên 2 bit, nó tìm được 8 hàm. Đó là các hàm có một số lẻ giá trị $-1$. Thật vậy, một tổng của bốn dấu là $\pm 2$ đúng khi một số lẻ trong các dấu đó bằng $-1$, và khi đó mỗi $f \chi_S$ cũng có một số lẻ giá trị $-1$. 8 hàm này là $\pm \mathrm{AND}_2(\pm x_1, \pm x_2)$.
:::

::: solution exr:wcub-affine-equality
Theo cách viết bằng các từ, $x \in a + H$ đúng khi $a + x \in H$, nên $1_{a + H}(x) = 1_H(a + x)$. Theo quy tắc cho các phép tịnh tiến trong @sec:wcub-group và @prop:wcub-poisson,

$$ \widehat{1_{a + H}}(s) = (-1)^{s \cdot a} \, \widehat{1_H}(s) = (-1)^{s \cdot a} \, \frac{|H|}{2^n} \, 1_{H^{\perp}}(s) . $$

Vậy $|\operatorname{supp} 1_{a + H}| = |H|$ và $|\operatorname{supp} \widehat{1_{a + H}}| = |H^{\perp}| = 2^n / |H|$ theo @lem:wcub-subspace-sum, với tích $2^n$. Hàm $\chi_T 1_{a + H}$ có cùng giá trên các điểm. Hệ số của nó tại $S$ là $\widehat{1_{a + H}}(S \triangle T)$, vì $\chi_T \chi_U = \chi_{U \triangle T}$. Vậy giá của các hệ số của nó cũng có cùng kích thước.
:::

::: solution exr:wcub-symmetric

1. Một hoán vị $\pi$ của các tọa độ không làm $|x|$ thay đổi, nên $f(x^{\pi}) = f(x)$. Như trong chứng minh của @prop:wcub-majority, $\hat{f}(S) = \hat{f}(\pi(S))$, và mỗi tập có kích thước $k$ là $\pi([k])$ với một $\pi$ nào đó.
2. Lấy $S = [k]$. Một điểm $x$ với $|x| = j$ có $i$ tọa độ $-1$ trong $S$ thì có $\chi_S(x) = (-1)^i$. Có $\binom{k}{i} \binom{n-k}{j-i}$ điểm như vậy. Vậy $c_k = 2^{-n} \sum_x f(x) \chi_S(x)$ là tổng đã nêu.
3. Ở đây $F(j) = 1$ với $j < n$ và $F(n) = -1$, nên $F(j) = 1 - 2 \cdot [j = n]$. Với $F = 1$, tổng kép là $\sum_i (-1)^i \binom{k}{i} \sum_j \binom{n-k}{j-i} = 2^{n-k} (1 - 1)^k$, bằng $2^n$ với $k = 0$ và bằng $0$ với $k \ge 1$. Với $j = n$, chỉ $i = k$ cho một số hạng khác không, đó là $(-1)^k$. Vậy $c_0 = 1 - 2^{1-n}$ và $c_k = -2^{1-n}(-1)^k = (-1)^{k+1} 2^{1-n}$ với $k \ge 1$, như trong @eq:wcub-and.
:::

::: solution exr:wcub-bent-even
Số $2^n \hat{f}(S) = \sum_x f(x) \chi_S(x)$ là một số nguyên. Với một hàm bent $f$, giá trị tuyệt đối của số này là $2^{n/2}$, và $2^{n/2}$ chỉ là số nguyên khi $n$ chẵn, vì $\sqrt{2}$ là số vô tỉ.

Cho $f$ là một hàm bent trên các bit trong $A$ và $g$ là một hàm bent trên các bit trong $B$, với $|A| = n$, $|B| = m$ và $A \cap B = \emptyset$. Khi đó $fg$ là hàm Boole, và theo @lem:wcub-product, mỗi hệ số của $fg$ có giá trị tuyệt đối $2^{-n/2} \cdot 2^{-m/2} = 2^{-(n+m)/2}$. Vậy $fg$ là hàm bent. Lấy $\mathrm{AND}_2$ làm hàm bent trên 2 bit, ta được một hàm bent với mọi $n \ge 2$ chẵn, đó là $\mathrm{IP}_n$.
:::

::: solution exr:wcub-uncertainty-equality

1. Chứng minh cho $M^2 \le |A| \, \lVert f \rVert_2^2 \le |A| \, |B| \, 2^{-n} M^2$. Nếu $|A| \, |B| = 2^n$, cả hai bước đều là đẳng thức. Ở bước thứ hai, $\sum_{x \in B} f(x)^2 = |B| M^2$ với mỗi số hạng không quá $M^2$, nên $|f(x)| = M$ trên $B$. Ở bước thứ nhất, dãy bất đẳng thức $M \le \sum_{S \in A} |\hat{f}(S)| \le |A|^{1/2} \lVert f \rVert_2$ có hai đầu bằng nhau, nên cả hai bước của nó đều là đẳng thức. Dấu bằng trong bất đẳng thức Cauchy-Schwarz có nghĩa là danh sách $(|\hat{f}(S)|)_{S \in A}$ là một bội của danh sách gồm các số một. Vậy $|\hat{f}(S)|$ như nhau với mọi $S \in A$. Bây giờ lấy $x \in B$ bất kỳ. Khi đó $M = |f(x)| = |\sum_{S \in A} \hat{f}(S) \chi_S(x)| \le \sum_{S \in A} |\hat{f}(S)| = M$. Nếu một tổng các số thực có giá trị tuyệt đối bằng tổng các giá trị tuyệt đối của chúng, thì mọi số hạng khác không của nó có cùng một dấu, ở đây là dấu của $f(x)$.
2. Đặt $y = x_0 x$, điểm này có phân phối đều khi $x$ có phân phối đều, và dùng $\chi_S(x) = \chi_S(x_0) \chi_S(y)$. Ta được $\hat{g}(S) = \chi_S(x_0) \hat{f}(S) / f(x_0)$. Vậy $\operatorname{supp} \hat{g} = A$, và giá của $g$ là $x_0 B$, có $|B|$ điểm. Khi đó $g$ thỏa mãn cùng đẳng thức đó, và $g(\boldsymbol{1}) = 1$ và $\max |g| = 1$. Điều thứ ba của bước 1, tại điểm $\boldsymbol{1}$, nói rằng mỗi số $\hat{g}(S) \chi_S(\boldsymbol{1}) = \hat{g}(S)$, $S \in A$, là số dương. Cùng với điều thứ hai, $\hat{g}(S) = c$ với mọi $S \in A$. Khi đó $1 = g(\boldsymbol{1}) = \sum_{S \in A} \hat{g}(S) = |A| \, c$.
3. Cho $B'$ là giá của $g$. Với $x \in B'$, điều thứ ba cho $\chi_S(x) = \varepsilon(x)$ với mọi $S \in A$, trong đó $\varepsilon(x) = g(x) \in \{-1, 1\}$. Vậy $h(x) = \chi_{S_0}(x) g(x) = \varepsilon(x)^2 = 1$ trên $B'$, và $h = 0$ ở ngoài $B'$. Các hệ số của $h$ là $\hat{h}(U) = \hat{g}(U \triangle S_0)$, nên $\operatorname{supp} \hat{h} = A' = \{S \triangle S_0 : S \in A\}$, với giá trị $1 / |A|$ tại mỗi tập. Với $x \in B'$ và $U = S \triangle S_0 \in A'$ ta có $\chi_U(x) = \chi_S(x) \chi_{S_0}(x) = \varepsilon(x)^2 = 1$. Ngược lại, nếu $\chi_U(x) = 1$ với mọi $U \in A'$, thì $h(x) = \sum_{U \in A'} \frac{1}{|A|} \chi_U(x) = 1$, nên $x \in B'$. Vậy $B'$ là tập các điểm chung mà tại đó mọi $\chi_U$, $U \in A'$, bằng $1$. Theo @prop:wcub-homomorphisms, mỗi $\chi_U$ tôn trọng phép nhân, nên $B'$ chứa $\boldsymbol{1}$ và chứa tích của hai điểm bất kỳ của nó. Theo cách viết bằng các từ, $B'$ là một không gian con $H$.
4. Từ bước 3, $g = \chi_{S_0} h = \chi_{S_0} 1_H$, vì $\chi_{S_0}^2 = 1$. Khi đó $f(y) = f(x_0) \, g(x_0 y) = f(x_0) \chi_{S_0}(x_0) \, \chi_{S_0}(y) \, 1_H(x_0 y)$. Điểm $x_0 y$ thuộc $H$ đúng khi $y$ thuộc $x_0 H$, và theo cách viết bằng các từ thì đó là $a + H$ với $a$ là từ của $x_0$. Vậy $f = c \, \chi_{S_0} 1_{a + H}$ với $c = f(x_0) \chi_{S_0}(x_0) \ne 0$. Ngược lại, @exr:wcub-affine-equality cho thấy rằng mỗi hàm như vậy đạt dấu bằng, và một thừa số $c \ne 0$ không làm thay đổi giá nào.

Một phép tìm trên mọi hàm trên 3 bit có giá trị trong $\{-1, 0, 1, 2\}$ cho 307 trường hợp dấu bằng, và mỗi trường hợp đều có dạng này.
:::

::: solution exr:wcub-lean-majority
Sau khi xét các trường hợp của $a$, $b$ và $c$, mỗi mục tiêu là một khẳng định về các số nguyên cố định. Chiến thuật `norm_num` quyết định điều kiện của `if` và tính cả hai vế.

```lean
import Mathlib.Tactic

example (a b c : ℤ) (ha : a = 1 ∨ a = -1) (hb : b = 1 ∨ b = -1) (hc : c = 1 ∨ c = -1) :
    2 * (if a + b + c > 0 then (1 : ℤ) else -1) = a + b + c - a * b * c := by
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;> rcases hc with rfl | rfl <;> norm_num
```
:::
