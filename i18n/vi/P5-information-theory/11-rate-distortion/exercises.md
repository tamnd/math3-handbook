---
title: "Bài tập"
source: content/P5-information-theory/11-rate-distortion/exercises.md
source_hash: "dbd1c8bf"
translator: agent
reviewed_by: ""
---

::: exercise exr:ratd-quarter {level=1}
Bạn tung một đồng xu cân đối một triệu lần và chấp nhận tỉ lệ sai $\frac14$.

1. Cứ hai lần tung thì lưu kết quả của một lần, và đoán kết quả của lần kia. Cách làm này có tốc độ và tỉ lệ sai là bao nhiêu?
2. Số $R(\frac14)$ cho phép dùng bao nhiêu bit? Số bit này bằng bao nhiêu phần của số bit mà cách làm thứ nhất phải lưu?
3. Tìm kênh thử tốt nhất ứng với $D = \frac14$, và kiểm tra thông tin tương hỗ của kênh này.
:::

::: exercise exr:ratd-dmin {level=1}
Nguồn có ba chữ cái với các xác suất $\frac12$, $\frac14$, $\frac14$, và có ba câu trả lời. Bảng của $d$ có các hàng $(1, 2, 4)$, $(3, 1, 1)$ và $(2, 3, 0)$.

1. Tìm $D_{\min}$ và $D_{\max}$.
2. Gọi $d'$ là bảng nhận được khi trừ khỏi mỗi hàng số nhỏ nhất của hàng đó. Viết $R'$ cho hàm tốc độ theo độ méo của $d'$. Chỉ ra rằng $R(D) = R'(D - D_{\min})$.
:::

::: exercise exr:ratd-zero {level=1}
1. Cho $d$ là tỉ lệ sai. Chỉ ra rằng $R(0) = H(X)$.
2. Tìm một bảng $d$ có $D_{\min} = 0$ và $R(0) < H(X)$ cho một chữ cái có phân phối đều trên $\{1, 2, 3\}$.
3. Cho một bảng có $D_{\min} = 0$, và giả sử phân phối của $X$ không có xác suất nào bằng 0. Những số 0 nào của $d$ quyết định việc $R(0) = H(X)$ có đúng hay không? Nêu điều kiện chính xác.
:::

::: exercise exr:ratd-hamming {level=2}
Cho $r \ge 2$ và $n = 2^r - 1$. Ma trận $H$ có các cột là $n$ từ $r$ bit khác từ toàn số 0. Mã $K$ gồm các từ $x$ có $n$ bit với $H x = 0$ modulo 2.

1. Chỉ ra rằng $K$ có $2^{n - r}$ từ, và rằng mỗi từ gồm $n$ bit có khoảng cách không vượt quá 1 đến đúng một từ của $K$.
2. Dùng $K$ làm bộ lượng tử hóa cho các bit cân đối. Tìm tốc độ và tỉ lệ sai.
3. Với tỉ lệ sai này, mã dùng nhiều hơn $n R(D)$ bao nhiêu bit cho mỗi *khối*? Tìm giới hạn khi $r \to \infty$.
:::

::: exercise exr:ratd-erasure-sign {level=2}
Một bộ giải mã được phép trả lời “?” với chi phí 1, nhưng không bao giờ được đưa ra một chữ cái sai. Vậy ta chỉ cho phép các kênh thử có $\hat X \in \{X, ?\}$. Gọi $R_?(D)$ là giá trị nhỏ nhất của $I(X; \hat X)$ trên các kênh này với $\mathbb{P}(\hat X = {?}) \le D$.

1. Chỉ ra rằng $R_?(D) = (1 - D) \log m$ với một chữ cái có phân phối đều trên $m$ giá trị và với $0 \le D \le 1$.
2. Với đồng xu có $p = 0.2$, tìm $R_?(0.4)$. So sánh với $0.6 \cdot h(0.2)$, cái giá của việc cho biết mỗi lần tung với xác suất 0.6.
:::

::: exercise exr:ratd-shift {level=2}
1. Độ méo $d(x, \hat x) = g(\hat x)$ không phụ thuộc vào $x$. Tìm $R$.
2. Cho $d'(x, \hat x) = d(x, \hat x) + g(x)$. Biểu diễn hàm $R'$ của $d'$ qua hàm $R$ của $d$.
3. Có một quy tắc như vậy cho $d(x, \hat x) + g(\hat x)$ không? Cho $X$ là một bit cân đối, $d$ là tỉ lệ sai, $g(0) = 0$ và $g(1) = 1$. Chỉ ra rằng $R(\frac12) = 0$ đối với bảng mới, và tìm $D_{\min}$.
:::

::: exercise exr:ratd-dmax {level=2}
Chỉ ra rằng $R(D) = 0$ khi và chỉ khi $D \ge D_{\max}$. Với những nguồn và những bảng nào, ta có $R(D) = 0$ với mọi $D \ge D_{\min}$?
:::

::: exercise exr:ratd-two-sources {level=2}
Cho $X_1$ và $X_2$ độc lập, mỗi biến có các câu trả lời riêng, với các hàm độ méo $d_1$, $d_2$ và các hàm $R_1$, $R_2$. Đối với cặp, lấy độ méo $d_1(x_1, \hat x_1) + d_2(x_2, \hat x_2)$.

1. Chỉ ra rằng $R(D) = \min \big( R_1(D_1) + R_2(D_2) \big)$, lấy trên mọi $D_1 + D_2 = D$ sao cho cả hai số hạng được xác định.
2. Cho $X_1$ là một đồng xu cân đối và $X_2$ là đồng xu có xác suất 0.2, cả hai với tỉ lệ sai. Tìm $R(0.3)$ và $R(0.5)$. Các lỗi được chia thế nào giữa hai đồng xu?
:::

::: exercise exr:ratd-lower-bound {level=2}
Cho $X_1, X_2, \ldots$ là các số thực ngẫu nhiên độc lập có cùng một mật độ $f$, và giả sử $\int f \lvert \log f \rvert$ hữu hạn. Cận trong phần 1 được gọi là cận dưới Shannon [@polyanskiywu2025].

1. Sửa đổi chứng minh phần đảo của @thm:ratd-gaussian và chỉ ra với mỗi $D > 0$: một mã có $M$ từ độ dài $n$ và có sai số bình phương trung bình không vượt quá $D$ thỏa mãn
$$ \frac{\log M}n \ge h(X_1) - \frac12 \log (2 \pi e D) . $$
2. Cho $X_1$ có phân phối đều trên $[0, 1]$, và chia $[0, 1]$ thành $k$ ô bằng nhau. Bộ lượng tử hóa này cách cận bao xa?
:::

::: exercise exr:ratd-uniform-cells {level=2}
Cho $X$ có phân phối đều trên $[0, 1]$.

1. Chỉ ra rằng một bộ lượng tử hóa có $k$ ô có sai số bình phương trung bình ít nhất là $\frac1{12 k^2}$. Khi nào có đẳng thức?
2. Lấy hai điểm và dùng phương pháp Lloyd. Sau một vòng lặp, hai ô gặp nhau tại $t$. Sau vòng lặp tiếp theo, chúng gặp nhau ở đâu? Phương pháp này dần tới đâu?
:::

::: exercise exr:ratd-laplace {level=2}
Một biến có *phân phối Laplace* với tham số tỉ lệ $b > 0$ nếu mật độ của biến là $\frac1{2b} e^{-\lvert x \rvert / b}$. Bây giờ thiệt hại là sai số tuyệt đối $\lvert x - \hat x \rvert$.

1. Chỉ ra rằng $\mathbb{E} \lvert X \rvert = b$. Xét một mã có $M$ từ độ dài $n$ cho các chữ cái độc lập có phân phối này, với sai số tuyệt đối trung bình không vượt quá $D \le b$. Chỉ ra rằng mã này có $\frac{\log M}n \ge \log \frac bD$.
2. Cho $0 < D < b$, và cho $Z$ có phân phối Laplace với tham số tỉ lệ $D$. Cho $V$ độc lập với $Z$, trong đó $V = 0$ với xác suất $\frac{D^2}{b^2}$, còn trong trường hợp ngược lại $V$ có phân phối Laplace với tham số tỉ lệ $b$. Chỉ ra rằng $V + Z$ có phân phối Laplace với tham số tỉ lệ $b$. Cặp này thay thế phần nào của chứng minh của @thm:ratd-gaussian?
:::

::: exercise exr:ratd-iteration {level=2}
Một đồng xu cho số 1 với xác suất $\frac13$. Lấy tỉ lệ sai và độ dốc $s = 2$, nên $2^{-s} = \frac14$.

1. Bắt đầu với $r_1 = (\frac12, \frac12)$ và tính tay một bước của phép lặp. Nêu $F(r_1)$ và cận dưới của @eq:ratd-stop.
2. Tính $F(r_2)$.
3. Dùng @thm:ratd-binary để đoán phân phối tốt nhất. Dùng @thm:ratd-kkt để chứng minh rằng đó là phân phối tốt nhất, và tính $A(2)$.
:::

::: exercise exr:ratd-over-erasure {level=2}
Các bit cân đối đi qua kênh xóa có $\alpha = 0.3$. Thiệt hại là tỉ lệ sai.

1. Ta dùng kênh một lần cho mỗi bit. Tỉ lệ sai trung bình nào là giới hạn cho các mã dài?
2. Gửi mỗi bit nguyên như nó vốn có, và đoán các bit bị mất. Bạn được tỉ lệ sai nào? Vì sao cách làm này kém hơn ở đây, nhưng lại là cách tốt nhất trong @ex:ccth-uncoded?
3. Bây giờ kênh được phép dùng hai lần cho mỗi bit. So sánh giới hạn với cách làm gửi mỗi bit hai lần.
:::

::: exercise exr:ratd-water {level=3}
Một máy đo $k$ số độc lập có phân phối chuẩn với các trung bình 0 và các phương sai $\sigma_1^2, \ldots, \sigma_k^2 > 0$, và lặp lại việc này $n$ lần, tất cả đều độc lập. Một mã có $M$ từ lưu cả $kn$ số. Gọi $E$ là trung bình trên $n$ lần đo của kỳ vọng của tổng $k$ sai số bình phương. Với $0 < E \le \sum_i \sigma_i^2$, chọn $\theta$ sao cho $\sum_i \min(\theta, \sigma_i^2) = E$, và đặt $D_i = \min(\theta, \sigma_i^2)$.

1. Với một biến $X$ có phân phối $\mathcal{N}(0, \sigma^2)$ và $\sigma^2 \le \theta$, đặt $s(x, c) = \frac{\log e}{2 \theta} \big( x^2 - (x - c)^2 \big)$. Chỉ ra rằng $\mathbb{E} \, 2^{s(X, c)} \le 1$ với mỗi số $c$.
2. Chỉ ra rằng mỗi mã có $\frac{\log M}n \ge \sum_i \frac12 \log \frac{\sigma_i^2}{D_i}$.
3. Chỉ ra rằng mỗi tốc độ lớn hơn cận này đều đủ cho sai số $E$ và $n$ lớn.
4. Cho các phương sai là 4, 1 và $\frac14$, và $E = \frac54$. Mỗi số nhận được bao nhiêu bit cho mỗi lần đo?
:::

::: exercise exr:ratd-two-steps {level=3}
Một bộ phim cho một màn hình nhỏ cần ít bit. Với một màn hình lớn, người xem tải thêm bit, và các bit đầu không nên bị lãng phí. Ta xét các bit cân đối và tỉ lệ sai. Cho $0 \le D_2 < D_1 \le \frac12$ và $\delta > 0$.

Chỉ ra rằng với một độ dài $n$ nào đó, có một cách làm dùng hai số. Số thứ nhất có không quá $n (1 - h(D_1) + \delta)$ bit, và số thứ hai có không quá $n (h(D_1) - h(D_2) + \delta)$ bit. Từ số thứ nhất, ta được một từ có tỉ lệ sai trung bình không vượt quá $D_1 + \delta$. Từ cả hai số, ta được một từ có tỉ lệ sai trung bình không vượt quá $D_2 + \delta$. Đường vòng qua $D_1$ tốn thêm bao nhiêu bit?

(Hãy xét từ lỗi, tức là từ ghi các vị trí mà mã thứ nhất trả lời sai. Các vị trí của từ này không nhất thiết độc lập. Hãy xem cả một khối là một chữ cái.)
:::

::: exercise exr:ratd-linear {level=4}
Một mã tuyến tính là tập mọi tổng modulo 2 của $k$ từ $g_1, \ldots, g_k$ gồm $n$ bit. Ta lưu một từ bằng số thứ tự của từ mã gần nhất. Cho $0 < D < \frac12$, và gọi $V$ là tỉ lệ các từ $n$ bit nằm trong một hình cầu có bán kính $\lfloor Dn \rfloor$.

1. Lấy ngẫu nhiên $g_1, \ldots, g_k$, và cố định một từ $x$. Đặt $\mu = (2^k - 1) V$. Xét các tổng của ít nhất một từ $g_i$. Chỉ ra rằng xác suất để không có tổng nào trong số đó cách $x$ không quá $Dn$ là không quá $\frac1\mu$.
2. Chỉ ra rằng với mỗi $R > 1 - h(D)$ và mỗi $\delta > 0$, với mọi $n$ đủ lớn, có các mã tuyến tính với $k \le nR$ và có tỉ lệ sai trung bình không vượt quá $D + \delta$ đối với các bit cân đối.
3. Gọi $Q$ là tỉ lệ các từ không có từ mã nào ở khoảng cách không quá $Dn$. Thêm một từ ngẫu nhiên $g$ vào các từ sinh. Chỉ ra rằng trung bình của tỉ lệ mới là $Q^2$.
4. Chỉ ra rằng trong phần 2, ta có thể đạt được việc *mọi* từ đều có một từ mã ở khoảng cách không quá $Dn$.
5. Cho $n = 1000$ và $D = 0.11$. Ở đây $V = 2^{-504.5}$. Bao nhiêu từ sinh là đủ cho phần 4?
:::

::: exercise exr:ratd-die {level=2 compute=true}
Gieo một con xúc xắc cân đối. Các câu trả lời là $1, \ldots, 6$, và thiệt hại là $\lvert x - \hat x \rvert$.

1. Tìm $D_{\max}$ và mọi câu trả lời đạt được giá trị này.
2. Viết một chương trình cho phép lặp, và tìm điểm của đường cong $R$ ứng với các độ dốc $-\frac12$, $-1$ và $-2$. Nói rõ các con số của bạn chính xác đến mức nào.
3. Với độ dốc $-1$, chương trình cho một phân phối gồm các phân số đơn giản. Chứng minh rằng đó là phân phối tốt nhất, và tìm điểm chính xác.
:::

::: exercise exr:ratd-lean {level=2 lean=true}
Chứng minh @eq:ratd-many-trials trong Lean. Chứng minh của @lem:ratd-many-trials dùng một hàm lồi. Tìm một cách làm trong Lean bằng quy nạp, hoặc dùng tính lồi của các lũy thừa.

```lean
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic

theorem many_trials (a b : ℝ) (ha0 : 0 ≤ a) (ha1 : a ≤ 1)
    (hb0 : 0 ≤ b) (hb1 : b ≤ 1) (M : ℕ) :
    (1 - a * b) ^ M ≤ 1 - a + Real.exp (-b * M) := by
  sorry
```

Khẳng định này có đúng cả với $M = 0$ không?
:::

## Cùng trao đổi

- **Dạy lại cho một bạn cùng lớp.** Nhờ bạn đó tung một đồng xu 7 lần. Báo kết quả cho một người thứ hai chỉ bằng 4 bit, nhờ một danh sách 16 từ mà cả bạn và người đó đều có. Giải thích vì sao có nhiều nhất một lần tung bị sai.
- **Thảo luận.** Một bức ảnh được lưu có mất mát, rồi được mở ra và lưu lại nhiều lần. Hàm $R(D)$ có nói gì về thiệt hại sau 100 lần như vậy không? Bạn sẽ chọn cách đo $d$ nào cho một bức ảnh, cho một bài hát và cho văn bản của một hợp đồng?
- **Dự án.** Lấy một bức ảnh và lưu thành tệp JPEG với mười mức chất lượng. Vẽ đồ thị số bit cho mỗi điểm ảnh theo sai số bình phương trung bình, với một trục lôgarit cho sai số. So sánh độ dốc với đường cong của một nguồn chuẩn, trong đó thêm một bit thì sai số được chia cho 4.
