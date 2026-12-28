---
title: "Bài tập"
source: content/F8-model-theory/10-morley-rank/exercises.md
source_hash: "4cfcdc70"
translator: agent
reviewed_by: ""
---

::: exercise exr:morr-first-ranks {level=1}
Cho $M$ là một tập vô hạn trong ngôn ngữ rỗng. Tìm hạng và bậc của một tập con có $5$ điểm, của $M$ bỏ đi $5$ điểm, và của tập rỗng.
:::

::: exercise exr:morr-square {level=1}
Cho $M$ là một tập vô hạn trong ngôn ngữ rỗng. Chỉ ra rằng $\operatorname{MR}(M^2) = 2$, và tìm một tập con định nghĩa được của $M^2$ có hạng $1$ và bậc $3$.
:::

::: exercise exr:morr-cross {level=1}
Tìm hạng và bậc của $X = \{(x, y) \in \mathbb{C}^2 : xy = 0\}$ và của $\mathbb{C}^2 \setminus X$.
:::

::: exercise exr:morr-three-vectors {level=1}
Trong $\mathbb{R}^3$ với bao tuyến tính, cho $u = (1, 2, 0)$, $v = (0, 1, 1)$ và $w = (1, 0, -2)$. Tìm số chiều của $\{u, v, w\}$ và tất cả các cơ sở của tập này. Sau đó tìm số chiều của $\{u, w\}$ trên $\{v\}$, và kiểm tra rằng số chiều có tính chất cộng tính.
:::

::: exercise exr:morr-orders {level=2}
Cho $\mathfrak{M}$ là một cấu trúc và $\varphi(x, y)$ là một công thức định nghĩa một thứ tự tuyến tính nghiêm ngặt trên một tập con định nghĩa được vô hạn của $M$. Chỉ ra rằng $\operatorname{Th}(\mathfrak{M})$ không ω-ổn định. Vậy một thứ tự trù mật không ω-ổn định, và một trường sắp thứ tự vô hạn cũng không.
:::

::: exercise exr:morr-integers {level=2}
Xét $(\mathbb{Z}, +)$.

1. Dùng các lớp kề của các nhóm con $2^n \mathbb{Z}$ để tìm một cây nhị phân các công thức với tham số $1$, và $2^{\aleph_0}$ kiểu trong $S_1(\{1\})$.
2. Dùng bậc mà không dùng các kiểu, chỉ ra rằng $\operatorname{MR}(\mathbb{Z}) = \infty$. Gợi ý: so sánh $\mathbb{Z}$ và $2\mathbb{Z}$.
:::

::: exercise exr:morr-predicates {level=2}
Cho $\mathfrak{M}$ là một cấu trúc có ngôn ngữ gồm các quan hệ một ngôi $P_0, P_1, P_2, \dots$, sao cho với mọi tập hữu hạn rời nhau $I, J \subseteq \mathbb{N}$, có một phần tử thuộc mỗi $P_i$ với $i \in I$ và không thuộc $P_j$ nào với $j \in J$. Chỉ ra rằng $\operatorname{MR}(M) = \infty$ và $S_1(\emptyset)$ có $2^{\aleph_0}$ phần tử.
:::

::: exercise exr:morr-rank-omega {level=2}
Cho $M$ là tập các dãy $x = (x_0, x_1, \dots)$ trong $\mathbb{N}$ có hữu hạn thành phần khác không. Với $i \geq 0$, ta viết $x \, E_i \, y$ nếu $x_j = y_j$ với mọi $j \geq i$. Vậy $E_0$ là quan hệ bằng nhau.

1. Chỉ ra rằng mỗi lớp của $E_{i+1}$ là hợp của vô hạn lớp của $E_i$. Kết luận rằng $\operatorname{MR}(M) \geq \omega$.
2. Chỉ ra rằng $\operatorname{MR}(M) = \omega$ và $\operatorname{MD}(M) = 1$. Gợi ý: một công thức chỉ dùng hữu hạn quan hệ và tham số. Cho $k$ lớn hơn mọi chỉ số trong công thức. Công thức có thể nói gì về các phần tử không có quan hệ $E_k$ với tham số nào?
:::

::: exercise exr:morr-product {level=2}
Cho $T$ là một lý thuyết cực tiểu mạnh, và cho $X \subseteq M^m$ và $Y \subseteq M^n$ là hai tập định nghĩa được khác rỗng trong một mô hình. Chỉ ra rằng $\operatorname{MR}(X \times Y) = \operatorname{MR}(X) + \operatorname{MR}(Y)$.
:::

::: exercise exr:morr-separably-closed {level=2}
Một trường là *đóng tách được* nếu nó không có mở rộng tách được hữu hạn thực sự. Cho $K$ là một trường đóng tách được nhưng không đóng đại số. Không dùng @thm:morr-macintyre, hãy chỉ ra rằng $K$ không ω-ổn định. Gợi ý: xét các trường $K \supseteq K^p \supseteq K^{p^2} \supseteq \cdots$.
:::

::: exercise exr:morr-additive-group {level=2}
Chỉ ra rằng $0$ và $\mathbb{C}$ là các nhóm con định nghĩa được duy nhất của $(\mathbb{C}, +)$ trong trường $\mathbb{C}$. Kết luận rằng một tự đồng cấu định nghĩa được của $(\mathbb{C}, +)$ bằng $0$ hoặc là song ánh.
:::

::: exercise exr:morr-divisible {level=2}
Cho $T$ là lý thuyết của các nhóm abel khác không, chia được và không xoắn trong ngôn ngữ có $+$ và $0$. Chỉ ra rằng $T$ là đầy đủ và cực tiểu mạnh. Mô tả $\operatorname{acl}(A)$, và đếm các mô hình đếm được.
:::

::: exercise exr:morr-domain {level=2}
Cho $R$ là một vành giao hoán vô hạn có $1$, không có ước của không và là ω-ổn định. Chỉ ra rằng $R$ là một trường. Khi đó vì sao $R$ đóng đại số?
:::

::: exercise exr:morr-centralizers {level=2}
Cho $G$ là một nhóm định nghĩa được trong một mô hình của một lý thuyết ω-ổn định. Với $S \subseteq G$, cho $C(S)$ là nhóm các phần tử giao hoán với mỗi phần tử của $S$.

1. Chỉ ra rằng $C(S) = C(S_0)$ với một tập hữu hạn $S_0 \subseteq S$. Vậy $C(S)$ định nghĩa được.
2. Cho $S$ là một nhóm con abel. Chỉ ra rằng $C(C(S))$ là một nhóm con abel định nghĩa được chứa $S$.
:::

::: exercise exr:morr-reineke {level=3 source=reineke1975}
Cho $G$ là một nhóm liên thông có hạng $1$ định nghĩa được trong một mô hình của một lý thuyết ω-ổn định. Chỉ ra rằng $G$ là abel. Gợi ý: giả sử $G$ không abel, và chỉ ra theo thứ tự sau:

1. Tâm $Z$ và nhóm $C(a)$ với mỗi $a \in G \setminus Z$ đều hữu hạn.
2. Mọi phần tử của $G \setminus Z$ liên hợp với nhau.
3. Không có $a \in G \setminus Z$ nào có $a^2 \in Z$.
4. Có một $b$ với $b^{-1} a b = a^{-1}$, và điều này mâu thuẫn với $\lvert C(b) \rvert = \lvert C(b^2) \rvert$.
:::

::: exercise exr:morr-fiber-rank {level=3}
Cho $T$ là một lý thuyết cực tiểu mạnh, và cho $f \colon X \to Y$ là một ánh xạ định nghĩa được lên toàn bộ $Y$ trong một mô hình của $T$ sao cho mỗi thớ có hạng $k$. Chỉ ra rằng $\operatorname{MR}(X) = \operatorname{MR}(Y) + k$. Dùng điều này để tìm hạng của $\operatorname{SL}_2(\mathbb{C}) = \{(a, b, c, d) : ad - bc = 1\}$.
:::

::: exercise exr:morr-abelian-subgroup {level=4}
Cho $G$ là một nhóm vô hạn định nghĩa được trong một mô hình của một lý thuyết ω-ổn định. Chỉ ra theo các bước sau rằng $G$ có một nhóm con abel định nghĩa được vô hạn.

1. Trong các nhóm con định nghĩa được vô hạn, chọn $H$ có hạng nhỏ nhất, và có bậc nhỏ nhất với hạng ấy. Chỉ ra rằng mỗi nhóm con định nghĩa được thực sự của $H$ là hữu hạn, và $H$ là liên thông.
2. Giả sử $H$ không abel, với tâm $Z$. Chỉ ra rằng với $a \in H \setminus Z$, tập các phần tử liên hợp với $a$ trong $H$ có cùng hạng với $H$.
3. Dùng bậc của $H$ để chỉ ra rằng $H \setminus Z$ là một lớp liên hợp.
4. Kết thúc như trong @exr:morr-reineke.
:::

::: exercise exr:morr-lean {level=2 lean=true}
Viết một structure `Pregeometry X` trong Lean với một trường dữ liệu cho mỗi tính chất trong bốn tính chất của @def:morr-pregeometry. Sau đó chứng minh rằng bao tuyến tính của một tập các vectơ trên một trường là một tiền hình học. *Gợi ý.* Mathlib có tính chất trao đổi dưới tên `mem_span_insert_exchange`.
:::

## Cùng trao đổi

- Một người bạn của bạn nói: “Hạng đếm các tọa độ, nên mỗi tập định nghĩa được đều có hạng hữu hạn.” Những tập nào của chương này trả lời câu nói ấy?
- *Giảng lại.* Dùng các hàng đồng xu, hãy giải thích vì sao một tập gồm vô hạn lớp vô hạn có hạng $2$ chứ không phải $1$.
- So sánh chứng minh của @thm:morr-bases với chứng minh cho các không gian vectơ mà bạn biết. Tính chất nào của một trường không được dùng đến?
