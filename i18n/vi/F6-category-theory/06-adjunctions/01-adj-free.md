---
title: Tự do và quên
source: content/F6-category-theory/06-adjunctions/01-adj-free.md
source_hash: "b9dfa4c8"
translator: agent
reviewed_by: ""
---

Một vật tự do là vật tổng quát nhất mà một tập phần tử sinh có thể cho. Mục này viết tính chất phổ dụng của nhóm tự do thành một song ánh giữa các tập hom, và kiểm tra rằng song ánh đó là tự nhiên. Nhóm abel tự do, môđun tự do và vành đa thức đi theo cùng một khuôn mẫu.

## Nhóm tự do

Cho $S$ là một tập. Nhóm tự do $F(S)$ là nhóm các từ rút gọn theo các chữ cái $s$ và $s^{-1}$ với $s \in S$ (A3, Chương 11). Mỗi chữ cái là một từ có độ dài một, nên có một ánh xạ
$$ \eta_S \colon S \to U(F(S)), \qquad s \mapsto s , $$
trong đó $U \colon \mathsf{Grp} \to \mathsf{Set}$ là hàm tử quên. Theo @ex:fnt-free, $F$ là một hàm tử $\mathsf{Set} \to \mathsf{Grp}$: một ánh xạ $u \colon S' \to S$ cho đồng cấu $F(u)$ thay mỗi chữ cái $s'$ bằng $u(s')$ rồi rút gọn.

A3 đã chứng minh tính chất phổ dụng của nhóm tự do (@thm:pres-universal): với một nhóm $G$ và một ánh xạ $f \colon S \to G$, có đúng một đồng cấu $\bar f \colon F(S) \to G$ với $\bar f(s) = f(s)$ với mọi $s \in S$. Bây giờ ta đọc điều này như một phát biểu về hai tập hom. Tập $\mathsf{Grp}(F(S), G)$ chứa các đồng cấu $F(S) \to G$, và tập $\mathsf{Set}(S, U(G))$ chứa mọi ánh xạ từ $S$ đến tập nền của $G$.

::: proposition prop:adj-free-group (Nhóm tự do như một song ánh giữa các tập hom)
Với mỗi tập $S$ và mỗi nhóm $G$, ánh xạ
$$ \varphi_{S, G} \colon \mathsf{Grp}(F(S), G) \to \mathsf{Set}(S, U(G)), \qquad h \mapsto U(h) \circ \eta_S , $$
là một song ánh. Nó tự nhiên theo $S$ và theo $G$: với các ánh xạ $u \colon S' \to S$ và các đồng cấu $k \colon G \to G'$,
$$ \varphi_{S', G'}(k \circ h \circ F(u)) = U(k) \circ \varphi_{S, G}(h) \circ u . $$
:::

::: proof
Ánh xạ $U(h) \circ \eta_S$ gửi $s$ đến $h(s)$, nên nó là thu hẹp của $h$ lên các chữ cái. Theo @thm:pres-universal, mỗi ánh xạ $f \colon S \to U(G)$ là thu hẹp của đúng một đồng cấu $\bar f$. Vậy $\varphi_{S, G}$ là toàn ánh, vì $f = \varphi_{S, G}(\bar f)$, và là đơn ánh, vì hai đồng cấu có cùng thu hẹp thì bằng nhau.

Về tính tự nhiên, cho $s' \in S'$. Đồng cấu $F(u)$ gửi chữ cái $s'$ đến chữ cái $u(s')$. Vậy
$$ (k \circ h \circ F(u))(s') = k(h(u(s'))) = \big(U(k) \circ \varphi_{S, G}(h) \circ u\big)(s') , $$
và hai ánh xạ $S' \to U(G')$ trùng nhau.
:::

::: lean prop:adj-free-group
:::

@fig:adj-free cho thấy song ánh này với $S = \{a, b\}$ và $G = S_3$. Cho $\varphi(a) = (1\,2)$ và $\varphi(b) = (1\,2\,3)$, và cho $\bar\varphi$ là đồng cấu mà các giá trị này xác định. Ta hợp thành các hoán vị từ phải sang trái, như trong A3. Vậy $\bar\varphi(ab) = (1\,2)(1\,2\,3) = (2\,3)$, vì $1 \mapsto 2 \mapsto 1$, $2 \mapsto 3 \mapsto 3$ và $3 \mapsto 1 \mapsto 2$. Tương tự, $\bar\varphi(ba) = (1\,3)$ và $\bar\varphi(b^2) = (1\,3\,2)$. Mọi phần tử của $S_3$ đều là một giá trị, nên $\bar\varphi$ là toàn ánh.

Song ánh này đếm các đồng cấu. Một ánh xạ $\{a, b\} \to S_3$ là một cặp phần tử của $S_3$, nên có $6^2 = 36$ đồng cấu $F(\{a, b\}) \to S_3$. Tổng quát, số đồng cấu từ nhóm tự do trên $n$ chữ cái đến một nhóm hữu hạn $G$ là $|G|^n$.

## Vì sao tính tự nhiên quan trọng

Bản thân một song ánh giữa hai tập hom nói lên rất ít: hai tập có cùng lực lượng luôn có các song ánh giữa chúng. Song ánh $\varphi$ hữu ích vì nó không phụ thuộc vào các lựa chọn. Phương trình của @prop:adj-free-group nói rằng ta có thể đổi tập phần tử sinh hoặc nhóm đích trước hoặc sau khi lấy $\varphi$, và nhận được cùng một kết quả.

Sau đây là một ứng dụng của tính tự nhiên theo $G$. Cho $h \colon F(S) \to G$ là một đồng cấu, và cho $k \colon G \to G'$ là một đồng cấu. Khi đó $k \circ h$ là đồng cấu có các giá trị trên các chữ cái là $k(h(s))$. Tính tự nhiên theo $S$ nói điều tương tự cho các phần tử sinh. Với phép nhúng $u \colon S' \to S$ của một tập con, $h \circ F(u)$ là thu hẹp của $h$ lên nhóm con sinh bởi $S'$, và các giá trị của nó trên các chữ cái là các giá trị của $h$.

Tính tự nhiên cũng xác định hoàn toàn song ánh. Theo bổ đề Yoneda (@cor:yon-covariant), một song ánh tự nhiên $\mathsf{Grp}(F(S), -) \cong \mathsf{Set}(S, U(-))$ được xác định bởi ảnh của $1_{F(S)}$. Ảnh này là $\eta_S$, ánh xạ gửi mỗi chữ cái đến chính nó. @sec:adj-definition biến nó thành đơn vị của phép liên hợp.

## Ba vật tự do khác

Cùng một chứng minh có hiệu lực mỗi khi một vật có một loại cơ sở nào đó. Trong mỗi trường hợp, một hàm tử quên $U$ có một hàm tử tự do $F$ đi theo chiều ngược lại. Một ánh xạ từ một tập $S$ đến $U(Y)$ mở rộng theo đúng một cách thành một cấu xạ từ $F(S)$ đến $Y$.

::: example ex:adj-free-three (Nhóm abel tự do, môđun tự do và vành đa thức)
1. *Nhóm abel tự do.* Với một tập $S$, cho $\mathbb{Z}^{(S)}$ là nhóm các hàm $S \to \mathbb{Z}$ bằng không bên ngoài một tập hữu hạn, với cơ sở $e_s$ (@ex:fnt-free). Với $S$ hữu hạn, nó là [[free-abelian-group|nhóm abel tự do]] với một cơ sở gồm $|S|$ phần tử (A3, @def:fab-free-abelian). Với một nhóm abel $A$, một đồng cấu $h \colon \mathbb{Z}^{(S)} \to A$ được xác định bởi các giá trị $h(e_s)$, và mọi cách chọn giá trị đều xảy ra. Vậy $h \mapsto (s \mapsto h(e_s))$ là một song ánh $\mathsf{Ab}(\mathbb{Z}^{(S)}, A) \cong \mathsf{Set}(S, U(A))$.
2. *Môđun tự do.* Cho $R$ là một vành. Môđun $R^{(S)}$ là một [[free-module|môđun tự do]] với cơ sở $(e_s)_{s \in S}$. Theo A4, @thm:modh-free-universal, một ánh xạ $R$-tuyến tính $R^{(S)} \to N$ cũng chính là một họ $(n_s)$ các phần tử của $N$. Vậy $\mathsf{Mod}_R(R^{(S)}, N) \cong \mathsf{Set}(S, U(N))$. Phần 1 là trường hợp $R = \mathbb{Z}$.
3. *Vành đa thức.* Cho $A$ là một vành giao hoán. Theo A4, @prop:pring-universal với $R = \mathbb{Z}$, một đồng cấu vành $\mathbb{Z}[x] \to A$ được xác định bởi ảnh của $x$, và mọi ảnh đều xảy ra, vì đồng cấu $\mathbb{Z} \to A$ là duy nhất. Vậy $\mathsf{CRing}(\mathbb{Z}[x], A) \cong \mathsf{Set}(\{x\}, U(A))$. Bằng quy nạp theo $n$, điều tương tự đúng cho [[polynomial-ring|vành đa thức]] $n$ biến: $\mathsf{CRing}(\mathbb{Z}[x_1, \dots, x_n], A) \cong \mathsf{Set}(\{x_1, \dots, x_n\}, U(A))$. Với một tập $S$ bất kỳ, cho $\mathbb{Z}[S]$ là vành các đa thức theo các biến $x_s$ với $s \in S$. Mỗi đa thức chỉ chứa hữu hạn biến, nên trường hợp hữu hạn cho $\mathsf{CRing}(\mathbb{Z}[S], A) \cong \mathsf{Set}(S, U(A))$.

Trong mỗi trường hợp, song ánh là phép thu hẹp lên các phần tử sinh, và tính tự nhiên được kiểm tra như trong @prop:adj-free-group.
:::

Thêm một trường hợp nữa là vị nhóm tự do. Với một tập $S$, cho $S^\ast$ là tập các từ hữu hạn $s_1 s_2 \cdots s_n$ theo các chữ cái của $S$, với từ rỗng là phần tử đơn vị và phép ghép nối là phép nhân. Một đồng cấu vị nhóm $h \colon S^\ast \to M$ phải gửi $s_1 \cdots s_n$ đến $h(s_1) \cdots h(s_n)$, và mọi giá trị $h(s)$ đều cho một đồng cấu theo công thức này. Vậy $\mathsf{Mon}(S^\ast, M) \cong \mathsf{Set}(S, U(M))$. Ở đây không cần rút gọn, vì không có nghịch đảo nào để triệt tiêu.

## Các vật không có dạng tự do

Không phải hàm tử quên nào cũng có một hàm tử tự do. Một trường sinh bởi một tập $S$ sẽ là một trường $K(S)$ cùng một ánh xạ $S \to K(S)$, sao cho mọi ánh xạ $S \to L$ vào một trường $L$ mở rộng thành đúng một đồng cấu trường $K(S) \to L$. Lấy $S = \varnothing$. Khi đó $K(\varnothing)$ có đúng một đồng cấu đến mỗi trường. Một đồng cấu trường là đơn ánh, và nó bảo toàn đặc số. Vậy $K(\varnothing)$ có ánh xạ đến cả $\mathbb{F}_2$ và $\mathbb{Q}$, hai trường có đặc số $2$ và $0$. Điều này không thể xảy ra, nên hàm tử quên từ các trường đến các tập không có hàm tử tự do. @sec:adj-preserves đưa ra một phép thử tổng quát thuộc loại này.

::: check chk:adj-free
1. Có bao nhiêu đồng cấu từ nhóm tự do trên $3$ chữ cái đến $\mathbb{Z}/2$? Từ nhóm abel tự do $\mathbb{Z}^3$ đến $\mathbb{Z}/2$?
2. Cho $\varphi(a) = (1\,2)$ và $\varphi(b) = (1\,2\,3)$, như trong @fig:adj-free. Tính $\bar\varphi(a b a^{-1})$.
3. Cho $u \colon \{c\} \to \{a, b\}$ gửi $c$ đến $b$. Mô tả đồng cấu $F(u) \colon F(\{c\}) \to F(\{a, b\})$, và dùng @prop:adj-free-group để tính $\varphi(\bar\varphi \circ F(u))$ với $\bar\varphi$ của @fig:adj-free.
:::
