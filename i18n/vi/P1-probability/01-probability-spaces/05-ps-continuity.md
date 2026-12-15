---
title: Liên tục từ dưới và từ trên
source: content/P1-probability/01-probability-spaces/05-ps-continuity.md
source_hash: "5dcc5744"
translator: agent
reviewed_by: ""
---

Tung một đồng xu cân đối lặp đi lặp lại. Gọi $A_n$ là biến cố “có mặt ngửa trong $n$ lần tung đầu”. Phần bù của nó, “$n$ lần tung đầu đều ra mặt sấp”, có xác suất $2^{-n}$, nên $\mathbb{P}(A_n) = 1 - 2^{-n}$. Các biến cố này tăng dần: $A_1 \subseteq A_2 \subseteq A_3 \subseteq \cdots$, và hợp của chúng là biến cố $A$ “mặt ngửa xuất hiện ở một lần tung nào đó”. Liệu $\mathbb{P}(A)$ có bằng giới hạn $\lim_{n \to \infty} (1 - 2^{-n}) = 1$ không? Câu trả lời là có, và lý do là tính cộng tính đếm được.

## Định lý

Ta nói các biến cố $A_1, A_2, \ldots$ tăng nếu $A_1 \subseteq A_2 \subseteq A_3 \subseteq \cdots$, và giảm nếu $A_1 \supseteq A_2 \supseteq A_3 \supseteq \cdots$. @fig:ps-cont-below và @fig:ps-cont-above vẽ hai trường hợp này cho một điểm đều trong $[0, 1]$, trong đó xác suất của một khoảng là độ dài của nó. @sec:ps-uniform-interval xây dựng xác suất này.

::: figure fig:ps-cont-below {fig=p1-continuity-below width=0.9}
Liên tục từ dưới. Các khoảng tăng $A_n = [0, \frac{n}{n+1}]$ có xác suất $\frac12, \frac23, \frac34, \ldots$. Hợp của chúng là $A = [0, 1)$, và $\mathbb{P}(A_n)$ tăng tới $\mathbb{P}(A) = 1$. Đầu mút rỗng cho thấy $1$ không thuộc $A$.
:::

::: theorem thm:continuity-of-probability (Tính liên tục của xác suất)
Cho $(\Omega, \mathcal{F}, \mathbb{P})$ là một không gian xác suất.

1. (Từ dưới) Nếu $A_1 \subseteq A_2 \subseteq \cdots$ là các biến cố và $A = \bigcup_{n=1}^{\infty} A_n$, thì $\mathbb{P}(A_n) \to \mathbb{P}(A)$ khi $n \to \infty$.
2. (Từ trên) Nếu $A_1 \supseteq A_2 \supseteq \cdots$ là các biến cố và $A = \bigcap_{n=1}^{\infty} A_n$, thì $\mathbb{P}(A_n) \to \mathbb{P}(A)$ khi $n \to \infty$.
:::

::: proof
1. Ta cắt hợp thành các vành, như trong chứng minh của @thm:union-bound. Đặt $B_1 = A_1$ và $B_k = A_k \setminus A_{k-1}$ với $k \ge 2$. Vì các biến cố tăng, $B_k$ là tập các kết cục xuất hiện thêm ở bước $k$. Các vành đôi một rời nhau: nếu $j < k$ thì $B_j \subseteq A_j \subseteq A_{k-1}$, và $B_k$ không chứa điểm nào của $A_{k-1}$. Bằng quy nạp theo $n$, $n$ vành đầu tiên tạo thành $A_n$, tức là $A_n = B_1 \cup \cdots \cup B_n$. Do đó hợp của mọi vành là $A$. Tính cộng tính đếm được và tính cộng tính hữu hạn cho
$$ \mathbb{P}(A) = \sum_{k=1}^{\infty} \mathbb{P}(B_k) = \lim_{n \to \infty} \sum_{k=1}^{n} \mathbb{P}(B_k) = \lim_{n \to \infty} \mathbb{P}(A_n) . $$
Đẳng thức ở giữa là định nghĩa tổng của một chuỗi như giới hạn của các tổng riêng.
2. Ta chuyển sang phần bù. Các biến cố $A_n^c$ tăng, và theo các luật De Morgan (@prop:sets-de-morgan-families), hợp của chúng là $\left(\bigcap_n A_n\right)^c = A^c$. Theo phần 1, $\mathbb{P}(A_n^c) \to \mathbb{P}(A^c)$. Theo quy tắc phần bù (@thm:probability-properties), điều này nghĩa là $1 - \mathbb{P}(A_n) \to 1 - \mathbb{P}(A)$, nên $\mathbb{P}(A_n) \to \mathbb{P}(A)$.
:::

::: lean thm:continuity-of-probability
:::

Tên gọi nói lên ý nghĩa của định lý. Nếu các biến cố tiến tới $A$ từ bên trong hoặc từ bên ngoài, thì xác suất của chúng tiến tới $\mathbb{P}(A)$. Xác suất là một hàm liên tục dọc theo các họ biến cố đơn điệu. Theo tính đơn điệu, các số $\mathbb{P}(A_n)$ tăng ở phần 1 và giảm ở phần 2, nên các giới hạn là một [[supremum]] và một cận dưới đúng.

::: figure fig:ps-cont-above {fig=p1-continuity-above width=0.9}
Liên tục từ trên. Các khoảng $A_n$ có tâm $\frac12$ và độ dài $\frac1n$, nên chúng co lại. Giao của chúng là điểm duy nhất $\frac12$, và $\mathbb{P}(A_n) = \frac1n$ giảm tới $\mathbb{P}(\{\frac12\}) = 0$.
:::

## Ví dụ

::: example ex:ps-head-eventually (Mặt ngửa hầu chắc chắn xuất hiện)
Với đồng xu ở đầu mục, $A_n$ tăng tới $A$ “mặt ngửa xuất hiện ở một lần tung nào đó”. Theo tính liên tục từ dưới, $\mathbb{P}(A) = \lim (1 - 2^{-n}) = 1$. Do đó biến cố $N = A^c$ “không bao giờ ra mặt ngửa” có xác suất 0, như @ex:ps-never-head đã tìm ra bằng một cận. Chứng minh này cũng dùng được cho một đồng xu có $\mathbb{P}(\text{mặt ngửa}) = p > 0$ ở mỗi lần tung: khi đó $\mathbb{P}(A_n) = 1 - (1 - p)^n \to 1$.
:::

::: example ex:ps-point-zero (Một điểm có xác suất 0)
Trong @fig:ps-cont-above, $A_n = [\frac12 - \frac{1}{2n}, \frac12 + \frac{1}{2n}]$. Các khoảng này giảm, và giao của chúng là $\{\frac12\}$: điểm $\frac12$ nằm trong mọi $A_n$, còn một điểm $x \ne \frac12$ nằm ngoài $A_n$ ngay khi $\frac{1}{2n} < |x - \frac12|$. Theo tính liên tục từ trên, $\mathbb{P}(\{\frac12\}) = \lim \frac1n = 0$.
:::

::: example ex:ps-worked-limit (Một giới hạn của các xác suất)
Một ví dụ mẫu cho phương pháp này. Gieo một con xúc xắc cân đối lặp đi lặp lại. Tìm xác suất để mặt 6 không bao giờ xuất hiện.

Bước 1: đặt tên cho các biến cố đơn điệu. Gọi $C_n$ là biến cố “không có mặt 6 trong $n$ lần gieo đầu”. Khi đó $C_1 \supseteq C_2 \supseteq \cdots$, vì không có mặt 6 trong $n + 1$ lần gieo thì cũng không có mặt 6 trong $n$ lần gieo.

Bước 2: xác định biến cố giới hạn. Giao $\bigcap_n C_n$ là biến cố “không lần gieo nào ra mặt 6”, chính là biến cố ta cần.

Bước 3: tính toán và chuyển qua giới hạn. $\mathbb{P}(C_n) = (5/6)^n$, nên xác suất cần tìm là $\lim (5/6)^n = 0$.
:::

::: pitfall pit:ps-continuity-needs-finite (Liên tục từ trên cần tổng khối lượng hữu hạn)
Chứng minh của phần 2 dùng $\mathbb{P}(\Omega) = 1$ thông qua quy tắc phần bù. Với một hàm tập cộng tính đếm được nhận giá trị $\infty$ trên $\Omega$, kết luận sai. Gọi $\mu(A)$ là số phần tử của $A \subseteq \mathbb{N}$. Hàm này cộng tính đếm được, nhưng $\mu(\mathbb{N}) = \infty$. Các tập $A_n = \{n, n + 1, n + 2, \ldots\}$ giảm tới $\varnothing$, nhưng $\mu(A_n) = \infty$ với mọi $n$, còn $\mu(\varnothing) = 0$. Ngoài ra, định lý cần các biến cố đơn điệu: với các biến cố lúc lên lúc xuống, $\mathbb{P}(A_n)$ không nhất thiết hội tụ.
:::

Thật ra, khi đã có tính cộng tính hữu hạn, tính liên tục tương đương với tính cộng tính đếm được. @exr:ps-continuity-full yêu cầu bạn chứng minh điều này. Vậy tiên đề cộng tính đếm được cũng chính là mệnh đề “xác suất liên tục”, một dạng thường dễ chấp nhận hơn.

::: check chk:ps-continuity
1. Với một điểm đều trong $[0, 1]$, các khoảng $[\frac1n, 1]$ tăng. Hợp của chúng là gì, và tính liên tục từ dưới cho ta điều gì?
2. Trong vô hạn lần tung một đồng xu cân đối, gọi $D_n$ là biến cố “$n$ lần tung đầu xen kẽ $H, T, H, T, \ldots$”. Tìm $\mathbb{P}(D_n)$ và xác suất để mọi lần tung xen kẽ, bắt đầu bằng $H$.
3. Vì sao ta không thể áp dụng tính liên tục cho $A_n = [0, \frac12]$ với $n$ lẻ và $A_n = [\frac12, 1]$ với $n$ chẵn?
:::
