---
title: "Nhóm tự đẳng cấu và phân loại các đồ thị siêu thuần nhất"
source: content/F8-model-theory/09-fraisse-limits/08-frai-automorphisms.md
source_hash: "5803d3c5"
translator: agent
reviewed_by: ""
---

Một cấu trúc siêu thuần nhất có nhiều tự đẳng cấu: mỗi đẳng cấu giữa hai cấu trúc con hữu hạn mở rộng được thành một tự đẳng cấu. Mục này xét nhóm tự đẳng cấu của một giới hạn, danh sách tất cả các đồ thị đếm được siêu thuần nhất, và một định lý liên hệ các giới hạn với các hệ động lực.

## Quỹ đạo

Cho $\mathfrak{M}$ là một cấu trúc. Nhóm $\operatorname{Aut}(\mathfrak{M})$ tác động lên các bộ $n$ phần tử của $M$, và một quỹ đạo của tác động này là một tập $\{g(a) : g \in \operatorname{Aut}(\mathfrak{M})\}$ với một bộ $a$. *Kiểu không có lượng từ* của một bộ $a = (a_1, \dots, a_n)$ là tập các công thức không có lượng từ $\varphi(x_1, \dots, x_n)$ thỏa mãn $\mathfrak{M} \models \varphi(a)$.

::: proposition prop:frai-orbits (Các quỹ đạo của một giới hạn)
Cho $\mathfrak{M}$ là một cấu trúc siêu thuần nhất trong một ngôn ngữ chỉ gồm các ký hiệu quan hệ. Hai bộ $n$ phần tử $a$ và $b$ của $M$ nằm trong cùng một quỹ đạo của $\operatorname{Aut}(\mathfrak{M})$ khi và chỉ khi chúng có cùng một kiểu không có lượng từ. Nếu ngôn ngữ hữu hạn, thì với mỗi $n$ có hữu hạn quỹ đạo trên $M^n$.
:::

::: proof
Một tự đẳng cấu bảo toàn mọi công thức, nên các bộ trong cùng một quỹ đạo có cùng một kiểu. Ngược lại, giả sử $a$ và $b$ có cùng một kiểu không có lượng từ. Khi đó $a_i = a_j$ khi và chỉ khi $b_i = b_j$, nên $a_i \mapsto b_i$ là một song ánh được định nghĩa tốt giữa hai tập hữu hạn $\{a_1, \dots, a_n\}$ và $\{b_1, \dots, b_n\}$. Song ánh này bảo toàn mỗi công thức nguyên tử, nên nó là một đẳng cấu giữa các cấu trúc con trên hai tập ấy. Do $\mathfrak{M}$ siêu thuần nhất, song ánh này mở rộng được thành một tự đẳng cấu $g$ với $g(a) = b$.

Một kiểu không có lượng từ được xác định bởi các công thức nguyên tử theo $x_1, \dots, x_n$ mà nó chứa. Trong một ngôn ngữ hữu hạn chỉ gồm các ký hiệu quan hệ, có hữu hạn công thức nguyên tử theo các biến này, nên có hữu hạn kiểu và hữu hạn quỹ đạo.
:::

Với một giới hạn Fraïssé vô hạn $\mathfrak{M}$ trong một ngôn ngữ hữu hạn chỉ gồm các ký hiệu quan hệ, định lý Ryll-Nardzewski (@thm:omty-ryll-nardzewski) bây giờ cho một chứng minh thứ hai rằng lý thuyết của $\mathfrak{M}$ là $\aleph_0$-phạm trù. Với $\mathfrak{R}$, có hai quỹ đạo trên các cặp đỉnh khác nhau: các cạnh và các cặp không kề, mỗi loại lấy theo cả hai thứ tự.

Đối với một số giới hạn, ta có thể viết ra các tự đẳng cấu.

::: proposition prop:frai-extend-automorphism (Các tự đẳng cấu của tập số hữu tỉ)
Cho $a_1 < \cdots < a_k$ và $b_1 < \cdots < b_k$ là các số hữu tỉ với $k \geq 1$. Định nghĩa $g \colon \mathbb{Q} \to \mathbb{Q}$ bởi $g(x) = x + (b_1 - a_1)$ với $x \leq a_1$, bởi $g(x) = x + (b_k - a_k)$ với $x \geq a_k$, và bởi
$$ g(x) = b_i + \frac{b_{i+1} - b_i}{a_{i+1} - a_i} \, (x - a_i) \quad \text{với } a_i \leq x \leq a_{i+1} . $$
Khi đó $g$ là một tự đẳng cấu của $(\mathbb{Q}, <)$ sao cho $g(a_i) = b_i$ với mỗi $i$.
:::

::: proof
Tại mỗi $a_i$, các công thức áp dụng được đều cho giá trị $b_i$, nên $g$ được định nghĩa tốt. Trên mỗi mảnh, $g$ là ánh xạ $x \mapsto \lambda x + \beta$ với $\lambda > 0$ hữu tỉ và $\beta$ hữu tỉ. Một ánh xạ như vậy tăng nghiêm ngặt và chuyển số hữu tỉ thành số hữu tỉ, và ánh xạ ngược $y \mapsto (y - \beta)/\lambda$ của nó có cùng một dạng. Các mảnh của $g$ ánh xạ $(-\infty, a_1]$, $[a_i, a_{i+1}]$ và $[a_k, \infty)$ lần lượt lên $(-\infty, b_1]$, $[b_i, b_{i+1}]$ và $[b_k, \infty)$, tất cả đều lấy giao với $\mathbb{Q}$. Các tập này phủ $\mathbb{Q}$, và chúng chỉ gặp nhau ở các đầu mút. Vậy $g$ là một song ánh tăng nghiêm ngặt của $\mathbb{Q}$.
:::

Đây là một chứng minh thứ hai rằng $(\mathbb{Q}, <)$ siêu thuần nhất, không dùng lập luận tiến lùi. Đối với $\mathfrak{R}$, chứng minh của ta đi qua tính chất mở rộng.

## Các đồ thị siêu thuần nhất

Những đồ thị đếm được nào là siêu thuần nhất? Ta đã biết một số trong đó. Theo @thm:frai-random-graph, đồ thị $\mathfrak{R}$ là một đồ thị như thế. Theo @prop:frai-henson, các đồ thị Henson $\mathfrak{H}_n$ với $n \geq 3$ là các giới hạn, nên chúng siêu thuần nhất. Cho $m K_r$ là hợp rời của $m$ đồ thị đầy đủ, mỗi đồ thị có $r$ đỉnh, trong đó $m$ và $r$ là các số nguyên dương hoặc $\aleph_0$. Một đẳng cấu giữa hai đồ thị con cảm sinh hữu hạn của $m K_r$ bảo toàn quan hệ “thuộc cùng một phần đầy đủ”, và nó mở rộng được thành một tự đẳng cấu. Để thấy điều đó, ta ánh xạ mỗi phần mà miền xác định gặp lên phần chứa các ảnh, bằng một song ánh mở rộng ánh xạ đã cho. Sau đó ta ánh xạ các phần còn lại lên nhau; ở cả hai bên, số phần còn lại bằng nhau. Phần bù của một đồ thị siêu thuần nhất cũng siêu thuần nhất, vì nó có cùng các đẳng cấu giữa các cấu trúc con hữu hạn.

::: theorem thm:frai-lachlan-woodrow (Các đồ thị đếm được siêu thuần nhất)
Mỗi đồ thị vô hạn đếm được siêu thuần nhất đẳng cấu với một trong các đồ thị sau. Đó là đồ thị ngẫu nhiên $\mathfrak{R}$; một đồ thị Henson $\mathfrak{H}_n$ với $n \geq 3$; một đồ thị $m K_r$ với $m$ hoặc $r$ bằng $\aleph_0$; phần bù của một trong các đồ thị này.
:::

Ta không chứng minh định lý này; xem [@lachlanwoodrow1980]. Theo @thm:frai-fraisse, một đồ thị đếm được siêu thuần nhất là giới hạn của tuổi của nó, nên câu hỏi này là câu hỏi về các tuổi. Kết quả chính của Lachlan và Woodrow so sánh hai đồ thị vô hạn đếm được siêu thuần nhất. Chúng đẳng cấu với nhau nếu cùng những đồ thị đầy đủ, cùng những đồ thị không có cạnh, và cùng những đồ thị trong số hai đồ thị nhỏ nữa nhúng được vào cả hai. Các đồ thị hữu hạn siêu thuần nhất là các đồ thị $m K_r$ với $m$ và $r$ hữu hạn, phần bù của chúng, chu trình có $5$ đỉnh, và đồ thị các nước đi của quân xe trên một bàn cờ gồm $3 \times 3$ ô [@hubicka2019]. Trong đồ thị cuối cùng này, hai ô được nối với nhau nếu chúng nằm trên cùng một hàng hoặc trên cùng một cột. Đối với các đồ thị có hướng, danh sách dài hơn: Cherlin đã tìm ra tất cả các đồ thị có hướng đếm được siêu thuần nhất [@cherlin1998], và một bài tập ở cuối chương chỉ ra rằng có $2^{\aleph_0}$ đồ thị như thế.

## Tôpô và tính chất Ramsey

Cho $\mathfrak{M}$ là một cấu trúc đếm được. Trên $\operatorname{Aut}(\mathfrak{M})$ ta dùng tôpô của sự hội tụ từng điểm. Với $g \in \operatorname{Aut}(\mathfrak{M})$ và một tập hữu hạn $F \subseteq M$, tập các tự đẳng cấu trùng với $g$ trên $F$ là một tập mở cơ sở. Với tôpô này, phép hợp thành và phép lấy ánh xạ ngược là liên tục. Một *dòng* (flow) của một nhóm tôpô $G$ là một tác động liên tục của $G$ lên một không gian compact Hausdorff khác rỗng. Nhóm $G$ là *cực kỳ amenable* (extremely amenable) nếu mỗi dòng của nó có một điểm cố định, tức là một điểm mà mỗi phần tử của $G$ đều chuyển thành chính điểm ấy.

Cho $\mathcal{K}$ là một lớp các cấu trúc hữu hạn, đóng đối với phép đẳng cấu. Với $\mathfrak{A}$ và $\mathfrak{C}$ trong $\mathcal{K}$, một *bản sao* của $\mathfrak{A}$ trong $\mathfrak{C}$ là một cấu trúc con của $\mathfrak{C}$ đẳng cấu với $\mathfrak{A}$. Lớp $\mathcal{K}$ có *tính chất Ramsey* nếu với mọi $\mathfrak{A} \subseteq \mathfrak{B}$ trong $\mathcal{K}$ và mỗi $r \geq 2$, có một cấu trúc $\mathfrak{C} \in \mathcal{K}$ với tính chất sau. Với mỗi cách tô các bản sao của $\mathfrak{A}$ trong $\mathfrak{C}$ bằng $r$ màu, có một bản sao của $\mathfrak{B}$ trong $\mathfrak{C}$ mà mọi bản sao của $\mathfrak{A}$ nằm trong nó có cùng một màu.

::: theorem thm:frai-kpt (Kechris, Pestov và Todorcevic)
Cho $\mathcal{L}$ là một ngôn ngữ đếm được chỉ gồm các ký hiệu quan hệ, trong đó có một ký hiệu hai ngôi $<$. Cho $\mathcal{K}$ là một lớp Fraïssé các $\mathcal{L}$-cấu trúc hữu hạn trong đó $<$ là một thứ tự tuyến tính, và giả sử $\mathcal{K}$ có các cấu trúc với cỡ hữu hạn lớn tùy ý. Cho $\mathfrak{M}$ là giới hạn của nó. Khi đó $\operatorname{Aut}(\mathfrak{M})$ là cực kỳ amenable khi và chỉ khi $\mathcal{K}$ có tính chất Ramsey.
:::

Ta không chứng minh định lý này; xem [@kechrispestovtodorcevic2005]. Đối với các thứ tự tuyến tính hữu hạn, một bản sao của một thứ tự có $a$ phần tử trong một thứ tự $\mathfrak{C}$ là một tập con của $C$ có $a$ phần tử, vì trên mỗi tập con như vậy có đúng một thứ tự cảm sinh. Vậy tính chất Ramsey chính là định lý Ramsey hữu hạn cho các tập, và định lý trên chỉ ra rằng $\operatorname{Aut}(\mathbb{Q}, <)$ là cực kỳ amenable. Pestov đã chỉ ra kết quả này về $\mathbb{Q}$ từ trước, như chính bài báo ấy cho biết [@kechrispestovtodorcevic2005].

::: check chk:frai-automorphisms

1. Nhóm $\operatorname{Aut}(\mathbb{Q}, <)$ có bao nhiêu quỹ đạo trên $\mathbb{Q}^2$?
2. Với $k = 2$, $a = (0, 1)$ và $b = (0, 3)$, @prop:frai-extend-automorphism cho tự đẳng cấu nào, và giá trị của nó tại điểm $x = 1/2$ và tại $x = 2$ là gì?
3. Đồ thị $2 K_3$ có sáu đỉnh có siêu thuần nhất không? Đường đi có ba đỉnh có siêu thuần nhất không?

:::
