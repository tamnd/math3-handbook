---
title: "Các vật lồi cho một trường số"
source: content/T2-algebraic-number-theory/05-geometry-of-numbers/06-geon-bodies.md
source_hash: "8a5beb42"
translator: agent
reviewed_by: ""
---

Để tìm một phần tử của $\mathfrak{a}$ có chuẩn nhỏ, ta cần một tập lồi đối xứng trong $\mathbb{R}^n$ mà trên đó hàm @eq:geon-norm nhỏ. Với một trường bậc hai ảo, tập mọi điểm có $\lvert\operatorname{N}\rvert \leq c$ là một đĩa. Với các trường khác có bậc $n \geq 2$, nó không lồi. Với $\mathbb{Q}(\sqrt2)$, nó là miền giữa bốn nhánh của các hypebol. Vậy ta chọn một tập lồi bên trong một miền như thế. Có hai cách chọn hữu ích.

## Một cận cho mỗi phép nhúng

Tập thứ nhất có một cận cho mỗi phép nhúng.

::: proposition prop:geon-box (Một phần tử với các cận cho trước)
Cho $\mathfrak{a}$ là một iđêan khác không của $\mathcal{O}_K$, và cho $c_1, \dots, c_{r_1+r_2}$ là các số dương với
$$ \prod_{i=1}^{r_1} c_i \cdot \prod_{i=r_1+1}^{r_1+r_2} c_i^2 \;\geq\; \Bigl( \frac2\pi \Bigr)^{r_2}\sqrt{\lvert d_K \rvert} \cdot \operatorname{N}\mathfrak{a} . $$
Khi đó có $\alpha \in \mathfrak{a}$, $\alpha \neq 0$, với $\lvert\sigma_i(\alpha)\rvert \leq c_i$ với $i = 1, \dots, r_1 + r_2$.
:::

::: proof
Tập các điểm với $\lvert x_i \rvert \leq c_i$ và $\lvert z_k \rvert \leq c_{r_1+k}$ là một tích của các khoảng và các đĩa. Nó compact, lồi và đối xứng, và thể tích của nó là
$$ \prod_{i=1}^{r_1} 2c_i \cdot \prod_{i=r_1+1}^{r_1+r_2} \pi c_i^2 \;\geq\; 2^{r_1}\pi^{r_2}\Bigl( \frac2\pi \Bigr)^{r_2}\sqrt{\lvert d_K \rvert} \cdot \operatorname{N}\mathfrak{a} = 2^{r_1+r_2}\sqrt{\lvert d_K \rvert} \cdot \operatorname{N}\mathfrak{a} . $$
Theo @thm:geon-covolume, số cuối là $2^{r_1+2r_2}\operatorname{covol}(j_K(\mathfrak{a})) = 2^n\operatorname{covol}(j_K(\mathfrak{a}))$. Vậy @cor:geon-compact cho phần tử đó.
:::

::: lean prop:geon-box
:::

Phần tử này có chuẩn với giá trị tuyệt đối nhiều nhất là $\prod c_i \prod c_i^2$, nên với tích nhỏ nhất ta được $\lvert\operatorname{N}(\alpha)\rvert \leq (2/\pi)^{r_2}\sqrt{\lvert d_K \rvert} \cdot \operatorname{N}\mathfrak{a}$. Đây đã là một cận thuộc loại ta muốn. Nhưng hộp có sự tự do để dài theo một hướng và mảnh theo các hướng khác. @sec:geon-hermite dùng sự tự do này.

## Vật tốt nhất cho chuẩn

Tập thứ hai cho một cận tốt hơn cho chuẩn. Với $t > 0$, đặt
$$ B_{r_1,r_2}(t) = \Bigl\{ (x_1, \dots, x_{r_1}, z_1, \dots, z_{r_2}) \in \mathbb{R}^n : \sum_{i=1}^{r_1}\lvert x_i \rvert + 2\sum_{k=1}^{r_2}\lvert z_k \rvert \leq t \Bigr\} . $$ {#eq:geon-body}
Có nhân tử $2$ vì một tọa độ phức thay cho hai phép nhúng. Với một điểm $j_K(\alpha)$, tổng này là $\sum\lvert\sigma(\alpha)\rvert$ trên mọi $n$ phép nhúng $\sigma$. Với $\mathbb{Q}(\sqrt2)$, vật này là hình vuông của @fig:geon-real-field, với $\mathbb{Q}(\sqrt{-5})$ nó là một đĩa bán kính $t/2$, và với $\mathbb{Q}(\sqrt[3]2)$ nó là một nón kép (@fig:geon-body).

::: figure fig:geon-body {fig=t2-geon-body width=0.37}
Vật $\lvert x \rvert + 2\lvert z \rvert \leq t$ trong $\mathbb{R} \times \mathbb{C}$, cho một trường bậc ba với một phép nhúng thực. Nó gồm hai hình nón trên một đĩa chung bán kính $t/2$, mỗi hình nón có chiều cao $t$. Thể tích của nó là $2 \cdot \frac13 \cdot \pi\frac{t^2}{4} \cdot t = \frac{\pi t^3}{6}$, đúng như @lem:geon-volume nói.
:::

::: lemma lem:geon-volume (Vật $B_{r_1,r_2}(t)$)
Cho $r_1, r_2 \geq 0$ và $n = r_1 + 2r_2 \geq 1$.

1. Vật $B_{r_1,r_2}(t)$ compact, lồi và đối xứng, và thể tích của nó là
$$ v(B_{r_1,r_2}(t)) = 2^{r_1}\Bigl( \frac\pi2 \Bigr)^{r_2}\frac{t^n}{n!} . $$
2. Mọi điểm của vật thỏa mãn $\lvert x_1 \cdots x_{r_1} \rvert \, \lvert z_1 \rvert^2 \cdots \lvert z_{r_2} \rvert^2 \leq (t/n)^n$.
:::

::: proof
1. Hàm $h(x, z) = \sum\lvert x_i \rvert + 2\sum\lvert z_k \rvert$ liên tục, $h(-p) = h(p)$, và $h(sp + (1 - s)q) \leq s\,h(p) + (1 - s)h(q)$ với $0 \leq s \leq 1$ theo bất đẳng thức tam giác. Vậy tập $h \leq t$ đóng, đối xứng và lồi. Nó bị chặn, vì mỗi tọa độ có giá trị tuyệt đối nhiều nhất là $t$. Thể tích được tính bằng quy nạp theo $r_1 + r_2$, mỗi lần một tọa độ. Một tọa độ thực $x$ với $\lvert x \rvert \leq t$ để lại một vật cùng loại với $t - \lvert x \rvert$ thay cho $t$. Vậy
$$ v(B_{r_1+1,r_2}(t)) = \int_{-t}^{t} v(B_{r_1,r_2}(t - \lvert x \rvert)) \, dx . $$ {#eq:geon-volume-step}
Một tọa độ phức $z$ với $\lvert z \rvert \leq t/2$ để lại $t - 2\lvert z \rvert$. Trong tọa độ cực với $\lvert z \rvert = \rho$,
$$ v(B_{r_1,r_2+1}(t)) = \int_0^{t/2} v(B_{r_1,r_2}(t - 2\rho)) \cdot 2\pi\rho \, d\rho . $$ {#eq:geon-volume-complex}
Theo quy nạp, các thể tích dưới dấu tích phân là các lũy thừa của $t - \lvert x \rvert$ và $t - 2\rho$ với các hệ số đã biết. Bước thứ nhất nhân hệ số với $2$ và thay $t^n/n!$ bởi $t^{n+1}/(n+1)!$. Bước thứ hai nhân hệ số với $\frac\pi2$ và thay $t^n/n!$ bởi $t^{n+2}/(n+2)!$. Bước đầu của quy nạp và hai tích phân nằm trong @exr:geon-volume.
2. Cho $y_1, \dots, y_n$ là các số $\lvert x_1 \rvert, \dots, \lvert x_{r_1} \rvert$ và mỗi số $\lvert z_k \rvert$ hai lần. Tổng của chúng nhiều nhất là $t$, và ta muốn $y_1 \cdots y_n \leq (t/n)^n$. Từ $1 + u \leq e^u$ với $u = ny_i/t - 1$ ta được $ny_i/t \leq e^{ny_i/t - 1}$. Tích trên mọi $i$ là
$$ \Bigl( \frac nt \Bigr)^n y_1 \cdots y_n \leq e^{(n/t)\sum y_i - n} \leq e^0 = 1 . $$
:::

::: lean lem:geon-volume
:::

Phần 2 là bất đẳng thức giữa trung bình nhân và trung bình cộng. Đẳng thức chỉ xảy ra khi mọi $y_i$ bằng $t/n$.

Vật này có tốt hơn hộp không? Với $r_2 = 0$, hộp lớn nhất bên trong miền $\lvert x_1 \cdots x_n \rvert \leq c$ có thể tích $2^nc$. Vật $B_{n,0}(t)$ với $(t/n)^n = c$ có thể tích $2^nc \cdot n^n/n!$. Nó lớn hơn $n^n/n!$ lần, tức là $2$ lần với $n = 2$, $4.5$ lần với $n = 3$ và $10.6\ldots$ lần với $n = 4$.

::: check chk:geon-bodies
1. Tính thể tích của $B_{1,1}(t)$ từ bổ đề, và so sánh nó với nón kép.
2. Với $t$ nào thì thể tích của $B_{2,0}(t)$ bằng $4\operatorname{covol}(j_K(\mathcal{O}_K))$ với $K = \mathbb{Q}(\sqrt{10})$? Vật này chứa những phần tử nào của $\mathcal{O}_K$?
3. Cho $K = \mathbb{Q}(\sqrt2)$. Dùng @prop:geon-box với $c_1 = 10$ để tìm một cận cho liên hợp của một $\alpha \neq 0$ nào đó trong $\mathcal{O}_K$ với $\lvert\alpha\rvert \leq 10$. Cho một $\alpha$ như vậy.
:::
