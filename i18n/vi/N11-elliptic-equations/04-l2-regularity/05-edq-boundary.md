---
title: "Tại biên"
source: content/N11-elliptic-equations/04-l2-regularity/05-edq-boundary.md
source_hash: "c25cd066"
translator: agent
reviewed_by: ""
---

## Biên phẳng

Nếu biên là mặt phẳng $\{ y_n = 0 \}$, thì một phép tịnh tiến dọc theo mặt phẳng này giữ nguyên giá trị biên. Vậy các tỉ sai phân theo các hướng $1, \dots, n - 1$ vẫn được phép dùng. Khi đó còn thiếu một đạo hàm cấp hai, và chính phương trình cho đạo hàm này.

Với $R > 0$, đặt $B_R^+ = \{ y \in \mathbb{R}^n : |y| < R, \ y_n > 0 \}$. Ta nói rằng $w \in H^1(B_R^+)$ *bằng không trên mặt đáy phẳng* nếu $\zeta w \in H_0^1(B_R^+)$ với mọi $\zeta \in C_c^\infty(B_R)$.

::: lemma lem:edq-half-ball (Tính chính quy tại một biên phẳng)
Cho $k \ge 0$ là một số nguyên và $0 < r < R$. Cho $\tilde A$ thỏa mãn @eq:ewk-elliptic trên $B_R^+$, và cho nó là Lipschitz khi $k = 0$, và thuộc lớp $C^{k+1}$ trên bao đóng của $B_R^+$ khi $k \ge 1$. Cho $g \in H^k(B_R^+)$, và cho $w \in H^1(B_R^+)$ bằng không trên mặt đáy phẳng và là một nghiệm yếu của $-\operatorname{div}(\tilde A \nabla w) = g$ trong $B_R^+$. Khi đó $w \in H^{k+2}(B_r^+)$ và
$$ \lVert w \rVert_{H^{k+2}(B_r^+)} \le C \big( \lVert g \rVert_{H^k(B_R^+)} + \lVert w \rVert_{H^1(B_R^+)} \big) , $$
trong đó $C$ không phụ thuộc vào $w$ và $g$.
:::

::: proof
*Trường hợp $k = 0$, dọc theo biên.* Cho $l < n$, và cho $\zeta \in C_c^\infty(B_R)$ với $\zeta = 1$ trên $B_r$. Với $|h|$ nhỏ, hàm $v = -D_l^{-h}(\zeta^2 D_l^h w)$ là một tổng của các hàm $\eta w$ và các bản tịnh tiến của chúng dọc theo mặt phẳng, với $\eta \in C_c^\infty(B_R)$. Vậy $v \in H_0^1(B_R^+)$. Chứng minh của @thm:edq-interior dùng được từng chữ một, với $B_R^+$ thay cho $W$: trong @eq:edq-easy, các đoạn thẳng song song với mặt phẳng vẫn nằm trong nửa hình cầu. Vậy $\partial_l \nabla w \in L^2(B_r^+)$ với cận của bổ đề.

*Đạo hàm cuối cùng.* Mọi đạo hàm cấp hai trừ $\partial_{nn} w$ đều chứa một chỉ số $l < n$. Theo @thm:edq-interior, @eq:edq-pointwise đúng hầu khắp nơi trong $B_R^+$, và ta giải nó theo $\partial_{nn} w$:
$$ \partial_{nn} w = -\frac{1}{\tilde a_{nn}} \Big( g + \sum_{(i,j) \ne (n,n)} \tilde a_{ij} \, \partial_{ij} w + \sum_{i,j} (\partial_i \tilde a_{ij}) \, \partial_j w \Big) . $$ {#eq:edq-last}
Tính eliptic với $\xi = e_n$ cho $\tilde a_{nn} \ge a_0$. Vậy $\partial_{nn} w \in L^2(B_r^+)$ với cùng cận đó.

*Quy nạp.* Cho $k \ge 1$, và giả sử bổ đề đúng với $k - 1$ và với mọi bán kính. Cho $r < s < R$. Khi đó $w \in H^{k+1}(B_s^+)$. Với $l < n$, hàm $w_l = \partial_l w$ bằng không trên mặt đáy phẳng. Thật vậy, với $\zeta \in C_c^\infty(B_s)$, các hàm $\zeta D_l^h w$ thuộc $H_0^1(B_s^+)$ và bị chặn trong không gian đó, và chúng hội tụ tới $\zeta w_l$ trong $L^2$. Một dãy con hội tụ yếu trong $H_0^1(B_s^+)$, và giới hạn của nó là $\zeta w_l$. Như trong @eq:edq-differentiated, $w_l$ là một nghiệm yếu của $-\operatorname{div}(\tilde A \nabla w_l) = g_l$ với $g_l \in H^{k-1}(B_s^+)$. Vậy $w_l \in H^{k+1}(B_r^+)$.

Do đó mọi đạo hàm cấp $k + 2$ của $w$ đều thuộc $L^2(B_r^+)$ nếu ít nhất một trong các hướng khác $n$. Áp dụng $\partial_n^k$ vào @eq:edq-last. Vế phải chỉ chứa $\partial_n^k g$, các đạo hàm như vậy, và các đạo hàm có cấp không vượt quá $k + 1$. Vậy $\partial_n^{k+2} w \in L^2(B_r^+)$. Mọi bước đều có cận đi kèm.
:::

## Biên cong

Cho $n \ge 2$; với $n = 1$, chính phương trình cho $u''$. Ta nói rằng $\partial U$ *thuộc lớp $C^m$*, $m \ge 1$, nếu các hàm $\psi$ trong @def:esb-lipschitz-domain có thể chọn thuộc lớp $C^m$. Với một bản đồ địa phương như vậy, ánh xạ
$$ \Phi(y) = \big( y', \, y_n + \psi(y') \big) , \qquad \Phi^{-1}(x) = \big( x', \, x_n - \psi(x') \big) $$ {#eq:edq-flatten}
thuộc lớp $C^m$ cùng với ánh xạ ngược của nó, và nó đưa nửa không gian $\{ y_n > 0 \}$ tới tập nằm trên đồ thị (@fig:edq-flatten). Ta nói rằng $\Phi$ *làm phẳng biên*. Định thức của $D\Phi$ bằng $1$.

::: figure fig:edq-flatten {fig=n11-edq-flatten width=0.95}
Làm phẳng biên. (a) Miền nằm phía trên đồ thị của $\psi$. Các đường cong là ảnh của lưới thẳng. (b) Nửa hình cầu trong các tọa độ $y$, với mặt đáy phẳng nằm trên trục. Các tỉ sai phân dọc theo trục được phép dùng.
:::

Điều gì xảy ra với phương trình? Cho $u$ là một nghiệm yếu của $-\operatorname{div}(A \nabla u) = g$ ở gần điểm biên, và đặt $w = u \circ \Phi$. Theo @prop:esb-change, $\nabla w = D\Phi^T (\nabla u \circ \Phi)$. Điều tương tự đúng với một hàm thử $v$ và $\tilde v = v \circ \Phi$. Vậy
$$ \int A \nabla u \cdot \nabla v \, dx = \int \tilde A \nabla w \cdot \nabla \tilde v \, dy , \qquad \tilde A = D\Phi^{-1} \, (A \circ \Phi) \, D\Phi^{-T} . $$ {#eq:edq-transformed}
Do đó $w$ là nghiệm của một phương trình cùng loại với vế phải $g \circ \Phi$. Ma trận mới là eliptic: $\tilde A \xi \cdot \xi \ge a_0 |D\Phi^{-T} \xi|^2 \ge c |\xi|^2$ với $c > 0$, vì $D\Phi$ bị chặn. Ma trận này bị chặn, vì $D\Phi^{-1}$ cũng bị chặn. Ngay cả với toán tử Laplace, $\tilde A$ cũng không phải là hằng số. Đây là một lý do để xét các hệ số biến thiên ngay từ đầu.

::: theorem thm:edq-boundary (Tính chính quy tới biên)
Cho $U \subset \mathbb{R}^n$ bị chặn với biên thuộc lớp $C^2$. Cho $L$ là eliptic đều với các hệ số bị chặn, cho $A$ là Lipschitz trên $U$, và cho $f \in L^2(U)$. Nếu $u \in H_0^1(U)$ là một nghiệm yếu của $Lu = f$, thì $u \in H^2(U)$ và
$$ \lVert u \rVert_{H^2(U)} \le C \big( \lVert f \rVert + \lVert u \rVert \big) , $$ {#eq:edq-global}
trong đó $C$ chỉ phụ thuộc vào $U$ và các hệ số của $L$. Nếu $u = 0$ là nghiệm yếu duy nhất của $Lu = 0$ trong $H_0^1(U)$, thì $\lVert u \rVert_{H^2(U)} \le C \lVert f \rVert$.
:::

::: proof
Đặt $g = f - b \cdot \nabla u - cu \in L^2(U)$. Cho $x_0 \in \partial U$, và lấy một bản đồ địa phương tại $x_0$ với ánh xạ $\Phi$ của nó. Sau một phép tịnh tiến, $\Phi(0) = x_0$. Chọn $R > 0$ sao cho $\Phi$ đưa bao đóng của $B_R^+$ vào hình cầu của bản đồ địa phương. Các phần tử của $D\Phi$ thuộc lớp $C^1$, nên $\tilde A$ là Lipschitz trên $B_R^+$.

Hàm $w = u \circ \Phi$ bằng không trên mặt đáy phẳng: cho $u_j \in C_c^\infty(U)$ hội tụ tới $u$ trong $H^1(U)$. Khi đó $\zeta \, (u_j \circ \Phi)$ có giá compact trong $B_R^+$, nên nó thuộc $H_0^1(B_R^+)$ theo @prop:esb-local-approximation, và nó hội tụ tới $\zeta w$. Bây giờ @lem:edq-half-ball với $k = 0$ cho $w \in H^2(B_{R/2}^+)$. Vì $\Phi^{-1}$ thuộc lớp $C^2$, quy tắc dây chuyền cho $u = w \circ \Phi^{-1} \in H^2(\Phi(B_{R/2}^+))$.

Các tập $\Phi(B_{R/2})$ là mở và phủ tập compact $\partial U$. Hữu hạn tập trong số đó, cùng với một tập $V \Subset U$, phủ $\bar U$. Trên $V$, dùng @thm:edq-interior. Vậy mọi đạo hàm cấp hai đều thuộc $L^2(U)$, với $\lVert u \rVert_{H^2(U)} \le C (\lVert g \rVert + \lVert u \rVert_{H^1(U)})$. Theo @lem:ewk-energy, $\frac{a_0}{2} \lVert \nabla u \rVert^2 \le \int_U f u \, dx + C \lVert u \rVert^2$, và từ đó suy ra @eq:edq-global. Nếu nghiệm là duy nhất, dùng phần 4 của @thm:ewk-fredholm cho $\lVert u \rVert$.
:::

Đây là **tính chính quy tới biên**. Với dữ liệu trơn hơn, bổ đề cho kết quả mạnh hơn.

::: corollary cor:edq-smooth (Trơn tới biên)
Cho $k \ge 0$. Cho $\partial U$ thuộc lớp $C^{k+2}$, cho $a_{ij}$, $b_i$, $c$ thuộc lớp $C^{k+1}$ trên $\bar U$, và cho $f \in H^k(U)$. Nếu $u \in H_0^1(U)$ là một nghiệm yếu của $Lu = f$, thì $u \in H^{k+2}(U)$, và $\lVert u \rVert_{H^{k+2}(U)} \le C ( \lVert f \rVert_{H^k(U)} + \lVert u \rVert )$. Nếu $\partial U$, các hệ số và $f$ thuộc lớp $C^\infty$ tới biên, thì $u$ cũng vậy.
:::

::: proof
Quy nạp theo $k$. Trường hợp $k = 0$ là @thm:edq-boundary. Cho $k \ge 1$, và giả sử khẳng định đúng với $k - 1$. Khi đó $u \in H^{k+1}(U)$, nên $g = f - b \cdot \nabla u - cu \in H^k(U)$. Ánh xạ $\Phi$ thuộc lớp $C^{k+2}$, nên $\tilde A$ thuộc lớp $C^{k+1}$, và $g \circ \Phi \in H^k$. Dùng @lem:edq-half-ball ở biên và @thm:edq-interior-smooth ở bên trong. Chứng minh của định lý đó dùng @eq:edq-interior trong mỗi bước, nên nó cũng cho một cận. Câu cuối cùng suy ra từ @thm:esm-embedding.
:::

::: check chk:edq-boundary
1. Vì sao ta không thể dùng tỉ sai phân theo hướng $n$ trong nửa hình cầu?
2. Hãy tính $\tilde A$ với $A = I$ trong mặt phẳng và $\psi(y_1) = \frac12 y_1^2$. Tại $y = 0$ nó có phải là ma trận đơn vị không?
3. Định lý đòi hỏi $\partial U$ thuộc lớp $C^2$. Điều này được dùng ở đâu, và $\psi$ có gradient Lipschitz thì có đủ không?
4. Cho $U$ là một đĩa và $f \in L^2(U)$. Với $\gamma$ nào thì chắc chắn $u \in C^{0,\gamma}(\bar U)$?
:::
