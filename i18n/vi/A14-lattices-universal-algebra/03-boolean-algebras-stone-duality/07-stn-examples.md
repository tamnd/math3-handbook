---
title: "Ba ví dụ"
source: content/A14-lattices-universal-algebra/03-boolean-algebras-stone-duality/07-stn-examples.md
source_hash: "4e4eb673"
translator: agent
reviewed_by: ""
---

Mục này tính các không gian Stone: của đại số hữu hạn-đối hữu hạn, của các đại số Boole tự do, và của các đại số đếm được không có nguyên tử.

## Đại số hữu hạn-đối hữu hạn

::: example ex:stn-finite-cofinite (Không gian Stone của đại số hữu hạn-đối hữu hạn)
Cho $A = \operatorname{FC}(\mathbb{N})$. Với $n \in \mathbb{N}$, cho $U_n$ là siêu lọc chính gồm các tập chứa $n$. Cho $U_\infty$ là tập các tập đối hữu hạn. Nó là một lọc thực sự, và với mỗi $a \in A$, tập $a$ hoặc tập $\mathbb{N} \setminus a$ là đối hữu hạn. Vậy $U_\infty$ là một siêu lọc theo @prop:stn-prime-ultrafilter.

Không có siêu lọc nào khác. Cho $U$ là một siêu lọc. Giả sử $U$ chứa một tập hữu hạn $a$. Khi đó $a$ là hợp của hữu hạn tập $\{n\}$, và $U$ chứa một trong các tập đó, vì $U$ nguyên tố. Khi đó $U \supseteq U_n$, nên $U = U_n$. Nếu $U$ không chứa tập hữu hạn nào, thì nó chứa phần bù của mỗi tập hữu hạn, nên $U \supseteq U_\infty$ và $U = U_\infty$.

Vậy $S(A) = \{U_n : n \in \mathbb{N}\} \cup \{U_\infty\}$. Với một tập hữu hạn $a$, tập $\widehat{a}$ là tập hữu hạn gồm các $U_n$ với $n \in a$. Với một tập đối hữu hạn $a$, nó là tập các $U_n$ với $n \in a$, cùng với $U_\infty$. Qua $n \mapsto U_n$ và $\infty \mapsto U_\infty$, các tập này trở thành các tập con hữu hạn của $\mathbb{N}$ và các tập chứa $\infty$ và chỉ thiếu hữu hạn số tự nhiên. Chúng lập thành một cơ sở của $\mathbb{N}^*$, nên song ánh này là một phép đồng phôi. Vậy $S(\operatorname{FC}(\mathbb{N}))$ là không gian $\mathbb{N}^*$ của @sec:stn-opening, với siêu lọc không chính là điểm ở vô cực.
:::

::: example ex:stn-inclusion-dual (Đối ngẫu của một ánh xạ bao hàm)
Cho $\iota \colon \operatorname{FC}(\mathbb{N}) \to \mathcal{P}(\mathbb{N})$ là ánh xạ bao hàm. Theo @ex:stn-beta-n và @ex:stn-finite-cofinite, ánh xạ đối ngẫu của nó đi từ $\beta \mathbb{N}$ tới $\mathbb{N}^*$, và $\iota^*(U) = U \cap \operatorname{FC}(\mathbb{N})$. Siêu lọc chính của $n$ được biến thành $U_n$. Một siêu lọc không chính $U$ trên $\mathbb{N}$ không chứa tập hữu hạn nào, như ở trên, nên nó chứa mọi tập đối hữu hạn, và nó được biến thành $U_\infty$. Vậy $\iota^*$ giữ nguyên các điểm của $\mathbb{N}$ và biến toàn bộ $\beta \mathbb{N} \setminus \mathbb{N}$ thành $\infty$. Nó là toàn ánh, đúng như @thm:stn-maps (4) dự đoán cho một đồng cấu đơn ánh.
:::

## Đại số Boole tự do

::: definition def:stn-free (Đại số Boole tự do) {lean="none: Mathlib has BooleanAlgebra at commit fc4f59e577f and no free Boolean algebra on a set; the tie waits for Math3/A14/Ch03Stone.lean"}
Cho $G$ là một tập. Một **đại số Boole tự do** trên $G$ là một đại số Boole $F$ cùng với một ánh xạ $e \colon G \to F$ có tính chất sau. Với mỗi đại số Boole $B$ và mỗi ánh xạ $g \colon G \to B$, chỉ có đúng một đồng cấu $h \colon F \to B$ với $h \circ e = g$.
:::

Hai đại số Boole tự do trên $G$ đẳng cấu với nhau, qua một phép đẳng cấu khớp hai ánh xạ $e$. Chứng minh thông thường áp dụng định nghĩa cho mỗi đại số và cho ánh xạ đồng nhất. Đối ngẫu Stone tìm ra một đại số cụ thể.

::: proposition prop:stn-free (Đại số Boole tự do) {lean="none: Mathlib has TopologicalSpace.Clopens at commit fc4f59e577f and no free Boolean algebra; the tie waits for Math3/A14/Ch03Stone.lean"}
Cho $G$ là một tập, và với $x \in G$, cho $e(x)$ là tập vừa mở vừa đóng gồm các điểm $s$ của khối lập phương Cantor $2^G$ với $s(x) = 1$. Khi đó $\operatorname{Clop} 2^G$ cùng với ánh xạ $e$ là một đại số Boole tự do trên $G$. Nếu $G$ có $n$ phần tử thì đại số này có $2^{2^n}$ phần tử.
:::

::: proof
Cho $g \colon G \to B$ là một ánh xạ vào một đại số Boole. Với một siêu lọc $V$ của $B$, định nghĩa $\varphi(V) \in 2^G$ bởi $\varphi(V)(x) = 1$ khi $g(x) \in V$, và bằng $0$ trong trường hợp còn lại. Nghịch ảnh qua $\varphi$ của tập $\{s : s(x) = 1\}$ là $\widehat{g(x)}$, và nghịch ảnh của phần bù của nó là $\widehat{g(x)'}$. Vậy mỗi tọa độ của $\varphi$ liên tục, và $\varphi \colon S(B) \to 2^G$ liên tục (@thm:spq-product-universal). Cho $\alpha(b) = \widehat{b}$, một đẳng cấu từ $B$ lên $\operatorname{Clop} S(B)$ theo @thm:stn-stone-space, định lý dựa trên @thm:bool-ultrafilter-lemma. Đặt $h(K) = \alpha^{-1}(\varphi^{-1}(K))$ với $K \in \operatorname{Clop} 2^G$. Khi đó $h$ là một đồng cấu, và $h(e(x)) = \alpha^{-1}(\widehat{g(x)}) = g(x)$.

Về tính duy nhất, cho $H \subseteq G$ hữu hạn và $s \colon H \to \{0, 1\}$. Trụ $[s]$ là giao của các tập $e(x)$ với $s(x) = 1$ và các phần bù của các tập $e(x)$ với $s(x) = 0$, với $x \in H$. Một tập vừa mở vừa đóng là một hợp của các trụ, và nó compact, nên nó là một hợp hữu hạn của các trụ. Vậy mỗi phần tử của $\operatorname{Clop} 2^G$ được dựng từ các tập $e(x)$ bằng hữu hạn phép toán. Hai đồng cấu trùng nhau trên các tập $e(x)$ thì trùng nhau trên mọi phần tử.

Nếu $G$ có $n$ phần tử thì $2^G$ là một không gian rời rạc hữu hạn có $2^n$ điểm, và các tập vừa mở vừa đóng của nó là tất cả $2^{2^n}$ tập con của nó.
:::

@fig:stn-free vẽ trường hợp hai phần tử sinh. Với một tập vô hạn $G$, đại số này không có nguyên tử. Thật vậy, một trụ khác rỗng $[s]$ với $s \colon H \to \{0, 1\}$ chứa một trụ khác rỗng nhỏ hơn, trụ này cố định thêm một tọa độ ngoài $H$.

::: figure fig:stn-free {fig=a14-stn-free width=0.8}
Không gian $2^{\{x, y\}}$ có bốn điểm. Các phần tử sinh $e(x)$ và $e(y)$ là cột bên phải và hàng trên cùng. Mỗi tập con trong $16$ tập con là tập vừa mở vừa đóng và là một hợp của bốn nguyên tử $e(x) \cap e(y)$, $e(x) \cap e(y)'$, $e(x)' \cap e(y)$ và $e(x)' \cap e(y)'$.
:::

## Đại số đếm được không có nguyên tử

Một đại số Boole là *không có nguyên tử* khi nó không có nguyên tử nào. Đại số $\operatorname{Clop} C$ của tập Cantor đếm được theo @ex:stn-cantor-clopen, và không có nguyên tử, vì mỗi mảnh mức $n$ chứa hai mảnh mức $n + 1$. Đại số tự do $\operatorname{Clop} 2^{\mathbb{N}}$ là một ví dụ khác, vì tập các trụ đếm được. Định lý tiếp theo chỉ ra rằng hai đại số này đẳng cấu với nhau.

::: theorem thm:stn-cantor (Đại số Boole đếm được không có nguyên tử) {lean="none: Mathlib has BooleanAlgebra and IsAtom at commit fc4f59e577f and no form of this theorem; the tie waits for Math3/A14/Ch03Stone.lean"}
1. Hai đại số Boole bất kỳ đếm được, không có nguyên tử (và có $0 \ne 1$) đều đẳng cấu với nhau.
2. Mỗi không gian khả mêtric compact khác rỗng, không chiều và không có điểm cô lập đều đồng phôi với tập Cantor.
:::

Đây là kế hoạch chứng minh (1).

- Một đại số không có nguyên tử với $0 \ne 1$ là vô hạn, vì một phần tử khác không tối tiểu của một đại số hữu hạn là một nguyên tử. Vậy ta liệt kê các phần tử của hai đại số $A$ và $B$ thành $a_0, a_1, \dots$ và $b_0, b_1, \dots$.
- Dựng các đại số con hữu hạn $A_0 \subseteq A_1 \subseteq \dots$ của $A$ và các đẳng cấu $h_k$ từ $A_k$ lên các đại số con của $B$, mỗi $h_{k+1}$ là một mở rộng của $h_k$.
- Ở bước $2k$, đưa $a_k$ vào miền xác định. Ở bước $2k + 1$, đưa $b_k$ vào ảnh. Một bổ đề làm được cả hai bước.
- Hợp của các ánh xạ $h_k$ là phép đẳng cấu.

::: proof
*Bổ đề.* Cho $D \subseteq A$ là một đại số con hữu hạn, cho $h$ là một đẳng cấu từ $D$ lên một đại số con của $B$, và cho $a \in A$. Ta mở rộng $h$ lên một đại số con hữu hạn $E$ chứa $D$ và $a$. Cho $p_1, \dots, p_m$ là các nguyên tử của $D$; khi đó mỗi phần tử của $D$ là hội của một tập duy nhất gồm các nguyên tử đó (@thm:bool-finite-representation). Với mỗi $i$, nếu $p_i \wedge a$ và $p_i \wedge a'$ đều khác không, thì $h(p_i) \ne 0$ không là nguyên tử của $B$. Vậy có một $c_i$ với $0 < c_i < h(p_i)$. Ta biến $p_i \wedge a$ thành $c_i$ và biến $p_i \wedge a'$ thành $h(p_i) \wedge c_i'$. Ảnh thứ hai khác $0$, vì nếu không thì $h(p_i) \le c_i$. Nếu một trong hai phần tử $p_i \wedge a$ và $p_i \wedge a'$ bằng $0$, thì phần tử kia là $p_i$, và ta biến nó thành $h(p_i)$.

Gọi các phần tử khác không $p_i \wedge a$ và $p_i \wedge a'$ là các nguyên tử mới. Chúng đôi một rời nhau, và hội của chúng là $1$. Vậy các hội của các tập nguyên tử mới lập thành một đại số con $E$. Phần bù của một hội như vậy là hội của các nguyên tử mới còn lại. Đại số con này có nhiều nhất $2^{2m}$ phần tử. Nó chứa $p_i = (p_i \wedge a) \vee (p_i \wedge a')$ và $a = \bigvee_i (p_i \wedge a)$, và các nguyên tử của nó là các nguyên tử mới. Ảnh của chúng khác không. Ảnh của $p_i \wedge a$ và của $p_i \wedge a'$ rời nhau, và hội của chúng là $h(p_i)$, vì $c_i \le h(p_i)$. Với $i \ne j$, chúng nằm dưới $h(p_i)$ và $h(p_j)$, và $h(p_i) \wedge h(p_j) = h(0) = 0$. Vậy mọi ảnh đôi một rời nhau, và hội của chúng là $h(p_1) \vee \dots \vee h(p_m) = h(1) = 1$. Biến mỗi hội của các nguyên tử mới thành hội của các ảnh của chúng. Ánh xạ này là một đẳng cấu từ $E$ lên một đại số con của $B$. Thật vậy, ở cả hai phía, mỗi phần tử là hội của một tập duy nhất gồm các phần tử này, và phần bù của nó là hội của các phần tử còn lại. Ánh xạ này mở rộng $h$.

*Phép dựng.* Cho $A_0 = \{0, 1\}$ và $h_0(0) = 0$, $h_0(1) = 1$, và cho $A_k$ là miền xác định của $h_k$. Khi đã có $h_{2k}$, bổ đề, áp dụng cho $h_{2k}$ và $a_k$, cho ta $h_{2k+1}$. Khi đã có $h_{2k+1}$, ánh xạ ngược $g$ của nó là một đẳng cấu từ một đại số con hữu hạn của $B$ lên $A_{2k+1}$. Bổ đề, áp dụng cho $g$ và $b_k$ với vai trò của $A$ và $B$ đổi chỗ cho nhau, cho ta một mở rộng $g_1$ của $g$ có miền xác định chứa $b_k$. Cho $h_{2k+2}$ là ánh xạ ngược của $g_1$. Nó mở rộng $h_{2k+1}$, và ảnh của nó chứa $b_k$. Mỗi lần chọn một phần tử $c_i$, ta có thể lấy phần tử có chỉ số nhỏ nhất trong danh sách, nên chứng minh không có lựa chọn tùy ý nào. Cho $h$ là hợp của mọi ánh xạ $h_k$. Miền xác định của nó là $A$, và ảnh của nó là $B$. Hai phần tử bất kỳ nằm trong cùng một $A_k$, nên $h$ bảo toàn các phép toán và là đơn ánh. Điều này chứng minh (1).

Với (2), cho $X$ là một không gian như vậy. Nó compact, nên nó là một không gian Lindelöf, và nó thỏa tiên đề đếm được thứ hai theo @prop:metz-necessary. Cho $\mathcal{B}$ là một cơ sở đếm được. Một tập vừa mở vừa đóng là một hợp của các thành viên của $\mathcal{B}$, và nó compact, nên nó là một hợp hữu hạn của các thành viên đó. Vậy $\operatorname{Clop} X$ đếm được. Cho $K$ là một tập vừa mở vừa đóng khác rỗng và $x \in K$. Vì $x$ không cô lập, $K$ có một điểm $y \ne x$. Có một tập vừa mở vừa đóng $L$ chứa $x$ và không chứa $y$, nên $\varnothing \ne K \cap L \ne K$, và $K$ không là nguyên tử. Vậy $\operatorname{Clop} X$ đếm được và không có nguyên tử, với $\varnothing \ne X$. Tập Cantor là một không gian như vậy, theo @thm:cpt-cantor-set và @ex:stn-cantor-clopen. Theo (1), $\operatorname{Clop} X \cong \operatorname{Clop} C$. Theo @thm:stn-recover và @thm:stn-maps, $X \cong S(\operatorname{Clop} X) \cong S(\operatorname{Clop} C) \cong C$.
:::

Theo @prop:stn-boolean-space, phần (2) là định lý Brouwer, mà N3 phát biểu nhưng không chứng minh (@sec:mcon-components). Áp dụng cho $2^{\mathbb{N}}$, phần (2) lại cho ta phép đồng phôi của @thm:tych-cantor-cube, qua một ánh xạ khác.

::: example ex:stn-back-and-forth (Các bước đầu của lập luận qua lại)
Cho $A = \operatorname{Clop} C$ và $B = \operatorname{Clop} 2^{\mathbb{N}}$. Ký hiệu trụ gồm các dãy bắt đầu bằng từ $t$ là $[t]$, và ký hiệu $C \cap [u, v]$ là $C[u, v]$. Giả sử $a_0 = C[0, \frac{1}{3}]$ và $b_0 = [01] \cup [11]$, tập các dãy có số hạng thứ hai bằng $1$.

Bước 0: nguyên tử $C$ của $A_0$ có giao khác rỗng với $a_0$ và với phần bù của nó. Chọn $c = [0]$ nằm dưới $h_0(C) = 2^{\mathbb{N}}$. Khi đó $h_1$ biến $C[0, \frac{1}{3}]$ thành $[0]$ và biến $C[\frac{2}{3}, 1]$ thành $[1]$.

Bước 1: phần tử $b_0$ tách cả hai nguyên tử $[0]$ và $[1]$ của ảnh. Ở phía $A$, chọn $C[0, \frac{1}{9}]$ nằm dưới $C[0, \frac{1}{3}]$, và $C[\frac{2}{3}, \frac{7}{9}]$ nằm dưới $C[\frac{2}{3}, 1]$. Khi đó $h_2$ biến $C[0, \frac{1}{9}]$, $C[\frac{2}{9}, \frac{1}{3}]$, $C[\frac{2}{3}, \frac{7}{9}]$ và $C[\frac{8}{9}, 1]$ thành $[01]$, $[00]$, $[11]$ và $[10]$.

@fig:stn-back-and-forth vẽ các ánh xạ $h_0$, $h_1$ và $h_2$. Ở đây các lựa chọn là của chúng ta. Các lựa chọn này đã khác với ánh xạ của @thm:tych-cantor-cube. Ánh xạ đó đi từ $2^{\mathbb{N}}$ tới $C$, và ánh xạ ngược của nó biến $C[0, \frac{1}{9}]$ thành $[00]$.
:::

::: figure fig:stn-back-and-forth {fig=a14-stn-back-and-forth width=0.9}
Các ánh xạ $h_0$, $h_1$ và $h_2$ của lập luận qua lại. Đường trên của mỗi hàng vẽ các tập vừa mở vừa đóng của tập Cantor, và đường dưới vẽ các tập vừa mở vừa đóng của $2^{\mathbb{N}}$. Đường dưới vẽ trụ $[t]$ thành khoảng gồm các phân số nhị phân bắt đầu bằng $t$. Ở mỗi bước, ánh xạ khớp các nguyên tử của các đại số con hữu hạn ở hai phía. Phần tử mới tách một số nguyên tử ở cả hai phía.
:::

::: check chk:stn-examples

1. Đại số Boole tự do trên ba phần tử sinh có bao nhiêu phần tử, và bao nhiêu nguyên tử?
2. $\operatorname{FC}(\mathbb{N})$ có phải là một đại số không có nguyên tử không?
:::
