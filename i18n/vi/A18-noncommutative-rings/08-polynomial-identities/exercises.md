---
title: "Bài tập"
source: content/A18-noncommutative-rings/08-polynomial-identities/exercises.md
source_hash: "e4d58a86"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $k$ là một trường và $C$ là một vành giao hoán.

::: exercise exr:plyi-commutator-square {level=1}
Cho $a, b, c, e \in M_2(C)$, và đặt $u = ab - ba$ và $v = ce - ec$. Chỉ ra rằng $uv + vu$ là một ma trận vô hướng. Gợi ý: $u$, $v$ và $u + v$ có vết $0$; dùng @chk:plyi-opening, phần 3, và khai triển $(u + v)^2$.
:::

::: exercise exr:plyi-s2 {level=1}
Cho $A$ là một $k$-đại số.

1. Chỉ ra rằng $A$ thỏa $s_2$ khi và chỉ khi $A$ giao hoán.
2. Cho $A \neq 0$ có đơn vị, và cho $A$ thỏa $x_1 x_2 + \alpha x_2 x_1$ với một $\alpha \in k$ nào đó. Chỉ ra rằng $\alpha = -1$, do đó $A$ giao hoán.
:::

::: exercise exr:plyi-triangular {level=1}
Cho $T_2(C)$ là vành các ma trận tam giác trên cỡ $2 \times 2$ trên $C$. Chỉ ra rằng $T_2(C)$ thỏa đa thức $(x_1 x_2 - x_2 x_1)(x_3 x_4 - x_4 x_3)$. Khi $C \neq 0$, $M_2(C)$ có thỏa đa thức này không?
:::

::: exercise exr:plyi-standard-next {level=1}
Cho $m \geq 1$.

1. Chỉ ra rằng
$$ s_{m+1} = \sum_{i=1}^{m+1} (-1)^{i-1} \, x_i \, s_m(x_1, \dots, \widehat{x_i}, \dots, x_{m+1}) , $$
trong đó dấu mũ có nghĩa là $x_i$ bị bỏ đi.
2. Suy ra rằng mọi $k$-đại số, có hoặc không có đơn vị, thỏa $s_m$ thì cũng thỏa $s_{m+1}$.
:::

::: exercise exr:plyi-cube {level=2}
Cho $k$ có đặc số $0$ hoặc một số nguyên tố $p \geq 5$, và cho $A$ là một $k$-đại số, có hoặc không có đơn vị. Đặt
$$ g = \sum_{\sigma \in S_3} x_{\sigma(1)} x_{\sigma(2)} x_{\sigma(3)} . $$
Chỉ ra rằng $A$ thỏa $x_1^3$ khi và chỉ khi $A$ thỏa $g$. Gợi ý: cho một chiều, khai triển $(a + b + c)^3 - (a + b)^3 - (a + c)^3 - (b + c)^3 + a^3 + b^3 + c^3$. Bạn dùng đặc số ở đâu?
:::

::: exercise exr:plyi-square-zero {level=2}
Cho $k$ có đặc số khác $2$, và cho $N$ là một $k$-đại số không có đơn vị sao cho $a^2 = 0$ với mọi $a \in N$. Chỉ ra rằng $abc = 0$ với mọi $a, b, c \in N$. Gợi ý: theo @ex:plyi-linearize-square, $ab = -ba$. Chỉ ra rằng $abc = bca$ và $abc = -bca$. Vì sao $N$ phải không có đơn vị?
:::

::: exercise exr:plyi-same-multilinear {level=2}
Cho $K$ là một trường chứa $k$, và $n \geq 1$.

1. Cho $f \in k\langle x_1, \dots, x_m \rangle$ đa tuyến tính. Chỉ ra rằng $f$ là một đồng nhất thức của $M_n(k)$ khi và chỉ khi $f$ là một đồng nhất thức của $M_n(K)$.
2. Cho $k = \mathbb{F}_2$ và $K = \mathbb{F}_4$. Tìm một đa thức là một đồng nhất thức của $M_1(k) = k$ nhưng không là đồng nhất thức của $M_1(K) = K$.
:::

::: exercise exr:plyi-weyl-char-p {level=2}
Cho $k$ có đặc số $p > 0$, và cho $A_1 = A_1(k)$ là đại số Weyl với $\partial x - x \partial = 1$.

1. Dùng @lem:weya-brackets để chỉ ra rằng $\partial x^p = x^p \partial$ và $x \partial^p = \partial^p x$. Cho $R$ là đại số con sinh bởi $x$ và $\partial^p$. Chỉ ra rằng $R$ giao hoán.
2. Chỉ ra rằng $\partial^j x^a = x^a \partial^j + (\text{một tổ hợp của các } x^{a'} \partial^{j'} \text{ với } j' < j)$. Dùng @prop:weya-basis để suy ra rằng các phần tử $\partial^j x^a \partial^{pb}$ với $0 \leq j \leq p - 1$ và $a, b \geq 0$ tạo thành một cơ sở của $A_1$. Vậy $A_1$ là một $R$-môđun phải tự do với cơ sở $1, \partial, \dots, \partial^{p-1}$.
3. Với $u \in A_1$, ánh xạ $L_u : v \mapsto uv$ là $R$-tuyến tính đối với tác động phải của $R$. Chỉ ra rằng $u \mapsto L_u$ là một đồng cấu vành đơn ánh từ $A_1$ vào một vành đẳng cấu với $M_p(R)$.
4. Suy ra rằng $A_1$ thỏa $s_{2p}$.
:::

::: exercise exr:plyi-finite-module {level=2}
Cho $A$ là một $k$-đại số có đơn vị và $Z$ là một vành con của tâm của $A$. Giả sử $A$, xem như một $Z$-môđun, được sinh bởi $n$ phần tử. Chỉ ra rằng $A$ thỏa $s_{n+1}$. Gợi ý: đi theo chứng minh của phần 2 của @prop:plyi-standard.
:::

::: exercise exr:plyi-exterior-infinite {level=2}
Cho $V$ là một $k$-không gian với một cơ sở vô hạn $e_1, e_2, \dots$, và cho $E = \Lambda(V)$.

1. Chỉ ra rằng $s_m(e_1, \dots, e_m) = m! \, e_1 e_2 \cdots e_m$. Suy ra rằng $E$ không thỏa đa thức chuẩn nào khi $k$ có đặc số $0$.
2. Cho $k = \mathbb{F}_p$. Chỉ ra rằng $s_p(e_1, \dots, e_p) = 0$. Khi $p = 2$, $E$ có thỏa $s_2$ không?
:::

::: exercise exr:plyi-group-algebra {level=2}
Cho $G$ là một nhóm có một nhóm con abel $H$ với chỉ số hữu hạn $n$, và cho $k[G]$ là đại số nhóm của $G$ trên $k$. Chọn $g_1, \dots, g_n \in G$ sao cho $G = g_1 H \cup \dots \cup g_n H$, một hợp rời nhau.

1. Chỉ ra rằng $k[G]$ là một $k[H]$-môđun phải tự do với cơ sở $g_1, \dots, g_n$.
2. Như trong @exr:plyi-weyl-char-p, chỉ ra rằng $k[G]$ đẳng cấu với một vành con của $M_n(k[H])$, và suy ra rằng $k[G]$ thỏa $s_{2n}$.
:::

::: exercise exr:plyi-domain-ore {level=2}
Cho $R$ là một $k$-đại số, đồng thời là một miền, và thỏa một đồng nhất thức đa thức. Chỉ ra rằng $R$ là một miền Ore trái và phải. Gợi ý: dùng @thm:oreq-jategaonkar và @prop:plyi-no-identity, phần 1.
:::

::: exercise exr:plyi-compute {level=2 compute=true}
Dùng `MultilinearIdentities` của `examples/A18/identities`, hoặc một chương trình của riêng bạn với số học hữu tỉ chính xác. Một đa thức đa tuyến tính bậc $m$ được cho bởi $m!$ hệ số $\alpha_\sigma$ của nó.

1. Giải thích vì sao $f$ là một đồng nhất thức của $M_2(\mathbb{Q})$ khi và chỉ khi $f$ có giá trị $0$ trên tất cả $4^m$ danh sách các ma trận đơn vị cơ sở. Viết các điều kiện này thành những phương trình tuyến tính theo các $\alpha_\sigma$.
2. Giải các phương trình với $m = 1, 2, 3, 4$. Chỉ ra rằng khi $m \leq 3$, ngoài $0$ không có nghiệm nào khác, và khi $m = 4$, các nghiệm tạo thành một không gian chiều $1$, sinh bởi các hệ số của $s_4$.
:::

::: exercise exr:plyi-standard-exact {level=2}
Cho $C \neq 0$ và $n \geq 1$. Chỉ ra rằng $M_n(C)$ thỏa $s_m$ khi và chỉ khi $m \geq 2n$.
:::

::: exercise exr:plyi-trails {level=3}
Cho $n \geq 1$. Một mũi tên là một cặp $(i, j)$ với $1 \leq i, j \leq n$; nó đi từ $i$ đến $j$, và được phép có $i = j$. Cho $\Gamma$ là một danh sách $2n$ mũi tên khác nhau $\gamma_1, \dots, \gamma_{2n}$. Một lối đi từ $u$ đến $v$ qua $\Gamma$ là một thứ tự $\gamma_{\sigma(1)}, \dots, \gamma_{\sigma(2n)}$ của tất cả các mũi tên, với $\sigma \in S_{2n}$. Trong thứ tự đó, $\gamma_{\sigma(1)}$ bắt đầu tại $u$, $\gamma_{\sigma(2n)}$ kết thúc tại $v$, và mỗi mũi tên kết thúc tại nơi mũi tên kế tiếp bắt đầu. Dấu của lối đi là $\operatorname{sgn}(\sigma)$. Cho $T_{uv}(\Gamma)$ là tổng các dấu của những lối đi từ $u$ đến $v$.

1. Cho $a_t = E_{ij}$ với $\gamma_t = (i, j)$. Chỉ ra rằng $s_{2n}(a_1, \dots, a_{2n}) = \sum_{u, v} T_{uv}(\Gamma) \, E_{uv}$ trong $M_n(\mathbb{Z})$.
2. Chỉ ra rằng hai điều sau tương đương: (a) $T_{uv}(\Gamma) = 0$ với mọi danh sách $\Gamma$ gồm $2n$ mũi tên khác nhau và với mọi $u, v$; (b) $M_n(C)$ thỏa $s_{2n}$ với mọi vành giao hoán $C$.
3. Cho $n = 3$ và cho $\Gamma$ là danh sách $(1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 1)$. Liệt kê mọi lối đi từ $1$ đến $1$ cùng với dấu của chúng, và kiểm tra rằng $T_{11}(\Gamma) = 0$.

Một chứng minh của (a) bằng lý thuyết đồ thị, không dùng ma trận, là của Swan [@procesi2014].
:::

::: exercise exr:plyi-lean {level=2 lean=true}
Trong Lean 4 với Mathlib, hãy điền vào chứng minh. Nó nói rằng một vành thỏa $s_2$ khi và chỉ khi vành đó giao hoán.

```lean
example {R : Type*} [Ring R] :
    (∀ a b : R, a * b - b * a = 0) ↔ ∀ a b : R, a * b = b * a := by
  sorry
```
:::

## Cùng trao đổi

- @thm:plyi-amitsur-levitzki đúng trên mọi vành giao hoán, nhưng chứng minh chia cho $2$ và cho $n$. Làm thế nào một chứng minh có phép chia lại cho một kết quả trong đặc số $2$?
- @thm:plyi-kaplansky biến một phương trình mà mọi phần tử đều thỏa thành một cận cho chiều của một không gian. Bước nào của chứng minh dùng đồng nhất thức, và cầu thang của @sec:plyi-lower-bound đóng góp gì?
- Chứng minh của @thm:plyi-shirshov dùng các từ vô hạn để chỉ ra rằng một tập các từ hữu hạn là hữu hạn. Bạn có thể biến lập luận này thành một cận cho độ dài của các từ cần dùng không?
- *Dạy lại cho người khác.* Giải thích cho một người bạn vì sao $E_{11}, E_{12}, E_{22}$ cho thấy $M_2(k)$ không thỏa đồng nhất thức nào bậc $3$, bằng hình các mũi tên của @sec:plyi-lower-bound.
- Dự án: mở rộng `examples/A18/identities` để tính các đồng nhất thức đa tuyến tính bậc $5$ của các ma trận tam giác trên $T_2(\mathbb{Q})$, và so sánh chúng với đồng nhất thức của @exr:plyi-triangular.
