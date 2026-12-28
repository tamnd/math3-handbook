---
title: "Bài tập"
source: content/F8-model-theory/09-fraisse-limits/exercises.md
source_hash: "2a5d7059"
translator: agent
reviewed_by: ""
---

::: exercise exr:frai-integers {level=1}
Tìm tuổi của $(\mathbb{Z}, <)$. Thứ tự $(\mathbb{Z}, <)$ có phải là giới hạn Fraïssé của tuổi của nó không?
:::

::: exercise exr:frai-neighbors {level=1}
Liệt kê tất cả các điểm kề của đỉnh $5$ trong đồ thị chữ số của @prop:frai-digits.
:::

::: exercise exr:frai-four-vertices {level=1}
Chứng minh rằng các đồ thị siêu thuần nhất có $4$ đỉnh, sai khác một đẳng cấu, là đồ thị không có cạnh, đồ thị đầy đủ, hai cạnh rời nhau, và chu trình $C_4$. Chỉ ra rằng đường đi có $4$ đỉnh không siêu thuần nhất.
:::

::: exercise exr:frai-sets {level=1}
Cho $\mathcal{L}$ là ngôn ngữ rỗng. Chỉ ra rằng các $\mathcal{L}$-cấu trúc hữu hạn tạo thành một lớp Fraïssé, và tìm giới hạn của nó.
:::

::: exercise exr:frai-equivalence {level=2}
Cho $\mathcal{K}$ là lớp các tập hữu hạn với một quan hệ tương đương. Chỉ ra rằng $\mathcal{K}$ là một lớp Fraïssé, và mô tả giới hạn của nó.
:::

::: exercise exr:frai-complement {level=1}
Chứng minh rằng phần bù của $\mathfrak{R}$, với cùng các đỉnh và với các cạnh của $\mathfrak{R}$ trở thành các cặp không kề, đẳng cấu với $\mathfrak{R}$.
:::

::: exercise exr:frai-change {level=2}
Lấy $\mathfrak{R}$, bỏ đi hữu hạn đỉnh, rồi thay đổi hữu hạn cặp đỉnh từ cạnh thành cặp không kề hoặc ngược lại. Chứng minh rằng kết quả đẳng cấu với $\mathfrak{R}$.
:::

::: exercise exr:frai-tournaments {level=2}
Một *giải đấu* (tournament) là một tập với một quan hệ hai ngôi $\to$ sao cho với hai phần tử khác nhau $a, b$ bất kỳ, có đúng một trong hai quan hệ $a \to b$ và $b \to a$ đúng, và $a \not\to a$. Chỉ ra rằng các giải đấu hữu hạn tạo thành một lớp Fraïssé. Vì sao ở đây không dùng được phép hợp nhất tự do?
:::

::: exercise exr:frai-posets {level=2}
Cho $\mathfrak{P}$ là giới hạn của các thứ tự bộ phận hữu hạn trong @ex:frai-partial-orders. Chỉ ra rằng mỗi thứ tự bộ phận đếm được đẳng cấu với một cấu trúc con của $\mathfrak{P}$.
:::

::: exercise exr:frai-degree {level=2}
Chỉ ra rằng các đồ thị hữu hạn trong đó mỗi đỉnh có nhiều nhất $2$ điểm kề không có tính chất hợp nhất. Hãy dùng một đỉnh có hai điểm kề được nối với nhau, hoặc có hai điểm kề không được nối với nhau.
:::

::: exercise exr:frai-not-pseudofinite {level=2}
Chỉ ra rằng $(\mathbb{Q}, <)$ và đại số Boole đếm được không có nguyên tử không phải là giả hữu hạn.
:::

::: exercise exr:frai-diameter {level=2}
Chứng minh rằng tỉ lệ các đồ thị trên $\{1, \dots, n\}$ liên thông và có đường kính nhiều nhất là $2$ dần tới $1$. Đưa ra một chứng minh dùng @lem:frai-count mà không dùng logic, và một chứng minh thứ hai dùng @thm:frai-zero-one.
:::

::: exercise exr:frai-names {level=2}
Thêm hai ký hiệu hằng $a$ và $b$ vào ngôn ngữ của đồ thị, và đếm các đồ thị trên $\{1, \dots, n\}$ trong đó $a$ và $b$ lần lượt là tên của $1$ và $2$. Chỉ ra rằng tỉ lệ các cấu trúc như vậy trong đó $E(a, b)$ đúng không dần tới $0$ và cũng không dần tới $1$. Bước nào trong chứng minh của @thm:frai-zero-one không còn dùng được?
:::

::: exercise exr:frai-aut-rationals {level=3}
Đặt $G = \operatorname{Aut}(\mathbb{Q}, <)$. Cho $L$ là tập các $g \in G$ sao cho $g(x) = x$ với mọi $x$ nhỏ hơn một số hữu tỉ nào đó, cho $R$ là tập các $g \in G$ sao cho $g(x) = x$ với mọi $x$ lớn hơn một số hữu tỉ nào đó, và đặt $B = L \cap R$.

1. Chỉ ra rằng $B$, $L$ và $R$ là các nhóm con chuẩn tắc của $G$, khác nhau, khác $\{1\}$ và khác $G$.
2. Chỉ ra rằng mỗi $g \in G$ là một tích $g = l r$ với $l \in L$ và $r \in R$. Hãy dùng @prop:frai-extend-automorphism.

:::

::: exercise exr:frai-metric {level=2}
Cho $\mathcal{L}$ có một ký hiệu quan hệ hai ngôi $D_q$ cho mỗi số hữu tỉ $q > 0$. Một không gian mêtric hữu hạn có các khoảng cách hữu tỉ là một $\mathcal{L}$-cấu trúc trong đó $D_q(x, y)$ có nghĩa là $d(x, y) = q$. Chỉ ra rằng các cấu trúc này tạo thành một lớp Fraïssé. Để hợp nhất $\mathfrak{B}_1$ và $\mathfrak{B}_2$ trên $\mathfrak{A}$, hãy thử $d(b_1, b_2) = \min_{a \in A} \big( d(b_1, a) + d(a, b_2) \big)$. Nếu $A$ rỗng, hãy cho mọi cặp mới cùng một khoảng cách dương, không nhỏ hơn đường kính của $\mathfrak{B}_1$ và của $\mathfrak{B}_2$. Ngôn ngữ này vô hạn, nên Mục 9.5 không áp dụng được cho lớp này.
:::

::: exercise exr:frai-hrushovski {level=4}
Cho $G$ là một đồ thị hữu hạn. Chứng minh rằng $G$ là một đồ thị con cảm sinh của một đồ thị hữu hạn $H$ trong đó mỗi đẳng cấu giữa hai đồ thị con cảm sinh của $G$ mở rộng được thành một tự đẳng cấu của $H$. Hãy làm theo các bước sau.

1. Cho $k$ là số lớn hơn $1$ đơn vị so với số điểm kề lớn nhất của một đỉnh. Cho $\Omega$ gồm các cạnh của $G$ và, với mỗi đỉnh $v$, một tập $F_v$ gồm $k - \deg(v)$ điểm mới. Cho $c(v)$ là tập các cạnh tại $v$ cùng với $F_v$.
2. Cho $H$ là đồ thị có các đỉnh là các tập con có $k$ phần tử của $\Omega$, trong đó hai đỉnh được nối với nhau nếu chúng có giao khác rỗng. Chỉ ra rằng $c$ nhúng $G$ vào $H$ thành một đồ thị con cảm sinh.
3. Mở rộng một đẳng cấu $p$ giữa hai đồ thị con cảm sinh của $G$ thành một hoán vị $\pi$ của $\Omega$ thỏa mãn $\pi(c(v)) = c(p(v))$ với mỗi $v$ thuộc miền xác định của $p$, rồi hoàn thành chứng minh.

:::

::: exercise exr:frai-directed {level=3}
Một *đồ thị định hướng* (oriented graph) có một quan hệ $\to$ sao cho $a \not\to a$ và không bao giờ có đồng thời $a \to b$ và $b \to a$. Với $n \geq 8$, cho $F_n$ là giải đấu trên $\{0, \dots, n - 1\}$ có $i \to j$ với $i < j$, ngoại trừ $i + 1 \to i$ với mỗi $i < n - 1$, và $n - 1 \to 0$.

1. Đếm các tam giác vòng (cyclic triangle) tại mỗi đỉnh của $F_n$, và chứng minh rằng $F_n$ không nhúng được vào $F_m$ với $8 \leq n < m$.
2. Với $S \subseteq \{8, 9, \dots\}$, cho $\mathcal{K}_S$ là lớp các đồ thị định hướng hữu hạn mà không $F_n$ nào với $n \in S$ nhúng được vào. Chứng minh rằng $\mathcal{K}_S$ là một lớp Fraïssé.
3. Suy ra rằng có $2^{\aleph_0}$ đồ thị định hướng đếm được siêu thuần nhất, sai khác một đẳng cấu.

:::

::: exercise exr:frai-paley-three {level=2 compute=true}
Hãy dùng gói `randomgraph`. Tìm đồ thị Paley nhỏ nhất có tính chất mở rộng cho $3$, và liệt kê các đồ thị Paley $P_q$ với $q < 50$ có tính chất ấy. Với đồ thị nhỏ nhất, hãy kiểm tra cận của @lem:frai-count: có đúng là $f(q, 3) < 1$ không?
:::

## Cùng trao đổi

- Một người bạn nói: “Đồ thị ngẫu nhiên là ngẫu nhiên, nên hai người dựng nó sẽ được hai đồ thị khác nhau.” Trong câu này, điều gì đúng và điều gì sai?
- *Giảng lại.* Vẽ bốn đỉnh, chia chúng thành $U$ và $V$, và giải thích cho một người bạn vì sao một đồ thị lớn tạo bằng đồng xu gần như chắc chắn có một nhân chứng.
- Dự án: Thay đổi chương trình của Mục 9.9 để nó kiểm tra các đồ thị có các cạnh ngẫu nhiên. Trong thực tế, chương trình cần bao nhiêu đỉnh để có tính chất mở rộng cho $3$?
