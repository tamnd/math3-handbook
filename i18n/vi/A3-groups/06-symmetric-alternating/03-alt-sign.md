---
title: Chuyển vị và dấu
source: content/A3-groups/06-symmetric-alternating/03-alt-sign.md
source_hash: "73a9544b"
translator: agent
reviewed_by: ""
---

Sau phép đồng nhất, các hoán vị đơn giản nhất là những hoán vị đổi chỗ hai điểm. Mọi hoán vị là một tích của các phép đổi chỗ như vậy, theo nhiều cách. Số phép đổi chỗ không cố định, nhưng A1 đã chứng minh rằng tính chẵn lẻ của nó là cố định (@lem:sign-exchange). Mục này chứng minh lại rằng dấu là một đồng cấu, không dùng định thức, và đọc ra dấu từ kiểu chu trình.

## Các chuyển vị sinh ra nhóm

::: definition def:alt-transposition (Chuyển vị)
Một **chuyển vị** là một 2-chu trình $(a\ b)$: nó đổi chỗ hai điểm $a \neq b$ và giữ cố định mọi điểm khác.
:::

::: lean def:alt-transposition
:::

Một chuyển vị là nghịch đảo của chính nó. Một chu trình là một tích các chuyển vị, tất cả đều chứa điểm đầu tiên của chu trình:
$$ (a_1\ a_2\ \dots\ a_k) = (a_1\ a_k)(a_1\ a_{k-1}) \cdots (a_1\ a_3)(a_1\ a_2) . $$ {#eq:alt-cycle-transpositions}
Để kiểm tra đẳng thức này, hãy theo dõi một điểm từ phải sang trái. Điểm $a_1$ đi tới $a_2$ ở thừa số đầu tiên, và các thừa số sau giữ cố định $a_2$. Một điểm $a_i$ với $1 < i < k$ đứng yên cho đến khi thừa số $(a_1\ a_i)$ gửi nó tới $a_1$, và thừa số tiếp theo $(a_1\ a_{i+1})$ gửi tiếp nó tới $a_{i+1}$. Điểm $a_k$ đi tới $a_1$ ở thừa số cuối cùng. Ví dụ, $(1\ 2\ 3) = (1\ 3)(1\ 2)$ và $(1\ 5\ 9\ 4) = (1\ 4)(1\ 9)(1\ 5)$.

::: proposition prop:alt-transpositions-generate (Các chuyển vị sinh ra nhóm)
Cho $n \geq 2$.

1. Mọi hoán vị trong $S_n$ là một tích các chuyển vị.
2. Mọi hoán vị trong $S_n$ là một tích của $n - 1$ chuyển vị kề $(1\ 2), (2\ 3), \dots, (n-1\ n)$.
:::

::: proof
1. Phép đồng nhất là $(1\ 2)(1\ 2)$. Mọi hoán vị khác là một tích các chu trình theo @thm:alt-cycle-decomposition, và mỗi chu trình là một tích các chuyển vị theo @eq:alt-cycle-transpositions.
2. Theo phần 1, chỉ cần viết mỗi chuyển vị $(i\ j)$ với $i < j$ thành một tích các chuyển vị kề. Ta quy nạp theo $j - i$. Với $j = i + 1$ không có gì phải làm. Với $j > i + 1$, quy tắc đặt lại nhãn @eq:alt-relabel cho
$$ (i\ j) = (i\ i{+}1)\,(i{+}1\ j)\,(i\ i{+}1) , $$
vì $(i\ i{+}1)$ là nghịch đảo của chính nó và đổi chỗ hai nhãn $i$ và $i + 1$. Thừa số ở giữa có khoảng cách nhỏ hơn $j - i - 1$, nên theo giả thiết quy nạp nó là một tích các chuyển vị kề.
:::

::: lean prop:alt-transpositions-generate
:::

Các tích của chuyển vị kề là các sơ đồ dây của @fig:alt-adjacent-swaps. Mỗi chỗ bắt chéo đổi chỗ hai dây ở hai vị trí cạnh nhau. Đây là hình các sợi dây trong A1 (@fig:permutation-sign), được vẽ từng chỗ bắt chéo một.

::: figure fig:alt-adjacent-swaps {fig=a3-alt-adjacent-swaps width=0.7}
Ba phép đổi chỗ hai phần tử cạnh nhau đưa danh sách $1\ 2\ 3\ 4$ thành $3\ 1\ 4\ 2$: trước hết ở các vị trí 2 và 3, rồi ở các vị trí 3 và 4, rồi ở các vị trí 1 và 2. Danh sách $3\ 1\ 4\ 2$ có ba nghịch thế $3 > 1$, $3 > 2$ và $4 > 2$, và mọi cách sắp xếp bằng các phép đổi chỗ đều dùng một số lẻ phép đổi chỗ.
:::

## Dấu là một đồng cấu

A1 đã định nghĩa dấu $\operatorname{sgn} \sigma = (-1)^{N(\sigma)}$, với $N(\sigma)$ là số nghịch thế của danh sách $\sigma(1), \dots, \sigma(n)$ (@def:permutation-sign). Chương 3 đã chứng minh rằng $\operatorname{sgn}$ là một đồng cấu bằng quy tắc nhân của định thức. Đây là một chứng minh chỉ dùng các chuyển vị.

::: proposition prop:alt-sign-hom (Dấu của một tích)
Với mọi $\sigma, \tau \in S_n$,
$$ \operatorname{sgn}(\sigma\tau) = \operatorname{sgn} \sigma \operatorname{sgn} \tau . $$
Một chuyển vị có dấu $-1$, và một tích của $m$ chuyển vị có dấu $(-1)^m$. Một $k$-chu trình có dấu $(-1)^{k-1}$.
:::

::: proof
Cho $t = (i\ j)$ với $i < j$. Danh sách của $\sigma t$ là $\sigma(t(1)), \dots, \sigma(t(n))$. Đó là danh sách của $\sigma$ với hai phần tử ở các vị trí $i$ và $j$ bị đổi chỗ. Vậy $\operatorname{sgn}(\sigma t) = -\operatorname{sgn} \sigma$ theo @lem:sign-exchange. Với $\sigma = e$ điều này cho $\operatorname{sgn} t = -1$.

Bây giờ viết $\tau = t_1 t_2 \cdots t_m$ thành một tích các chuyển vị (@prop:alt-transpositions-generate). Áp dụng bước đầu tiên $m$ lần cho $\operatorname{sgn}(\sigma t_1 \cdots t_m) = (-1)^m \operatorname{sgn} \sigma$. Với $\sigma = e$ điều này thành $\operatorname{sgn} \tau = (-1)^m$, và do đó $\operatorname{sgn}(\sigma\tau) = \operatorname{sgn} \sigma \operatorname{sgn} \tau$. Một $k$-chu trình là một tích của $k - 1$ chuyển vị theo @eq:alt-cycle-transpositions, nên dấu của nó là $(-1)^{k-1}$.
:::

::: lean prop:alt-sign-hom
:::

Vậy một hoán vị không thể vừa là tích của một số chẵn vừa là tích của một số lẻ chuyển vị. Bây giờ dấu của một hoán vị có thể đọc ra từ kiểu chu trình của nó: một chu trình độ dài chẵn là lẻ, và một chu trình độ dài lẻ là chẵn. Hoán vị của @fig:alt-cycle-arrows, có kiểu $4 + 3 + 2$, có dấu $(-1)^3 (-1)^2 (-1)^1 = 1$. Tổng quát, nếu $\sigma \in S_n$ có $c$ chu trình, kể cả các điểm bất động, thì $\operatorname{sgn} \sigma = (-1)^{n - c}$, vì một chu trình độ dài $k$ góp $k - 1$ vào số mũ.

## Nhóm thay phiên

::: definition def:alt-alternating-group (Nhóm thay phiên)
Một hoán vị $\sigma$ là một **hoán vị chẵn** nếu $\operatorname{sgn} \sigma = 1$ và là một **hoán vị lẻ** nếu $\operatorname{sgn} \sigma = -1$. Các hoán vị chẵn trong $S_n$ tạo thành **nhóm thay phiên**
$$ A_n = \ker(\operatorname{sgn} : S_n \to \{1, -1\}) . $$
:::

::: lean def:alt-alternating-group
:::

Là một hạt nhân, $A_n$ là một nhóm con chuẩn tắc của $S_n$. Với $n \geq 2$, dấu là toàn ánh, vì $\operatorname{sgn}(1\ 2) = -1$. Vậy $S_n / A_n$ có cấp 2 theo định lý đẳng cấu thứ nhất (@thm:hom-first-isomorphism), và $|A_n| = n!/2$. Các hoán vị lẻ tạo thành lớp kề còn lại, $(1\ 2) A_n$.

Các trường hợp nhỏ là $A_2 = \{e\}$ và $A_3 = \{e, (1\ 2\ 3), (1\ 3\ 2)\}$, một nhóm cyclic cấp 3. Nhóm $A_4$ có 12 phần tử: phần tử đơn vị, ba tích của hai chuyển vị rời nhau và tám 3-chu trình. Trong $S_5$, các lớp chẵn là bốn ô được tô đậm của @fig:alt-classes-s5, với các kiểu $1+1+1+1+1$, $2+2+1$, $3+1+1$ và $5$, và $1 + 15 + 20 + 24 = 60$.

Qua ánh xạ $\sigma \mapsto M_\sigma$ tới các ma trận hoán vị, $\operatorname{sgn} \sigma = \det M_\sigma$. Vậy $A_n$ là tập các hoán vị có ma trận nằm trong $\mathrm{SL}_n$. Cho nhóm các phép quay của hình lập phương tác động lên bốn đường chéo, như ở @sec:act-orbit-stabilizer. Các phép quay cho hoán vị chẵn của các đường chéo là phép đồng nhất, 8 phép quay một phần ba vòng quanh một trục qua đỉnh và 3 phép quay nửa vòng quanh một trục qua mặt.

::: check chk:alt-sign
1. Tìm dấu của $(1\ 2\ 3\ 4)$, $(1\ 2)(3\ 4\ 5)$ và $(1\ 2\ 3)(4\ 5\ 6\ 7\ 8)$.
2. Viết $(1\ 4)$ thành một tích các chuyển vị kề.
3. Hoán vị của $\{1, \dots, 8\}$ có dòng dưới là $2\ 1\ 4\ 3\ 6\ 5\ 8\ 7$ là chẵn hay lẻ?
:::
