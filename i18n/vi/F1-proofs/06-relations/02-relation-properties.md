---
title: Quan hệ phản xạ, đối xứng, phản đối xứng và bắc cầu
source: content/F1-proofs/06-relations/02-relation-properties.md
source_hash: "c7776b31"
translator: agent
reviewed_by: ""
---

Có bốn tính chất của một quan hệ trên một tập xuất hiện lặp đi lặp lại. Mỗi tính chất là một mệnh đề có “với mọi”, nên bạn chứng minh nó bằng một phần tử tùy ý và bác bỏ nó bằng một phản ví dụ. Trong mục này, $R$ là một quan hệ trên một tập $A$.

## Bốn tính chất

::: definition def:reflexive (Quan hệ phản xạ)
Quan hệ $R$ là **phản xạ** nếu $a \mathrel{R} a$ với mọi $a \in A$.
:::

::: lean def:reflexive
:::

::: definition def:rel-symmetric (Quan hệ đối xứng)
Quan hệ $R$ là **đối xứng** nếu với mọi $a, b \in A$, $a \mathrel{R} b$ kéo theo $b \mathrel{R} a$.
:::

::: lean def:rel-symmetric
:::

::: definition def:antisymmetric (Quan hệ phản đối xứng)
Quan hệ $R$ là **phản đối xứng** nếu với mọi $a, b \in A$, $a \mathrel{R} b$ và $b \mathrel{R} a$ cùng nhau kéo theo $a = b$.
:::

::: lean def:antisymmetric
:::

::: definition def:transitive (Quan hệ bắc cầu)
Quan hệ $R$ là **bắc cầu** nếu với mọi $a, b, c \in A$, $a \mathrel{R} b$ và $b \mathrel{R} c$ cùng nhau kéo theo $a \mathrel{R} c$.
:::

::: lean def:transitive
:::

Mỗi tính chất có một hình ảnh trong đồ thị có hướng, và @fig:relation-properties vẽ cho mỗi tính chất một quan hệ có tính chất đó.

- Phản xạ: mỗi chấm có một khuyên. Trong bảng, đường chéo chỉ chứa số 1.
- Đối xứng: mỗi mũi tên giữa hai chấm có một mũi tên đi ngược lại. Bảng không đổi khi lấy đối xứng qua đường chéo.
- Phản đối xứng: không có hai chấm khác nhau nào có mũi tên theo cả hai chiều.
- Bắc cầu: hễ hai mũi tên tạo thành một đường đi $a \to b \to c$ thì cũng có đường tắt $a \to c$.

::: figure fig:relation-properties {fig=f1-relation-properties width=0.95}
Bốn quan hệ trên $\{1, 2, 3\}$, mỗi quan hệ có một tính chất. (a) Mỗi chấm có một khuyên. (b) Mỗi mũi tên có một mũi tên đi ngược lại. (c) Không có hai chấm nào có mũi tên theo cả hai chiều, và khuyên thì được phép. (d) Đường đi $1 \to 2 \to 3$ có đường tắt $1 \to 3$.
:::

## Ví dụ

Bảng sau liệt kê các tính chất của một số quan hệ bạn đã biết. Trong mỗi hàng, “có” nghĩa là tính chất đúng với mọi phần tử.

| Quan hệ | Tập | Phản xạ | Đối xứng | Phản đối xứng | Bắc cầu |
| --- | --- | --- | --- | --- | --- |
| $a = b$ | tập bất kỳ | có | có | có | có |
| $a < b$ | $\mathbb{R}$ | không | không | có | có |
| $a \leq b$ | $\mathbb{R}$ | có | không | có | có |
| $a$ chia hết $b$ | các số nguyên dương | có | không | có | có |
| $a$ chia hết $b$ | $\mathbb{Z}$ | có | không | không | có |
| $S \subseteq T$ | $\mathcal{P}(X)$ | có | không | có | có |
| $\lvert a - b \rvert \leq 1$ | $\mathbb{R}$ | có | có | không | không |
| $a$ là anh chị em ruột của $b$ | con người | không | có | không | không |

Một vài ô cần giải thích thêm. Quan hệ $<$ là phản đối xứng vì “$a < b$ và $b < a$” không bao giờ đúng, nên phép kéo theo trong @def:antisymmetric đúng với một tiền đề sai (Chương 1). Quan hệ chia hết trên các số nguyên không phản đối xứng, vì $2$ chia hết $-2$ và $-2$ chia hết $2$, nhưng $2 \neq -2$. Trên các số nguyên dương, điều này không thể xảy ra, như ví dụ sau cho thấy. Quan hệ $\lvert a - b \rvert \leq 1$ không bắc cầu: $\lvert 0 - 1 \rvert \leq 1$ và $\lvert 1 - 2 \rvert \leq 1$, nhưng $\lvert 0 - 2 \rvert = 2$.

## Chứng minh và phản ví dụ

Bốn định nghĩa cho ta các khuôn mẫu, giống như các định nghĩa đơn ánh và toàn ánh ở Chương 5.

- Để chứng minh $R$ bắc cầu: lấy $a, b, c \in A$ với $a \mathrel{R} b$ và $b \mathrel{R} c$, rồi suy ra $a \mathrel{R} c$.
- Để chứng minh $R$ không bắc cầu: tìm ba phần tử với $a \mathrel{R} b$ và $b \mathrel{R} c$ nhưng không có $a \mathrel{R} c$.

Ba tính chất còn lại làm theo cùng một cách.

::: example ex:rel-divides-order (Quan hệ chia hết trên các số nguyên dương)
Gọi $A$ là tập các số nguyên dương, và cho $a \mathrel{D} b$ nghĩa là $a$ chia hết $b$.

- Phản xạ: $a = a \cdot 1$, nên $a \mathrel{D} a$.
- Bắc cầu: giả sử $a \mathrel{D} b$ và $b \mathrel{D} c$. Khi đó $b = ak$ và $c = bl$ với các số nguyên $k$ và $l$ nào đó. Vậy $c = (ak)l = a(kl)$, và $kl$ là một số nguyên. Do đó $a \mathrel{D} c$.
- Phản đối xứng: giả sử $a \mathrel{D} b$ và $b \mathrel{D} a$. Khi đó $b = ak$ và $a = bl$, và $k, l$ dương vì $a$ và $b$ dương. Vậy $a = akl$, do đó $kl = 1$, do đó $k = l = 1$ và $a = b$.
- Không đối xứng: $1 \mathrel{D} 2$, nhưng 2 không chia hết 1.
:::

Chứng minh tính phản đối xứng đã dùng việc $a$ và $b$ dương. Đây chính là chỗ chứng minh thất bại trên $\mathbb{Z}$, nơi có thể có $k = l = -1$.

::: pitfall pit:rel-symmetric-transitive (Đối xứng và bắc cầu không suy ra phản xạ)
Sau đây là một chứng minh sai cho khẳng định rằng một quan hệ đối xứng và bắc cầu thì phản xạ. “Lấy $a \in A$. Lấy $b$ với $a \mathrel{R} b$. Theo tính đối xứng, $b \mathrel{R} a$. Theo tính bắc cầu, từ $a \mathrel{R} b$ và $b \mathrel{R} a$ ta được $a \mathrel{R} a$.” Lỗi nằm ở bước thứ hai: có thể không có $b$ nào với $a \mathrel{R} b$. Chẳng hạn, quan hệ $\{(1, 1)\}$ trên $\{1, 2\}$ là đối xứng và bắc cầu, nhưng nó không phản xạ, vì thiếu $(2, 2)$. Chứng minh trên vẫn cho thấy một điều đúng: nếu mỗi $a$ có quan hệ với ít nhất một phần tử, thì một quan hệ đối xứng và bắc cầu là phản xạ.
:::

::: remark rem:rel-antisymmetric-not-opposite (Phản đối xứng không có nghĩa là “không đối xứng”)
“Phản đối xứng” không có nghĩa là “không đối xứng”. Quan hệ bằng nhau vừa đối xứng vừa phản đối xứng. Quan hệ $\{(1, 2), (2, 1), (1, 3)\}$ trên $\{1, 2, 3\}$ không có tính chất nào trong hai tính chất đó: nó chứa cặp $(1, 2)$ và ảnh qua gương $(2, 1)$ của cặp này, nên nó không phản đối xứng, và nó chứa $(1, 3)$ nhưng không chứa $(3, 1)$, nên nó không đối xứng.
:::

::: check chk:rel-properties
1. Quan hệ $\{(1, 1), (1, 2), (2, 1), (2, 2), (3, 3)\}$ trên $\{1, 2, 3\}$ có những tính chất nào trong bốn tính chất trên?
2. Trên $\mathbb{Z}$, cho $a \mathrel{R} b$ nghĩa là $a + b$ chẵn. Hãy chứng minh rằng $R$ phản xạ, đối xứng và bắc cầu.
3. Quan hệ rỗng trên một tập khác rỗng có phản xạ không? Có đối xứng không? Có bắc cầu không?
:::
