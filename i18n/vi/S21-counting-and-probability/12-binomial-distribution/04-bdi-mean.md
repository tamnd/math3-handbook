---
title: "Trung bình và phương sai"
source: content/S21-counting-and-probability/12-binomial-distribution/04-bdi-mean.md
source_hash: "20ccb798"
translator: agent
reviewed_by: ""
---

Cầu thủ của câu hỏi mở đầu ném trúng trung bình 7 lần trong 10 lần ném, như ta kỳ vọng từ $10 \cdot 0.7 = 7$. Để chứng minh một quy tắc như vậy từ định nghĩa của giá trị kỳ vọng, ta sẽ cần tổng $\sum_k k \binom{n}{k} p^k q^{n-k}$. Chương 11 cho một cách ngắn hơn. Ta viết số lần thành công thành một tổng các biến chỉ thị.

## Số lần thành công như một tổng

Gọi $X$ là số lần thành công trong $n$ phép thử Bernoulli. Với $j = 1, \dots, n$, gọi $I_j$ là [[indicator-of-event|biến chỉ thị]] của biến cố “phép thử $j$ thành công”. Tại mỗi kết quả, $I_1 + I_2 + \dots + I_n$ cộng 1 cho mỗi lần thành công và 0 cho mỗi lần thất bại. Vậy
$$ X = I_1 + I_2 + \dots + I_n. $$
Mỗi $I_j$ bằng 1 với xác suất $p$ và bằng 0 với xác suất $q$. Vậy $E(I_j) = p$, và $\operatorname{Var}(I_j) = p(1 - p)$, như trong @sec:rvr-spread.

::: theorem thm:bdi-mean (Trung bình và phương sai của phân phối nhị thức)
Nếu $X$ có phân phối $\operatorname{Bin}(n, p)$, thì
$$ E(X) = np, \qquad \operatorname{Var}(X) = np(1 - p), \qquad \sigma = \sqrt{np(1 - p)}. $$
:::

::: proof
Theo [[linearity-of-expectation|tính tuyến tính của kỳ vọng]] @thm:rvr-linearity,
$$ E(X) = E(I_1) + \dots + E(I_n) = p + \dots + p = np. $$
Các phép thử là độc lập, nên hai biến chỉ thị bất kỳ là các biến ngẫu nhiên độc lập. Khi đó quy tắc sau @thm:rvr-independent cho
$$ \operatorname{Var}(X) = \operatorname{Var}(I_1) + \dots + \operatorname{Var}(I_n) = np(1 - p). $$
Độ lệch chuẩn là căn bậc hai của phương sai.
:::

Chứng minh của trung bình không cần tính độc lập, nhưng chứng minh của phương sai thì cần. Các công thức chỉ phụ thuộc vào $n$ và $p$, nên chúng đúng với mỗi biến ngẫu nhiên có phân phối $\operatorname{Bin}(n, p)$.

::: example ex:bdi-check-four (Kiểm tra bằng một bảng)
Với $\operatorname{Bin}(4, \frac{1}{6})$, bảng của @ex:bdi-four cho
$$ E(X) = \frac{0 \cdot 625 + 1 \cdot 500 + 2 \cdot 150 + 3 \cdot 20 + 4 \cdot 1}{1296} = \frac{864}{1296} = \frac{2}{3}, $$
và $np = 4 \cdot \frac{1}{6} = \frac{2}{3}$. Ngoài ra $E(X^2) = \frac{500 + 4 \cdot 150 + 9 \cdot 20 + 16}{1296} = 1$, nên @thm:rvr-shortcut cho $\operatorname{Var}(X) = 1 - \frac{4}{9} = \frac{5}{9}$. Kết quả này khớp với $np(1 - p) = 4 \cdot \frac{1}{6} \cdot \frac{5}{6} = \frac{5}{9}$.
:::

::: example ex:bdi-free-mean (Các lần ném phạt)
Với $n = 10$ và $p = 0.7$: $E(X) = 7$, $\operatorname{Var}(X) = 10 \cdot 0.7 \cdot 0.3 = 2.1$, và $\sigma \approx 1.45$. Trong khoảng 70% số trận, cô ném trúng 6, 7 hoặc 8 lần, cách trung bình không quá một độ lệch chuẩn.
:::

::: example ex:bdi-hundred (Một trăm lần tung)
Tung một đồng xu cân đối 100 lần. Số mặt ngửa có trung bình 50 và độ lệch chuẩn $\sqrt{100 \cdot \frac{1}{2} \cdot \frac{1}{2}} = 5$. Một tổng của công thức tính bằng máy tính cho $P(40 \le X \le 60) \approx 0.965$. Vậy số mặt ngửa cách trung bình không quá 2 độ lệch chuẩn trong khoảng 96 trên 100 loạt tung như vậy.
:::

## Tỉ lệ thành công

Tỉ lệ thành công trong $n$ phép thử là $\frac{X}{n}$. Theo @prop:rvr-linear và @prop:rvr-var-linear với $a = \frac{1}{n}$,
$$ E\left(\frac{X}{n}\right) = \frac{np}{n} = p, \qquad \operatorname{Var}\left(\frac{X}{n}\right) = \frac{np(1 - p)}{n^2} = \frac{p(1 - p)}{n}. $$
Vậy độ lệch chuẩn của tỉ lệ là $\sqrt{\frac{p(1 - p)}{n}}$. Nó nhỏ dần khi $n$ tăng, nhưng chậm: với số phép thử gấp 4 lần, nó chỉ nhỏ đi một nửa. Với một đồng xu cân đối, nó là 0.05 với 100 lần tung và 0.005 với 10 000 lần tung.

::: figure fig:bdi-grow {fig=s21-bdi-grow width=0.95}
Phân phối của tỉ lệ mặt ngửa $\frac{X}{n}$ trong $n$ lần tung một đồng xu cân đối, với $n = 10$, $n = 40$ và $n = 160$. Mỗi cột của biểu đồ với $n$ nằm tại $\frac{k}{n}$ và có chiều cao $n\,P(X = k)$, để ba biểu đồ có cùng diện tích. Khi $n$ tăng, biểu đồ hẹp lại quanh $\frac{1}{2}$ và có hình dạng một cái chuông.
:::

@fig:bdi-grow cho thấy tỉ lệ với ba giá trị của $n$. Biểu đồ hẹp lại quanh $p$. Đây là lý do một loạt dài các phép thử có thể đo được $p$. Biểu đồ cũng có hình dạng một cái chuông, đường cong chuẩn của S22.

::: pitfall pit:bdi-due (Mặt sấp không “đến lượt”)
Sau 6 mặt ngửa liên tiếp, nhiều người chơi nghĩ rằng bây giờ mặt sấp có khả năng cao hơn, để tỉ lệ có thể quay về $\frac{1}{2}$. Nhưng các phép thử là độc lập, nên lần tung tiếp theo ra mặt ngửa với xác suất $\frac{1}{2}$, như trước. Tỉ lệ đến gần $\frac{1}{2}$ theo một cách khác. 6 mặt ngửa dư ra vẫn còn đó, nhưng trong 1000 lần tung sau đó, chúng trở thành một phần nhỏ của toàn bộ.
:::

::: check chk:bdi-mean
1. Tìm trung bình, phương sai và độ lệch chuẩn của $\operatorname{Bin}(50, 0.2)$.
2. Một biến ngẫu nhiên có phân phối nhị thức có trung bình 6 và phương sai 4.2. Tìm $n$ và $p$.
3. Gieo một con xúc xắc 180 lần. Tìm trung bình và độ lệch chuẩn của số mặt 6, và của tỉ lệ mặt 6.
4. Với $p$ nào thì phương sai $np(1 - p)$ lớn nhất, khi $n$ cố định?
:::
