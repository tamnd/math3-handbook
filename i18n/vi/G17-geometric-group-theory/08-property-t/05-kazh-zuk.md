---
title: "Một tiêu chuẩn với một đồ thị hữu hạn"
source: content/G17-geometric-group-theory/08-property-t/05-kazh-zuk.md
source_hash: "2a7d5ba7"
translator: agent
reviewed_by: ""
---

Trong mục này, một phép tính hữu hạn chứng minh tính chất (T) cho một nhóm vô hạn: các trị riêng của một đồ thị có các đỉnh là các phần tử sinh.

## Đồ thị liên kết

Cho $G$ là một nhóm và $S$ là một tập phần tử sinh hữu hạn đối xứng với $1 \notin S$. *Đồ thị liên kết* $L(S)$ có tập đỉnh $S$, và một cạnh nối $s$ với $t$ nếu $s^{-1}t \in S$. Vì $S$ đối xứng, điều này không phụ thuộc thứ tự của $s$ và $t$. Một cạnh có nghĩa là $1$, $s$, $t$ là các đỉnh của một tam giác trong đồ thị Cayley. Cho $n(s)$ là số cạnh tại $s$. Toán tử lấy trung bình là
$$ (Af)(s) = \frac{1}{n(s)} \sum_{t \,\text{kề với}\, s} f(t) \qquad (f \colon S \to \mathbb{C}) . $$
Với tích trong có trọng số $\langle f, h \rangle_n = \sum_s n(s) f(s)\overline{h(s)}$, ta có
$$ \langle (1 - A)f, f \rangle_n = \sum_s n(s)|f(s)|^2 - \sum_{(s,t)} f(t)\overline{f(s)} = \sum_{\{s, t\}} |f(s) - f(t)|^2 , $$ {#eq:kazh-link-energy}
trong đó $(s, t)$ chạy trên các cặp có thứ tự gồm hai đỉnh kề nhau và $\{s, t\}$ chạy trên các cạnh. Vậy $1 - A$ là tự liên hợp đối với tích trong này, và các trị riêng của nó là $\geq 0$. Nếu $L(S)$ liên thông, thì trị riêng $0$ chỉ ứng với các hàm hằng. Trong trường hợp này, cho $\lambda_1$ là trị riêng dương nhỏ nhất.

::: theorem thm:kazh-zuk (Một tiêu chuẩn phổ)
Cho $S$ là một tập hữu hạn đối xứng sinh ra $G$, với $1 \notin S$. Giả sử $L(S)$ có ít nhất một cạnh và liên thông, và $\lambda_1 > \frac12$. Khi đó $G$ có tính chất (T), và $(S, \varepsilon)$ là một cặp Kazhdan với
$$ \varepsilon = \sqrt{2\Big( 2 - \frac{1}{\lambda_1} \Big)} . $$ {#eq:kazh-zuk-constant}
:::

Đây là **tiêu chuẩn Żuk**. Với số $\frac{2}{\sqrt3}(2 - \frac{1}{\lambda_1})$, vốn không lớn hơn, nó nằm trong [@zuk2003]. Dạng với @eq:kazh-zuk-constant nằm trong [@bekka2008, Theorem 5.6.1]. Chứng minh cần một bổ đề mà ta sẽ dùng lại trong Mục 8.8.

::: lemma lem:kazh-gap (Từ một bất đẳng thức đến một khe phổ)
Cho $T$ là một toán tử tự liên hợp bị chặn trên $\mathcal{H}$ với $\langle Tv, v \rangle \geq 0$ với mọi $v$, và cho $c > 0$. Nếu $\|Tv\|^2 \geq c\,\langle Tv, v \rangle$ với mọi $v$, thì
$$ \langle Tv, v \rangle \geq c\,\|v\|^2 \qquad \text{với mọi } v \perp \ker T . $$
:::

::: proof
Cho $R$ là căn bậc hai dương của $T$ (@prop:gelf-square-root). Khi đó $\|Rv\|^2 = \langle Tv, v \rangle$, nên $\ker R = \ker T$. Với một vectơ $v = Ru$, ta có
$$ \langle Tv, v \rangle = \langle TRu, Ru \rangle = \langle Tu, R^2u \rangle = \|Tu\|^2 \geq c\,\langle Tu, u \rangle = c\,\|Ru\|^2 = c\,\|v\|^2 . $$
Các vectơ $Ru$ là trù mật trong phần bù trực giao của $\ker R$ (@prop:sptr-kernel-range), và cả hai vế đều liên tục theo $v$.
:::

::: proof
(của @thm:kazh-zuk) Cho $\pi$ là một biểu diễn unita của $G$ trên $\mathcal{H}$. Đặt $N = \sum_s n(s)$.

*Bước 1: các hàm có giá trị trong $\mathcal{H}$.* Với $f \colon S \to \mathcal{H}$, cho $m = \frac1N \sum_s n(s)f(s)$ là trung bình có trọng số. Khi đó
$$ \sum_{\{s,t\}} \|f(s) - f(t)\|^2 \geq \lambda_1 \sum_s n(s)\|f(s) - m\|^2 = \lambda_1 \Big( \sum_s n(s)\|f(s)\|^2 - N\|m\|^2 \Big) . $$ {#eq:kazh-poincare}
Với các hàm đến $\mathbb{C}$, điều này đúng theo @eq:kazh-link-energy, vì $f - m$ trực giao với các hằng, và ở đó $1 - A \geq \lambda_1$. Trong trường hợp tổng quát, lấy một cơ sở trực chuẩn của bao tuyến tính hữu hạn chiều của các giá trị của $f$, và cộng các bất đẳng thức cho các tọa độ.

*Bước 2: quỹ đạo của một vectơ.* Cho $v \in \mathcal{H}$ và $f(s) = \pi(s)v$. Trung bình có trọng số là $m = Mv$ với toán tử $M = \frac1N \sum_s n(s)\pi(s)$. Với $u \in S$, ta đếm các cặp có thứ tự $(s, t)$ gồm hai đỉnh kề nhau với $s^{-1}t = u$. Chúng ứng với các $s \in S$ có $su \in S$. Đặt $r = s^{-1}$. Đây là các $r \in S$ có $u^{-1}r \in S$, tức là các đỉnh kề của $u$. Vậy có $n(u)$ cặp. Ánh xạ $r \mapsto u^{-1}r$ đưa các đỉnh kề của $u$ đến các đỉnh kề của $u^{-1}$, nên $n(u^{-1}) = n(u)$, và $M$ là tự liên hợp. Với mỗi cặp như vậy, $\|\pi(s)v - \pi(t)v\| = \|v - \pi(u)v\|$. Một cạnh có hai cặp có thứ tự, nên
$$ \sum_{\{s,t\}} \|\pi(s)v - \pi(t)v\|^2 = \frac12 \sum_{u \in S} n(u)\|v - \pi(u)v\|^2 = N\big( \|v\|^2 - \langle Mv, v \rangle \big) . $$ {#eq:kazh-zuk-count}
Toán tử $T = 1 - M$ là tự liên hợp, và theo @eq:kazh-zuk-count, $\langle Tv, v \rangle \geq 0$. Bây giờ $\|v\|^2 - \|Mv\|^2 = 2\langle Tv, v \rangle - \|Tv\|^2$. Ta thay tất cả vào @eq:kazh-poincare và chia cho $N$:
$$ \langle Tv, v \rangle \geq \lambda_1 \big( 2\langle Tv, v \rangle - \|Tv\|^2 \big) , \qquad \text{nên} \qquad \|Tv\|^2 \geq c\,\langle Tv, v \rangle \quad \text{với } c = 2 - \frac{1}{\lambda_1} . $$

*Bước 3: cặp Kazhdan.* Ở đây $c > 0$, vì $\lambda_1 > \frac12$. Theo @eq:kazh-zuk-count,
$$ \langle Tv, v \rangle = \frac{1}{2N} \sum_{s \in S} n(s)\|\pi(s)v - v\|^2 \leq \frac12 \max_{s \in S} \|\pi(s)v - v\|^2 . $$
Mọi $n(s)$ đều dương và $S$ sinh ra $G$, nên $\ker T$ là không gian các vectơ bất động. Nếu nó là $0$, thì theo @lem:kazh-gap, $\langle Tv, v \rangle \geq c\|v\|^2$ với mọi $v$. Do đó có một $s \in S$ dịch chuyển $v$ một khoảng ít nhất là $\sqrt{2c}\,\|v\|$.
:::

::: example ex:kazh-zuk-first (Hai phép thử cho hằng số)
*Một nhóm hữu hạn.* Cho $G$ có $m \geq 3$ phần tử và đặt $S = G \setminus \{ 1 \}$. Khi đó $L(S)$ là đồ thị đầy đủ có $m - 1$ đỉnh, và $\lambda_1 = \frac{m - 1}{m - 2}$. Ta được $\varepsilon^2 = 2\big( 2 - \frac{m-2}{m-1} \big) = \frac{2m}{m - 1}$. Đây là số tốt nhất có thể của @prop:kazh-finite. Vậy không có công thức nào tốt hơn theo $\lambda_1$ đúng với mọi đồ thị.

*Các số nguyên.* Cho $G = \mathbb{Z}$ và $S = \{ -2, -1, 1, 2 \}$. Đồ thị liên kết là đường đi $-2, -1, 1, 2$, và $\lambda_1$ của nó đúng bằng $\frac12$. Nhóm này không có tính chất (T). Vậy điều kiện $\lambda_1 > \frac12$ không thể được thay bằng $\lambda_1 \geq \frac12$ [@bekka2008, Remark 5.6.2].
:::

## Các quan hệ có độ dài ba

Từ một phép trình bày, ta không thấy ngay những tích nào của các phần tử sinh lại là phần tử sinh, hoặc hai phần tử sinh có bằng nhau trong nhóm hay không. Vì vậy, bây giờ ta định nghĩa một đồ thị từ các quan hệ, với các chữ cái hình thức.

Cho $X$ là một tập hữu hạn, và cho $R$ là một danh sách hữu hạn các từ $xyz$ có độ dài $3$ với các chữ cái trong $X \sqcup X^{-1}$. Ta giả sử rằng chúng là rút gọn vòng quanh: không có hai chữ cái liên tiếp nào theo thứ tự vòng quanh $x, y, z, x$ là nghịch đảo của nhau. Cho $L(X, R)$ là đồ thị với $2|X|$ đỉnh $X \sqcup X^{-1}$, trong đó mỗi từ $xyz$ của danh sách cho ba cạnh:
$$ \{ x^{-1}, y \} , \qquad \{ y^{-1}, z \} , \qquad \{ z^{-1}, x \} . $$
Hai đỉnh có thể có nhiều cạnh giữa chúng, và các tổng trên các đỉnh kề đếm mỗi cạnh.

::: corollary cor:kazh-triangular (Các phép trình bày với quan hệ có độ dài ba)
Cho $G = \langle X \mid R \rangle$ với $X$ và $R$ như trên. Nếu $L(X, R)$ liên thông và $\lambda_1$ của nó lớn hơn $\frac12$, thì $(X, \varepsilon)$ là một cặp Kazhdan của $G$ với số $\varepsilon$ của @eq:kazh-zuk-constant.
:::

::: proof
Cho $n(a)$ là số cạnh tại đỉnh $a$. Một chữ cái $a$ tại một vị trí nào đó của một quan hệ cho một cạnh tại $a$, đến nghịch đảo của chữ cái đứng trước nó. Nó cũng cho một cạnh tại $a^{-1}$, đến chữ cái đứng sau nó. Vậy $n(a)$ và $n(a^{-1})$ đều đếm các vị trí của các chữ cái $a$ và $a^{-1}$ trong danh sách. Cho $\pi$ là một biểu diễn unita của $G$. Đặt $f(a) = \pi(a)v$ và $M = \frac1N \sum_a n(a)\pi(a)$ với $N = \sum_a n(a)$. Cạnh giữa $x^{-1}$ và $y$ của quan hệ $xyz$ cho
$$ \|\pi(x^{-1})v - \pi(y)v\| = \|v - \pi(xy)v\| = \|v - \pi(z^{-1})v\| = \|\pi(z)v - v\| . $$
Tương tự, hai cạnh kia cho các chữ cái $x$ và $y$. Vậy tổng trên mọi cạnh là tổng của $\|\pi(a)v - v\|^2$ trên mọi vị trí của các chữ cái. Tổng này bằng $\frac12\sum_a n(a)\|\pi(a)v - v\|^2$, với $a$ trong $X \sqcup X^{-1}$. Đây là @eq:kazh-zuk-count. Các bước khác trong chứng minh của @thm:kazh-zuk không thay đổi.
:::

## Một nhóm có bảy phần tử sinh

::: example ex:kazh-seven (Mặt phẳng có bảy điểm)
Cho $G$ có các phần tử sinh $x_0, \dots, x_6$ và bảy quan hệ $x_ix_{i+1}x_{i+3} = 1$, với các chỉ số theo modulo $7$. Quan hệ thứ $i$ cho các cạnh
$$ \{ x_i^{-1}, x_{i+1} \} , \qquad \{ x_{i+1}^{-1}, x_{i+3} \} , \qquad \{ x_{i+3}^{-1}, x_i \} . $$
Vậy $x_j^{-1}$ được nối với $x_{j+1}$, $x_{j+2}$ và $x_{j+4}$, mỗi đỉnh một lần (@fig:kazh-heawood). Ta gọi $x_0, \dots, x_6$ là các điểm và gọi ba đỉnh kề của $x_j^{-1}$ là một đường thẳng. Các hiệu của hai trong các số $1, 2, 4$ là $1, \dots, 6$ theo modulo $7$, mỗi số một lần. Vậy hai đường thẳng bất kỳ có đúng một điểm chung, và hai điểm bất kỳ nằm trên một đường thẳng: đây là mặt phẳng xạ ảnh có bảy điểm.

Cho $B$ là ma trận $7 \times 7$ có phần tử $1$ khi một điểm nằm trên một đường thẳng và $0$ ở các vị trí khác. Khi đó $BB^{\mathsf T}$ có các phần tử $3$ trên đường chéo và $1$ ở các vị trí khác. Các trị riêng của nó là $9$, một lần, và $2$, sáu lần. Bây giờ $A$ là $\frac13$ của ma trận có các khối $B$ và $B^{\mathsf T}$ bên cạnh đường chéo. Các trị riêng của nó là các căn bậc hai của các trị riêng của $\frac19BB^{\mathsf T}$, với cả hai dấu: $\pm 1$ và $\pm\frac{\sqrt2}{3}$. Đồ thị này liên thông, và
$$ \lambda_1 = 1 - \frac{\sqrt2}{3} = 0.5286 > \frac12 , \qquad \varepsilon = \sqrt{2\Big( 2 - \frac{1}{\lambda_1} \Big)} = 0.4652 . $$
Vậy $G$ có tính chất (T). Theo @ex:catz-seven trong Chương 9, nó vô hạn. Đây là nhóm vô hạn đầu tiên của ta có tính chất này.

@cor:kazh-abelian nói rằng abel hóa là hữu hạn. Trong $\mathbb{Z}^7$, các quan hệ là các hàng của một ma trận tuần hoàn có định thức $24$, và $G/[G, G] \cong (\mathbb{Z}/2)^3 \times \mathbb{Z}/3$.
:::

::: figure fig:kazh-heawood {fig=g17-kazh-heawood width=0.8}
Đồ thị liên kết của bảy phần tử sinh: bảy điểm $x_j$ (chấm đặc), bảy đường thẳng $x_j^{-1}$ (vòng tròn nhỏ), ba cạnh tại mỗi đỉnh. Ba cạnh đậm đến từ quan hệ $x_0x_1x_3 = 1$.
:::

Khoảng chênh lệch nhỏ, $0.5286$ so với $0.5$, nhưng thế là đủ. Số $0.4652$ thậm chí còn là $\varepsilon$ lớn nhất đối với bảy phần tử sinh này [@bekka2008, Example 5.7.10]. Công thức trong bài báo của Żuk cho $0.1249$. Với mỗi mặt phẳng xạ ảnh hữu hạn mà mỗi đường thẳng có $q + 1$ điểm, đồ thị gồm các điểm và các đường thẳng có $\lambda_1 = 1 - \frac{\sqrt q}{q + 1} > \frac12$ (@exr:kazh-plane).

::: algorithm alg:kazh-link (Đồ thị liên kết và hằng số)
Đầu vào: số $k$ các phần tử sinh và một danh sách các quan hệ $xyz$ với các chữ cái $\pm1, \dots, \pm k$. Đầu ra: $\lambda_1$, và $\varepsilon$ nếu $\lambda_1 > \frac12$.

1. Với mỗi quan hệ, cộng $1$ vào các phần tử của một ma trận $W$ cỡ $2k \times 2k$ tại các vị trí $(-x, y)$, $(-y, z)$, $(-z, x)$, và tại các vị trí chuyển vị.
2. Cho $n(a)$ là tổng của hàng $a$ của $W$. Dừng lại nếu đồ thị không liên thông.
3. Ma trận đối xứng có các phần tử $W_{ab}/\sqrt{n(a)n(b)}$ có cùng các trị riêng với $A$. Tính chúng bằng các phép quay Jacobi. Cho $\mu$ là trị riêng lớn thứ hai.
4. Trả về $\lambda_1 = 1 - \mu$, và $\varepsilon = \sqrt{2(2 - 1/\lambda_1)}$ nếu $\lambda_1 > \frac12$.
:::

Chương trình tìm được $1 - \frac{\sqrt2}{3}$ cho bảy phần tử sinh với sai số không quá $10^{-10}$. Đây là bước 1.

```go file=examples/G17/property_t/link.go region=link
// LinkGraph returns the matrix W of the link graph: W[a][b] is the number of
// the edges between a and b.
func LinkGraph(k int, relations []Relation) [][]float64 {
    w := newMatrix(2 * k)
    for _, r := range relations {
        for i := range r {
            a := vertex(-r[i], k)
            b := vertex(r[(i+1)%3], k)
            w[a][b]++
            w[b][a]++
        }
    }
    return w
}
```

Tiêu chuẩn này không áp dụng được cho $SL(3, \mathbb{Z})$. Một nhóm mà nó áp dụng được cũng giữ cố định một điểm trong mỗi tác động lên các không gian của một lớp rộng hơn, còn $SL(3, \mathbb{Z})$ thì không [@bekka2008, Remark 5.6.2]. Với nhóm này, ta dùng các nhóm con của nó.

::: check chk:kazh-zuk
1. Tính $L(S)$ với $G = \mathbb{Z}$ và $S = \{ -1, 1 \}$. Giả thiết nào của @thm:kazh-zuk không được thỏa mãn?
2. Với $\lambda_1$ nào thì $\varepsilon = 1$ trong @eq:kazh-zuk-constant?
3. Tìm các chữ cái và các cạnh mà quan hệ $aab = 1$ cho. Quan hệ này nói gì về nhóm?
:::
