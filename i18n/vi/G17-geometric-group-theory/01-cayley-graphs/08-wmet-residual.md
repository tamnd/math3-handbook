---
title: "Nhìn một nhóm qua các thương hữu hạn của nó"
source: content/G17-geometric-group-theory/01-cayley-graphs/08-wmet-residual.md
source_hash: "b1c37abd"
translator: agent
reviewed_by: ""
---

Một số nguyên $k \ne 0$ luôn khác $0$ modulo một $m$ nào đó. Vậy các thương hữu hạn của $\mathbb{Z}$ cùng nhau nhìn thấy mỗi phần tử. Điều này đúng với những nhóm nào?

::: definition def:wmet-residually-finite (Nhóm hữu hạn thặng dư)
Một nhóm $G$ là một **nhóm hữu hạn thặng dư** nếu với mỗi $g \ne 1$ trong $G$ có một đồng cấu $\varphi$ từ $G$ đến một nhóm hữu hạn với $\varphi(g) \ne 1$.
:::

Theo @lem:wmet-finitely-many, điều này nói rằng các nhóm con có chỉ số hữu hạn trong $G$ có giao là $\{ 1 \}$. Tính chất này truyền sang các nhóm con, bằng cách thu hẹp $\varphi$.

::: proposition prop:wmet-integer-matrices (Các nhóm ma trận nguyên)
Mỗi nhóm con của $\mathrm{GL}(n, \mathbb{Z})$ là hữu hạn thặng dư.
:::

::: proof
Cho $A \ne I$ thuộc $\mathrm{GL}(n, \mathbb{Z})$. Chọn một số nguyên $m$ lớn hơn giá trị tuyệt đối của mọi phần tử của ma trận $A - I$. Phép rút gọn modulo $m$ là một đồng cấu đến nhóm hữu hạn $\mathrm{GL}(n, \mathbb{Z}/m)$. Một phần tử nào đó của $A - I$ khác $0$, nên nó khác $0$ modulo $m$, và ảnh của $A$ khác $I$.
:::

Vậy $\mathbb{Z}^n$ và $H(\mathbb{Z})$ là hữu hạn thặng dư. Với $BS(1, 2)$, hãy rút gọn các ánh xạ $u \mapsto 2^ku + d$ modulo một số nguyên tố lẻ lớn. Với $L_2$, hãy cho con phố khép lại thành một vòng tròn có nhiều đèn. Malcev đã chứng minh rằng mỗi nhóm ma trận hữu hạn sinh trên một trường bất kỳ là hữu hạn thặng dư [@malcev1940]. Ta không dùng điều này. Nhóm phải hữu hạn sinh: các ma trận $\begin{pmatrix} 1 & q \\ 0 & 1 \end{pmatrix}$ với $q \in \mathbb{Q}$ tạo thành một nhóm đẳng cấu với $\mathbb{Q}$, và nhóm này không hữu hạn thặng dư (@exr:wmet-rationals).

::: proposition prop:wmet-free-residual (Các nhóm tự do)
Mỗi nhóm tự do $F(S)$ là hữu hạn thặng dư.
:::

::: proof
Cho $w = x_1 \cdots x_k$ là một từ rút gọn với $k \ge 1$. Ta tìm các hoán vị $\sigma_s$ của $\{ 0, 1, \dots, k \}$, một hoán vị cho mỗi $s \in S$, sao cho $w$ đưa $k$ đến $0$. Chữ cái $x_i$ phải đưa $i$ đến $i - 1$. Vậy với $x_i = s$ ta đòi hỏi $\sigma_s(i) = i - 1$, và với $x_i = s^{-1}$ ta đòi hỏi $\sigma_s(i - 1) = i$. Các đòi hỏi này không mâu thuẫn với nhau. Nếu hai đòi hỏi cho $\sigma_s(i)$ hai giá trị, hoặc cho hai điểm cùng một giá trị $i$, thì $x_ix_{i+1}$ là $ss^{-1}$ hoặc $s^{-1}s$. Điều đó không xảy ra, vì $w$ là từ rút gọn. Vậy mỗi $\sigma_s$ là một đơn ánh giữa hai tập con của một tập hữu hạn, và nó mở rộng được thành một hoán vị. Theo @thm:pres-universal, các $\sigma_s$ cho một đồng cấu từ $F(S)$ đến một nhóm hữu hạn, và ảnh của $w$ khác $1$.
:::

## Hai hệ quả

::: definition def:wmet-hopfian (Nhóm Hopfian)
Một nhóm $G$ là một **nhóm Hopfian** nếu mỗi đồng cấu toàn ánh $G \to G$ là một đẳng cấu.
:::

::: theorem thm:wmet-malcev (Định lý Malcev)
Mỗi nhóm hữu hạn sinh và hữu hạn thặng dư đều là nhóm Hopfian.
:::

::: proof
Cho $\varphi \colon G \to G$ là toàn ánh, với $\varphi(g) = 1$ cho một $g \ne 1$ nào đó. Chọn một đồng cấu $\psi$ đến một nhóm hữu hạn $Q$ với $\psi(g) \ne 1$. Với $n \ge 0$, đặt $\psi_n = \psi \circ \varphi^n$. Vì $\varphi^n$ là toàn ánh, có $g_n$ với $\varphi^n(g_n) = g$. Khi đó $\psi_n(g_n) = \psi(g) \ne 1$, nhưng $\psi_m(g_n) = 1$ với mọi $m > n$, vì $\varphi^m(g_n) = \varphi^{m-n}(g) = 1$. Vậy các đồng cấu $\psi_0, \psi_1, \dots$ đôi một khác nhau. Nhưng một đồng cấu từ $G$ đến $Q$ được xác định bởi ảnh của hữu hạn phần tử sinh, nên chỉ có hữu hạn đồng cấu như vậy.
:::

Chẳng hạn, nếu $n$ phần tử sinh ra $F_n$ thì chúng là một cơ sở: đồng cấu đưa các chữ cái đến các phần tử đó là toàn ánh, nên nó là một đẳng cấu. Không phải mọi nhóm hữu hạn sinh đều là nhóm Hopfian. Baumslag và Solitar đã tìm ra rằng $BS(2, 3)$ không phải là nhóm Hopfian [@baumslagsolitar1962]. Ánh xạ với $a \mapsto a^2$ và $t \mapsto t$ là một đồng cấu toàn ánh, vì ảnh chứa $a^2$ và $ta^2t^{-1} = a^3$. Nó đưa $[tat^{-1}, a]$ đến $[a^3, a^2] = 1$. Chương 6 chứng minh rằng hoán tử này khác $1$ trong $BS(2, 3)$. Vậy $BS(2, 3)$ không hữu hạn thặng dư.

::: theorem thm:wmet-mckinsey (Các thương hữu hạn giải bài toán từ)
Mỗi nhóm có trình bày hữu hạn và hữu hạn thặng dư đều có bài toán từ giải được.
:::

::: proof
Cho $G = \langle S \mid R \rangle$ với $S$ và $R$ hữu hạn, và cho $w$ là một từ trong $S$. Chạy luân phiên hai phép tìm kiếm, mỗi lần một bước của mỗi phép. Phép thứ nhất liệt kê mọi tích của các liên hợp của các phần tử $r^{\pm 1}$, và nó dừng nếu dạng rút gọn của $w$ xuất hiện. Phép thứ hai chạy qua $m = 1, 2, \dots$ và qua mọi họ hoán vị $\sigma_s \in S_m$ với $s \in S$. Nó kiểm tra xem mỗi từ quan hệ có ảnh là $1$ hay không. Nếu có, họ đó cho một đồng cấu $G \to S_m$, và phép tìm kiếm dừng nếu ảnh của $w$ khác $1$. Nếu $w = 1$ trong $G$ thì chỉ phép tìm kiếm thứ nhất dừng. Nếu $w \ne 1$ thì chỉ phép thứ hai dừng: một thương hữu hạn nào đó của $G$ nhìn thấy $w$, và một nhóm hữu hạn nhúng được vào một $S_m$ nào đó.
:::

McKinsey đã dùng nguyên lý này cho các lớp đại số vào năm 1943 [@mckinsey1943]. Nguyên lý này không cần một cận nào cho hàm Dehn, nhưng nó cũng không cho một ước lượng nào về thời gian. Cùng với @thm:pres-novikov-boone, nó chứng tỏ rằng có nhóm có trình bày hữu hạn mà không hữu hạn thặng dư.

::: check chk:wmet-residual
1. Tìm một thương hữu hạn của $\mathbb{Z}^2$ trong đó $(6, 10)$ khác $0$.
2. Chứng minh của @prop:wmet-free-residual cho những hoán vị nào với $w = ab$?
3. Nhóm $\mathbb{Z}^\infty = \bigoplus_{\mathbb{N}} \mathbb{Z}$ có phải là nhóm Hopfian không?
:::
