---
title: Không gian xác suất hữu hạn
source: content/D1-discrete-mathematics/15-probability/01-finite-spaces.md
source_hash: "69d09954"
translator: agent
reviewed_by: ""
---

Một phép thử ngẫu nhiên có một tập các kết quả có thể xảy ra, và một xác suất cho biết mỗi kết quả có khả năng xảy ra đến mức nào. Trong chương này, tập các kết quả là hữu hạn. Khi đó một xác suất là một danh sách các trọng số có tổng bằng 1, và mọi câu hỏi về nó trở thành một tổng hữu hạn.

## Kết cục và biến cố

Ta gieo hai con xúc xắc, một đỏ và một xanh. Một kết quả của phép thử là một cặp $(r, b)$ với $r, b \in \{1, \dots, 6\}$, nên có 36 kết quả có thể xảy ra, như @fig:sample-space-dice cho thấy. Với các con xúc xắc cân đối, mỗi cặp có xác suất $1/36$.

::: definition def:finite-probability-space (Không gian xác suất hữu hạn)
Một **không gian xác suất hữu hạn** là một tập hữu hạn khác rỗng $\Omega$ cùng với một hàm $p \colon \Omega \to \mathbb{R}$ sao cho $p(\omega) \ge 0$ với mọi $\omega \in \Omega$ và

$$ \sum_{\omega \in \Omega} p(\omega) = 1 . $$

Các phần tử của $\Omega$ là các kết cục, $\Omega$ là không gian mẫu, và $p(\omega)$ là trọng số của kết cục $\omega$.
:::

::: lean def:finite-probability-space
:::

::: definition def:event (Biến cố)
Một **biến cố** là một tập con $A \subseteq \Omega$. Xác suất của nó là tổng các trọng số của các kết cục của nó:

$$ \mathbb{P}(A) = \sum_{\omega \in A} p(\omega) . $$
:::

::: lean def:event
:::

Biến cố $A$ xảy ra khi kết cục của phép thử nằm trong $A$. Trong @fig:sample-space-dice, biến cố “tổng bằng 7” là tập $\{(1, 6), (2, 5), \dots, (6, 1)\}$ gồm sáu kết cục, nên xác suất của nó là $6/36 = 1/6$. Một kết cục đơn lẻ $\omega$ cho biến cố $\{\omega\}$ với $\mathbb{P}(\{\omega\}) = p(\omega)$.

Ngôn ngữ của biến cố là ngôn ngữ của tập hợp. “$A$ hoặc $B$” là hợp $A \cup B$, “$A$ và $B$” là giao $A \cap B$, và “không $A$” là phần bù $A^c = \Omega \setminus A$. Hai biến cố là rời nhau, hay xung khắc, khi $A \cap B = \emptyset$, tức là chúng không thể cùng xảy ra.

## Không gian đều

Khi mọi kết cục có cùng trọng số, trọng số đó bằng $1/\lvert \Omega \rvert$, và xác suất của một biến cố là tỉ số của hai cỡ:

$$ \mathbb{P}(A) = \frac{\lvert A \rvert}{\lvert \Omega \rvert} . $$ {#eq:dp-uniform}

Đây là không gian đều trên $\Omega$. Ở đây một xác suất là một số đếm, và các công cụ của Chương 1 đến Chương 5 tính được nó.

::: example ex:dp-counting (Tính xác suất bằng phép đếm)
1. Một đồng xu cân đối được tung 10 lần. Các kết cục là $2^{10}$ từ độ dài 10 trên $\{H, T\}$, tất cả có cùng trọng số. Đúng 5 lần mặt ngửa xảy ra trong $\binom{10}{5} = 252$ từ trong số đó, theo @thm:count-subsets, nên xác suất là $252/1024 \approx 0.246$.
2. Chia một tay bài 5 lá từ một bộ bài 52 lá. Các kết cục là $\binom{52}{5} = 2\,598\,960$ tay bài. Một thùng, tức năm lá cùng một chất, có thể được chọn theo $4 \binom{13}{5} = 5148$ cách, nên xác suất của nó khoảng $0.00198$.
3. 8 người của một câu lạc bộ ngồi ngẫu nhiên thành một hàng. Xác suất để hai người cho trước ngồi cạnh nhau là $2 \cdot 7! / 8! = 1/4$: dán hai người đó thành một khối, ta được $7!$ thứ tự của 7 khối, và cặp đó có 2 thứ tự bên trong.
:::

::: pitfall pit:dp-not-uniform (Các kết cục không đồng khả năng)
Tổng của hai con xúc xắc nhận 11 giá trị $2, \dots, 12$, nhưng các giá trị này không đồng khả năng: tổng 2 đến từ một kết cục và tổng 7 đến từ sáu kết cục. Trước khi chia hai số đếm, hãy kiểm tra rằng bạn đếm các kết cục của một không gian đều. Ở đây không gian đều là 36 cặp của @fig:sample-space-dice, không phải 11 tổng.
:::

## Các quy tắc của xác suất

Mọi quy tắc về xác suất trong một không gian hữu hạn đều suy ra từ sự kiện rằng một tổng trên hợp của hai tập rời nhau tách thành hai tổng.

::: proposition prop:dp-rules (Các quy tắc cho biến cố)
Cho $A$ và $B$ là các biến cố trong một không gian xác suất hữu hạn.

1. $\mathbb{P}(\emptyset) = 0$, $\mathbb{P}(\Omega) = 1$ và $0 \le \mathbb{P}(A) \le 1$.
2. Nếu $A$ và $B$ rời nhau, thì $\mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B)$.
3. $\mathbb{P}(A^c) = 1 - \mathbb{P}(A)$.
4. Nếu $A \subseteq B$, thì $\mathbb{P}(A) \le \mathbb{P}(B)$.
5. $\mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B) - \mathbb{P}(A \cap B)$.
6. Cận hợp: $\mathbb{P}(A_1 \cup \dots \cup A_k) \le \mathbb{P}(A_1) + \dots + \mathbb{P}(A_k)$ với mọi biến cố $A_1, \dots, A_k$.
:::

::: proof
Phần 1: tổng rỗng bằng 0, tổng trên $\Omega$ bằng 1 theo @def:finite-probability-space, và một tổng các trọng số không âm trên $A \subseteq \Omega$ nằm giữa 0 và tổng trên $\Omega$. Phần 2: khi $A \cap B = \emptyset$, mỗi kết cục của $A \cup B$ nằm trong đúng một trong hai tập $A$ và $B$, nên tổng trên $A \cup B$ tách thành tổng trên $A$ và tổng trên $B$. Phần 3 là phần 2 cho $A$ và $A^c$, có hợp bằng $\Omega$. Phần 4: $B$ là hợp rời của $A$ và $B \setminus A$, và $\mathbb{P}(B \setminus A) \ge 0$.

Phần 5: $A \cup B$ là hợp rời của $A$ và $B \setminus A$, và $B$ là hợp rời của $A \cap B$ và $B \setminus A$. Theo phần 2, $\mathbb{P}(A \cup B) = \mathbb{P}(A) + \mathbb{P}(B \setminus A)$ và $\mathbb{P}(B) = \mathbb{P}(A \cap B) + \mathbb{P}(B \setminus A)$. Lấy phương trình thứ nhất trừ phương trình thứ hai. Phần 6 suy ra từ phần 5 bằng quy nạp theo $k$, vì $\mathbb{P}(A \cap B) \ge 0$.
:::

::: lean prop:dp-rules
:::

Phần 5 là dạng xác suất của @prop:ie-two-sets, và công thức bao hàm và loại trừ đầy đủ của @thm:inclusion-exclusion đúng cho xác suất với cùng chứng minh. Cận hợp trông có vẻ yếu, nhưng Mục 7 cho thấy nó có thể chứng minh rằng một đối tượng tồn tại.

::: example ex:dp-complement (Phần bù)
Xác suất để có ít nhất một lần ra 6 trong bốn lần gieo một con xúc xắc là bao nhiêu? Phần bù, không có lần nào ra 6, gồm $5^4$ trong $6^4$ kết cục đồng khả năng. Vậy câu trả lời là $1 - (5/6)^4 \approx 0.518$. Việc đếm các kết cục có ít nhất một lần ra 6 sẽ cần bao hàm và loại trừ; phần bù tránh được điều đó.
:::

::: check chk:dp-spaces
1. Gieo hai con xúc xắc. Tìm xác suất để hai số khác nhau, và xác suất để tổng nhiều nhất là 4.
2. Một không gian có $\Omega = \{a, b, c\}$ với $p(a) = 1/2$ và $p(b) = 1/3$. $p(c)$ bằng bao nhiêu, và $\mathbb{P}(\{a, c\})$ bằng bao nhiêu?
3. Các biến cố $A$ và $B$ có $\mathbb{P}(A) = 0.6$ và $\mathbb{P}(B) = 0.7$. Hãy chỉ ra rằng $\mathbb{P}(A \cap B) \ge 0.3$.
:::
