---
title: "Phần đảo"
source: content/P5-information-theory/11-rate-distortion/04-ratd-converse.md
source_hash: "c5451628"
translator: agent
reviewed_by: ""
---

Cho đến đây, $R(D)$ là đáp số của một bài toán nhỏ với một chữ cái. Bây giờ ta nối hàm này với các mã. Một mã cho các từ có một bộ mã hóa, bộ này gửi một số, và một bộ giải mã, bộ này biến số đó thành một từ trả lời.

::: definition def:ratd-code (Mã có độ méo) {lean="none: chưa có trong Mathlib"}
Một *mã $(n, M)$ cho một nguồn* có một bộ mã hóa $f : \mathcal{X}^n \to \{1, \ldots, M\}$ và một bộ giải mã $g : \{1, \ldots, M\} \to \hat{\mathcal{X}}^n$. Với từ nguồn $X^n$, câu trả lời là $\hat X^n = g(f(X^n))$. *Tốc độ* là $\frac{\log M}n$, và *độ méo trung bình* là $\mathbb{E} \, d(X^n, \hat X^n)$.
:::

Trung bình được lấy theo từ nguồn, và theo @eq:ratd-word-distortion, cũng được lấy trên $n$ vị trí. Một vị trí có thể tệ hơn một vị trí khác, và một từ có thể tệ hơn một từ khác.

Mã trong mục mở đầu lưu 500 trong 1000 bit là một ví dụ. Tại 500 vị trí đầu, mã này có độ méo 0, còn tại các vị trí khác, độ méo là $\frac12$. Đối với nguồn, điều quan trọng là trung bình trên các vị trí, và trung bình này là $\frac14$.

Phần đảo nói rằng không có mã nào làm tốt hơn $R(D)$. Bước chính của phần đảo nói về hai từ ngẫu nhiên bất kỳ, nên ta phát biểu bước này cho chúng.

::: lemma lem:ratd-words (Các từ cần ít nhất bằng tổng) {lean="none: chưa có trong Mathlib"}
Cho $X_1, \ldots, X_n$ độc lập và có phân phối $p$, và cho $\hat X^n$ là một từ trả lời ngẫu nhiên có phân phối đồng thời bất kỳ với $X^n$. Đặt $D' = \mathbb{E} \, d(X^n, \hat X^n)$. Khi đó $D' \ge D_{\min}$ và
$$ I(X^n; \hat X^n) \ge \sum_{i=1}^n I(X_i; \hat X_i) \ge n R(D') . $$ {#eq:ratd-words}
:::

::: proof
*Bất đẳng thức thứ nhất.* Theo quy tắc dây chuyền (@thm:entr-chain-rule) và tính độc lập của các $X_i$, ta có
$$ I(X^n; \hat X^n) = H(X^n) - H(X^n \mid \hat X^n) = \sum_{i=1}^n \big( H(X_i) - H(X_i \mid X^{i-1}, \hat X^n) \big) . $$
Bớt một điều kiện không làm giảm entropy (@thm:entr-conditioning), nên $H(X_i \mid X^{i-1}, \hat X^n) \le H(X_i \mid \hat X_i)$. Mỗi số hạng của tổng ít nhất là $I(X_i; \hat X_i)$.

*Bất đẳng thức thứ hai.* Đặt $D_i = \mathbb{E} \, d(X_i, \hat X_i)$. Cặp $(X_i, \hat X_i)$ thuộc về một kênh thử có độ méo $D_i$. Vậy $D_i \ge D_{\min}$ và $I(X_i; \hat X_i) \ge R(D_i)$. Hàm $R$ là hàm lồi (@thm:ratd-function), và $D'$ là trung bình của các $D_i$. Bất đẳng thức Jensen cho tổng hữu hạn (@prop:jensen-finite) cho ta $\frac1n \sum_i R(D_i) \ge R(D')$.
:::

Hãy so sánh điều này với @thm:cpty-n-letters. Đối với một kênh không nhớ, thông tin mà các từ mang không vượt quá tổng thông tin của các chữ cái. Đối với một nguồn không nhớ, thông tin mà các từ cần ít nhất bằng tổng thông tin của các chữ cái.

::: theorem thm:ratd-converse (Phần đảo cho các mã có độ méo) {lean="none: chưa có trong Mathlib"}
Cho các chữ cái của nguồn độc lập và có phân phối $p$. Với mỗi $n \ge 1$, mỗi mã $(n, M)$ có độ méo trung bình không vượt quá $D$ đều có $D \ge D_{\min}$ và
$$ \frac{\log M}n \ge R(D) . $$ {#eq:ratd-converse}
Điều này cũng đúng nếu bộ mã hóa và bộ giải mã dùng các số ngẫu nhiên độc lập với $X^n$ và nhận hữu hạn giá trị.
:::

::: proof
Trước hết giả sử mã không dùng số ngẫu nhiên. Từ trả lời $\hat X^n$ của mã có nhiều nhất $M$ giá trị. Vậy $\log M \ge H(\hat X^n) \ge I(X^n; \hat X^n) \ge n R(D')$ theo @lem:ratd-words, trong đó $D' \le D$ là độ méo trung bình. Hàm $R$ không tăng, nên $R(D') \ge R(D)$.

Khi có các số ngẫu nhiên $U$, mỗi giá trị $u$ cho một mã không dùng chúng. Độ méo trung bình là trung bình của các độ méo $D'_u$ của những mã này. Vậy $D'_u \le D$ với ít nhất một $u$, và phần thứ nhất áp dụng được cho mã đó.
:::

Chứng minh dùng việc $R$ là hàm lồi và không tăng. Chứng minh không dùng tính liên tục. Định lý đúng với mỗi độ dài $n$. Phần đảo không cần đến một từ dài, và một từ ngắn cũng không thể thoát khỏi phần đảo.

::: example ex:ratd-thousand (Một nghìn bit cân đối)
Mỗi mã đưa 1000 bit cân đối vào 500 bit đều có tỉ lệ sai trung bình $D$ thỏa mãn $1 - h(D) \le \frac12$, nên $D \ge 0.11002$. Tính trung bình, điều đó cho ít nhất 110.02 lỗi. Các bảng ngẫu nhiên của @prop:ratd-random-table có 111.72 lỗi, tính trung bình trên mọi bảng. Vậy ít nhất một bảng có không quá 111.72 lỗi, và mã tốt nhất nằm giữa hai số này.

Với ba bit trong một bit, phần đảo cho $1 - h(D) \le \frac13$, nên $D \ge 0.1739$. Mã đa số có tỉ lệ sai 0.25. Không có mã nào cho ba bit đến gần cận hơn: một bảng có hai từ có khoảng cách trung bình ít nhất là $\frac68$, vì nhiều nhất hai trong tám từ có khoảng cách 0.
:::

::: pitfall pit:ratd-mean (Một trung bình trên các vị trí)
Cận $D$ là cận cho trung bình trên mọi vị trí và mọi từ nguồn. Một mã với $D = 0.1$ có thể có những từ với tỉ lệ sai 0.4, và có thể có những vị trí luôn đúng. Nếu mỗi từ phải có tỉ lệ sai không vượt quá $D$ thì mã cũng thỏa mãn điều kiện về trung bình, và phần đảo vẫn đúng.
:::

::: check chk:ratd-converse
1. Một mã lưu 100 lần gieo một con xúc xắc cân đối trong 50 bit. Phương trình nào cho tỉ lệ sai nhỏ nhất có thể có?
2. Chứng minh của @lem:ratd-words dùng ở đâu việc các chữ cái $X_i$ độc lập? Tìm hai bit phụ thuộc và một câu trả lời sao cho bất đẳng thức thứ nhất của @eq:ratd-words không đúng.
3. Một mã có độ méo trung bình $D_{\max}$ và tốc độ 0. Mã này có mâu thuẫn với phần đảo không?
:::
