---
title: Tâm Drinfeld
source: content/F14-monoidal-categories/05-braided-categories/08-brcr-center.md
source_hash: "3573bc72"
translator: agent
reviewed_by: ""
---

Một phạm trù monoidal có thể không có phép bện nào, chẳng hạn các không gian phân bậc trên một nhóm không abel. Tâm của một nhóm $G$ gồm các phần tử giao hoán với mọi phần tử khác. Ta có thể làm như vậy với một phạm trù monoidal không? Với một vật $Z$, phát biểu $Z \otimes X \cong X \otimes Z$ là chưa đủ. Ta phải nói rõ ta muốn nói đến đẳng cấu nào, và một vật có thể có nhiều lựa chọn tốt.

::: definition def:brcr-center (Nửa phép bện, tâm Drinfeld)
Cho $\mathcal{C}$ là một phạm trù monoidal. Một *nửa phép bện* trên một vật $Z$ là một đẳng cấu tự nhiên $\gamma_X \colon Z \otimes X \to X \otimes Z$, với mọi vật $X$ của $\mathcal{C}$, thỏa
$$ \gamma_{X \otimes Y} = (1_X \otimes \gamma_Y) \circ (\gamma_X \otimes 1_Y) $$ {#eq:brcr-half}
với mọi $X$ và $Y$. **Tâm Drinfeld** $\mathcal{Z}(\mathcal{C})$ có vật là các cặp $(Z, \gamma)$ gồm một vật và một nửa phép bện. Một cấu xạ $(Z, \gamma) \to (Z', \gamma')$ là một cấu xạ $f \colon Z \to Z'$ của $\mathcal{C}$ thỏa
$$ (1_X \otimes f) \circ \gamma_X = \gamma'_X \circ (f \otimes 1_X) \qquad \text{với mọi } X . $$ {#eq:brcr-center-morphism}
:::

@fig:brcr-half-braiding cho thấy quy tắc @eq:brcr-half.

::: figure fig:brcr-half-braiding {fig=f14-brcr-half-braiding width=0.9}
Quy tắc cho một nửa phép bện. Sợi dày là $Z$. Bên trái: $Z$ đi qua phía trên $X \otimes Y$ trong một bước. Bên phải: nó đi qua phía trên $X$ rồi qua phía trên $Y$. Không có chỗ giao cắt nào của $X$ và $Y$, vì $\mathcal{C}$ không nhất thiết có một phép bện.
:::

Quy tắc này là lục giác thứ nhất cho một vật cố định. Lục giác thứ hai trở lại làm định nghĩa của tích tensor. Như trong @prop:brcr-unit, quy tắc @eq:brcr-half với $X = Y = I$ cho $\gamma_I = 1_Z$, khi ta bỏ các vật đơn vị.

::: theorem thm:brcr-center (Tâm là một phạm trù bện)
Cho $\mathcal{C}$ là một phạm trù monoidal. Tâm $\mathcal{Z}(\mathcal{C})$ là một phạm trù monoidal bện với
$$ (Z, \gamma) \otimes (Z', \gamma') = (Z \otimes Z', \delta) , \qquad \delta_X = (\gamma_X \otimes 1_{Z'}) \circ (1_Z \otimes \gamma'_X) , $$ {#eq:brcr-center-tensor}
với vật đơn vị $I$ mang nửa phép bện $\gamma_X = 1_X$ sau các phép đơn vị, và với phép bện $\sigma_{(Z, \gamma), (Z', \gamma')} = \gamma_{Z'} \colon Z \otimes Z' \to Z' \otimes Z$.
:::

::: proof
*Tích tensor của các vật.* Các ánh xạ $\delta_X$ tự nhiên theo $X$ và khả nghịch. Với @eq:brcr-half, ta tính
$$ \begin{aligned} \delta_{X \otimes Y} &= (1_X \otimes \gamma_Y \otimes 1_{Z'}) (\gamma_X \otimes 1_Y \otimes 1_{Z'}) (1_Z \otimes 1_X \otimes \gamma'_Y) (1_Z \otimes \gamma'_X \otimes 1_Y) \\ &= (1_X \otimes \gamma_Y \otimes 1_{Z'}) (1_X \otimes 1_Z \otimes \gamma'_Y) (\gamma_X \otimes 1_{Z'} \otimes 1_Y) (1_Z \otimes \gamma'_X \otimes 1_Y) = (1_X \otimes \delta_Y) (\delta_X \otimes 1_Y) . \end{aligned} $$
Hai nhân tử ở giữa tác động lên những sợi khác nhau, và luật hoán đổi đổi chỗ chúng.

*Tích tensor của các cấu xạ.* Giả sử $f$ và $f'$ thỏa @eq:brcr-center-morphism. Trong $(1_X \otimes f \otimes f') \circ \delta_X$, ta dời $f$ qua $\gamma_X$ và $f'$ qua $\gamma'_X$. Vậy $f \otimes f'$ là một cấu xạ của tâm. Với ba vật, cả hai cách đặt dấu ngoặc đều dẫn tới nửa phép bện $(\gamma_X \otimes 1 \otimes 1)(1 \otimes \gamma'_X \otimes 1)(1 \otimes 1 \otimes \gamma''_X)$. Vậy $\alpha$ là một cấu xạ của tâm, và $\lambda$ và $\rho$ cũng vậy. Ngũ giác và tam giác đúng vì chúng đúng trong $\mathcal{C}$.

*Phép bện là một cấu xạ của tâm.* Nguồn $(Z, \gamma) \otimes (Z', \gamma')$ có nửa phép bện $\delta_X = (\gamma_X \otimes 1_{Z'})(1_Z \otimes \gamma'_X)$ và đích có nửa phép bện $(\gamma'_X \otimes 1_Z)(1_{Z'} \otimes \gamma_X)$. Ta phải chứng minh
$$ (1_X \otimes \gamma_{Z'}) (\gamma_X \otimes 1_{Z'}) (1_Z \otimes \gamma'_X) = (\gamma'_X \otimes 1_Z) (1_{Z'} \otimes \gamma_X) (\gamma_{Z'} \otimes 1_X) . $$
Theo @eq:brcr-half, vế trái là $\gamma_{X \otimes Z'} \circ (1_Z \otimes \gamma'_X)$ và vế phải là $(\gamma'_X \otimes 1_Z) \circ \gamma_{Z' \otimes X}$. Hai vế này bằng nhau theo tính tự nhiên của $\gamma$ đối với cấu xạ $\gamma'_X \colon Z' \otimes X \to X \otimes Z'$.

*Nó khả nghịch.* Theo định nghĩa, $\gamma_{Z'}$ có một nghịch đảo trong $\mathcal{C}$. Nếu $f$ là một đẳng cấu thỏa @eq:brcr-center-morphism thì $f^{-1}$ cũng thỏa đẳng thức ấy. Vậy nghịch đảo là một cấu xạ của tâm.

*Nó tự nhiên.* Với các cấu xạ ở đối số thứ hai, đây là tính tự nhiên của $\gamma$. Với một cấu xạ $f \colon (Z, \gamma) \to (W, \kappa)$ ở đối số thứ nhất, đây là @eq:brcr-center-morphism với $X = Z'$.

*Các lục giác.* Lục giác thứ nhất cho $(Z, \gamma)$, $(Z', \gamma')$, $(Z'', \gamma'')$ là $\gamma_{Z' \otimes Z''} = (1 \otimes \gamma_{Z''})(\gamma_{Z'} \otimes 1)$, tức là quy tắc @eq:brcr-half. Lục giác thứ hai là $\delta_{Z''} = (\gamma_{Z''} \otimes 1)(1 \otimes \gamma'_{Z''})$, tức là định nghĩa của $\delta$.
:::

## Tâm của các không gian phân bậc

Cho $G$ là một nhóm. Trong $\mathsf{Vect}_K(G)$, một không gian có bậc $g$ không thể giao hoán với $K_h$ nếu $gh \neq hg$. Nhưng một tổng của nhiều bậc thì có thể.

::: proposition prop:brcr-center-graded (Không gian phân bậc với một tác động)
1. Tâm của $\mathsf{Vect}_K(G)$ đẳng cấu với phạm trù sau. Một vật là một không gian $G$-phân bậc $V$ cùng với một tác động trái của $G$ bằng các ánh xạ tuyến tính, sao cho
$$ h \cdot V_g \subseteq V_{h g h^{-1}} \qquad (g, h \in G) . $$ {#eq:brcr-crossed}
Một cấu xạ là một ánh xạ tuyến tính bảo toàn bậc và giao hoán với $G$. Nửa phép bện là $\gamma_X(v \otimes x) = x \otimes h^{-1} v$ với $x \in X_h$.
2. Tích tensor của tâm có tác động $h \cdot (v \otimes w) = hv \otimes hw$, và phép bện là $\sigma(v \otimes w) = w \otimes g^{-1} v$ khi $w$ có bậc $g$.
3. Giả sử $G$ hữu hạn và $K = \mathbb{C}$. Các vật đơn hữu hạn chiều tương ứng, sai khác đẳng cấu, với các cặp $(C, M)$. Ở đây $C$ là một lớp liên hợp của $G$ và $M$ là một biểu diễn bất khả quy của tâm hóa tử $C_G(g)$ của một phần tử được chọn $g \in C$. Số chiều của vật là $\lvert C \rvert \cdot \dim M$.
:::

::: proof
1. Cho $\gamma$ là một nửa phép bện trên $V$. Với $h \in G$, ánh xạ $\gamma_{K_h} \colon V \otimes K_h \to K_h \otimes V$ có dạng $v \otimes 1 \mapsto 1 \otimes \tau_h(v)$ với một ánh xạ tuyến tính song ánh $\tau_h \colon V \to V$. Với $x \in X_h$, ánh xạ $K_h \to X$, $1 \mapsto x$, là một cấu xạ, nên tính tự nhiên cho
$$ \gamma_X(v \otimes x) = x \otimes \tau_h(v) \qquad (x \in X_h) . $$ {#eq:brcr-tau}
Với $v \in V_g$, vế trái có bậc $gh$. Vậy $\tau_h(v)$ có bậc $h^{-1} g h$. Quy tắc @eq:brcr-half cho $x \in X_h$ và $y \in Y_k$ nói rằng $\tau_{hk} = \tau_k \circ \tau_h$, vì $x \otimes y$ có bậc $hk$. Đặt $h \cdot v = \tau_h^{-1}(v)$. Khi đó $(hk) \cdot v = \tau_h^{-1}(\tau_k^{-1}(v)) = h \cdot (k \cdot v)$. Nói riêng, $\tau_1 \circ \tau_1 = \tau_1$, và $\tau_1$ là song ánh, nên $\tau_1 = 1$. Đây là một tác động thỏa @eq:brcr-crossed. Ngược lại, theo @eq:brcr-tau với $\tau_h(v) = h^{-1} v$, mỗi tác động như thế cho một đẳng cấu tự nhiên thỏa @eq:brcr-half, bằng cùng phép tính ấy. Điều kiện @eq:brcr-center-morphism với $X = K_h$ nói rằng $f \circ \tau_h = \tau'_h \circ f$, và theo @eq:brcr-tau, điều này là đủ cho mọi $X$.

2. Theo @eq:brcr-center-tensor, $\delta_X(v \otimes w \otimes x) = x \otimes h^{-1} v \otimes h^{-1} w$ với $x \in X_h$. Phép bện là $\gamma_W$.

3. Cho $V \neq 0$ là một vật. Với một lớp $C$, tổng $V_C = \bigoplus_{g \in C} V_g$ là một vật con theo @eq:brcr-crossed, và $V$ là tổng trực tiếp của các $V_C$. Vậy nếu $V$ là đơn thì $V = V_C$ với một lớp duy nhất. Cố định $g \in C$. Tâm hóa tử $C_G(g)$ tác động lên $V_g$. Với $g' = t g t^{-1}$, ta có $V_{g'} = t \cdot V_g$. Vậy một vật con $U$ của $V_C$ được xác định bởi $U_g$. Ngược lại, cho $N \subseteq V_g$ là một biểu diễn con của $C_G(g)$. Khi đó tổng các không gian $t \cdot N$ là một vật con có phần bậc $g$ là $N$, vì $t \cdot V_g = V_g$ chỉ khi $t \in C_G(g)$. Do đó $V_C$ là đơn khi và chỉ khi $V_g$ bất khả quy. Số chiều của nó là $\lvert C \rvert \cdot \dim V_g$.

Một đẳng cấu giữa các vật cho một đẳng cấu giữa các biểu diễn $V_g$. Ngược lại, cho $\varphi \colon V_g \to V'_g$ là một đẳng cấu giữa các biểu diễn của $C_G(g)$. Khi đó ánh xạ $t \cdot v \mapsto t \cdot \varphi(v)$ được xác định tốt, vì bậc xác định $t$ sai khác một nhân tử thuộc $C_G(g)$ ở bên phải. Đây là một đẳng cấu $V_C \to V'_C$. Mỗi $M$ bất khả quy đều xuất hiện: chọn các phần tử $t_i$ với $C = \{ t_i g t_i^{-1} \}$, mỗi phần tử của $C$ ứng với đúng một phần tử được chọn. Cho $V$ là tổng trực tiếp của các bản sao $t_i M$ của $M$, với $t_i M$ có bậc $t_i g t_i^{-1}$. Với $h \in G$, có đúng một $k$ sao cho $h t_i = t_k z$ và $z \in C_G(g)$, và ta đặt $h \cdot t_i m = t_k (z m)$. Vì $t_k g t_k^{-1} = h t_i g t_i^{-1} h^{-1}$, @eq:brcr-crossed đúng. Nếu $h' t_k = t_l z'$ thì $h' h t_i = t_l z' z$, nên đây là một tác động.
:::

::: example ex:brcr-center-s3 (Tâm ứng với $S_3$)
Nhóm $S_3$ có ba lớp liên hợp.

- Lớp của $1$ có tâm hóa tử $S_3$, với các biểu diễn bất khả quy có số chiều 1, 1, 2. Điều này cho ba vật đơn có các số chiều ấy.
- Lớp của $(1\ 2)$ có 3 phần tử, và tâm hóa tử có cấp 2. Điều này cho hai vật đơn có số chiều 3.
- Lớp của $(1\ 2\ 3)$ có 2 phần tử, và tâm hóa tử có cấp 3. Điều này cho ba vật đơn có số chiều 2.

Vậy có 8 vật đơn với các số chiều $1, 1, 2, 3, 3, 2, 2, 2$. Tổng các bình phương là $1 + 1 + 4 + 9 + 9 + 4 + 4 + 4 = 36 = \lvert S_3 \rvert^2$.
:::

Số biểu diễn bất khả quy của một nhóm hữu hạn trên $\mathbb{C}$ là số lớp liên hợp của nó (@cor:chor-sum-squares). Vậy một chương trình có thể đếm các vật đơn từ bảng nhân `g`:

```go file=examples/F14/braids/center.go region=center
for _, class := range g.classes(all) {
    a := class[0]
    var z []int // the centralizer of a
    for x := range g {
        if g[a][x] == g[x][a] {
            z = append(z, x)
        }
    }
    out = append(out, Pair{len(class), len(z), len(g.classes(z))})
}
```

::: check chk:brcr-center
1. Chứng minh của @thm:brcr-center dùng tính tự nhiên của $\gamma$ ở đâu, ngoài tính tự nhiên của phép bện?
2. Cho $V$ là một vật của tâm của $\mathsf{Vect}_K(G)$ mà mọi vectơ của nó đều có bậc 1. Nó là gì?
3. Tính $\sigma \circ \sigma$ trên $v \otimes w$ với $v$ có bậc $g$ và $w$ có bậc $h$ trong tâm, nếu $G$ là nhóm abel.
:::
