---
title: "Một tập và mọi tập"
source: content/P8-high-dimensional-probability/09-vc-dimension/01-vcu-opening.md
source_hash: "540d765a"
translator: agent
reviewed_by: ""
---

Cho $X_1, \ldots, X_N$ là các điểm ngẫu nhiên độc lập trong một không gian đo được $S$, có cùng phân phối $P$. **Độ đo thực nghiệm** $P_N$ của mẫu đặt tại mỗi điểm khối lượng $\frac1N$. Vậy với một tập đo được $A$ và một hàm khả tích $f$, ta có
$$ P_N(A) = \frac1N \sum_{i=1}^N \mathbf{1}_A(X_i) , \qquad P_N f = \frac1N \sum_{i=1}^N f(X_i) , $$ {#eq:vcu-empirical}
và ta viết $P(A)$ và $Pf = \int f \, dP$ cho các giá trị thật. Với một tập $A$, bất đẳng thức Hoeffding (@thm:hoeffding) khẳng định rằng
$$ \mathbb{P}\big( \lvert P_N(A) - P(A) \rvert \ge t \big) \le 2 e^{-2Nt^2} \qquad (t > 0) . $$ {#eq:vcu-one-set}
Với $N = 1000$ và $t = 0.05$, cận này là $0.013$. Bây giờ, giả sử một chương trình xem mẫu trước rồi mới chọn tập $A$. Khi đó tập này phụ thuộc vào mẫu, và @eq:vcu-one-set không cho ta biết gì. Câu hỏi là về cận trên đúng của sai số trên mọi tập mà chương trình có thể chọn.

::: example ex:vcu-half-lines (Hai lớp trên đường thẳng)
Cho $P$ là một phân phối trên $\mathbb{R}$ có hàm mật độ.

*Nửa đường thẳng.* Với các tập $(-\infty, t]$, sai số lớn nhất là $D_N = \sup_t \lvert F_N(t) - F(t) \rvert$, trong đó $F_N$ và $F$ là các hàm phân phối của $P_N$ và $P$. Định lý Glivenko-Cantelli khẳng định rằng $D_N \to 0$ hầu chắc chắn (@prop:slaw-glivenko-cantelli). Trong @fig:vcu-opening, sai số này giảm như $1/\sqrt N$.

*Tập hữu hạn.* Tập $A = \{X_1, \ldots, X_N\}$ có $P_N(A) = 1$ và $P(A) = 0$. Vậy sai số lớn nhất trên mọi tập hữu hạn bằng $1$ với mọi mẫu và mọi $N$.
:::

Họ các sai số $\sqrt N (P_N f - Pf)$, đã được quy tâm và đổi tỉ lệ, trong đó $f$ chạy trong một lớp hàm số, được gọi là một **quá trình thực nghiệm**. Một lớp tập hợp cũng là một lớp hàm số: ta lấy các hàm chỉ $\mathbf{1}_A$.

## Quy tắc về cận trên đúng

Cận trên đúng của một họ không đếm được các biến ngẫu nhiên có thể không đo được. Trong chương này, $\mathcal{A}$ là một lớp khác rỗng gồm các tập con đo được của $S$, và $\mathcal{F}$ là một lớp khác rỗng gồm các hàm đo được $S \to \mathbb{R}$. Khi một định lý lấy cận trên đúng trên một lớp như vậy, định lý giả thiết quy tắc sau.

1. Có một lớp con đếm được sao cho mỗi phần tử của lớp là giới hạn, tại mọi điểm của $S$, của một dãy trong lớp con đó. Với các tập hợp, điều kiện này được hiểu cho các hàm chỉ.
2. Với một lớp $\mathcal{F}$, có một hàm $F$ sao cho $\lvert f \rvert \le F$ với mọi $f \in \mathcal{F}$, và $PF < \infty$.

Theo định lý hội tụ bị trội, $f_k \to f$ kéo theo $P f_k \to P f$, và cũng kéo theo $P_N f_k \to P_N f$ với mọi mẫu. Vậy trong chương này, mỗi cận trên đúng trên lớp bằng cận trên đúng trên lớp con đếm được, với mọi mẫu và cả với hai mẫu cùng một lúc. Cận trên đúng này là một biến ngẫu nhiên có kỳ vọng hữu hạn.

Các nửa đường thẳng $(-\infty, t]$ thỏa mãn quy tắc: ta lấy các số hữu tỉ $t_k$ giảm dần về $t$. Ý tưởng này cũng dùng được cho các hình chữ nhật, và cho các tập lồi compact của mặt phẳng, vì các tập này là giới hạn giảm của các đa giác có đỉnh hữu tỉ. Với một nửa không gian đóng $\{x : \langle a, x \rangle \le b\}$, ta lấy $a_k$ hữu tỉ với $a_k \to a$ và $b_k > b$ hữu tỉ với $b_k \to b$, sao cho $\lvert a_k - a \rvert / (b_k - b) \to 0$. Khi đó mỗi $x$ nằm ở đúng phía với mọi $k$ đủ lớn. Lớp gồm mọi tập con hữu hạn của $\mathbb{R}$ không thỏa mãn quy tắc này, nhưng với một phân phối có hàm mật độ, cận trên đúng của lớp đó là hằng số $1$.

::: check chk:vcu-opening
1. Cho $\mathcal{A}$ có $M$ phần tử. Hãy dùng cận hợp và @eq:vcu-one-set để chặn $\mathbb{P}(\sup_{A \in \mathcal{A}} \lvert P_N(A) - P(A) \rvert \ge t)$. Với $N = 1000$ và $t = 0.05$, cận này nhỏ hơn $1$ với những $M$ nào?
2. Vì sao luật mạnh số lớn cho từng tập $A$ không cho kết quả về cận trên đúng?
3. Cho $P$ là phân phối của một đồng xu cân đối trên $S = \{0, 1\}$, và cho $\mathcal{A}$ gồm mọi tập con của $S$. Hãy tìm $\sup_{A} \lvert P_N(A) - P(A) \rvert$ với một mẫu có $k$ số một.
:::
