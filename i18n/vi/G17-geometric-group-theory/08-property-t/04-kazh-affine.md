---
title: "Các tác động lên không gian Hilbert"
source: content/G17-geometric-group-theory/08-property-t/04-kazh-affine.md
source_hash: "c0c6d8f7"
translator: agent
reviewed_by: ""
---

Một biểu diễn unita luôn giữ cố định vectơ $0$. Một tác động bằng các phép đẳng cự không tuyến tính thì không nhất thiết giữ cố định một điểm: $\mathbb{Z}$ tác động lên $\mathbb{R}$ bởi $x \mapsto x + k$. Trong mục này, ta chứng minh rằng tính chất (T) là một khẳng định về các điểm bất động.

## Các tác động afin

Trong mục này, $\mathcal{H}$ là một không gian Hilbert *thực*. Một không gian Hilbert phức cũng là thực, với tích trong $\operatorname{Re}\langle x, y \rangle$ và cùng chuẩn, và khi đó các toán tử unita của nó là trực giao. Các ánh xạ $x \mapsto Ux + b$ với một toán tử trực giao $U$ và một vectơ $b$ tạo thành một nhóm các phép đẳng cự của $\mathcal{H}$.

::: definition def:kazh-affine-action (Tác động đẳng cự afin)
Một **tác động đẳng cự afin** của $G$ lên $\mathcal{H}$ là một đồng cấu $\alpha$ từ $G$ đến nhóm các ánh xạ $x \mapsto Ux + b$. Ta viết
$$ \alpha(g)x = \pi(g)x + b(g) . $$
Khi đó $\pi$ là một đồng cấu đến nhóm các toán tử trực giao, gọi là *phần tuyến tính* của $\alpha$. Hàm $b \colon G \to \mathcal{H}$ là *đối chu trình* của nó.
:::

Từ $\alpha(gh)x = \alpha(g)\alpha(h)x$ ta thấy rằng các ánh xạ $\alpha(g)$ tạo thành một tác động khi và chỉ khi $\pi$ là một đồng cấu và
$$ b(gh) = b(g) + \pi(g)b(h) \qquad \text{với mọi } g, h \in G . $$ {#eq:kazh-cocycle}
Nói riêng, $b(1) = 0$. Vì $\pi(g)$ bảo toàn độ dài, $\|b(gh)\| \leq \|b(g)\| + \|b(h)\|$. Vậy nếu $b$ có độ dài không quá $r$ trên một tập phần tử sinh hữu hạn đối xứng $S$, thì
$$ \| b(g) \| \leq r\,|g|_S . $$ {#eq:kazh-cocycle-growth}
Vectơ $b(g)$ là $\alpha(g)0$, tức là vị trí mà $g$ đưa gốc tọa độ đến. Nếu $x$ là một điểm bất động của $\alpha$, thì $b(g) = x - \pi(g)x$, nên $\|b(g)\| \leq 2\|x\|$.

::: definition def:kazh-fh (Tính chất (FH))
Một nhóm $G$ có **tính chất (FH)** nếu mỗi tác động đẳng cự afin của $G$ lên một không gian Hilbert thực đều có một điểm bất động.
:::

Tác động của $\mathbb{Z}$ lên $\mathbb{R}$ cho thấy rằng $\mathbb{Z}$ không có tính chất (FH).

## Tâm của một tập bị chặn

::: lemma lem:kazh-centre (Tâm của một tập bị chặn)
Cho $A \neq \emptyset$ là một tập con bị chặn của $\mathcal{H}$, và đặt $r(z) = \sup_{x \in A} \|x - z\|$. Có đúng một điểm $z$ mà tại đó $r$ đạt giá trị nhỏ nhất. Mỗi phép đẳng cự $\varphi$ từ $\mathcal{H}$ lên chính nó với $\varphi(A) = A$ đều giữ cố định $z$.
:::

::: proof
Cho $\varrho$ là cận dưới đúng của $r$. Với $y, z \in \mathcal{H}$ có trung điểm $m = \frac12(y + z)$ và với $x \in A$, đẳng thức hình bình hành (@def:hilb-parallelogram-law) cho $x - y$ và $x - z$ nói rằng
$$ \|x - m\|^2 = \tfrac12\|x - y\|^2 + \tfrac12\|x - z\|^2 - \tfrac14\|y - z\|^2 . $$
Ta lấy cận trên đúng theo $x$ và dùng $\varrho \leq r(m)$. Điều này cho
$$ \|y - z\|^2 \leq 2r(y)^2 + 2r(z)^2 - 4\varrho^2 . $$ {#eq:kazh-two-centres}
Nếu $r(y) = r(z) = \varrho$, thì $y = z$. Vậy có không quá một điểm như vậy. Bây giờ cho $r(z_n) \to \varrho$. Theo @eq:kazh-two-centres, các $z_n$ tạo thành một dãy Cauchy. Cho $z$ là giới hạn của dãy này. Khi đó $r(z) \leq r(z_n) + \|z_n - z\|$ với mỗi $n$, nên $r(z) = \varrho$. Cuối cùng, $r(\varphi(z)) = r(z)$ nếu $\varphi(A) = A$, và do đó $\varphi(z) = z$.
:::

Chương 9 chứng minh điều này cho mọi không gian đầy đủ có độ cong không quá $0$ (@prop:catz-centre). @fig:kazh-centre cho thấy điểm $z$ của một quỹ đạo trong mặt phẳng.

::: figure fig:kazh-centre {fig=g17-kazh-centre width=0.95}
Trái: một quỹ đạo gồm sáu điểm dưới một nhóm các phép đẳng cự của mặt phẳng, và tâm của nó, được nhóm giữ cố định. Phải: nếu hai đĩa có cùng bán kính với các tâm $y$ và $z$ chứa một tập, thì một đĩa nhỏ hơn quanh trung điểm $m$ cũng chứa tập đó.
:::

::: corollary cor:kazh-bounded (Các quỹ đạo bị chặn)
Cho $G$ là một nhóm.

1. Một tác động đẳng cự afin của $G$ có một điểm bất động khi và chỉ khi đối chu trình $b$ của nó bị chặn.
2. Cho $\pi$ là một biểu diễn unita của $G$, cho $v \neq 0$ và $c < 1$. Nếu $\|\pi(g)v - v\| \leq c\|v\|$ với mọi $g \in G$, thì $\pi$ có một vectơ bất động $\neq 0$.
:::

::: proof
1. Một điểm bất động làm cho $b$ bị chặn. Nếu $b$ bị chặn, thì quỹ đạo $\{ b(g) : g \in G \}$ của $0$ là một tập bị chặn mà $G$ bảo toàn. Vậy $G$ giữ cố định tâm của nó.

2. Quỹ đạo $A = \{ \pi(g)v \}$ bị chặn, và $G$ giữ cố định tâm $z$ của nó. Mọi điểm của $A$ có độ dài $\|v\|$, nên $r(0) = \|v\|$. Nhưng $r(v) \leq c\|v\| < \|v\|$. Do đó $0$ không phải là tâm, và $z \neq 0$.
:::

## Hàm mũ của một không gian Hilbert

Để dùng tính chất (T) cho một tác động afin, ta cần một biểu diễn unita. Ta thu được nó từ một ánh xạ từ $\mathcal{H}$ đến một không gian lớn hơn nhiều, mà trên đó các phép đẳng cự này trở thành tuyến tính.

::: lemma lem:kazh-exponential (Hàm mũ của một không gian Hilbert)
Cho $\mathcal{H}$ là một không gian Hilbert thực. Có một không gian Hilbert phức $\mathcal{E}$ và một ánh xạ $u \colon \mathcal{H} \to \mathcal{E}$ sao cho các tổ hợp tuyến tính hữu hạn của các vectơ $u(x)$ là trù mật trong $\mathcal{E}$ và
$$ \langle u(x), u(y) \rangle = e^{-\|x - y\|^2/2} \qquad \text{với mọi } x, y \in \mathcal{H} . $$ {#eq:kazh-gauss}
Với mỗi ánh xạ $\varphi(x) = Ux + b$ có $U$ trực giao, có đúng một toán tử unita $U_\varphi$ của $\mathcal{E}$ với $U_\varphi u(x) = u(\varphi(x))$ với mọi $x$. Với hai ánh xạ như vậy, $U_{\varphi\psi} = U_\varphi U_\psi$.
:::

::: proof
*Ánh xạ $u$.* Theo @prop:hilb-zorn và @thm:hilb-parseval, ta có thể lấy $\mathcal{H} = \ell^2(I)$, không gian các họ số thực $x = (x_i)_{i \in I}$ với $\sum x_i^2 < \infty$. Với $k \geq 0$, cho $x^{\otimes k} \in \ell^2(I^k)$ là họ có phần tử $x_{i_1}x_{i_2} \cdots x_{i_k}$ tại vị trí $(i_1, \dots, i_k)$. Với $k = 0$, đó là số $1$. Khai triển lũy thừa bậc $k$ của tổng hội tụ tuyệt đối $\langle x, y \rangle = \sum_i x_iy_i$, ta được
$$ \langle x^{\otimes k}, y^{\otimes k} \rangle = \langle x, y \rangle^k . $$
Vậy $\operatorname{EXP}(x) = \big( x^{\otimes k}/\sqrt{k!} \big)_{k \geq 0}$ là một vectơ của không gian Hilbert phức $\bigoplus_{k \geq 0} \ell^2(I^k)$, và $\langle \operatorname{EXP}(x), \operatorname{EXP}(y) \rangle = \sum_k \langle x, y \rangle^k/k! = e^{\langle x, y \rangle}$. Đặt $u(x) = e^{-\|x\|^2/2}\operatorname{EXP}(x)$. Khi đó $\langle u(x), u(y) \rangle$ bằng $e$ mũ $\langle x, y \rangle - \frac12\|x\|^2 - \frac12\|y\|^2 = -\frac12\|x - y\|^2$. Cho $\mathcal{E}$ là bao đóng của bao tuyến tính của mọi $u(x)$.

*Các toán tử.* Cho $c_1, \dots, c_n$ là các số phức và $x_1, \dots, x_n \in \mathcal{H}$. Vì $\varphi$ bảo toàn khoảng cách,
$$ \Big\| \sum_j c_j\,u(\varphi(x_j)) \Big\|^2 = \sum_{j,k} c_j\bar c_k\,e^{-\|x_j - x_k\|^2/2} = \Big\| \sum_j c_j\,u(x_j) \Big\|^2 . $$
Vậy một tổ hợp bằng $0$ được chuyển thành $0$. Do đó $\sum c_ju(x_j) \mapsto \sum c_ju(\varphi(x_j))$ là một phép đẳng cự tuyến tính được xác định tốt trên một không gian con trù mật của $\mathcal{E}$. Ánh xạ ứng với $\varphi^{-1}$ là nghịch đảo của nó, nên nó mở rộng được thành một toán tử unita $U_\varphi$. Một toán tử bị chặn được xác định duy nhất bởi các giá trị của nó trên các vectơ $u(x)$. Vậy chỉ có một $U_\varphi$, và $U_\varphi U_\psi = U_{\varphi\psi}$.
:::

## Định lý Delorme và Guichardet

::: theorem thm:kazh-delorme-guichardet (Delorme, Guichardet)
Một nhóm hữu hạn sinh có tính chất (T) khi và chỉ khi nó có tính chất (FH).
:::

::: proof
*Tính chất (T) cho một điểm bất động.* Cho $(S, \varepsilon)$ là một cặp Kazhdan, và cho $\alpha(g)x = \pi(g)x + b(g)$ là một tác động đẳng cự afin. Với mỗi $t > 0$, các ánh xạ $\alpha_t(g)x = \pi(g)x + t\,b(g)$ cũng tạo thành một tác động, vì $tb$ thỏa mãn @eq:kazh-cocycle. Theo @lem:kazh-exponential, các toán tử $\pi_t(g) = U_{\alpha_t(g)}$ tạo thành một biểu diễn unita của $G$ trên $\mathcal{E}$. Biểu diễn này đưa vectơ đơn vị $u(0)$ đến $u(tb(g))$, nên
$$ \| \pi_t(g)u(0) - u(0) \|^2 = 2 - 2e^{-t^2\|b(g)\|^2/2} . $$
Khi $t \to 0$, số này tiến đến $0$ với mỗi phần tử $g \in S$, và chỉ có hữu hạn phần tử như vậy. Ta cố định một $t > 0$ sao cho mỗi $s \in S$ dịch chuyển $u(0)$ một khoảng không quá $\frac12\varepsilon$. Theo @lem:kazh-near với $\delta = \frac12$, mỗi $g \in G$ dịch chuyển $u(0)$ một khoảng không quá $1$. Điều này có nghĩa là $e^{-t^2\|b(g)\|^2/2} \geq \frac12$, nên
$$ \| b(g) \|^2 \leq \frac{2 \ln 2}{t^2} \qquad \text{với mọi } g \in G . $$
Do đó $b$ bị chặn, và $\alpha$ có một điểm bất động theo @cor:kazh-bounded.

*Một nhóm không có tính chất (T).* Cho $S$ là một tập hữu hạn đối xứng sinh ra $G$, và giả sử $G$ không có cặp Kazhdan nào. Cho $n \geq 1$. Vì $(S, \frac{1}{n2^n})$ không phải là một cặp Kazhdan, có một biểu diễn $\pi_n$ như sau trên một không gian $\mathcal{H}_n$. Nó không có vectơ bất động $\neq 0$ nào, nhưng có một vectơ đơn vị $v_n$ mà mỗi $s \in S$ dịch chuyển một khoảng nhỏ hơn $\frac{1}{n2^n}$. Đặt
$$ b_n(g) = n\,(\pi_n(g)v_n - v_n) . $$
Khi đó $b_n(gh) = n(\pi_n(g)\pi_n(h)v_n - \pi_n(g)v_n) + n(\pi_n(g)v_n - v_n) = \pi_n(g)b_n(h) + b_n(g)$, nên $b_n$ thỏa mãn @eq:kazh-cocycle. Trên $S$, nó có độ dài nhỏ hơn $2^{-n}$, và theo @eq:kazh-cocycle-growth, $\|b_n(g)\| \leq 2^{-n}|g|_S$ với mọi $g$. Vậy $\sum_n \|b_n(g)\|^2 < \infty$, và $b(g) = (b_n(g))_n$ là một vectơ của tổng trực giao $\mathcal{H}$ của các không gian $\mathcal{H}_n$. Cùng với tổng $\pi$ của các $\pi_n$, ta được một tác động đẳng cự afin của $G$ lên $\mathcal{H}$, xem như một không gian thực.

Giả sử tác động này có một điểm bất động $x = (x_n)_n$. Khi đó $b_n(g) = x_n - \pi_n(g)x_n$ và $\| \pi_n(g)v_n - v_n \| = \frac1n\|b_n(g)\| \leq \frac{2\|x\|}{n}$ với mọi $n$ và $g$. Vậy với $n > 2\|x\|$, mọi $g \in G$ dịch chuyển vectơ đơn vị $v_n$ một khoảng không quá một số $c < 1$. Theo @cor:kazh-bounded, biểu diễn $\pi_n$ có một vectơ bất động $\neq 0$, và ta gặp mâu thuẫn. Vậy $G$ không có tính chất (FH).
:::

Nửa đầu của chứng minh chỉ dùng một cặp Kazhdan. Nửa thứ hai cần một tập phần tử sinh hữu hạn: có những nhóm không đếm được có tính chất (FH), và theo @thm:kazh-generated chúng không có tính chất (T) [@bekka2008, Section 2.12].

## Các cây

Một nhóm có tính chất FA nếu mỗi tác động không đảo cạnh của nó lên một cây đều giữ cố định một đỉnh (@def:bsth-fa). Kết quả sau đây là của Watatani [@bekka2008, Section 2.3].

::: corollary cor:kazh-fa (Tính chất (T) kéo theo tính chất FA)
Một nhóm có tính chất (FH) thì có tính chất FA. Nói riêng, một nhóm có tính chất (T) thì có tính chất FA.
:::

::: proof
Cho $G$ tác động không đảo cạnh lên một cây với tập các cạnh có hướng $E$. Ta viết $\bar e$ cho cạnh $e$ theo hướng ngược lại. Cho $\mathcal{H}$ là không gian Hilbert thực gồm các hàm $f \colon E \to \mathbb{R}$ với $f(\bar e) = -f(e)$ và $\|f\|^2 = \frac12\sum_e f(e)^2 < \infty$. Nhóm này tác động lên nó bởi $(\pi(g)f)(e) = f(g^{-1}e)$.

Với hai đỉnh $x$ và $y$, cho $c(x, y) \in \mathcal{H}$ có giá trị $1$ trên các cạnh có hướng của đường đi từ $x$ đến $y$. Trên các cạnh ngược của chúng, nó có giá trị $-1$, và trên các cạnh khác nó có giá trị $0$. Khi đó
$$ \| c(x, y) \|^2 = d(x, y) , \qquad \pi(g)c(x, y) = c(gx, gy) , \qquad c(x, y) + c(y, z) = c(x, z) . $$
Với đẳng thức cuối, hãy đi theo các đường đi từ $x$ đến $y$ và từ $y$ đến $z$. Các cạnh mà ta dùng hai lần triệt tiêu nhau, vì ta dùng chúng theo hai hướng.

Cố định một đỉnh $x$ và đặt $b(g) = c(x, gx)$. Khi đó $b(gh) = c(x, gx) + c(gx, ghx) = b(g) + \pi(g)b(h)$, nên $b$ là một đối chu trình. Theo tính chất (FH), nó bị chặn, và $d(x, gx) = \|b(g)\|^2$ bị chặn. Vậy các đường đi giữa các điểm của quỹ đạo của $x$ tạo thành một cây con $X$ có đường kính hữu hạn mà $G$ bảo toàn.

Nếu đường kính của $X$ ít nhất là $2$, thì ta bỏ đi mọi đỉnh bậc $1$ cùng các cạnh của chúng. Phần còn lại là một cây con mà $G$ bảo toàn, và đường kính của nó giảm đi $2$. Sau hữu hạn bước, ta còn một đỉnh hoặc một cạnh. Không có phép đảo cạnh nào, nên $G$ giữ cố định một đỉnh. Câu cuối của hệ quả suy ra từ @thm:kazh-delorme-guichardet, vì nửa đầu của định lý này chỉ cần một cặp Kazhdan.
:::

::: example ex:kazh-sl2 (Nhóm SL(2, Z))
Nhóm $SL(2, \mathbb{Z})$ là một tích hỗn hợp của $\mathbb{Z}/4$ và $\mathbb{Z}/6$ trên $\mathbb{Z}/2$ (@thm:bsth-sl2). Theo @thm:bsth-fa, nó không có tính chất FA, nên nó không có tính chất (T). Abel hóa của nó là hữu hạn, nên @cor:kazh-abelian không cho thấy điều này.
:::

Điều ngược lại của hệ quả này là sai. Theo Mục 6.8, nhóm vô hạn $\langle a, b \mid a^3, b^3, (ab)^3 \rangle$ có tính chất FA. Nó có một nhóm con $\mathbb{Z}^2$ có chỉ số hữu hạn, nên nó là amenable (@cor:amen-solvable) và không có tính chất (T).

::: pitfall
Một quỹ đạo bị chặn cho một điểm bất động trong một không gian Hilbert hoặc trong một cây, nhưng không phải trong mọi không gian mêtric. Các phép quay một đường tròn theo các bội của một góc có các quỹ đạo bị chặn và không có điểm bất động nào.
:::

::: check chk:kazh-affine
1. Cho $\alpha$ là một tác động của $\mathbb{Z}$ lên $\mathcal{H}$ với $b(1) = w$ và phần tuyến tính $\pi = 1$. Tìm $b(k)$. Khi nào có một điểm bất động?
2. Cho $a, b \in \mathcal{H}$ có khoảng cách $2$. Tìm tâm của tập $\{ a, b \}$ và số $r$ tại $a$, rồi kiểm tra @eq:kazh-two-centres cho hai điểm này.
3. Khoảng cách giữa $u(x)$ và $u(y)$ là bao nhiêu khi $\|x - y\|^2 = 2 \ln 2$? Điều gì xảy ra với $\langle u(x), u(y) \rangle$ khi $\|x - y\| \to \infty$?
:::
