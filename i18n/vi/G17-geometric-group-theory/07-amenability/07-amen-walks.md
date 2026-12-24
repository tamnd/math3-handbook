---
title: "Bước ngẫu nhiên"
source: content/G17-geometric-group-theory/07-amenability/07-amen-walks.md
source_hash: "d4341e1c"
translator: agent
reviewed_by: ""
---

Một người đi đứng tại đỉnh $1$ của đồ thị Cayley. Ở mỗi bước, người đó chọn một trong $|S|$ phần tử sinh, mỗi phần tử với cùng xác suất, và đi từ $x$ đến $xs$. Trong lưới phẳng, người đó quay về hết lần này đến lần khác. Trong cây, có ba lối đi ra xa $1$ và chỉ có một lối quay về.

::: definition def:amen-walk (Bước ngẫu nhiên đơn giản trên một nhóm)
**Bước ngẫu nhiên đơn giản trên một nhóm** $G$ đối với $S$ xuất phát tại $X_0 = 1$ và có $X_n = s_1s_2 \cdots s_n$, trong đó các chữ cái $s_i$ được chọn độc lập và đều từ $S$. Vậy
$$ p_n(x) = P(X_n = x) = \frac{1}{|S|^n} \, \big| \{ (s_1, \dots, s_n) \in S^n : s_1 \cdots s_n = x \} \big| . $$ {#eq:amen-walk}
Số $p_n(1)$ là *xác suất quay lại* sau $n$ bước.
:::

Cho $\delta_x$ là hàm có giá trị $1$ tại $x$ và $0$ tại mọi điểm khác. Nói riêng, $\delta_1$ ứng với phần tử $1$ của nhóm. Theo @eq:amen-average, $(A^n\delta_1)(x)$ là xác suất để $xs_1 \cdots s_n = 1$, nên nó là $p_n(x^{-1})$. Đọc từ $s_1 \cdots s_n$ theo chiều ngược lại với các chữ cái nghịch đảo. Vì $S$ đối xứng, điều này cho thấy $p_n(x^{-1}) = p_n(x)$. Do đó
$$ p_n(x) = (A^n\delta_1)(x) , \qquad p_n(1) = \langle A^n\delta_1, \delta_1 \rangle . $$ {#eq:amen-return}
Trong một đồ thị Cayley hai phía, chẳng hạn của $\mathbb{Z}^2$ hoặc của $F_2$, không thể quay lại sau một số lẻ bước. Vì vậy ta xét các số chẵn.

::: example ex:amen-return-free (Các lần quay lại trong nhóm tự do)
Trong $F_2$ có $4$ từ độ dài $2$ với giá trị $1$. Với độ dài $4$ có $28$ từ: sau $sts'$ với $|sts'| = 1$, chữ cái cuối cùng đã được xác định. Nếu $t = s^{-1}$, thì $s'$ là tùy ý, và ta được $16$ từ. Nếu $t \neq s^{-1}$, thì có $4 \cdot 3$ cách chọn và $s' = t^{-1}$. Với độ dài $6$ có $232$ từ. Các xác suất quay lại là
$$ p_2(1) = \tfrac{4}{16} = \tfrac14 , \qquad p_4(1) = \tfrac{28}{256} = \tfrac{7}{64} , \qquad p_6(1) = \tfrac{232}{4096} . $$
Trong $\mathbb{Z}^2$, các số từ tương ứng là $4$, $36$ và $400$.
:::

::: theorem thm:amen-return (Xác suất quay lại cho chuẩn)
Dãy $p_{2n}(1)^{1/2n}$ hội tụ, và
$$ \lim_{n \to \infty} p_{2n}(1)^{1/2n} = \|A\| . $$ {#eq:amen-return-limit}
Vậy $G$ là amenable khi và chỉ khi các xác suất quay lại $p_{2n}(1)$ không giảm theo hàm mũ.
:::

Số $\langle A^{2n}\delta_1, \delta_1 \rangle$ không quá $\|A\|^{2n}$. Chiều kia là điểm chính của định lý: chỉ một vectơ $\delta_1$ phải nhìn thấy toàn bộ chuẩn. Điều này được là vì mọi vectơ $\delta_x$ đều giống nhau.

::: proof
Với $f \in \ell^2(G)$, đặt $r_n(f) = \|A^nf\|$. Vì $A$ tự liên hợp, $\|A^nf\|^2 = \langle A^{n-1}f, A^{n+1}f \rangle$, nên
$$ r_n(f)^2 \leq r_{n-1}(f) \, r_{n+1}(f) \qquad \text{với } n \geq 1 . $$ {#eq:amen-convex}
Nếu $Af \neq 0$, thì không số $r_n(f)$ nào bằng $0$. Thật vậy, từ $r_{n+1}(f) = 0$ và @eq:amen-convex ta được $r_n(f) = 0$, và cứ như vậy xuống đến $r_1(f) = 0$. Trong trường hợp này, @eq:amen-convex nói rằng các thương $r_{n+1}(f) / r_n(f)$ tăng.

*Giới hạn.* Ta có $A\delta_1 \neq 0$ và $r_n(\delta_1)^2 = \langle A^{2n}\delta_1, \delta_1 \rangle = p_{2n}(1)$. Các thương $r_{n+1}(\delta_1) / r_n(\delta_1)$ tăng và không quá $\|A\|$. Gọi $r \leq \|A\|$ là giới hạn của chúng. Số $r_n(\delta_1)$ là tích của $n$ thương đầu tiên, vì $r_0(\delta_1) = 1$. Vậy $r_n(\delta_1) \leq r^n$, và $r_n(\delta_1)^{1/n} \to r$. Điều này có nghĩa là $p_{2n}(1)^{1/2n} \to r$.

*Giới hạn không quá nhỏ.* Ta chứng tỏ rằng $\|Af\| \leq r\|f\|$ với mỗi $f$ có giá hữu hạn. Điều này cho $\|A\| \leq r$. Toán tử $A$ giao hoán với các phép tịnh tiến $(g \cdot f)(x) = f(g^{-1}x)$, vì chúng tác động từ phía bên kia. Các phép này không làm thay đổi chuẩn, và $x \cdot \delta_1 = \delta_x$. Vậy $r_n(\delta_x) = r_n(\delta_1) \leq r^n$ với mỗi $x$. Với $f = \sum f(x)\delta_x$, bất đẳng thức tam giác cho
$$ r_n(f) \leq \sum_x |f(x)| \, r_n(\delta_x) \leq C r^n , \qquad C = \sum_x |f(x)| . $$
Giả sử $\|Af\| = q\|f\|$ với $q > r$. Khi đó thương thứ nhất $r_1(f) / r_0(f)$ là $q$, và các thương sau ít nhất là $q$. Vậy $r_n(f) \geq q^n\|f\|$, và số này lớn hơn $Cr^n$ khi $n$ lớn. Đây là một mâu thuẫn.

*Nhóm amenable.* Theo @thm:amen-kesten, $G$ là amenable khi và chỉ khi giới hạn là $1$. Nếu giới hạn nhỏ hơn $1$, thì $p_{2n}(1) \leq \|A\|^{2n}$ giảm theo hàm mũ.
:::

Vậy với $F_2$, xác suất để người đó ở nhà sau $2n$ bước không quá $(\frac34)^n$, và cơ số $\frac34$ là chính xác. Với $\mathbb{Z}$, xác suất này khoảng $1/\sqrt{\pi n}$ (@exr:amen-return-integers). Trong $L_2$, số đỉnh của một hình cầu tăng theo hàm mũ, nhưng xác suất quay lại vẫn không nhỏ theo hàm mũ, vì $L_2$ là amenable. @fig:amen-return cho thấy các căn phân biệt những nhóm này chậm đến mức nào.

::: figure fig:amen-return {fig=g17-amen-return width=1.0}
Các căn $p_{2n}(1)^{1/2n}$ từ các phép đếm chính xác. Các phần tử sinh là $\pm e_1, \pm e_2$ của $\mathbb{Z}^2$, $x^{\pm 1}, y^{\pm 1}$ trong nhóm Heisenberg, $a, t^{\pm 1}$ trong $L_2$ và cơ sở của $F_2$. Ba trong số các dãy tiến đến $1$. Dãy ứng với $F_2$ tiến đến $\frac{\sqrt3}{2}$, là đường nằm ngang đứt nét.
:::

::: check chk:amen-walks
1. Tính $p_2(1)$ cho mỗi nhóm và mỗi tập đối xứng $S$.
2. Cho $G$ hữu hạn với $S = G$. Tính $p_n(1)$ với mọi $n \geq 1$ và kiểm tra @eq:amen-return-limit.
3. Các căn đầu tiên của $F_2$ là $0.5$, $0.5751$ và $0.6197$. Chúng chứng minh điều gì về $\|A\|$? Hữu hạn căn có thể chứng minh rằng một nhóm không amenable không?
:::
