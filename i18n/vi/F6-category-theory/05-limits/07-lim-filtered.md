---
title: Đối giới hạn lọc
source: content/F6-category-theory/05-limits/07-lim-filtered.md
source_hash: "e99950cf"
translator: agent
reviewed_by: ""
---

Đối giới hạn của một xích các tập là hợp của chúng, và mỗi phần tử của hợp nằm trong một tập của xích. Hai phần tử bằng nhau khi chúng trở nên bằng nhau ở một bước sau. Mục này tìm các hình dạng mà với chúng mọi đối giới hạn của tập đều có dạng đơn giản này. Với các hình dạng này, đối giới hạn giao hoán với giới hạn hữu hạn, nên một đối giới hạn của các nhóm theo một hình dạng như vậy là một đối giới hạn của các tập nền.

## Phạm trù lọc

Một [[directed-set|tập định hướng]] có một cận trên cho hai phần tử bất kỳ của nó. Một phạm trù lọc đòi hỏi điều tương tự cho các vật, và còn đòi hỏi hai cấu xạ song song trở nên bằng nhau ở một bước sau.

::: definition def:lim-filtered (Phạm trù lọc và đối giới hạn lọc)
Một phạm trù $J$ là một **phạm trù lọc** khi ba điều kiện sau đúng.

1. $J$ có ít nhất một vật.
2. Với các vật $i$ và $j$, có một vật $k$ và các cấu xạ $i \to k$ và $j \to k$.
3. Với các cấu xạ song song $u, v \colon i \to j$, có một cấu xạ $w \colon j \to k$ với $w \circ u = w \circ v$.

Một **đối giới hạn lọc** là một đối giới hạn của một biểu đồ $D \colon J \to \mathcal{C}$ với $J$ nhỏ và lọc.
:::

::: lean def:lim-filtered
:::

Ba loại phạm trù sau là lọc.

1. Một tập định hướng, xem như một tiền thứ tự. Điều kiện 3 đúng với $w = 1_j$, vì một tiền thứ tự có nhiều nhất một cấu xạ $i \to j$. Xích $\mathbb{N}$ là một ví dụ.
2. Một phạm trù có một vật cuối $1$. Với $u, v \colon i \to j$ song song, các hợp thành của $u$ và $v$ với cấu xạ $j \to 1$ bằng nhau, vì chỉ có một cấu xạ $i \to 1$.
3. Phạm trù đối của tập sắp thứ tự bộ phận các lân cận mở của một điểm $a$ trong một không gian. Hai lân cận $U$ và $V$ chứa lân cận $U \cap V$, và đó là một cận trên theo thứ tự đối.

Phạm trù rời rạc có hai vật không lọc, vì điều kiện 2 không đúng. Cặp song song không lọc: hai cấu xạ $u, v \colon 0 \to 1$ của nó khác nhau, và cấu xạ duy nhất đi ra từ $1$ là $1_1$. Phạm trù $\mathsf{B}G$ của một nhóm $G \ne \{e\}$ cũng không lọc, vì $w g = w$ không đúng khi $g \ne e$. Vậy hình dạng của một đối tích và hình dạng của một bộ đối cân bằng đều không lọc.

Ba điều kiện cho các đối nón trên các mảnh hữu hạn của $J$. Một phạm trù hữu hạn có hữu hạn vật và hữu hạn cấu xạ.

::: lemma lem:lim-finite-cocone (Biểu đồ hữu hạn trong một phạm trù lọc)
Cho $J$ lọc, và cho $F \colon K \to J$ là một biểu đồ với $K$ hữu hạn. Khi đó $F$ có một đối nón.
:::

::: proof
Theo các điều kiện 1 và 2 và quy nạp theo số vật của $K$, có một vật $j_0$ và các cấu xạ $a_k \colon F(k) \to j_0$ với mọi vật $k$ của $K$. Điều kiện đối nón có thể không đúng. Với mỗi cấu xạ $e \colon k \to k'$ của $K$, các cấu xạ $a_{k'} \circ F(e)$ và $a_k$ từ $F(k)$ đến $j_0$ song song. Điều kiện 3 cho $w_e \colon j_0 \to j_e$ với $w_e \circ a_{k'} \circ F(e) = w_e \circ a_k$.

Lại theo điều kiện 2, mọi $j_e$ có các cấu xạ $b_e \colon j_e \to j_1$ đến cùng một vật $j_1$. Các hợp thành $b_e \circ w_e \colon j_0 \to j_1$ song song, và hữu hạn lần dùng điều kiện 3 cho $c \colon j_1 \to j_2$ sao cho mọi $c \circ b_e \circ w_e$ bằng cùng một cấu xạ $w$. Khi đó các cấu xạ $w \circ a_k$ tạo thành một đối nón với đỉnh $j_2$: với mỗi $e \colon k \to k'$,
$$ w \circ a_{k'} \circ F(e) = c \circ b_e \circ w_e \circ a_{k'} \circ F(e) = c \circ b_e \circ w_e \circ a_k = w \circ a_k . $$
:::

::: lean lem:lim-finite-cocone
:::

## Đối giới hạn lọc của tập

Trong đối giới hạn của @prop:lim-set, quan hệ $\sim$ là quan hệ được sinh ra, và hai phần tử có thể bằng nhau qua một chuỗi dài các bước. Với một hình dạng lọc, một bước là đủ.

::: proposition prop:lim-filtered-set (Đối giới hạn lọc của tập)
Cho $J$ nhỏ và lọc, và cho $D \colon J \to \mathsf{Set}$ là một biểu đồ. Trên hợp rời $\coprod_i D(i)$, đặt $(i, x) \approx (j, y)$ khi có các cấu xạ $u \colon i \to k$ và $v \colon j \to k$ với $D(u)(x) = D(v)(y)$. Khi đó $\approx$ là quan hệ tương đương $\sim$ của @prop:lim-set. Vậy đối giới hạn của $D$ là $\coprod_i D(i) / {\approx}$. Mỗi phần tử của đối giới hạn là $s_i(x)$ với một $i$ và một $x$ nào đó, và $s_i(x) = s_i(x')$ khi và chỉ khi $D(w)(x) = D(w)(x')$ với một $w \colon i \to k$ nào đó.
:::

::: proof
Quan hệ $\approx$ phản xạ, với $u = v = 1_i$, và đối xứng. Để chứng minh tính bắc cầu, cho $(i, x) \approx (j, y)$ qua $u \colon i \to k$ và $v \colon j \to k$, và $(j, y) \approx (l, z)$ qua $v' \colon j \to k'$ và $w' \colon l \to k'$. Điều kiện 2 cho $a \colon k \to m$ và $b \colon k' \to m$. Các cấu xạ $a \circ v$ và $b \circ v'$ từ $j$ đến $m$ song song, nên điều kiện 3 cho $c \colon m \to n$ với $c \circ a \circ v = c \circ b \circ v'$. Khi đó
$$ D(c a u)(x) = D(c a v)(y) = D(c b v')(y) = D(c b w')(z) , $$
nên $(i, x) \approx (l, z)$.

Quan hệ $\approx$ chứa các cặp sinh của $\sim$: với $u \colon i \to j$, lấy $u$ và $1_j$. Nếu $(i, x) \approx (j, y)$ qua $u$ và $v$ thì $(i, x) \sim (k, D(u)(x)) = (k, D(v)(y)) \sim (j, y)$. Vậy $\approx$ là quan hệ tương đương nhỏ nhất chứa các cặp sinh, tức là $\sim$.

Với khẳng định cuối, cho $s_i(x) = s_i(x')$, qua $u, v \colon i \to k$ với $D(u)(x) = D(v)(x')$. Điều kiện 3 cho $c$ với $c \circ u = c \circ v$, và $w = c \circ u$ thỏa mãn. Chiều ngược lại suy ra ngay từ định nghĩa của $\approx$.
:::

::: lean prop:lim-filtered-set
:::

@fig:lim-filtered vẽ các hàng đầu tiên của một xích các nhóm có hợp là $\mathbb{Q}$.

::: figure fig:lim-filtered {fig=f6-lim-filtered width=0.8}
Xích các nhóm $\frac{1}{n!} \mathbb{Z}$ và hợp $\mathbb{Q}$ của nó. Bốn hàng cho thấy, với $n = 1, 2, 3, 4$, các điểm $0, 1/n!, \dots, 1$ của $\frac{1}{n!} \mathbb{Z}$ trong đoạn $[0, 1]$. Mỗi hàng nằm trong hàng tiếp theo, và hợp của xích là $\mathbb{Q}$. Chương trình kiểm tra rằng $\frac{1}{n!} \mathbb{Z} \subseteq \frac{1}{(n+1)!} \mathbb{Z}$ với $n \le 6$, và rằng mỗi phân số $p/q$ với $1 \le q \le 30$ nằm trong $\frac{1}{q!} \mathbb{Z}$. Nó tính đối giới hạn của xích các tập hữu hạn của các hàng bằng union-find, và tìm được $25$ điểm của hàng cuối.
:::

1. *Các số hữu tỉ.* Các nhóm $\frac{1}{n!} \mathbb{Z}$ tạo thành một xích, vì $\frac{1}{n!} = \frac{n+1}{(n+1)!}$. Mỗi phân số $p/q$ với $q \ge 1$ nằm trong $\frac{1}{q!} \mathbb{Z}$, vì $q$ chia hết $q!$. Vậy đối giới hạn của xích trong $\mathsf{Set}$ là $\mathbb{Q}$. Nó cũng là đối giới hạn trong $\mathsf{Ab}$. Hai phần tử của hợp nằm trong cùng một nhóm của xích, nên tổng của chúng được xác định ở đó, và một đối nón gồm các đồng cấu cho một đồng cấu trên hợp.
2. *Nhóm Prüfer.* Cố định một số nguyên tố $p$, và đặt $D(n) = \mathbb{Z}/p^n$, với các ánh xạ $\mathbb{Z}/p^n \to \mathbb{Z}/p^{n+1}$, $x \mapsto p x$. Các ánh xạ $x \mapsto x / p^n$ đồng nhất $\mathbb{Z}/p^n$ với nhóm con $\frac{1}{p^n} \mathbb{Z} / \mathbb{Z}$ của $\mathbb{Q}/\mathbb{Z}$. Qua các ánh xạ này, $x \mapsto p x$ trở thành phép bao hàm, vì $x / p^n = p x / p^{n+1}$. Vậy đối giới hạn là hợp $\mathbb{Z}[1/p] / \mathbb{Z}$, tức nhóm Prüfer. Nhóm này vô hạn, và mỗi phần tử của nó có cấp là một lũy thừa của $p$.
3. *Mầm.* Cho $a$ là một điểm của một không gian $X$. Quy tắc $U \mapsto C(U, \mathbb{R})$, cùng với các phép thu hẹp, là một biểu đồ trên phạm trù đối của tập sắp thứ tự bộ phận các lân cận mở của $a$. Theo @prop:lim-filtered-set, đối giới hạn của nó là tập các mầm tại $a$: hai hàm có cùng mầm khi chúng trùng nhau trên một lân cận nhỏ hơn nào đó của $a$. Ở đây các ánh xạ không đơn ánh, nên đối giới hạn không phải là một hợp. Chương 12 gọi đối giới hạn này là một thớ.

## Đối giới hạn lọc giao hoán với giới hạn hữu hạn

Cho $D \colon J \times K \to \mathsf{Set}$ là một hàm tử. Viết $D(u, k)$ cho $D(u, 1_k)$, và $D(j, e)$ cho $D(1_j, e)$. Với mỗi $k$, đặt $C(k) = \operatorname{colim}_j D(j, k)$, và viết $[j, y]$ cho lớp của $y \in D(j, k)$. Các ánh xạ $(x_k)_k \mapsto ([j, x_k])_k$ từ $\lim_k D(j, k)$ đến $\lim_k C(k)$ tạo thành một đối nón theo $j$. Vậy chúng cho một ánh xạ
$$ \varphi \colon \operatorname{colim}_j \lim_k D(j, k) \to \lim_k \operatorname{colim}_j D(j, k) . $$

::: theorem thm:lim-filtered-commute (Đối giới hạn lọc giao hoán với giới hạn hữu hạn)
Cho $J$ nhỏ và lọc, cho $K$ hữu hạn, và cho $D \colon J \times K \to \mathsf{Set}$ là một hàm tử. Khi đó ánh xạ $\varphi$ là một song ánh.
:::

::: proof
Theo @prop:lim-filtered-set, một phần tử của nguồn của $\varphi$ là một lớp $[j, x]$ của một họ tương thích $x = (x_k)$ của $D(j, -)$, và $\varphi([j, x]) = ([j, x_k])_k$. Hai cấu xạ $u$ và $v$ của $J$ với $[j, y] = [j, y']$ trong $C(k)$ có thể được thay bằng một cấu xạ $w \colon j \to m$ với $D(w, k)(y) = D(w, k)(y')$, theo khẳng định cuối của @prop:lim-filtered-set.

*Toàn ánh.* Cho $(c_k) \in \lim_k C(k)$, với $c_k = [j_k, y_k]$. Vì $K$ có hữu hạn vật, các điều kiện 1 và 2 cho một vật $j$ cùng các cấu xạ $a_k \colon j_k \to j$. Thay $y_k$ bằng $D(a_k, k)(y_k)$, phần tử này có cùng lớp. Vậy $c_k = [j, y_k]$ với cùng một $j$ cho mọi $k$. Với mỗi cấu xạ $e \colon k \to k'$ của $K$, tính tương thích nói rằng $[j, D(j, e)(y_k)] = [j, y_{k'}]$ trong $C(k')$. Vậy có $w_e \colon j \to j_e$ với
$$ D(w_e, k')(D(j, e)(y_k)) = D(w_e, k')(y_{k'}) . $$
Các cấu xạ $w_e$ tạo thành một biểu đồ hữu hạn trong $J$. Theo @lem:lim-finite-cocone, biểu đồ này có một đối nón, với đỉnh $j^\ast$, một cấu xạ $b \colon j \to j^\ast$, và các cấu xạ $b_e \colon j_e \to j^\ast$ với $b_e \circ w_e = b$. Khi đó $D(b, k')(D(j, e)(y_k)) = D(b, k')(y_{k'})$ với mỗi $e$. Đặt $z_k = D(b, k)(y_k)$. Vì $D$ là một hàm tử trên $J \times K$, ta có $D(j^\ast, e) \circ D(b, k) = D(b, k') \circ D(j, e)$. Vậy
$$ D(j^\ast, e)(z_k) = D(b, k')(D(j, e)(y_k)) = D(b, k')(y_{k'}) = z_{k'} , $$
và $z = (z_k)$ là một họ tương thích của $D(j^\ast, -)$. Ảnh của nó là $\varphi([j^\ast, z]) = ([j^\ast, z_k])_k = (c_k)$.

*Đơn ánh.* Cho $[j, x]$ và $[j', x']$ có cùng ảnh. Theo điều kiện 2, ta có thể chuyển cả hai đến cùng một vật, nên giả sử $j = j'$. Với mỗi vật $k$, $[j, x_k] = [j, x'_k]$ trong $C(k)$, nên có $w_k \colon j \to m_k$ với $D(w_k, k)(x_k) = D(w_k, k)(x'_k)$. Theo @lem:lim-finite-cocone, biểu đồ hữu hạn gồm các $w_k$ có một đối nón, với một cấu xạ $b \colon j \to m$ phân tích qua mỗi $w_k$. Khi đó $D(b, k)(x_k) = D(b, k)(x'_k)$ với mọi $k$. Vậy ảnh của $x$ và ảnh của $x'$ trong $\lim_k D(m, k)$ bằng nhau, và $[j, x] = [j, x']$.
:::

::: lean thm:lim-filtered-commute
:::

Cả hai giả thiết đều cần thiết. Hai ví dụ cho thấy điều này, và ví dụ thứ ba cho thấy định lý hoạt động.

1. *Một giới hạn vô hạn.* Cho $J = \mathbb{N}$, cho $K$ là phạm trù rời rạc trên $\mathbb{N}$, và đặt $D(n, k) = \{\ast\}$ khi $k < n$ và $D(n, k) = \varnothing$ khi $k \ge n$, với các ánh xạ duy nhất có thể. Mỗi $\operatorname{colim}_n D(n, k)$ là một điểm, nên vế phải của $\varphi$ là một điểm. Mỗi tích $\prod_k D(n, k)$ là rỗng, vì nhân tử $D(n, n)$ của nó rỗng. Vậy vế trái là rỗng.
2. *Một đối tích.* Cho $J$ là phạm trù rời rạc có hai vật, phạm trù này không lọc, và cho $K$ rời rạc có hai vật. Một hàm tử $D$ là bốn tập, $A(j) = D(j, 0)$ và $B(j) = D(j, 1)$. Với $A = (1, 3)$ và $B = (2, 4)$, đối giới hạn của các tích có $1 \cdot 2 + 3 \cdot 4 = 14$ phần tử. Tích của các đối giới hạn có $4 \cdot 6 = 24$ phần tử.
3. *Một xích.* Với xích $0 \to 1 \to 2$, một phạm trù lọc, cho $A$ là các phép bao hàm $\{0\} \subseteq \{0, 1\} \subseteq \{0, 1, 2\}$, và $B$ là các phép bao hàm của các tập có cỡ $2, 3, 4$. Đối giới hạn của $A \times B$ có $12 = 3 \cdot 4$ phần tử, đúng như định lý nói.

Phép thử `TestFilteredCommutes` của gói `finlim` tính hai ví dụ cuối bằng `Colimit`, và tìm được $14$, $24$ và $12$.

Định lý giải thích ví dụ về các số hữu tỉ. Luật nhóm của một nhóm $G$ là một ánh xạ $G \times G \to G$, và định lý với $K$ rời rạc trên hai vật nói rằng $\operatorname{colim}_j (G_j \times G_j)$ là $(\operatorname{colim}_j G_j) \times (\operatorname{colim}_j G_j)$. Vậy các luật nhóm của một biểu đồ lọc các nhóm cho một luật nhóm trên đối giới hạn của các tập. Theo cách này, hàm tử quên $\mathsf{Grp} \to \mathsf{Set}$ bảo toàn đối giới hạn lọc, trong khi nó không bảo toàn đối tích (@sec:lim-preservation). Điều tương tự đúng cho vành và môđun.

::: check chk:lim-filtered
1. Tập sắp thứ tự bộ phận $\{a, b, c\}$ với $a \le c$ và $b \le c$ có phải là một phạm trù lọc không? Tập sắp thứ tự bộ phận $\{a, b\}$ không có quan hệ nào giữa $a$ và $b$ có lọc không?
2. Cho $D \colon \mathbb{N} \to \mathsf{Ab}$ gửi mỗi $n$ đến $\mathbb{Z}$, và mỗi cấu xạ $n \to n + 1$ đến phép nhân với $2$. Chứng minh rằng lớp của $(n, x)$ trong đối giới hạn bằng lớp của $(n + 1, 2x)$, và rằng $[(n, x)] \mapsto x / 2^n$ là một song ánh từ đối giới hạn đến $\mathbb{Z}[1/2]$.
3. Trong nhóm Prüfer $\operatorname{colim}_n \mathbb{Z}/2^n$, tìm cấp của lớp của $3 \in \mathbb{Z}/8$.
:::
