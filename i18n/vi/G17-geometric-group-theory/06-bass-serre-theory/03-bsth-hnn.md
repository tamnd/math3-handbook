---
title: "Mở rộng HNN"
source: content/G17-geometric-group-theory/06-bass-serre-theory/03-bsth-hnn.md
source_hash: "89b1918b"
translator: agent
reviewed_by: ""
---

Lấy một không gian $X$ và gắn hai đầu của một hình trụ vào hai đường cong $\gamma$ và $\delta$ trong $X$ (@fig:bsth-hnn). Khi đó có một vòng mới $t$ chạy dọc theo hình trụ, và trong không gian mới, $t\gamma t^{-1}$ đồng luân với $\delta$.

::: figure fig:bsth-hnn {fig=g17-bsth-hnn width=0.95}
Bên trái: một không gian $X$ và một hình trụ nối hai đường cong $\gamma$ và $\delta$. Bên phải: một phần của một không gian phủ trong đó các hình trụ được trải ra. Mỗi bản sao của $X$ cho một đỉnh của một cây, và mỗi hình trụ cho một cạnh.
:::

::: definition def:bsth-hnn (Mở rộng HNN)
Cho $A$ là một nhóm, cho $C, D \leq A$ là các nhóm con, và cho $\varphi \colon C \to D$ là một đẳng cấu. **Mở rộng HNN** của $A$ bởi $\varphi$ là
$$ A *_\varphi = \langle A, t \mid t c t^{-1} = \varphi(c) \text{ với mọi } c \in C \rangle , $$
tức là thương của $A * \langle t \rangle$ theo bao đóng chuẩn tắc của các phần tử $tct^{-1}\varphi(c)^{-1}$. Nhóm $A$ là *nhóm cơ sở*, và $t$ là *chữ cái ổn định*.
:::

Với $A = \langle a \rangle \cong \mathbb{Z}$, $C = \langle a^m \rangle$, $D = \langle a^n \rangle$ và $\varphi(a^m) = a^n$, ta được nhóm $BS(m, n)$ của @def:wmet-bs. Với $C = D = 1$, ta được $A * \mathbb{Z}$. Với $C = D = A$, ta được một tích nửa trực tiếp của $A$ và $\mathbb{Z}$.

Tổng quát hơn, cho $\varphi_i \colon C_i \to D_i$ với $i \in I$ là các đẳng cấu giữa các nhóm con của $A$. Ta thêm một chữ cái ổn định $t_i$ cho mỗi $i$, với các quan hệ $t_ict_i^{-1} = \varphi_i(c)$ cho $c \in C_i$. Mục 6.4 cần điều này.

## Bổ đề Britton

Một phần tử của nhóm mới $G$ được cho bởi một từ
$$ w = g_0 \, t_{i_1}^{\varepsilon_1} \, g_1 \, t_{i_2}^{\varepsilon_2} \cdots t_{i_n}^{\varepsilon_n} \, g_n , \qquad g_k \in A, \quad \varepsilon_k = \pm 1 . $$ {#eq:bsth-word}
Một *chỗ kẹp (pinch)* trong $w$ là một đoạn $t_ict_i^{-1}$ với $c \in C_i$, hoặc $t_i^{-1}dt_i$ với $d \in D_i$. Ta có thể thay nó bằng $\varphi_i(c)$ hoặc bằng $\varphi_i^{-1}(d)$. Một từ không có chỗ kẹp là *rút gọn*.

::: theorem thm:bsth-britton (Bổ đề Britton) {lean="none: Mathlib has HNNExtension.ReducedWord; the tie is not made yet"}
Một từ như trong @eq:bsth-word với $n \geq 1$ và bằng $1$ trong $G$ thì chứa một chỗ kẹp. Nếu một từ rút gọn bằng một từ rút gọn khác trong $G$, thì cả hai có cùng số chữ cái ổn định. Ánh xạ $A \to G$ là đơn ánh.
:::

::: proof
Một lần nữa, $G$ tác động từ bên phải lên các dạng chuẩn tắc.

*Các dạng chuẩn tắc.* Với mỗi $i$, chọn một tập đại diện $R_{C_i}$ của các lớp kề $aC_i$ trong $A$, và một tập đại diện $R_{D_i}$ của các lớp kề $aD_i$. Mỗi tập phải chứa $1$. Một dạng chuẩn tắc là một từ
$$ x_1t_{i_1}^{\varepsilon_1}x_2t_{i_2}^{\varepsilon_2} \cdots x_nt_{i_n}^{\varepsilon_n} \alpha , \qquad \alpha \in A , $$
không chứa đoạn $t_i1t_i^{-1}$ hoặc $t_i^{-1}1t_i$ nào, trong đó $x_k \in R_{D_i}$ nếu $t_{i_k}^{\varepsilon_k} = t_i$, và $x_k \in R_{C_i}$ nếu $t_{i_k}^{\varepsilon_k} = t_i^{-1}$. Gọi $\Omega$ là tập các từ này.

*Tác động.* Một phần tử $a \in A$ đổi $\alpha$ thành $\alpha a$. Để nhân với $t_i$, viết $\alpha = xd$ với $x \in R_{D_i}$ và $d \in D_i$. Trong $G$, ta có $xdt_i = xt_i\varphi_i^{-1}(d)$. Vậy ta thay $\alpha$ bằng $xt_i\varphi_i^{-1}(d)$, trừ khi $x = 1$ và chữ cái đứng trước $\alpha$ là $t_i^{-1}$. Trong trường hợp này, phần cuối của từ là $x_nt_i^{-1}d$, và ta thay nó bằng $x_n\varphi_i^{-1}(d)$. Với $t_i^{-1}$, ta làm tương tự, với $\alpha = xc$, $x \in R_{C_i}$, $c \in C_i$ và $\varphi_i$ thay cho $\varphi_i^{-1}$.

*Các ánh xạ nghịch đảo.* Ta áp dụng $t_i$ rồi $t_i^{-1}$. Trong trường hợp thứ nhất, từ bây giờ kết thúc bằng $xt_i\varphi_i^{-1}(d)$. Đây là trường hợp ngoại lệ với $t_i^{-1}$, và ta lại được $xd = \alpha$. Trong trường hợp ngoại lệ, phần tử cuối cùng mới là $x_n\varphi_i^{-1}(d)$ với $x_n \in R_{C_i}$. Nếu $x_n = 1$, thì chữ cái đứng trước nó không phải là $t_i$, vì từ cũ là một dạng chuẩn tắc. Vậy $t_i^{-1}$ cho $x_nt_i^{-1}d$, tức là từ cũ. Thứ tự kia cũng tương tự. Vậy $t_i$ tác động như một song ánh.

*Các quan hệ.* Cho $c \in C_i$. Trước hết nhân với $\varphi_i(c)$, rồi nhân với $t_i$. Phần tử $\alpha = xd$ trở thành $xd\varphi_i(c)$, với cùng $x$. Vậy kết quả giống như với $t_i$, nhưng với $\varphi_i^{-1}(d)c$ thay cho $\varphi_i^{-1}(d)$. Đây cũng là kết quả của $t_i$ rồi $c$. Vậy $G$ tác động lên $\Omega$.

*Kết luận.* Một dạng chuẩn tắc tác động lên từ rỗng $1 \in \Omega$ cho chính nó. Vậy các dạng chuẩn tắc khác nhau là các phần tử khác nhau của $G$, và $A \to G$ là đơn ánh. Bây giờ cho $w$ là một từ rút gọn. Bắt đầu từ bên trái, ta viết $g_0t_{i_1}^{\varepsilon_1} = x_1t_{i_1}^{\varepsilon_1}h$ và thay $g_1$ bằng $hg_1$, và cứ thế tiếp tục. Ở đây $h \in C_i$ nếu $t_{i_1}^{\varepsilon_1} = t_i$, và $h \in D_i$ nếu nó là $t_i^{-1}$. Vậy $hg_1$ nằm trong nhóm này khi và chỉ khi $g_1$ nằm trong đó, và không có chỗ kẹp nào xuất hiện. Do đó dạng chuẩn tắc của $w$ có $n$ chữ cái ổn định. Với $n \geq 1$, nó khác $1$.
:::

Khẳng định đầu tiên là **bổ đề Britton**. Nó quyết định một từ có bằng $1$ hay không: bỏ các chỗ kẹp chừng nào từ vẫn còn chỗ kẹp. Việc này cần một phép thử để biết một phần tử có thuộc $C_i$ và có thuộc $D_i$ hay không.

::: example ex:bsth-not-one (Một từ trong BS(2, 3))
Cho $w = tat^{-1}\,a\,ta^{-1}t^{-1}\,a^{-1}$ trong $BS(2, 3)$, trong đó $C = \langle a^2 \rangle$ và $D = \langle a^3 \rangle$. Một chỗ kẹp sẽ cần $a^{\pm 1} \in C$ hoặc $a \in D$. Cả hai điều đều sai, nên $w$ là rút gọn, và $w \neq 1$.
:::

Bây giờ ta có thể hoàn tất một ví dụ của Chương 1.

::: proposition prop:bsth-not-hopfian (Nhóm BS(2, 3) không phải là nhóm Hopfian) {lean="none: no Mathlib theorem about these groups"}
Ánh xạ $a \mapsto a^2$, $t \mapsto t$ cho một đồng cấu toàn ánh nhưng không đơn ánh từ $BS(2, 3)$ đến chính nó. Vậy $BS(2, 3)$ không phải là nhóm Hopfian và không hữu hạn thặng dư.
:::

::: proof
Quan hệ được bảo toàn, vì $ta^4t^{-1} = a^6$. Ảnh chứa $t$, $a^2$ và $ta^2t^{-1} = a^3$, nên nó cũng chứa $a$. Từ $w = [tat^{-1}, a]$ của @ex:bsth-not-one được đưa đến $[ta^2t^{-1}, a^2] = [a^3, a^2] = 1$, nhưng $w \neq 1$. Một nhóm hữu hạn sinh và hữu hạn thặng dư là nhóm Hopfian theo @thm:wmet-malcev.
:::

::: example ex:bsth-lamplighter (Nhóm người thắp đèn không có trình bày hữu hạn)
Đặt $a_i = t^iat^{-i}$. Nhóm $L_2$ có các phần tử sinh $a, t$ và các từ quan hệ $a^2$ và $[a_i, a_j]$ (@def:wmet-lamplighter). Giả sử $L_2$ có trình bày hữu hạn. Theo @prop:wmet-fp-generators, chỉ cần hữu hạn từ quan hệ trong số này là đủ. Vậy có $N \geq 1$ sao cho $L_2$ là nhóm $G_N$ với các từ quan hệ $a^2$ và $[a_i, a_j]$ với $|i - j| \leq N$.

Gọi $B$ là nhóm $(\mathbb{Z}/2)^{N+1}$ với cơ sở $a_0, \dots, a_N$, và đặt $\varphi(a_i) = a_{i+1}$ với $i < N$. Đây là một đẳng cấu từ $C = \langle a_0, \dots, a_{N-1} \rangle$ đến $D = \langle a_1, \dots, a_N \rangle$. Mở rộng HNN $B *_\varphi$ là $G_N$, vì trong đó $a_i = t^ia_0t^{-i}$ với $i \leq N$. Trong $L_2$, phần tử $a_{N+1} = ta_Nt^{-1}$ giao hoán với $a_0$. Nhưng từ $[a_{N+1}, a_0] = ta_Nt^{-1} \, a_0 \, ta_Nt^{-1} \, a_0$ là rút gọn trong $B *_\varphi$, vì $a_N \notin C$ và $a_0 \notin D$. Vậy nó khác $1$, mâu thuẫn.
:::

## Cây

Gọi $T$ là đồ thị có các đỉnh là các lớp kề $gA$ và có các cạnh là các lớp kề $gD$, trong đó $gD$ bắt đầu tại $gA$ và kết thúc tại $gtA$. Nhóm $A *_\varphi$ tác động lên $T$ từ bên trái, và đồ thị thương là một khuyên. Các cạnh bắt đầu tại $A$ là các lớp kề $aD$ với $a \in A$. Các cạnh kết thúc tại $A$ là các lớp kề $at^{-1}D$, và chúng chỉ phụ thuộc vào $aC$. Một từ như trong @eq:bsth-word là một đường đi từ $A$ trong đồ thị này, và đường đi quay lại đúng tại các chỗ kẹp. Vậy @thm:bsth-britton nói rằng $T$ là một cây. @thm:bsth-graph-tree ở dưới cho các chi tiết với mọi đồ thị các nhóm.

::: example ex:bsth-bs-tree (Cây của các nhóm Baumslag-Solitar)
Tại mỗi đỉnh, cây của $BS(m, n)$ có $|n|$ cạnh bắt đầu và $|m|$ cạnh kết thúc. Từ của @ex:bsth-not-one chạy qua $4$ cạnh của cây của $BS(2, 3)$ và không bao giờ quay lại (@fig:bsth-britton).

Với $BS(1, 2)$, bậc là $3$, và có đúng một cạnh kết thúc tại mỗi đỉnh. Vậy một đường đi rút gọn trước hết chạy theo chiều ngược rồi mới chạy theo chiều xuôi, và các tia theo chiều ngược từ hai đỉnh bất kỳ gặp nhau. Tất cả các tia này thuộc về cùng một đầu của $T$. Nhóm cố định đầu này, và nó không cố định đỉnh nào.
:::

::: figure fig:bsth-britton {fig=g17-bsth-britton width=0.95}
Cây của $BS(2, 3)$ ở gần đỉnh $A = \langle a \rangle$. Có ba mũi tên bắt đầu tại mỗi đỉnh, và hai mũi tên kết thúc tại đó. Đường đi đậm ứng với từ $tat^{-1}ata^{-1}t^{-1}a^{-1}$.
:::

::: example ex:bsth-surface-handle (Một đường cong không chia mặt thành hai phần)
Cắt mặt $M_2$ dọc theo đường cong $a$ của @fig:bsth-surface. Quan hệ $[a, b][c, d] = 1$ nói rằng $bab^{-1} = [c, d]a$. Vậy $\pi_1(M_2)$ là mở rộng HNN của nhóm tự do $F(a, c, d)$ với chữ cái ổn định $b$, $C = \langle a \rangle$ và $D = \langle [c, d]a \rangle$. Các đường tròn biên của mặt đã cắt là $a$ và $[c, d]a$.
:::

::: check chk:bsth-hnn
1. Từ $t^{-1}a^2ta^{-1}$ có rút gọn trong $BS(2, 3)$ không? Nó có bằng $1$ không? Còn $ta^2t^{-1}a^{-3}$ thì sao?
2. Mô tả cây của mở rộng HNN $\mathbb{Z}^2 = \langle a \rangle *_{\mathrm{id}}$ với $C = D = \langle a \rangle$.
3. Cây của nhóm $G_N$ trong @ex:bsth-lamplighter có các bậc nào?
:::
