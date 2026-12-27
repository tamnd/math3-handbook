---
title: Tác động
source: content/A3-groups/04-group-actions/01-act-actions.md
source_hash: "401a2e31"
translator: agent
reviewed_by: ""
---

Các phép quay của một hình lập phương di chuyển các mặt, các đỉnh và các cạnh của nó. Các phép đối xứng của một hình vuông di chuyển các đỉnh của nó. Một ma trận khả nghịch di chuyển các vectơ của $\mathbb{R}^n$. Trong mỗi trường hợp, các phần tử của một nhóm di chuyển các điểm của một tập, và hai bước di chuyển thực hiện liên tiếp cho bước di chuyển của tích. Đây là một tác động.

## Các nhóm di chuyển một tập

::: definition def:act-action (Tác động)
Cho $G$ là một nhóm và $X$ là một tập. Một **tác động** của $G$ lên $X$ là một ánh xạ $G \times X \to X$, viết là $(g, x) \mapsto g \cdot x$, sao cho với mọi $x \in X$ và $g, h \in G$:

1. $e \cdot x = x$;
2. $g \cdot (h \cdot x) = (gh) \cdot x$.

Khi đó ta nói $G$ tác động lên $X$.
:::

::: lean def:act-action
:::

Quy tắc thứ hai nói rằng tác động bởi $h$ rồi bởi $g$ cũng giống như tác động bởi tích $gh$, đọc từ phải sang trái như trong phần còn lại của sách. Khi tác động đã rõ, ta viết $gx$ thay cho $g \cdot x$.

::: example ex:act-examples (Các tác động)
1. $S_n$ tác động lên $\{1, 2, \dots, n\}$ bởi $\sigma \cdot i = \sigma(i)$. Các quy tắc đúng vì $\sigma(\tau(i)) = (\sigma\tau)(i)$. Tương tự, $S_X$ tác động lên một tập $X$ bất kỳ.
2. $D_n$ tác động lên $n$ đỉnh của một đa giác đều $n$ cạnh, và cũng tác động lên $n$ cạnh của nó và lên mặt phẳng.
3. $\mathrm{GL}_n(\mathbb{R})$ tác động lên $\mathbb{R}^n$ bởi $A \cdot \mathbf{v} = A\mathbf{v}$. Quy tắc thứ hai là $A(B\mathbf{v}) = (AB)\mathbf{v}$, luật kết hợp của tích ma trận.
4. Một nhóm $G$ tác động lên chính nó bằng phép nhân bên trái, $g \cdot x = gx$. Quy tắc thứ hai là luật kết hợp.
5. Một nhóm $G$ tác động lên chính nó bằng phép liên hợp, $g \cdot x = gxg^{-1}$. Ở đây $e \cdot x = x$, và $g \cdot (h \cdot x) = g(hxh^{-1})g^{-1} = (gh)x(gh)^{-1}$.
6. Cho $H$ là một nhóm con của $G$. Khi đó $G$ tác động lên tập các lớp kề trái của $H$ bởi $g \cdot aH = gaH$. Quy tắc này xác định tốt: nếu $aH = bH$ thì $b = ah$ với một $h \in H$ nào đó, nên $gbH = gahH = gaH$.
7. 24 phép quay của một hình lập phương tác động lên 6 mặt, 8 đỉnh, 12 cạnh và 4 đường chéo dài của nó, tức là các đường thẳng đi qua hai đỉnh đối diện.
8. Mọi nhóm tác động lên mọi tập bởi $g \cdot x = x$. Đây là tác động tầm thường.
:::

::: pitfall pit:act-right-multiplication (Phép nhân bên phải)
Quy tắc $g \cdot x = xg$ không phải là một tác động của $G$ lên chính nó trừ khi $G$ là abel. Nó cho $g \cdot (h \cdot x) = xhg$, trong khi $(gh) \cdot x = xgh$. Quy tắc $g \cdot x = xg^{-1}$ là một tác động, vì $xh^{-1}g^{-1} = x(gh)^{-1}$.
:::

## Một tác động là một đồng cấu

Cố định $g$ và xét ánh xạ $x \mapsto g \cdot x$ trên $X$. Tác động bởi $g^{-1}$ hoàn tác nó, vì $g^{-1} \cdot (g \cdot x) = e \cdot x = x$. Vậy mỗi phần tử của $G$ cho một hoán vị của $X$, một phần tử của nhóm đối xứng $S_X$ (@def:grp-symmetric-group).

::: proposition prop:act-action-hom (Tác động và đồng cấu)
Cho $G$ tác động lên $X$. Với $g \in G$, cho $\sigma_g : X \to X$ là ánh xạ $\sigma_g(x) = g \cdot x$. Khi đó:

1. mỗi $\sigma_g$ là một song ánh, với ánh xạ ngược $\sigma_{g^{-1}}$;
2. ánh xạ $g \mapsto \sigma_g$ là một đồng cấu $G \to S_X$.

Ngược lại, một đồng cấu $\rho : G \to S_X$ cho một tác động $g \cdot x = \rho(g)(x)$.
:::

::: proof
1. $\sigma_{g^{-1}}(\sigma_g(x)) = g^{-1} \cdot (g \cdot x) = (g^{-1}g) \cdot x = x$, và tương tự $\sigma_g(\sigma_{g^{-1}}(x)) = x$.
2. $\sigma_{gh}(x) = (gh) \cdot x = g \cdot (h \cdot x) = \sigma_g(\sigma_h(x))$, nên $\sigma_{gh} = \sigma_g \sigma_h$.

Với chiều ngược lại, $\rho(e)$ là phần tử đơn vị của $S_X$ theo @prop:hom-basic, và $\rho(gh) = \rho(g)\rho(h)$ là quy tắc thứ hai của một tác động.
:::

::: lean prop:act-action-hom
:::

Vậy một tác động của $G$ lên một tập $n$ điểm cũng chính là một đồng cấu $G \to S_n$, một khi các điểm đã được đánh số. Hạt nhân của đồng cấu này là tập các phần tử giữ cố định mọi điểm.

::: definition def:act-faithful (Tác động trung thành)
Hạt nhân của một tác động của $G$ lên $X$ là tập các $g \in G$ với $g \cdot x = x$ với mọi $x \in X$. Tác động là **trung thành** khi hạt nhân của nó là $\{e\}$, tức là khi các phần tử khác nhau của $G$ di chuyển $X$ theo những cách khác nhau.
:::

::: lean def:act-faithful
:::

Hạt nhân này là hạt nhân của đồng cấu $G \to S_X$, nên nó là một nhóm con chuẩn tắc của $G$ (@prop:hom-kernel-normal). Theo định lý đẳng cấu thứ nhất (@thm:hom-first-isomorphism), $G$ chia cho hạt nhân đẳng cấu với một nhóm con của $S_X$. Một tác động trung thành làm cho chính $G$ đẳng cấu với một nhóm các hoán vị của $X$.

::: example ex:act-kernels (Hạt nhân của các tác động)
1. $D_n$ tác động lên các đỉnh của đa giác $n$ cạnh là trung thành: một phép đối xứng giữ cố định mọi đỉnh là phép đồng nhất.
2. $\mathrm{GL}_n(\mathbb{R})$ tác động lên $\mathbb{R}^n$ là trung thành: $A\mathbf{e}_j = \mathbf{e}_j$ với mọi $j$ nói rằng $A = I$.
3. Hạt nhân của tác động của $G$ lên chính nó bằng phép liên hợp là tập các $g$ với $gxg^{-1} = x$ với mọi $x$, tức là tâm $Z(G)$. Tác động này trung thành khi và chỉ khi $Z(G) = \{e\}$, như với $S_3$.
4. $\mathrm{GL}_2(\mathbb{R})$ cũng tác động lên tập các đường thẳng đi qua gốc tọa độ của $\mathbb{R}^2$. Hạt nhân là tập các ma trận $cI$ với $c \neq 0$, vì một ma trận giữ nguyên mọi đường thẳng nhận mọi vectơ khác không làm vectơ riêng.
:::

::: check chk:act-actions
1. $g \cdot x = g^{-1}x$ có định nghĩa một tác động của $G$ lên chính nó không?
2. Nhóm $\mathbb{Z}$ tác động lên $\mathbb{R}$ bởi $k \cdot x = x + k$. Hãy kiểm tra hai quy tắc, và tìm hạt nhân.
3. Hãy viết đồng cấu $D_4 \to S_4$ của tác động lên các đỉnh của một hình vuông cho các phần tử $r$ và $s$.
4. Hãy tìm hạt nhân của tác động của $D_4$ lên hai đường chéo của hình vuông.
:::
