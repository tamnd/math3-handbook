---
title: "Hàm chỉnh hình và công thức Cauchy"
source: content/N15-several-complex-variables/01-holomorphic-functions/03-hsev-cauchy.md
source_hash: "b9440efe"
translator: agent
reviewed_by: ""
---

Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở. Ta định nghĩa các hàm chỉnh hình bằng đạo hàm tại mỗi điểm, như với một biến.

::: definition def:hsev-holomorphic (Hàm chỉnh hình nhiều biến) {lean="none: thư viện có khái niệm này dưới dạng tính khả vi trên một tập, trên trường số phức"}
Hàm $f \colon \Omega \to \mathbb{C}$ được gọi là *khả vi phức* tại $a \in \Omega$ nếu có một ánh xạ $L \colon \mathbb{C}^n \to \mathbb{C}$, tuyến tính trên $\mathbb{C}$, sao cho
$$ f(a + h) = f(a) + L(h) + o(\lvert h \rvert) \qquad \text{khi } h \to 0 . $$ {#eq:hsev-derivative}
Nếu điều kiện này đúng tại mỗi điểm của $\Omega$, thì $f$ là một **hàm chỉnh hình nhiều biến** trên $\Omega$, và ta viết $f \in \mathcal{O}(\Omega)$.
:::

Ánh xạ $L$ cũng là đạo hàm thực $df_a$. Theo @lem:hsev-real-linear, $f$ khả vi phức tại $a$ khi và chỉ khi $f$ khả vi thực tại đó và
$$ \bar\partial_j f(a) = 0 \qquad \text{với } j = 1, \ldots, n . $$ {#eq:hsev-cr}
Khi đó $L(h) = \sum_j \partial_j f(a) h_j$. Tổng và tích của các hàm chỉnh hình là các hàm chỉnh hình, và thương của hai hàm chỉnh hình cũng vậy ở nơi mẫu số khác 0. Các chứng minh giống như của @prop:hol-rules. Nói riêng, các đa thức theo $z_1, \ldots, z_n$ chỉnh hình trên $\mathbb{C}^n$.

Bây giờ cố định mọi tọa độ trừ $z_j$. Các điểm $z \in \Omega$ có các giá trị cố định này cho ta một tập mở gồm các số $z_j$. Ta nói $f$ *chỉnh hình theo từng biến* trên $\Omega$ nếu với mỗi $j$ và với mọi giá trị cố định, $f$ là một hàm chỉnh hình của $z_j$ trên tập mở này. Mỗi hàm chỉnh hình có tính chất này: đặt $h = \tau e_j$ trong @eq:hsev-derivative. Mỗi hàm chỉnh hình cũng liên tục.

## Công thức Cauchy

Với một hàm liên tục $g$ trên hình xuyến $\mathbb{T}(a, r)$, ta định nghĩa
$$ \int_{\mathbb{T}(a, r)} g(\zeta) \, d\zeta_1 \cdots d\zeta_n = \int_{[0, 2\pi]^n} g(\zeta(\theta)) \prod_{j=1}^n i r_j e^{i\theta_j} \, d\theta , \qquad \zeta_j(\theta) = a_j + r_j e^{i\theta_j} . $$ {#eq:hsev-torus-integral}
Hàm dưới dấu tích phân ở vế phải liên tục trên một hình hộp compact. Vậy theo @thm:fub-fubini, ta có thể lấy tích phân lần lượt trên $n$ đường tròn, theo thứ tự bất kỳ.

::: theorem thm:hsev-cauchy (Công thức Cauchy trên một đa đĩa) {lean="none: thư viện có tích phân trên hình xuyến, nhưng không có công thức này"}
Cho $P = P(a, r)$ là một đa đĩa trong $\mathbb{C}^n$. Giả sử $f$ liên tục trên $\overline{P}$ và chỉnh hình theo từng biến trên $P$. Khi đó với mỗi $z \in P$,
$$ f(z) = \frac{1}{(2\pi i)^n} \int_{\mathbb{T}(a, r)} \frac{f(\zeta)}{(\zeta_1 - z_1) \cdots (\zeta_n - z_n)} \, d\zeta_1 \cdots d\zeta_n . $$ {#eq:hsev-cauchy}
:::

::: proof
Trước hết ta dùng các bán kính nhỏ hơn, vì khi đó có thể áp dụng công thức của một biến $n$ lần. Sau đó ta cho các bán kính tăng lên.

*Các bán kính nhỏ hơn.* Cố định $z \in P$ và các bán kính $s < r$ sao cho $\lvert z_j - a_j \rvert < s_j$ với mỗi $j$. Hàm $z_1 \mapsto f(z_1, z_2, \ldots, z_n)$ chỉnh hình trên đĩa $D(a_1, r_1)$, và đĩa này chứa đĩa đóng cùng tâm bán kính $s_1$. Theo @thm:cif-integral-formula,
$$ f(z) = \frac{1}{2\pi i} \int_{\lvert \zeta_1 - a_1 \rvert = s_1} \frac{f(\zeta_1, z_2, \ldots, z_n)}{\zeta_1 - z_1} \, d\zeta_1 . $$
Với mỗi $\zeta_1$ trên đường tròn này, hàm $z_2 \mapsto f(\zeta_1, z_2, z_3, \ldots, z_n)$ chỉnh hình trên $D(a_2, r_2)$. Vậy ta có thể viết giá trị của hàm này theo cùng cách như một tích phân theo $\zeta_2$. Sau $n$ bước, $f(z)$ là một tích phân lấy lần lượt trên $n$ đường tròn. Mọi điểm xuất hiện trong các tích phân đều thuộc $P$. Theo định lý Fubini, đây là @eq:hsev-cauchy với $s$ thay cho $r$.

*Giới hạn.* Đặt $s_j = t r_j$ với $t < 1$ và cho $t \to 1$. Trong @eq:hsev-torus-integral, điểm $\zeta(\theta)$ ứng với các bán kính $s$ cách điểm ứng với các bán kính $r$ một khoảng không vượt quá $(1 - t) \lvert r \rvert$. Hàm $f$ liên tục đều trên tập compact $\overline{P}$, theo @thm:mcont-heine-cantor. Vậy các giá trị $f(\zeta(\theta))$ hội tụ đều theo $\theta$. Các thừa số $s_j e^{i\theta_j}$ cũng hội tụ đều. Các số $\lvert \zeta_j - z_j \rvert$ ít nhất là $s_j - \lvert z_j - a_j \rvert$, và với $t$ gần 1, hiệu này lớn hơn một số dương không phụ thuộc vào $t$. Vậy cả hàm dưới dấu tích phân hội tụ đều, và các tích phân hội tụ tới tích phân ứng với $r$.
:::

Bước lấy giới hạn là cần thiết. Xét $n = 2$. Nếu $\zeta_2$ nằm trên đường tròn của nó và $z_1$ nằm bên trong đĩa của nó, thì $(z_1, \zeta_2)$ là một điểm của biên. Giả thiết không hề nói rằng $f$ chỉnh hình theo $z_1$ tại đó.

## Bốn cách nói

Một chuỗi lũy thừa $\sum_\nu c_\nu (z - a)^\nu$ là một tổng trên mọi đa chỉ số, và ta luôn đòi hỏi chuỗi hội tụ tuyệt đối.

::: lemma lem:hsev-termwise (Đạo hàm của một chuỗi lũy thừa) {lean="none: thư viện có kết quả này cho chuỗi lũy thừa trong một không gian định chuẩn, không có cho chuỗi trên các đa chỉ số"}
Giả sử $\sum_\nu c_\nu (z - a)^\nu$ hội tụ tuyệt đối tại mỗi điểm của $P(a, r)$, với tổng $g(z)$. Khi đó $g$ thuộc lớp $C^1$ và chỉnh hình trên $P(a, r)$, và
$$ \partial_j g(z) = \sum_\nu \nu_j c_\nu (z - a)^{\nu - e_j} . $$ {#eq:hsev-termwise}
Ở đây mỗi số hạng có $\nu_j = 0$ là 0. Chuỗi này cũng hội tụ tuyệt đối tại mỗi điểm của $P(a, r)$.
:::

::: proof
Cố định các bán kính $s < t < r$. Chuỗi hội tụ tuyệt đối tại $a + t$, nên $A = \sum_\nu \lvert c_\nu \rvert t^\nu$ hữu hạn. Gọi $q < 1$ là số lớn nhất trong các số $s_j / t_j$. Với $z \in P(a, s)$, mỗi số hạng có $\nu_j \ge 1$ trong @eq:hsev-termwise thỏa mãn
$$ \lvert \nu_j c_\nu (z - a)^{\nu - e_j} \rvert \le \nu_j q^{\nu_j - 1} \, \frac{\lvert c_\nu \rvert t^\nu}{t_j} \le C \lvert c_\nu \rvert t^\nu , $$
trong đó $C$ là giá trị lớn nhất của $k q^{k-1} / t_i$ trên mọi $k \ge 1$ và mọi $i$. Số $C$ hữu hạn, vì $k q^{k-1} \to 0$. Vậy chuỗi của $g$ và chuỗi @eq:hsev-termwise hội tụ tuyệt đối và đều trên $P(a, s)$.

Mỗi tổng riêng của $g$ là một đa thức $p$ với $\partial p / \partial x_j = \partial_j p$ và $\partial p / \partial y_j = i \partial_j p$. Các đạo hàm này hội tụ đều. Theo @prop:nsp-derivative-limit trên mỗi đoạn thẳng song song với một trục, $g$ có các đạo hàm riêng $\partial g / \partial x_j = g_j$ và $\partial g / \partial y_j = i g_j$, trong đó $g_j$ là tổng trong @eq:hsev-termwise. Các đạo hàm riêng này liên tục, nên $g$ thuộc lớp $C^1$, và $\bar\partial_j g = \frac12 (g_j + i \cdot i g_j) = 0$. Theo @thm:c1-implies-differentiable và @eq:hsev-cr, $g$ chỉnh hình. Các bán kính $s$ có thể gần $r$ bao nhiêu tùy ý.
:::

::: theorem thm:hsev-equivalent (Bốn cách mô tả hàm chỉnh hình) {lean="none: thư viện không có sự tương đương này cho nhiều biến"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở và $f \colon \Omega \to \mathbb{C}$. Các điều sau đây tương đương với nhau:

1. hàm $f$ chỉnh hình trên $\Omega$;
2. hàm $f$ liên tục trên $\Omega$ và chỉnh hình theo từng biến;
3. với mỗi $a \in \Omega$, có một đa đĩa $P(a, r) \subseteq \Omega$ và các số $c_\nu$ sao cho $\sum_\nu c_\nu (z - a)^\nu$ hội tụ tuyệt đối tới $f(z)$ với mỗi $z \in P(a, r)$;
4. hàm $f$ thuộc lớp $C^1$ trên $\Omega$, và $\bar\partial_j f = 0$ với $j = 1, \ldots, n$.

Nếu các điều này đúng, thì $f$ thuộc lớp $C^\infty$, và mọi $\partial_j f$ đều chỉnh hình trên $\Omega$.
:::

::: proof
Ngay sau định nghĩa, ta đã thấy rằng từ 1 suy ra 2.

*Từ 2 suy ra 3.* Cho $a \in \Omega$, và lấy $r$ sao cho $\overline{P}(a, r) \subseteq \Omega$. Cho $z \in P(a, r)$ và đặt $q_j = \lvert z_j - a_j \rvert / r_j < 1$. Với $\zeta \in \mathbb{T}(a, r)$, chuỗi hình học @eq:hsev-geometric cho ta
$$ \prod_{j=1}^n \frac{1}{\zeta_j - z_j} = \prod_{j=1}^n \frac{1}{\zeta_j - a_j} \cdot \frac{1}{1 - \frac{z_j - a_j}{\zeta_j - a_j}} = \sum_\nu \frac{(z - a)^\nu}{(\zeta - a)^{\nu + 1}} . $$ {#eq:hsev-kernel}
Số hạng ứng với $\nu$ có độ lớn không vượt quá $q^\nu / (r_1 \cdots r_n)$. Vậy chuỗi hội tụ đều theo $\zeta$, và $f$ bị chặn trên hình xuyến. Ta thay chuỗi này vào @eq:hsev-cauchy và lấy tích phân từng số hạng. Ta được $f(z) = \sum_\nu c_\nu (z - a)^\nu$ với
$$ c_\nu = \frac{1}{(2\pi i)^n} \int_{\mathbb{T}(a, r)} \frac{f(\zeta)}{(\zeta - a)^{\nu + 1}} \, d\zeta_1 \cdots d\zeta_n , $$ {#eq:hsev-coefficient}
và tổng hội tụ tuyệt đối, vì $\sum_\nu q^\nu$ hữu hạn. Các số $c_\nu$ không phụ thuộc vào $z$.

*Từ 3 suy ra 4.* Đây là @lem:hsev-termwise trên mỗi đa đĩa.

*Từ 4 suy ra 1.* Một hàm thuộc lớp $C^1$ khả vi thực tại mỗi điểm theo @thm:c1-implies-differentiable, và @eq:hsev-cr đúng.

Với phần cuối, @lem:hsev-termwise nói rằng $\partial_j f$ là một chuỗi lũy thừa ở gần mỗi điểm, nên $\partial_j f$ có tính chất 3. Do đó $\partial_j f$ chỉnh hình và thuộc lớp $C^1$. Ngoài ra, $\partial f / \partial x_j = \partial_j f$ và $\partial f / \partial y_j = i \partial_j f$. Vậy $f$ thuộc lớp $C^2$, và bằng quy nạp, thuộc lớp $C^k$ với mỗi $k$.
:::

Từ “liên tục” trong tính chất 2 có cần không? Câu trả lời là “không”: Mục 4.3 chứng minh điều này. Ở đây ta bỏ từ đó đối với các hàm bị chặn.

::: proposition prop:hsev-osgood (Hàm bị chặn, bổ đề Osgood) {lean="none: thư viện không có mệnh đề này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở, và cho $f \colon \Omega \to \mathbb{C}$ chỉnh hình theo từng biến.

1. Nếu $P(a, r) \subseteq \Omega$ và $\lvert f \rvert \le M$ trên $P(a, r)$, thì với mọi $z, w \in P(a, \frac12 r)$
$$ \lvert f(z) - f(w) \rvert \le 4M \sum_{j=1}^n \frac{\lvert z_j - w_j \rvert}{r_j} . $$ {#eq:hsev-osgood}
2. Nếu mỗi điểm của $\Omega$ có một lân cận mà trên đó $f$ bị chặn, thì $f$ chỉnh hình trên $\Omega$.
:::

::: proof
*Một biến.* Cho $h$ chỉnh hình trên $D(b, \rho) \subseteq \mathbb{C}$ với $\lvert h \rvert \le M$. Ta khẳng định rằng
$$ \lvert h(\zeta) - h(b) \rvert \le \frac{2M}{\rho} \lvert \zeta - b \rvert \qquad \text{với } \lvert \zeta - b \rvert < \rho . $$ {#eq:hsev-schwarz}
Cho $M' > M$. Hàm $\tau \mapsto (h(b + \rho\tau) - h(b)) / (2M')$ biến đĩa đơn vị vào chính nó, và biến 0 thành 0. Theo @thm:conf-schwarz-lemma, giá trị tuyệt đối của hàm này không vượt quá $\lvert \tau \rvert$. Bây giờ cho $M' \to M$.

*Phần 1.* Ta đi từ $w$ đến $z$ theo $n$ bước, mỗi bước thay đổi một tọa độ:
$$ f(z) - f(w) = \sum_{j=1}^n \bigl( f(z_1, \ldots, z_j, w_{j+1}, \ldots, w_n) - f(z_1, \ldots, z_{j-1}, w_j, \ldots, w_n) \bigr) . $$ {#eq:hsev-telescope}
Mọi điểm này đều thuộc $P(a, \frac12 r)$. Trong hiệu thứ $j$, chỉ tọa độ thứ $j$ thay đổi, từ $w_j$ đến $z_j$. Hàm của tọa độ này chỉnh hình và có cận $M$ trên $D(a_j, r_j)$. Đĩa này chứa $D(w_j, \frac12 r_j)$, vì $\lvert w_j - a_j \rvert < \frac12 r_j$. Nếu $\lvert z_j - w_j \rvert < \frac12 r_j$, thì @eq:hsev-schwarz với $\rho = \frac12 r_j$ cho ta cận $4M \lvert z_j - w_j \rvert / r_j$. Nếu bất đẳng thức này không đúng, thì hiệu có giá trị tuyệt đối không vượt quá $2M$, và $2M$ không vượt quá $4M \lvert z_j - w_j \rvert / r_j$. Cộng $n$ cận này lại.

*Phần 2.* Mỗi $a \in \Omega$ là tâm của một đa đĩa mà trên đó $f$ bị chặn. Theo @eq:hsev-osgood, $f$ liên tục ở gần $a$. Vậy $f$ liên tục và chỉnh hình theo từng biến, và ta áp dụng @thm:hsev-equivalent.
:::

## Công thức Cauchy trên máy tính

Ta thay mỗi đường tròn bằng $N$ điểm cách đều nhau, và lấy trung bình. Với $a = 0$ và các bán kính $r$, ta được
$$ f(z) \approx \frac{1}{N^n} \sum_{\zeta} f(\zeta) \prod_{j=1}^n \frac{\zeta_j}{\zeta_j - z_j} , \qquad \zeta_j \in \{ r_j e^{2\pi i k / N} : 0 \le k < N \} , $$ {#eq:hsev-grid}
vì $d\zeta_j = i \zeta_j \, d\theta_j$ làm triệt tiêu thừa số $i$. Với $n = 2$, chương trình cần hai vòng lặp.

```go file=examples/N15/torus/torus.go region=cauchy
// Value returns the sum for Cauchy's integral of f at (z, w).
// The torus has the radii r1 and r2 and carries N*N points.
func Value(f Func, r1, r2 float64, N int, z, w complex128) complex128 {
    var sum complex128
    for _, a := range Circle(r1, N) {
        for _, b := range Circle(r2, N) {
            sum += f(a, b) * a / (a - z) * b / (b - w)
        }
    }
    return sum / complex(float64(N*N), 0)
}
```

::: example ex:hsev-grid (Mười sáu điểm trên mỗi đường tròn)
Cho $f(z, w) = \frac{1}{3 - z - w}$, và lấy hình xuyến đơn vị cùng với điểm $(\frac12, \frac12)$, tại đó $f = \frac12$. Các sai số với $N = 4, 8, 16, 32$ là 0.1059, 0.00480, $1.6 \cdot 10^{-5}$ và $2.3 \cdot 10^{-10}$. Với $N$ lớn, khi $N$ tăng gấp đôi, sai số mới xấp xỉ bằng bình phương của sai số cũ.
:::

@fig:hsev-torus cho thấy lưới và các sai số.

::: figure fig:hsev-torus {fig=n15-hsev-torus width=1.0 panels=2}
Bên trái: hình xuyến được vẽ như một hình vuông theo hai góc, với các cạnh đối diện được dán với nhau, và lưới với $N = 8$. Mỗi chấm là một giá trị của $f$ trong tổng. Bên phải: sai số tại $(\frac12, \frac12)$ với các số chẵn $N$ từ 4 đến 32, theo thang lôgarit. Các chấm tiến gần đến đường thẳng $2^{-N}$.
:::

Như trong @prop:cif-trapezoid-error, tổng trên $N$ điểm không phân biệt được $\zeta^m$ với $\zeta^{m + N}$. Sai số có hai nguồn. Chuỗi @eq:hsev-kernel của nhân có tỉ số $\lvert z_j \rvert / r_j$, ở đây là $\frac12$. Hàm $f$ chỉnh hình theo $\zeta_j$ cho đến một bán kính $R_j > r_j$ nào đó, nếu các biến khác vẫn ở trong các đĩa đóng của chúng. Các hệ số của $f$ giảm theo tỉ số $r_j / R_j$. Sai số không vượt quá một hằng số nhân với $q^N$, trong đó $q$ là số lớn nhất trong các tỉ số này. Ở đây mỗi $R_j < 2$ đều được phép, nên $q$ gần $\frac12$ bao nhiêu tùy ý. @exr:hsev-torus chứng minh cận này, và cho thấy một điểm mà tại đó sai số nhỏ hơn nhiều.

::: check chk:hsev-cauchy
1. Chứng minh của @thm:hsev-cauchy dùng tính liên tục của $f$ trên đa đĩa đóng, chứ không chỉ trên $P$, ở chỗ nào?
2. Hàm $f(z, w) = \bar z w$ có chỉnh hình theo một trong hai biến của nó trên $\mathbb{C}^2$ không? Hàm này có khả vi phức tại điểm nào không? Hãy dùng @eq:hsev-cr.
3. Tính $\frac{1}{(2\pi i)^2} \int \frac{1}{\zeta_1 \zeta_2} \, d\zeta_1 \, d\zeta_2$ trên hình xuyến đơn vị. Phép tính này dùng hàm nào và điểm nào trong công thức Cauchy?
:::
