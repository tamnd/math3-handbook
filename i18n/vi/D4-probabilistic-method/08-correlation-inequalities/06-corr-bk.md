---
title: Sự xảy ra rời nhau
source: content/D4-probabilistic-method/08-correlation-inequalities/06-corr-bk.md
source_hash: "907dd23f"
translator: agent
reviewed_by: ""
---

Hai biến cố tăng cùng xảy ra với khả năng ít nhất bằng tích các khả năng riêng. Thay vào đó, hãy đòi hỏi chúng xảy ra trên những tập điểm rời nhau. Khi đó xác suất giảm xuống dưới tích.

## Sự xảy ra rời nhau của hai biến cố

::: definition def:corr-disjoint-occurrence (Sự xảy ra rời nhau)
Cho $n \ge 0$, và cho $\mathcal{A}, \mathcal{B}$ là các họ tập con của $[n]$. Một tập $S \subseteq [n]$ thuộc $\mathcal{A} \square \mathcal{B}$ khi có các tập rời nhau $K, L \subseteq [n]$ sao cho mọi $T$ với $T \cap K = S \cap K$ đều thuộc $\mathcal{A}$, và mọi $T$ với $T \cap L = S \cap L$ đều thuộc $\mathcal{B}$. Họ $\mathcal{A} \square \mathcal{B}$ là *sự xảy ra rời nhau* của $\mathcal{A}$ và $\mathcal{B}$.
:::

::: lean def:corr-disjoint-occurrence
:::

Các điểm của $K$ chứng nhận rằng $S$ thuộc $\mathcal{A}$, bất kể các điểm khác ra sao, và các điểm của $L$ chứng nhận $\mathcal{B}$. Ta luôn có $\mathcal{A} \square \mathcal{B} \subseteq \mathcal{A} \cap \mathcal{B}$; chỉ cần lấy $T = S$. Nếu $\mathcal{A} = \mathcal{P}([n])$ thì $K = \emptyset$ thỏa mãn, và $\mathcal{A} \square \mathcal{B} = \mathcal{B}$.

Với các tập trên, $S \in \mathcal{A} \square \mathcal{B}$ khi và chỉ khi $S$ chứa các tập rời nhau $K \in \mathcal{A}$ và $L \in \mathcal{B}$. Thật vậy, nếu $K$ chứng nhận $\mathcal{A}$ thì $T = S \cap K$ cho thấy $S \cap K \in \mathcal{A}$. Ngược lại, nếu $K \subseteq S$ thuộc $\mathcal{A}$ thì mỗi $T$ với $T \cap K = K$ đều chứa $K$ và thuộc $\mathcal{A}$. Gói dùng dạng này, và thử mọi cách tách $S$ thành $K$ và $S \setminus K$.

::: example ex:corr-box-sizes (Hai cặp trong bốn điểm)
Cho $n = 4$ và cho $\mathcal{A}$ là tập trên gồm các tập có ít nhất $2$ phần tử. Một tập thuộc $\mathcal{A} \square \mathcal{A}$ khi nó chứa hai tập rời nhau có kích thước $2$, nên $\mathcal{A} \square \mathcal{A} = \{[4]\}$. Theo độ đo đều, $\mu(\mathcal{A}) = 11/16$, và $\mu(\mathcal{A} \square \mathcal{A}) = 1/16 \le (11/16)^2$, trong khi $\mu(\mathcal{A} \cap \mathcal{A}) = 11/16$.
:::

## Bất đẳng thức van den Berg-Kesten

::: theorem thm:corr-bk (Bất đẳng thức van den Berg-Kesten) {lean="none: the van den Berg-Kesten inequality is not in Mathlib; the proof is long"}
Cho $n \ge 0$, cho $p = (p_1, \dots, p_n)$ với mỗi $p_i$ thuộc $[0, 1]$, và cho $\mathcal{A}, \mathcal{B}$ là các tập trên gồm các tập con của $[n]$. Khi đó
$$ \mu_p(\mathcal{A} \square \mathcal{B}) \le \mu_p(\mathcal{A}) \, \mu_p(\mathcal{B}) . $$ {#eq:corr-bk}
:::

J. van den Berg và H. Kesten chứng minh định lý này năm 1985 [@vandenbergkesten1985]. Ta không chứng minh nó ở đây. Bài kiểm thử của gói kiểm tra @eq:corr-bk trên $300$ cặp tập trên ngẫu nhiên với các độ đo tích ngẫu nhiên, với $n \le 7$.

Hai tác giả đã hỏi liệu @eq:corr-bk có đúng với mọi họ, không chỉ với các tập trên, hay không. D. Reimer chứng minh điều này năm 2000 [@reimer2000], nên bất đẳng thức đúng với hai biến cố bất kỳ của một độ đo tích. Sách không trình bày chứng minh của ông. Với một tập trên và một tập dưới, $\mathcal{A} \square \mathcal{B} = \mathcal{A} \cap \mathcal{B}$ (@chk:corr-bk), nên định lý Reimer bao hàm @prop:corr-decreasing cho các họ.

## Băng qua một hình vuông

P3 mở mỗi cạnh của một lưới $L \times L$ điểm với xác suất $p$ và hỏi xem có một đường mở nào băng qua từ cạnh trái sang cạnh phải hay không (@ex:indep-percolation). Với hạt giống $8$ và $400$ mẫu, nó tìm được tỉ lệ băng qua $0.527$ với $p = 1/2$ và $L = 10$.

Gọi $H$ là biến cố có một đường mở băng qua. Biến cố này tăng theo tập các cạnh mở, và $H \square H$ là biến cố có hai đường băng qua không có cạnh chung. Theo @thm:corr-bk, xác suất có hai đường mở băng qua không chung cạnh nhiều nhất là $\mathbb{P}(H)^2$. Để vẽ @fig:corr-bk, một chương trình tìm số lớn nhất các đường mở băng qua đôi một không chung cạnh như một luồng cực đại, bằng các đường tăng luồng với khả năng thông qua $1$ trên mỗi cạnh mở.

::: figure fig:corr-bk {fig=d4-corr-bk width=1}
Một mẫu của mô hình thấm cạnh trên lưới $10 \times 10$ điểm với $p = 1/2$ (hạt giống 13); các cạnh mở có màu xám. Hai đường mở băng qua từ cạnh trái sang cạnh phải, vẽ bằng hai màu, không có cạnh chung. Trong $1000$ mẫu (hạt giống 5), có $541$ mẫu có một đường mở băng qua và $111$ mẫu có hai đường như vậy không chung cạnh, và $0.111 \le 0.541^2 \approx 0.293$, đúng như @thm:corr-bk khẳng định.
:::

Ước lượng $0.541$ phù hợp với ước lượng $0.527$ của P3 trong phạm vi sai số lấy mẫu; các sai số chuẩn khoảng $0.016$ và $0.025$. Cận $0.293$ còn xa $0.111$. Việc băng qua các hình vuông là công cụ chính trong chứng minh năm 1980 của H. Kesten rằng xác suất tới hạn của mô hình thấm cạnh trên $\mathbb{Z}^2$ bằng $1/2$ [@kesten1980].

::: check chk:corr-bk
1. Cho $\mathcal{A}$ là một tập trên và $\mathcal{D}$ là một tập dưới. Chứng minh rằng $\mathcal{A} \square \mathcal{D} = \mathcal{A} \cap \mathcal{D}$. Gợi ý: với $S \in \mathcal{A} \cap \mathcal{D}$, lấy $K = S$ và $L = [n] \setminus S$.
2. Cho $n = 3$, $\mathcal{A} = \{S : 1 \in S\}$ và $\mathcal{B} = \{S : 2 \in S\}$. Tìm $\mathcal{A} \square \mathcal{B}$, và so sánh $\mu_p(\mathcal{A} \square \mathcal{B})$ với $\mu_p(\mathcal{A}) \, \mu_p(\mathcal{B})$.
3. Với những tập trên $\mathcal{A}$ nào thì $\mathcal{A} \square \mathcal{A} = \mathcal{A}$?
:::
