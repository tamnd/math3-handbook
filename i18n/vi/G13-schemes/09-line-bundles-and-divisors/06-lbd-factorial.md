---
title: "Khi hai loại khớp nhau"
source: content/G13-schemes/09-line-bundles-and-divisors/06-lbd-factorial.md
source_hash: "91b9fa24"
translator: agent
reviewed_by: ""
---

## Từ phương trình đến tổng

Trong mục này, $X$ là một lược đồ Noether nguyên chuẩn tắc. Cả hai loại ước đều có nghĩa trên nó. Cho $D$ là một ước Cartier với các phương trình địa phương $f_i$ trên $U_i$. Với một ước nguyên tố $Y$, chọn một $i$ có $Y \cap U_i \neq \varnothing$ và đặt $v_Y(D) = v_Y(f_i)$. Một cách chọn khác làm $f_i$ thay đổi một phần tử khả nghịch của $\mathcal{O}_{X, y}$, trong đó $y$ là điểm tổng quát của $Y$. Do đó
$$ [D] = \sum_Y v_Y(D)\,Y $$ {#eq:lbd-associated-weil}
được xác định. Tổng này hữu hạn theo @lem:lbd-finite, vì hữu hạn tập $U_i$ đã phủ $X$. Ánh xạ $D \mapsto [D]$ là một đồng cấu, và nó gửi ước chính của $f$ đến $\operatorname{div} f$. Vậy nó cho một đồng cấu $\operatorname{Pic}(X) \to \operatorname{Cl}(X)$.

::: definition def:lbd-factorial (Phân tích duy nhất địa phương)
Một **lược đồ phân tích duy nhất địa phương** là một lược đồ có mọi vành địa phương $\mathcal{O}_{X, x}$ là miền phân tích duy nhất.
:::

::: lean def:lbd-factorial
:::

::: theorem thm:lbd-factorial (Ước Weil và ước Cartier) {lean="none: phát biểu dùng các ước Cartier, mà Mathlib không có"}
Cho $X$ là một lược đồ Noether nguyên chuẩn tắc.

1. Ánh xạ $D \mapsto [D]$ từ các ước Cartier đến các ước Weil là đơn ánh, và $\operatorname{Pic}(X) \to \operatorname{Cl}(X)$ cũng vậy. Ước $D$ là hữu hiệu khi và chỉ khi $[D]$ là hữu hiệu.
2. Ánh xạ $D \mapsto [D]$ là song ánh khi và chỉ khi $X$ là phân tích duy nhất địa phương. Điều tương tự đúng với $\operatorname{Pic}(X) \to \operatorname{Cl}(X)$.
:::

::: proof
1. Nếu $[D] \geq 0$ thì mỗi $f_i$ chính quy tại các điểm có đối chiều một của $U_i$. Vậy $f_i \in \mathcal{O}_X(U_i)$ theo @cor:lbd-codim-one, và $D$ là hữu hiệu. Chiều ngược lại suy ra từ định nghĩa. Nếu $[D] = 0$ thì các $f_i$ là phần tử khả nghịch theo cùng hệ quả ấy, và $D = 0$. Nếu $[D] = \operatorname{div} f$ thì $D$ là ước Cartier chính của $f$, vì cả hai có cùng ảnh.

2. Trước hết, cho $X$ là phân tích duy nhất địa phương, và cho $Y$ là một ước nguyên tố. Chỉ cần tìm một ước Cartier $D$ có $[D] = Y$. Lấy $x \in X$. Nếu $x \in Y$ thì $Y$ được cho trong $\mathcal{O}_{X, x}$ bởi một iđêan nguyên tố có độ cao $1$, và iđêan này có một phần tử sinh $f_x \in \mathcal{O}_{X, x}$. Nếu $x \notin Y$, đặt $f_x = 1$. Các ước nguyên tố đi qua $x$ ứng với các iđêan nguyên tố có độ cao $1$ của $\mathcal{O}_{X, x}$. Vậy không ước nguyên tố nào đi qua $x$ xuất hiện trong $\operatorname{div} f_x - Y$. Bỏ đi khỏi $X$ hữu hạn ước nguyên tố có xuất hiện. Trên tập mở $U_x$ còn lại, $\operatorname{div} f_x$ và $Y$ trùng nhau. Trên $U_x \cap U_{x'}$, mọi cấp của $f_x/f_{x'}$ đều là $0$, nên nó là một phần tử khả nghịch ở đó theo @cor:lbd-codim-one. Do đó các $f_x$ là các phương trình địa phương của một ước Cartier $D$, và $[D] = Y$.

Ngược lại, giả sử mỗi ước nguyên tố là $[D]$ với một ước Cartier $D$. Lấy $x \in X$, và cho $\mathfrak{p}$ là một iđêan nguyên tố có độ cao $1$ của $B = \mathcal{O}_{X, x}$. Nó thuộc về một ước nguyên tố $Y$ đi qua $x$. Cho $Y = [D]$, và cho $f$ là một phương trình địa phương của $D$ gần $x$. Khi đó $\operatorname{div} f = V(\mathfrak{p})$ trên $\operatorname{Spec} B$. Theo chứng minh của @prop:lbd-factorial-ring, $\mathfrak{p} = (f)$. Vậy $B$ là một miền phân tích duy nhất theo @prop:kpit-ufd.

Nếu $\operatorname{Pic}(X) \to \operatorname{Cl}(X)$ là toàn ánh thì mỗi ước Weil là $[D] + \operatorname{div} f = [D + \operatorname{div} f]$. Vậy hai mệnh đề trong phần 2 tương đương với nhau.
:::

Mỗi [[regular-local-ring|vành địa phương chính quy]] là một miền phân tích duy nhất. Đây là một định lý của Auslander và Buchsbaum [@auslanderbuchsbaum1959], và ta không chứng minh nó ở đây. Vậy các ước Weil và các ước Cartier khớp nhau trên mỗi lược đồ Noether nguyên có các vành địa phương chính quy. Với $\mathbb{P}^n$ trên một trường, ta cần ít hơn, vì các $A_i$ là các vành đa thức và một địa phương hóa của một miền phân tích duy nhất cũng là một miền như vậy.

::: corollary cor:lbd-pic-pn (Các phân thớ đường trên không gian xạ ảnh) {lean="none: phát biểu dùng nhóm Picard của một lược đồ, mà Mathlib không có"}
Cho $k$ là một trường và $n \geq 1$. Khi đó $\operatorname{Pic}(\mathbb{P}^n_k) \cong \mathbb{Z}$, và nhóm này được sinh bởi $\mathcal{O}(1)$.
:::

::: proof
Theo @thm:lbd-factorial và @thm:lbd-class-pn, nhóm này là $\mathbb{Z}$ với phần tử sinh $\mathcal{O}(H)$, trong đó $H = V_+(x_0)$. Theo @ex:lbd-hyperplane, phần tử sinh này đẳng cấu với $\mathcal{O}(1)$.
:::

## Mặt nón

Nón bậc hai là ví dụ nhỏ nhất mà hai nhóm khác nhau (@fig:lbd-cone).

::: proposition prop:lbd-cone (Nón bậc hai) {lean="none: phát biểu dùng nhóm lớp của một lược đồ, mà thư viện này chưa phát biểu"}
Cho $k$ là một trường có đặc số bất kỳ, $A = k[u, v, w]/(uv - w^2)$ và $X = \operatorname{Spec} A$. Khi đó $X$ là chuẩn tắc. Đường thẳng $L = V(u, w)$ là một ước nguyên tố với $\operatorname{div} u = 2L$. Lớp của nó sinh ra $\operatorname{Cl}(X) \cong \mathbb{Z}/2$. Nhưng $\operatorname{Pic}(X) = 0$.
:::

::: proof
*Chuẩn tắc.* Mỗi phần tử của $A$ có một dạng duy nhất $a(u, v) + w\,b(u, v)$. Ánh xạ $u \mapsto s^2$, $v \mapsto t^2$, $w \mapsto st$ đến $k[s, t]$ gửi các đơn thức $u^iv^j$ và $wu^iv^j$ đến các đơn thức khác nhau. Vậy $A$ đẳng cấu với $k[s^2, t^2, st]$, vành các đa thức không có phần bậc lẻ. Vành này là đóng nguyên theo chứng minh trong @ex:vspc-cone-normal, vốn đúng trên mỗi trường.

*Lớp của $L$ sinh ra nhóm.* Ta có $A/(u, w) = k[v]$. Vậy $\mathfrak{p} = (u, w)$ là iđêan nguyên tố, và nó tối tiểu trên $(u)$, vì $w^2 = uv$. Độ cao của nó là $1$. Trong $A_{\mathfrak{p}}$, phần tử $v$ khả nghịch và $u = w^2/v$. Vậy $w$ sinh ra iđêan tối đại, $v_L(w) = 1$ và $v_L(u) = 2$. Không iđêan nguyên tố nào khác có độ cao $1$ chứa $u$. Do đó $\operatorname{div} u = 2L$. Phần bù của $L$ là phổ của $A_u = k[u, u^{-1}, w]$, một miền phân tích duy nhất. Theo @prop:lbd-open, $[L]$ sinh ra $\operatorname{Cl}(X)$, và $2[L] = 0$.

*Lớp này khác không, cả ở gần đỉnh.* Cho $\mathfrak{m} = (u, v, w)$ và $B = A_{\mathfrak{m}}$. Giả sử $\mathfrak{p}B = fB$. Không gian $\mathfrak{m}/\mathfrak{m}^2$ có cơ sở $u, v, w$, vì $uv - w^2$ không có hạng tử nào có bậc nhỏ hơn $2$. Các bội của $f$ có ảnh trong không gian này với số chiều nhiều nhất là $1$. Nhưng $u$ và $w$ độc lập tuyến tính. Đây là một mâu thuẫn. Vậy $\mathfrak{p}B$ không phải là iđêan chính, và do đó $\mathfrak{p}$ cũng không. Theo @prop:lbd-factorial-ring, hoặc theo chứng minh của nó, $L$ không phải là ước chính trên $X$, cũng không phải trên $\operatorname{Spec} B$.

*Các phân thớ đường.* Theo @thm:lbd-factorial, $\operatorname{Pic}(X)$ là một nhóm con của $\operatorname{Cl}(X) = \{0, [L]\}$. Nếu nó chứa $[L]$ thì $L = [D]$ với một ước Cartier $D$. Một phương trình địa phương của $D$ tại đỉnh sẽ làm cho $L$ là ước chính trên $\operatorname{Spec} B$. Vậy $\operatorname{Pic}(X) = 0$.
:::

::: figure fig:lbd-cone {fig=g13-lbd-cone width=0.85}
Mặt nón $uv = w^2$ và mặt phẳng $u = 0$. Mặt phẳng tiếp xúc với mặt nón dọc theo đường thẳng $L$, nên $u$ có cấp $2$ dọc theo $L$. Một mặt cắt ra $L$ với cấp $1$ tồn tại ở gần mỗi điểm của $L$, trừ đỉnh.
:::

::: example ex:lbd-projective-cone (Nón xạ ảnh)
Cho $Q = V_+(uv - w^2)$ trong $\mathbb{P}^3_k$ với các tọa độ $u, v, w, z$, và $L = V_+(u, w)$. Với $u \neq 0$ ta giải được ra $v$, nên $Q \setminus L \cong \mathbb{A}^2_k$. Điều tương tự đúng với $v \ne 0$, và $D_+(z) \cap Q$ là nón afin. Ba tập này là phổ của các miền nguyên chuẩn tắc, hai tập bất kỳ trong số chúng cắt nhau, và chúng phủ $Q$. Vậy $Q$ là nguyên và chuẩn tắc. Theo @prop:lbd-open, lớp của $L$ sinh ra $\operatorname{Cl}(Q)$. Nếu $mL = \operatorname{div} f$ thì $f$ là một phần tử khả nghịch trên $\mathbb{A}^2_k$, nên nó là hằng số và $m = 0$. Do đó $\operatorname{Cl}(Q) = \mathbb{Z}[L]$.

Với thiết diện phẳng $H = V_+(z)$, ta có $\operatorname{div}(u/z) = 2L - H$. Vậy $\mathcal{O}_Q(1) \cong \mathcal{O}_Q(H)$ có lớp $2$. Một bội lẻ của $L$ không phải là một ước Cartier, vì tại đỉnh $L$ không phải là ước Cartier còn $2L$ thì có. Vậy $\operatorname{Pic}(Q) = 2\mathbb{Z}$.
:::

::: check chk:lbd-factorial
1. Tìm các ước của $v$ và $w$ trên nón của @prop:lbd-cone, và kiểm tra rằng $\operatorname{div} u + \operatorname{div} v = 2\operatorname{div} w$.
2. Bó $\mathcal{I}_L$ của đường thẳng trên nón có một thớ thặng dư với số chiều $2$ tại một điểm. Đó là điểm nào? Bó $\mathcal{I}_L \otimes \mathcal{I}_L$ có khả nghịch tại điểm này không?
3. Chứng tỏ rằng $\operatorname{Pic}(\mathbb{A}^n_k) = 0$, và rằng $\operatorname{Pic}(X \setminus \{\text{đỉnh}\}) = \mathbb{Z}/2$ với nón $X$. Hãy dùng sự kiện là nón chỉ có một điểm mà vành địa phương tại đó không chính quy.
4. Cho $A = k[t^2, t^3]$. Chứng tỏ rằng vành địa phương tại điểm lùi không phải là một vành định giá rời rạc. Chứng tỏ rằng $t^2$ và $t^3$ xác định các ước Cartier hữu hiệu trên $\operatorname{Spec} A$, và tìm số chiều trên $k$ của các vành của chúng.
:::
