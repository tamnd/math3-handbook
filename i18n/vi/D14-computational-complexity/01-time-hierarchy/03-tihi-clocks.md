---
title: "Đồng hồ"
source: content/D14-computational-complexity/01-time-hierarchy/03-tihi-clocks.md
source_hash: "44048b23"
translator: agent
reviewed_by: ""
---

Để dừng sau $T(n)$ bước, trước hết một máy phải tìm ra $T(n)$ lớn bao nhiêu, trong không quá khoảng $T(n)$ bước. Ta viết $\operatorname{bin}(m)$ cho cách viết nhị phân của $m \geq 1$ và $\ell(m) = \lfloor \log m \rfloor + 1$ cho độ dài của cách viết này.

::: definition def:tihi-constructible (Hàm dựng được theo thời gian) {lean="none: Mathlib chưa có những cận như vậy"}
Một hàm $T \colon \mathbb{N} \to \mathbb{N}$ với $T(n) \geq n + 1$ là một [[time-constructible-function|**hàm dựng được theo thời gian**]] (time-constructible) nếu có một máy tính hàm này trong chính thời gian của nó. Điều này có nghĩa là trên mỗi đầu vào $x$, máy viết $\operatorname{bin}(T(|x|))$ lên băng đầu ra và dừng trong vòng $c \, T(|x|)$ bước, với một hằng số $c$.
:::

Các cận thường gặp đều thuộc loại này, vì phép cộng và phép nhân giữ nguyên tính chất đó.

::: proposition prop:tihi-constructible (Các cận dựng được) {lean="none: Mathlib chưa có những cận như vậy"}
1. Nếu $S$ và $T$ dựng được theo thời gian, thì $S + T$, $S \cdot T$ và $T^k$ với mỗi $k \geq 1$ cũng vậy.
2. Các hàm $n^k$ với $k \geq 1$, $n\lceil \log n \rceil$ và $2^n$ dựng được theo thời gian, trong đó mỗi hàm lấy giá trị $n + 1$ ở những chỗ nó nhỏ hơn $n + 1$.
:::

::: proof
1. Tính hai số ở dạng nhị phân trên hai băng làm việc, ở giữa hai phép tính thì đưa đầu đọc của băng đầu vào về ô $1$. Việc này mất $O(S(n) + T(n))$ bước. Phép cộng hai số mất thêm $O(\ell(S(n)) + \ell(T(n)))$ bước. Phép nhân đặt tính cộng một bản sao đã dịch chỗ của số thứ hai cho mỗi chữ số của số thứ nhất, và việc này mất $O(\ell(S(n)) \, \ell(T(n)))$ bước. Vì $\ell(m) \leq m$, các chi phí này không vượt quá cấp độ lớn của các kết quả. Với $T^k$, ta lặp lại phép nhân.
2. Máy đọc $x$ từ trái sang phải và cộng $1$ vào một bộ đếm nhị phân trên một băng làm việc cho mỗi chữ cái. Một phép tăng làm thay đổi $f$ chữ số tốn không quá $2f$ bước dịch, và cả $n$ phép tăng gộp lại làm thay đổi ít hơn $2n$ chữ số (D12, @thm:amz-counter). Vậy sau $O(n)$ bước máy có $\operatorname{bin}(n)$. Vài phép tính trên các cách viết nhị phân này cho $\operatorname{bin}(n^k)$ và $\operatorname{bin}(n + 1)$, và số lớn hơn là đầu ra. Các phép tính đó mất $O(\log^2 n)$ bước với $k$ cố định. Với $n \geq 2$ ta có $\lceil \log n \rceil = \ell(n - 1)$. Vậy máy trừ đi $1$, đếm số chữ số, rồi nhân với $n$. Cuối cùng, $\operatorname{bin}(2^n)$ là một chữ số $1$ và $n$ chữ số không, và máy viết chúng trong khi đọc đầu vào.
:::

::: example ex:tihi-nlogn (Một đồng hồ cho $n\lceil \log n \rceil$)
Cho $|x| = 1000$. Bộ đếm đạt tới $\operatorname{bin}(1000) = 1111101000$, có sáu chữ số một. Theo phép đếm chính xác của D12, bộ đếm đã làm thay đổi $2 \cdot 1000 - 6 = 1994$ chữ số. Cách viết nhị phân của $999$ có $10$ chữ số, nên $\lceil \log 1000 \rceil = 10$. Tích là $1000 \cdot 10 = 10\,000$, với cách viết nhị phân $10011100010000$ gồm $14$ chữ số. Vậy đồng hồ được đặt xong sau vài nghìn bước.
:::

Không phải cận nào cũng dựng được. @thm:tihi-gap cho một cận tính được mà không dựng được, và @exr:tihi-not-constructible yêu cầu chứng minh điều đó.

## Một máy có đồng hồ

::: lemma lem:tihi-clock (Đồng hồ cho một máy) {lean="none: Mathlib không đếm số bước của các máy như thế này"}
Cho $T$ là một hàm dựng được theo thời gian và cho $M$ là một máy bất kỳ. Có một máy $M^T$ dừng trên mọi đầu vào $x$ có độ dài $n$ sau $O(T(n))$ bước. Nếu $M$ dừng trên $x$ trong vòng $T(n)$ bước, thì $M^T$ cho cùng câu trả lời. Nếu không, $M^T$ bác bỏ $x$. Hằng số trong $O(T(n))$ phụ thuộc vào $T$ và không phụ thuộc vào $M$.
:::

::: proof
Máy $M^T$ có các băng làm việc của $M$ và thêm một số băng cho đồng hồ. Trước hết nó viết $\operatorname{bin}(T(n))$ lên một băng dành cho đồng hồ và đưa đầu đọc của băng đầu vào về ô $1$. Sau đó nó lặp lại hai việc: trừ $1$ khỏi đồng hồ, và thực hiện một bước của $M$ trên các băng còn lại. Khi $M$ dừng, nó dừng với câu trả lời của $M$. Nếu đồng hồ về $0$ trước lúc đó, nó bác bỏ.

Một phép trừ có thể làm thay đổi nhiều chữ số. Nhưng việc đếm lùi từ $T(n)$ về $0$ làm thay đổi đúng những chữ số như việc đếm tiến từ $0$ tới $T(n)$, theo thứ tự ngược lại. Vậy mọi phép trừ gộp lại làm thay đổi ít hơn $2 \, T(n)$ chữ số, và tốn $O(T(n))$ bước.
:::

Vậy mỗi tập trong $\mathrm{DTIME}(T)$ có một máy mà cách dựng của nó bảo đảm rằng nó dừng trong thời gian $O(T(n))$. Từ đây ta có một danh sách mọi tập trong $\mathrm{P}$.

::: proposition prop:tihi-clocked-list (Một danh sách các máy có đồng hồ cho P) {lean="none: Mathlib chưa có máy có đồng hồ"}
Có các máy $P_1, P_2, \dots$ và các đa thức $p_1, p_2, \dots$ sao cho $P_j$ chạy trong thời gian $p_j$ với mỗi $j$, và $\mathrm{P}$ là lớp các tập mà một máy $P_j$ nào đó quyết định. Một thuật toán tính một mã của $P_j$ và đa thức $p_j$ từ $j$.
:::

::: proof
Với $k \geq 1$, đặt $T_k(n) = n^k + k$. Khi đó $T_k(n) \geq n + 1$. Hàm này dựng được theo chứng minh của @prop:tihi-constructible, và chứng minh đó cũng cho máy tính hàm này. Ta đánh số các cặp $(i, k)$ các số nguyên dương bằng $j = 1, 2, \dots$. Nếu $j$ là số của cặp $(i, k)$, gọi $P_j$ là máy $M_i^{T_k}$ của @lem:tihi-clock. Chứng minh của bổ đề là một cách dựng, nên có một thuật toán viết ra bảng của $P_j$. Thuật toán đó cũng cho một hằng số tường minh $c_k$ sao cho $P_j$ chạy trong thời gian $p_j(n) = c_k (n^k + k)$.

Vậy mỗi máy $P_j$ quyết định một tập trong $\mathrm{P}$. Ngược lại, giả sử một máy $M = M_i$ quyết định $A$ trong thời gian $c \max(n^a, n + 1)$ với các số nguyên $a, c \geq 1$. Lấy $k = a + 1 + 2c$. Với $n \leq 1$, thời gian không vượt quá $2c \leq T_k(n)$. Với $n \geq 2$, ta có $\max(n^a, n + 1) \leq n^{a + 1}$ và $n^{2c} \geq c$, nên thời gian không vượt quá $n^k \leq T_k(n)$. Vậy máy $P_j$ ứng với cặp $(i, k)$ quyết định $A$.
:::

Danh sách này không nói máy nào trong các máy ban đầu $M_i$ là nhanh. Nó ngắt mỗi máy chậm. Ta không thể làm tốt hơn.

::: pitfall pit:tihi-which-are-fast (Không thuật toán nào tìm ra các máy nhanh)
Không thuật toán nào tìm ra những máy chạy trong thời gian đa thức trong số các máy $M_1, M_2, \dots$. Cho $M$ là một máy và $w$ là một từ. Dựng một máy $M'$ mà trên đầu vào $x$ chạy $M$ trên $w$ trong $|x|$ bước. Nếu tới lúc đó $M$ chưa dừng, $M'$ dừng. Nếu $M$ đã dừng, $M'$ chạy tiếp $2^{|x|}$ bước nữa. Vậy $M'$ chạy trong thời gian đa thức khi và chỉ khi $M$ không dừng trên $w$, và một thuật toán tìm ra các máy nhanh sẽ quyết định được bài toán dừng, trái với @thm:halt-halting. Hãy dùng danh sách có đồng hồ khi một chứng minh phải đi qua mọi tập trong $\mathrm{P}$.
:::

::: check chk:tihi-clocks
1. Vì sao $T(n) = n + \lfloor \log(n + 1) \rfloor + 1$ dựng được theo thời gian?
2. Có bao nhiêu chữ số thay đổi khi một bộ đếm đi từ $1024$ xuống $0$?
3. Hai số $j$ của danh sách trong @prop:tihi-clocked-list ứng với cùng một tập $A$. Đây có phải là một vấn đề không?
:::
