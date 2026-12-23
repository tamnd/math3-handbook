---
title: "Hai đầu"
source: content/G17-geometric-group-theory/05-ends-of-groups/04-gend-two.md
source_hash: "73f284df"
translator: agent
reviewed_by: ""
---

Một nhóm có hai đầu chứa $\mathbb{Z}$ với chỉ số hữu hạn. Để chứng minh điều này, ta đẩy một nửa của đồ thị Cayley vào chính nửa đó (@fig:gend-two).

::: figure fig:gend-two {fig=g17-gend-two width=0.95}
Một đồ thị Cayley dài về hai hướng. Tập $A$ là phần ở bên phải tập hữu hạn $K$. Phần tử $g$ đưa $K$ vào trong $A$, nên $gA$ là một tập con thực sự của $A$. Phần $F = A \setminus gA$ hữu hạn, và các bản tịnh tiến $g^nF$ của nó lát kín nhóm.
:::

::: theorem thm:gend-two (Các nhóm có hai đầu)
Cho $G$ là một nhóm hữu hạn sinh. Các điều sau tương đương.

1. Nhóm $G$ có hai đầu.
2. Nhóm $G$ có một nhóm con cyclic vô hạn với chỉ số hữu hạn.
3. Nhóm $G$ có một nhóm con chuẩn tắc hữu hạn $N$ sao cho $G/N$ đẳng cấu với $\mathbb{Z}$ hoặc với $\mathbb{Z}/2 * \mathbb{Z}/2$.
:::

::: proof
*Từ 2 suy ra 1.* Theo @prop:qiso-first, nhóm $G$ tựa đẳng cự với $\mathbb{Z}$, và $\mathbb{Z}$ có hai đầu. Hãy dùng @thm:gend-invariant.

*Từ 3 suy ra 1.* Nhóm $G$ tựa đẳng cự với $G/N$. Nếu $c$ và $c'$ sinh ra hai nhân tử của $\mathbb{Z}/2 * \mathbb{Z}/2$, thì mỗi phần tử là $(cc')^n$ hoặc $(cc')^nc$ với $n \in \mathbb{Z}$. Vậy $\langle cc' \rangle$ là cyclic vô hạn có chỉ số $2$, và $G/N$ có tính chất 2 trong cả hai trường hợp.

*Chuẩn bị cho 1.* Cho $X$ là một đồ thị Cayley của $G$ với hai đầu $\varepsilon^+$ và $\varepsilon^-$. Ta viết $A^* = G \setminus A$ với một tập $A \subseteq G$, và viết $A \sim B$ nếu $A$ và $B$ chỉ khác nhau ở hữu hạn phần tử. Ta xét các tập $A$ có hữu hạn cạnh giữa $A$ và $A^*$. Với một tập như vậy và một đầu $\varepsilon$, lấy một tập hữu hạn $K$ chứa mọi đầu mút của các cạnh này. Khi đó $\varepsilon(K)$ nằm trong $A$ hoặc trong $A^*$, và ta nói rằng $\varepsilon$ nằm trong $A$ hoặc trong $A^*$. Một tập $K$ lớn hơn cho cùng câu trả lời. Giả sử $A$ và $B$ là hai tập như vậy chứa cùng các đầu. Chọn một tập hữu hạn $K$ dùng được cho cả hai, sao cho $\varepsilon^+(K) \neq \varepsilon^-(K)$. Khi đó $X \setminus K$ có hai thành phần vô hạn và hữu hạn thành phần hữu hạn, và các thành phần vô hạn rời với hiệu đối xứng của $A$ và $B$. Vậy $A \sim B$.

Bây giờ chọn một tập hữu hạn liên thông $K$ với $1 \in K$ và $\varepsilon^+(K) \neq \varepsilon^-(K)$, và đặt $A = \varepsilon^+(K)$. Mỗi cạnh rời $A$ kết thúc trong $K$, nên chỉ có hữu hạn cạnh như vậy. Các phần tử $h$ với $h\varepsilon^+ = \varepsilon^+$ tạo thành một nhóm con $H$ có chỉ số $1$ hoặc $2$. Với $h \in H$, các tập $hA$ và $A$ chứa cùng một đầu $\varepsilon^+$, nên $hA \sim A$.

*Từ 1 suy ra 2.* Trước hết ta tìm một $g \in H$ với $gA \subsetneq A$. Tập $A \cap H$ vô hạn. Điều này rõ ràng khi $H = G$. Nếu không, chọn $x \in G \setminus H$. Có vô số $y \in A$ cách $K$ một khoảng lớn hơn $|x|$, và với mỗi $y$ như vậy, $y$ nằm trong $H$ hoặc $yx^{-1}$ nằm trong $H$. Vì $d(y, yx^{-1}) = |x|$, một đường đi ngắn nhất từ $y$ đến $yx^{-1}$ tránh $K$, và do đó $yx^{-1} \in A$. Vậy theo @lem:gend-translates có $g \in A \cap H$ với $gK \subseteq A$. Khi đó $gA$ là thành phần của $X \setminus gK$ ứng với $g\varepsilon^+ = \varepsilon^+$. Tập $K \cup \varepsilon^-(K)$ liên thông và rời với $gK$, nên nó nằm trong thành phần ứng với $\varepsilon^-$. Vậy $gA$ rời với $K$. Tập $gA \cup gK$ liên thông, rời với $K$ và chứa $gK \subseteq A$. Vậy nó nằm trong $A$, và $gA \subsetneq A$.

Tập $F = A \setminus gA$ hữu hạn và khác rỗng. Ta có $\cdots \subsetneq g^2A \subsetneq gA \subsetneq A \subsetneq g^{-1}A \subsetneq \cdots$, nên $g$ có cấp vô hạn. Ta khẳng định rằng $\bigcap_{n \geq 0} g^nA$ rỗng. Cho $x$ nằm trong mọi $g^nA$ với $n \geq 0$, và cho $y \in A^*$. Một đường đi từ $x$ đến $y$ chứa, với mỗi $n \geq 0$, một cạnh rời $g^nA$. Vậy có một cạnh $e$ của đường đi rời $g^nA$ với vô số $n$, và khi đó $g^{-n}e$ rời $A$. Chỉ có hữu hạn cạnh như vậy, nên $g^{-n}e = g^{-m}e$ với vô số $n$ và một $m$ cố định. Nhưng một phần tử đưa một cạnh vào chính nó thì hoán vị hai đầu mút của cạnh đó, và $G$ tác động tự do trên các đỉnh. Vậy có không quá hai phần tử đưa $e$ vào chính nó, một mâu thuẫn. Tương tự, một đường đi từ một điểm ở ngoài mọi $g^{-n}A$ đến một điểm của $A$ cho thấy $\bigcup_{n \geq 0} g^{-n}A = G$. Vậy với mỗi $x \in G$ có một $n \in \mathbb{Z}$ lớn nhất với $x \in g^nA$, và khi đó $x \in g^nF$. Do đó ta có
$$ G = \bigcup_{n \in \mathbb{Z}} g^nF . $$ {#eq:gend-tiles}
Nhóm $G$ là hợp của các lớp kề $\langle g \rangle f$ với $f \in F$, và $\langle g \rangle$ có chỉ số hữu hạn.

*Từ 1 suy ra 3.* Với các tập $P \sim Q$, đặt $[P : Q] = |P \setminus Q| - |Q \setminus P|$. Nếu $P \sim Q \sim R$, thì
$$ [P : Q] + [Q : R] = [P : R] , \qquad [Q : P] = -[P : Q] , \qquad [P^* : Q^*] = -[P : Q] , $$ {#eq:gend-index}
như bạn thấy khi xét đóng góp của từng điểm. Ngoài ra $[hP : hQ] = [P : Q]$ với $h \in G$. Với $h \in H$, đặt $\varphi(h) = [A : hA]$. Khi đó $\varphi(hh') = [A : hA] + [hA : hh'A] = \varphi(h) + \varphi(h')$, nên $\varphi \colon H \to \mathbb{Z}$ là một đồng cấu, và $\varphi(g) = |F| > 0$. Gọi $N$ là hạt nhân của nó. Khi đó $H/N \cong \mathbb{Z}$. Không có lũy thừa $g^n$ nào với $n \neq 0$ nằm trong $N$, nên các phần tử khác nhau của $N$ nằm trong các lớp kề khác nhau của $\langle g \rangle$. Có hữu hạn lớp kề, nên $N$ hữu hạn. Một phần tử cấp hữu hạn của $H$ nằm trong $N$, vì $\mathbb{Z}$ không có phần tử cấp hữu hạn nào ngoài $0$. Vậy $N$ là tập mọi phần tử cấp hữu hạn của $H$. Nhóm con $H$ chuẩn tắc trong $G$, nên $N$ chuẩn tắc trong $G$. Với $G = H$, chứng minh đã xong.

Cho $G \neq H$ và $x \in G \setminus H$. Khi đó $x$ đổi chỗ hai đầu, nên $xA \sim A^*$. Cho $h \in H$, và đặt $P = xA$, $k = xhx^{-1} \in H$. Ta có $kP = xhA$, nên $[P : kP] = \varphi(h)$. Từ @eq:gend-index và $P \sim A^*$ ta được
$$ [P : kP] = [P : A^*] + [A^* : kA^*] + [kA^* : kP] = [A^* : kA^*] = -\varphi(k) . $$
Vậy $\varphi(xhx^{-1}) = -\varphi(h)$. Gọi $\bar x$ là ảnh của $x$ trong $G/N$, và cho $t$ sinh ra $H/N \cong \mathbb{Z}$. Khi đó $\bar x t \bar x^{-1} = t^{-1}$. Phần tử $\bar x^2$ nằm trong $H/N$, nên nó là một lũy thừa $t^m$. Nó giao hoán với $\bar x$, nên $t^m = \bar x t^m \bar x^{-1} = t^{-m}$ và $m = 0$. Vậy $\bar x^2 = 1$, và $(t\bar x)^2 = t (\bar x t \bar x^{-1}) \bar x^2 = 1$. Do đó có một đồng cấu từ $\mathbb{Z}/2 * \mathbb{Z}/2$ đến $G/N$ với $c \mapsto t\bar x$ và $c' \mapsto \bar x$. Nó đưa $(cc')^n$ đến $t^n$ và đưa $(cc')^nc$ đến $t^{n+1} \bar x$. Các phần tử này khác nhau và là toàn bộ $G/N$, nên đồng cấu này là một đẳng cấu.
:::

Chứng minh cho thấy cách phân biệt hai trường hợp: ta có $G/N \cong \mathbb{Z}$ khi và chỉ khi $G$ cố định cả hai đầu.

::: example ex:gend-two (Ba nhóm có hai đầu)
Với $\mathbb{Z} \times \mathbb{Z}/2$, nhóm con $N$ là nhân tử $\mathbb{Z}/2$. Nhóm nhị diện vô hạn $D_\infty$ của @exr:qiso-dihedral được sinh bởi hai phép phản xạ $x \mapsto -x$ và $x \mapsto 1 - x$. Nó đẳng cấu với $\mathbb{Z}/2 * \mathbb{Z}/2$, và ở đây $N$ tầm thường. Nó có hai đầu nhưng không đẳng cấu với $\mathbb{Z}$, và mỗi phép phản xạ đổi chỗ hai đầu. Trong $\langle a, t \mid a^3 = 1, tat^{-1} = a^{-1} \rangle$, nhóm con $N = \langle a \rangle$ có thương $\mathbb{Z}$. Nhóm này không đẳng cấu với $\mathbb{Z} \times \mathbb{Z}/3$, vì $a$ và $t$ không giao hoán với nhau.
:::

::: check chk:gend-two
1. Cho $G = \mathbb{Z} \times \mathbb{Z}/2$ với $A = \{ (n, i) : n \geq 1 \}$. Tính $\varphi(h)$ với $h = (5, 1)$.
2. Nhóm con $H$ là gì với $G = D_\infty$, và $\varphi$ là gì trên nhóm con đó?
3. Một nhóm có hai đầu có thể chứa $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/2$ không? Nó có thể chứa $\mathbb{Z}^2$ không?
:::
