---
title: Định lý Glivenko-Cantelli
source: content/P2-statistics/01-descriptive-statistics/05-desc-glivenko.md
source_hash: "0710c9a3"
translator: agent
reviewed_by: ""
---

Khoảng cách giữa hàm phân phối thực nghiệm và hàm phân phối thật là
$$ D_n = \sup_{x \in \mathbb{R}} \lvert F_n(x) - F(x) \rvert . $$
P1 Chương 13 dùng $D_n$ để kiểm định một bộ sinh số ngẫu nhiên, và @fig:desc-ecdf-converge cho thấy nó nhỏ dần. Mục này chứng minh rằng $D_n \to 0$ hầu chắc chắn, với mọi $F$. Sau đó nó nêu tốc độ hội tụ, bằng một cận đúng với mọi $n$.

## Định lý

Cận trên đúng chạy trên không đếm được các điểm, nên trước hết ta kiểm tra rằng $D_n$ là một biến ngẫu nhiên. Cả $F_n$ lẫn $F$ đều liên tục bên phải. Vậy với mỗi $x$, $F_n(x) - F(x)$ là giới hạn của $F_n(q) - F(q)$ khi $q$ giảm về $x$ qua các số hữu tỉ. Do đó cận trên đúng trên mọi $x$ bằng cận trên đúng trên các số hữu tỉ $q$, và cận trên đúng của đếm được các biến ngẫu nhiên là một biến ngẫu nhiên.

::: theorem thm:desc-glivenko-cantelli (Glivenko-Cantelli)
Cho $X_1, X_2, \ldots$ độc lập cùng phân phối với hàm phân phối $F$, và cho $F_n$ là hàm phân phối thực nghiệm của $X_1, \ldots, X_n$. Khi đó
$$ \sup_{x \in \mathbb{R}} \lvert F_n(x) - F(x) \rvert \to 0 \quad \text{hầu chắc chắn.} $$
:::

Phát biểu này là **định lý Glivenko-Cantelli**. Chứng minh cần một ý tưởng: một hàm phân phối không thể thay đổi nhiều giữa hai điểm của một lưới mịn trên trục tung của nó. Vậy chỉ cần kiểm soát $F_n$ tại hữu hạn điểm, và @thm:desc-ecdf-pointwise làm việc đó. @fig:desc-glivenko-grid biểu diễn lưới này.

::: figure fig:desc-glivenko-grid {fig=p2-desc-glivenko-grid width=1}
Lưới của chứng minh với $k = 5$. Các mức $\frac{j}{5}$ trên trục tung cho các điểm $t_j = F^{-1}(\frac{j}{5})$ trên trục hoành. Giữa $t_{j-1}$ và $t_j$, đường cong $F$ tăng không quá $\frac15$. Một hàm bậc thang $F_n$ gần $F$ tại các điểm lưới bị ép vào các ô tô đậm, nên nó gần $F$ ở mọi nơi. Ở đây $F_n$ đến từ 40 giá trị mô phỏng, tám giá trị trong mỗi khoảng của năm khoảng, nên nó nằm trong các ô.
:::

::: proof
Cố định một số nguyên $k \ge 2$. Đặt $t_0 = -\infty$, $t_k = +\infty$, và $t_j = F^{-1}(\frac{j}{k})$ với $1 \le j \le k - 1$, với hàm phân vị của P1. Ta dùng các quy ước $F(-\infty) = F_n(-\infty) = 0$ và $F(+\infty^-) = F_n(+\infty^-) = 1$.

Bước 1: lưới. Với $1 \le j \le k$, ta chứng minh rằng $F(t_{j-1}) \ge \frac{j-1}{k}$ và $F(t_j^-) \le \frac{j}{k}$. Bất đẳng thức thứ nhất đúng vì $F$ liên tục bên phải, nên $F(F^{-1}(u)) \ge u$. Bất đẳng thức thứ hai đúng vì mọi $x < t_j$ có $F(x) < \frac{j}{k}$, theo định nghĩa của $t_j$ như một cận dưới đúng. Vậy $F(t_j^-) - F(t_{j-1}) \le \frac1k$.

Bước 2: kẹp. Đặt
$$ \varepsilon_n = \max_{0 \le j \le k} \max \Bigl( \lvert F_n(t_j) - F(t_j) \rvert , \; \lvert F_n(t_j^-) - F(t_j^-) \rvert \Bigr) . $$
Lấy một số thực $x$ bất kỳ, và gọi $j$ là chỉ số với $t_{j-1} \le x < t_j$. Cả $F$ lẫn $F_n$ đều không giảm, nên
$$ F_n(x) \le F_n(t_j^-) \le F(t_j^-) + \varepsilon_n \le F(t_{j-1}) + \tfrac1k + \varepsilon_n \le F(x) + \tfrac1k + \varepsilon_n , $$
$$ F_n(x) \ge F_n(t_{j-1}) \ge F(t_{j-1}) - \varepsilon_n \ge F(t_j^-) - \tfrac1k - \varepsilon_n \ge F(x) - \tfrac1k - \varepsilon_n . $$
Vậy $D_n \le \frac1k + \varepsilon_n$ với mọi $n$ và mọi kết cục.

Bước 3: giới hạn. Số $\varepsilon_n$ là số lớn nhất trong không quá $2k + 2$ khoảng cách, mỗi khoảng cách tại một điểm cố định. Theo @thm:desc-ecdf-pointwise, mỗi khoảng cách dần tới 0 trên một biến cố xác suất 1. Trên giao $A_k$ của hữu hạn biến cố này, $\varepsilon_n \to 0$, nên $\limsup_n D_n \le \frac1k$. Biến cố $A = \bigcap_{k \ge 2} A_k$ là một giao đếm được các biến cố xác suất 1, nên $\mathbb{P}(A) = 1$. Trên $A$, $\limsup_n D_n \le \frac1k$ với mọi $k$, nên $D_n \to 0$.
:::

Chứng minh không dùng tính chất nào của $F$ ngoài những tính chất mà mọi hàm phân phối đều có. Khi $F$ liên tục, các điểm lưới thỏa mãn đúng $F(t_j) = \frac{j}{k}$, và không cần các giới hạn bên trái; một bài tập yêu cầu chứng minh ngắn hơn này. Các bước nhảy của một phân phối rời rạc là lý do của Bước 1.

Định lý này là lý do một mẫu lớn cho thấy hình dạng của phân phối. Mỗi số tóm tắt phụ thuộc liên tục vào $F$ theo khoảng cách $\sup_x \lvert G(x) - F(x) \rvert$ khi đó cũng hội tụ. Ví dụ, nếu $F$ liên tục và tăng ngặt tại $F^{-1}(p)$, thì phân vị mẫu bậc $p$ hội tụ hầu chắc chắn về $F^{-1}(p)$.

## Nhanh đến mức nào: bất đẳng thức DKW

Chứng minh không cho tốc độ. @prop:desc-ecdf-moments nói rằng tại một điểm, sai số có cỡ $\frac{1}{\sqrt n}$. Một cận cho cận trên đúng ra đời năm 1956 từ Aryeh Dvoretzky, Jack Kiefer và Jacob Wolfowitz, với một hằng số chưa biết [@dvoretzky1956]. Pascal Massart tìm ra hằng số tốt nhất năm 1990 [@massart1990].

::: theorem thm:desc-dkw (Bất đẳng thức của Dvoretzky, Kiefer và Wolfowitz)
Cho $X_1, \ldots, X_n$ là một mẫu độc lập cùng phân phối từ một hàm phân phối $F$ bất kỳ. Với mọi $\varepsilon > 0$,
$$ \mathbb{P}\Bigl( \sup_{x \in \mathbb{R}} \lvert F_n(x) - F(x) \rvert > \varepsilon \Bigr) \le 2 e^{-2 n \varepsilon^2} . $$
:::

Ta không chứng minh định lý này. Chứng minh của nó dài, và hằng số 2 của Massart cần một nghiên cứu tinh tế về bước ngẫu nhiên đứng sau $F_n$. Hãy so sánh nó với bất đẳng thức Hoeffding của P1, @thm:hoeffding. Với một điểm cố định $x$, Hoeffding cho cùng cận $2e^{-2n\varepsilon^2}$ cho $\lvert F_n(x) - F(x) \rvert$. Định lý nói rằng cận trên đúng trên mọi $x$ không tốn thêm gì.

Cận này cho một dải quanh $F_n$ chứa toàn bộ $F$ với một xác suất được chọn. Cho $0 < \alpha < 1$ và giải $2e^{-2n\varepsilon^2} = \alpha$:
$$ \varepsilon_{n, \alpha} = \sqrt{ \frac{\ln(2 / \alpha)}{2n} } . $$
Khi đó biến cố $F_n(x) - \varepsilon_{n,\alpha} \le F(x) \le F_n(x) + \varepsilon_{n,\alpha}$ đồng thời với mọi $x$ có xác suất ít nhất $1 - \alpha$. Theo ngôn ngữ của Chương 5, dải này là một dải tin cậy cho $F$. Nó không cần giả định nào về $F$.

::: example ex:desc-dkw-band (Một dải từ 100 giá trị)
Với $n = 100$ và $\alpha = 0.05$, $\varepsilon = \sqrt{\ln 40 / 200} = 0.136$. @fig:desc-dkw-band vẽ dải này cho một mẫu mô phỏng gồm 100 khoảng thời gian chờ với $F(x) = 1 - e^{-x}$. Hàm $F$ thật nằm trong dải. Gói rút 20000 mẫu như vậy, và trong 4.8 phần trăm số mẫu, $F$ ra khỏi dải ở một chỗ nào đó, gần với cận 5 phần trăm.
:::

::: figure fig:desc-dkw-band {fig=p2-desc-dkw-band width=1}
Hàm phân phối thực nghiệm của 100 khoảng thời gian chờ mô phỏng với tham số 1, và dải $F_n \pm 0.136$, cắt tại 0 và 1. Hàm phân phối thật $1 - e^{-x}$, vẽ nét đứt, nằm trong dải.
:::

Hàm `BandMisses` của gói thực hiện việc đếm. Vòng lặp của nó dùng bộ lấy mẫu `Quantile` và khoảng cách `Distance` của gói `ecdf` của P1, với `eps` là nửa độ rộng $\varepsilon_{n,\alpha}$:

```go file=examples/P2/describe/describe.go region=dkw
for range trials {
    xs := ecdf.Quantile(rng, n, ecdf.ExpQuantile) // a fresh sample
    if ecdf.Distance(xs, ecdf.ExpCDF) > eps {     // F leaves the band
        miss++
    }
}
```

Độ rộng $\varepsilon_{n,\alpha}$ giảm như $\frac{1}{\sqrt n}$. Để thu hẹp dải còn một nửa, ta cần số giá trị gấp bốn lần. Với một dải có nửa độ rộng 0.01 ở $\alpha = 0.05$, ta cần $n \ge \frac{\ln 40}{2 \cdot 0.0001} \approx 18445$ giá trị. Andrey Kolmogorov tìm ra phân phối giới hạn của $\sqrt{n} D_n$ với $F$ liên tục, trong cùng tạp chí và cùng năm với các bài báo của Glivenko và Cantelli [@kolmogorov1933b]. P1 Chương 13 dùng nó để kiểm định các bộ lấy mẫu.

::: check chk:desc-glivenko
1. Tìm nửa độ rộng của dải DKW ở $\alpha = 0.1$ với $n = 50$ và với $n = 5000$.
2. $n$ phải lớn đến đâu để có một dải có nửa độ rộng 0.05 ở $\alpha = 0.01$?
3. Trong chứng minh, vì sao ta cần các giá trị $F_n(t_j^-)$ tại các điểm lưới, chứ không chỉ $F_n(t_j)$?
:::
