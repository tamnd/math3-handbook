---
title: Biểu diễn Skorokhod
source: content/P3-probability-theory/05-weak-convergence/06-wconv-skorokhod.md
source_hash: "883dfb7b"
translator: agent
reviewed_by: ""
---

Hội tụ yếu là một phát biểu về các phân phối. Hội tụ hầu chắc chắn là một phát biểu về các biến trên cùng một không gian, và nó dễ dùng hơn nhiều: giới hạn của các hàm, bổ đề Fatou và hội tụ bị trội áp dụng được. Biểu diễn Skorokhod nói rằng ta luôn có thể đi từ phát biểu thứ nhất sang phát biểu thứ hai, bằng một cách chọn các biến thích hợp. Trên đường thẳng, cách chọn đó là phép biến đổi phân vị của @prop:pspace-quantile-sample.

## Ghép cặp phân vị

::: example ex:wconv-quantile-coupling (Một biến đều cho mọi phân phối)
Cho $U$ có phân phối đều trên $(0, 1)$, cho $F_n$ là hàm phân phối của số đếm nhị thức chuẩn hóa với $p = 0.3$, và cho $\Phi$ là hàm phân phối chuẩn. Đặt $X_n = F_n^{-1}(U)$ và $X = \Phi^{-1}(U)$. Theo @prop:pspace-quantile-sample, $X_n$ có phân phối của số đếm và $X$ là chuẩn tắc. Bây giờ hai biến sống trên cùng một không gian, và ta có thể đo chúng cách nhau bao xa. Khoảng cách trung bình $\mathbb{E}|X_n - X| = \int_0^1 |F_n^{-1}(u) - \Phi^{-1}(u)| \, du$ cũng là diện tích giữa đồ thị của $F_n$ và của $\Phi$. Chương trình Go tính diện tích này:

| $n$ | $10$ | $100$ | $1000$ |
| --- | --- | --- | --- |
| $\mathbb{E}\lvert X_n - X \rvert$ | $0.1809$ | $0.0565$ | $0.0179$ |

Khoảng cách giảm như $0.57 / \sqrt{n}$. Với hầu hết các giá trị của $u$, hàm bậc thang $F_n^{-1}$ đến gần $\Phi^{-1}$, như @fig:wconv-skorokhod cho thấy.
:::

::: figure fig:wconv-skorokhod {fig=p3-wconv-skorokhod width=1.0 panels=3}
Các hàm phân vị $F_n^{-1}(u)$ của số đếm nhị thức chuẩn hóa với $p = 0.3$ (bậc thang), so với hàm phân vị chuẩn $\Phi^{-1}(u)$ (nét đứt), với $u$ trong $[0.005, 0.995]$. (a) $n = 5$. (b) $n = 20$. (c) $n = 100$. Chú thích ghi độ lệch trung bình, tức khoảng cách trung bình, trên một lưới các giá trị $u$.
:::

Hai tích phân cho khoảng cách trung bình bằng nhau vì cả hai đều đo diện tích của miền nằm giữa đồ thị của $F_n$ và đồ thị của $\Phi$: một lần theo các lát cắt ngang, một lần theo các lát cắt dọc. @exr:wconv-wasserstein yêu cầu các chi tiết.

## Biểu diễn trên đường thẳng

::: proposition prop:wconv-skorokhod-real (Biểu diễn Skorokhod trên đường thẳng)
Cho $\mu_n \Rightarrow \mu$ là các phân phối trên $\mathbb{R}$ với các hàm phân phối $F_n$ và $F$. Trên không gian $(0, 1)$ với độ đo Lebesgue, đặt $X_n(u) = F_n^{-1}(u)$ và $X(u) = F^{-1}(u)$. Khi đó $X_n$ có phân phối $\mu_n$, $X$ có phân phối $\mu$, và $X_n(u) \to X(u)$ tại mỗi $u$ mà $F^{-1}$ liên tục. Nói riêng, $X_n \to X$ hầu chắc chắn.
:::

::: proof
Các phân phối là những phân phối của @prop:pspace-quantile-sample. Ta dùng quy tắc đổi chỗ của @prop:rv-quantile-switch: $F^{-1}(u) \le x$ khi và chỉ khi $u \le F(x)$, và tương tự cho $F_n$. Cho $F^{-1}$ liên tục tại $u$, và cho $\varepsilon > 0$. Các điểm liên tục của $F$ trù mật.

Cận dưới. Chọn một điểm liên tục $x$ của $F$ với $F^{-1}(u) - \varepsilon < x < F^{-1}(u)$. Vì $F^{-1}(u) > x$, quy tắc đổi chỗ cho $F(x) < u$. Vì $F_n(x) \to F(x)$, cũng có $F_n(x) < u$ với mọi $n$ đủ lớn, và khi đó $F_n^{-1}(u) > x$. Vậy $\liminf_n F_n^{-1}(u) \ge F^{-1}(u) - \varepsilon$.

Cận trên. Cho $u < v < 1$, và chọn một điểm liên tục $y$ của $F$ với $F^{-1}(v) < y < F^{-1}(v) + \varepsilon$. Quy tắc đổi chỗ cho $F(y) \ge v > u$. Vậy $F_n(y) > u$ với mọi $n$ đủ lớn, và khi đó $F_n^{-1}(u) \le y$. Vậy $\limsup_n F_n^{-1}(u) \le F^{-1}(v) + \varepsilon$. Cho $v \downarrow u$; theo tính liên tục của $F^{-1}$ tại $u$, $\limsup_n F_n^{-1}(u) \le F^{-1}(u) + \varepsilon$.

Hàm $F^{-1}$ không giảm, nên nó có nhiều nhất đếm được điểm gián đoạn. Một tập đếm được có độ dài $0$, nên $X_n \to X$ hầu chắc chắn.
:::

::: lean prop:wconv-skorokhod-real
:::

Trên một không gian tổng quát không có hàm phân vị, nhưng kết quả vẫn đúng. Đây là **định lý biểu diễn Skorokhod**.

::: theorem thm:wconv-skorokhod (Định lý biểu diễn Skorokhod)
Cho $S$ là một không gian Ba Lan, và cho $\mu_n \Rightarrow \mu$ là các phân phối trên $S$. Có một không gian xác suất và các phần tử ngẫu nhiên $X_n$ và $X$ của $S$ trên đó, sao cho $X_n$ có phân phối $\mu_n$, $X$ có phân phối $\mu$, và $X_n \to X$ hầu chắc chắn.
:::

::: lean thm:wconv-skorokhod
:::

Ở đây ta không chứng minh trường hợp tổng quát. Chứng minh chia $S$ thành các tập nhỏ là các tập liên tục của $\mu$, và dùng một biến đều để chọn các tập cho mọi $n$ cùng một lúc, như phép biến đổi phân vị làm trên đường thẳng. Billingsley trình bày chứng minh này trong Mục 6 của lần xuất bản thứ hai cuốn sách của ông [@billingsley1999]. Trên đường thẳng, @prop:wconv-skorokhod-real là tất cả những gì ta cần.

## Ứng dụng

Biểu diễn này biến các chứng minh về phân phối thành các chứng minh về quỹ đạo. Ta đưa ra ba ứng dụng.

Định lý ánh xạ liên tục trên đường thẳng. Cho $X_n \Rightarrow X$, và cho $h$ là hàm Borel với $\mathbb{P}(X \in D_h) = 0$. Lấy các biến $Y_n$ và $Y$ của @prop:wconv-skorokhod-real, có phân phối của $X_n$ và $X$ và $Y_n \to Y$ hầu chắc chắn. Ngoài một tập có độ đo không, $Y \notin D_h$, nên $h$ liên tục tại $Y$, và $h(Y_n) \to h(Y)$. Hội tụ hầu chắc chắn kéo theo hội tụ theo phân phối (@thm:pexp-modes, phần 1 và 3). Biến $h(Y_n)$ có phân phối của $h(X_n)$, nên $h(X_n) \Rightarrow h(X)$. Đây lại là @thm:wconv-mapping với $S = \mathbb{R}$.

Một bất đẳng thức Fatou cho phân phối. Cho $X_n \Rightarrow X$. Với cùng $Y_n \to Y$ và bổ đề Fatou (@thm:mct-fatou),
$$ \mathbb{E}|X| = \mathbb{E}|Y| \le \liminf_n \mathbb{E}|Y_n| = \liminf_n \mathbb{E}|X_n| . $$ {#eq:wconv-fatou}

Hội tụ của kỳ vọng. Tính khả tích đều (@eq:pexp-ui) là một điều kiện chỉ trên các phân phối của các $X_n$, nên các $Y_n$ thừa hưởng nó.

::: proposition prop:wconv-ui-means (Kỳ vọng hội tụ khi có tính khả tích đều)
Cho $X_n \Rightarrow X$ là các biến ngẫu nhiên, có thể trên các không gian khác nhau, và cho họ $(X_n)$ khả tích đều. Khi đó $X$ khả tích và $\mathbb{E}[X_n] \to \mathbb{E}[X]$.
:::

::: proof
Lấy $Y_n \to Y$ hầu chắc chắn như trong @prop:wconv-skorokhod-real. Họ $(Y_n)$ khả tích đều, và hội tụ hầu chắc chắn kéo theo hội tụ theo xác suất. Theo định lý Vitali (@thm:pexp-vitali), $Y$ khả tích và $\mathbb{E}[Y_n] \to \mathbb{E}[Y]$. Kỳ vọng chỉ phụ thuộc vào phân phối, nên $\mathbb{E}[X_n] \to \mathbb{E}[X]$.
:::

::: lean prop:wconv-ui-means
:::

::: example ex:wconv-mean-abs (Kỳ vọng của giá trị tuyệt đối của một số đếm chuẩn hóa)
Với số đếm nhị thức chuẩn hóa với $p = 0.3$, $\mathbb{E}[X_n^2] = 1$ với mọi $n$. Một họ bị chặn trong $L^2$ là khả tích đều theo @prop:pexp-bounded-lp-ui, và họ $(|X_n|)$ cũng vậy. Theo @thm:wconv-mapping, $|X_n| \Rightarrow |Z|$. Theo @prop:wconv-ui-means, $\mathbb{E}|X_n| \to \mathbb{E}|Z| = \sqrt{2/\pi} = 0.7979$. Chương trình Go cho $0.7733$, $0.7954$ và $0.7976$ với $n = 10$, $100$ và $1000$.

Không có tính khả tích đều thì kỳ vọng có thể sai lệch. Cho $X_n = n$ với xác suất $1/n$ và $X_n = 0$ trong trường hợp còn lại. Khi đó $X_n \Rightarrow 0$, nhưng $\mathbb{E}[X_n] = 1$ với mọi $n$. Bất đẳng thức @eq:wconv-fatou ở đây là ngặt: $0 < 1$.
:::

::: check chk:wconv-skorokhod
1. Cho $\mu_n = \delta_{1/n}$ và $\mu = \delta_0$. Các biến $X_n$ và $X$ của @prop:wconv-skorokhod-real là gì?
2. Cho $\mu_n$ là phân phối đều trên $\{1/n, 2/n, \ldots, 1\}$ và $\mu$ là phân phối đều trên $[0, 1]$. Hãy tính $F_n^{-1}(u)$, và chặn $|F_n^{-1}(u) - u|$.
3. $X_n \Rightarrow X$ với $\sup_n \mathbb{E}|X_n| < \infty$ có kéo theo $\mathbb{E}[X_n] \to \mathbb{E}[X]$ không?
:::
