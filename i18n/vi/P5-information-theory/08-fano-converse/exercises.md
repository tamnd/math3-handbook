---
title: "Bài tập"
source: content/P5-information-theory/08-fano-converse/exercises.md
source_hash: "33120806"
translator: agent
reviewed_by: ""
---

::: exercise exr:cnvs-fair-bit {level=1}
Cho $X$ là một bit cân đối, và giả sử phép đoán tốt nhất từ một quan sát $Y$ sai với xác suất 0.1.

1. Đưa ra một cận trên cho $H(X \mid Y)$ và một cận dưới cho $I(X; Y)$.
2. Tìm một quan sát sao cho cả hai cận đều đạt được.
3. Bây giờ cho $Y$ là đầu ra của một kênh xóa. Giá trị $\alpha$ nào cho sai số 0.1, và khi đó $H(X \mid Y)$ bằng bao nhiêu?
:::

::: exercise exr:cnvs-hundred-words {level=1}
Một mã có 100 từ mã độ dài 20.

1. Tìm tốc độ của mã.
2. Một mã độ dài 20 với tốc độ $\frac12$ có bao nhiêu từ mã?
3. Độ dài của 100 từ mã có thể lớn đến đâu nếu tốc độ phải ít nhất là $\frac12$?
:::

::: exercise exr:cnvs-table-decoder {level=1}
Một kênh có ba đầu ra $a$, $b$, $c$. Ba thông điệp được gửi, mỗi thông điệp bằng một lần dùng kênh, và các hàng của chúng là
$$ (0.5, 0.3, 0.2) , \qquad (0.2, 0.5, 0.3) , \qquad (0.3, 0.3, 0.4) . $$

1. Tìm bộ giải mã tốt nhất khi các thông điệp có xác suất như nhau, và sai số trung bình của bộ giải mã đó.
2. Bây giờ thông điệp thứ nhất có xác suất 0.6 và mỗi thông điệp khác có xác suất 0.2. Lúc này bộ giải mã nào tốt nhất?
:::

::: exercise exr:cnvs-erasure-bound {level=1}
Cho kênh xóa có $\alpha = 0.4$.

1. @thm:cnvs-weak-converse cho cận dưới nào đối với sai số trung bình khi $R = 0.75$ và $n = 1000$?
2. Một bên gửi truyền 10 bit cân đối trong 10 lần dùng kênh, không dùng mã nào. So sánh sai số chính xác của bộ giải mã tốt nhất với cận.
:::

::: exercise exr:cnvs-equality {level=2}
Cho $X$, $\hat X$, $e$ và $k$ như trong @thm:cnvs-fano, với $\hat X$ nhận giá trị trong $\mathcal{X}$ và $0 < e < 1$.

1. Chỉ ra rằng $H(X \mid \hat X) = \varphi_k(e)$ khi và chỉ khi điều sau đây đúng với mỗi giá trị $\hat x$ của $\hat X$ có xác suất dương: khi biết $\hat X = \hat x$, chữ cái $\hat x$ có xác suất $1 - e$, và mỗi chữ cái khác có xác suất $\frac e{k - 1}$.
2. Cho $X$ có phân phối đều trên $k$ chữ cái. Với mỗi $e$, tìm một quan sát $Y$ sao cho có đẳng thức ở cả hai phần của @eq:cnvs-fano.
:::

::: exercise exr:cnvs-list {level=2}
Cho $\Lambda$ là một danh sách gồm đúng $L$ chữ cái khác nhau, được tạo ra từ quan sát $Y$, với $1 \le L < k$. Đặt $e = \mathbb{P}(X \notin \Lambda)$.

1. Chỉ ra rằng $H(X \mid Y) \le h(e) + (1 - e) \log L + e \log (k - L)$.
2. Cho $X$ có phân phối đều trên $k = M$ giá trị. Chỉ ra rằng $e \ge 1 - \frac{I(X; Y) + 1}{\log (M/L)}$.
3. Trong trò chơi ở đầu chương, bây giờ bạn được nêu 10 số trong 1000 số. Cận là bao nhiêu với gợi ý mang 3 bit?
:::

::: exercise exr:cnvs-best-error {level=3}
Bất đẳng thức Fano chặn entropy bằng sai số. Bài tập này xét chiều kia. Gọi $e^*$ là sai số của phép đoán $X$ tốt nhất từ $Y$.

1. Chỉ ra rằng $e^* \le \frac{H(X \mid Y)}{\log e}$, trong đó $e$ trong $\log e$ là số Euler. Vì sao bảng chữ cái của $X$ không quan trọng, kể cả khi bảng này là đếm được?
2. Tìm các biến ngẫu nhiên $X_1, X_2, \ldots$ trên bảng chữ cái $\{0, 1, 2, \ldots\}$ sao cho phép đoán 0 cho $X_n$ có sai số dần tới 0, nhưng $H(X_n) \to \infty$.
3. Vì sao điều này không mâu thuẫn với @thm:cnvs-continuity?
:::

::: exercise exr:cnvs-average-maximal {level=2}
1. Cho một mã $(n, M)$ với $M \ge 2$ có sai số trung bình $a$. Chỉ ra rằng có một mã $(n, \lceil \frac M2 \rceil)$ với sai số lớn nhất không vượt quá $2a$.
2. Thay đổi @def:cnvs-achievable: chỉ đòi hỏi các sai số trung bình dần tới 0. Chỉ ra rằng mỗi tốc độ nhỏ hơn một tốc độ như vậy đều đạt được theo nghĩa cũ. Vậy cận trên đúng của các tốc độ là như nhau.
:::

::: exercise exr:cnvs-source {level=2}
Các chữ cái $X_1, \ldots, X_n$ độc lập với nhau và có phân phối $p$ trên $k \ge 2$ chữ cái, và $H = H(p)$. Một bộ mã hóa lưu từ $X^n$ thành một trong nhiều nhất $2^{nR}$ tệp, và một bộ giải mã đọc tệp rồi đoán từ $X^n$. Gọi $e$ là xác suất để phép đoán sai.

1. Chỉ ra rằng
$$ e \ge \frac{H - R - \frac1n}{\log k} . $$
2. Tính cận này cho các bit bằng 1 với xác suất 0.11, với $R = 0.4$ và $n = 1000$.
:::

::: exercise exr:cnvs-erasure-feedback {level=2}
Một bên gửi có phản hồi truyền $k$ bit qua kênh xóa với $0 < \alpha < 1$ theo kế hoạch của @sec:cnvs-feedback. Nhưng thời gian bị giới hạn ở $n$ lần dùng kênh. Nếu đến lúc đó không phải mọi bit đều đã đến nơi, thì ta coi đó là một lần truyền sai.

1. Gọi $S_k$ là số lần dùng kênh cho đến khi $k$ bit đã đến nơi, khi không có giới hạn thời gian. Tìm trung bình và phương sai của $S_k$.
2. Cho $k \le nR$ với $0 < R < 1 - \alpha$. Chỉ ra rằng sai số không vượt quá $\frac{\alpha R}{n (1 - \alpha - R)^2}$.
3. Cận này là bao nhiêu với $\alpha = 0.4$, $R = 0.5$ và $n = 1000$? So sánh với @thm:cnvs-feedback khi $R = 0.7$.
:::

::: exercise exr:cnvs-uniform-gap {level=2}
Cho $p$ là một phân phối trên $k \ge 2$ chữ cái, cho $u$ là phân phối đều, và đặt $t = d_{TV}(p, u)$.

1. Chỉ ra rằng $\log k - H(p) = D(p \,\Vert\, u)$ và rằng
$$ \frac2{\ln 2} t^2 \le \log k - H(p) \le h(t) + t \log (k - 1) . $$
2. Chỉ ra rằng hiệu này cũng không vượt quá $\frac{2k}{\ln 2} t^2$. (Xem @exr:mutu-chi-square.)
3. Tính ba cận này với $k = 4$ và $t = 0.01$.
:::

::: exercise exr:cnvs-noisy-scale {level=2}
Một trong $N$ đồng xu nặng hơn các đồng khác, và mỗi đồng có cùng xác suất là đồng nặng. Trong mỗi lần cân, bạn đặt lên hai đĩa của một chiếc cân số đồng xu bằng nhau. Cân cho kết quả “trái”, “phải” hoặc “bằng nhau”. Cân nói đúng với xác suất $1 - \varepsilon$, và cho mỗi câu trả lời trong hai câu trả lời sai với xác suất $\frac\varepsilon2$, độc lập giữa các lần cân. Bạn có thể lập kế hoạch cho mỗi lần cân sau khi thấy các kết quả trước đó.

1. Mô tả cách tìm này như một mã có phản hồi. Thông điệp, chữ cái đầu vào và chữ cái đầu ra là gì?
2. Tìm dung lượng của kênh.
3. Cho $N = 1000$ và $\varepsilon = 0.1$. Bạn cần ít nhất bao nhiêu lần cân để có sai số không vượt quá 0.1? Một chiếc cân không có sai số cần ít nhất bao nhiêu lần?
:::

::: exercise exr:cnvs-good-bits {level=2}
Một mã gửi $k$ bit cân đối. Gọi $b$ là sai số bit @eq:cnvs-bit-error của mã, và gọi $e$ là xác suất để ít nhất một bit bị sai.

1. Chỉ ra rằng $b \le e \le k b$.
2. Giả sử các bit bị sai một cách độc lập, mỗi bit với xác suất 0.001, và $k = 1000$. Tìm $e$.
3. Dùng cùng mã đó cho $N$ thông điệp, lần lượt từng thông điệp một, trên một kênh không nhớ. Tìm sai số bit và sai số khối của thông điệp dài gồm $Nk$ bit. Vậy khi tốc độ nhỏ hơn dung lượng, một họ mã có thể có sai số bit nhỏ và không đổi, còn sai số khối dần tới 1 không?
:::

::: exercise exr:cnvs-strong-feedback {level=3}
Chứng minh rằng cận @eq:cnvs-strong cũng đúng với mỗi mã có phản hồi. (Cố định thông điệp. So sánh $\sum_i i(X_i; Y_i)$ với $\sum_i D(W_{X_i} \,\Vert\, q^*)$, và chỉ ra rằng các hiệu $U_i = i(X_i; Y_i) - D(W_{X_i} \,\Vert\, q^*)$ thỏa mãn $\mathbb{E}[U_i U_j] = 0$ với $i \ne j$.)
:::

::: exercise exr:cnvs-exponent {level=3}
Cho $c > 0$ là một số sao cho với mỗi đầu vào $x$, các giá trị $i(x; y)$ có $W(y \mid x) > 0$ nằm trong một đoạn có độ dài $c$.

1. Chỉ ra rằng mỗi mã không có phản hồi có xác suất thành công trung bình không vượt quá $2^{-n (R - C - \delta)} + e^{-2 n \delta^2 / c^2}$, với mỗi $\delta > 0$.
2. Suy ra rằng với $R > C$, xác suất thành công không vượt quá $2 \cdot 2^{-nE}$ với một số $E > 0$ không phụ thuộc vào $n$ hay vào mã. Tìm một số $E$ như vậy cho nhiễu 0.1 và $R = 0.75$, và so sánh cận khi $n = 1000$ với @ex:cnvs-strong-numbers.
3. Cho một mã với tốc độ $R_0 < R$ có sai số lớn nhất không vượt quá $\frac12$. Thêm các thông điệp vào mã, và chỉ ra rằng xác suất thành công ở tốc độ $R$ có thể ít nhất là $\frac12 \cdot 2^{-n (R - R_0)}$. Vậy xác suất này không giảm nhanh hơn hàm mũ.
:::

::: exercise exr:cnvs-state-feedback {level=4 source=shraderpermuter2009}
Một kênh có các đầu vào 0, 1, 2, 3 và một trạng thái. Tự nhiên tung một đồng xu cân đối một lần, trước lần dùng kênh thứ nhất, và giữ trạng thái đó mãi mãi. Trong trạng thái $A$, các chữ cái 0 và 1 đến nơi, còn 2 và 3 biến thành ký hiệu ?. Trong trạng thái $B$, các chữ cái 2 và 3 đến nơi, còn 0 và 1 biến thành ?. Bên gửi và bên nhận không biết trạng thái. Ta hiểu tốc độ đạt được như trong @def:cnvs-achievable.

1. Chỉ ra rằng khi không có phản hồi, không tốc độ nào lớn hơn $\frac32$ đạt được.
2. Chỉ ra rằng khi không có phản hồi, mỗi tốc độ nhỏ hơn $\frac32$ đều đạt được, thậm chí hoàn toàn không có sai số.
3. Chỉ ra rằng khi có phản hồi, mỗi tốc độ nhỏ hơn $\log 3 = 1.585$ đều đạt được, và không tốc độ nào lớn hơn số này đạt được.
:::

::: exercise exr:cnvs-random-codes {level=2 compute=true}
Lấy kênh nhị phân đối xứng với nhiễu 0.1 và $n = 10$. Chọn $M$ từ mã một cách ngẫu nhiên: tất cả $10 M$ bit đều độc lập và cân đối. Theo @prop:cnvs-ml, sai số trung bình chính xác của bộ giải mã tốt nhất là một tổng theo 1024 từ đầu ra.

1. Tính trung bình của sai số này trên 200 mã ngẫu nhiên với $M = 2^5$, $2^6$ và $2^8$. Nói rõ bạn dùng bộ sinh số ngẫu nhiên nào và hạt giống nào.
2. So sánh với cận dưới của @cor:cnvs-bsc.
3. Tốc độ 0.5 nhỏ hơn dung lượng. Vì sao sai số vẫn lớn?
:::

::: exercise exr:cnvs-lean-converse {level=2 lean=true}
Bước cuối cùng của @thm:cnvs-weak-converse là một phát biểu về các số thực. Gọi `H` là $H(m \mid Y^n)$ và gọi `I` là thông tin $I(m; Y^n)$. Chứng minh trong Lean:

```lean
import Mathlib.Tactic

theorem weak_converse_arith (n R C H I e : ℝ) (hn : 0 < n) (hR : 0 < R)
    (hsplit : n * R ≤ H + I) (hfano : H ≤ 1 + e * (n * R))
    (hinfo : I ≤ n * C) : 1 - C / R - 1 / (n * R) ≤ e := by
  sorry
```
:::

## Cùng trao đổi

- **Dạy lại cho một bạn cùng lớp.** Dùng trò chơi với 1000 số để giải thích vì sao một gợi ý mang 3 bit vẫn để hơn một nửa số lần đoán bị sai. Sau đó để bạn cùng lớp tìm cận cho 6 bit.
- **Thảo luận.** Một giáo viên lặp lại một câu cho đến khi cả lớp gật đầu. Một chương trình phát thanh không làm được điều này. Trường hợp nào trong hai trường hợp có phản hồi, và phản hồi làm thay đổi điều gì: lượng kiến thức được hiểu trong một giờ, hay mức độ khó của việc chuẩn bị bài nói?
- **Dự án.** Chọn 16 từ gồm 7 bit làm từ mã. Nhờ một người bạn đảo mỗi bit với xác suất 0.1, chẳng hạn bằng một con xúc xắc mười mặt, và giải mã theo khoảng cách nhỏ nhất. Đếm số khối sai và số bit sai trong 50 lượt, và so sánh chúng với hai cận của @sec:cnvs-converse cho tốc độ $\frac47$. Ở đây cận cho các khối nói gì?
