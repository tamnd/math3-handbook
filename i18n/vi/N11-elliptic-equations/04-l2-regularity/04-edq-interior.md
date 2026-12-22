---
title: "Tính chính quy bên trong"
source: content/N11-elliptic-equations/04-l2-regularity/04-edq-interior.md
source_hash: "29e1364e"
translator: agent
reviewed_by: ""
---

## Hai đạo hàm

::: theorem thm:edq-interior (Tính chính quy bên trong)
Cho $L$ là eliptic đều với các hệ số bị chặn, cho $A$ là Lipschitz trên $U$, và cho $f \in L^2(U)$. Cho $u \in H^1(U)$ là một nghiệm yếu của $Lu = f$ trong $U$. Khi đó $u \in H^2(V)$ với mỗi tập mở $V \Subset U$, và
$$ \lVert u \rVert_{H^2(V)} \le C \big( \lVert f \rVert_{L^2(U)} + \lVert u \rVert_{L^2(U)} \big) . $$ {#eq:edq-interior}
Hằng số $C$ chỉ phụ thuộc vào $U$, $V$, $a_0$, hằng số Lipschitz của $A$ và các cận của các hệ số. Phương trình đúng hầu khắp nơi trong $U$:
$$ -\sum_{i,j} a_{ij} \, \partial_{ij} u - \sum_{i,j} (\partial_i a_{ij}) \, \partial_j u + b \cdot \nabla u + cu = f . $$ {#eq:edq-pointwise}
:::

::: proof
*Các số hạng cấp thấp.* Đặt $g = f - b \cdot \nabla u - cu$. Khi đó $g \in L^2(U)$, và $u$ là một nghiệm yếu của $-\operatorname{div}(A \nabla u) = g$. Chọn các tập mở $V \Subset W \Subset W' \Subset U$. Trong chứng minh này, $C$ chỉ phụ thuộc vào các dữ liệu được liệt kê trong định lý, và có thể thay đổi từ dòng này sang dòng khác.

*Hàm thử.* Cho $\zeta \in C_c^\infty(W)$ với $0 \le \zeta \le 1$ và $\zeta = 1$ trên $V$. Cố định $k$, cho $|h| > 0$ nhỏ, và đặt $w = D_k^h u$. Ta dùng hàm thử
$$ v = -D_k^{-h} (\zeta^2 w) . $$
Đây là một tổng của các hàm tịnh tiến thuộc $H^1$ có giá compact trong $W$, nên $v \in H_0^1(W)$. Theo quy tắc 2 và 3 của @lem:edq-rules
$$ \int A \nabla u \cdot \nabla v \, dx = -\int A \nabla u \cdot D_k^{-h} \nabla (\zeta^2 w) \, dx = \int D_k^h (A \nabla u) \cdot \nabla (\zeta^2 w) \, dx . $$
Theo quy tắc 1, $D_k^h (A \nabla u) = A^h \nabla w + (D_k^h A) \nabla u$. Ở đây $A^h$ thỏa mãn @eq:ewk-elliptic với cùng các hằng số, và $|D_k^h A| \le K$ với hằng số Lipschitz $K$ của $A$. Vậy phương trình yếu là
$$ \int \zeta^2 A^h \nabla w \cdot \nabla w \, dx = -\int 2 \zeta w \, A^h \nabla w \cdot \nabla \zeta \, dx - \int (D_k^h A) \nabla u \cdot \nabla (\zeta^2 w) \, dx + \int g v \, dx . $$ {#eq:edq-main}

*Cận.* Đặt $E = \int \zeta^2 |\nabla w|^2 \, dx$ và $F = \int_W (|\nabla u|^2 + g^2) \, dx$. Vế trái ít nhất là $a_0 E$. Theo @eq:edq-easy, chuẩn của $\zeta w$ và của $w \nabla \zeta$ không vượt quá $C \lVert \nabla u \rVert_{L^2(W)}$. Vậy số hạng thứ nhất ở vế phải không vượt quá $C \sqrt{E} \sqrt{F}$. Vì $\nabla (\zeta^2 w) = \zeta^2 \nabla w + 2 \zeta w \nabla \zeta$ có chuẩn không vượt quá $\sqrt E + C \sqrt F$, số hạng thứ hai không vượt quá $C \sqrt F (\sqrt E + \sqrt F)$. Lại theo @eq:edq-easy
$$ \lVert v \rVert \le \lVert \partial_k (\zeta^2 w) \rVert \le \sqrt E + C \sqrt F , $$
nên số hạng thứ ba có cùng cận đó. Gộp lại, $a_0 E \le C \sqrt F (\sqrt E + \sqrt F) \le \frac{a_0}{2} E + C F$, tức là $E \le C F$.

*Giới hạn.* Ta đã chứng tỏ $\lVert D_k^h \nabla u \rVert_{L^2(V)}^2 \le E \le CF$ với mọi $h$ nhỏ. Theo phần 2 của @prop:edq-quotients trên tập mở $V$, các đạo hàm $\partial_k \nabla u$ thuộc $L^2(V)$, với $\lVert D^2 u \rVert_{L^2(V)}^2 \le CF$.

*Chuẩn của gradient.* Còn phải chứng tỏ $\lVert \nabla u \rVert_{L^2(W)} \le C ( \lVert f \rVert + \lVert u \rVert )$. Lấy $\eta^2 u$ làm hàm thử trong $Lu = f$, trong đó $\eta \in C_c^\infty(W')$ và $\eta = 1$ trên $W$. Như trong chứng minh của @prop:edq-caccioppoli, mọi số hạng có $\nabla u$ ở vế phải đều được hấp thụ, kể cả $\int |b| \, |\nabla u| \, \eta^2 |u| \, dx \le \frac{a_0}{4} \int \eta^2 |\nabla u|^2 \, dx + C \lVert u \rVert^2$.

*Phương trình.* Trường $A \nabla u$ có các đạo hàm yếu trong $L^2(V)$ theo quy tắc đạo hàm của tích. (Xấp xỉ $\nabla u$ bằng các hàm trơn.) Vậy với $\varphi \in C_c^\infty(V)$, phương trình yếu là $\int (-\operatorname{div}(A \nabla u) - g) \, \varphi \, dx = 0$, và điều này cho @eq:edq-pointwise.
:::

Tính eliptic cho cận $a_0 E$ ở vế trái. Với phương trình sóng, dạng toàn phương của $\nabla w$ không có dấu xác định, và lập luận dừng lại ngay. Nó phải dừng lại, vì các nghiệm của phương trình sóng mang các điểm gãy đi mãi mãi.

## Lặp lại bước này

::: theorem thm:edq-interior-smooth (Tính chính quy bên trong cấp cao)
Cho $k \ge 0$ là một số nguyên. Cho $a_{ij}$, $b_i$ và $c$ thuộc lớp $C^{k+1}$ trên $U$, và cho $f \in H^k(V)$ với mỗi tập mở $V \Subset U$. Cho $u \in H^1(U)$ là một nghiệm yếu của $Lu = f$ trong $U$. Khi đó $u \in H^{k+2}(V)$ với mỗi tập mở $V \Subset U$. Nếu các hệ số và $f$ thuộc $C^\infty(U)$, thì $u \in C^\infty(U)$ sau khi sửa trên một tập có độ đo không.
:::

::: proof
*Quy nạp.* Với $k = 0$, áp dụng @thm:edq-interior trên các tập $W \Subset U$; trên $W$ các hệ số bị chặn và Lipschitz. Cho $k \ge 1$, và giả sử khẳng định đúng với $k - 1$ cho mọi phương trình thuộc loại này. Khi đó $u \in H^{k+1}(V)$ với mỗi $V \Subset U$. Cố định một chỉ số $l$ và đặt $w = \partial_l u$. Với $\varphi \in C_c^\infty(U)$, ta lấy $-\partial_l \varphi$ làm hàm thử trong phương trình rồi tích phân từng phần:
$$ \int_U A \nabla w \cdot \nabla \varphi \, dx = \int_U g \varphi \, dx , \qquad g = \partial_l (f - b \cdot \nabla u - cu) + \operatorname{div} \big( (\partial_l A) \nabla u \big) . $$ {#eq:edq-differentiated}
Ở đây $\partial_l f \in H^{k-1}$. Hàm $b \cdot \nabla u + cu$ thuộc $H^k$, vì $u \in H^{k+1}$, và $(\partial_l A) \nabla u$ cũng vậy, vì $\partial_l A$ thuộc lớp $C^k$. Tất cả những điều này đúng trên mỗi $V \Subset U$. Vậy $g \in H^{k-1}(V)$, và $w$ là một nghiệm yếu của $-\operatorname{div}(A \nabla w) = g$. Theo khẳng định với $k - 1$, $w \in H^{k+1}(V)$. Điều này đúng với mỗi $l$, nên $u \in H^{k+2}(V)$.

*Dữ liệu trơn.* Bây giờ $u \in H^k(B)$ với mọi $k$ và mỗi hình cầu $B \Subset U$. Theo phần 3 của @thm:esm-embedding, $u$ bằng hầu khắp nơi một hàm trong $C^m(\bar B)$ với mỗi $m$.
:::

Đây là **tính chính quy bên trong**: ở bên trong $U$, nghiệm có nhiều hơn $f$ hai đạo hàm, đo trong $L^2$, chừng nào các hệ số cho phép. Phép quy nạp này còn được gọi là lập luận bootstrap, tức là nâng dần tính chính quy (@fig:edq-bootstrap).

::: figure fig:edq-bootstrap {fig=n11-edq-bootstrap width=0.95}
Các bước của phép quy nạp. (a) Mỗi lần dùng định lý nâng $u$ từ $H^{k+1}$ lên $H^{k+2}$, chừng nào $f$ thuộc $H^k$ và các hệ số đủ trơn. (b) Với phương trình $-\Delta u = \lambda u$, vế phải được nâng lên cùng với nghiệm, nên mỗi bước thêm được hai đạo hàm.
:::

Khẳng định này có tính địa phương. Không có giả thiết nào về $\partial U$ hay về các giá trị biên, và một điểm xấu của $f$ chỉ làm hỏng $u$ ở gần điểm đó.

::: example ex:edq-eigenfunctions (Các hàm riêng trơn ở bên trong)
Cho $U$ là một tập mở bị chặn bất kỳ, với biên gồ ghề tùy ý. Cho $u \in H_0^1(U)$ là một nghiệm yếu của $-\Delta u = \lambda u$. Ở đây $f = \lambda u$. Vì $u \in H^1$, ta được $u \in H^3(V)$, rồi $u \in H^5(V)$, và cứ như thế. Vậy $u \in C^\infty(U)$. N9 cần thêm một biến và bổ đề Weyl cho bước này. Lập luận ở đây dùng được cho mọi toán tử có hệ số trơn.
:::

Với toán tử Laplace, bổ đề Weyl (@thm:plp-weyl) nói nhiều hơn: một hàm khả tích địa phương và điều hòa theo nghĩa phân bố thì trơn. @thm:edq-interior-smooth đòi hỏi $u \in H^1(U)$, nhưng nó cho phép các hệ số biến thiên và một vế phải.

::: pitfall pit:edq-continuous-data (Dữ liệu liên tục là chưa đủ)
Người ta có thể hy vọng rằng $u$ thuộc lớp $C^2$ nếu $f$ liên tục. Điều này sai. Trong mặt phẳng có một hàm $f$ liên tục và một nghiệm yếu của $-\Delta u = f$ mà đạo hàm cấp hai $\partial_{12} u$ của nó không bị chặn. Thang $H^k$ cho hai đạo hàm mỗi lần, thang $C^k$ thì không. Chương 6 chứng tỏ rằng các không gian Hölder có tính chất tốt như $H^k$, và Chương 7 chứng tỏ điều tương tự cho $L^p$ với $1 < p < \infty$.
:::

::: check chk:edq-interior
1. Cho $f \in L^2(\mathbb{R}^3)$ và cho $u$ là một nghiệm yếu của $-\Delta u = f$ trong $\mathbb{R}^3$. Hàm $u$ có liên tục không? Với $f \in L^2(\mathbb{R}^4)$ thì sao?
2. Chứng minh của @thm:edq-interior dùng điều kiện $A$ là Lipschitz ở đâu?
3. Cho $f = 1$ trong nửa trái của một đĩa và $f = 0$ trong nửa phải. Ở bên trong đĩa, nghiệm của $-\Delta u = f$ chắc chắn thuộc $H^k$ nào? Nó trơn ở đâu?
4. Vì sao $v = -D_k^{-h} (\zeta^2 D_k^h u)$ tốt hơn $v = -D_k^{-h} D_k^h u$?
:::
