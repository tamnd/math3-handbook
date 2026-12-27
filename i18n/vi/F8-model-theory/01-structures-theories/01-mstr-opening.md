---
title: "Công thức nhìn thấy được gì"
source: content/F8-model-theory/01-structures-theories/01-mstr-opening.md
source_hash: "d8ec2eed"
translator: agent
reviewed_by: ""
---

Một công thức nói điều gì đó về các phần tử của một cấu trúc. Nếu ta chuyển các phần tử ấy sang một cấu trúc khác, công thức có thể đổi chân trị. Mục này dùng các thứ tự trên các tập số để chỉ ra khi nào điều đó xảy ra.

## Các chữ

Ta theo F2 với một vài thay đổi. Một *cấu trúc* là $\mathfrak{M}$ hoặc $\mathfrak{N}$, và miền của nó là $M$ hoặc $N$. Miền không bao giờ rỗng. Chữ $\mathcal{L}$ chỉ một ngôn ngữ bậc nhất, có dấu bằng, và $T$ là một tập câu của $\mathcal{L}$. Ta gọi $T$ là một lý thuyết, kể cả khi $T$ không chứa mọi hệ quả của nó. Các chữ $a$, $b$, $c$ chỉ các phần tử hoặc các bộ hữu hạn phần tử, không có dấu gạch trên đầu, còn $x$, $y$, $z$ chỉ các biến hoặc các bộ hữu hạn biến. Với một bộ $a$ trong $M$, ta viết $\mathfrak{M} \models \varphi(a)$ nếu $\varphi(x)$ đúng trong $\mathfrak{M}$ khi $x$ nhận giá trị $a$. F2 viết $\varphi[a]$ cho điều này. Tập mọi bộ $a$ trong $M$ với $\mathfrak{M} \models \varphi(a)$ là $\varphi(\mathfrak{M})$.

Nhắc lại rằng $\mathfrak{M} \equiv \mathfrak{N}$ nghĩa là hai cấu trúc thỏa mãn cùng các câu (@def:lsk-elementary-equivalence). Với một cấu trúc con, $\mathfrak{M} \preccurlyeq \mathfrak{N}$ có nghĩa mạnh hơn: với mỗi công thức $\varphi(x)$ và mỗi bộ $a$ trong $M$,
$$ \mathfrak{M} \models \varphi(a) \iff \mathfrak{N} \models \varphi(a) . $$
Khi đó $\mathfrak{M}$ là một cấu trúc con sơ cấp của $\mathfrak{N}$, và $\mathfrak{N}$ là một mở rộng sơ cấp của $\mathfrak{M}$ (@def:lsk-elementary-substructure). Một phép nhúng sơ cấp là một ánh xạ $f \colon M \to N$ sao cho $\mathfrak{M} \models \varphi(a)$ khi và chỉ khi $\mathfrak{N} \models \varphi(f(a))$, với mọi $\varphi$ và $a$ (@def:lsk-elementary-embedding). Ánh xạ tác động lên một bộ theo từng thành phần.

## Hai thứ tự của các số nguyên

::: example ex:mstr-even-integers (Các số nguyên chẵn trong các số nguyên)
Gọi $2\mathbb{Z}$ là tập các số nguyên chẵn. Ánh xạ $x \mapsto x / 2$ là một đẳng cấu từ $(2\mathbb{Z}, <)$ lên $(\mathbb{Z}, <)$. Một đẳng cấu giữ nguyên chân trị của mỗi công thức (@thm:fol-isomorphism-invariance), nên $(2\mathbb{Z}, <) \equiv (\mathbb{Z}, <)$. Lấy công thức
$$ \nu(x, y) = \bigl( x < y \wedge \neg \exists z \, (x < z \wedge z < y) \bigr) , $$
công thức này nói rằng $y$ là điểm kề sau của $x$. Khi đó
$$ (2\mathbb{Z}, <) \models \nu(0, 2) \qquad \text{và} \qquad (\mathbb{Z}, <) \models \neg \nu(0, 2) , $$
vì $1$ nằm giữa $0$ và $2$ trong $\mathbb{Z}$. Vậy $(2\mathbb{Z}, <)$ là một cấu trúc con của $(\mathbb{Z}, <)$ và đẳng cấu với $(\mathbb{Z}, <)$, nhưng nó không phải là một cấu trúc con sơ cấp.
:::

Ở đây không có mâu thuẫn nào. Đẳng cấu đưa cặp $(0, 2)$ tới cặp $(0, 1)$, và hai cặp này thỏa mãn cùng các công thức. Từ “sơ cấp” thì so sánh cặp $(0, 2)$ trong cấu trúc nhỏ với *chính* cặp $(0, 2)$ ấy trong cấu trúc lớn.

::: pitfall pit:mstr-same-theory (Tương đương sơ cấp chưa đủ để là cấu trúc con sơ cấp)
Từ $\mathfrak{M} \subseteq \mathfrak{N}$ và $\mathfrak{M} \equiv \mathfrak{N}$ không suy ra được $\mathfrak{M} \preccurlyeq \mathfrak{N}$, và có thêm một đẳng cấu giữa $\mathfrak{M}$ và $\mathfrak{N}$ cũng không giúp được gì. Để bác bỏ $\mathfrak{M} \preccurlyeq \mathfrak{N}$, hãy tìm một công thức có tham số trong $M$ và có một lượng từ mà nhân chứng của nó chỉ có ở ngoài $M$.
:::

## Số hữu tỉ và số thực

Lý thuyết $\operatorname{DLO}$ của các thứ tự tuyến tính trù mật không có điểm đầu mút là đầy đủ (@prop:dfn-dlo-complete), và $(\mathbb{Q}, <)$ cùng $(\mathbb{R}, <)$ là các mô hình của nó. Vậy hai cấu trúc này thỏa mãn cùng các câu. Hơn thế nữa, ta có $(\mathbb{Q}, <) \preccurlyeq (\mathbb{R}, <)$, theo @ex:lsk-q-in-r.

Nhưng $\mathbb{Q}$ đếm được còn $\mathbb{R}$ thì không. Trong $\mathbb{R}$, mỗi tập không rỗng có cận trên đều có cận trên nhỏ nhất, còn trong $\mathbb{Q}$ thì điều này sai. Vì hai thứ tự tương đương sơ cấp, không câu nào có thể nói rằng miền đếm được, và không câu nào có thể nói rằng các cận trên nhỏ nhất tồn tại.

Các không gian vectơ cho thấy cùng hiện tượng này. Cho $K$ là một trường, và gọi $\mathcal{L}_K$ là ngôn ngữ có $+$, $0$ và một ký hiệu hàm một ngôi cho mỗi vô hướng $\lambda \in K$, ứng với ánh xạ $v \mapsto \lambda v$. Một không gian vectơ trên $K$ là một cấu trúc của $\mathcal{L}_K$. Với $K = \mathbb{Q}$, mọi không gian vectơ khác $0$ có cùng một lý thuyết, như Mục 1.7 chứng minh. Vậy một câu không nhìn thấy được số chiều.

## Ba câu hỏi

Các ví dụ này dẫn tới các câu hỏi của cuốn sách. Cho $T$ là một lý thuyết đầy đủ, chẳng hạn tập mọi câu đúng trong một cấu trúc $\mathfrak{M}$. Ta viết $\operatorname{Th}(\mathfrak{M})$ cho tập này.

1. Lý thuyết $T$ có bao nhiêu mô hình ở mỗi cỡ, nếu các mô hình đẳng cấu được tính là một? Mục 1.6 và Mục 1.7 bắt đầu với câu hỏi này, và Chương 11 có định lý chính.
2. Một công thức có thể định nghĩa những tập nào trong một mô hình của $T$? Mục 1.8 và Mục 1.9 bắt đầu với câu hỏi này, và các chương từ 4 đến 6 trả lời nó cho các lý thuyết của đại số.
3. Có thể thêm những phần tử nào vào một mô hình mà không làm đổi chân trị? Mục 1.4 chỉ ra cách thêm chúng, và Chương 7 mô tả chúng.

Trong cả ba câu hỏi, cỡ của ngôn ngữ có vai trò quan trọng. Ta viết $\lvert \mathcal{L} \rvert$ cho số công thức của $\mathcal{L}$. Đó là số lớn hơn trong hai số: $\aleph_0$ và số ký hiệu của $\mathcal{L}$ không kể các ký hiệu logic. Vậy nó luôn vô hạn. “Đếm được” nghĩa là hữu hạn hoặc có cỡ $\aleph_0$. Các chữ $\kappa$, $\lambda$, $\mu$ chỉ các bản số vô hạn, trừ những chỗ $\lambda$ là một vô hướng. Tiên đề chọn được dùng trong số học bản số mà không nhắc lại, như trong F3.

::: check chk:mstr-opening
1. Công thức nào cho thấy $(3\mathbb{Z}, <)$ không phải là một cấu trúc con sơ cấp của $(\mathbb{Z}, <)$?
2. Cấu trúc $(\mathbb{Q} \setminus \{0\}, <)$ có phải là một cấu trúc con sơ cấp của $(\mathbb{Q}, <)$ không? Hãy dùng tính chất khử lượng từ của $\operatorname{DLO}$ (@thm:dfn-dlo-qe).
3. Một câu của ngôn ngữ $\{<\}$ có thể đúng trong $(\mathbb{Q}, <)$ và sai trong $(\mathbb{R}, <)$ không?
:::
