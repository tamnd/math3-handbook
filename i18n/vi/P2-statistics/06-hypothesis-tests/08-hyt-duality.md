---
title: Kiểm định, khoảng tin cậy và nhiều kiểm định
source: content/P2-statistics/06-hypothesis-tests/08-hyt-duality.md
source_hash: "05c47a17"
translator: agent
reviewed_by: ""
---

Dữ liệu giấc ngủ cho khoảng $t$ 95 phần trăm $[0.70, 2.46]$ trong Chương 5 và giá trị p 0.0028 cho $\mu = 0$ trong @sec:hyt-t-tests. Hai kết quả khớp nhau: 0 nằm ngoài khoảng, và kiểm định bác bỏ 0 ở mức 0.05. Đây không phải là tình cờ. Một tập tin cậy là tập các giá trị tham số mà một họ kiểm định không bác bỏ.

## Tính đối ngẫu

::: theorem thm:hyt-duality (Kiểm định và tập tin cậy)
1. Với mỗi $\theta_0 \in \Theta$, cho $A(\theta_0)$ là miền chấp nhận của một kiểm định ở mức $\alpha$ của $H_0 : \theta = \theta_0$. Khi đó
$$ C(x) = \{\theta_0 \in \Theta : x \in A(\theta_0)\} $$
là một tập tin cậy với mức $1 - \alpha$.
2. Cho $C(X)$ là một tập tin cậy với mức $1 - \alpha$. Với mỗi $\theta_0$, kiểm định bác bỏ $H_0 : \theta = \theta_0$ khi $\theta_0 \notin C(X)$ có mức $\alpha$.
:::

::: proof
Với phần 1, $\theta \in C(x)$ khi và chỉ khi $x \in A(\theta)$. Vậy với mọi $\theta$,
$$ P_\theta\bigl(\theta \in C(X)\bigr) = P_\theta\bigl(X \in A(\theta)\bigr) \ge 1 - \alpha , $$
vì kiểm định của $\theta$ bác bỏ một $\theta$ đúng với xác suất không vượt quá $\alpha$. Đây là @def:cint-confidence-set. Với phần 2, kiểm định bác bỏ một $\theta_0$ đúng với xác suất $P_{\theta_0}(\theta_0 \notin C(X)) \le \alpha$.
:::

::: lean thm:hyt-duality
:::

Chứng minh chỉ có hai dòng, nhưng định lý nối mọi kiểm định của chương này với một khoảng và ngược lại. @fig:hyt-duality cho thấy điều này với phương sai của một mẫu chuẩn. Trong mặt phẳng $(\sigma^2, s^2)$, kiểm định của $\sigma^2 = \sigma_0^2$ với 9 bậc tự do chấp nhận khi
$$ 0.300\, \sigma_0^2 \le s^2 \le 2.114\, \sigma_0^2 , $$
vì $\frac{9 s^2}{\sigma_0^2}$ có phân phối $\chi^2(9)$ dưới $H_0$, với $\chi^2_{9, 0.975} = 2.700$ và $\chi^2_{9, 0.025} = 19.023$. Các miền này tạo thành một dải. Một lát cắt thẳng đứng qua dải tại $\sigma_0^2$ là miền chấp nhận của một kiểm định. Một lát cắt nằm ngang tại $s^2$ quan sát được là tập tin cậy. Với các hiệu số giấc ngủ, $s^2 = 1.513$, và lát cắt là $[0.716, 5.042]$, khoảng của @prop:cint-variance-interval.

::: figure fig:hyt-duality {fig=p2-hyt-duality width=1}
Dải chấp nhận của các kiểm định của $\sigma^2 = \sigma_0^2$ ở mức 0.05 với 9 bậc tự do, nằm giữa các đường $s^2 = 0.300\,\sigma_0^2$ và $s^2 = 2.114\,\sigma_0^2$. Đoạn thẳng đứng tại $\sigma_0^2 = 2$ là miền chấp nhận $[0.600, 4.227]$ của một kiểm định. Đoạn nằm ngang tại $s^2 = 1.513$ là khoảng tin cậy 95 phần trăm $[0.716, 5.042]$.
:::

Các khoảng của Chương 5 đến từ các kiểm định theo cách này. Khoảng $t$ là tập các $\mu_0$ mà kiểm định t hai phía chấp nhận. Khoảng hợp lý là tập các $\theta_0$ mà kiểm định tỉ số hợp lý của @sec:hyt-likelihood-ratio chấp nhận. Khoảng điểm Wilson đảo ngược kiểm định điểm. Một khoảng báo cáo nhiều hơn một kiểm định: nó cho thấy mọi giá trị mà dữ liệu không bác bỏ, không chỉ một giá trị.

## Nhiều kiểm định

Một nghiên cứu kiểm định $m$ giả thuyết, mỗi giả thuyết ở mức $\alpha$, có xác suất lớn hơn để xảy ra một bác bỏ sai nào đó. Với 20 kiểm định độc lập của các giả thuyết không đúng ở mức 0.05, xác suất có ít nhất một lần bác bỏ là $1 - 0.95^{20} = 0.64$.

::: definition def:hyt-fwer (Tỉ lệ sai lầm theo họ)
Với các kiểm định của $m$ giả thuyết không $H_1, \ldots, H_m$, **tỉ lệ sai lầm theo họ** là xác suất để ít nhất một giả thuyết không đúng bị bác bỏ. Một thủ tục kiểm soát nó ở mức $\alpha$ khi xác suất này không vượt quá $\alpha$, bất kể tập các giả thuyết không đúng là gì.
:::

::: lean def:hyt-fwer
:::

S22 đã gặp hiệu chỉnh Bonferroni: kiểm định mỗi giả thuyết ở mức $\frac{\alpha}{m}$. Theo cận hợp (@thm:union-bound), tỉ lệ sai lầm theo họ không vượt quá $m_0 \cdot \frac\alpha m \le \alpha$, trong đó $m_0$ là số giả thuyết không đúng. Đây là dạng kiểm định của @prop:cint-bonferroni, và Carlo Emilio Bonferroni chứng minh các bất đẳng thức đằng sau nó năm 1936 [@bonferroni1936]. Hiệu chỉnh này làm mỗi kiểm định chặt hơn nhiều. Năm 1979, Sture Holm tìm ra một thủ tục có cùng bảo đảm nhưng bác bỏ nhiều hơn [@holm1979].

::: algorithm alg:hyt-holm (Thủ tục Holm)
Đầu vào: các giá trị p $p_1, \ldots, p_m$ và một mức $\alpha$. Đầu ra: tập các giả thuyết bị bác bỏ.

1. Sắp xếp các giá trị p: $p_{(1)} \le p_{(2)} \le \cdots \le p_{(m)}$, với các giả thuyết $H_{(1)}, \ldots, H_{(m)}$.
2. Với $j = 1, 2, \ldots, m$: nếu $p_{(j)} \le \frac{\alpha}{m - j + 1}$, bác bỏ $H_{(j)}$; nếu không thì dừng.
3. Trả về các giả thuyết bị bác bỏ.
:::

Ngưỡng đầu tiên là ngưỡng Bonferroni $\frac\alpha m$. Mỗi lần bác bỏ bớt một giả thuyết khỏi số đếm, và ngưỡng tiếp theo chia $\alpha$ cho số giả thuyết còn lại. Hàm Go `Holm` của `examples/P2/hypothesis` thực hiện các bước này.

```go file=examples/P2/hypothesis/hypothesis.go region=holm
m := len(p)
idx := make([]int, m)
for i := range idx {
    idx[i] = i
}
sort.Slice(idx, func(a, b int) bool { return p[idx[a]] < p[idx[b]] })
rej := make([]bool, m)
for k, i := range idx {
    if p[i] > alpha/float64(m-k) {
        break // the first acceptance stops the procedure
    }
    rej[i] = true
}
```

::: proposition prop:hyt-holm (Thủ tục Holm kiểm soát sai lầm theo họ)
Cho mỗi $p_i$ thỏa mãn $P(p_i \le u) \le u$ với mọi $u \in [0, 1]$ khi $H_i$ đúng. Khi đó thủ tục Holm kiểm soát tỉ lệ sai lầm theo họ ở mức $\alpha$, với mọi kiểu phụ thuộc giữa các giá trị p. Nó bác bỏ mọi giả thuyết mà hiệu chỉnh Bonferroni bác bỏ.
:::

::: proof
Cho $I_0$ là tập các giả thuyết không đúng, có $m_0 \ge 1$ phần tử; nếu $m_0 = 0$ thì không có bác bỏ sai nào. Cho $E$ là biến cố $p_i > \frac{\alpha}{m_0}$ với mọi $i \in I_0$. Theo cận hợp và giả thiết,
$$ P(E^c) \le \sum_{i \in I_0} P\Bigl(p_i \le \frac{\alpha}{m_0}\Bigr) \le m_0 \cdot \frac{\alpha}{m_0} = \alpha . $$
Ta chứng minh rằng trên $E$, thủ tục không bác bỏ giả thuyết không đúng nào. Cho $j$ là vị trí trong danh sách đã sắp xếp của giá trị p nhỏ nhất của một giả thuyết không đúng. $j - 1$ giả thuyết đứng trước nó là các giả thuyết không sai, nên $j - 1 \le m - m_0$, và $\frac{\alpha}{m - j + 1} \le \frac{\alpha}{m_0}$. Trên $E$, $p_{(j)} > \frac{\alpha}{m_0} \ge \frac{\alpha}{m - j + 1}$, nên thủ tục dừng tại bước $j$ hoặc trước đó, và không giả thuyết không đúng nào bị bác bỏ. Vậy xác suất của một bác bỏ sai không vượt quá $P(E^c) \le \alpha$.

Với khẳng định thứ hai, hiệu chỉnh Bonferroni bác bỏ các giả thuyết có $p_i \le \frac\alpha m$, là những giả thuyết đứng đầu trong danh sách đã sắp xếp. Mỗi ngưỡng $\frac{\alpha}{m - j + 1}$ ít nhất bằng $\frac{\alpha}{m}$, nên thủ tục Holm không dừng trước khi đã bác bỏ tất cả chúng.
:::

::: lean prop:hyt-holm
:::

Giả thiết về các $p_i$ đúng theo @thm:hyt-p-uniform. Đây là **thủ tục Holm**. Chứng minh không dùng tính độc lập: cận hợp đúng với mọi biến cố. Một kiểm thử Go kiểm tra khẳng định thứ hai trên 2000 bộ giá trị p ngẫu nhiên với một hạt giống cố định.

::: example ex:hyt-ten-p-values (Mười giá trị p)
Một nghiên cứu so sánh mười chỉ số giữa hai nhóm và tìm được các giá trị p đã sắp xếp
$$ 0.001, \; 0.004, \; 0.006, \; 0.009, \; 0.020, \; 0.041, \; 0.12, \; 0.27, \; 0.48, \; 0.81 . $$
Ở mức 0.05, sáu giá trị nhỏ hơn 0.05. Ngưỡng Bonferroni là 0.005, và nó bác bỏ hai giả thuyết. Các ngưỡng của Holm là $\frac{0.05}{10} = 0.005$, $\frac{0.05}{9} = 0.00556$, $\frac{0.05}{8} = 0.00625$ và $\frac{0.05}{7} = 0.00714$. Ba giá trị p đầu tiên vượt qua, và 0.009 không qua, nên Holm bác bỏ ba giả thuyết (@fig:hyt-multiple).
:::

::: figure fig:hyt-multiple {fig=p2-hyt-multiple width=1}
Mười giá trị p đã sắp xếp của @ex:hyt-ten-p-values trên thang lôgarit, với ngưỡng Bonferroni 0.005 (nét đứt) và các ngưỡng tăng dần của Holm $\frac{0.05}{10 - j + 1}$ (bậc thang). Bonferroni bác bỏ hai giả thuyết đầu, Holm bác bỏ ba giả thuyết đầu; giá trị p thứ tư, 0.009, nằm trên bậc thang và làm thủ tục dừng lại.
:::

::: pitfall pit:hyt-significant-not-important (Có ý nghĩa không có nghĩa là quan trọng)
Với $n = 10{,}000$ giá trị và $\sigma = 1$, một trung bình 0.03 cho $z = \sqrt{10000} \cdot 0.03 = 3$ và giá trị p 0.0027. Hiệu ứng là có thật nhưng có thể quá nhỏ để đáng kể. S22, Chương 11, đã cảnh báo việc đọc “có ý nghĩa” thành “lớn”. Hãy báo cáo giá trị ước lượng và khoảng tin cậy của nó, ở đây là $0.03 \pm 0.0196$, và để người đọc đánh giá độ lớn.
:::

::: check chk:hyt-duality
1. Một khoảng tin cậy 95 phần trăm cho một trung bình là $[2.1, 3.4]$. Kiểm định hai phía tương ứng bác bỏ những giá trị $\mu_0$ nào ở mức 0.05?
2. Áp dụng thủ tục Holm ở mức 0.05 cho các giá trị p 0.010, 0.013, 0.020 và 0.400.
3. Vì sao chứng minh của @prop:hyt-holm không cần các giá trị p độc lập?
:::
