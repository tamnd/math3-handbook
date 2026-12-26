---
title: Hàm tử biểu diễn được
source: content/F6-category-theory/07-adjoint-functor-theorems/07-aft-representable.md
source_hash: "91e20ddd"
translator: agent
reviewed_by: ""
---

Một hàm tử $H \colon \mathcal{C} \to \mathsf{Set}$ là biểu diễn được khi $H \cong \mathcal{C}(A, -)$ với một vật $A$ nào đó (@def:yon-representable). Chương 4 đã chỉ ra rằng điều này xảy ra khi và chỉ khi phạm trù các phần tử $\operatorname{el}(H)$ có một vật đầu (@thm:yon-elements). Cùng với @thm:aft-initial, điều này cho một tiêu chuẩn biểu diễn được có cùng dạng với @thm:aft-general.

::: theorem thm:aft-representable (Định lý biểu diễn được) {lean="none: thư viện này chỉ có một chiều, chưa có chiều ngược lại cho ra hàm tử biểu diễn được"}
Cho $\mathcal{C}$ là một phạm trù đầy đủ, và cho $H \colon \mathcal{C} \to \mathsf{Set}$ là một hàm tử. Khi đó $H$ biểu diễn được khi và chỉ khi $H$ bảo toàn giới hạn và có một tập các cặp $(A_i, x_i)$, $i \in I$, với $x_i \in H(A_i)$, có tính chất sau. Với mỗi vật $Y$ và mỗi $y \in H(Y)$, có $i \in I$ và $h \colon A_i \to Y$ sao cho $H(h)(x_i) = y$.
:::

::: proof
Nếu $H \cong \mathcal{C}(A, -)$, thì $H$ bảo toàn giới hạn theo @thm:lim-hom-preserves. Một phần tử phổ dụng $x \in H(A)$ cho tập $\{(A, x)\}$, có tính chất cần có theo @def:yon-universal-element.

Ngược lại, đặt $\mathbf{1} = \{\ast\}$. Một phần tử $y \in H(Y)$ là một ánh xạ $\mathbf{1} \to H(Y)$, nên $\operatorname{el}(H)$ là phạm trù dấu phẩy $(\mathbf{1} \downarrow H)$. Vì $H$ bảo toàn giới hạn, phạm trù này đầy đủ, theo @lem:aft-comma-complete. Các cặp $(A_i, x_i)$ tạo thành một tập đầu yếu của nó. Theo @thm:aft-initial, $\operatorname{el}(H)$ có một vật đầu, và theo @thm:yon-elements đây là một phần tử phổ dụng của $H$. Vậy $H$ biểu diễn được.
:::

Định lý dùng tập nghiệm tại một vật duy nhất $\mathbf{1}$, trong khi @thm:aft-general cần một tập nghiệm tại mỗi tập $X$. Sau đây là bốn ví dụ. Trong ba ví dụ đầu, vật biểu diễn có thể dựng bằng tay, nhưng định lý chứng minh rằng nó tồn tại mà không cần cách dựng. Hàm tử thứ tư không biểu diễn được.

1. Cho $H \colon \mathsf{Grp} \to \mathsf{Set}$ biến $G$ thành tập các cặp $(a, b) \in G \times G$ sao cho $a^2 = b^3$. Tích và bộ cân bằng của các nhóm được tính trên các tập nền (@prop:lim-grp-creates), và hệ thức $a^2 = b^3$ đúng trong một tích hay một nhóm con khi và chỉ khi nó đúng trong mỗi nhân tử hay trong cả nhóm. Vậy $H$ bảo toàn tích và bộ cân bằng, do đó bảo toàn mọi giới hạn. Một cặp $(a, b)$ trong $G$ nằm trong nhóm con đếm được $\langle a, b \rangle$, theo @prop:aft-size-bound. Vậy các cặp $(K, (a, b))$ với $K$ là một nhóm trên một tập con của $\mathbb{N}$ cho ta tập của định lý. Vật biểu diễn là nhóm $\langle a, b \mid a^2 = b^3 \rangle$ cho bởi phần tử sinh và hệ thức (A3, Chương 11).
2. Cho $H \colon \mathsf{CRing} \to \mathsf{Set}$ biến một vành giao hoán thành tập $R^{\times}$ các phần tử khả nghịch của nó. Một phần tử khả nghịch của một tích là một họ các phần tử khả nghịch. Nếu $u$ là một phần tử khả nghịch của $R$ nằm trong bộ cân bằng của $f, g \colon R \to R'$, thì $u^{-1}$ cũng vậy, vì $f(u^{-1}) = f(u)^{-1} = g(u)^{-1} = g(u^{-1})$. Vậy $H$ bảo toàn giới hạn. Một phần tử khả nghịch $u$ nằm trong vành con đếm được sinh bởi $u$ và $u^{-1}$. Định lý cho một vật biểu diễn, và @prop:yon-ring-units chỉ ra rằng đó là $\mathbb{Z}[x, x^{-1}]$.
3. Cho $R$ là một vành giao hoán, và cho $M$ và $N$ là các $R$-môđun. Cho $H \colon \mathsf{Mod}_R \to \mathsf{Set}$ biến $L$ thành tập các [[bilinear-map|ánh xạ song tuyến tính]] $M \times N \to L$. Nó bảo toàn giới hạn, vì tính song tuyến tính được kiểm tra trên từng tọa độ của một tích và trong cả môđun đối với một môđun con. Một ánh xạ song tuyến tính $b$ nhận giá trị trong môđun con sinh bởi $b(M \times N)$, môđun con này có nhiều nhất $\max(|M \times N|, |R|, \aleph_0)$ phần tử. Vật biểu diễn là [[tensor-product|tích tensor]] $M \otimes_R N$, với ánh xạ song tuyến tính phổ dụng $(m, n) \mapsto m \otimes n$.
4. Cho $H \colon \mathsf{CBA} \to \mathsf{Set}$ biến $B$ thành tập $B^{\mathbb{N}}$ các dãy trong $B$. Nó là một tích các bản sao của hàm tử quên, nên nó bảo toàn giới hạn. Nó không biểu diễn được: một vật biểu diễn sẽ là một đại số Boole đầy đủ tự do trên $\mathbb{N}$, mà theo @sec:aft-question thì không tồn tại. Vậy, theo định lý, không tồn tại tập cặp nào có tính chất cần có.

Trong tôpô đại số, định lý biểu diễn được của Brown xác định khi nào một hàm tử phản biến trên phạm trù đồng luân của các phức CW liên thông có điểm gốc là biểu diễn được. Phạm trù đồng luân có ít giới hạn, và hai điều kiện yếu hơn, về tổng nêm của các không gian và về các hình vuông Mayer-Vietoris, thay thế cho các giới hạn trong @thm:aft-representable.

::: check chk:aft-representable
1. Nhóm nào biểu diễn hàm tử $\mathsf{Grp} \to \mathsf{Set}$ biến $G$ thành tập các phần tử $a$ của nó sao cho $a^2 = 1$?
2. Hàm tử $\mathsf{Set} \to \mathsf{Set}$ biến $X$ thành $X \times X$ có bảo toàn giới hạn không? Tập nào biểu diễn nó?
3. Vì sao hàm tử $\mathsf{Grp} \to \mathsf{Set}$ biến $G$ thành tập các phần tử cấp đúng bằng $2$ của nó không bảo toàn giới hạn?
:::
