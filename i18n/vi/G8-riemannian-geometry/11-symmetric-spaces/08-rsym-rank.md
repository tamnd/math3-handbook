---
title: "Hạng và các không gian con phẳng tối đại"
source: content/G8-riemannian-geometry/11-symmetric-spaces/08-rsym-rank.md
source_hash: "f501b7d9"
translator: agent
reviewed_by: ""
---

Trong $\mathcal{P}_n$, các ma trận đường chéo giống như $\mathbb{R}^n$: khoảng cách giữa $\operatorname{diag}(e^{x_1}, \dots, e^{x_n})$ và $\operatorname{diag}(e^{y_1}, \dots, e^{y_n})$ là $|x - y|$. Một phần phẳng như vậy có thể lớn đến đâu?

::: definition def:rsym-rank (Không gian con phẳng và hạng)
Cho $M$ là một không gian đối xứng. Một *không gian con phẳng* có số chiều $k$ là một phép dìm đẳng cự $f \colon \mathbb{R}^k \to M$ đưa các đường thẳng đến các đường trắc địa. Ta cũng gọi ảnh của nó là một không gian con phẳng. Nó là một **không gian con phẳng tối đại** nếu không có không gian con phẳng $f' \colon \mathbb{R}^m \to M$ nào với $m > k$ và $f = f'|_{\mathbb{R}^k}$. **Hạng của một không gian đối xứng** là số chiều lớn nhất của một không gian con phẳng.
:::

Mỗi đường trắc địa là một không gian con phẳng, nên hạng ít nhất là $1$ nếu $\dim M \ge 1$. Ta viết $M = G/K$ với một cặp đối xứng hữu hiệu, điều luôn làm được theo @prop:rsym-converse. Một không gian con $\mathfrak{a} \subseteq \mathfrak{p}$ là *abel* nếu $[X, Y] = 0$ trên nó.

::: lemma lem:rsym-flats (Các không gian con phẳng ứng với các không gian con abel)
Với mỗi không gian con abel $\mathfrak{a} \subseteq \mathfrak{p}$, ánh xạ $\mathfrak{a} \to M$, $X \mapsto \exp(X)o$, là một không gian con phẳng. Mỗi không gian con phẳng $f$ với $f(0) = o$ có dạng này, với $\mathfrak{a} = df_0(\mathbb{R}^k)$.
:::

::: proof
Cho $\mathfrak{a}$ là một không gian con abel và $X, Y \in \mathfrak{a}$. Khi đó $\exp(X + tY)o = \exp(X)\exp(tY)o$. Đây là một đường trắc địa có vận tốc $d(\exp X)Y$ tại $t = 0$. Vậy các đường thẳng đi đến các đường trắc địa, và đạo hàm của ánh xạ này tại $X$ là ánh xạ đẳng cự $d(\exp X)$ trên $\mathfrak{a}$.

Ngược lại, cho $f$ là một không gian con phẳng với $f(0) = o$, và đặt $\mathfrak{a} = df_0(\mathbb{R}^k)$. Các đường thẳng qua $0$ đi đến các đường trắc địa $\exp(tX)o$ với $X \in \mathfrak{a}$, nên $f$ là $X \mapsto \exp(X)o$ sau phép đồng nhất $df_0$. Gần $0$, ảnh là một đa tạp con hoàn toàn trắc địa có độ cong $0$. Theo @thm:rcur-gauss-codazzi, $R(X, Y)Z = 0$ với $X, Y, Z \in \mathfrak{a}$. Đặt $U = [X, Y]$. Khi đó $[Y, U] = -[U, Y] = R(X, Y)Y = 0$, và $B(U, U) = B(X, [Y, U]) = 0$. Vậy $U = 0$ theo @lem:rsym-killing.
:::

Vậy hạng là số chiều lớn nhất của một không gian con abel của $\mathfrak{p}$, và các không gian con phẳng tối đại qua $o$ ứng với các không gian con abel tối đại.

::: pitfall pit:rsym-zero-curvature (Một mặt phẳng có độ cong không)
Trong $S^2 \times \mathbb{H}^2$, đặt $X = X_1 + X_2$ và $Y = Y_1 + Y_2$, trong đó $X_1, Y_1$ và $X_2, Y_2$ trực chuẩn trong các nhân tử. Các độ cong $1$ và $-1$ triệt tiêu nhau, và $K(X, Y) = 0$. Nhưng $[X, Y] \ne 0$, và không có không gian con phẳng nào nhận mặt phẳng này làm mặt phẳng tiếp xúc. Với kiểu compact và kiểu không compact, điều kiện $K(X, Y) = 0$ là đủ (@thm:rsym-types).
:::

## Mọi không gian con phẳng tối đại đều như nhau

::: lemma lem:rsym-regular (Các phần tử chính quy)
Cho $\mathfrak{a}$ là một không gian con abel tối đại của $\mathfrak{p}$. Có một $H \in \mathfrak{a}$ sao cho mỗi $X \in \mathfrak{p}$ với $[H, X] = 0$ đều nằm trong $\mathfrak{a}$.
:::

::: proof
Với $A \in \mathfrak{a}$, ánh xạ $(\operatorname{ad} A)^2 X = -R(X, A)A$ trên $\mathfrak{p}$ đối xứng, do các tính đối xứng của $R$. Các ánh xạ này giao hoán với nhau, vì $\mathfrak{a}$ là abel. Vậy $\mathfrak{p}$ có một cơ sở $e_1, \dots, e_m$ sao cho $(\operatorname{ad} A)^2 e_j = q_j(A)e_j$ với mọi $A \in \mathfrak{a}$, trong đó $q_j$ là một dạng toàn phương trên $\mathfrak{a}$.

Nếu $q_j = 0$, thì $e_j \in \mathfrak{a}$. Thật vậy, cho $A \in \mathfrak{a}$ và $U = [e_j, A] \in \mathfrak{k}$. Khi đó $[A, U] = -(\operatorname{ad} A)^2 e_j = 0$ và $B(U, U) = B(e_j, [A, U]) = 0$, nên $U = 0$. Do đó $\mathfrak{a} + \mathbb{R}e_j$ là abel, và nó bằng $\mathfrak{a}$ do tính tối đại.

Các tập không điểm của các dạng $q_j$ còn lại không phủ hết $\mathfrak{a}$. Chọn $H$ với $q_j(H) \ne 0$ mỗi khi $q_j \ne 0$. Nếu $X = \sum x_j e_j$ và $[H, X] = 0$, thì $q_j(H)x_j = 0$ với mọi $j$. Vậy $X$ là một tổ hợp của các $e_j$ có $q_j = 0$.
:::

::: theorem thm:rsym-maximal-flats (Các không gian con phẳng tối đại)
Cho $M = G/K$ với một cặp đối xứng hữu hiệu, và gọi $K_0$ là thành phần của $K$ chứa $e$.

1. Nếu $\mathfrak{a}$ và $\mathfrak{a}'$ là các không gian con abel tối đại của $\mathfrak{p}$, thì có một $k \in K_0$ với $\mathrm{Ad}(k)\mathfrak{a} = \mathfrak{a}'$.
2. Mỗi đường trắc địa của $M$ nằm trong một không gian con phẳng tối đại, và mỗi không gian con phẳng tối đại có số chiều bằng hạng. Cho hai không gian con phẳng tối đại và một điểm trên mỗi không gian đó. Có một phần tử của $G$ đưa không gian thứ nhất cùng điểm của nó đến không gian thứ hai cùng điểm của nó.
:::

*Kế hoạch:* ta đi theo Hunt [@hunt1956b] và quay $\mathfrak{a}$ cho đến khi một phần tử chính quy của nó đến gần nhất có thể một phần tử chính quy của $\mathfrak{a}'$.

::: proof
*Phần 1.* Cho $H \in \mathfrak{a}$ và $H' \in \mathfrak{a}'$ là các phần tử chính quy như trong @lem:rsym-regular. Hàm $\varphi(k) = B(\mathrm{Ad}(k)H, H')$ trên nhóm compact $K_0$ đạt giá trị lớn nhất tại một $k$ nào đó. Đặt $X = \mathrm{Ad}(k)H$. Với $U \in \mathfrak{k}$, đạo hàm của $t \mapsto \varphi(\exp(tU)k)$ tại $0$ triệt tiêu: $0 = B([U, X], H') = B(U, [X, H'])$. Ở đây $[X, H'] \in \mathfrak{k}$, và $B$ xác định âm trên $\mathfrak{k}$. Vậy $[X, H'] = 0$, và $X \in \mathfrak{a}'$ vì $H'$ chính quy. Bây giờ $\mathfrak{a}'$ là abel, nên mọi phần tử của nó giao hoán với $X = \mathrm{Ad}(k)H$. Các phần tử của $\mathfrak{p}$ giao hoán với $\mathrm{Ad}(k)H$ nằm trong $\mathrm{Ad}(k)\mathfrak{a}$. Vậy $\mathfrak{a}' \subseteq \mathrm{Ad}(k)\mathfrak{a}$, và cả hai đều tối đại. Do đó chúng bằng nhau.

*Phần 2.* Một đường trắc địa là $g\exp(tX)o$ với $g \in G$ và $X \in \mathfrak{p}$ nào đó. Một không gian con abel tối đại chứa $X$ cho không gian con phẳng cần tìm. Theo phần 1, mọi không gian con abel tối đại có cùng một số chiều. Hãy chuyển hai điểm đến $o$ bằng các phần tử của $G$, rồi chuyển các không gian con phẳng bằng một phần tử của $K_0$.
:::

Vậy với một $\mathfrak{a}$ cố định, mỗi $X \in \mathfrak{p}$ nằm trong một $\mathrm{Ad}(k)\mathfrak{a}$ nào đó.

::: example ex:rsym-spectral (Hai định lý về ma trận)
Với $\mathcal{P}_n^1$, gọi $\mathfrak{a}$ là tập các ma trận đường chéo có vết $0$. Một ma trận giao hoán với một ma trận đường chéo có $n$ phần tử khác nhau là ma trận đường chéo. Vậy $\mathfrak{a}$ là abel tối đại, và hạng là $n - 1$. Định lý nói rằng mỗi ma trận đối xứng là $kDk^{\mathsf{T}}$ với $k \in \mathrm{SO}(n)$ và một ma trận đường chéo $D$: đó là định lý phổ. Hai trong số các không gian con phẳng với $n = 3$ được vẽ trong @fig:rsym-flats dưới đây.

Với đa tạp Grassmann các $p$-phẳng có định hướng, $p \le q$, không gian $\mathfrak{p}$ gồm các ma trận $\begin{pmatrix} 0 & -C^{\mathsf{T}} \\ C & 0 \end{pmatrix}$ với một ma trận $C$ cỡ $q \times p$. Các ma trận với $C_{ij} = 0$ khi $i \ne j$ tạo thành một không gian con abel $\mathfrak{a}$ có số chiều $p$. Cho $C \in \mathfrak{a}$ có các phần tử $c_1 > \dots > c_p > 0$, và cho $D$ ứng với một phần tử giao hoán với nó. Điều này nghĩa là $C^{\mathsf{T}}D$ và $CD^{\mathsf{T}}$ đối xứng. Vậy $c_iD_{ij} = c_jD_{ji}$ và $c_iD_{ji} = c_jD_{ij}$ với $i, j \le p$, và $D_{ij} = 0$ với $i > p$. Nếu $i \ne j$, thì $(c_i^2 - c_j^2)D_{ij} = 0$, nên $D_{ij} = 0$. Do đó $D \in \mathfrak{a}$, và hạng là $\min(p, q)$. Định lý nói rằng mỗi $C$ là $lDm^{\mathsf{T}}$ với các phép quay $l$, $m$ và một ma trận đường chéo $D$: đó là phân tích giá trị kỳ dị.
:::

::: figure fig:rsym-flats {fig=g8-rsym-flats width=0.85}
Hai không gian con phẳng tối đại của $\mathcal{P}_3^1$ qua $1$, trong không gian các ma trận $V = \log A$. Các trục là $\operatorname{diag}(1, -1, 0)/\sqrt{2}$, $\operatorname{diag}(1, 1, -2)/\sqrt{6}$ và $S$ với các phần tử $\frac{1}{\sqrt{2}}$ tại $(1, 2)$ và $(2, 1)$. Một mặt phẳng là $\mathfrak{a}$, gồm các ma trận đường chéo. Mặt phẳng kia là $\mathrm{Ad}(k)\mathfrak{a}$ với phép quay $k$ một góc $30°$ trong hai tọa độ đầu. Chúng cắt nhau theo một đường thẳng và tạo góc $60°$. Trên các đường nét đậm, hai trị riêng bằng nhau, và các đường này chia mỗi mặt phẳng thành sáu hình quạt.
:::

Phần tử $H$ của bổ đề nằm ngoài các đường nét đậm.

## Các nhóm compact

Cho $U$ là một nhóm ma trận compact liên thông với một mêtric song bất biến, và cho $M = (U \times U)/U$ như trong @ex:rsym-group-pair. Các không gian con abel của $\mathfrak{p} = \{(X, -X)\}$ ứng với các không gian con abel $\mathfrak{t}$ của đại số Lie $\mathfrak{u}$. Nếu $\mathfrak{t}$ tối đại, gọi $T$ là bao đóng của $\exp \mathfrak{t}$. Nó là một nhóm abel compact liên thông, và là một nhóm Lie theo @thm:lgp-closed-subgroup. Đại số Lie của nó là abel và chứa $\mathfrak{t}$, nên bằng $\mathfrak{t}$, và $T = \exp\mathfrak{t}$ là một xuyến. Không xuyến nào lớn hơn của $U$ chứa nó. Vậy hạng của không gian đối xứng $U$ là số chiều của một xuyến tối đại, và các không gian con phẳng tối đại qua $1$ là các xuyến tối đại. Mọi xuyến tối đại đều liên hợp với nhau. Nếu cặp hữu hiệu, đây là @thm:rsym-maximal-flats. Trong trường hợp tổng quát, @exr:rsym-tori lặp lại chứng minh với mêtric thay cho $B$. Với $\mathrm{SU}(n)$, các ma trận đường chéo cho hạng $n - 1$. Bạn có thể so sánh kết quả này với các không gian khác trong @fig:rsym-table dưới đây.

::: figure fig:rsym-table {fig=g8-rsym-table width=0.95}
Hạng và số chiều của các không gian đối xứng trong bảng của Mục 11.7, đến số chiều $24$. Các điểm có cùng hạng được tách nhau một chút theo hướng thẳng đứng. Không gian đối ngẫu có cùng hạng và cùng số chiều.
:::

::: check chk:rsym-rank
1. Hạng của $S^2 \times \mathbb{H}^2$ và của xuyến phẳng $T^2$ là bao nhiêu?
2. Những $H$ nào trong không gian đường chéo $\mathfrak{a}$ cho $\mathcal{P}_3^1$ không chính quy?
3. Hạng của $\mathcal{P}_n$ là $n$. Nhân tử nào của @prop:rsym-spd-one tạo ra sự khác biệt với $\mathcal{P}_n^1$?
:::
