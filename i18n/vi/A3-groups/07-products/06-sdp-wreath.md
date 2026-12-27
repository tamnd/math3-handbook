---
title: Tích vòng hoa
source: content/A3-groups/07-products/06-sdp-wreath.md
source_hash: "408653f9"
translator: agent
reviewed_by: ""
---

Lấy $n$ bản sao của một nhóm $G$ và cho một nhóm $H$ các hoán vị xáo trộn các bản sao đó. Kết quả là một tích nửa trực tiếp có một nhóm con chuẩn tắc lớn $G^n$, gọi là tích vòng hoa. Nó mô tả các phép đối xứng của hình lập phương trong mọi số chiều, các vị trí của khối Rubik, và các nhóm con Sylow của các nhóm đối xứng.

## Định nghĩa

Cho $G$ là một nhóm, và cho $H$ là một nhóm con của $S_n$. Viết $G^n = G \times \dots \times G$ cho tích trực tiếp của $n$ bản sao của $G$, với các phần tử $g = (g_1, \dots, g_n)$. Với $\sigma \in H$, cho $\varphi_\sigma$ di chuyển các tọa độ theo $\sigma$:
$$ \varphi_\sigma(g_1, \dots, g_n) = (g_{\sigma^{-1}(1)}, \dots, g_{\sigma^{-1}(n)}) . $$ {#eq:sdp-shuffle}
Thành phần ở vị trí $i$ chuyển đến vị trí $\sigma(i)$. Ánh xạ $\varphi_\sigma$ là một tự đẳng cấu của $G^n$, vì phép nhân trong $G^n$ được lấy theo từng vị trí. Với $\sigma, \tau \in H$, thành phần của $\varphi_\sigma(\varphi_\tau(g))$ ở vị trí $i$ là thành phần của $\varphi_\tau(g)$ ở vị trí $\sigma^{-1}(i)$, tức là $g_{\tau^{-1}(\sigma^{-1}(i))} = g_{(\sigma\tau)^{-1}(i)}$. Vậy $\varphi_\sigma \circ \varphi_\tau = \varphi_{\sigma\tau}$, và $\varphi$ là một đồng cấu từ $H$ vào $\operatorname{Aut}(G^n)$.

::: definition def:sdp-wreath (Tích vòng hoa)
Cho $G$ là một nhóm và cho $H \leq S_n$. **Tích vòng hoa** của $G$ bởi $H$ là tích nửa trực tiếp
$$ G \wr H = G^n \rtimes_\varphi H , $$
với $\varphi$ cho bởi @eq:sdp-shuffle.
:::

::: lean def:sdp-wreath
:::

Theo @thm:sdp-semidirect-group, $G \wr H$ là một nhóm cấp $|G|^n \, |H|$, và $G^n$ là một nhóm con chuẩn tắc với phần bù $H$. Phép nhân của nó là
$$ (g, \sigma)(g', \tau) = (g \, \varphi_\sigma(g'), \ \sigma\tau) . $$
Hãy đọc $(g, \sigma)$ như một công thức: trước hết di chuyển $n$ bản sao theo $\sigma$, rồi tác động lên bản sao ở vị trí $i$ bởi $g_i$. Nếu $G$ tác động lên một tập $X$, thì $G \wr H$ tác động lên $n$ bản sao của $X$ theo cách này. Trong @exr:sdp-wreath-action, bạn kiểm tra rằng quy tắc này là một tác động.

## Hoán vị có dấu

Một ma trận hoán vị có dấu là một ma trận $n \times n$ có đúng một phần tử $\pm 1$ trên mỗi hàng và mỗi cột, và $0$ ở những chỗ còn lại. Một ma trận như vậy biến mỗi vectơ đơn vị $e_i$ thành $\pm e_j$. Các ma trận hoán vị có dấu lập thành một nhóm $B_n$, **nhóm siêu bát diện**. Với $n = 2$ có 8 ma trận như vậy, được vẽ trong @fig:sdp-signed-permutations.

::: figure fig:sdp-signed-permutations {fig=a3-sdp-signed-permutations width=0.95}
Tám ma trận hoán vị có dấu với $n = 2$, mỗi ma trận được vẽ bằng ảnh của $e_1$, nét liền, và của $e_2$, nét đứt. Hàng trên giữ nguyên các trục và đổi dấu; hàng dưới đổi chỗ hai trục. Đó là 8 phép đối xứng của hình vuông.
:::

::: proposition prop:sdp-hyperoctahedral-order (Các phép đối xứng của hình lập phương) {lean="none: Lean chỉ chứng minh cấp 2^n n! của B_n, một bước của mệnh đề. Các phép đối xứng của hình lập phương và tích bện chưa được hình thức hóa"}
Cho $C = [-1, 1]^n$ là hình lập phương trong $\mathbb{R}^n$.

1. Một ma trận trực giao $A$ thỏa mãn $A(C) = C$ khi và chỉ khi $A \in B_n$.
2. $B_n \cong \mathbb{Z}/2 \wr S_n$, nên $|B_n| = 2^n \, n!$.
:::

::: proof
1. Một ma trận hoán vị có dấu hoán vị các tọa độ của một vectơ và đổi dấu một số tọa độ. Vậy nó trực giao và biến $C$ lên $C$. Ngược lại, cho $A$ trực giao với $A(C) = C$, và cho $a = A e_i$ là một cột của $A$. Vì $A^{-1} = A^{\mathsf{T}}$ cũng biến $C$ lên $C$, với mọi $x \in C$ ta có
$$ |\langle a, x \rangle| = |\langle e_i, A^{\mathsf{T}} x \rangle| \leq 1 . $$
Lấy $x$ với $x_j = 1$ khi $a_j \geq 0$ và $x_j = -1$ khi $a_j < 0$. Khi đó $\langle a, x \rangle = \sum_j |a_j| \leq 1$. Vậy mỗi $|a_j| \leq 1$, do đó $a_j^2 \leq |a_j|$, và
$$ 1 = \sum_j a_j^2 \leq \sum_j |a_j| \leq 1 . $$
Dấu bằng xảy ra ở mọi chỗ, nên $a_j^2 = |a_j|$ với mỗi $j$, và mỗi $a_j$ bằng $0$ hoặc $\pm 1$. Một vectơ đơn vị có dạng này là $\pm e_j$. Vậy mỗi cột của $A$ là $\pm e_j$ với một $j$ nào đó, và các cột khác nhau vì $A$ khả nghịch. Do đó $A \in B_n$.
2. Cho $N$ là tập các ma trận đường chéo với các phần tử $\pm 1$, một nhóm đẳng cấu với $(\mathbb{Z}/2)^n$, và cho $P$ là tập các ma trận hoán vị $P_\sigma e_i = e_{\sigma(i)}$, một nhóm đẳng cấu với $S_n$. Một ma trận trong $B_n$ là $D P_\sigma$ theo đúng một cách: $\sigma$ ghi lại vị trí của các phần tử $\pm 1$, và $D$ ghi lại dấu của chúng. Vậy $B_n = NP$ và $N \cap P = \{I\}$. Với $D = \operatorname{diag}(d_1, \dots, d_n)$,
$$ P_\sigma D P_\sigma^{-1} e_{\sigma(i)} = P_\sigma D e_i = d_i \, e_{\sigma(i)} , $$
nên $P_\sigma D P_\sigma^{-1}$ là ma trận đường chéo có $d_{\sigma^{-1}(j)}$ ở vị trí $j$. Do đó $N$ chuẩn tắc trong $B_n$, và phép liên hợp bởi $P_\sigma$ là phép xáo trộn @eq:sdp-shuffle. Theo @thm:sdp-internal-semidirect, $B_n \cong (\mathbb{Z}/2)^n \rtimes_\varphi S_n = \mathbb{Z}/2 \wr S_n$.
:::

Với $n = 2$ ta có $|B_2| = 8$, và $B_2$ là nhóm nhị diện $D_4$ của hình vuông. Với $n = 3$ ta được 48 phép đối xứng của hình lập phương, gồm cả phép quay và phép phản xạ. Các phép quay là 24 ma trận trong $B_3$ có định thức 1. Tên gọi siêu bát diện đến từ đa diện chéo, bao lồi của các điểm $\pm e_i$, có cùng các phép đối xứng như hình lập phương; với $n = 3$ đó là hình bát diện đều.

Phép kiểm thử `TestHyperoctahedral` trong gói `products` viết các phần tử của $B_n$ thành các hoán vị của $2n$ điểm $\pm e_i$. Nó đưa các phần tử sinh $(e_i\ e_{i+1})(-e_i\ -e_{i+1})$ với $i < n$, và phép đổi dấu $(e_1\ -e_1)$, vào chương trình Schreier-Sims của @sec:alt-schreier-sims. Với $n \leq 6$ nó tìm được cấp $2^n n! = 2 \cdot 4 \cdot 6 \cdots 2n$.

## Nhóm con Sylow của các nhóm đối xứng

Nhóm $S_4$ có cấp $24 = 2^3 \cdot 3$, nên các 2-nhóm con Sylow của nó có cấp 8. Chia $\{1, 2, 3, 4\}$ thành các cặp $\{1, 2\}$ và $\{3, 4\}$. Các hoán vị giữ nguyên cách chia này được sinh bởi $(1\ 2)$ và $(3\ 4)$, tác động bên trong các cặp, và bởi $(1\ 3)(2\ 4)$, đổi chỗ hai cặp. Chúng lập thành nhóm
$$ \langle (1\ 2), (3\ 4) \rangle \rtimes \langle (1\ 3)(2\ 4) \rangle \cong \mathbb{Z}/2 \wr \mathbb{Z}/2 , $$
với $\mathbb{Z}/2 = S_2$ tác động lên hai vị trí. Nhóm này có cấp $2^2 \cdot 2 = 8$, nên nó là một 2-nhóm con Sylow của $S_4$, và nó đẳng cấu với $B_2 \cong D_4$. Đánh số các đỉnh của một hình vuông là $1, 3, 2, 4$ theo thứ tự đi quanh hình vuông: các phép đối xứng của hình vuông chính là 8 hoán vị này.

Cùng ý tưởng đó dùng được cho $S_{p^2}$. Chia $p^2$ điểm thành $p$ khối, mỗi khối $p$ điểm. Các $p$-chu trình bên trong các khối và một $p$-chu trình của các khối sinh ra $\mathbb{Z}/p \wr \mathbb{Z}/p$, có cấp $p^p \cdot p = p^{p+1}$. Lũy thừa lớn nhất của $p$ chia hết $(p^2)!$ là $p^{p+1}$, vì trong $1, \dots, p^2$ có $p$ bội của $p$ và một trong số đó là $p^2$. Vậy $\mathbb{Z}/p \wr \mathbb{Z}/p$ là một $p$-nhóm con Sylow của $S_{p^2}$. Kaloujnine [@kaloujnine1948] đã mô tả các $p$-nhóm con Sylow của $S_{p^k}$ như các tích vòng hoa lặp theo cùng cách này. @exr:sdp-sylow-symmetric xét $S_9$, và @exr:sdp-sylow-iterated xét $S_{p^k}$.

## Khối Rubik

Trong @sec:alt-puzzles, các nước đi của khối Rubik hoán vị 8 khối góc và 12 khối cạnh, và xoay chúng tại chỗ. Ghi lại một vị trí bằng bốn bộ dữ liệu. Với các khối góc, lấy hoán vị $\sigma \in S_8$ của chúng và các độ xoắn $t \in (\mathbb{Z}/3)^8$ của chúng tại vị trí mới. Với các khối cạnh, lấy hoán vị $\tau \in S_{12}$ của chúng và các độ lật $f \in (\mathbb{Z}/2)^{12}$. Với một cách chọn thích hợp một ô màu tham chiếu trên mỗi khối và tại mỗi vị trí, thực hiện nước đi này sau nước đi kia sẽ nhân các dữ liệu này như trong tích vòng hoa [@joyner2008]. Vậy nhóm Rubik $G$ là một nhóm con của
$$ W = (\mathbb{Z}/3 \wr S_8) \times (\mathbb{Z}/2 \wr S_{12}) , \qquad |W| = 3^8 \, 8! \cdot 2^{12} \, 12! . $$
Ở đây ta không kiểm tra cách chọn các ô màu tham chiếu. @fig:sdp-rubik-twists cho thấy các độ xoắn của khối góc với hai nước đi, theo một cách chọn như vậy. Một phép xoay mặt trên không làm xoắn khối góc nào, và một phép xoay mặt trước làm xoắn bốn khối góc phía trước lần lượt $1, 2, 1, 2$ phần ba vòng.

::: figure fig:sdp-rubik-twists {fig=a3-sdp-rubik-twists width=0.8}
Các độ xoắn của khối góc tạo bởi một phép xoay một phần tư vòng của một mặt. Trái: mặt trên xoay, và mọi độ xoắn của khối góc đều bằng $0$. Phải: mặt trước xoay, và bốn khối góc phía trước nhận các độ xoắn $1, 2, 1, 2$, đọc từ góc trên bên trái theo chiều kim đồng hồ. Tổng của chúng là $6$, chia hết cho 3.
:::

Tích vòng hoa giải thích ba bất biến của @sec:alt-puzzles. Ánh xạ $(t, \sigma) \mapsto t_1 + \dots + t_8$ là một đồng cấu từ $\mathbb{Z}/3 \wr S_8$ vào $\mathbb{Z}/3$. Trong tích $(t, \sigma)(t', \sigma') = (t + \varphi_\sigma(t'), \sigma\sigma')$, phép xáo trộn $\varphi_\sigma$ chỉ di chuyển các thành phần của $t'$. Vậy tổng các thành phần bằng tổng của $t$ cộng tổng của $t'$. Tương tự, tổng các độ lật là một đồng cấu từ $\mathbb{Z}/2 \wr S_{12}$ vào $\mathbb{Z}/2$. Cùng với dấu của $\sigma$ và $\tau$, ta được một đồng cấu
$$ \Theta \colon W \to \mathbb{Z}/3 \times \mathbb{Z}/2 \times \{\pm 1\}, \qquad \Theta(t, \sigma, f, \tau) = \Big(\sum_i t_i, \ \sum_j f_j, \ \operatorname{sgn} \sigma \operatorname{sgn} \tau\Big) . $$
Nó là toàn ánh, vì một lần xoắn, một lần lật và một lần đổi chỗ hai khối góc đạt tới ba thừa số. Theo định lý đẳng cấu thứ nhất (@thm:hom-first-isomorphism), hạt nhân $K$ của nó có chỉ số 12 trong $W$. Ba bất biến nói đúng rằng $\Theta$ tầm thường trên sáu phép xoay mặt, nên $G \leq K$. Trong @sec:alt-schreier-sims, máy tính đã tìm được $|G| = |W|/12 = |K|$. Do đó $G = K$. Một vị trí của khối Rubik đạt được khi và chỉ khi tổng các độ xoắn bằng $0$ modulo 3, tổng các độ lật bằng $0$ modulo 2, và hai hoán vị có cùng dấu. Nhóm $W$ là nhóm các vị trí bạn có được khi tháo khối Rubik ra rồi lắp lại, nên chỉ 1 trong 12 vị trí đó giải được bằng cách xoay các mặt.

::: check chk:sdp-wreath
1. Cấp của $S_3 \wr S_2$ là bao nhiêu, và cấp của $\mathbb{Z}/3 \wr S_8$ là bao nhiêu?
2. Ma trận hoán vị có dấu nào trong $B_2$ là phép quay hình vuông một phần tư vòng, và ma trận nào là phép phản xạ qua đường thẳng $y = x$?
3. Trong $\mathbb{Z}/2 \wr S_3$, tính $\big((1, 0, 0), (1\ 2\ 3)\big)\big((1, 1, 0), e\big)$.
:::
