---
title: "Đồng cấu"
source: content/F14-monoidal-categories/10-tannaka-finite-groups/04-tnfg-homomorphisms.md
source_hash: "4df4b4f5"
translator: agent
reviewed_by: ""
---

Các biểu diễn biết gì về phép nhúng $\mathbb{Z}/3 \to S_3$ của các phép quay, hay về ánh xạ dấu $S_3 \to \mathbb{Z}/2$?

Cho $f \colon H \to G$ là một đồng cấu giữa các nhóm hữu hạn. Mỗi biểu diễn $V$ của $G$ trở thành một biểu diễn $f^* V$ của $H$, trong đó $h$ tác động như $f(h)$. Đây là một hàm tử $f^* \colon \operatorname{Rep}_K(G) \to \operatorname{Rep}_K(H)$, ngược chiều với $f$. Hàm tử này là $K$-tuyến tính và monoidal ngặt, nó tương thích với các phép đổi chỗ, và $\omega_H \circ f^* = \omega_G$ đối với hai hàm tử quên.

::: example ex:tnfg-functors (Hai hàm tử cho nhóm tam giác)
Cho $K = \mathbb{C}$, và cho $K$, $L$, $V$ như trong @ex:tnfg-s3.

- Với phép nhúng $\mathbb{Z}/3 \to S_3$, cho $M$ là đường thẳng mà trên đó phần tử sinh $c$ tác động bởi $\zeta$. Khi đó $V$ trở thành $M \oplus M^*$, và $L$ trở thành đường thẳng tầm thường.
- Với ánh xạ dấu $S_3 \to \mathbb{Z}/2$, đường thẳng không tầm thường $L'$ của $\mathbb{Z}/2$ trở thành $L$. Mặt phẳng $V$ không thuộc ảnh (@fig:tnfg-functors).
:::

::: figure fig:tnfg-functors {fig=f14-tnfg-functors width=0.95}
Phía trên: phép nhúng của các phép quay và ánh xạ dấu. Phía dưới: các hàm tử có chiều ngược lại. Các mũi tên cho thấy ảnh của các biểu diễn bất khả quy.
:::

Có phải mọi hàm tử tương thích với tích tensor và với các không gian đều đến từ các đồng cấu không?

::: theorem thm:tnfg-homomorphisms (Các hàm tử tương thích với hàm tử quên)
Cho $G$ và $H$ là các nhóm hữu hạn và $K$ là một trường. Cho $F \colon \operatorname{Rep}_K(G) \to \operatorname{Rep}_K(H)$ là một hàm tử monoidal mạnh, và $\eta \colon \omega_H \circ F \Rightarrow \omega_G$ là một đẳng cấu tự nhiên monoidal.

1. Có đúng một đồng cấu $f \colon H \to G$ sao cho mỗi $\eta_V \colon F(V) \to f^* V$ là một ánh xạ giữa các biểu diễn của $H$. Khi đó $\eta$ là một đẳng cấu tự nhiên monoidal $F \cong f^*$. Nói riêng, $F$ là $K$-tuyến tính và tương thích với các phép đổi chỗ.
2. Nếu $\omega_H \circ F = \omega_G$ như các hàm tử monoidal và $\eta = 1$ thì $F = f^*$. Vậy $f \mapsto f^*$ là một song ánh từ các đồng cấu $H \to G$ đến các hàm tử monoidal $F$ thỏa mãn $\omega_H \circ F = \omega_G$.
3. Cho $f$ và $f'$ là các đồng cấu $H \to G$. Các hàm tử $f^*$ và $f'^*$ đẳng cấu như các hàm tử monoidal khi và chỉ khi có một $g \in G$ sao cho $f'(h) = g f(h) g^{-1}$ với mọi $h \in H$.
:::

::: proof
1. Cho $h \in H$. Phần tử $h$ tác động lên mỗi $F(V)$, và họ này tự nhiên theo $V$, vì mỗi $F(j)$ là một ánh xạ giữa các biểu diễn. Họ này là monoidal đối với $\omega_H \circ F$, vì $\varphi_{V, W} \colon F(V) \otimes F(W) \to F(V \otimes W)$ và $\varphi_0$ là các ánh xạ giữa các biểu diễn. Vậy $V \mapsto \eta_V \circ h \circ \eta_V^{-1}$ là một tự đẳng cấu tensor của $\omega_G$. Theo @thm:tnfg-tannaka, đây là tác động của đúng một phần tử $f(h) \in G$. Đẳng thức $\eta_V \circ h = f(h) \circ \eta_V$ nói rằng $\eta_V \colon F(V) \to f^* V$ là một ánh xạ giữa các biểu diễn. Đẳng thức này xác định $f(h)$, nên $f$ là duy nhất. Tích $h h'$ cho hợp thành của các họ, nên $f$ là một đồng cấu. Cuối cùng, $f^*$ là $K$-tuyến tính và tương thích với các phép đổi chỗ, và $\eta$ chuyển các tính chất này sang $F$.
2. Với $\eta = 1$, không gian của $F(V)$ là $V$, và $h$ tác động lên đó như $f(h)$. Vậy $F(V) = f^* V$. Ngoài ra, $F(j) = j$ với mỗi ánh xạ $j$, và các ánh xạ cấu trúc của $F$ là các ánh xạ đồng nhất. Ngược lại, ta tìm được $f$ từ $f^*$ nhờ tác động trên $f^* K[G]$.
3. Một đẳng cấu $f^* \cong f'^*$ giữa các hàm tử monoidal cho một tự đẳng cấu tensor của $\omega_G$, nên đó là tác động của một $g \in G$ nào đó. Tác động này là một ánh xạ giữa các biểu diễn của $H$ khi và chỉ khi $g f(h) = f'(h) g$ trên mọi $V$.
:::

## Đồng cấu đơn ánh và toàn ánh

::: proposition prop:tnfg-injective-surjective (Tính chất của đồng cấu và của hàm tử)
Cho $f \colon H \to G$ là một đồng cấu giữa các nhóm hữu hạn và $K$ là một trường.

1. Đồng cấu $f$ là toàn ánh khi và chỉ khi hàm tử $f^*$ là đầy đủ.
2. Đồng cấu $f$ là đơn ánh khi và chỉ khi mỗi $W$ trong $\operatorname{Rep}_K(H)$ là một thương của $f^* V$ với một $V$ nào đó trong $\operatorname{Rep}_K(G)$.
:::

::: proof
1. Giả sử $f$ là toàn ánh. Nếu một ánh xạ tuyến tính giao hoán với mọi $f(h)$ thì nó giao hoán với $G$. Vậy $f^*$ là đầy đủ. Ngược lại, giả sử $f^*$ là đầy đủ, và cho $V$ là không gian với cơ sở $G/f(H)$, trên đó $G$ hoán vị các lớp kề. Lớp kề $f(H)$ là một vectơ của $V$ được $H$ giữ nguyên, nên $1 \mapsto f(H)$ là một ánh xạ $K \to f^* V$ giữa các biểu diễn của $H$. Vì $f^*$ là đầy đủ nên cả $G$ giữ nguyên lớp kề ấy. Do đó $f(H) = G$.
2. Giả sử $f$ là đơn ánh. Khi đó $H$ tác động tự do lên tập $G$ bởi $h \cdot x = f(h) x$, nên $f^* K[G]$ là một tổng của các bản sao của $K[H]$. Mỗi $W$ là một thương của một $K[H]^n$ nào đó, nên là một thương của $f^*(K[G]^n)$. Ngược lại, giả sử $K[H]$ là một thương của $f^* V$, và lấy $h \in H$ thỏa mãn $f(h) = 1$. Khi đó $h$ tác động như $1$ trên $f^* V$ và trên $K[H]$, nên $h = 1$.
:::

## Nhóm con chuẩn tắc

Với một nhóm con chuẩn tắc $N$, hàm tử của $G \to G/N$ đồng nhất $\operatorname{Rep}_K(G/N)$ với một phạm trù con đầy đủ của $\operatorname{Rep}_K(G)$: phạm trù các biểu diễn mà trên đó $N$ tác động như ánh xạ đồng nhất. Bằng cách này ta được những phạm trù con đầy đủ nào?

::: proposition prop:tnfg-normal (Các nhóm con chuẩn tắc trong phạm trù)
Cho $G$ là một nhóm hữu hạn và $K$ là một trường. Với một nhóm con chuẩn tắc $N$, gọi $\mathcal{D}_N$ là phạm trù con đầy đủ gồm các $V$ trong $\operatorname{Rep}_K(G)$ mà trên đó $N$ tác động như ánh xạ đồng nhất. Khi đó $N \mapsto \mathcal{D}_N$ là một song ánh từ các nhóm con chuẩn tắc đến các phạm trù con đầy đủ $\mathcal{D}$ chứa vật đơn vị $K$ và đóng với đẳng cấu, tổng trực tiếp hữu hạn, vật con và tích tensor. Ánh xạ nghịch đảo đưa $\mathcal{D}$ đến nhóm con các phần tử tác động như ánh xạ đồng nhất trên mọi $V$ trong $\mathcal{D}$.
:::

::: proof
Phạm trù $\mathcal{D}_N$ có các tính chất này. Nó chứa $K[G/N]$, và các phần tử tác động như ánh xạ đồng nhất trên biểu diễn này đúng là các phần tử của $N$. Vậy ta tìm được $N$ từ $\mathcal{D}_N$.

Bây giờ cho trước $\mathcal{D}$, và cho $N$ là nhóm con chuẩn tắc các phần tử tác động như ánh xạ đồng nhất trên mọi $V$ trong $\mathcal{D}$. Khi đó $\mathcal{D} \subseteq \mathcal{D}_N$, và ta chứng minh đẳng thức. Ta thay $G$ bằng $G/N$. Vậy ta có thể giả sử rằng chỉ $1$ tác động như ánh xạ đồng nhất trên mọi $V$ trong $\mathcal{D}$, và ta phải chứng minh $\mathcal{D} = \operatorname{Rep}_K(G)$.

*Bước 1: mỗi hàm trên $G$ là một hệ số.* Cho $B \subseteq K^G$ là tập tất cả các hàm $c_\xi(v)$ của @eq:tnfg-coefficient với $V$ trong $\mathcal{D}$. Tập này đóng với phép cộng, vì $c_\xi(v) + c_\zeta(w) = c_{(\xi, \zeta)}(v, w)$ đối với $V \oplus W$. Nó đóng với phép nhân theo phần 3 của @lem:tnfg-coefficients, và vật đơn vị $K$ cho $1 \in B$. Vậy $B$ là một đại số con. Đại số con này tách các điểm: với $x \neq y$, phần tử $x^{-1} y$ làm thay đổi một $v \in V$ nào đó với $V$ trong $\mathcal{D}$, và khi đó $\xi(xv) \neq \xi(yv)$ với một $\xi$ nào đó. Với mỗi $x$ và mỗi $y \neq x$, chọn $b_y \in B$ với $b_y(x) = 1$ và $b_y(y) = 0$. Tích của các $b_y$ là $\delta_x$, nên $B = K^G$.

*Bước 2: $K^G$ thuộc $\mathcal{D}$.* Theo bước 1, có $V$ trong $\mathcal{D}$, $v \in V$ và $\xi \in V^*$ với $c_\xi(v) = \delta_1$. Ảnh của $c_\xi \colon V \to K^G$ chứa mọi $g \delta_1 = \delta_{g^{-1}}$, nên $c_\xi$ là toàn ánh. Biểu diễn $K^G$ đẳng cấu với $K[G]$ qua $x \mapsto \delta_{x^{-1}}$. Đây là một môđun tự do, nên có một ánh xạ giữa các biểu diễn là nghịch đảo phải của $c_\xi$, và $K^G$ đẳng cấu với một vật con của $V$.

*Bước 3: mỗi $W$ thuộc $\mathcal{D}$.* Cho $\xi_1, \dots, \xi_m$ là một cơ sở của $W^*$. Ánh xạ $(c_{\xi_1}, \dots, c_{\xi_m}) \colon W \to (K^G)^m$ là đơn ánh, vì $c_{\xi_i}(w)(1) = \xi_i(w)$. Vậy $W$ đẳng cấu với một vật con của một vật của $\mathcal{D}$.
:::

Vậy với một nhóm hữu hạn, một $\mathcal{D}$ như thế cũng đóng với đối ngẫu và thương. Chẳng hạn, với $S_3$ và $K = \mathbb{C}$, các tổng của các bản sao của $K$ và của biểu diễn dấu $L$ lập thành phạm trù $\mathcal{D}_N$ với $N = A_3$.

Không thể bỏ các tổng trực tiếp: các biểu diễn tầm thường có số chiều nhiều nhất $1$ chứa vật đơn vị và đóng với vật con, tích tensor và đối ngẫu. Các biểu diễn có số chiều $0$ cho thấy rằng không thể bỏ vật đơn vị.

::: check chk:tnfg-homomorphisms
1. Cho $f(x) = g x g^{-1}$ trên $G$. Đưa ra một đẳng cấu monoidal từ hàm tử đồng nhất của $\operatorname{Rep}_K(G)$ đến $f^*$.
2. Nhóm con chuẩn tắc nào của $\mathbb{Z}/4$ ứng với phạm trù con đầy đủ gồm các tổng của những đường thẳng trên $\mathbb{C}$ mà trên đó phần tử sinh tác động bởi $1$ hoặc $-1$?
:::
