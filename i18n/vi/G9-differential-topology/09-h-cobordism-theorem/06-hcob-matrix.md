---
title: "Ma trận"
source: content/G9-differential-topology/09-h-cobordism-theorem/06-hcob-matrix.md
source_hash: "0c563578"
translator: agent
reviewed_by: ""
---

Định lý khử thứ hai cần một số $\pm 1$ trong ma trận, với một quai ứng với hàng và một quai ứng với cột. Nói chung, các số này lớn hơn. Nhưng ma trận phụ thuộc vào các quai, và các phép trượt làm thay đổi ma trận. Ta có thể đi được bao xa bằng các phép trượt?

## Mỗi cơ sở đều đến từ các quai

Gọi các $\lambda$-quai là $h_1, \dots, h_c$. Một phép trượt của $h_i$ qua $h_j$ với dấu $m = \pm 1$ thay phần tử cơ sở $e_i$ của $C_\lambda$ bằng $e_i + m e_j$ (@prop:hndl-slide). @fig:hcob-basis cho thấy mặt cầu dán của $h_i$ đi qua mặt cầu dán kia như thế nào. Một định hướng mới của lõi của $h_i$ thay $e_i$ bằng $-e_i$. Bằng hai phép biến đổi này, ta đạt được mọi cơ sở.

::: figure fig:hcob-basis {fig=g9-hcob-basis width=1.0}
Một phép trượt đổi cơ sở. (a) Các mặt cầu dán $S_1$ và $S_2$ của hai quai trong một mức. (b) Mặt cầu thứ nhất di chuyển qua quai thứ hai. Mặt cầu mới $S_1'$ là $S_1$ được nối bằng một ống mảnh với một bản sao song song của $S_2$. Trong đồng điều, lớp của nó là $[S_1] + [S_2]$.
:::

::: lemma lem:hcob-elementary (Các ma trận sơ cấp là đủ) {lean="none: Mathlib có phép đưa về ma trận đường chéo bằng các ma trận sơ cấp (transvection) cho các trường, không có cho các số nguyên"}
Cho $P$ là một ma trận nguyên $c \times c$ có định thức $\pm 1$. Khi đó $P$ là tích của các ma trận $I \pm E_{ji}$ với $i \neq j$ và, nếu $\det P = -1$, của một ma trận đường chéo có một phần tử $-1$ và mọi phần tử khác trên đường chéo bằng $1$.
:::

::: proof
Nhân $P$ từ bên phải với $I + m E_{ji}$ có nghĩa là cộng $m$ lần cột $j$ vào cột $i$. Ta chứng tỏ rằng các bước như thế biến $P$ thành một ma trận đường chéo có các phần tử $1, \dots, 1, \det P$. Ma trận nghịch đảo của $I + m E_{ji}$ là $I - m E_{ji}$, nên điều này chứng minh khẳng định.

Cho $c \geq 2$. Hãy nhìn hàng thứ nhất. Chừng nào hàng này còn có hai phần tử khác $0$, hãy lấy cột có giá trị tuyệt đối nhỏ hơn và trừ cột đó vào cột kia, hoặc cộng cột đó vào cột kia, sao cho giá trị tuyệt đối lớn hơn giảm đi. Quá trình này kết thúc với một phần tử $g \neq 0$. Số $g$ là một ước của $\det P$, nên $g = \pm 1$. Nếu $g$ nằm ở cột $j \neq 1$, hãy cộng $g$ lần cột $j$ vào cột $1$. Nếu $g$ nằm ở cột $1$ và $g = -1$, trước hết hãy trừ cột $1$ vào cột $2$, rồi cộng cột $2$ vào cột $1$ hai lần. Trong cả hai trường hợp, phần tử đầu tiên của hàng bây giờ bằng $1$. Bằng cột $1$, ta làm cho các phần tử khác của hàng bằng $0$.

Hàng thứ nhất là $(1, 0, \dots, 0)$. Các cột $2, \dots, c$ bỏ đi hàng thứ nhất tạo thành một ma trận có cùng định thức. Theo giả thiết quy nạp, các bước với các cột này đưa ma trận đó về dạng đường chéo. Cuối cùng, ta trừ các bội của các cột $2, \dots, c$ vào cột $1$ cho đến khi các phần tử ở dưới số $1$ đầu tiên bằng $0$.
:::

::: theorem thm:hcob-basis (Mỗi cơ sở đều đến từ các quai) {lean="none: Mathlib không có phân tích quai"}
Cho $W$ là một $n$-đa tạp compact với $\partial W = V \sqcup V'$, trong đó $V$ liên thông và khác rỗng. Lấy một phân tích quai xếp thứ tự tương đối với $V$ trong đó mọi chỉ số nằm giữa $2$ và $n - 2$. Cho $\lambda$ là một trong các chỉ số này, $c$ là số các $\lambda$-quai, và $P$ là một ma trận nguyên $c \times c$ với $\det P = \pm 1$. Khi đó $W$ có một phân tích xếp thứ tự tương đối với $V$ có cùng các số quai và có các ma trận
$$ D_\lambda' = D_\lambda P , \qquad D_{\lambda+1}' = P^{-1} D_{\lambda+1} , $$ {#eq:hcob-basis}
và mọi ma trận khác vẫn như cũ.
:::

::: proof
*Các mức liên thông.* Giả sử một quai chỉ số $\mu$ với $2 \leq \mu \leq n - 2$ được gắn vào một mức liên thông $N$ dọc theo mặt cầu $S$. Đối chiều của $S$ trong $N$ là $n - \mu \geq 2$. Vậy $N \setminus S$ liên thông, theo phần 1 của @prop:trnv-complement. Theo @eq:hcob-complements, nó vi phôi với $N' \setminus B$. Mặt cầu đai $B$ có đối chiều $\mu \geq 2$, nên $N' \setminus B$ trù mật trong $N'$, và $N'$ liên thông. Vì $V$ liên thông, mọi mức đều liên thông.

*Các phép biến đổi.* Theo phần 3 của @prop:hndl-slide, với mỗi cặp $i \neq j$ và với mỗi dấu $m$, có một phép trượt của $h_i$ qua $h_j$. Theo phần 2, nó đổi các ma trận như trong @eq:hcob-basis, với $I + mE_{ji}$ thay cho $P$. Một định hướng mới của lõi của $h_i$ đổi dấu cột $i$ của $D_\lambda$ và hàng $i$ của $D_{\lambda+1}$. Đây là @eq:hcob-basis cho ma trận đường chéo có $-1$ ở vị trí $i$.

*Tích.* Viết $P = P_1 P_2 \cdots P_m$ như trong @lem:hcob-elementary, và làm các phép biến đổi theo thứ tự này. Ma trận $D_\lambda$ trở thành $D_\lambda P_1 P_2 \cdots P_m = D_\lambda P$, và $D_{\lambda+1}$ trở thành $P_m^{-1} \cdots P_1^{-1} D_{\lambda+1} = P^{-1} D_{\lambda+1}$.
:::

::: example ex:hcob-two-slides (Hai phép trượt)
Giả sử hai $\lambda$-quai $g_1$, $g_2$ và hai $(\lambda+1)$-quai $h_1$, $h_2$ có ma trận $D_{\lambda+1}$ ở bên trái:
$$ \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix} \longrightarrow \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} \longrightarrow \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} . $$ {#eq:hcob-two-slides}
Trước hết $h_1$ trượt qua $h_2$ với dấu $-1$: cột $1$ trở thành cột $1$ trừ cột $2$. Sau đó $h_2$ trượt qua $h_1$ với dấu $-1$. Bây giờ $h_1$ chạy qua $g_1$ một lần và chạy qua $g_2$ tổng cộng $0$ lần, đếm có kèm dấu.
:::

::: example ex:hcob-matrix-two (Ma trận (2))
Giả sử $W$ có một $\lambda$-quai và một $(\lambda+1)$-quai với $D_{\lambda+1} = (2)$. Các ma trận nguyên $1 \times 1$ có định thức $\pm 1$ là $(1)$ và $(-1)$. Vậy ta chỉ được $(2)$ và $(-2)$. Thêm trước các cặp chuẩn cũng không giúp được gì. Thật vậy, đối hạt nhân của $D_{\lambda+1}$ là $H_\lambda(W, V) = \mathbb{Z}/2$, và không phân tích nào của $W$ có thể thay đổi nhóm này. Một hình trụ có đồng điều tương đối bằng $0$, nên $W$ không phải là hình trụ.
:::

## Kết thúc chứng minh

Bây giờ mọi phần đã sẵn sàng. Kết quả @thm:hcob-h-cobordism có các giả thiết là $W$, $V$ và $V'$ đơn liên, $H_*(W, V) = 0$, và $n \geq 6$.

::: proof (Chứng minh định lý h-cobordism)
*Kế hoạch.* Các quai mất đi theo thứ tự của chỉ số, từ phía dưới. Hai chỉ số cuối cùng $n - 3$ và $n - 2$ nằm ngoài phạm vi của @thm:hcob-second-cancellation. Với hai chỉ số này, ta lật ngược $W$. Xem @fig:hcob-plan.

*Bước 1. Phần giữa.* Theo @prop:hcob-index-0-1, có một phân tích xếp thứ tự tương đối với $V$ có mọi chỉ số nằm giữa $2$ và $n - 2$. Gọi $D_\mu$ là các ma trận của nó. Theo phần 3 của @thm:hndl-boundary-operator, phức $C$ khớp, vì $H_*(W, V) = 0$.

*Bước 2. Từ phía dưới.* Gọi $\lambda$ là chỉ số thấp nhất có $c_\lambda > 0$, và giả sử $\lambda \leq n - 4$. Vì $C_{\lambda-1} = 0$ và $H_\lambda(C) = 0$, ánh xạ $D_{\lambda+1} \colon C_{\lambda+1} \to C_\lambda$ là toàn ánh. Với mỗi phần tử cơ sở $e_\alpha$ của $C_\lambda$, hãy chọn một phần tử $b_\alpha$ với $D_{\lambda+1} b_\alpha = e_\alpha$. Hạt nhân của $D_{\lambda+1}$ là một nhóm con của một nhóm abel tự do có hạng hữu hạn, nên nó có một cơ sở hữu hạn. Cùng với các $b_\alpha$, cơ sở này là một cơ sở của $C_{\lambda+1}$: mỗi $x$ là tổng của $\sum_\alpha x_\alpha b_\alpha$ và một phần tử của hạt nhân, trong đó $D_{\lambda+1} x = \sum_\alpha x_\alpha e_\alpha$, và cách phân tích này là duy nhất. Gọi $P$ là ma trận có các cột là các phần tử cơ sở này. Khi đó
$$ D_{\lambda+1} P = \begin{pmatrix} I & 0 \end{pmatrix} . $$ {#eq:hcob-identity-block}
Theo @thm:hcob-basis cho chỉ số $\lambda + 1 \leq n - 3$, ta có thể giả sử rằng $D_{\lambda+1}$ có dạng này. Vậy $(\lambda+1)$-quai thứ nhất và $\lambda$-quai thứ nhất có số giao $1$. Vì $2 \leq \lambda$ và $\lambda + 1 \leq n - 3$, @thm:hcob-second-cancellation bỏ cả hai đi. Trong phân tích mới, ma trận $D_{\lambda+1}$ có thể trông khác, nhưng phức mới vẫn khớp. Vậy ta lặp lại bước này, và sau $c_\lambda$ lượt thì không còn $\lambda$-quai nào. Sau đó ta tiếp tục với chỉ số tiếp theo.

*Bước 3. Từ phía trên.* Cuối cùng chỉ còn lại các chỉ số $n - 3$ và $n - 2$. Phức này khớp, nên $D_{n-2}$ là một đẳng cấu. Hãy lật ngược phân tích. Tương đối với $V'$, nó chỉ có các quai chỉ số $2$ và $3$. Vì $W$ đơn liên, nó định hướng được (@prop:pdual-orientation-cover, áp dụng cho phần trong của $W$). Theo @eq:hndl-dual-matrix, ma trận $D_3^*$ là chuyển vị của $D_{n-2}$ sai khác một dấu, nên nó cũng là một đẳng cấu. Bây giờ $V'$ đơn liên, và $2 \leq n - 4$. Vậy Bước 2 dùng được cho $V'$ thay cho $V$ với $\lambda = 2$. Nó bỏ đi mọi quai chỉ số $2$. Khi đó $D_3^*$ là một đẳng cấu lên $0$, và không còn quai nào có chỉ số $3$.

*Bước 4. Hình trụ.* Một phân tích không có quai là một vi phôi $\Psi \colon W \to V' \times [0, 1]$ với $\Psi(x) = (x, 0)$ trên $V'$. Nó biến $V$ thành $V' \times 1$ bằng một vi phôi $x \mapsto (\psi(x), 1)$. Vậy ánh xạ $W \to V \times [0, 1]$, $\Psi^{-1}(y, t) \mapsto (\psi^{-1}(y), 1 - t)$, là một vi phôi biến $x \in V$ thành $(x, 0)$.
:::

Với $n = 6$, các chỉ số là $2$, $3$ và $4$. Bước 2 bỏ các 2-quai đi cùng với chừng ấy 3-quai. Nhìn từ $V'$, các 3-quai khác và các 4-quai là các quai chỉ số $3$ và $2$. Ở đây $\lambda + 1 = n - 3$, trường hợp cuối cùng được phép. Với $n = 5$, chỉ có các chỉ số $2$ và $3$, và $2 + 1 \leq n - 3$ là sai.

::: check chk:hcob-matrix
1. Phép biến đổi quai nào ứng với ma trận $\begin{pmatrix} 1 & 0 \\ -3 & 1 \end{pmatrix}$ thay cho $P$?
2. Tại sao ma trận $P$ trong Bước 2 của chứng minh khả nghịch trên $\mathbb{Z}$?
3. Trong Bước 2, ma trận mới sau một phép khử có thể có các phần tử khác $0$ và khác $1$. Tại sao điều này không gây khó khăn gì?
4. Chứng minh dùng giả thiết $V'$ đơn liên ở đâu?
:::
