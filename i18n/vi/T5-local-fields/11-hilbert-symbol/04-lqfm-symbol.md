---
title: "Ký hiệu Hilbert"
source: content/T5-local-fields/11-hilbert-symbol/04-lqfm-symbol.md
source_hash: "629ba8d2"
translator: agent
reviewed_by: ""
---

Bây giờ ta xét các dạng hạng $3$. Nếu nhân $ax^2 + by^2 + cz^2$ với $-c$ và viết $z$ thay cho $cz$ thì ta được $(-ac)x^2 + (-bc)y^2 - z^2$. Vậy chỉ cần nghiên cứu phương trình $z^2 = ax^2 + by^2$.

::: definition def:lqfm-symbol (Ký hiệu Hilbert)
Cho $K$ là một trường địa phương có đặc số khác $2$, hoặc $K = \mathbb{R}$, hoặc $K = \mathbb{C}$. Với $a, b \in K^\times$, **ký hiệu Hilbert** là
$$ (a, b) = \begin{cases} 1 & \text{nếu } z^2 = ax^2 + by^2 \text{ có một nghiệm } (x, y, z) \neq (0, 0, 0) \text{ trong } K^3 , \\ -1 & \text{nếu không.} \end{cases} $$ {#eq:lqfm-symbol}
Với một chỗ $v$ của $\mathbb{Q}$ và $a, b \in \mathbb{Q}^\times$, ta viết $(a, b)_v$ để chỉ ký hiệu trong $\mathbb{Q}_v$, trong đó $\mathbb{Q}_\infty = \mathbb{R}$.
:::

::: lean def:lqfm-symbol
:::

Vậy $(a, b) = 1$ có nghĩa là dạng $\langle a, b, -1 \rangle$ đẳng hướng. Theo @cor:lqfm-represents, điều này tương đương với việc dạng $\langle a, b \rangle$ biểu diễn $1$. Có ba quy tắc thấy được ngay. Ký hiệu này đối xứng, $(a, b) = (b, a)$. Nó chỉ phụ thuộc vào các lớp của $a$ và $b$ modulo bình phương. Ngoài ra, $(1, b) = 1$ với mọi $b$. Khi hạng bằng $3$, ta có quy tắc
$$ \langle a, b, c \rangle \text{ đẳng hướng khi và chỉ khi } (-ac, -bc) = 1 . $$ {#eq:lqfm-ternary}

Trên $\mathbb{C}$, ký hiệu luôn bằng $1$. Trên $\mathbb{R}$, nó bằng $-1$ nếu $a$ và $b$ đều âm, và bằng $1$ trong các trường hợp khác (@exr:lqfm-real).

## Ký hiệu và các chuẩn

Nếu $a$ không phải là một bình phương thì $z^2 - ax^2$ là chuẩn của $z + x\sqrt a$ từ trường $K(\sqrt a)$.

::: proposition prop:lqfm-norm (Ký hiệu là một điều kiện về chuẩn) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $K$ là một trường có đặc số khác $2$, và cho $a, b \in K^\times$. Phương trình $z^2 = ax^2 + by^2$ có một nghiệm không tầm thường trong $K$ khi và chỉ khi $b$ là chuẩn của một phần tử của $K(\sqrt a)^\times$. Nếu $a$ là một bình phương thì $K(\sqrt a) = K$, chuẩn là ánh xạ đồng nhất, và cả hai phát biểu đều đúng với mỗi $b$.
:::

::: proof
Nếu $a = c^2$ thì $(1, 0, c)$ là một nghiệm, và $b$ là chuẩn của $b$. Bây giờ giả sử $a$ không phải là một bình phương. Nếu $b = N(z + x\sqrt a) = z^2 - ax^2$ thì $(x, 1, z)$ là một nghiệm. Ngược lại, cho $(x, y, z)$ là một nghiệm không tầm thường. Nếu $y = 0$ thì $z^2 = ax^2$. Khi đó $x \neq 0$ kéo theo $a$ là một bình phương, còn $x = 0$ cho $z = 0$. Vậy $y \neq 0$, và $b = (z/y)^2 - a(x/y)^2$ là chuẩn của $\frac zy + \frac xy\sqrt a$.
:::

Các chuẩn từ $K(\sqrt a)^\times$ lập thành một nhóm. Ta viết
$$ N_a = N\bigl( K(\sqrt a)^\times \bigr) = \{ b \in K^\times : z^2 = ax^2 + by^2 \text{ có một nghiệm không tầm thường} \} . $$ {#eq:lqfm-norm-group}
Chuẩn của $\sqrt a$ là $-a$ nếu $a$ không phải là một bình phương, nên $-a \in N_a$ trong mọi trường hợp. Do đó $b \in N_a$ khi và chỉ khi $-ab \in N_a$. Đối với ký hiệu, điều này cho
$$ (a, -a) = 1 , \qquad (a, b) = (a, -ab) , \qquad (a, a) = (a, -1) . $$ {#eq:lqfm-rules}
Quy tắc cuối cùng là quy tắc thứ hai với $b = a$, vì $-a^2$ và $-1$ thuộc cùng một lớp.

Nhóm $N_a$ chứa mọi bình phương $c^2 = N(c)$. Với một trường địa phương $K$, ta biết độ lớn của nhóm này.

::: theorem thm:lqfm-symbol (Ký hiệu Hilbert nhân tính theo từng biến và không suy biến) {lean="none: chứng minh cần chỉ số của các bình phương và các nhóm chuẩn của các mở rộng bậc hai, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương có đặc số khác $2$. Với mọi $a, a', b, b' \in K^\times$, ta có
$$ (a, bb') = (a, b)(a, b') , \qquad (aa', b) = (a, b)(a', b) . $$ {#eq:lqfm-bimultiplicative}
Nếu $a$ không phải là một bình phương thì có một $b \in K^\times$ với $(a, b) = -1$. Trong trường hợp này, $N_a$ là một nhóm con chỉ số $2$ của $K^\times$.
:::

::: proof
Nếu $a$ là một bình phương thì $(a, b) = 1$ với mọi $b$, và quy tắc thứ nhất đúng. Giả sử $a$ không phải là một bình phương. Khi đó $L = K(\sqrt a)$ là một mở rộng bậc $2$. Đây là một mở rộng Galois vì đặc số khác $2$, và $L$ là một trường địa phương. Theo @thm:lrmg-norm-index với bậc nguyên tố $r = 2$, nhóm $N_a$ có chỉ số $2$ trong $K^\times$. Định lý này đúng với mọi đặc số thặng dư, kể cả $2$. Vậy có một $b \notin N_a$, và $(a, b) = -1$.

Ánh xạ $K^\times \to K^\times/N_a \cong \{1, -1\}$ là một đồng cấu. Nó nhận giá trị $1$ khi và chỉ khi phần tử thuộc $N_a$, nên theo @prop:lqfm-norm, đó là ánh xạ $b \mapsto (a, b)$. Đây là quy tắc thứ nhất. Quy tắc thứ hai suy ra từ tính đối xứng.
:::

::: pitfall pit:lqfm-any-field (Không đúng trên mọi trường)
Nếu ta định nghĩa một dấu bằng @eq:lqfm-symbol trên $\mathbb{Q}$ thì dấu đó không có tính nhân. Với $a = -1$, phương trình là $z^2 + x^2 = by^2$. Không số nào trong các số $3$, $7$ và $21$ là tổng của hai bình phương hữu tỉ, nên cả ba số đều có dấu $-1$. Nhưng quy tắc cho tích sẽ cho $(-1)(-1) = 1$ đối với $21 = 3 \cdot 7$. Tập hợp $N_a$ là một nhóm trên mọi trường. Còn việc chỉ số bằng $2$ là điều đặc biệt của các trường địa phương.
:::

Nhóm $K^\times/K^{\times 2}$ là một không gian vectơ trên $\mathbb{F}_2$. Số chiều của nó là $2$ nếu $q$ lẻ, và là $d + 2$ nếu $K$ là một mở rộng của $\mathbb{Q}_2$ có bậc $d$ (@cor:lcdv-square-classes, và @prop:padl-squares cho $\mathbb{Q}_p$). Ta viết các giá trị $1$ và $-1$ thành $0$ và $1$ trong $\mathbb{F}_2$. Khi đó ký hiệu là một dạng song tuyến tính đối xứng trên không gian này, và định lý nói rằng dạng đó không suy biến. Từ đây, đại số tuyến tính cho hai điều mà ta sẽ dùng về sau.

::: corollary cor:lqfm-duality (Ký hiệu cho trước) {lean="none: chứng minh cần tính không suy biến của ký hiệu Hilbert, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương có đặc số khác $2$.

1. Cho $a, a' \in K^\times$ sao cho $a$, $a'$ và $aa'$ đều không phải là bình phương. Khi đó với mọi cặp dấu $s, s' \in \{1, -1\}$, có một $x \in K^\times$ sao cho $(a, x) = s$ và $(a', x) = s'$.
2. Nếu $N_a = N_{a'}$ thì $aa'$ là một bình phương. Vậy hai mở rộng bậc hai khác nhau của $K$ trong $\bar K$ có các nhóm chuẩn khác nhau. Mỗi nhóm con chỉ số $2$ của $K^\times$ đều chứa $K^{\times 2}$, và nó là nhóm chuẩn của đúng một mở rộng bậc hai.
:::

::: proof
1. Ánh xạ $x \mapsto \bigl( (a, x), (a', x) \bigr)$ là một đồng cấu tới $\{1, -1\}^2$. Nếu nó không toàn ánh thì ảnh của nó nằm trong một trong ba nhóm con cấp $2$, hoặc là tầm thường. Trong mỗi trường hợp, một trong các ký hiệu $(a, x)$, $(a', x)$ hoặc tích $(aa', x)$ bằng $1$ với mọi $x$. Khi đó, theo @thm:lqfm-symbol, một trong các phần tử $a$, $a'$ hoặc $aa'$ là một bình phương.

2. Nếu $N_a = N_{a'}$ thì $(a, x) = (a', x)$ với mọi $x$. Vậy $(aa', x) = 1$ với mọi $x$, và $aa'$ là một bình phương. Bây giờ $\sqrt{a'} \in K(\sqrt a)$. Giả sử không gian vectơ $K^\times/K^{\times 2}$ có $N$ phần tử. Nó có $N - 1$ không gian con chỉ số $2$, vì mỗi không gian con như vậy là hạt nhân của đúng một dạng tuyến tính khác không. Cũng có $N - 1$ mở rộng bậc hai, mỗi lớp $a \neq 1$ cho một mở rộng. Chúng có các nhóm chuẩn khác nhau, nên mọi nhóm con đều xuất hiện.
:::

::: example ex:lqfm-norm-groups (Bảy nhóm chuẩn của $\mathbb{Q}_2$)
Các lớp của $\mathbb{Q}_2^\times$ modulo bình phương là $1, 3, 5, 7, 2, 6, 10, 14$. Trong @ex:lrmg-norms-three và @ex:lrmg-norms-two, ta đã tìm được $N_3 = \{1, 5, 6, 14\}$ và $N_2 = \{1, 2, 7, 14\}$. Trường $\mathbb{Q}_2(\sqrt5)$ không phân nhánh, nên theo @prop:lunr-norm-units, các chuẩn của nó là các số có định giá chẵn, $N_5 = \{1, 3, 5, 7\}$. Cả ba nhóm cũng suy ra từ công thức @eq:lqfm-two trong mục sau. Các nhóm còn lại suy ra từ dạng song tuyến tính. Chẳng hạn $(6, b) = (2, b)(3, b)$. Vậy $N_6$ gồm các lớp thuộc cả $N_2$ và $N_3$ hoặc không thuộc nhóm nào trong hai nhóm đó, tức là $\{1, 14, 3, 10\}$.

@fig:lqfm-norms biểu diễn cả bảy nhóm. Đây là mặt phẳng có bảy điểm và bảy đường thẳng: mỗi đường thẳng là một nhóm con cấp $4$ bỏ đi lớp $1$.
:::

::: figure fig:lqfm-norms {fig=t5-lqfm-norms width=0.72}
Các nhóm chuẩn của bảy mở rộng bậc hai của $\mathbb{Q}_2$. Bảy điểm là các lớp của $\mathbb{Q}_2^\times$ modulo bình phương khác $1$. Mỗi đoạn trong sáu đoạn thẳng, cũng như đường tròn, có ba điểm. Cùng với $1$, ba điểm đó lập thành nhóm chuẩn của trường được ghi bên cạnh đường đó.
:::

Trên đường của $\mathbb{Q}_2(\sqrt a)$ luôn có lớp $-a$. Lớp $a$ nằm trên đường đó khi và chỉ khi $(a, a) = (a, -1) = 1$, chẳng hạn với $a = 2$ nhưng không với $a = 3$.

::: check chk:lqfm-symbol
1. Chỉ dùng định nghĩa, chứng tỏ rằng $(a, b) = 1$ nếu $a + b$ là một bình phương khác không. Bằng cách này, tìm $(2, 7)$, $(-3, 7)$ và $(5, -1)$ trên $\mathbb{Q}_2$.
2. Dùng các quy tắc để tìm $(3, 3)$, $(3, 7)$ và $(6, 6)$ trên $\mathbb{Q}_2$ từ $N_3$ và $N_2$.
3. Cho $K$ là một trường địa phương với $q$ lẻ. Trong $K^\times/K^{\times 2}$, có bao nhiêu cặp lớp $(a, b)$ với $(a, b) = 1$? Có bao nhiêu cặp như vậy đối với $\mathbb{Q}_2$?
:::
