---
title: "Một họ tường minh"
source: content/D14-computational-complexity/05-randomized-classes/08-bppr-gabber-galil.md
source_hash: "d9e049ce"
translator: agent
reviewed_by: ""
---

Một thuật toán cần một đồ thị mà thuật toán tính được các đỉnh kề. G. A. Margulis đưa ra họ tường minh đầu tiên vào năm 1973 [@margulis1973]. O. Gabber và Z. Galil đưa ra các đồ thị loại này với một hằng số tường minh [@gabbergalil1981].

::: definition def:bppr-gabber-galil (Đồ thị Gabber-Galil) {lean="none: Mathlib chưa có họ đồ thị giãn nở tường minh nào"}
Cho $n \geq 1$. [[gabber-galil-expander|**Đồ thị Gabber-Galil**]] $G_n$ có các đỉnh là $n^2$ cặp $(x, y)$ các số nguyên theo modulo $n$. Tám cạnh tại $(x, y)$ đi tới
$$ (x \pm 2y, \, y), \quad (x \pm (2y + 1), \, y), \quad (x, \, y \pm 2x), \quad (x, \, y \pm (2x + 1)) , $$
tất cả theo modulo $n$. Phần tử ở vị trí $(z, w)$ của ma trận kề là số ánh xạ đưa $z$ tới $w$ trong tám ánh xạ này.
:::

Tám ánh xạ này gồm bốn cặp ánh xạ ngược của nhau: $x \mapsto x + 2y$ và $x \mapsto x - 2y$ với $y$ cố định, và tương tự với các cặp còn lại. Do đó ma trận là đối xứng, và $G_n$ là $8$-chính quy theo nghĩa của @sec:bppr-walks. Các đỉnh kề có thể trùng nhau, và một ánh xạ có thể có điểm cố định, tạo ra các khuyên. Chẳng hạn, cả bốn ánh xạ với $2y$ và $2x$ đều giữ cố định đỉnh $(0, 0)$. Để tìm một đỉnh kề, máy cộng và nhân đôi các số nhỏ hơn $n$ (@fig:bppr-gabber-galil).

::: figure fig:bppr-gabber-galil {fig=d14-bppr-gabber-galil width=0.6}
Tám đỉnh kề của đỉnh $(4, 2)$ trong đồ thị $G_{13}$. Các cạnh đối diện của hình vuông được dán lại với nhau. Bốn đỉnh kề nằm trong hàng của đỉnh này, và bốn đỉnh kề nằm trong cột của đỉnh này.
:::

::: theorem thm:bppr-gabber-galil (Gabber-Galil, Jimbo-Maruoka) {lean="none: Mathlib chưa có họ đồ thị giãn nở tường minh nào"}
Với mỗi $n \geq 1$, ta có $\lambda(G_n) \leq 5 \sqrt 2 = 7.071\ldots < 8$.
:::

Vậy các đồ thị $G_n$ là một họ các đồ thị giãn nở với độ giãn nở phổ không vượt quá $\frac{5 \sqrt 2}{8} < 0.884$. Theo @cor:bppr-expander-every-size với $d = 8$, có một đồ thị $32$-chính quy với *mỗi* số đỉnh $N$, trong đó $\lambda \leq 24 + 5 \sqrt 2 < 31.08$.

Chứng minh theo S. Jimbo và A. Maruoka [@jimboamaruoka1987] với hai bước của hai tác giả này. Trước hết, một phép biến đổi biến các cạnh thành những ánh xạ đơn giản trên các cặp tần số. Sau đó một bất đẳng thức có trọng số cho thấy các ánh xạ này không thể giữ khối lượng của một hàm ở một chỗ.

## Phép biến đổi

Cho $g$ là một hàm thực trên các đỉnh với $\sum_z g(z) = 0$. Đặt $\omega = e^{2 \pi i / n}$ và
$$ \hat g(a, b) = \sum_{x, y} g(x, y) \, \omega^{ax + by} \qquad (a, b \text{ theo modulo } n) . $$
Tổng của $\omega^{a(x - x') + b(y - y')}$ trên mọi $(a, b)$ là $n^2$ nếu $(x, y) = (x', y')$, và là $0$ trong các trường hợp khác. Vậy với hai hàm $g$ và $h$,
$$ \sum_{x, y} g(x, y) \, h(x, y) = \frac{1}{n^2} \sum_{a, b} \hat g(a, b) \, \overline{\hat h(a, b)} , \qquad \sum_{x, y} g(x, y)^2 = \frac{1}{n^2} \sum_{a, b} |\hat g(a, b)|^2 . $$ {#eq:bppr-parseval}

::: lemma lem:bppr-transform (Các cạnh sau phép biến đổi) {lean="none: một phần của một chứng minh chưa có trong Mathlib"}
Đặt $F = |\hat g|$, và gọi $A$ là ma trận kề của $G_n$. Khi đó $F(0, 0) = 0$ và
$$ |\langle A g, g \rangle| \leq \frac{2}{n^2} \sum_{a, b} F(a, b) \Bigl( 2 \Bigl| \cos \frac{\pi a}{n} \Bigr| \, F(a, b - 2a) + 2 \Bigl| \cos \frac{\pi b}{n} \Bigr| \, F(a - 2b, b) \Bigr) . $$
:::

::: proof
Giá trị $\hat g(0, 0)$ là tổng của $g$, và tổng này bằng $0$. Một ánh xạ $\varphi$ và ánh xạ ngược của nó cho cùng một tổng $\sum_z g(z) g(\varphi(z))$. Vậy
$$ \langle A g, g \rangle = 2 \sum_{x, y} g(x, y) \, h(x, y) , $$
trong đó $h(x, y) = g(x + 2y, y) + g(x + 2y + 1, y) + g(x, y + 2x) + g(x, y + 2x + 1)$.

Đặt $x' = x + 2y$ trong phép biến đổi của số hạng thứ nhất. Khi đó $ax + by = ax' + (b - 2a) y$, và phép biến đổi cho $\hat g(a, b - 2a)$. Với $x' = x + 2y + 1$, phép biến đổi của số hạng thứ hai cho $\omega^{-a} \hat g(a, b - 2a)$. Hai số hạng cộng lại cho $(1 + \omega^{-a}) \, \hat g(a, b - 2a)$, và $|1 + \omega^{-a}| = 2 \bigl| \cos \frac{\pi a}{n} \bigr|$. Theo cùng cách, hai số hạng cuối cho $(1 + \omega^{-b}) \, \hat g(a - 2b, b)$. Bây giờ dùng @eq:bppr-parseval cho $g$ và $h$, rồi lấy giá trị tuyệt đối.
:::

Vậy bây giờ một cạnh nối $(a, b)$ với $(a, b - 2a)$ hoặc với $(a - 2b, b)$. Các ánh xạ này giữ cố định điểm $(0, 0)$, nhưng tại điểm đó $F$ bằng $0$. Các ánh xạ $z \mapsto (a, b \pm 2a)$ và $z \mapsto (a \pm 2b, b)$ là song ánh, nên chúng đưa các điểm khác $(0, 0)$ tới các điểm khác $(0, 0)$.

## Trọng số

Với một lớp thặng dư $a$ theo modulo $n$, gọi $|a|$ là khoảng cách từ $a$ đến bội số gần nhất của $n$, nên $0 \leq |a| \leq \frac n2$. Với $z = (a, b)$ và $z' = (a', b')$, ta nói rằng $z'$ *nhỏ hơn* $z$, và $z$ *lớn hơn* $z'$, nếu $|a'| \leq |a|$ và $|b'| \leq |b|$, và hai bất đẳng thức này không cùng là đẳng thức. Trong các ánh xạ ở trên chỉ có một tọa độ thay đổi. Vậy hoặc $z'$ nhỏ hơn $z$, hoặc $z'$ lớn hơn $z$, hoặc cả hai tọa độ có cùng các khoảng cách; trong trường hợp cuối cùng, hai điểm là *ngang nhau*.

Một điểm $(a, b)$ là *điểm trong* nếu $|a| + |b| < \frac n2$, và là *điểm ngoài* trong trường hợp ngược lại. Nếu $z$ là điểm trong và $z'$ nhỏ hơn $z$, thì $z'$ là điểm trong.

Ta gán một trọng số $\gamma(z, z')$ cho mỗi cặp điểm mà một điểm nhỏ hơn điểm kia hoặc hai điểm ngang nhau. Cho $z'$ nhỏ hơn $z$.

| | $\gamma(z, z')$ | $\gamma(z', z)$ |
|---|---|---|
| cả hai là điểm trong | $\sqrt 2$ | $\frac{1}{\sqrt 2}$ |
| điểm $z'$ là điểm trong, điểm $z$ là điểm ngoài | $\frac54$ | $\frac45$ |
| cả hai là điểm ngoài | $1$ | $1$ |

Với hai điểm ngang nhau, trọng số là $1$. Trong mọi trường hợp $\gamma(z, z') \, \gamma(z', z) = 1$. Với các số thực $F, F' \geq 0$ và $\gamma > 0$, ta có $2 F F' \leq \gamma F^2 + \frac1\gamma F'^2$. Vậy
$$ 2 F(z) F(z') \leq \gamma(z, z') F(z)^2 + \gamma(z', z) F(z')^2 . $$ {#eq:bppr-weights}

::: lemma lem:bppr-bracket (Bất đẳng thức có trọng số) {lean="none: một phần của một chứng minh chưa có trong Mathlib"}
Với $z = (a, b) \neq (0, 0)$, đặt $z_1^\pm = (a, b \pm 2a)$ và $z_2^\pm = (a \pm 2b, b)$. Khi đó
$$ K(z) = \Bigl| \cos \frac{\pi a}{n} \Bigr| \bigl( \gamma(z, z_1^+) + \gamma(z, z_1^-) \bigr) + \Bigl| \cos \frac{\pi b}{n} \Bigr| \bigl( \gamma(z, z_2^+) + \gamma(z, z_2^-) \bigr) \leq \frac{5}{\sqrt 2} . $$
:::

Trước hết ta xem vì sao định lý suy ra từ bổ đề này.

::: proof (của @thm:bppr-gabber-galil)
Dùng @eq:bppr-weights trong @lem:bppr-transform cho $z = (a, b)$ và $z' = z_1^-$ hoặc $z_2^-$. Trong các số hạng có $F(z')^2$, lấy $z'$ làm biến mới. Nếu $z' = z_1^-$, thì $z = (a, b' + 2a)$ với $z' = (a, b')$, và thừa số $\cos \frac{\pi a}{n}$ không đổi. Vậy các số hạng này cho các trọng số $\gamma(z, z_1^+)$, và theo cùng cách cho $\gamma(z, z_2^+)$. Vì $F(0, 0) = 0$,
$$ |\langle A g, g \rangle| \leq \frac{2}{n^2} \sum_{z \neq 0} K(z) F(z)^2 \leq \frac{2}{n^2} \cdot \frac{5}{\sqrt 2} \sum_z F(z)^2 = 5 \sqrt 2 \sum_{x, y} g(x, y)^2 . $$
Bước cuối cùng là @eq:bppr-parseval. Nếu $g$ là một vectơ riêng ứng với một trị riêng $\mu$ khác với trị riêng thứ nhất, và trực giao với các vectơ hằng, thì vế trái là $|\mu| \sum g^2$. Do đó $|\mu| \leq 5 \sqrt 2$. Với $n = 1$ không có trị riêng nào khác.
:::

Còn phải chứng minh bổ đề. Ý tưởng: các cosin nhỏ khi điểm ở xa $0$, và ở gần $0$ nhiều nhất một trong bốn đỉnh kề nhỏ hơn điểm đang xét.

::: proof (của @lem:bppr-bracket)
Đặt $\alpha = \frac{\pi |a|}{n}$ và $\beta = \frac{\pi |b|}{n}$. Cả hai thuộc $[0, \frac \pi 2]$, và hai thừa số trong $K(z)$ là $\cos \alpha$ và $\cos \beta$.

*Các điểm ngoài.* Khi đó $\alpha + \beta \geq \frac \pi 2$. Một đỉnh kề lớn hơn hoặc ngang nhau với $z$ có trọng số $1$. Một đỉnh kề nhỏ hơn có trọng số $\frac54$ hoặc $1$. Vậy
$$ K(z) \leq \tfrac52 (\cos \alpha + \cos \beta) = 5 \cos \tfrac{\alpha + \beta}{2} \cos \tfrac{\alpha - \beta}{2} \leq 5 \cos \tfrac \pi 4 = \tfrac{5}{\sqrt 2} . $$

*Các điểm trong.* Bây giờ $|a| + |b| < \frac n2$. Các định nghĩa đối xứng theo hai tọa độ, nên ta có thể giả sử $|a| \leq |b|$. Khi đó $b \neq 0$. Một đỉnh kề nhỏ hơn có trọng số $\sqrt 2$, một đỉnh kề ngang nhau với $z$ có trọng số $1$, và một đỉnh kề lớn hơn có trọng số $\frac{1}{\sqrt 2}$ nếu là điểm trong và $\frac45$ nếu là điểm ngoài.

*Những đỉnh kề nào nhỏ hơn?* Sai khác nhau một dấu, các tọa độ thứ hai mới trong $z_1^\pm$ là $|b| + 2|a|$ và $|b| - 2|a|$. Cho $a \neq 0$.

- Nếu $|b| + 2|a| \leq \frac n2$, thì số này là khoảng cách của tọa độ, và số này lớn hơn $|b|$. Nếu số này lớn hơn $\frac n2$, thì khoảng cách là $n - |b| - 2|a| > |b|$, vì $2|a| + 2|b| < n$. Vậy đỉnh kề này lớn hơn.
- Khoảng cách của $|b| - 2|a|$ là $\bigl| |b| - 2|a| \bigr|$. Khoảng cách này nhỏ hơn $|b|$ nếu $|a| < |b|$, và bằng $|b|$ nếu $|a| = |b|$. Vậy đỉnh kề này nhỏ hơn hoặc ngang nhau với $z$.

Sai khác nhau một dấu, các tọa độ thứ nhất mới trong $z_2^\pm$ là $2|b| + |a|$ và $2|b| - |a|$.

- Số thứ nhất cho một đỉnh kề lớn hơn, như trên khi đổi vai trò của $a$ và $b$; ở đây chỉ cần $b \neq 0$.
- Nếu $2|b| - |a| \leq \frac n2$, thì số này là khoảng cách của tọa độ thứ hai trong hai tọa độ trên. Khoảng cách này lớn hơn $|a|$ nếu $|a| < |b|$, và bằng $|a|$ nếu $|a| = |b|$. Nếu $2|b| - |a| > \frac n2$, thì khoảng cách là $n - 2|b| + |a| > |a|$. Vậy đỉnh kề này lớn hơn nếu $|a| < |b|$. Với $|a| = |b|$, đỉnh kề này ngang nhau với $z$, vì khi đó $2|b| - |a| = |b| < \frac n2$.

*Khi nào các đỉnh kề lớn hơn là điểm ngoài?* Nếu $(a, |b| + 2|a|)$ là điểm ngoài, thì $3|a| + |b| \geq \frac n2$. Điều kiện này đúng khi không cần rút gọn theo modulo $n$, và cũng đúng khi $|b| + 2|a| > \frac n2$. Theo cùng cách, với các đỉnh kề còn lại: nếu $2|b| + |a|$ cho một điểm ngoài, thì $|a| + 3|b| \geq \frac n2$; nếu $2|b| - |a|$ cho một điểm ngoài, thì $3|b| - |a| \geq \frac n2$. Viết theo góc, với $90^\circ$ thay cho $\frac \pi 2$, các điều kiện lần lượt là
$$ 3\alpha + \beta \geq 90^\circ , \qquad \alpha + 3\beta \geq 90^\circ , \qquad 3\beta - \alpha \geq 90^\circ . $$ {#eq:bppr-outside}

*Trường hợp $a = 0$.* Các đỉnh kề $z_1^\pm$ là chính $z$, với trọng số $1$. Các điểm $z_2^\pm = (\pm 2b, b)$ có cùng các khoảng cách. Nếu chúng là điểm trong, thì $K(z) \leq 2 + \sqrt 2 \cos \beta < 3.42$. Nếu chúng là điểm ngoài, thì $\beta \geq 30^\circ$ và $K(z) \leq 2 + \frac85 \cos 30^\circ < 3.39$.

*Trường hợp $0 < |a| = |b|$.* Hai đỉnh kề ngang nhau với $z$, và hai đỉnh kề lớn hơn, với cùng các khoảng cách nếu không kể thứ tự. Nếu hai đỉnh sau là điểm trong, thì $K(z) \leq (2 + \sqrt 2) \cos \alpha < 3.42$. Nếu chúng là điểm ngoài, thì $4 \alpha \geq 90^\circ$ và $K(z) \leq \frac{18}{5} \cos 22.5^\circ < 3.33$.

*Trường hợp $0 < |a| < |b|$.* Có một đỉnh kề nhỏ hơn. Gọi $w_1$ là trọng số của đỉnh còn lại trong $z_1^\pm$, và gọi $w_2, w_3$ là các trọng số ứng với $2|b| - |a|$ và $2|b| + |a|$. Khi đó
$$ K(z) = \cos \alpha \, (\sqrt 2 + w_1) + \cos \beta \, (w_2 + w_3) , \qquad w_1, w_2, w_3 \in \bigl\{ \tfrac{1}{\sqrt 2}, \tfrac45 \bigr\} . $$

1. Nếu cả ba trọng số là $\frac{1}{\sqrt 2}$, thì $K(z) \leq \frac{3}{\sqrt 2} + \frac{2}{\sqrt 2} = \frac{5}{\sqrt 2}$.
2. Cho $w_1 = \frac{1}{\sqrt 2}$ và $w_2 = \frac45$. Theo @eq:bppr-outside, $3 \beta \geq 90^\circ + \alpha$, nên $\beta \geq 30^\circ$, và $K(z) \leq \frac{3}{\sqrt 2} + \frac85 \cos 30^\circ < 3.508$.
3. Cho $w_1 = w_2 = \frac{1}{\sqrt 2}$ và $w_3 = \frac45$. Khi đó $\alpha + 3 \beta \geq 90^\circ$ với $\alpha < \beta$, nên $\beta > 22.5^\circ$, và $K(z) \leq \frac{3}{\sqrt 2} + \bigl( \frac45 + \frac{1}{\sqrt 2} \bigr) \cos 22.5^\circ < 3.515$.
4. Cho $w_1 = \frac45$. Khi đó $3 \alpha + \beta \geq 90^\circ$, và $K(z) \leq \bigl( \sqrt 2 + \frac45 \bigr) \cos \alpha + \frac85 \cos \beta$. Nếu $\alpha \geq 22.5^\circ$, thì cũng có $\beta \geq 22.5^\circ$, và $K(z) \leq \bigl( \sqrt 2 + \frac{12}{5} \bigr) \cos 22.5^\circ < 3.525$. Nếu $\alpha < 22.5^\circ$, thì $\beta \geq 90^\circ - 3\alpha$, và
$$ K(z) \leq \bigl( \sqrt 2 + \tfrac45 \bigr) \cos \alpha + \tfrac85 \sin 3\alpha . $$
Đạo hàm của vế phải là $- \bigl( \sqrt 2 + \frac45 \bigr) \sin \alpha + \frac{24}{5} \cos 3 \alpha$. Đạo hàm này giảm trên $[0^\circ, 22.5^\circ]$, và tại $22.5^\circ$ vẫn còn lớn hơn $0.9$. Vậy vế phải lớn nhất tại $22.5^\circ$, với cùng giá trị nhỏ hơn $3.525$ như trên.

Mọi số này đều nhỏ hơn $\frac{5}{\sqrt 2} = 3.5355\ldots$.
:::

## Các giá trị đúng

Cận này không chặt với $n$ nhỏ. Chương trình nhân ma trận nhiều lần với một vectơ ngẫu nhiên có tổng bằng $0$. Phần thuộc vectơ riêng có $|\mu|$ lớn nhất sẽ thắng. Bảng và @fig:bppr-eigenvalues cho thấy các kết quả.

```go file=examples/D14/random/random.go region=eigenvalue
// OtherEigenvalue is the largest absolute value of an eigenvalue of the Gabber-Galil
// graph other than the first. It multiplies a vector with the sum 0 by the matrix.
func OtherEigenvalue(n, steps int, rng *rand.Rand) float64 {
    f, length := make([]float64, n*n), 0.0
    for i := range f {
        f[i] = rng.Float64()
    }
    for range steps {
        mean := 0.0
        for _, x := range f {
            mean += x / float64(n*n)
        }
        norm := 0.0
        for i := range f {
            f[i] -= mean
            norm += f[i] * f[i]
        }
        g := make([]float64, n*n)
        for i := range g {
            for _, w := range Neighbours(i/n, i%n, n) {
                g[i] += f[w[0]*n+w[1]] / math.Sqrt(norm)
            }
        }
        length = 0
        for _, x := range g {
            length += x * x
        }
        f = g
    }
    return math.Sqrt(length)
}
```

| $n$ | $2$ | $3$ | $5$ | $10$ | $20$ | $40$ |
|---|---|---|---|---|---|---|
| $\lambda(G_n)$ | $4$ | $4.606$ | $5.325$ | $5.894$ | $6.145$ | $6.356$ |

::: figure fig:bppr-eigenvalues {fig=d14-bppr-eigenvalues width=0.9}
Số $\lambda(G_n)$ với $n = 2, \dots, 40$. Đường trên cùng là bậc $8$, đường nét đứt là cận $5 \sqrt 2$ của định lý, và đường nét chấm là $2 \sqrt 7$, một cận dưới tiệm cận cho các đồ thị $8$-chính quy lớn.
:::

Các giá trị tăng chậm theo $n$. Với một bậc cố định, chúng không thể tới gần $0$: ta có $\lambda(G) \geq 2 \sqrt{d - 1} \, (1 - o(1))$ khi số đỉnh tăng (@exr:bppr-lower-bound). Với $d = 8$, số này là $5.29$. Các đồ thị mà $|\mu| \leq 2 \sqrt{d - 1}$ với mỗi trị riêng $\mu$ khác $\pm d$ được gọi là các đồ thị Ramanujan. A. Lubotzky, R. Phillips và P. Sarnak đã dựng những họ như vậy với một số bậc [@lubotzky1988].

::: check chk:bppr-gabber-galil
1. Tám đỉnh kề của $(1, 1)$ trong $G_3$ là những đỉnh nào?
2. Chứng minh dùng việc tổng của $g$ bằng $0$ ở chỗ nào?
3. Cho $0 < |a| < |b|$ và $|a| + |b| < \frac n2$. Với những điểm nào trong số này thì $K(z)$ tới gần $\frac{5}{\sqrt 2}$?
:::
