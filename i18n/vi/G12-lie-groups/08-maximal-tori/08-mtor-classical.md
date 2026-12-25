---
title: "Các nhóm cổ điển và tập kỳ dị"
source: content/G12-lie-groups/08-maximal-tori/08-mtor-classical.md
source_hash: "3cd7c2cd"
translator: agent
reviewed_by: ""
---

## Năm họ

Ta cũng dùng ký hiệu $\theta_j$ cho hàm tuyến tính trên $i\mathfrak{t}$ có giá trị là góc thứ $j$ của các xuyến trong @ex:mtor-classical-tori. Vậy $e^{\theta_j}(t) = e^{i\theta_j}$.

::: proposition prop:mtor-classical (Các nghiệm và các nhóm Weyl của các nhóm cổ điển) {lean="none: phát biểu dùng các nghiệm của một nhóm Lie compact, mà thư viện này chưa định nghĩa"}
Cho $n \ge 1$, và cho $T$ như trong @ex:mtor-classical-tori. Các chỉ số $j, k$ chạy từ $1$ đến $n$.

| $G$ | $\dim T$ | Các nghiệm, với $j < k$ | $\lvert\Phi\rvert$ | $\lvert W\rvert$ | Tâm |
| --- | --- | --- | --- | --- | --- |
| $U(n)$ | $n$ | $\pm(\theta_j - \theta_k)$ | $n(n-1)$ | $n!$ | các vô hướng $zI$, $\lvert z\rvert = 1$ |
| $SU(n)$ | $n - 1$ | $\pm(\theta_j - \theta_k)$ | $n(n-1)$ | $n!$ | các $zI$ với $z^n = 1$ |
| $SO(2n+1)$ | $n$ | $\pm\theta_j \pm \theta_k$ và $\pm\theta_j$ | $2n^2$ | $2^nn!$ | $\{I\}$ |
| $Sp(n)$ | $n$ | $\pm\theta_j \pm \theta_k$ và $\pm2\theta_j$ | $2n^2$ | $2^nn!$ | $\{\pm I\}$ |
| $SO(2n)$ | $n$ | $\pm\theta_j \pm \theta_k$ | $2n(n-1)$ | $2^{n-1}n!$ | $\{\pm I\}$ với $n \ge 2$ |

$W$ tác động trên các góc bởi mọi hoán vị với $U(n)$ và $SU(n)$. Với $SO(2n+1)$ và $Sp(n)$, nó tác động bởi mọi hoán vị và mọi phép đổi dấu. Với $SO(2n)$, nó tác động bởi mọi hoán vị và mọi phép đổi một số chẵn dấu.
:::

::: proof
*Các nghiệm.* Với $U(n)$ và $SU(n)$, xem @ex:mtor-su3-roots. Với các nhóm khác, ta xét các trọng của $T$ trên không gian $V = \mathbb{C}^N$ mà các ma trận tác động trên đó. Ánh xạ $R(\theta)$ đưa $\mathbf{e}_1 - i\mathbf{e}_2$ đến $e^{i\theta}(\mathbf{e}_1 - i\mathbf{e}_2)$, và $\mathbf{e}_1 + i\mathbf{e}_2$ đến $e^{-i\theta}(\mathbf{e}_1 + i\mathbf{e}_2)$. Vậy các trọng trên $\mathbb{C}^{2n}$ là $\theta_1, -\theta_1, \dots, \theta_n, -\theta_n$ với $SO(2n)$, và với $SO(2n+1)$ trên $\mathbb{C}^{2n+1}$ còn có trọng $0$. Theo @eq:gliea-quaternionic, $Sp(n)$ tác động trên $\mathbb{C}^{2n}$, và $\operatorname{diag}(e^{i\theta_1}, \dots, e^{i\theta_n})$ trở thành ma trận đường chéo với các phần tử $e^{i\theta_j}$ và $e^{-i\theta_j}$. Vậy ở đây các trọng cũng là $\pm\theta_1, \dots, \pm\theta_n$.

Phức hóa của $\mathfrak{so}(N)$ là không gian các ma trận phức phản đối xứng. Với $u, v \in \mathbb{C}^N$, ma trận $uv^{\mathsf T} - vu^{\mathsf T}$ là phản đối xứng, và $g \in SO(N)$ đưa nó đến $(gu)(gv)^{\mathsf T} - (gv)(gu)^{\mathsf T}$ bằng phép liên hợp. Cho $u_1, \dots, u_N$ là một cơ sở gồm các vectơ trọng. Các ma trận $u_pu_q^{\mathsf T} - u_qu_p^{\mathsf T}$ với $p < q$ độc lập tuyến tính, và số các ma trận này là $\dim\mathfrak{so}(N)$. Vậy chúng là một cơ sở gồm các vectơ trọng, và các trọng của $\operatorname{Ad}$ là các tổng của các trọng của hai vectơ cơ sở khác nhau. Tổng $\theta_j + (-\theta_j) = 0$ xuất hiện $n$ lần. Các tổng khác là các nghiệm trong bảng.

Với $Sp(n)$, viết $J_0 = \begin{pmatrix} 0 & I \\ -I & 0 \end{pmatrix}$. Phức hóa của $\mathfrak{sp}(n)$ là đại số các $X \in M(2n, \mathbb{C})$ với $X^{\mathsf T}J_0 + J_0X = 0$, vì cùng với $X$ thì $X^*$ cũng thỏa mãn phương trình này. Nó nói rằng $XJ_0$ đối xứng. Với $g \in Sp(n)$ ta có $gJ_0g^{\mathsf T} = J_0$, nên $gXg^{-1}J_0 = g(XJ_0)g^{\mathsf T}$. Vậy các trọng là các trọng của các ma trận đối xứng với tác động $M \mapsto gMg^{\mathsf T}$. Các ma trận này có cơ sở $u_pu_q^{\mathsf T} + u_qu_p^{\mathsf T}$ với $p \le q$. Bây giờ một vectơ cơ sở có thể ghép cặp với chính nó, và điều này cho các nghiệm $\pm2\theta_j$.

*Các nhóm Weyl.* Theo @thm:mtor-weyl-roots, $W$ được sinh bởi các phép phản xạ $s_\alpha$. Dạng $-\operatorname{tr}(XY)$ cho một tích vô hướng trên $\mathfrak{g}$ mà $\operatorname{Ad}(G)$ giữ nguyên, và trên $i\mathfrak{t}$ nó là $\sum \theta_j\theta'_j$, sai khác một thừa số. Vậy $s_\alpha$ là phép phản xạ thông thường qua siêu phẳng $\alpha = 0$. Với $\theta_j - \theta_k$, nó đổi chỗ hai góc. Với $\theta_j + \theta_k$, nó đổi chỗ chúng và đổi cả hai dấu. Với $\theta_j$ và với $2\theta_j$, nó đổi dấu một góc. Các phép đổi chỗ sinh ra mọi hoán vị. Cùng với một phép đổi một dấu, chúng sinh ra mọi phép đổi dấu, và cùng với một phép đổi hai dấu, chúng sinh ra các phép đổi một số chẵn dấu. Điều này cho các nhóm trong bảng. Cấp của chúng là $n!$, $2^nn!$ và $2^{n-1}n!$. Với $U(1)$, $SU(1)$ và $SO(2)$ không có nghiệm nào, và $W$ tầm thường.

*Các tâm.* Dùng @eq:mtor-center-roots. Với $U(n)$ và $SU(n)$, mọi $e^{i\theta_j}$ bằng nhau. Với $SO(2n+1)$, mọi $e^{i\theta_j}$ là $1$. Với $Sp(n)$ ta có $e^{2i\theta_j} = 1$ và $e^{i\theta_j} = e^{i\theta_k}$. Với $SO(2n)$, trong đó $n \ge 2$, ta có $e^{i\theta_j} = e^{i\theta_k} = e^{-i\theta_k}$, nên mọi $e^{i\theta_j}$ là cùng một số $1$ hoặc $-1$.
:::

Các nhóm $SO(2n+1)$ và $Sp(n)$ có cùng số chiều, cùng hạng và các nhóm Weyl đẳng cấu. Với $n \ge 2$, các nghiệm của chúng khác nhau: các nghiệm chỉ chứa một góc là nghiệm ngắn với $SO(2n+1)$ và là nghiệm dài với $Sp(n)$. Với $n = 2$, cả hai tập nghiệm là một hình vuông với các đỉnh và các trung điểm của các cạnh của nó. Một phép xoay góc $45^\circ$ và một phép vị tự tỉ số $\sqrt2$ đưa các nghiệm của $SO(5)$ đến các nghiệm của $Sp(2)$. Nhóm $SO(2)$ là một xuyến, và tâm của nó là cả nhóm.

## Các phần tử chính quy và kỳ dị

::: definition def:mtor-regular (Phần tử chính quy)
Cho $G$ là một nhóm Lie compact liên thông. Một **phần tử chính quy của nhóm compact** $G$ là một phần tử nằm trong đúng một xuyến tối đại của $G$. Các phần tử khác là [kỳ dị]{.idx}.
:::

::: lean def:mtor-regular
:::

::: lemma lem:mtor-regular (Các phần tử chính quy của một xuyến) {lean="none: phát biểu dùng các nghiệm của một nhóm Lie compact, mà thư viện này chưa định nghĩa"}
Với $x \in T$, các điều sau tương đương: $x$ chính quy; $e^\alpha(x) \ne 1$ với mọi $\alpha \in \Phi$; thành phần đơn vị của $Z_G(x)$ là $T$.
:::

::: proof
Cho $K$ là thành phần đơn vị của $Z_G(x)$. Theo @cor:gsub-centralizer, đại số Lie của $Z_G(x)$ gồm các $X$ với $\operatorname{Ad}(x)X = X$. Theo @eq:mtor-root-spaces, phức hóa của nó là tổng của $\mathfrak{t}_{\mathbb{C}}$ và các $\mathfrak{g}_\alpha$ với $e^\alpha(x) = 1$. Vì $T \subseteq K$, mệnh đề thứ hai và mệnh đề thứ ba tương đương. Một xuyến tối đại của $G$ chứa $x$ nằm trong $K$, và nó là một xuyến tối đại của $K$. Nếu $K = T$ thì chỉ có một xuyến như vậy. Bây giờ cho $x$ chính quy. Mỗi liên hợp $hTh^{-1}$ với $h \in K$ chứa $x$, nên nó là $T$. Theo @thm:mtor-conjugacy, các liên hợp này lấp đầy $K$. Vậy $K = T$.
:::

::: pitfall pit:mtor-regular (Chính quy không có nghĩa là tâm hóa tử là $T$)
Phép xoay góc $180^\circ$ quanh trục $z$ trong $SO(3)$ là chính quy, vì nó chỉ nằm trong một xuyến tối đại. Tâm hóa tử của nó có hai thành phần (@ex:mtor-centralizer-so3). Nói chung $W$ có thể có các phần tử $w \ne e$ giữ cố định một phần tử chính quy $x$ của $T$. Nhưng không $w \ne e$ nào giữ cố định một vectơ $H \in i\mathfrak{t}$ với $\alpha(H) \ne 0$ với mọi $\alpha$, theo chứng minh của @thm:mtor-weyl-roots.
:::

::: proposition prop:mtor-singular-codimension (Tập kỳ dị có đối chiều ít nhất 3) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $G$ là một nhóm Lie compact liên thông. Tập các phần tử kỳ dị là một hợp hữu hạn các ảnh của các đa tạp compact có số chiều $\dim G - 3$ dưới các ánh xạ trơn. Vậy nó đóng và có độ đo $0$. Nếu $G$ là một xuyến thì tập này rỗng.
:::

::: proof
Cho $r = \dim T$, và cho $\alpha \in \Phi$. Nhóm $U_\alpha = \{ t \in T : e^\alpha(t) = 1 \}$ đóng và có số chiều $r - 1$. Nó không nhất thiết liên thông. Thành phần đơn vị $S_\alpha$ của nó là một xuyến với đại số Lie $\{ H \in \mathfrak{t} : \alpha(H) = 0 \}$. Cho $K_\alpha = Z_G(S_\alpha)$. Theo @thm:mtor-centralizer, nó liên thông. Một nghiệm bằng $0$ trên đại số Lie của $S_\alpha$ khi và chỉ khi nó tỉ lệ với $\alpha$, và theo @prop:mtor-roots-a9, các nghiệm này là $\pm\alpha$. Vậy đại số Lie phức hóa của $K_\alpha$ là $\mathfrak{t}_{\mathbb{C}} \oplus \mathfrak{g}_\alpha \oplus \mathfrak{g}_{-\alpha}$, và $\dim K_\alpha = r + 2$.

Cho $s \in U_\alpha$. Khi đó $\operatorname{Ad}(s)$ là ánh xạ đồng nhất trên đại số Lie này. Vậy $s$ giao hoán với $\exp X$ với mọi $X$ trong đó, và do đó với nhóm liên thông $K_\alpha$ (@lem:lgp-generated). Vậy ánh xạ
$$ G/K_\alpha \times U_\alpha \to G , \qquad (gK_\alpha, s) \mapsto gsg^{-1} $$ {#eq:mtor-singular-map}
được định nghĩa tốt, và nó trơn. Không gian ở bên trái compact và có số chiều
$$ (\dim G - r - 2) + (r - 1) = \dim G - 3 . $$
Theo @thm:mtor-conjugacy, mỗi phần tử kỳ dị là $gsg^{-1}$ với $s \in T$, và $s$ cũng kỳ dị. Theo @lem:mtor-regular, $s \in U_\alpha$ với một $\alpha$ nào đó. Đảo lại, mọi điểm của các ảnh đều kỳ dị. Vậy tập kỳ dị là hợp của các ảnh với $\alpha \in \Phi$. Ảnh của các tập compact là đóng, và ảnh của một đa tạp có số chiều thấp hơn có độ đo $0$ (@prop:pou-mini-sard).
:::

::: example ex:mtor-singular (Hai tập kỳ dị)
*$SU(2)$.* Ở đây $\alpha = 2\theta$ và $U_\alpha = \{I, -I\}$. Nhóm $S_\alpha$ tầm thường và $K_\alpha = G$. Vậy tập kỳ dị gồm hai điểm $\pm I$, và $0 = 3 - 3$.

*$SU(3)$.* Với $\alpha = \theta_1 - \theta_2$, nhóm $U_\alpha$ gồm các ma trận $\operatorname{diag}(z, z, z^{-2})$. Nó là một đường tròn, và $K_\alpha \cong U(2)$. Không gian $G/K_\alpha$ là mặt phẳng xạ ảnh phức có số chiều $4$. Vậy các ma trận kỳ dị là các ma trận có ít nhất hai trị riêng bằng nhau, và chúng tạo thành một tập có số chiều $5 = 8 - 3$. Trong xuyến $T$, các phần tử kỳ dị tạo thành ba đường tròn (@fig:mtor-singular).
:::

::: figure fig:mtor-singular {fig=g12-mtor-singular width=0.95}
Bên trái: tập kỳ dị của $SU(2) = S^3$ có hai điểm, là các cực của phần của $S^3$ trong hình. Bên phải: xuyến tối đại của $SU(3)$ với các góc $\theta_1$ và $\theta_2$, được vẽ thành một hình vuông với các cạnh được dán với nhau. Ba đường cong là các phần tử kỳ dị $\theta_1 = \theta_2$, $\theta_2 = \theta_3$ và $\theta_1 = \theta_3$. Chúng gặp nhau tại ba phần tử của tâm.
:::

Đối chiều $3$ là quan trọng. Một tập có đối chiều $2$ có thể cản một vòng co về một điểm, như một đường thẳng trong $\mathbb{R}^3$. Một tập có đối chiều $3$ thì không thể. Vì vậy tập các phần tử chính quy có cùng nhóm cơ bản với $G$.

::: check chk:mtor-classical
1. Phần tử nào trong các phần tử $R(\pi, 0)$ và $R(\pi, \frac\pi2)$ của $SO(5)$ là chính quy?
2. Tìm $S_\alpha$, $U_\alpha$ và $K_\alpha$ với $SO(3)$, và tập kỳ dị.
3. So sánh $\dim G$ và $|W|$ với $SO(5)$ và $Sp(2)$. Cột nào của bảng cho thấy hai nhóm này không đẳng cấu?
:::
