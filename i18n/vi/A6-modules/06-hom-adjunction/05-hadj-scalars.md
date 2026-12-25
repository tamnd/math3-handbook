---
title: Mở rộng và thu hẹp vô hướng
source: content/A6-modules/06-hom-adjunction/05-hadj-scalars.md
source_hash: "b157117d"
translator: agent
reviewed_by: ""
---

## Hai cách đổi vành

Cho $\varphi: R \to S$ là một đồng cấu vành. Mỗi $S$-môđun trái $N$ là một $R$-môđun trái với $r \cdot n = \varphi(r)n$. Đây là [[restriction-of-scalars|thu hẹp vô hướng]], như với các trường trong A2. Vành $S$ là một $(S, R)$-song môđun, với $s \cdot s' \cdot r = ss'\varphi(r)$. Vậy với một $R$-môđun trái $M$, nhóm $S \otimes_R M$ là một $S$-môđun trái (@prop:tnsm-bimodule). Với các vành giao hoán, đây là mở rộng vô hướng (@def:tnsm-extension-of-scalars). Ánh xạ $\iota: M \to S \otimes_R M$, $m \mapsto 1 \otimes m$, là $R$-tuyến tính.

::: theorem thm:hadj-scalars (Mở rộng và thu hẹp vô hướng)
Cho $\varphi: R \to S$ là một đồng cấu vành, $M$ là một $R$-môđun trái và $N$ là một $S$-môđun trái. Ánh xạ
$$ \operatorname{Hom}_S(S \otimes_R M, N) \to \operatorname{Hom}_R(M, N), \qquad f \mapsto f\iota , $$
là một đẳng cấu của các nhóm abel. Nghịch đảo của nó gửi $g$ tới ánh xạ với $s \otimes m \mapsto s\, g(m)$. Vậy mỗi ánh xạ $R$-tuyến tính $M \to N$ mở rộng thành đúng một ánh xạ $S$-tuyến tính $S \otimes_R M \to N$.
:::

::: proof
Áp dụng @thm:hadj-adjunction cho $(S, R)$-song môđun $S$:
$$ \operatorname{Hom}_S(S \otimes_R M, N) \cong \operatorname{Hom}_R(M, \operatorname{Hom}_S(S, N)) . $$
Ánh xạ $\operatorname{Hom}_S(S, N) \to N$, $h \mapsto h(1)$, là một đẳng cấu nhóm (@prop:modh-hom-from-r). Nó là $R$-tuyến tính đối với cấu trúc môđun của phần 1 của @thm:hadj-adjunction, vì $(rh)(1) = h(\varphi(r)) = \varphi(r)h(1)$. Ánh xạ hợp gửi $f$ tới $m \mapsto \Phi(f)(m)(1) = f(1 \otimes m)$, tức là tới $f\iota$. Nghịch đảo gửi $g$ tới ánh xạ với $s \otimes m \mapsto h_m(s)$, trong đó $h_m(1) = g(m)$, nên $h_m(s) = s\,g(m)$.
:::

::: lean thm:hadj-scalars
:::

::: example ex:hadj-scalars (Các phép đổi vành)
Cho $A$ là một nhóm abel.

1. Dọc theo $\mathbb{Z} \to \mathbb{Q}$: với một không gian vectơ $V$ trên $\mathbb{Q}$, $\operatorname{Hom}_{\mathbb{Q}}(\mathbb{Q} \otimes A, V) \cong \operatorname{Hom}_{\mathbb{Z}}(A, V)$. Với $A$ hữu hạn, cả hai vế đều bằng $0$: $\mathbb{Q} \otimes A = 0$ (@prop:tnsm-q-torsion), và $V$ không có phần tử cấp hữu hạn nào ngoài $0$.
2. Dọc theo $\mathbb{Z} \to \mathbb{F}_p$: $\mathbb{F}_p \otimes A \cong A/pA$ (@thm:tnsm-quotient). Vậy với một không gian vectơ $V$ trên $\mathbb{F}_p$, $\operatorname{Hom}_{\mathbb{F}_p}(A/pA, V) \cong \operatorname{Hom}_{\mathbb{Z}}(A, V)$. Mỗi ánh xạ cộng tính $A \to V$ bằng $0$ trên $pA$.
3. Dọc theo $\mathbb{R} \to \mathbb{C}$: các ánh xạ tuyến tính phức $\mathbb{C}^n \to \mathbb{C}^m$ chính là các ánh xạ tuyến tính thực $\mathbb{R}^n \to \mathbb{C}^m$. Cả hai đều có số chiều thực $2mn$.
:::

## Môđun cảm sinh

Cho $G$ là một nhóm hữu hạn, $H$ là một nhóm con và $k$ là một trường. Khi đó $k[H]$ là một vành con của $k[G]$ (@def:lmod-group-algebra). Một $k[G]$-môđun là một không gian vectơ cùng một tác động của $G$ (@prop:lmod-group-action). Với một $k[G]$-môđun $W$, cùng không gian đó xem như một $k[H]$-môđun được ký hiệu là $\operatorname{Res} W$.

::: definition def:hadj-induced-module (Môđun cảm sinh)
Cho $H$ là một nhóm con của một nhóm hữu hạn $G$, $k$ là một trường và $V$ là một $k[H]$-môđun. Ta gọi $k[G]$-môđun sau đây là **môđun cảm sinh**:
$$ \operatorname{Ind}_H^G V = k[G] \otimes_{k[H]} V , \qquad g(x \otimes v) = gx \otimes v . $$
:::

::: lean def:hadj-induced-module
:::

Chọn các đại diện $g_1, \dots, g_t$ của các lớp kề trái, $G = g_1 H \cup \dots \cup g_t H$ với $t = [G : H]$. Xem như một $k[H]$-môđun phải, $k[G] = \bigoplus_i g_i k[H]$, và $x \mapsto g_i x$ là một đẳng cấu $k[H] \to g_i k[H]$. Theo @prop:tnsm-direct-sums và @prop:tnsm-unit,
$$ \operatorname{Ind}_H^G V = \bigoplus_{i=1}^t g_i \otimes V , \qquad \dim \operatorname{Ind}_H^G V = [G : H] \dim V . $$
Với $g \in G$, viết $gg_i = g_j h$ với $h \in H$. Khi đó $g(g_i \otimes v) = g_j \otimes hv$. Vậy $g$ hoán vị $t$ bản sao của $V$ giống như nó hoán vị các lớp kề, và tác động bên trong chúng bằng một phần tử của $H$.

::: example ex:hadj-induced-s3 (Từ hai phần tử lên $S_3$)
Cho $G = S_3$, $H = \{e, (1\,2)\}$ và $V = k$ với mỗi $h \in H$ tác động như phép đồng nhất. Hai phần tử $g$ và $g'$ nằm trong cùng một lớp kề của $H$ khi và chỉ khi $g(3) = g'(3)$, nên $e$, $(1\,3)$ và $(2\,3)$ là các đại diện. Đặt $x_i = g \otimes 1$ với đại diện $g$ có $g(3) = i$. Vì mỗi $h$ cố định $V$, $g x_i = x_{g(i)}$. Vậy $\operatorname{Ind}_H^G k$ là $k^3$ với $S_3$ hoán vị các tọa độ. @fig:hadj-induced cho thấy ba bản sao của $V$.
:::

::: figure fig:hadj-induced {fig=a6-hadj-induced width=0.85}
Môđun cảm sinh $\operatorname{Ind}_H^G V$ với $G = S_3$ và $H = \{e, (1\,2)\}$. Mỗi lớp kề trong ba lớp kề $H$, $(1\,3)H$ và $(2\,3)H$ mang một bản sao của $V$. Các mũi tên cho thấy tác động của $(1\,3)$: nó đổi chỗ các bản sao trên $H$ và $(1\,3)H$, và nó cố định bản sao trên $(2\,3)H$, nơi nó tác động như $(1\,2) \in H$, vì $(1\,3)(2\,3) = (2\,3)(1\,2)$.
:::

::: proposition prop:hadj-frobenius-reciprocity (Luật thuận nghịch Frobenius)
Cho $H$ là một nhóm con của một nhóm hữu hạn $G$, $V$ là một $k[H]$-môđun và $W$ là một $k[G]$-môđun. Khi đó
$$ \operatorname{Hom}_{k[G]}(\operatorname{Ind}_H^G V, W) \cong \operatorname{Hom}_{k[H]}(V, \operatorname{Res} W), \qquad f \mapsto \bigl(v \mapsto f(1 \otimes v)\bigr) . $$
:::

::: proof
Đây là @thm:hadj-scalars cho phép nhúng $k[H] \to k[G]$.
:::

::: lean prop:hadj-frobenius-reciprocity
:::

Trong @ex:hadj-induced-s3, lấy $W = k$ với mỗi $g$ tác động như phép đồng nhất. Vế phải là $\operatorname{Hom}_{k[H]}(k, k) = k$, có số chiều $1$. Ở vế trái, một ánh xạ $S_3$-tuyến tính $f: k^3 \to k$ có $f(x_i) = f(x_{g(i)})$ với mọi $g$, nên nó là một bội của $x_i \mapsto 1$. Thay vào đó, lấy $W = k$ với $g$ tác động bằng dấu của nó, và giả sử $k$ có đặc số khác $2$. Vế phải bằng $0$, vì $(1\,2)$ tác động bằng $1$ trên $V$ và bằng $-1$ trên $W$. Ở vế trái, $f(x_3) = f((1\,2)x_3) = -f(x_3)$, nên $f(x_3) = 0$, và $x_1 = (1\,3)x_3$ cùng $x_2 = (2\,3)x_3$ cho $f = 0$. A8 dùng các số chiều trong luật này để tính các đặc trưng.

::: check chk:hadj-scalars
1. Tìm số chiều của $\operatorname{Hom}_{\mathbb{Q}}(\mathbb{Q} \otimes (\mathbb{Z}^2 \oplus \mathbb{Z}/3), \mathbb{Q})$.
2. Cho $G = \{e, g, g^2, g^3\}$ là nhóm cyclic cấp $4$ và $H = \{e, g^2\}$. Cho $H$ tác động trên $k$ như phép đồng nhất. Mô tả $\operatorname{Ind}_H^G k$ bằng một cơ sở và tác động của $g$.
3. Dùng @prop:hadj-frobenius-reciprocity để tìm $\dim \operatorname{Hom}_{k[S_3]}(k^3, k^3)$ với môđun $k^3$ của @ex:hadj-induced-s3.
:::
