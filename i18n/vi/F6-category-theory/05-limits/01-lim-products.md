---
title: Tích và đối tích
source: content/F6-category-theory/05-limits/01-lim-products.md
source_hash: "997f87fd"
translator: agent
reviewed_by: ""
---

Các tính chất phổ dụng đơn giản nhất liên quan đến một vật, hoặc hai vật đặt cạnh nhau. Mục này đặt tên cho chúng trong một phạm trù tổng quát, và tìm chúng trong tập, nhóm, vành, không gian vectơ, không gian tôpô và tập sắp thứ tự bộ phận. Trong mỗi trường hợp, vật đó là duy nhất sai khác một đẳng cấu duy nhất, và chứng minh là như nhau cho mọi trường hợp.

## Vật cuối và vật đầu

Chương 3 đã gặp qua các vật này (@sec:eqv-invariance). Sau đây là định nghĩa của chúng.

::: definition def:lim-terminal (Vật cuối và vật đầu)
Cho $\mathcal{C}$ là một phạm trù. Một vật $T$ của $\mathcal{C}$ là một **vật cuối** khi mỗi vật $X$ có đúng một cấu xạ $X \to T$. Một vật $I$ là một **vật đầu** khi mỗi vật $X$ có đúng một cấu xạ $I \to X$.
:::

::: lean def:lim-terminal
:::

Một vật đầu của $\mathcal{C}$ là một vật cuối của $\mathcal{C}^{\mathrm{op}}$. Vậy mỗi phát biểu về vật cuối cho một phát biểu về vật đầu, theo nguyên lý đối ngẫu (@thm:cat-duality).

::: example ex:lim-terminal (Vật cuối và vật đầu)
1. *Tập.* Mỗi tập $\{\ast\}$ có một phần tử là vật cuối trong $\mathsf{Set}$, vì ánh xạ duy nhất $X \to \{\ast\}$ là ánh xạ hằng. Tập rỗng là vật đầu, vì ánh xạ rỗng là ánh xạ duy nhất $\varnothing \to X$.
2. *Nhóm.* Nhóm tầm thường $\{1\}$ vừa là vật cuối vừa là vật đầu trong $\mathsf{Grp}$. Một đồng cấu $\{1\} \to G$ phải gửi $1$ đến $1$. Theo cùng cách đó, không gian không vừa là vật cuối vừa là vật đầu trong $\mathsf{Vect}_K$.
3. *Vành.* Vành không $\{0\}$ là vật cuối trong $\mathsf{Ring}$. Vành $\mathbb{Z}$ là vật đầu: một đồng cấu $\mathbb{Z} \to R$ gửi $1$ đến $1$, nên nó gửi $n$ đến $n \cdot 1$.
4. *Không gian.* Một điểm là vật cuối trong $\mathsf{Top}$, và không gian rỗng là vật đầu.
5. *Tập sắp thứ tự bộ phận.* Trong phạm trù của một tập sắp thứ tự bộ phận, có nhiều nhất một cấu xạ giữa hai vật. Vậy $x$ là vật cuối đúng khi $y \le x$ với mọi $y$, tức là khi $x$ là phần tử lớn nhất. Một vật đầu là một phần tử nhỏ nhất. Tập sắp thứ tự bộ phận $\mathbb{Z}$ không có cả hai.
:::

::: proposition prop:lim-terminal-unique (Vật cuối là duy nhất)
Cho $T$ và $T'$ là các vật cuối của một phạm trù. Có đúng một cấu xạ $T \to T'$, và nó là một đẳng cấu. Điều tương tự đúng cho hai vật đầu.
:::

::: proof
Cho $f \colon T \to T'$ và $g \colon T' \to T$ là các cấu xạ duy nhất. Khi đó $g \circ f$ và $1_T$ đều là các cấu xạ $T \to T$. Vì $T$ là vật cuối nên chỉ có một cấu xạ như vậy, do đó $g \circ f = 1_T$. Tương tự, $f \circ g = 1_{T'}$. Vậy $f$ là một đẳng cấu, và nó là cấu xạ duy nhất $T \to T'$. Trường hợp vật đầu là phát biểu đối ngẫu.
:::

::: lean prop:lim-terminal-unique
:::

## Tích

Tích của hai tập đi kèm với hai phép chiếu của nó, và một ánh xạ vào nó là một cặp ánh xạ. Định nghĩa giữ lại tính chất này và bỏ đi các phần tử.

::: definition def:lim-product (Tích và đối tích)
Cho $\mathcal{C}$ là một phạm trù, và cho $(X_i)_{i \in I}$ là một họ các vật được đánh chỉ số bởi một tập $I$. Một **tích trong một phạm trù** của họ này là một vật $P$ cùng các cấu xạ $p_i \colon P \to X_i$, gọi là các phép chiếu, sao cho điều sau đúng. Với mỗi vật $T$ và mỗi họ cấu xạ $f_i \colon T \to X_i$, có đúng một cấu xạ $u \colon T \to P$ với $p_i \circ u = f_i$ với mọi $i$.

Một **đối tích** của họ này là một vật $S$ cùng các cấu xạ $\iota_i \colon X_i \to S$, gọi là các phép nhúng, sao cho với mỗi họ $f_i \colon X_i \to T$ có đúng một $v \colon S \to T$ với $v \circ \iota_i = f_i$ với mọi $i$.
:::

::: lean def:lim-product
:::

Ta viết $\prod_i X_i$ cho một tích và $\coprod_i X_i$ cho một đối tích. Với hai vật, ta viết $X \times Y$ và $X \sqcup Y$. Cấu xạ $u$ ứng với một cặp $f$, $g$ là $\langle f, g \rangle \colon T \to X \times Y$, và cấu xạ $v$ là $[f, g] \colon X \sqcup Y \to T$. Một đối tích trong $\mathcal{C}$ là một tích trong $\mathcal{C}^{\mathrm{op}}$.

Tích của họ rỗng là một vật $P$ có đúng một cấu xạ từ mỗi $T$, vì họ các $f_i$ là rỗng. Vậy nó là một vật cuối. Tương tự, đối tích của họ rỗng là một vật đầu. Hai tích của cùng một họ đẳng cấu với nhau bởi đúng một đẳng cấu tương thích với các phép chiếu. Chứng minh giống như chứng minh của @prop:lim-terminal-unique, và @sec:lim-general chứng minh điều này cho mọi giới hạn cùng một lúc.

@fig:lim-product vẽ tính chất này cho hai tập.

::: figure fig:lim-product {fig=f6-lim-product width=0.85}
Tích của hai tập. Bên trái: hai ánh xạ $f \colon T \to X$ và $g \colon T \to Y$ phân tích qua các phép chiếu $p_1$ và $p_2$ bởi đúng một ánh xạ $\langle f, g \rangle$, vẽ nét đứt. Bên phải: $X = \{a, b\}$, $Y = \{1, 2, 3\}$, và $X \times Y$ dưới dạng một lưới sáu điểm, với $p_1$ và $p_2$ đọc theo các cột và các hàng. Chương trình kiểm tra tính chất này cho hai tập đó và mọi tập $T$ có nhiều nhất ba phần tử. Nó cũng kiểm tra rằng một tập sáu phần tử với các ánh xạ khác đến $X$ và $Y$ không qua được phép thử.
:::

::: example ex:lim-products (Tích trong sáu phạm trù)
1. *Tập.* Tích Descartes $X \times Y$ cùng hai phép chiếu là một tích trong $\mathsf{Set}$. Với $f \colon T \to X$ và $g \colon T \to Y$, ánh xạ $u(t) = (f(t), g(t))$ thỏa $p_1 \circ u = f$ và $p_2 \circ u = g$. Nó là ánh xạ duy nhất như vậy, vì các phương trình này xác định cả hai tọa độ của $u(t)$. Chứng minh tương tự đúng cho một họ, với $\prod_i X_i$ là tập các họ $(x_i)_{i \in I}$.
2. *Nhóm.* [[direct-product|Tích trực tiếp]] $G \times H$ (A3, @def:sdp-direct-product) là một tích trong $\mathsf{Grp}$. Các phép chiếu là đồng cấu. Với các đồng cấu $f$ và $g$, ánh xạ tập hợp $\langle f, g \rangle$ là một đồng cấu, vì $(f(st), g(st)) = (f(s), g(s)) (f(t), g(t))$. Nó là đồng cấu duy nhất, vì nó là ánh xạ tập hợp duy nhất.
3. *Vành.* [[product-ring|Tích của các vành]] $R \times S$ (A4, @def:rcrt-product-ring) là một tích trong $\mathsf{Ring}$, theo cùng chứng minh. Phần tử đơn vị của nó là $(1, 1)$, và $\langle f, g \rangle$ gửi $1$ đến phần tử đó.
4. *Không gian vectơ.* Không gian $V \times W$ các cặp, với các phép toán theo tọa độ, là một tích trong $\mathsf{Vect}_K$, cũng với $\langle f, g \rangle (t) = (f(t), g(t))$.
5. *Không gian.* Tập $X \times Y$ với [[product-topology|tôpô tích]] là một tích trong $\mathsf{Top}$. Các phép chiếu liên tục, và một ánh xạ vào $X \times Y$ liên tục đúng khi cả hai tọa độ của nó liên tục (G1, @thm:spq-product-universal). Tôpô hộp trên một tích vô hạn (G1, @def:spq-box) cũng làm cho các phép chiếu liên tục, nhưng nó không có tính chất này: ánh xạ đường chéo $\mathbb{R} \to \mathbb{R}^{\mathbb{N}}$ có các tọa độ liên tục nhưng không liên tục đối với tôpô đó.
6. *Tập sắp thứ tự bộ phận.* Trong một tập sắp thứ tự bộ phận, một cặp cấu xạ $t \to x$ và $t \to y$ nói rằng $t$ là một cận dưới của $x$ và $y$. Vậy một tích của $x$ và $y$ là một cận dưới $p$ với $t \le p$ cho mỗi cận dưới $t$. Đó là cận dưới lớn nhất $x \wedge y$. Trong tập các ước của $12$ với quan hệ chia hết (@ex:cat-divisors), tích của $4$ và $6$ là $\gcd(4, 6) = 2$.
:::

Trong năm trường hợp đầu, tập nền của tích là tích của các tập nền. @sec:lim-preservation giải thích quy luật này. Một tích không nhất thiết tồn tại. Tập sắp thứ tự bộ phận $\{0, 1\}$ không có quan hệ thứ tự nào giữa $0$ và $1$ thì không có tích của $0$ và $1$, vì chúng không có cận dưới nào. @sec:lim-construction chỉ ra rằng phạm trù các trường không có tích của $\mathbb{F}_2$ và $\mathbb{F}_3$.

## Đối tích

Đối tích là khái niệm đối ngẫu, và chúng khác nhau nhiều hơn khi đi từ phạm trù này sang phạm trù khác.

::: example ex:lim-coproducts (Đối tích trong năm phạm trù)
1. *Tập.* Hợp rời $X \sqcup Y = (X \times \{1\}) \cup (Y \times \{2\})$, với $\iota_1(x) = (x, 1)$ và $\iota_2(y) = (y, 2)$, là một đối tích trong $\mathsf{Set}$. Với $f \colon X \to T$ và $g \colon Y \to T$, ánh xạ $[f, g]$ bằng $f$ trên bản sao thứ nhất và bằng $g$ trên bản sao thứ hai, và các phương trình $v \circ \iota_1 = f$ và $v \circ \iota_2 = g$ xác định $v$ trên mỗi bản sao. Một tập $2$ phần tử và một tập $3$ phần tử có đối tích gồm $5$ phần tử và tích gồm $6$ phần tử.
2. *Nhóm abel.* Tổng trực tiếp $A \oplus B$, tức là nhóm $A \times B$, với $\iota_1(a) = (a, 0)$ và $\iota_2(b) = (0, b)$, là một đối tích trong $\mathsf{Ab}$. Với các đồng cấu $f \colon A \to C$ và $g \colon B \to C$, ánh xạ $[f, g](a, b) = f(a) + g(b)$ là một đồng cấu, vì $C$ là nhóm abel. Nó là đồng cấu duy nhất, vì $(a, b) = \iota_1(a) + \iota_2(b)$. Theo cùng cách đó, tổng trực tiếp của các không gian vectơ là một đối tích trong $\mathsf{Vect}_K$.
3. *Nhóm.* Cho $G$ và $H$ là các nhóm. Tích tự do $G \ast H$ của chúng là nhóm có phép trình bày (A3, @def:pres-presentation) với các phần tử sinh là các phần tử của $G \sqcup H$, và với các quan hệ đến từ các tích trong $G$ và trong $H$. Đó là $[g][g'] = [g g']$ với $g, g' \in G$, và tương tự cho $H$. Các ánh xạ $\iota_1(g) = [g]$ và $\iota_2(h) = [h]$ là đồng cấu, nhờ các quan hệ này. Cho $\varphi \colon G \to K$ và $\psi \colon H \to K$ là các đồng cấu. Gửi $[x]$ đến $\varphi(x)$ với $x \in G$ và $[y]$ đến $\psi(y)$ với $y \in H$. Ánh xạ trên các phần tử sinh này tôn trọng các quan hệ, vì $\varphi$ và $\psi$ là đồng cấu. Vậy định lý von Dyck (A3, @thm:pres-dyck) cho đúng một đồng cấu $[\varphi, \psi]$ mở rộng nó. Do đó $G \ast H$ là một đối tích trong $\mathsf{Grp}$.
4. *Không gian.* Hợp rời $X \sqcup Y$ với [[final-topology|tôpô cuối]] của hai phép nhúng là một đối tích trong $\mathsf{Top}$. Một ánh xạ đi ra từ nó liên tục đúng khi hai thu hẹp của nó liên tục (G1, @thm:tmap-final-universal).
5. *Tập sắp thứ tự bộ phận.* Đối ngẫu với tích, một đối tích của $x$ và $y$ trong một tập sắp thứ tự bộ phận là một [[least-upper-bound|cận trên nhỏ nhất]] $x \vee y$. Trong tập các ước của $12$, đó là bội chung nhỏ nhất.
:::

Trong $\mathsf{Grp}$, tích và đối tích khác xa nhau. Nhóm $\mathbb{Z} \times \mathbb{Z}$ là nhóm abel. Nhóm $\mathbb{Z} \ast \mathbb{Z}$ là nhóm tự do trên hai phần tử sinh $a$ và $b$. Lý do là một đồng cấu từ $\mathbb{Z} \ast \mathbb{Z}$ đến $K$ là một cặp phần tử của $K$, và một đồng cấu từ nhóm tự do trên $a$ và $b$ đến $K$ cũng vậy. Khi đó @thm:yon-unique làm cho hai nhóm đẳng cấu. Vậy $ab \ne ba$ trong $\mathbb{Z} \ast \mathbb{Z}$. Nhóm $\mathbb{Z}/2 \ast \mathbb{Z}/2$ là vô hạn, mặc dù cả hai nhân tử đều hữu hạn. Cho $s(x) = -x$ và $t(x) = 1 - x$ tác động lên $\mathbb{Z}$. Cả hai đều có cấp $2$, nên mỗi ánh xạ cho một đồng cấu từ $\mathbb{Z}/2$ đến nhóm các song ánh của $\mathbb{Z}$, và $[s, t]$ là một đồng cấu từ $\mathbb{Z}/2 \ast \mathbb{Z}/2$ đến nhóm đó. Ảnh của tích hai phần tử sinh là $s \circ t \colon x \mapsto x - 1$, có cấp vô hạn. Vậy tích của các phần tử sinh cũng có cấp vô hạn trong $\mathbb{Z}/2 \ast \mathbb{Z}/2$.

## Một vật, hai vai trò

Trong $\mathsf{Ab}$, tổng trực tiếp vừa là một tích vừa là một đối tích, với cùng một vật $A \times B$. @fig:lim-coproduct vẽ nó bên cạnh hợp rời của các tập.

::: figure fig:lim-coproduct {fig=f6-lim-coproduct width=0.9}
Bên trái: đối tích trong $\mathsf{Set}$. Các tập $X$ và $Y$ đi vào $X \sqcup Y$ bởi $\iota_1$ và $\iota_2$, và hai ánh xạ $f \colon X \to T$ và $g \colon Y \to T$ cho đúng một ánh xạ $[f, g]$, vẽ nét đứt. Bên phải: trong $\mathsf{Ab}$, tổng trực tiếp $A \oplus B$ có các phép nhúng $\iota_1$, $\iota_2$ và các phép chiếu $p_1$, $p_2$, nên nó vừa là một tích vừa là một đối tích. Chương trình kiểm tra tính chất của $X \sqcup Y$ với $X = \{a, b\}$, $Y = \{1, 2, 3\}$ và mỗi $T$ có nhiều nhất ba phần tử, và tính chất của $\mathbb{Z}/2 \oplus \mathbb{Z}/3$ đối với các đồng cấu đến $\mathbb{Z}/n$ với $n \le 6$. Nó cũng kiểm tra các phương trình $p_1 \iota_1 = 1$, $p_2 \iota_1 = 0$, $p_1 \iota_2 = 0$, $p_2 \iota_2 = 1$ và $\iota_1 p_1 + \iota_2 p_2 = 1$.
:::

Các phương trình trong @fig:lim-coproduct đặc trưng cho trường hợp này. Cho $A$, $B$ và $S$ là các nhóm abel, với các đồng cấu $\iota_1 \colon A \to S$, $\iota_2 \colon B \to S$, $p_1 \colon S \to A$ và $p_2 \colon S \to B$. Giả sử $p_1 \iota_1 = 1_A$, $p_2 \iota_2 = 1_B$, $p_2 \iota_1 = 0$, $p_1 \iota_2 = 0$ và $\iota_1 p_1 + \iota_2 p_2 = 1_S$. Khi đó $(S, p_1, p_2)$ là một tích. Với $f \colon T \to A$ và $g \colon T \to B$, cấu xạ $u = \iota_1 f + \iota_2 g$ có $p_1 u = f$ và $p_2 u = g$. Nếu $u'$ là một cấu xạ khác như vậy thì $u' = (\iota_1 p_1 + \iota_2 p_2) u' = \iota_1 f + \iota_2 g = u$. Chứng minh đối ngẫu cho thấy $(S, \iota_1, \iota_2)$ là một đối tích. Chương 9 gọi một vật như vậy là một song tích, và nó là nền tảng của các phạm trù abel.

Trong $\mathsf{Set}$, $\mathsf{Grp}$ và $\mathsf{Top}$, tích và đối tích khác nhau. Trong $\mathsf{Ab}$, một tích vô hạn và một đối tích vô hạn cũng khác nhau. Đối tích của họ $(\mathbb{Z})_{n \in \mathbb{N}}$ là nhóm con gồm các dãy chỉ có hữu hạn số hạng khác không, và $[f_n]$ gửi $(a_n)$ đến tổng hữu hạn của các $f_n(a_n)$. Nhóm này đếm được, còn tích $\mathbb{Z}^{\mathbb{N}}$ thì không, nên hai nhóm không đẳng cấu.

::: check chk:lim-products
1. Tìm các vật cuối và vật đầu của phạm trù của một tập sắp thứ tự bộ phận có phần tử nhỏ nhất và không có phần tử lớn nhất.
2. Trong $\mathsf{Set}$, hãy viết ánh xạ $\langle f, g \rangle$ với $f(t) = t^2$ và $g(t) = t + 1$, từ $\mathbb{Z}$ đến $\mathbb{Z} \times \mathbb{Z}$.
3. Trong tập các ước của $12$, hãy tìm tích và đối tích của $3$ và $4$.
:::
