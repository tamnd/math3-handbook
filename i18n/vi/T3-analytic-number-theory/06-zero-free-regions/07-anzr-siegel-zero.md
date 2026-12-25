---
title: "Một không điểm ngoại lệ có thể đến gần đến mức nào"
source: content/T3-analytic-number-theory/06-zero-free-regions/07-anzr-siegel-zero.md
source_hash: "b1377be2"
translator: agent
reviewed_by: ""
---

## Một cận hữu hiệu

Một không điểm $\beta$ gần $1$ làm cho $L(1, \chi)$ nhỏ, vì hàm số không có đủ chỗ để tăng giữa $\beta$ và $1$. Theo Mục 5.4, $L(1, \chi)$ không quá nhỏ. Vậy $\beta$ không quá gần $1$.

::: proposition prop:anzr-effective (Cận hữu hiệu cho một không điểm thực)
Có một hằng số $c_1 > 0$ mà ta có thể tính được, sao cho với mọi đặc trưng thực $\chi \neq \chi_0$ modulo $q$, mỗi không điểm thực $\beta$ của $L(s, \chi)$ thỏa mãn
$$ \beta \le 1 - \frac{c_1}{\sqrt q \, \log^3 q} . $$ {#eq:anzr-effective}
Với $q \ge 8$, ta có thể lấy $c_1 = \frac{1}{355}$.
:::

::: proof
*Đạo hàm.* Ta chứng minh rằng, với $q \ge 8$ và mọi đặc trưng $\chi \neq \chi_0$ modulo $q$,
$$ |L'(\sigma, \chi)| \le 3 \log^2 q \qquad \Big( \sigma \ge 1 - \frac{1}{\log q} \Big) . $$ {#eq:anzr-derivative-l}
Ta có $-L'(\sigma, \chi) = \sum_n \chi(n) \, n^{-\sigma} \log n$. Với $n \le q$, $n^{-\sigma} \le \frac1n n^{1/\log q} \le \frac en$. Như trong chứng minh của @eq:anzr-pole, tổng của $\frac{\log n}{n}$ theo $n \le q$ không vượt quá $\frac12 \log^2 q + \frac1e$. Với $n > q$, hàm $n^{-\sigma} \log n$ giảm, vì $\sigma \log q \ge \log q - 1 > 1$. Theo @eq:anch-trivial-sum, các tổng của $\chi(n)$ trên các khoảng có giá trị tuyệt đối không vượt quá $q$. Vậy bằng phép lấy tổng từng phần, các số hạng với $n > q$ thêm nhiều nhất $q \cdot q^{-\sigma} \log q \le e \log q$. Tổng cộng, số này không vượt quá $e \big( \frac12 \log^2 q + \frac1e + \log q \big)$. Chia cho $\log^2 q$. Thương lớn nhất khi $q = 8$, và ở đó nó bằng $2.90$.

*Định lý giá trị trung bình.* Giả sử $q \ge 8$. Nếu $\beta < 1 - \frac{1}{\log q}$, thì khẳng định đúng. Nếu không, $L(1, \chi) = L(1, \chi) - L(\beta, \chi) = (1 - \beta) L'(\xi, \chi)$ với một $\xi$ nào đó giữa $\beta$ và $1$. Theo @thm:anpr-lower-bound, $L(1, \chi) \ge \frac{1}{16 e^2 \sqrt q \, \log q}$. Chia số này cho $3 \log^2 q$. Vì $48 e^2 < 355$, ta được khẳng định. Chỉ có hữu hạn đặc trưng với $q < 8$, và $L(1, \chi) \neq 0$ với mỗi đặc trưng đó. Vậy một $c_1$ nhỏ hơn dùng được cho mọi $q$.
:::

Với $q = 163$, cận này là $1 - \beta \ge 1.67 \cdot 10^{-6}$. Với $q$ lớn, cận này nhỏ hơn nhiều so với độ rộng $\frac{c}{\log 2q}$ của miền. Mục 8.5 chứng minh một cận tốt hơn nhiều, $1 - \beta \ge C(\varepsilon) q^{-\varepsilon}$ với mọi $\varepsilon > 0$, nhưng hằng số của nó không hữu hiệu: chứng minh không cho cách nào để tính nó.

## Một thế giới có không điểm ngoại lệ

Ta sẽ thấy gì nếu $L(s, \chi_1)$ modulo $q$ có một không điểm $\beta_1$ gần $1$? Chương 8 chứng minh một công thức cho các số nguyên tố trong lớp $a$ với $\gcd(a, q) = 1$. Hai số hạng đầu của công thức là
$$ \frac{x}{\varphi(q)} \Big( 1 - \chi_1(a) \frac{x^{\beta_1 - 1}}{\beta_1} \Big) . $$ {#eq:anzr-two-terms}
Chừng nào $x^{\beta_1 - 1}$ còn gần $1$, các lớp với $\chi_1(a) = 1$ hầu như không có số nguyên tố nào, còn các lớp với $\chi_1(a) = -1$ có gấp đôi tỉ lệ thông thường của mình. Với $1 - \beta_1 = 10^{-6}$ và $x = 10^{100}$, số $x^{\beta_1 - 1}$ bằng $0.99977$. Các số nguyên tố chỉ trở nên phân bố đều khi $x$ vượt quá $e^{1/(1 - \beta_1)}$, một số có $434\,295$ chữ số.

Các môđun nhỏ cho thấy một dạng yếu của hiện tượng này. Bảng sau đếm các số nguyên tố $p \le x$ theo dấu của $\chi_{-163}(p)$.

| $x$ | $100$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ |
|---|---|---|---|---|---|
| $\chi_{-163}(p) = -1$ | $17$ | $96$ | $631$ | $4804$ | $39199$ |
| $\chi_{-163}(p) = 1$ | $8$ | $71$ | $597$ | $4787$ | $39298$ |

Mọi số nguyên tố dưới $41$ đều có dấu $-1$. Vì thế tích $\prod_p (1 - \chi(p) p^{-1})^{-1}$ bắt đầu bằng các thừa số nhỏ, và $L(1, \chi_{-163}) = 0.2461$ nhỏ. Nhưng hiệu ứng này kết thúc sớm (xem thêm @exr:anzr-small-l-one).

::: check chk:anzr-siegel-zero
1. Cho $q = 10^6$. So sánh cận của @prop:anzr-effective với $\frac{1}{\log q}$.
2. Vì sao $L'(\xi, \chi)$ dương trong chứng minh vừa rồi?
:::
