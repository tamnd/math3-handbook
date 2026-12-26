---
title: Thứ tự bộ phận và thứ tự toàn phần
source: content/F1-proofs/06-relations/06-orders-hasse.md
source_hash: "ffb857ad"
translator: agent
reviewed_by: ""
---

Quan hệ tương đương cho biết khi nào hai đối tượng giống nhau. Quan hệ thứ tự cho biết khi nào một đối tượng đứng trước một đối tượng khác. Các quan hệ $\leq$ trên các số, $\subseteq$ trên các tập và “chia hết” trên các số nguyên dương đều là các thứ tự, và bảng ở @sec:relation-properties cho thấy điểm chung của chúng: chúng phản xạ, phản đối xứng và bắc cầu.

## Thứ tự bộ phận

::: definition def:partial-order (Thứ tự bộ phận)
Một **thứ tự bộ phận** trên một tập $A$ là một quan hệ trên $A$ có tính phản xạ, phản đối xứng và bắc cầu. Một tập cùng với một thứ tự bộ phận được gọi là một tập sắp thứ tự bộ phận, hay gọi tắt là poset.
:::

::: lean def:partial-order
:::

Ta thường viết $a \preceq b$ cho một thứ tự bộ phận và đọc là “$a$ nằm dưới $b$” hoặc “$a$ đứng trước $b$”. Ta viết $a \prec b$ khi $a \preceq b$ và $a \neq b$. Với $\leq$ trên các số, $\prec$ là $<$, và với $\subseteq$ trên các tập, $\prec$ là bao hàm thực sự $\subsetneq$.

::: example ex:rel-partial-orders (Các thứ tự bộ phận)
1. Quan hệ $\leq$ trên $\mathbb{N}$, $\mathbb{Z}$, $\mathbb{Q}$ hoặc $\mathbb{R}$.
2. Quan hệ bao hàm $\subseteq$ trên tập lũy thừa $\mathcal{P}(X)$ của một tập $X$.
3. Quan hệ chia hết trên các số nguyên dương, theo @ex:rel-divides-order.
4. Thứ tự từ điển trên các từ: “art” đứng trước “arts”, và “arts” đứng trước “bat”. Hai từ khác nhau được so sánh ở chữ cái đầu tiên mà chúng khác nhau, và một từ đứng trước mọi từ dài hơn bắt đầu bằng nó.
5. Trên tập những người trong một cây phả hệ, quan hệ “$a = b$ hoặc $a$ là tổ tiên của $b$”.
:::

## Thứ tự toàn phần

Hai phần tử $a$ và $b$ của một tập sắp thứ tự bộ phận là so sánh được nếu $a \preceq b$ hoặc $b \preceq a$. Trong $(\mathbb{R}, \leq)$, hai số bất kỳ đều so sánh được. Trong $(\mathcal{P}(X), \subseteq)$ thì không nhất thiết: không tập nào trong hai tập $\{1\}$ và $\{2\}$ chứa tập kia. Đây là lý do của chữ “bộ phận”.

::: definition def:total-order (Thứ tự toàn phần)
Một **thứ tự toàn phần** trên $A$ là một thứ tự bộ phận trong đó hai phần tử bất kỳ đều so sánh được: với mọi $a, b \in A$, $a \preceq b$ hoặc $b \preceq a$. Một thứ tự toàn phần còn được gọi là một thứ tự tuyến tính.
:::

::: lean def:total-order
:::

Các thứ tự $\leq$ trên các tập số và thứ tự từ điển là toàn phần. Quan hệ bao hàm trên $\mathcal{P}(X)$ không toàn phần khi $X$ có ít nhất hai phần tử. Quan hệ chia hết trên các số nguyên dương không toàn phần, vì 2 và 3 không so sánh được. Trong một cây phả hệ, hai anh em họ không so sánh được.

## Biểu đồ Hasse

Đồ thị có hướng của một thứ tự bộ phận có nhiều mũi tên: một khuyên tại mỗi phần tử, do tính phản xạ, và một mũi tên cho mỗi đường tắt, do tính bắc cầu. Một biểu đồ Hasse bỏ đi mọi thứ mà người đọc có thể tự khôi phục. Nó chỉ giữ lại các bước của thứ tự.

::: definition def:hasse-diagram (Biểu đồ Hasse)
Cho $\preceq$ là một thứ tự bộ phận trên một tập hữu hạn $A$. Một phần tử $b$ phủ $a$ nếu $a \prec b$ và không có $c$ nào với $a \prec c \prec b$. **Biểu đồ Hasse** của $\preceq$ vẽ mỗi phần tử thành một chấm, đặt $b$ cao hơn $a$ hễ $a \prec b$, và nối $a$ với $b$ bằng một đoạn thẳng hễ $b$ phủ $a$.
:::

::: lean def:hasse-diagram
:::

Để đọc một biểu đồ Hasse, hãy dùng quy tắc: $a \preceq b$ đúng khi và chỉ khi bạn có thể đi từ $a$ đến $b$ theo các đoạn thẳng luôn đi lên. Đường đi có độ dài bằng không được phép, và nó cho $a \preceq a$. Thứ tự có tính phản đối xứng, nên không có đường đi nào đi lên rồi quay về, và hình vẽ không cần mũi tên: chiều “lên” chính là hướng.

::: example ex:rel-hasse-divisors (Các ước của 12)
Sắp thứ tự các ước $1, 2, 3, 4, 6, 12$ của 12 theo quan hệ chia hết. Số 4 phủ 2, vì $2 \mid 4$ và không có ước nào nằm thực sự giữa chúng. Số 4 không phủ 1, vì $1 \mid 2 \mid 4$. Các cặp $(a, b)$ mà $b$ phủ $a$ là $(1, 2)$, $(1, 3)$, $(2, 4)$, $(2, 6)$, $(3, 6)$, $(4, 12)$ và $(6, 12)$. @fig:hasse-divisors-12 vẽ biểu đồ Hasse. Bạn đọc được $3 \mid 12$ qua đường đi $3, 6, 12$, và đọc được 4 và 6 không so sánh được, vì không có đường đi lên nào nối chúng.
:::

::: figure fig:hasse-divisors-12 {fig=f1-hasse-divisors-12 width=0.3}
Biểu đồ Hasse của các ước của 12 theo quan hệ chia hết. Một đoạn thẳng nối $a$ ở dưới với $b$ ở trên khi $b$ phủ $a$. Mỗi tầng gồm các ước có cùng số thừa số nguyên tố.
:::

::: example ex:rel-hasse-subsets (Các tập con của một tập ba phần tử)
Sắp thứ tự tám tập con của $\{1, 2, 3\}$ theo quan hệ bao hàm. Một tập con $T$ phủ $S$ đúng khi $T$ là $S$ thêm một phần tử. @fig:hasse-subsets vẽ biểu đồ Hasse. Đó là hình lập phương của @fig:power-set-cube, được vẽ với tập rỗng ở dưới cùng. Mỗi đường đi từ $\varnothing$ đến $\{1, 2, 3\}$ thêm ba phần tử theo một thứ tự nào đó, nên có $3! = 6$ đường đi như vậy.
:::

::: figure fig:hasse-subsets {fig=f1-hasse-subsets width=0.45}
Biểu đồ Hasse của các tập con của $\{1, 2, 3\}$ theo quan hệ bao hàm. Đường đi được tô màu thêm 1 trước, rồi 2, rồi 3.
:::

Biểu đồ Hasse của một thứ tự toàn phần trên một tập hữu hạn là một chuỗi thẳng đứng duy nhất. Vì vậy hình vẽ cho thấy ngay một thứ tự còn cách xa tính toàn phần đến mức nào.

::: check chk:rel-orders
1. Quan hệ “$a = b$ hoặc $a < b - 1$” trên $\mathbb{Z}$ có phải là một thứ tự bộ phận không? Nó có toàn phần không?
2. Hãy vẽ biểu đồ Hasse của các ước của 18 theo quan hệ chia hết.
3. Trong @fig:hasse-subsets, những tập con nào so sánh được với $\{1\}$?
:::
