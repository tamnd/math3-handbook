---
title: "Lớp Chern thứ nhất"
source: content/G14-cohomology-of-schemes/12-chow-groups/05-chgr-first-chern.md
source_hash: "6c8c6713"
translator: agent
reviewed_by: ""
---

## Ước của một lát cắt

Cho $\mathcal{L}$ là một bó khả nghịch trên một đa tạp $V$. Một *lát cắt hữu tỉ* của $\mathcal{L}$ là một phần tử $s$ khác không của thớ của $\mathcal{L}$ tại điểm tổng quát. Cho $T \subset V$ có đối chiều $1$, và $e$ là một phần tử sinh của $\mathcal{L}$ ở gần điểm tổng quát của $T$. Khi đó $s = ge$ với $g \in K(V)^\times$. Ta đặt $\operatorname{ord}_T(s) = \operatorname{ord}_T(g)$. Số này không phụ thuộc vào $e$. Ước $\operatorname{div}(s) = \sum_T\operatorname{ord}_T(s)[T]$ là một tổng hữu hạn, vì $V$ được phủ bởi hữu hạn tập mở mà trên đó $\mathcal{L}$ có một phần tử sinh. Với một lát cắt hữu tỉ khác $rs$, trong đó $r \in K(V)^\times$, ta có $\operatorname{div}(rs) = \operatorname{div}(s) + \operatorname{div}_V(r)$. Vậy lớp của $\operatorname{div}(s)$ chỉ phụ thuộc vào $\mathcal{L}$.

::: definition def:chgr-first-chern (Lớp Chern thứ nhất của một phân thớ đường) {lean="none: được để lại cho một lượt sau"}
Cho $\mathcal{L}$ là một bó khả nghịch trên $X$. Với một đa tạp con $V$ có số chiều $k$, gọi $c_1(\mathcal{L}) \cap [V] \in A_{k-1}(X)$ là lớp của $\operatorname{div}(s)$ với một lát cắt hữu tỉ $s$ của $\mathcal{L}|_V$. Điều này cho ta một đồng cấu $c_1(\mathcal{L}) \cap {\cdot} : Z_k(X) \to A_{k-1}(X)$, gọi là *lớp Chern thứ nhất* của $\mathcal{L}$.
:::

::: proposition prop:chgr-chern-rules (Các quy tắc cho lớp Chern thứ nhất) {lean="none: được để lại cho một lượt sau"}
Cho $\mathcal{L}$ và $\mathcal{M}$ là các bó khả nghịch trên $X$, và $f : X' \to X$ là một cấu xạ.

1. Ta có $c_1(\mathcal{L} \otimes \mathcal{M}) \cap \alpha = c_1(\mathcal{L}) \cap \alpha + c_1(\mathcal{M}) \cap \alpha$ và $c_1(\mathcal{O}_X) \cap \alpha = 0$.
2. Nếu $f$ riêng và $\alpha \in Z_k(X')$ thì $f_\ast(c_1(f^\ast\mathcal{L}) \cap \alpha) = c_1(\mathcal{L}) \cap f_\ast\alpha$. Nếu $X'$ và $X$ là các đa tạp có cùng số chiều, $f$ là toàn ánh và $s$ là một lát cắt hữu tỉ của $\mathcal{L}$ thì ta còn có $f_\ast\operatorname{div}(f^\ast s) = [K(X') : K(X)]\operatorname{div}(s)$ như các chu trình.
3. Nếu $f$ phẳng với số chiều tương đối $n$ và $\alpha \in Z_k(X)$ thì $f^\ast(c_1(\mathcal{L}) \cap \alpha) = c_1(f^\ast\mathcal{L}) \cap f^\ast\alpha$.
4. Cho $D$ là một [[effective-cartier-divisor|ước Cartier hữu hiệu]] trên $X$, và giả sử mọi thành phần của $X$ có số chiều $k$. Khi đó mọi thành phần của $D$ có số chiều $k - 1$, và $c_1(\mathcal{O}_X(D)) \cap [X] = [D]$.
:::

::: proof

1. Nếu $s$ và $s'$ là các lát cắt hữu tỉ của $\mathcal{L}|_V$ và $\mathcal{M}|_V$ thì $\operatorname{div}(s \otimes s') = \operatorname{div}(s) + \operatorname{div}(s')$. Với $\mathcal{O}_X$, hãy lấy lát cắt $1$.

2. Khẳng định về các chu trình là địa phương trên $X$. Trên một tập mở $U$ mà ở đó $\mathcal{L}$ có một phần tử sinh $e$, viết $s = ge$. Khi đó @eq:chgr-norm, áp dụng cho $f^{-1}(U) \to U$, và đẳng thức $N(f^\ast g) = g^d$ cho ta khẳng định này. Đối với khẳng định thứ nhất, cho $\alpha = [V]$. Ta có thể thay $X'$ bằng $V$ và $X$ bằng $Y = f(V)$. Nếu $\dim Y = k$, ta dùng khẳng định về các chu trình. Nếu $\dim Y < k$ thì $f_\ast\alpha = 0$. Một đa tạp con của $V$ có số chiều $k - 1$ có ảnh với số chiều $k - 1$ chỉ khi $\dim Y = k - 1$ và ảnh đó là $Y$. Trong trường hợp này, cho $s$ là một lát cắt hữu tỉ của $\mathcal{L}|_Y$. Nó là một phần tử sinh tại điểm tổng quát của $Y$. Vậy $f^\ast s$ là một phần tử sinh tại điểm tổng quát của mỗi $T$ với $f(T) = Y$, và $\operatorname{div}(f^\ast s)$ không chứa $T$ nào như vậy. Vậy $f_\ast\operatorname{div}(f^\ast s) = 0$.

3. Cho $\alpha = [V]$ và $[f^{-1}(V)] = \sum_i m_i[X_i]$. Với một lát cắt hữu tỉ $s$ của $\mathcal{L}|_V$, gọi $s_i$ là kéo lùi của nó lên $X_i$. Theo @eq:chgr-pull-div trên các tập mở có phần tử sinh, $f^\ast\operatorname{div}(s) = \sum_i m_i\operatorname{div}(s_i)$.

4. Cho $a = 0$ là phương trình địa phương của $D$ trong $B = \mathcal{O}_{X,T}$, trong đó $T$ là một thành phần của $D$. Vì $a$ không là ước của không, nó không nằm trong iđêan nguyên tố tối tiểu nào, và $\dim B = 1$ theo @thm:kpit-principal. Vậy $\dim T = k - 1$. Cho $[X] = \sum_i m_i[X_i]$. Lát cắt chính tắc của $\mathcal{O}_X(D)$ là $a$ nhân với một phần tử sinh. Nó không đồng nhất bằng $0$ trên bất kỳ $X_i$ nào. Với $M = B$, @lem:chgr-length cho ta $\ell(B/aB) = \sum_i m_i\operatorname{ord}_T(a|_{X_i})$. Vế trái là hệ số của $[T]$ trong $[D]$.
:::

Với $X = \mathbb{P}^n$ và $k \geq 1$, ta được $c_1(\mathcal{O}(1)) \cap [L_k] = [L_{k-1}]$. Dạng $x_k$ là một lát cắt của $\mathcal{O}(1)$ trên $L_k$, và tập không điểm của nó là $L_{k-1}$.

::: example ex:chgr-conic-itself (Một đường conic với chính nó)
Cho $C \subset \mathbb{P}^2$ là đường conic $xz = y^2$ trên $\mathbb{Q}$. Bó iđêan của $C$ là $\mathcal{O}(-2)$, nên $\mathcal{O}(C) = \mathcal{O}(2)$. Tích của $C$ với $C$ trong Mục 12.1 là $c_1(\mathcal{O}(2)) \cap [C]$. Dạng $x^2 - z^2$ là một lát cắt của $\mathcal{O}(2)$. Tại điểm $(s^2 : st : t^2)$, nó bằng $s^4 - t^4 = (s - t)(s + t)(s^2 + t^2)$. Vậy lớp này được đại diện bởi $(1 : 1 : 1)$, $(1 : -1 : 1)$ và một điểm có trường thặng dư $\mathbb{Q}(i)$. Bậc là $1 + 1 + 2 = 4$. Dạng $z^2$ cho ta $4[(1 : 0 : 0)]$, là cùng một lớp.
:::

## Hai ước

Cho $D$ là một [[cartier-divisor|ước Cartier]] trên một đa tạp $W$, với các phương trình địa phương $f_i$. Chu trình của nó là $[D] = \sum_V\operatorname{ord}_V(D)[V]$ với $\operatorname{ord}_V(D) = \operatorname{ord}_V(f_i)$. Bó $\mathcal{O}_W(D)$ có các phần tử sinh $f_i^{-1}$, nên hàm $1$ là một lát cắt hữu tỉ của nó với ước $[D]$. Với một chu trình $\alpha$ trên $W$, ta viết $D \cdot \alpha = c_1(\mathcal{O}_W(D)) \cap \alpha$. Tích này cộng tính theo $D$.

Một ước hữu hiệu cho ta nhiều hơn: một lớp trên $D$, chứ không chỉ trên $W$. Ta cần điều này trong chứng minh dưới đây.

::: definition def:chgr-divisor-product (Tích với một ước hữu hiệu) {lean="none: được để lại cho một lượt sau"}
Cho $D$ là một ước Cartier hữu hiệu trên một lược đồ $X$. Với một đa tạp con $V$ của $X$ có số chiều $k$, ta định nghĩa $D \cdot [V]$ trong $A_{k-1}(D \cap V)$ như sau.

- Nếu $V \not\subseteq D$, nó là lớp của chu trình $[D \cap V]$. Ở đây $D \cap V$ là một ước Cartier hữu hiệu trên $V$.
- Nếu $V \subseteq D$ thì $D \cap V = V$, và nó là $c_1(\mathcal{O}_X(D)|_V) \cap [V]$.

Cho $S \subseteq X$ là một tập đóng và $\alpha = \sum_i n_i[V_i]$ là một $k$-chu trình với $V_i \subseteq S$ cho mọi $i$. Khi đó $D \cdot \alpha = \sum_i n_i\,D \cdot [V_i]$ trong $A_{k-1}(D \cap S)$. Với $S = X$, đây là một đồng cấu $Z_k(X) \to A_{k-1}(D)$.
:::

Tập $D \cap S$ có thể mang một cấu trúc lược đồ con đóng bất kỳ, vì các nhóm Chow không phụ thuộc vào cấu trúc đó. Bổ đề tiếp theo cho thấy $D \cdot \alpha$ cũ là ảnh của $D \cdot \alpha$ mới. Vậy ta dùng một ký hiệu và nêu rõ nhóm.

::: lemma lem:chgr-divisor-product (Các quy tắc cho tích) {lean="none: được để lại cho một lượt sau"}
Cho $D$, $S$ và $\alpha$ như trong định nghĩa.

1. Ảnh của $D \cdot \alpha$ trong $A_{k-1}(S)$ là $c_1(\mathcal{O}_X(D)|_S) \cap \alpha$.
2. Nếu $D_1$ và $D_2$ là các ước Cartier hữu hiệu trên $X$ thì $(D_1 + D_2) \cdot \alpha = D_1 \cdot \alpha + D_2 \cdot \alpha$ trong $A_{k-1}((D_1 \cup D_2) \cap S)$.
3. Cho $f : X' \to X$ là một cấu xạ riêng sao cho $f^\ast D = f^{-1}(D)$ là một ước Cartier hữu hiệu trên $X'$. Cho $\alpha' \in Z_k(X')$ có các đa tạp con nằm trong một tập đóng $S'$. Khi đó $f_\ast(f^\ast D \cdot \alpha') = D \cdot f_\ast\alpha'$ trong $A_{k-1}(D \cap f(S'))$.
:::

::: proof
Mọi khẳng định đều cộng tính theo chu trình, nên ta lấy $\alpha = [V]$ và $\alpha' = [V]$.

1. Chỉ cần so sánh các lớp trong $A_{k-1}(V)$. Với $V \subseteq D$, chúng bằng nhau theo định nghĩa. Với $V \not\subseteq D$, ước của lát cắt $1$ của $\mathcal{O}_X(D)|_V = \mathcal{O}_V(D \cap V)$ là $[D \cap V]$.

2. Nếu $V$ không nằm trong ước nào trong hai ước thì các phương trình địa phương trên $V$ được nhân với nhau và các cấp được cộng lại. Vậy khẳng định đúng ngay cả với các chu trình. Trong trường hợp còn lại, $(D_1 \cup D_2) \cap V = V$. Theo phần 1, khẳng định là phần 1 của @prop:chgr-chern-rules trên $V$.

3. Toàn ánh từ $f^\ast\mathcal{O}_X(-D)$ đến bó iđêan của $f^{-1}(D)$ là một ánh xạ giữa các bó khả nghịch, nên nó là một đẳng cấu. Do đó $\mathcal{O}_{X'}(f^\ast D) \cong f^\ast\mathcal{O}_X(D)$. Đặt $Y = f(V)$. Nếu $Y \subseteq D$ thì $V \subseteq f^{-1}(D)$, và ta dùng phần 2 của @prop:chgr-chern-rules cho $V \to Y$. Cho $Y \not\subseteq D$. Khi đó $V \not\subseteq f^{-1}(D)$. Nếu $\dim Y = k$, khẳng định về các chu trình trong cùng phần đó, áp dụng cho lát cắt $1$, cho ta $f_\ast[f^{-1}(D) \cap V] = [K(V) : K(Y)][D \cap Y]$. Nếu $\dim Y < k$ thì $f_\ast[V] = 0$. Các thành phần của $f^{-1}(D) \cap V$ có số chiều $k - 1$, và chúng được biến vào $D \cap Y$, có số chiều nhiều nhất là $k - 2$. Vậy ảnh của chúng cũng bằng $0$.
:::

::: theorem thm:chgr-commute (Tính giao hoán) {lean="none: được để lại cho một lượt sau"}

1. Cho $D$ và $D'$ là các ước Cartier trên một đa tạp $W$ có số chiều $k + 1$. Khi đó $D \cdot [D'] = D' \cdot [D]$ trong $A_{k-1}(W)$. Nếu $D$ hữu hiệu thì ta còn có $D \cdot [D'] = c_1(\mathcal{O}_W(D')|_D) \cap [D]$ trong $A_{k-1}(D)$. Nếu $D$ và $D'$ đều hữu hiệu thì $D \cdot [D'] = D' \cdot [D]$ trong $A_{k-1}(D \cap D')$.
2. Cho $\mathcal{L}$ là một bó khả nghịch trên $X$. Nếu $\alpha \in Z_k(X)$ và $\alpha \sim 0$ thì $c_1(\mathcal{L}) \cap \alpha = 0$. Vậy $c_1(\mathcal{L}) \cap {\cdot}$ được xác định như một đồng cấu $A_k(X) \to A_{k-1}(X)$.
3. Cho $\mathcal{L}$ và $\mathcal{M}$ là các bó khả nghịch trên $X$. Với $\alpha \in A_k(X)$, ta có $c_1(\mathcal{L}) \cap (c_1(\mathcal{M}) \cap \alpha) = c_1(\mathcal{M}) \cap (c_1(\mathcal{L}) \cap \alpha)$.
:::

::: proof
Trước hết ta xét các ước hữu hiệu không có thành phần chung, rồi mọi ước hữu hiệu, rồi một $D$ hữu hiệu và một $D'$ bất kỳ, rồi mọi ước Cartier. Các phần 2 và 3 suy ra từ phần 1.

*Bước 1. $D$ và $D'$ hữu hiệu và không có thành phần chung.* Cả hai vế được đại diện bởi các chu trình trên $D \cap D'$, và ta chỉ ra rằng các chu trình này bằng nhau. Cho $V \subset W$ là một đa tạp con có số chiều $k - 1$, và $a, a' \in A = \mathcal{O}_{W,V}$ là các phương trình địa phương. Nếu một trong hai là phần tử khả nghịch thì $[V]$ có hệ số $0$ ở cả hai vế. Trong trường hợp còn lại, đặt $B = A/a'A$. Các iđêan nguyên tố tối tiểu $\mathfrak{p}$ của nó ứng với các thành phần $T \supset V$ của $D'$. Ta có $\ell(B_{\mathfrak{p}}) = \operatorname{ord}_T(D')$ và $\dim B/\mathfrak{p} = 1$, và $a \notin \mathfrak{p}$ vì $T \not\subseteq D$. Vậy @lem:chgr-length với $M = B$ nói rằng hệ số $\sum_T\operatorname{ord}_T(D')\operatorname{ord}_V(a|_T)$ của $[V]$ trong $D \cdot [D']$ là $\ell(A/(a, a')) - \ell(B[a])$. Hệ số trong $D' \cdot [D]$ là $\ell(A/(a, a')) - \ell((A/aA)[a'])$. Nếu $ax = a'y$ trong $A$ thì lớp của $x$ thuộc $B[a]$, và lớp của $y$ thuộc $(A/aA)[a']$. Ánh xạ $x \mapsto y = ax/a'$ biến $a'A$ lên toàn bộ $aA$. Vậy nó là một đẳng cấu $B[a] \to (A/aA)[a']$, và các hệ số bằng nhau.

*Bước 2. $D$ và $D'$ hữu hiệu.* Ta chứng minh đẳng thức trong $A_{k-1}(D \cap D')$. Gọi $\varepsilon(D, D')$ là giá trị lớn nhất của $\operatorname{ord}_V(D)\operatorname{ord}_V(D')$ với $V \subset W$ có đối chiều $1$. Ta dùng quy nạp theo số này, cho mọi đa tạp $W$ có số chiều $k + 1$ cùng một lúc. Nếu số này bằng $0$, ta ở trong trường hợp của Bước 1. Cho $\varepsilon(D, D') > 0$, và gọi $\pi : W' \to W$ là phép nổ của lược đồ con đóng $D \cap D'$, với ước ngoại lệ $E$. Khi đó $W'$ là một đa tạp, $\pi$ là riêng và song hữu tỉ (@prop:prj-blow-up-pieces), và $E$ là một ước Cartier hữu hiệu (@thm:lbd-blow-up). Một cách địa phương, iđêan $(a, a')$ trở thành $(e)$ trên $W'$, với $a = ec$ và $a' = ec'$. Vậy $c$ và $c'$ sinh ra iđêan đơn vị. Điều này cho ta $\pi^\ast D = E + C$ và $\pi^\ast D' = E + C'$ với các ước hữu hiệu $C$ và $C'$, và $C \cap C' = \emptyset$ (@fig:chgr-commute). *Ta khẳng định rằng $\varepsilon(C, E) < \varepsilon(D, D')$, và điều tương tự đúng với $C'$.* Cho $V \subset W'$ có đối chiều $1$ với $m = \operatorname{ord}_V(E) > 0$ và $l = \operatorname{ord}_V(C) > 0$. Trên một tập mở afin của $W$ mà ở đó $a$ và $a'$ xác định, $W'$ là một lược đồ con đóng của $W \times \mathbb{P}^1$, và điểm của $\mathbb{P}^1$ là $(c : c')$. Trên $V$, ta có $c = 0$, nên ở đó $V$ nằm trong $W \times \{(0 : 1)\}$. Do đó $V \to V_0 = \pi(V)$ là song hữu tỉ, và $V_0$ có đối chiều $1$ trong $W$. Theo phần 2 của @prop:chgr-chern-rules, $\pi_\ast[\pi^\ast D] = [D]$. Mọi hệ số đều không âm, nên $\operatorname{ord}_{V_0}(D) \geq \operatorname{ord}_V(\pi^\ast D) = m + l$. Tương tự, $\operatorname{ord}_{V_0}(D') \geq m$, vì $V \not\subseteq C'$. Vậy $\varepsilon(D, D') \geq (m + l)m > lm$. Điều này chứng minh khẳng định cho $C$. Đối với $C'$, hãy đổi chỗ $D$ và $D'$.

Theo giả thiết quy nạp, $C \cdot [E] = E \cdot [C]$ trong $A_{k-1}(C \cap E)$, và $C' \cdot [E] = E \cdot [C']$ trong $A_{k-1}(C' \cap E)$. Hơn nữa, $C \cdot [C']$ và $C' \cdot [C]$ nằm trong $A_{k-1}(C \cap C') = 0$. Các tập $\pi^\ast D$ và $\pi^\ast D'$ có giao là $E \cup (C \cap C') = E$. Vậy theo phần 2 của @lem:chgr-divisor-product, $(E + C) \cdot [E + C']$ và $(E + C') \cdot [E + C]$ đều là $E \cdot [E] + E \cdot [C'] + C \cdot [E]$ trong $A_{k-1}(E)$. Điều này nói rằng $\pi^\ast D \cdot [\pi^\ast D'] = \pi^\ast D' \cdot [\pi^\ast D]$ ở đó. Bây giờ ta áp dụng $\pi_\ast$ cho $E \to D \cap D'$. Ta có $\pi_\ast[\pi^\ast D'] = [D']$. Vậy theo phần 3 của bổ đề, ảnh của vế trái trong $A_{k-1}(D \cap D')$ là $D \cdot [D']$, và ảnh của vế phải là $D' \cdot [D]$.

*Bước 3. $D$ hữu hiệu và $D'$ là một ước Cartier bất kỳ.* Nếu $D'$ có phương trình $r$ trên $\operatorname{Spec}A \subseteq W$, đặt $J = \{x \in A : xr \in A\}$. Iđêan này khác $0$. Nó không phụ thuộc vào cách chọn $r$, và nó tương thích với phép địa phương hóa. Vậy ta được một bó iđêan mạch lạc trên $W$. Gọi $\pi : W' \to W$ là phép nổ của lược đồ con đóng ứng với bó này, với ước ngoại lệ $F$. Một cách địa phương, iđêan của $F$ có một phần tử sinh $j = \sum x_ib_i$ với $x_i \in J$ và các hàm $b_i$. Khi đó $rj = \sum(rx_i)b_i$ là một hàm chính quy. Vậy $G = \pi^\ast D' + F$ hữu hiệu, và $\pi^\ast D' = G - F$.

Ta dùng Bước 2 cho $\pi^\ast D$ và $G$, và cho $\pi^\ast D$ và $F$. Ta chuyển cả hai đẳng thức đến $A_{k-1}(\pi^{-1}(D))$, nơi phần 1 của @lem:chgr-divisor-product mô tả các vế phải. Hiệu của chúng là
$$ \pi^\ast D \cdot [\pi^\ast D'] = c_1(\pi^\ast\mathcal{O}_W(D')|_{\pi^{-1}(D)}) \cap [\pi^\ast D] $$
trong $A_{k-1}(\pi^{-1}(D))$. Bây giờ ta áp dụng $\pi_\ast$ cho $\pi^{-1}(D) \to D$. Ta có $\pi_\ast[\pi^\ast D'] = [D']$ và $\pi_\ast[\pi^\ast D] = [D]$ như các chu trình, theo phần 2 của @prop:chgr-chern-rules. Vậy vế trái trở thành $D \cdot [D']$ theo phần 3 của bổ đề. Vế phải trở thành $c_1(\mathcal{O}_W(D')|_D) \cap [D]$ theo phần 2 của mệnh đề.

*Bước 4. Mọi ước Cartier.* Như trong Bước 3, có một phép nổ $\pi : W' \to W$ sao cho $\pi^\ast D = G - F$, trong đó $G$ và $F$ là các ước hữu hiệu. Theo Bước 3, đẳng thức trong $A_{k-1}(W')$ đúng với $G$ và $\pi^\ast D'$, và với $F$ và $\pi^\ast D'$. Hiệu của chúng là $\pi^\ast D \cdot [\pi^\ast D'] = \pi^\ast D' \cdot [\pi^\ast D]$. Theo phần 2 của @prop:chgr-chern-rules, $\pi_\ast$ cho ta $D \cdot [D'] = D' \cdot [D]$ trong $A_{k-1}(W)$.

*Bước 5. Các phần 2 và 3.* Đối với phần 2, cho $\alpha = \operatorname{div}_W(r)$ với một đa tạp con $W \subseteq X$ có số chiều $k + 1$. Theo phần 2 của @prop:chgr-chern-rules cho $W \to X$, ta có thể tính trên $W$. Theo @thm:lbd-cartier-pic, $\mathcal{L}|_W \cong \mathcal{O}_W(D)$ với một ước Cartier $D$ nào đó. Gọi $D'$ là ước Cartier chính của $r$. Khi đó $[D'] = \operatorname{div}_W(r)$ và $\mathcal{O}_W(D') \cong \mathcal{O}_W$. Vậy $c_1(\mathcal{L}) \cap \alpha = D \cdot [D'] = D' \cdot [D] = 0$.

Đối với phần 3, cho $\alpha = [V]$. Trên $V$, ta có $\mathcal{L}|_V \cong \mathcal{O}_V(D)$ và $\mathcal{M}|_V \cong \mathcal{O}_V(D')$. Hai vế là $D \cdot [D']$ và $D' \cdot [D]$ trong $A_{k-2}(V)$, và ta dùng phần 1 với $W = V$.
:::

::: figure fig:chgr-commute {fig=g14-chgr-commute width=0.95}
Bên trái: $D = L + M$ và $D' = L + M'$ trong mặt phẳng. Bên phải: phép nổ của $D \cap D'$ với đường thẳng mới $P$. Các ước $C$ và $C'$ không gặp nhau.
:::

Trong hình, $D$ là $xy = 0$ và $D'$ là $x(y - x) = 0$. Iđêan của $D \cap D'$ là $x \cdot (x, y)$, nên $W'$ là phép nổ của gốc tọa độ. Với các biến đổi ngặt $L, M, M'$, ta có $\pi^\ast D = L + M + 2P$ và $\pi^\ast D' = L + M' + 2P$. Vậy $E = L + 2P$, $C = M$ và $C' = M'$. Số $\varepsilon$ giảm từ $1$ xuống $0$.

Với các ước hữu hiệu không có thành phần chung, phần 1 của định lý là một đẳng thức của các chu trình trên $D \cap D'$. Nói chung, nó là một đẳng thức của các lớp.

Vậy các quy tắc của @prop:chgr-chern-rules đúng với các lớp $\alpha$ trong $A_k$, và ta có thể áp dụng nhiều $c_1(\mathcal{L}_i)$ theo thứ tự bất kỳ.

## Vẫn là các số như trước

Các số giao của Chương 9 là các bậc của các lớp của ta.

::: proposition prop:chgr-agreement (Sự phù hợp với các đặc trưng Euler) {lean="none: được để lại cho một lượt sau"}
Cho $X$ riêng trên $K$, $\mathcal{F}$ là một bó mạch lạc trên $X$ với $\dim\operatorname{Supp}\mathcal{F} \leq n$, và $\mathcal{L}_1, \dots, \mathcal{L}_n$ là các bó khả nghịch. Với số của @def:hpol-intersection ở vế phải, ta có
$$ \deg\bigl(c_1(\mathcal{L}_1) \cap \dots \cap c_1(\mathcal{L}_n) \cap [\mathcal{F}]_n\bigr) = (\mathcal{L}_1 \cdots \mathcal{L}_n \cdot \mathcal{F}) . $$ {#eq:chgr-agreement}
:::

::: proof
Ta dùng quy nạp theo $n$. Với $n = 0$, cả hai vế là $\sum_P\ell(\mathcal{F}_P)[\kappa(P) : K] = \dim_KH^0(X, \mathcal{F}) = \chi(\mathcal{F})$. Cho $n \geq 1$. Cả hai vế là cộng tính trên các dãy khớp của các bó có giá với số chiều nhiều nhất là $n$ (@prop:hpol-intersection). Theo @lem:sfin-devissage, như trong chứng minh của @thm:chgr-projective-space, ta có thể giả sử rằng $\mathcal{F} = \mathcal{O}_Z$ với một đa tạp con $Z$ có số chiều nhiều nhất là $n$. Nếu $\dim Z < n$ thì cả hai vế đều bằng $0$. Cho $\dim Z = n$. Ta có thể giả sử $X = Z$.

Bó $\mathcal{L}_n$ đẳng cấu với một môđun con khả nghịch $\mathcal{M}$ của bó hằng $K(Z)$ (@thm:lbd-cartier-pic). Như trong Mục 9.3, gọi $\mathcal{I} \neq 0$ là bó iđêan gồm mọi $u$ với $u\mathcal{M} \subseteq \mathcal{O}_Z$, và đặt $\mathcal{J} = \mathcal{I}\mathcal{M} \subseteq \mathcal{O}_Z$. Khi đó $\mathcal{J} \cong \mathcal{I} \otimes \mathcal{L}_n$. Đặt $f(m) = \chi(\mathcal{L}_1^{m_1} \otimes \dots \otimes \mathcal{L}_n^{m_n})$. Ta lấy @eq:hpol-two-ideals với $m_n = 0$, tức là cho $f(m + e_n) - f(m)$ như một đa thức theo $m_1, \dots, m_{n-1}$, và so sánh các hệ số của $m_1 \cdots m_{n-1}$. Đa thức $f$ có bậc nhiều nhất là $n$, nên ở vế trái chỉ có số hạng của nó với $m_1 \cdots m_n$ đóng góp. Ta được
$$ (\mathcal{L}_1 \cdots \mathcal{L}_n \cdot Z) = (\mathcal{L}_1 \cdots \mathcal{L}_{n-1} \cdot \mathcal{O}_Z/\mathcal{I} \otimes \mathcal{L}_n) - (\mathcal{L}_1 \cdots \mathcal{L}_{n-1} \cdot \mathcal{O}_Z/\mathcal{J}) . $$
Các giá ở vế phải có số chiều nhiều nhất là $n - 1$. Nhân tử $\mathcal{L}_n$ không làm thay đổi chu trình của $\mathcal{O}_Z/\mathcal{I}$. Vậy theo giả thiết quy nạp, vế phải là bậc của $c_1(\mathcal{L}_1) \cap \dots \cap c_1(\mathcal{L}_{n-1}) \cap \beta$ với $\beta = [\mathcal{O}_Z/\mathcal{I}]_{n-1} - [\mathcal{O}_Z/\mathcal{J}]_{n-1}$.

Còn phải chỉ ra rằng $\beta$ là ước của lát cắt hữu tỉ $1$ của $\mathcal{M} \cong \mathcal{L}_n$. Cho $T \subset Z$ có đối chiều $1$, đặt $A = \mathcal{O}_{Z,T}$, và cho $g$ sinh ra $\mathcal{M}$ tại $T$. Khi đó $1 = g^{-1}g$ có cấp $-\operatorname{ord}_T(g)$. Nếu $I$ là thớ của $\mathcal{I}$ thì thớ của $\mathcal{J}$ là $gI$. Theo @lem:chgr-lattice, hệ số của $[T]$ trong $\beta$ là $d(A, I) - d(A, gI) = -d(I, gI) = -\operatorname{ord}_A(g)$.
:::

Với một phân thớ đường trên một đường cong, số này là bậc của Chương 6, và trên một mặt, nó là số giao $\mathcal{L} \cdot \mathcal{M}$ của @def:rrsf-intersection (@prop:hpol-intersection).

::: check chk:chgr-first-chern

1. Tính $c_1(\mathcal{O}(3)) \cap [C]$ trong $A_0(C)$ với một đường thẳng $C$ và với một đường conic trơn $C$ trong $\mathbb{P}^2$ có một điểm hữu tỉ.
2. Trên $\mathbb{P}^1 \times \mathbb{P}^1$, đặt $\mathcal{L} = \mathcal{O}(1, 1)$. Tính $c_1(\mathcal{L}) \cap (c_1(\mathcal{L}) \cap [X])$.
3. Cho $D = D'$ là một đường thẳng trong $\mathbb{P}^2$. Hãy theo Bước 2 của chứng minh: $W'$, $E$, $C$ và $C'$ là gì?
:::
