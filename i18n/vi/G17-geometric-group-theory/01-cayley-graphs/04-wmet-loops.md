---
title: "Vòng và hệ thức"
source: content/G17-geometric-group-theory/01-cayley-graphs/04-wmet-loops.md
source_hash: "57fcd6ff"
translator: agent
reviewed_by: ""
---

Các hệ thức của một nhóm là các vòng trong đồ thị Cayley của nó. Một phép trình bày chọn ra vài vòng trong số này và nói rằng chúng cho mọi vòng còn lại. Ta dán một đĩa vào mỗi vòng mà nó chọn, và ta chứng minh rằng kết quả không có lỗ nào.

## Các từ khép kín

Cho $\langle S \mid R \rangle$ là một phép trình bày của $G$ (@def:pres-presentation), nên $R$ là một tập các từ rút gọn trong $F(S)$ và $G \cong F(S)/\langle\langle R \rangle\rangle$. Ta bỏ từ rỗng khỏi $R$. Từ đây về sau, $S$ là một tập các chữ cái với một ánh xạ vào $G$. Hai chữ cái có thể gọi tên cùng một phần tử, và một chữ cái có thể gọi tên $1$.

Đường đi từ $g$ đọc một từ $w$ thì kết thúc tại $gw$. Nó khép kín đúng khi $w = 1$ trong $G$, tức là khi $w \in \langle\langle R \rangle\rangle$. Điều này không phụ thuộc vào $g$. Vậy mỗi từ quan hệ $r \in R$ cho một vòng tại mỗi đỉnh $g$.

Ta gọi không gian của @thm:svk-every-group là *phức của phép trình bày*, viết là $K$. Nó có một đỉnh $x_0$, một đường tròn cho mỗi chữ cái $s \in S$, và một đĩa cho mỗi $r \in R$, được dán dọc theo vòng $\varphi_r$ đọc $r$. Nhóm cơ bản của nó là $F(S)/\langle\langle R \rangle\rangle \cong G$.

::: definition def:wmet-cayley-complex (Phức Cayley)
**Phức Cayley** $X$ của phép trình bày $\langle S \mid R \rangle$ được tạo từ đồ thị Cayley của $G$ ứng với $S$ bằng cách dán một đĩa $D_{g,r}$ cho mỗi cặp $(g, r)$ với $g \in G$ và $r \in R$. Đường tròn biên của $D_{g,r}$ được cắt thành $\ell(r)$ cung bằng nhau, và nó chạy dọc theo đường đi từ $g$ đọc $r$, mỗi chữ cái một cung.
:::

::: example ex:wmet-plane-complex (Mặt phẳng là một phức Cayley)
Nhóm $\mathbb{Z}^2$ có phép trình bày $\langle x, y \mid [x, y] \rangle$ (@prop:pres-z2). Đồ thị Cayley của nó là lưới ô vuông trong mặt phẳng. Đường đi từ $g$ đọc $xyx^{-1}y^{-1}$ chạy quanh hình vuông có góc dưới bên trái là $g$. Vậy $D_{g,r}$ lấp hình vuông này, và phức Cayley là mặt phẳng (@fig:wmet-complex). Phức của phép trình bày là mặt xuyến, và mặt phẳng là phủ phổ dụng của nó.
:::

::: figure fig:wmet-complex {fig=g17-wmet-complex width=0.9}
(a) Phức của phép trình bày $\langle x, y \mid xyx^{-1}y^{-1} \rangle$: một đỉnh, hai đường tròn và một đĩa, được vẽ thành một hình vuông có các cạnh đối diện được dán với nhau. (b) Một phần của phức Cayley, với các cạnh từ $g$ đến $gx$, sang phải, và từ $g$ đến $gy$, lên trên. Vòng tại $g$ đọc $xyx^{-1}y^{-1}$ là biên của đĩa tô đậm $D_{g,r}$. Mỗi đỉnh là góc $g$ của đúng một hình vuông.
:::

Có một đĩa cho mỗi *cặp* $(g, r)$, và các cặp khác nhau có thể có cùng một đường tròn biên, với các điểm xuất phát khác nhau. Điều này xảy ra nếu $r$ là một lũy thừa thực sự.

::: example ex:wmet-cyclic-complex (Các nhóm cyclic hữu hạn)
Lấy $\mathbb{Z}/2 = \langle a \mid a^2 \rangle$. Đồ thị Cayley có hai đỉnh $1$ và $a$ cùng hai cạnh $e_{1,a}$ và $e_{a,a}$, tạo thành một đường tròn. Hai đĩa $D_{1,a^2}$ và $D_{a,a^2}$ đều lấp đường tròn này, nên $X$ là một mặt cầu. Phức của phép trình bày là mặt phẳng xạ ảnh, và $X$ là phủ hai lá của nó. Với $\mathbb{Z}/3 = \langle a \mid a^3 \rangle$, ba đĩa lấp cùng một tam giác. Nếu chỉ có một đĩa, thì $\mathbb{Z}/3$ sẽ cố định tâm của đĩa này.
:::

## Phủ phổ dụng

::: theorem thm:wmet-cayley-complex (Phức Cayley là phủ phổ dụng)
Cho $K$ là phức của phép trình bày và $X$ là phức Cayley của một phép trình bày $\langle S \mid R \rangle$ của $G$.

1. Không gian $X$ là đơn liên.
2. Cho $p \colon X \to K$ đưa mỗi cạnh $e_{g,s}$ lên đường tròn $s$ và mỗi đĩa $D_{g,r}$ lên đĩa $r$ bằng ánh xạ đồng nhất. Khi đó $p$ là một ánh xạ phủ. Vậy $X$ là phủ phổ dụng của $K$.
3. Nhóm $G$ tác động lên $X$ bởi $k \cdot e_{g,s} = e_{kg,s}$ và $k \cdot D_{g,r} = D_{kg,r}$. Đây là một tác động phủ, và các quỹ đạo của nó là các thớ của $p$.
:::

::: proof
Ánh xạ $p$ tương thích với phép dán, vì biên của $D_{g,r}$ đọc $r$. Vậy nó liên tục. Ta chứng minh rằng nó là một ánh xạ phủ. Phần trong của đĩa $r$ được phủ đều bởi các đĩa mở $D_{g,r}$. Với các điểm còn lại, cho $W$ là hình cầu mở bán kính $\frac12$ quanh $x_0$ trong đồ thị của $K$, hoặc là một trong các cạnh mở. Cho $U \subseteq K$ là tập mở gồm $W$ và mọi điểm $\rho e^{i\theta}$ với $\rho > \frac12$ trong các đĩa mà điểm biên $e^{i\theta}$ được đưa vào $W$.

Nếu $W$ là hình cầu quanh $x_0$, thì nghịch ảnh của nó trong đồ thị của $X$ là hợp rời của các hình cầu mở $W_h$ bán kính $\frac12$ quanh các đỉnh $h$. Mỗi $W_h$ chứa nửa đầu của $e_{h,s}$ và nửa sau của $e_{hs^{-1},s}$ với mỗi $s$, nên $p$ ánh xạ nó song ánh lên $W$. Đặt $r = r_ir_i'$, trong đó $r_i$ gồm $i$ chữ cái đầu của $r$. Góc của $D_{g,r}$ sau $i$ chữ cái nằm tại $gr_i$. Vậy với mỗi $r$ và mỗi $i < \ell(r)$, đúng một trong các đĩa $D_{g,r}$ có góc số $i$ của nó tại $h$, cụ thể là đĩa với $g = hr_i^{-1}$. Cho $U_h$ là $W_h$ cùng với các mảnh đĩa tại các góc này. Khi đó $p^{-1}(U)$ là hợp rời của các $U_h$, và $p$ ánh xạ mỗi $U_h$ song ánh lên $U$. Một tập trong $U_h$ hoặc trong $U$ là mở đúng khi các nghịch ảnh của nó trong các cạnh và các đĩa là mở, nên các song ánh này là các phép đồng phôi. Nếu $W$ là một cạnh mở, cùng lập luận đó áp dụng được với một tập cho mỗi cạnh $e_{h,s}$.

Với phần 1, cho $\gamma$ là một vòng trong $X$ tại đỉnh $1$. Theo @thm:svk-attach-cell, dùng cho mọi đĩa cùng một lúc, $\pi_1$ của đồ thị được ánh xạ lên $\pi_1(X, 1)$. Vậy ta có thể giả sử $\gamma$ là một đường đi theo các cạnh (@thm:svk-graph-free). Nó khép kín, nên từ $w$ mà nó đọc bằng $1$ trong $G$. Khi đó $w \in \langle\langle R \rangle\rangle$, và vòng $p \circ \gamma$, đọc $w$ trong $K$, là đồng luân không. Vì $p$ là một ánh xạ phủ, $p_*$ là đơn ánh (@prop:covr-injective), nên $\gamma$ là đồng luân không trong $X$.

Trong phần 3, phần tử $k$ đưa $U_h$ đến $U_{kh}$, và nó hoán vị các lá khác theo cùng cách đó. Với $k \ne 1$, không lá nào được đưa đến chính nó, nên đây là một tác động phủ (@def:covr-action). Quỹ đạo của $e_{g,s}$ gồm mọi cạnh mang nhãn $s$, và điều tương tự đúng với các đỉnh và các đĩa, nên các quỹ đạo là các thớ của $p$.
:::

Khi không có từ quan hệ nào, $X$ là đồ thị Cayley của một nhóm tự do, và định lý nói rằng đồ thị này là một cây. Trong trường hợp tổng quát, định lý nói rằng các đĩa của các từ quan hệ lấp *mỗi* vòng trong đồ thị Cayley. @sec:wmet-dehn đếm xem bạn cần bao nhiêu đĩa.

## Nhóm có trình bày hữu hạn

::: definition def:wmet-finitely-presented (Nhóm có trình bày hữu hạn)
Một nhóm là một **nhóm có trình bày hữu hạn** nếu nó có một phép trình bày $\langle S \mid R \rangle$ trong đó $S$ và $R$ hữu hạn.
:::

Các nhóm hữu hạn, các nhóm tự do hạng hữu hạn và $\mathbb{Z}^2$ đều có trình bày hữu hạn. Mệnh đề sau cho thấy không tập phần tử sinh hữu hạn nào là một lựa chọn tồi.

::: proposition prop:wmet-fp-generators (Hữu hạn từ quan hệ là đủ)
Cho $G$ có trình bày hữu hạn, và cho $\langle T \mid Q' \rangle$ là một phép trình bày của $G$ trong đó $T$ hữu hạn. Khi đó có một tập con hữu hạn $Q'' \subseteq Q'$ với $G = \langle T \mid Q'' \rangle$. Nói riêng, mỗi tập phần tử sinh hữu hạn của $G$ là một phần của một phép trình bày hữu hạn.
:::

::: proof
Cho $\langle S \mid R \rangle$ là một phép trình bày hữu hạn của $G$. Với mỗi chữ cái $s \in S$, chọn một từ $\alpha(s) \in F(T)$ gọi tên cùng một phần tử của $G$ với chữ cái đó. Với mỗi $t \in T$, chọn theo cùng cách một từ $\beta(t) \in F(S)$. Các lựa chọn này mở rộng thành các đồng cấu $\alpha \colon F(S) \to F(T)$ và $\beta \colon F(T) \to F(S)$ (@thm:pres-universal), và cả hai không làm thay đổi phần tử của $G$ được gọi tên. Đặt
$$ Q = \{ \alpha(r) : r \in R \} \cup \{ t^{-1}\alpha(\beta(t)) : t \in T \} , $$ {#eq:wmet-new-relators}
và cho $N$ là bao đóng chuẩn tắc của $Q$ trong $F(T)$. Cho $M$ là hạt nhân của $F(T) \to G$. Mỗi phần tử của $Q$ gọi tên $1$, nên $N \subseteq M$.

Với bao hàm thức kia, cho $w \in M$. Modulo $N$, mỗi chữ cái $t$ bằng $\alpha(\beta(t))$, nên $w$ bằng $\alpha(\beta(w))$. Từ $\beta(w)$ gọi tên $1$ trong $G$, nên nó là một tích các liên hợp của các phần tử $r^{\pm 1}$ với $r \in R$. Khi đó $\alpha(\beta(w))$ là một tích các liên hợp của các phần tử $\alpha(r)^{\pm 1}$, và các liên hợp này nằm trong $N$. Vậy $w \in N$, và $M = N$.

Bao đóng chuẩn tắc của $Q'$ cũng là $M$. Có hữu hạn phần tử $q \in Q$, và mỗi phần tử đó là một tích của hữu hạn liên hợp của các phần tử của $Q'$ và của các nghịch đảo của chúng. Cho $Q''$ là tập hữu hạn các phần tử của $Q'$ xuất hiện trong các tích này. Khi đó $Q$ nằm trong bao đóng chuẩn tắc của $Q''$, và bao đóng chuẩn tắc này nằm trong $M$. Vậy nó là $M$. Với câu cuối, lấy $Q' = M \setminus \{ 1 \}$.
:::

Một nhóm hữu hạn sinh không nhất thiết có trình bày hữu hạn. @sec:wmet-gallery giới thiệu nhóm người thắp đèn, một nhóm có hai phần tử sinh, và Chương 6 chứng minh rằng nó không có phép trình bày hữu hạn nào.

::: check chk:wmet-loops
1. Có bao nhiêu đĩa của phức Cayley của $\langle x, y \mid [x, y] \rangle$ chứa một cạnh cho trước trong biên của chúng?
2. Phép trình bày $\langle a \mid a^5 \rangle$ có một phức Cayley với bao nhiêu đỉnh, bao nhiêu cạnh và bao nhiêu đĩa?
3. Đường đi từ $g$ đọc $i$ chữ cái đầu $r_i$ của một từ quan hệ $r$ kết thúc ở đâu, và phần còn lại của $r$ dẫn từ đó đến đâu?
4. Hãy dùng các từ quan hệ của @eq:wmet-new-relators để chuyển từ $\mathbb{Z} = \langle a \mid \varnothing \rangle$ sang các phần tử sinh $T = \{ u, v \}$ với $u = a^2$, $v = a^3$, $a = u^{-1}v$.
:::
