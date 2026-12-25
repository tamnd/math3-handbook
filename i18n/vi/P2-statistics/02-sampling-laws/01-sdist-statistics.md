---
title: Thống kê và phân phối của chúng
source: content/P2-statistics/02-sampling-laws/01-sdist-statistics.md
source_hash: "6e87866e"
translator: agent
reviewed_by: ""
---

Lan cân 16 bao gạo từ một chuyến hàng lớn và tính khối lượng trung bình. Con số Lan nhận được phụ thuộc vào 16 bao mà Lan đã chọn. Mười sáu bao khác sẽ cho một trung bình khác. Trước khi cân, trung bình là một biến ngẫu nhiên, và nó có một phân phối. Phân phối này cho Lan biết trung bình của mình có thể cách trung bình của cả chuyến hàng bao xa.

## Thống kê

Một mẫu là một danh sách các biến ngẫu nhiên $X_1, \ldots, X_n$. Trong phần lớn cuốn sách này, các $X_i$ độc lập và có chung một phân phối, là phân phối của tổng thể. Ta nói mẫu là i.i.d. (độc lập và cùng phân phối). Phân phối có những số chưa biết, như kỳ vọng $\mu$ và phương sai $\sigma^2$ của nó. Các số này là tham số.

::: definition def:sdist-statistic (Thống kê)
Cho $X_1, \ldots, X_n$ là một mẫu. Một **thống kê** là một biến ngẫu nhiên $T = g(X_1, \ldots, X_n)$, trong đó $g$ là một hàm cố định từ $\mathbb{R}^n$ vào $\mathbb{R}^m$ không phụ thuộc vào các tham số chưa biết.
:::

::: lean def:sdist-statistic
:::

Một thống kê là một số, hay một danh sách số, mà ta tính được ngay khi thấy dữ liệu. Trung bình mẫu và [[sample-variance|phương sai mẫu]] của Chương 1 (@def:desc-sample-variance) là các thống kê:
$$ \overline{X} = \frac1n \sum_{i=1}^n X_i , \qquad S^2 = \frac{1}{n - 1} \sum_{i=1}^n (X_i - \overline{X})^2 . $$ {#eq:sdist-mean-variance}
Giá trị lớn nhất $\max_i X_i$, trung vị và cặp $(\overline{X}, S^2)$ cũng vậy. Khi cần ghi cỡ mẫu, ta viết $\overline{X}_n$ và $S_n^2$. Hàm $g$ phải đo được; mọi hàm trong cuốn sách này đều đo được.

::: definition def:sdist-sampling-distribution (Phân phối mẫu)
**Phân phối mẫu** của một thống kê $T$ là phân phối của $T$ xem như một biến ngẫu nhiên: các xác suất $\mathbb{P}(T \in B)$ với các tập giá trị $B$.
:::

::: lean def:sdist-sampling-distribution
:::

Phân phối mẫu phụ thuộc vào phân phối của mẫu và vào $n$. Với một phân phối cố định, nó cho biết $T$ thay đổi thế nào từ mẫu này sang mẫu khác.

::: pitfall pit:sdist-statistic-parameter (Một thống kê không được chứa tham số chưa biết)
Đại lượng $\frac{\overline{X} - \mu}{\sigma / \sqrt n}$ là một biến ngẫu nhiên, nhưng nó không phải là một thống kê khi $\mu$ hay $\sigma$ chưa biết: ta không tính được nó từ dữ liệu. Ta vẫn thường dùng những đại lượng như vậy, vì phân phối của chúng thường đã biết khi phân phối của thống kê chưa biết. Chương 5 gọi chúng là đại lượng trục.
:::

## Kỳ vọng và phương sai của trung bình mẫu

Hai kết quả tiếp theo đúng với mọi phân phối có phương sai hữu hạn. Chúng không cần phân phối chuẩn.

::: proposition prop:sdist-mean-of-mean (Kỳ vọng và phương sai của trung bình mẫu)
Cho $X_1, \ldots, X_n$ là i.i.d. với kỳ vọng $\mu$ và phương sai $\sigma^2 < \infty$. Khi đó
$$ \mathbb{E}[\overline{X}] = \mu , \qquad \operatorname{Var}(\overline{X}) = \frac{\sigma^2}{n} . $$
:::

::: proof
Kỳ vọng có tính tuyến tính, nên $\mathbb{E}[\overline{X}] = \frac1n \sum_i \mathbb{E}[X_i] = \frac{n\mu}{n} = \mu$. Các $X_i$ độc lập, nên phương sai của tổng bằng tổng các phương sai (@thm:variance-of-sum). Với $\operatorname{Var}(cY) = c^2 \operatorname{Var}(Y)$,
$$ \operatorname{Var}(\overline{X}) = \frac{1}{n^2} \sum_{i=1}^n \operatorname{Var}(X_i) = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n} . $$
:::

::: lean prop:sdist-mean-of-mean
:::

P1 đã gặp kết quả này ở @ex:jd-sample-mean. Độ lệch chuẩn của $\overline{X}$ là $\frac{\sigma}{\sqrt n}$, sai số chuẩn của trung bình. Để sai số chuẩn giảm một nửa, Lan phải cân số bao gấp bốn lần.

::: proposition prop:sdist-unbiased-s2 (Phương sai mẫu không chệch)
Cho $X_1, \ldots, X_n$ là i.i.d. với phương sai $\sigma^2 < \infty$, và cho $n \ge 2$. Khi đó $\mathbb{E}[S^2] = \sigma^2$.
:::

::: proof
Gọi $\mu$ là kỳ vọng. Viết $X_i - \mu = (X_i - \overline{X}) + (\overline{X} - \mu)$, bình phương, rồi cộng theo $i$. Các số hạng chéo có tổng $2(\overline{X} - \mu) \sum_i (X_i - \overline{X}) = 0$, vì $\sum_i (X_i - \overline{X}) = n\overline{X} - n\overline{X} = 0$. Vậy
$$ \sum_{i=1}^n (X_i - \overline{X})^2 = \sum_{i=1}^n (X_i - \mu)^2 - n (\overline{X} - \mu)^2 . $$ {#eq:sdist-sum-squares}
Lấy kỳ vọng. Mỗi $\mathbb{E}[(X_i - \mu)^2]$ bằng $\sigma^2$, và $\mathbb{E}[(\overline{X} - \mu)^2] = \operatorname{Var}(\overline{X}) = \frac{\sigma^2}{n}$ theo @prop:sdist-mean-of-mean. Vế phải có kỳ vọng $n\sigma^2 - \sigma^2 = (n - 1)\sigma^2$. Chia cho $n - 1$.
:::

::: lean prop:sdist-unbiased-s2
:::

Chứng minh giải thích số chia $n - 1$. Các độ lệch so với $\overline{X}$, vốn nằm ở giữa dữ liệu, trung bình nhỏ hơn các độ lệch so với $\mu$. Phần mất đi là một phương sai của $\overline{X}$ cho mỗi số hạng trong $n$ số hạng, tổng cộng là $\sigma^2$. Chương 3 gọi một ước lượng có kỳ vọng đúng là ước lượng không chệch.

::: example ex:sdist-two-dice (Phân phối chính xác của trung bình hai lần gieo xúc xắc)
Minh gieo một con xúc xắc cân đối hai lần. Trung bình $\overline{X} = \frac{X_1 + X_2}{2}$ nhận các giá trị $1, 1.5, \ldots, 6$. Ba mươi sáu kết quả có khả năng như nhau, và số kết quả có tổng $s$ là $6 - |s - 7|$, nên
$$ \mathbb{P}\Big(\overline{X} = \frac{s}{2}\Big) = \frac{6 - |s - 7|}{36} , \qquad s = 2, \ldots, 12 . $$
Đây là toàn bộ phân phối mẫu: một hình mái nhà có đỉnh tại 3.5. Một con xúc xắc có $\mu = 3.5$ và $\sigma^2 = \frac{35}{12}$, nên @prop:sdist-mean-of-mean cho $\mathbb{E}[\overline{X}] = 3.5$ và $\operatorname{Var}(\overline{X}) = \frac{35}{24} \approx 1.46$. Phương sai mẫu của hai số là $S^2 = \frac{(X_1 - X_2)^2}{2}$. Kỳ vọng của nó là $\frac{35}{12}$, đúng như @prop:sdist-unbiased-s2 nói.
:::

## Phân phối mẫu bằng mô phỏng

Với hai lần gieo xúc xắc, ta liệt kê được các kết quả; với 16 bao gạo thì không. Như ở S22, Chương 8, máy tính vẫn cho ta thấy phân phối: rút một mẫu cỡ $n$, tính thống kê, ghi lại giá trị của nó, và lặp lại nhiều lần. Biểu đồ tần số ghép nhóm của các giá trị xấp xỉ mật độ của phân phối mẫu.

@fig:sdist-mean-histograms cho thấy kết quả với trung bình của các mẫu mũ. Một lần rút có phân phối lệch với đuôi phải dài. Trung bình của 4 lần rút ít lệch hơn, và trung bình của 16 lần rút gần với một đường cong chuẩn. Độ phân tán co lại như $\frac{1}{\sqrt n}$, đúng như @prop:sdist-mean-of-mean dự đoán.

::: figure fig:sdist-mean-histograms {fig=p2-sdist-mean-histograms width=1}
Biểu đồ tần số ghép nhóm của $\overline{X}$ cho 20000 mẫu cỡ $n = 1, 4, 16$ từ phân phối mũ có kỳ vọng 1. Đường cong trong mỗi khung là mật độ chuẩn có kỳ vọng 1 và phương sai $\frac1n$. Độ lệch chuẩn của 20000 trung bình là 1.00, 0.50 và 0.25. Độ xiên của các biểu đồ tần số ghép nhóm là 2.0, 1.0 và 0.5, tức là $\frac{2}{\sqrt n}$.
:::

Hai trong các sự kiện này đúng với mọi phân phối: kỳ vọng của $\overline{X}$ giữ nguyên ở $\mu$ và độ lệch chuẩn của nó là $\frac{\sigma}{\sqrt n}$. Hình dạng thì khác. Theo định lý giới hạn trung tâm (@thm:clt), nó tiến tới hình dạng chuẩn, nhưng với mỗi $n$ cố định, nó phụ thuộc vào phân phối của mẫu. Với một họ phân phối, hình dạng là chính xác với mọi $n$: nếu các $X_i$ có phân phối chuẩn thì $\overline{X}$ cũng vậy. Phần còn lại của chương tìm các phân phối chính xác cho mẫu chuẩn, rồi quay lại các mẫu lớn của một phân phối bất kỳ ở @sec:sdist-large-samples.

::: check chk:sdist-statistics
1. Chiều cao của học sinh lớp Ana có kỳ vọng $\mu$ chưa biết. Đại lượng nào sau đây là thống kê: $\overline{X}$, $\overline{X} - \mu$, $\max_i X_i - \min_i X_i$, $\frac{\overline{X}}{S}$?
2. Một phân phối có $\sigma = 12$. Cần $n$ lớn bao nhiêu để sai số chuẩn của $\overline{X}$ không quá 1.5?
3. Tom tính $\frac1n \sum_i (X_i - \overline{X})^2$ cho các mẫu cỡ 5 từ một phân phối có $\sigma^2 = 10$. Kỳ vọng của thống kê của Tom là bao nhiêu?
:::
