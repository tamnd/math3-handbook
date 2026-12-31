---
title: Sự loại trừ khi có ít tài nguyên
source: content/C23-mathematical-biology/02-competing-species/04-lvco-exclusion.md
source_hash: "04127ef5"
translator: agent
reviewed_by: ""
---

Gause nuôi hai loài *Paramecium* của ông bằng một thức ăn, vi khuẩn *Bacillus pyocyaneus* [@gause1934, page 97]. Bây giờ giả sử ba loài dùng chung hai thức ăn. Cả ba loài có thể cùng tồn tại với các cỡ không đổi không? Mỗi loài cần các thức ăn ở một mức mà tại đó số sinh của nó cân bằng với số chết. Với ba loài, đó là ba điều kiện cho hai số, và nói chung ba điều kiện cho hai số không có nghiệm chung. Mục này biến phép đếm ấy thành một định lý.

## Mô hình loài tiêu thụ và tài nguyên

Cho $n$ loài với các cỡ $x_1, \dots, x_n$ sống nhờ $k$ tài nguyên với các mức $R_1(t), \dots, R_k(t)$. Loài $i$ biến một đơn vị tài nguyên $j$ thành các cá thể mới với tốc độ $b_{ij} \ge 0$, và nó chết với tốc độ $m_i > 0$:
$$ x_i' = x_i \Big( \sum_{j=1}^{k} b_{ij} R_j(t) - m_i \Big) , \qquad i = 1, \dots, n . $$ {#eq:lvco-resources}
Ở đây $B = (b_{ij})$ là một ma trận $n \times k$, và $\mathbf{m} = (m_1, \dots, m_n)$. Ta không giả thiết gì về cách các tài nguyên thay đổi, ngoài việc $R_j$ liên tục. Chúng có thể được cấp thêm vào, bị dùng hết, hay phụ thuộc vào các loài tiêu thụ theo bất kỳ cách nào. Ở dạng vectơ, biểu thức trong ngoặc là $(B\mathbf{R}(t) - \mathbf{m})_i$.

::: theorem thm:lvco-exclusion (Ít tài nguyên hơn số loài) {lean="none: Mathlib có hàm logarit và đại số tuyến tính, nhưng chưa có mệnh đề nào về các hệ này"}
Cho $B$ là một ma trận thực $n \times k$, cho $\mathbf{m} \in \mathbb{R}^n$, và cho $\mathbf{R} \colon [0, \infty) \to \mathbb{R}^k$ liên tục. Cho $\mathbf{x} \colon [0, \infty) \to \mathbb{R}^n$ khả vi, là nghiệm của @eq:lvco-resources, và cho $x_i(0) > 0$ với mọi $i$. Giả sử $\mathbf{x}$ bị chặn: $x_i(t) \le M$ với mọi $i$ và $t$. Nếu $\mathbf{m}$ không thuộc không gian cột của $B$, thì có một vectơ $\mathbf{c}$ với $\mathbf{c}^{\mathsf T} B = \mathbf{0}$ và $\mathbf{c}^{\mathsf T} \mathbf{m} > 0$, và
$$ \min \{ x_i(t) : c_i > 0 \} \to 0 \qquad \text{khi } t \to \infty . $$
Nói riêng, $\min_i x_i(t) \to 0$.
:::

::: proof
Bước 1. Vectơ $\mathbf{c}$. Không gian cột $U$ của $B$ là một không gian con của $\mathbb{R}^n$, và $\mathbf{m} \notin U$. Đặt $\mathbf{c} = \mathbf{m} - \mathbf{u}$, trong đó $\mathbf{u}$ là hình chiếu trực giao của $\mathbf{m}$ lên $U$. Khi đó $\mathbf{c} \ne \mathbf{0}$ và $\mathbf{c}$ trực giao với $U$, nên $\mathbf{c}^{\mathsf T} B = \mathbf{0}$. Ngoài ra $\mathbf{c}^{\mathsf T} \mathbf{m} = \mathbf{c}^{\mathsf T} \mathbf{c} + \mathbf{c}^{\mathsf T} \mathbf{u} = \lvert \mathbf{c} \rvert^2 > 0$.

Bước 2. Các cỡ luôn dương. Đặt $g_i(t) = (B \mathbf{R}(t) - \mathbf{m})_i$, một hàm liên tục. Đạo hàm của $x_i(t) \exp \big( -\int_0^t g_i \big)$ bằng $0$, nên $x_i(t) = x_i(0) \exp \big( \int_0^t g_i \big) > 0$.

Bước 3. Một tổng các logarit giảm với tốc độ không đổi. Đặt $L(t) = \sum_i c_i \ln x_i(t)$. Khi đó
$$ L'(t) = \sum_i c_i \frac{x_i'}{x_i} = \mathbf{c}^{\mathsf T} \big( B \mathbf{R}(t) - \mathbf{m} \big) = - \mathbf{c}^{\mathsf T} \mathbf{m} , $$
nên $L(t) = L(0) - (\mathbf{c}^{\mathsf T} \mathbf{m}) t \to -\infty$.

Bước 4. Kết luận. Đặt $I_+ = \{ i : c_i > 0 \}$ và $I_- = \{ i : c_i < 0 \}$. Với $i \in I_-$ ta có $c_i \ln x_i \ge c_i \ln M$, vì $\ln x_i \le \ln M$. Nếu $I_+$ rỗng, $L$ sẽ bị chặn dưới bởi $\sum_i c_i \ln M$, điều này sai. Vậy $I_+$ khác rỗng, và
$$ \sum_{i \in I_+} c_i \ln x_i(t) = L(t) - \sum_{i \in I_-} c_i \ln x_i(t) \le L(t) - \sum_{i \in I_-} c_i \ln M \to -\infty . $$
Mỗi số hạng ở vế trái không vượt quá $c_i \ln M$. Vậy số nhỏ nhất trong các $x_i(t)$ với $i \in I_+$ dần tới $0$.
:::

Nếu $k < n$, không gian cột của $B$ có số chiều không quá $k < n$, nên nó là một không gian con thực sự của $\mathbb{R}^n$. Khi đó định lý áp dụng được cho mọi $\mathbf{m}$ nằm ngoài không gian con này, và một không gian con có số chiều thấp hơn thì có thể tích $0$. Vậy khi có ít tài nguyên hơn số loài, một quần xã bị chặn có dạng này mất một loài, với hầu hết mọi cách chọn các tốc độ chết. Đây là nguyên lý **loại trừ cạnh tranh** ở dạng một định lý. Định lý không nói loài nào mất đi, và nó không nói rằng một loài cố định dần tới $0$. Chỉ có cỡ nhỏ nhất trong các cỡ $x_i$ với $c_i > 0$ là dần tới $0$.

::: example ex:lvco-three-on-two (Ba loài trên hai tài nguyên)
Cho loài 1 chỉ ăn tài nguyên 1, loài 2 chỉ ăn tài nguyên 2, và loài 3 ăn cả hai, với
$$ B = \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{pmatrix} , \qquad \mathbf{m} = \begin{pmatrix} 1 \\ 1 \\ 1.5 \end{pmatrix} . $$
Các số này là số tự đặt ra. Một trạng thái dừng của cả ba loài sẽ cần $R_1 = 1$, $R_2 = 1$ và $R_1 + R_2 = 1.5$, điều này sai. Vectơ $\mathbf{c} = (1, 1, -1)$ có $\mathbf{c}^{\mathsf T} B = (1 - 1, 1 - 1) = \mathbf{0}$ và $\mathbf{c}^{\mathsf T} \mathbf{m} = 0.5$, nên
$$ \frac{d}{dt} \ln \frac{x_1 x_2}{x_3} = -0.5 , \qquad \frac{x_1(t) x_2(t)}{x_3(t)} = \frac{x_1(0) x_2(0)}{x_3(0)} e^{-t/2} . $$
Điều này đúng dù các tài nguyên thay đổi thế nào. Nếu ba cỡ luôn bị chặn, thì $\min(x_1, x_2) \to 0$. @fig:lvco-resources cho thấy ba đường thẳng mà trên đó mỗi loài hòa vốn. Mỗi cặp đường thẳng cắt nhau, tại $(1, 1)$, $(0.5, 1)$ và $(1, 0.5)$, nhưng không có điểm nào nằm trên cả ba đường.
:::

::: figure fig:lvco-resources {fig=c23-lvco-resources width=0.6}
Mặt phẳng của hai mức tài nguyên $R_1$ và $R_2$ trong @ex:lvco-three-on-two. Loài $i$ hòa vốn trên đường thẳng $(B\mathbf{R})_i = m_i$, đường này vuông góc với hàng $\mathbf{b}_i$ của $B$ ứng với loài ấy, được vẽ bằng một mũi tên. Ba đường thẳng $R_1 = 1$, $R_2 = 1$ và $R_1 + R_2 = 1.5$ cắt nhau từng đôi một, nhưng chúng không có điểm chung.
:::

## Một tài nguyên

Trên một tài nguyên, phép đếm là $n$ điều kiện cho một số. Mỗi loài có một mức tài nguyên riêng mà tại đó nó hòa vốn, và loài có mức thấp nhất thắng.

::: theorem thm:lvco-one-resource (Mức hòa vốn thấp nhất thắng) {lean="none: Mathlib có hàm logarit, nhưng chưa có mệnh đề nào về các hệ này"}
Cho $k = 1$ trong @eq:lvco-resources, sao cho $x_i' = x_i (b_i R(t) - m_i)$ với $b_i > 0$, $m_i > 0$ và $R$ liên tục. Cho $x_i(0) > 0$ với mọi $i$. Gọi $m_i / b_i$ là **mức hòa vốn** của loài $i$, và giả sử
$$ \frac{m_1}{b_1} < \frac{m_i}{b_i} \qquad \text{với } i = 2, \dots, n . $$
Nếu $x_1$ bị chặn trên với $t \ge 0$, thì $x_i(t) \to 0$ với mọi $i \ge 2$, và
$$ x_i(t) \le C_i \exp \Big( -b_i \Big( \frac{m_i}{b_i} - \frac{m_1}{b_1} \Big) t \Big) $$
với một hằng số $C_i$.
:::

::: proof
Như ở Bước 2 của chứng minh @thm:lvco-exclusion, mọi cỡ đều luôn dương. Cố định $i \ge 2$ và đặt $\delta_i = m_i/b_i - m_1/b_1 > 0$. Khi đó
$$ \frac{d}{dt} \Big( \frac{\ln x_i}{b_i} - \frac{\ln x_1}{b_1} \Big) = \Big( R - \frac{m_i}{b_i} \Big) - \Big( R - \frac{m_1}{b_1} \Big) = -\delta_i . $$
Cho $x_1(t) \le M$. Lấy tích phân, ta được
$$ \frac{\ln x_i(t)}{b_i} = \frac{\ln x_i(0)}{b_i} - \frac{\ln x_1(0)}{b_1} + \frac{\ln x_1(t)}{b_1} - \delta_i t \le \frac{\ln x_i(0)}{b_i} - \frac{\ln x_1(0)}{b_1} + \frac{\ln M}{b_1} - \delta_i t . $$
Nhân với $b_i$ và lấy hàm mũ. Đó là cận cần tìm, và nó dần tới $0$.
:::

Mức $m_i / b_i$ là mức tài nguyên mà tại đó loài $i$ không tăng cũng không giảm. Loài thắng có thể giữ tài nguyên ở một mức mà tại đó mọi loài khác đều giảm. Các nhà sinh thái học thường viết $R^*$ cho mức này. Lưu ý rằng định lý không cần phương trình nào cho $R$: nó đúng trong một cái hồ có các mùa cũng như trong một bình nuôi ổn định.

::: example ex:lvco-chemostat (Một bình nuôi cấy liên tục với hai loài)
Một bình nuôi cấy liên tục là một bình mà môi trường nuôi cấy mới chảy vào với tốc độ $q$, và hỗn hợp chảy ra với cùng tốc độ ấy. Lấy mức cung cấp tài nguyên là $1$, và hai loài với các tốc độ hấp thụ $b_1 = 5$ và $b_2 = 2$. Theo đơn vị mà một đơn vị tài nguyên tạo ra một đơn vị của một loài, và với $q = 1$,
$$ R' = q(1 - R) - R(b_1 x_1 + b_2 x_2) , \qquad x_i' = x_i (b_i R - q) . $$
Các số này là số tự đặt ra. Mỗi loài chết với tốc độ $m_i = q = 1$, vì nó bị dòng chảy cuốn ra ngoài. Các mức hòa vốn là $1/5 = 0.2$ và $1/2 = 0.5$. Tổng $\Sigma = R + x_1 + x_2$ có $\Sigma' = q(1 - \Sigma)$, nên $\Sigma(t) = 1 + (\Sigma(0) - 1) e^{-qt}$ bị chặn. Các cỡ $x_i$ luôn dương, và $R$ luôn $\ge 0$, vì $R' = q > 0$ tại nơi $R = 0$. Vậy $x_1 \le \Sigma$ cũng bị chặn. Theo @thm:lvco-one-resource, loài 2 chết dần với tốc độ $b_2 (0.5 - 0.2) = 0.6$. Từ $(R, x_1, x_2) = (1, 0.01, 0.01)$, chương trình cho các giá trị sau.

| $t$ | $R$ | $x_1$ | $x_2$ |
| --- | --- | --- | --- |
| $5$ | $0.20046$ | $0.7968$ | $2.8685 \cdot 10^{-3}$ |
| $10$ | $0.20002$ | $0.79983$ | $1.4303 \cdot 10^{-4}$ |
| $20$ | $0.2$ | $0.8$ | $3.5457 \cdot 10^{-7}$ |
| $40$ | $0.2$ | $0.8$ | $2.1786 \cdot 10^{-12}$ |

Từ $t = 20$ đến $t = 40$, cỡ $x_2$ giảm theo hệ số $6.14 \cdot 10^{-6}$, và $e^{-0.6 \cdot 20} = 6.14 \cdot 10^{-6}$. Tài nguyên ổn định ở mức hòa vốn $0.2$ của loài thắng, và $x_1$ lấy phần cung cấp còn lại, $0.8$.

```go file=examples/C23/competition/chemostat.go region=chemostat
// Chemostat returns the field of the chemostat with the dilution rate q, the supply level 1
// and two species with the uptake rates b1 and b2, that is R' = q(1 - R) - R (b1 x1 + b2 x2)
// and x_i' = x_i (b_i R - q).
// The state is (R, x1, x2). The break-even level of species i is q/b_i.
func Chemostat(q, b1, b2 float64) Field {
    return func(z, dz []float64) {
        r, x1, x2 := z[0], z[1], z[2]
        dz[0] = q*(1-r) - r*(b1*x1+b2*x2)
        dz[1] = x1 * (b1*r - q)
        dz[2] = x2 * (b2*r - q)
    }
}
```
:::

::: pitfall pit:lvco-saturation (Một luật tăng trưởng bão hòa)
Các định lý của mục này cần một tốc độ tăng trưởng tuyến tính theo các tài nguyên. Hsu, Hubbell và Waltman nghiên cứu hai vật săn mồi trên một con mồi tăng trưởng theo luật logistic, trong đó mỗi vật săn mồi ăn với một tốc độ bão hòa khi con mồi tăng. Phần tóm tắt bài báo của họ viết: "Coexistence for the predators also appears possible for a wide range of parameters" (sự cùng tồn tại của các vật săn mồi cũng tỏ ra có thể xảy ra với một miền rộng các tham số) [@hsuhubbellwaltman1978]. Vậy với một tốc độ bão hòa, ta không thể chờ đợi kết luận của @thm:lvco-one-resource. Chứng minh của nó hỏng ở đẳng thức hiển thị đầu tiên, vì $x_i'/x_i$ không còn bằng $b_i R - m_i$.
:::

::: check chk:lvco-exclusion
1. Bốn loài sống nhờ hai tài nguyên. Vectơ $\mathbf{m}$ các tốc độ chết của chúng có thuộc không gian cột của $B$ với hầu hết mọi cách chọn $\mathbf{m}$ không?
2. Hai loài trên một tài nguyên có $b_1 = 3$, $m_1 = 0.6$ và $b_2 = 1$, $m_2 = 0.3$. Loài nào thắng, và loài thua giảm với tốc độ nào?
3. Trong @ex:lvco-three-on-two, giả sử $x_1$ và $x_2$ dần tới $0.4$ và $0.3$. Điều gì xảy ra với $x_3$?
:::
