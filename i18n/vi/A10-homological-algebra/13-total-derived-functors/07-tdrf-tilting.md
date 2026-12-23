---
title: "Môđun nghiêng và tương đương dẫn xuất"
source: content/A10-homological-algebra/13-total-derived-functors/07-tdrf-tilting.md
source_hash: "4870c568"
translator: agent
reviewed_by: ""
---

## Môđun nghiêng

Hai vành có các phạm trù môđun tương đương đúng khi một vành có một vật sinh xạ ảnh hữu hạn sinh với vành kia là vành tự đồng cấu của nó (@thm:mrt-morita). Với các phạm trù dẫn xuất, ta có thể thay vật sinh này bằng một thứ yếu hơn. Viết $\operatorname{add} T$ cho các hạng tử trực tiếp của các tổng trực tiếp hữu hạn các bản sao của $T$.

::: definition def:tdrf-tilting (Môđun nghiêng) {lean="none: Mathlib không có các môđun nghiêng và các phức nghiêng"}
Một $R$-môđun trái $T$ là một **môđun nghiêng** nếu

1. $T$ có một giải thức hữu hạn gồm các môđun xạ ảnh hữu hạn sinh;
2. $\operatorname{Ext}^i_R(T, T) = 0$ với mọi $i > 0$;
3. có một dãy khớp $0 \to R \to T^0 \to \dots \to T^r \to 0$ với mọi $T^i$ trong $\operatorname{add} T$.
:::

Cho $S = \operatorname{End}_R(T)^{\mathrm{op}}$. Khi đó $T$ là một $(R, S)$-song môđun với $x \cdot s = s(x)$. Theo @thm:tdrf-adjunction, hàm tử
$$ \Psi = T \otimes^{\mathbf{L}}_S -\colon \mathsf{D}(S) \to \mathsf{D}(R) \quad \text{là liên hợp trái của} \quad \Phi = \mathbf{R}\operatorname{Hom}_R(T, -) . $$ {#eq:tdrf-tilting-pair}

::: theorem thm:tdrf-tilting (Các môđun nghiêng cho các tương đương) {lean="none: phát biểu dùng các môđun nghiêng và các phức nghiêng, mà Mathlib không có"}
Cho $T$ là một môđun nghiêng trên $R$, và cho $S = \operatorname{End}_R(T)^{\mathrm{op}}$. Khi đó $\Phi\colon \mathsf{D}(R) \to \mathsf{D}(S)$ và $\Psi$ là hai tương đương nghịch đảo của nhau giữa các phạm trù tam giác. $\Phi$ gửi $T$ đến $S$.
:::

::: proof
Cho $u\colon P \to T$ là một giải thức như trong điều kiện 1, nên $P$ là một phức bị chặn.

*Đơn vị.* Phức $\operatorname{Hom}^\bullet_R(P, T)$ có đối đồng điều $\operatorname{Ext}^i_R(T, T)$. Theo điều kiện 2, ánh xạ $S \to \operatorname{Hom}^\bullet_R(P, T)$, $s \mapsto s \circ u$, là một tựa đẳng cấu của các phức $S$-môđun phải. Cho $E$ là một phức $S$-môđun trái K-xạ ảnh. Theo @lem:tdrf-flat, áp dụng cho nón,
$$ E \to \operatorname{Hom}^\bullet_R(P, T) \otimes_S E $$
là một tựa đẳng cấu. Ở đây $P$ bị chặn, và các số hạng của nó là hữu hạn sinh và xạ ảnh. Như trong @thm:tdrf-perfect-dual, ánh xạ
$$ \operatorname{Hom}^\bullet_R(P, T) \otimes_S E \to \operatorname{Hom}^\bullet_R(P, T \otimes_S E), \qquad (f \otimes y)(p) = (-1)^{|y||p|}f(p) \otimes y , $$
là một đẳng cấu. Hợp thành gửi $y$ đến ánh xạ $p \mapsto u(p) \otimes y$, vì $u(p) = 0$ với $|p| \neq 0$. Đây là đơn vị $E \to \Phi\Psi(E)$. Vậy đơn vị là một đẳng cấu với mọi vật của $\mathsf{D}(S)$.

*Đối đơn vị.* Với $X$ trong $\mathsf{D}(R)$, bổ sung đối đơn vị thành một tam giác phân biệt $\Psi\Phi(X) \to X \to Y \to \Psi\Phi(X)[1]$. Hợp thành của đơn vị của $\Phi(X)$ với $\Phi$ của đối đơn vị là đồng nhất. Vậy $\Phi$ của đối đơn vị là một đẳng cấu, và $\Phi(Y) = 0$. Tức là $\operatorname{Hom}_{\mathsf{D}(R)}(T, Y[n]) = 0$ với mọi $n$. Điều tương tự đúng với mỗi môđun trong $\operatorname{add} T$. Cắt dãy trong điều kiện 3 thành các dãy khớp ngắn, và dùng các tam giác của chúng từ phải sang trái. Vậy $H^n(Y) = \operatorname{Hom}_{\mathsf{D}(R)}(R, Y[n]) = 0$ với mọi $n$, và $Y = 0$. Đối đơn vị là một đẳng cấu.
:::

Với một vật sinh xạ ảnh hữu hạn sinh $T$, định lý là định lý Morita ở mức các phức.

## Hàng gồm ba đỉnh

::: example ex:tdrf-tilting (Câu trả lời cho câu hỏi mở đầu)
Cho $R$ và các môđun $[i, j]$ như trong @ex:tdrf-opening, và cho
$$ T = P_1 \oplus P_3 \oplus S_3, \qquad S_3 = [3, 3] = P_3/P_2 . $$ {#eq:tdrf-tilting-module}
@fig:tdrf-summands cho thấy ba hạng tử. Giải thức $0 \to P_2 \to P_3 \to S_3 \to 0$ cho, với mỗi môđun $X$,
$$ \operatorname{Hom}_R(S_3, X) = \ker(X_3 \to X_2), \qquad \operatorname{Ext}^1_R(S_3, X) = \operatorname{coker}(X_3 \to X_2) . $$ {#eq:tdrf-ext-s}
Không gian thứ hai là $0$ với $X = P_1$, $P_3$ và $S_3$, nên điều kiện 2 đúng. Vì $R = P_1 \oplus P_2 \oplus P_3$, điều kiện 3 là dãy $0 \to R \to P_1 \oplus P_3 \oplus P_3 \to S_3 \to 0$. Vậy $T$ là một môđun nghiêng.

Các ánh xạ khác không giữa các hạng tử khác nhau là $P_1 \to P_3$ và $P_3 \to S_3$, sai khác các vô hướng, và hợp thành của chúng là $0$. Vậy $\operatorname{End}_R(T)$ có số chiều $5$. Một môđun trái trên $S = \operatorname{End}_R(T)^{\mathrm{op}}$ là một hàng $N_c \to N_b \to N_a$ với hợp thành $0$, trong đó $a$, $b$, $c$ ứng với $P_1$, $P_3$, $S_3$. Đây là đại số $R/ke_{13}$ của @eq:tdrf-relation. Vậy $\mathsf{D}(R) \simeq \mathsf{D}(R/ke_{13})$.
:::

::: figure fig:tdrf-summands {fig=a10-tdrf-summands width=0.85}
Ba hạng tử của $T$, và các ánh xạ giữa chúng. Một chấm đặc là một không gian $k$. Hai mũi tên có hợp thành $0$, vì ảnh của $P_1$ trong $P_3$ nằm trong hạt nhân $P_2$ của $P_3 \to S_3$.
:::

Hàng của $\Phi(X)$ có các phần tử $X_1$, $X_3$ và $\mathbf{R}\operatorname{Hom}_R(S_3, X)$ tại $a$, $b$ và $c$. Với @eq:tdrf-ext-s ta có mọi ảnh. Ta viết các số chiều theo thứ tự $(a, b, c)$.

| $X$ | $[1,1]$ | $[2,3]$ | $[1,3]$ | $[3,3]$ | $[2,2]$ | $[1,2]$ |
|---|---|---|---|---|---|---|
| $H^0(\Phi(X))$ | $(1,0,0)$ | $(0,1,0)$ | $(1,1,0)$ | $(0,1,1)$ | $0$ | $(1,0,0)$ |
| $H^1(\Phi(X))$ | $0$ | $0$ | $0$ | $0$ | $(0,0,1)$ | $(0,0,1)$ |

Bốn môđun đi đến các môđun, và $[2, 2]$ đi đến một môđun ở bậc $1$. Môđun $[1, 2] = P_2$ đi đến một phức có hai nhóm đối đồng điều. Phức này không phân tích được, vì $P_2$ không phân tích được, nên nó không là tổng của các nhóm đối đồng điều của nó. Theo @eq:tdrf-relation-resolution, lý do là $\operatorname{Ext}^2_S(S_c, S_a) = k$. @fig:tdrf-tilting cho thấy cả hai vành trong một dải.

::: figure fig:tdrf-tilting {fig=a10-tdrf-tilting width=1.0}
Một phần của một phạm trù duy nhất $\mathsf{D}^b(R) \simeq \mathsf{D}^b(S)$. Các chấm là các vật không phân tích được, và các mũi tên là các ánh xạ giữa các vật kề nhau. Vùng tô: sáu $R$-môđun. Các vòng: năm vật mà $\Phi$ gửi đến các $S$-môđun.
:::

Mỗi vành chọn các môđun của riêng mình làm các vật ở bậc $0$. Hai cách chọn có bốn vật chung.

::: algorithm alg:tdrf-quiver (Các nhóm Ext trên một đại số quiver)
Đầu vào: một quiver hữu hạn không có đường đi khép kín, với các quan hệ không, và hai biểu diễn $M$ và $N$ trên một trường hữu hạn. Đầu ra: các số chiều của $\operatorname{Ext}^i(M, N)$.

1. Chọn một cơ sở của $M_v$ môđulô ảnh của các mũi tên đi vào $v$, với mỗi đỉnh $v$. Điều này cho một ánh xạ từ một tổng các môđun $P_v$ lên $M$.
2. Tìm hạt nhân, và quay lại bước 1 với nó, cho đến khi nó là $0$.
3. Áp dụng $\operatorname{Hom}(-, N)$ với $\operatorname{Hom}(P_v, N) = N_v$, và tìm hạng của các ma trận.
:::

Bước thứ hai kết thúc, vì hạt nhân sống trên các đỉnh ở sau. Chương trình tìm được số chiều $5$ của $\operatorname{End}_R(T)$ và các số không của điều kiện 2.

```go file=examples/A10/tdrf/quiver.go region=ext
    var dims, ranks []int
    amb, sub := m, whole(m) // sub is the module to cover, inside amb
    var last []Gen
    for {
        gens := q.generators(amb, sub, p) // step 1
        if len(gens) == 0 {
            break
        }
        dim := 0 // of Hom(sum of P_v, N) = sum of N_v
        for _, g := range gens {
            dim += n.Dim[g.Vertex]
        }
        if len(dims) > 0 {
            ranks = append(ranks, q.rank(last, gens, n, p)) // step 3
        }
        dims = append(dims, dim)
        amb, sub = q.cover(amb, gens, p) // step 2
        last = gens
    }
    ext := append([]int(nil), dims...)
    for i, r := range ranks { // the matrix from term i to term i+1
        ext[i] -= r
        ext[i+1] -= r
    }
```

## Tương đương dẫn xuất

Một vành có thể có cùng phạm trù dẫn xuất với $R$ mà không có môđun nghiêng nào. Khi đó các phức thay cho môđun $T$.

::: definition def:tdrf-equivalence (Tương đương dẫn xuất và phức nghiêng) {lean="none: Mathlib không có các môđun nghiêng và các phức nghiêng"}
Một **tương đương dẫn xuất** giữa các vành $R$ và $S$ là một tương đương của các phạm trù tam giác $\mathsf{D}(R) \to \mathsf{D}(S)$. Một **phức nghiêng** trên $R$ là một phức hoàn hảo $T$ có hai tính chất. Thứ nhất, $\operatorname{Hom}_{\mathsf{D}(R)}(T, T[n]) = 0$ với mọi $n \neq 0$. Thứ hai, $R$ thuộc phạm trù con tam giác nhỏ nhất của $\mathsf{D}(R)$ chứa $T$ và đóng dưới việc lấy hạng tử trực tiếp.
:::

Một môđun nghiêng là một phức nghiêng. Một tương đương $\mathsf{D}(S) \to \mathsf{D}(R)$ gửi $S$ đến một phức nghiêng, vì các phức hoàn hảo là các vật compact (@thm:dcat-perfect). Rickard đã chứng minh chiều ngược lại.

::: theorem thm:tdrf-rickard (Rickard) {lean="none: phát biểu dùng các môđun nghiêng và các phức nghiêng, mà Mathlib không có"}
Với các vành $R$ và $S$, các điều sau là tương đương.

1. Có một tương đương dẫn xuất $\mathsf{D}(R) \to \mathsf{D}(S)$.
2. Các phạm trù đồng luân của các phức bị chặn gồm các môđun xạ ảnh hữu hạn sinh trên $R$ và trên $S$ tương đương với nhau như các phạm trù tam giác.
3. Có một phức nghiêng $T$ trên $R$ với $\operatorname{End}_{\mathsf{D}(R)}(T)^{\mathrm{op}} \cong S$.
:::

Chúng tôi không chứng minh định lý. Xem [@rickard1989], và [@keller1994] cho các phức không bị chặn. Khó khăn là $S$ chỉ tác động lên $T$ sai khác đồng luân, nên $T$ không là một phức song môđun.

::: check chk:tdrf-tilting
1. $R$ có là một môđun nghiêng trên $R$ không? $S$ là vành nào?
2. Chỉ ra rằng $[1, 1] \oplus [2, 2] \oplus [3, 3]$ không là một môđun nghiêng trên $R$.
3. $\Phi(P_3)$ trong @ex:tdrf-tilting là gì? Nó có xạ ảnh trên $S$ không?
:::
