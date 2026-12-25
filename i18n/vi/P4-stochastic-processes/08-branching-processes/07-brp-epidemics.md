---
title: Dịch bệnh như các quá trình phân nhánh
source: content/P4-stochastic-processes/08-branching-processes/07-brp-epidemics.md
source_hash: "5f5962e0"
translator: agent
reviewed_by: ""
---

Một người bị nhiễm bệnh đến một thị trấn. Hoặc bệnh sớm biến mất, hoặc nó lan khắp thị trấn. Bây giờ ta đọc quá trình phân nhánh theo cách này: các con của một cá thể là những người mà nó lây nhiễm. Nhưng một thị trấn là hữu hạn, và không ai bị nhiễm hai lần.

::: definition def:brp-reed-frost (Mô hình Reed-Frost)
Cho $n \ge 1$ và $0 \le p \le 1$. Trong **mô hình Reed-Frost**, thế hệ 0 gồm một người đang nhiễm, và $n$ người khác là dễ nhiễm. Mỗi người đang nhiễm lây nhiễm cho mỗi người dễ nhiễm với xác suất $p$, độc lập với mọi cặp khác. Những người mới bị nhiễm là những người đang nhiễm của thế hệ tiếp theo, còn những người của thế hệ cũ thì miễn dịch. Dịch bệnh kết thúc khi một thế hệ không có người đang nhiễm nào. Quy mô cuối cùng $T$ của nó là tổng số người bị nhiễm, kể cả người đầu tiên.
:::

::: lean def:brp-reed-frost
:::

Nếu có $i$ người đang nhiễm thì một người dễ nhiễm thoát được với xác suất $(1 - p)^i$. Chương trình dùng điều này.

::: algorithm alg:brp-reed-frost (Quy mô cuối cùng của một dịch bệnh)

```go file=examples/P4/branching/branching.go region=reedfrost
// ReedFrost simulates an epidemic from one infective and n susceptibles.
// It returns the final size, which counts the first infective.
func ReedFrost(n int, p float64, rng *rand.Rand) int {
    susceptible, infective := n, 1
    for infective > 0 {
        hit := 1 - math.Pow(1-p, float64(infective))
        infective = 0
        for range susceptible {
            if rng.Float64() < hit {
                infective++
            }
        }
        susceptible -= infective
    }
    return n + 1 - susceptible
}
```
:::

::: lean alg:brp-reed-frost
:::

::: definition def:brp-reproduction (Số sinh sản cơ bản) {lean="none: thư viện này chỉ có công thức, chưa có số người bị lây trung bình"}
Ta gọi số người trung bình mà một người đang nhiễm lây nhiễm, khi mọi người khác đều dễ nhiễm, là **số sinh sản cơ bản** $R_0$. Trong mô hình Reed-Frost, $R_0 = np$.
:::

@fig:brp-epidemic cho thấy quy mô cuối cùng của 10 000 dịch bệnh mô phỏng với $n = 1000$. Với $R_0 = 0.8$, khoảng 97 phần trăm có nhiều nhất 25 ca, và dịch lớn nhất có 167 ca. Với $R_0 = 2$, một dịch bệnh hoặc ở dưới 25 ca, hoặc lây nhiễm cho khoảng 800 người. Không có gì nằm ở giữa.

::: figure fig:brp-epidemic {fig=p4-brp-epidemic width=1.0 panels=2}
Quy mô cuối cùng của 10 000 dịch bệnh mô phỏng trong $n = 1000$ người dễ nhiễm. Mỗi thanh gom 25 giá trị quy mô, và chiều cao của nó là tỉ lệ các dịch bệnh. (a) Với $R_0 = 0.8$, các thanh giảm nhanh. (b) Với $R_0 = 2$ có hai nhóm: khoảng 0.2 số dịch bệnh ở dưới 25 ca, và trong các dịch còn lại có từ 691 đến 862 người bị nhiễm.
:::

## Vì sao giai đoạn đầu là một quá trình phân nhánh

Với $p = R_0/n$, số người mà người đầu tiên lây nhiễm có phân phối $\operatorname{Bin}(n, R_0/n)$, gần với phân phối Poisson với trung bình $R_0$ (@thm:poisson-limit). Chừng nào còn ít người bị nhiễm, điều này cũng đúng với mỗi người đang nhiễm về sau. Gọi $N$ là tổng số con cháu của quá trình phân nhánh có số con phân phối Poisson với trung bình $R_0$, và gọi $q$ là xác suất tuyệt chủng của nó.

::: theorem thm:brp-epidemic (Giai đoạn đầu của một dịch bệnh) {lean="none: phép ghép cặp dịch bệnh với một quá trình phân nhánh là dài và Lean chưa có"}
Cố định $R_0 > 0$, và cho $p = R_0/n$ với $n \ge R_0$. Với $1 \le k \le n$,
$$ \lvert \mathbb{P}(T > k) - \mathbb{P}(N > k) \rvert \le (R_0 + R_0^2) \, \frac{k^2}{n} . $$
Vậy nếu $k_n \to \infty$ và $k_n^2 / n \to 0$ thì $\mathbb{P}(T > k_n) \to 1 - q$.
:::

::: proof
*Thứ tự không quan trọng.* Tung một đồng xu cho mỗi cặp người, với xác suất $p$ cho “tiếp xúc”. Một tiếp xúc truyền bệnh ngay khi một trong hai người đang nhiễm và người kia dễ nhiễm. Những người bị nhiễm sau cùng là những người được một chuỗi tiếp xúc nối với người đầu tiên. Vậy ta có thể xử lý từng người bị nhiễm một từ một danh sách, như trong @sec:brp-progeny. Ở mỗi bước, ta lấy một người ra khỏi danh sách, tung các đồng xu tới mọi người chưa bị nhiễm, và thêm những người mới bị nhiễm vào danh sách. Số người từng được đưa vào danh sách là $T$.

*Một bước.* Giả sử cho tới lúc này có nhiều nhất $k$ người đã bị nhiễm, sao cho $n - a$ người vẫn còn dễ nhiễm với $a \le k - 1$. Khi biết quá khứ, người được lấy ra khỏi danh sách lây nhiễm cho $X$ người với $X \sim \operatorname{Bin}(n - a, p)$. Ba phân phối gần nhau theo biến phân toàn phần. Một biến $\operatorname{Bin}(n, p)$ là tổng của $\operatorname{Bin}(n - a, p)$ và $a$ đồng xu nữa, nên nó khác đi với xác suất nhiều nhất $ap$. Với một đồng xu, khoảng cách tới phân phối Poisson với trung bình $p$ là $p - p e^{-p} \le p^2$: chỉ giá trị 1 là có khả năng cao hơn đối với đồng xu. Phân phối Poisson với trung bình $np$ là phân phối của tổng $n$ biến như vậy, nên khoảng cách của nó tới $\operatorname{Bin}(n, p)$ nhiều nhất là $n p^2$. Tổng cộng,
$$ d_{TV}\big( \operatorname{Bin}(n - a, p), \operatorname{Poisson}(R_0) \big) \le (k - 1) p + n p^2 = \frac{(k - 1) R_0 + R_0^2}{n} . $$
Hai phân phối $\mu$ và $\nu$ trên $\{0, 1, 2, \ldots\}$ với khoảng cách $d = d_{TV}(\mu, \nu) > 0$ có một phép ghép cặp (@def:coupling) khác nhau với xác suất nhiều nhất $d$. Với xác suất $\min(\mu(j), \nu(j))$, cả hai biến đều bằng $j$. Tổng các số này là $1 - d$. Với xác suất $d$ còn lại, chọn hai giá trị từ các phân phối $(\mu - \nu)^+/d$ và $(\nu - \mu)^+/d$. Khi biết quá khứ, dùng cách này cho phân phối của $X$ và cho $\operatorname{Poisson}(R_0)$. Phân phối của biến thứ hai $\xi$ không phụ thuộc vào quá khứ, nên $\xi$ độc lập với quá khứ, và $X \ne \xi$ có xác suất nhiều nhất là xác suất ở trên.

*Mọi bước.* Cho dịch bệnh và quá trình phân nhánh chạy cùng nhau với các phép ghép cặp này, chừng nào $X = \xi$ và có nhiều nhất $k$ người bị nhiễm. Trong khi điều này còn đúng, hai danh sách bằng nhau. Trong thời gian này có nhiều nhất $k$ người được lấy ra khỏi danh sách. Nếu không bước nào hỏng thì cả hai tổng đều lớn hơn $k$, hoặc cả hai quá trình kết thúc với cùng một tổng nhiều nhất là $k$. Vậy $\{T > k\}$ và $\{N > k\}$ chỉ khác nhau nếu có một bước hỏng, với xác suất nhiều nhất
$$ k \cdot \frac{(k - 1) R_0 + R_0^2}{n} \le (R_0 + R_0^2) \frac{k^2}{n} . $$
Cuối cùng, $\mathbb{P}(N > k_n) \to \mathbb{P}(N = \infty) = 1 - q$ khi $k_n \to \infty$.
:::

Định lý giải thích hình ảnh này. Nếu $R_0 \le 1$ thì $q = 1$, và trong một thị trấn lớn, dịch bệnh vẫn nhỏ với xác suất cao. Nếu $R_0 > 1$ thì có một đợt bùng phát với hơn $k_n$ người với xác suất khoảng $1 - q$. Với $R_0 = 2$, xác suất này là $1 - 0.2032 = 0.7968$. Trong 20 000 dịch bệnh mô phỏng với $n = 1000$, một tỉ lệ $0.794$ có hơn 100 ca.

::: example ex:brp-city (Một đợt bùng phát trong một thành phố)
Cho $n = 10^6$ và $R_0 = 2$. Với $k = 20$, cận là $6 \cdot 400 / 10^6 = 0.0024$. Phân phối Borel cho $\mathbb{P}(N > 20) = 0.7968$, bằng $1 - q$ tới bốn chữ số. Vậy có hơn 20 người bị nhiễm với xác suất nằm giữa $0.794$ và $0.800$. Nếu một dòng của quá trình phân nhánh đã đạt tổng 21 thì gần như chắc chắn nó không bao giờ kết thúc. Vậy quá trình phân nhánh đưa ra quyết định trong 20 cá thể đầu tiên. Cho tới thời điểm này, dịch bệnh hành xử khác đi với xác suất nhiều nhất $0.0024$.
:::

Định lý không nói gì về quy mô của một đợt bùng phát, vì phép ghép cặp hỏng khi $k$ có cỡ $\sqrt n$. Các đợt bùng phát mô phỏng có quy mô trung bình 798, khoảng $0.797$ của thị trấn. Với $R_0 > 1$, tỉ lệ người bị nhiễm trong một đợt bùng phát tiến tới nghiệm dương $z$ của
$$ 1 - z = e^{-R_0 z} . $$ {#eq:brp-final-size}
Ta không chứng minh điều này. Andersson và Britton bàn về các giới hạn như vậy [@anderssonbritton2000, Chapter 4]. Phương trình này là $f(s) = s$ với $s = 1 - z$, nên $z = 1 - q$: trong mô hình này, tỉ lệ bị nhiễm trong một đợt bùng phát bằng xác suất có một đợt bùng phát.

::: check chk:brp-epidemics
1. Với $R_0 = 0.8$ và $n = 1000$, cận của định lý tại $k = 5$ là $0.036$. Một mô phỏng 100 000 dịch bệnh cho $\mathbb{P}(T > 5) = 0.2081$, và phân phối Borel cho $\mathbb{P}(N > 5) = 0.2073$. Điều này có nhất quán không?
2. Ba người bị nhiễm đến một thị trấn lớn, và $R_0 = 2$. Khả năng có một đợt bùng phát là bao nhiêu?
3. Vì sao $k_n = \sqrt n$ quá lớn đối với định lý?
:::
