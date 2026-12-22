---
title: Tính giá trị một đa thức
source: content/C1-numerical-analysis/01-floating-point/07-flp-horner.md
source_hash: "dc30dcb5"
translator: agent
reviewed_by: ""
---

Khai triển $(x - 2)^9$ theo định lý nhị thức:
$$ p(x) = x^9 - 18 x^8 + 144 x^7 - 672 x^6 + 2016 x^5 - 4032 x^4 + 5376 x^3 - 4608 x^2 + 2304 x - 512 . $$
Các hệ số được lưu chính xác. Tại $x = 2.01$, độ chính xác kép cho $-3.752 \cdot 10^{-12}$, trong khi giá trị đúng là $10^{-18}$. Mục này tính giá trị một đa thức theo cách tốt nhất đã biết, giải thích vì sao kết quả vẫn sai, và để chương trình tự nói cho ta biết điều đó.

## Lược đồ Horner

Các hệ số của một đa thức $p(x) = a_0 + a_1 x + \dots + a_n x^n$ có thể được lồng nhau thành
$$ p(x) = a_0 + x \Bigl( a_1 + x \bigl( a_2 + \dots + x (a_{n - 1} + x a_n) \cdots \bigr) \Bigr) . $$ {#eq:flp-nested}

::: definition def:flp-horner (Lược đồ Horner)
**Lược đồ Horner** tính giá trị $p(x) = \sum_{i = 0}^{n} a_i x^{i}$ bằng hệ thức truy hồi
$$ q_n = a_n , \qquad q_i = x \, q_{i + 1} + a_i \quad (i = n - 1, \dots, 0) , $$ {#eq:flp-horner}
và trả về $q_0 = p(x)$.
:::

::: lean def:flp-horner
:::

Nó cần $n$ phép nhân và $n$ phép cộng, so với $2n$ phép nhân khi cộng các số hạng với một lũy thừa $x^{i}$ được cập nhật dần. A. Ostrowski chứng minh năm 1954 với $n \le 4$, và V. Pan năm 1966 với mọi $n$, rằng không phương pháp nào chỉ dùng phép cộng và phép nhân lại cần ít hơn $n$ phép nhân cho mọi đa thức [@knuth1997, Section 4.6.4].

::: example ex:flp-horner-hand (Lược đồ Horner bằng tay)
Lấy $p(x) = 2x^3 - 6x^2 + 2x - 1$ tại $x = 3$. Khi đó $q_3 = 2$, $q_2 = 3 \cdot 2 - 6 = 0$, $q_1 = 3 \cdot 0 + 2 = 2$ và $q_0 = 3 \cdot 2 - 1 = 5$, nên $p(3) = 5$. Các số $2, 0, 2$ cho thương: $p(x) = (x - 3)(2x^2 + 2) + 5$. Đây là phép chia tổng hợp, mà Chương 2 dùng để hạ bậc sau khi tìm được một nghiệm.
:::

Một phản ví dụ: dạng $(x - 2)^9$ không phải là lược đồ Horner. Gần $x = 2$, phép trừ $x - 2$ là chính xác theo @lem:flp-sterbenz, nên dạng này có sai số tương đối không quá $\gamma_8$. Dạng khai triển mô tả cùng hàm đó kém hơn, giống như các hệ số của đa thức Wilkinson.

## Sai số ngược của lược đồ Horner

::: theorem thm:flp-horner-backward (Lược đồ Horner ổn định ngược)
Cho $a_0, \dots, a_n$ và $x$ là các số của $F$ với $2nu < 1$, và cho $\hat{q}_0$ là giá trị của $p(x)$ tính bằng @eq:flp-horner theo mô hình chuẩn. Khi đó
$$ \hat{q}_0 = \sum_{i = 0}^{n} a_i (1 + \theta_i) x^{i} , \qquad \lvert \theta_i \rvert \le \gamma_{2n} , $$ {#eq:flp-horner-backward}
và do đó
$$ \lvert \hat{q}_0 - p(x) \rvert \le \gamma_{2n} \sum_{i = 0}^{n} \lvert a_i \rvert \lvert x \rvert^{i} . $$ {#eq:flp-horner-forward}
:::

::: proof
Mỗi bước làm tròn hai lần: $\hat{q}_i = \bigl( x \hat{q}_{i + 1} (1 + \epsilon_i) + a_i \bigr)(1 + \delta_i)$ với $\lvert \epsilon_i \rvert, \lvert \delta_i \rvert \le u$, và $\hat{q}_n = a_n$. Khai triển hệ thức truy hồi từ $i = n - 1$ xuống đến $0$:
$$ \hat{q}_0 = \sum_{i = 0}^{n - 1} a_i x^{i} (1 + \delta_i) \prod_{j = 0}^{i - 1} (1 + \epsilon_j)(1 + \delta_j) + a_n x^{n} \prod_{j = 0}^{n - 1} (1 + \epsilon_j)(1 + \delta_j) . $$
Hệ số $a_i$ với $i < n$ mang $2i + 1 \le 2n - 1$ thừa số, và $a_n$ mang $2n$ thừa số. Theo @lem:nla-gamma, mỗi tích là $1 + \theta_i$ với $\lvert \theta_i \rvert \le \gamma_{2n}$. Cận thuận suy ra từ bất đẳng thức tam giác.
:::

::: lean thm:flp-horner-backward
:::

Vậy giá trị tính được là chính xác với các hệ số bị thay đổi không quá $\gamma_{2n}$, hoặc $\gamma_n$ khi dùng phép nhân cộng hợp nhất. Số điều kiện của $p(x)$ dưới các thay đổi tương đối của các hệ số là
$$ \operatorname{cond}(p, x) = \frac{\sum_{i = 0}^{n} \lvert a_i x^{i} \rvert}{\lvert p(x) \rvert} , $$ {#eq:flp-cond-poly}
và @eq:flp-horner-forward là quy tắc của @thm:flp-forward-backward: sai số tương đối không quá $\gamma_{2n} \operatorname{cond}(p, x)$. Với $(x - 2)^9$, các dấu đan xen, nên tổng là $(x + 2)^9$ và $\operatorname{cond}(p, 2.01) = 401^9 \approx 2.7 \cdot 10^{23}$. Ngay cả $u$ nhân với số này cũng là $3 \cdot 10^{7}$, nên không chữ số nào đáng tin.

## Một cận sai số chạy cùng phép tính

Cận @eq:flp-horner-forward đúng trước khi chương trình chạy, và nó thường bi quan đến một thừa số gần $n$. Một cận sai số chạy cùng phép tính được tính cùng với giá trị, từ các con số xuất hiện trong phép tính [@higham2002, Section 5.1]. Theo dạng thứ hai của mô hình, $t_i = \operatorname{fl}(x \hat{q}_{i + 1})$ thỏa mãn $t_i (1 + \epsilon_i) = x \hat{q}_{i + 1}$ và $\hat{q}_i (1 + \delta_i) = t_i + a_i$. Vậy
$$ \hat{q}_i = x \hat{q}_{i + 1} + a_i + f_i , \qquad f_i = -\epsilon_i t_i - \delta_i \hat{q}_i , \qquad \lvert f_i \rvert \le u \bigl( \lvert t_i \rvert + \lvert \hat{q}_i \rvert \bigr) . $$
Các sai số $e_i = \hat{q}_i - q_i$ thỏa mãn $e_n = 0$ và $e_i = x e_{i + 1} + f_i$, nên $e_0 = \sum_{i = 0}^{n - 1} x^{i} f_i$. Với $\lvert t_i \rvert \le \lvert x \rvert \lvert \hat{q}_{i + 1} \rvert$ đến bậc nhất, điều này cho
$$ \lvert \hat{q}_0 - p(x) \rvert \le u \Bigl( 2 \sum_{i = 0}^{n} \lvert \hat{q}_i \rvert \lvert x \rvert^{i} - \lvert \hat{q}_0 \rvert - \lvert \hat{q}_n \rvert \lvert x \rvert^{n} \Bigr) . $$ {#eq:flp-running}
Tổng được tính bằng một hệ thức truy hồi Horner riêng, $\mu_n = \lvert \hat{q}_n \rvert / 2$ và $\mu_i = \lvert x \rvert \mu_{i + 1} + \lvert \hat{q}_i \rvert$. Khi đó $2 \mu_0 - \lvert \hat{q}_0 \rvert$ là biểu thức trong ngoặc của @eq:flp-running.

::: algorithm alg:flp-horner-running (Lược đồ Horner với một cận sai số chạy cùng phép tính)
1. $q \leftarrow a_n$, $\mu \leftarrow \lvert q \rvert / 2$
2. với $i = n - 1, \dots, 0$
3. | $q \leftarrow x q + a_i$
4. | $\mu \leftarrow \lvert x \rvert \mu + \lvert q \rvert$
5. trả về $q$ và cận $u (2 \mu - \lvert q \rvert)$
:::

Cận này bỏ qua các số hạng bậc $u^2$, như các sai số làm tròn của $\mu$, và làm công việc tăng gấp đôi. Trong Go:

```go file=examples/C1/floating/horner.go region=horner
n := len(a) - 1
p = a[n]
mu := math.Abs(p) / 2
for i := n - 1; i >= 0; i-- {
    p = float64(p*x) + a[i] // float64(): no fused multiply-add
    mu = mu*math.Abs(x) + math.Abs(p)
}
bound = U * (2*mu - math.Abs(p))
return p, bound
```

Phép chuyển kiểu `float64(p*x)` ngăn Go hợp nhất tích và tổng, nên các chữ số giống nhau trên mọi bộ xử lý. Với $(x - 2)^9$ tại $x = 2.01$, ví dụ Go in ra giá trị, cận chạy cùng phép tính và giá trị đúng:

```text
-3.752e-12 2.971e-11 1.000e-18
```

Giá trị bị sai, nhưng chương trình biết điều đó: cận lớn hơn giá trị. Cận tiên nghiệm là $\gamma_{18} \, 4.01^9 \approx 5.4 \cdot 10^{-10}$, lớn hơn mười tám lần. @fig:flp-horner cho thấy nhiều điểm gần $2$.

::: figure fig:flp-horner {fig=c1-flp-horner width=0.9}
Các giá trị của $(x - 2)^9$ ở dạng khai triển, tính bằng lược đồ Horner trong độ chính xác kép tại 8000 điểm của $[1.92, 2.08]$ (các chấm), theo đơn vị $10^{-10}$. Đường cong đúng có màu nhấn, nằm giữa các đường mảnh tại cộng và trừ cận sai số chạy cùng phép tính của @alg:flp-horner-running, và mọi giá trị tính được đều nằm giữa chúng.
:::

Gần một nghiệm bội, các giá trị là nhiễu có độ lớn khoảng $u \sum \lvert a_i x^{i} \rvert$. Chương 2 gặp nhiễu này như giới hạn độ chính xác của phương pháp Newton, và dùng cận chạy cùng phép tính để dừng phương pháp.

::: pitfall pit:flp-power-form
Đừng lưu một đa thức bằng các hệ số đơn thức của nó khi bạn biết một dạng tốt hơn. Hãy giữ dạng nhân tử, hoặc dùng các cơ sở của Chương 3 và 4, những cơ sở có điều kiện tốt trên một khoảng.
:::

::: check chk:flp-horner
1. Tính giá trị của $p(x) = x^3 - 2x + 5$ tại $x = -2$ bằng lược đồ Horner và cho biết thương của $p$ cho $x + 2$.
2. @eq:flp-horner thực hiện bao nhiêu lần làm tròn với một đa thức bậc $n$?
3. Tìm $\operatorname{cond}(p, x)$ của @eq:flp-cond-poly với $p(x) = 1 + x + x^2$ tại $x = 1$, và giải thích giá trị đó.
:::
