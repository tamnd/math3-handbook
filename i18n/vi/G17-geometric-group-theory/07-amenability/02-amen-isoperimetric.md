---
title: "Hằng số đẳng chu"
source: content/G17-geometric-group-theory/07-amenability/02-amen-isoperimetric.md
source_hash: "9e7eb95e"
translator: agent
reviewed_by: ""
---

Từ đây trở đi, $S$ là một tập phần tử sinh hữu hạn đối xứng của $G$. Nó có thể chứa các phần tử cấp $2$, và nó có thể chứa $1$. Với $x \in F$ và $y \notin F$, có một cạnh nối $x$ và $y$ khi và chỉ khi $y = xs$ với một $s \in S$ nào đó, và khi đó $s = x^{-1}y$ là duy nhất. Vậy
$$ |\partial F| = \big| \{ (x, s) : x \in F, \ s \in S, \ xs \notin F \} \big| = \sum_{s \in S} |Fs \setminus F| . $$ {#eq:amen-count}
Dạng cuối đúng vì $x \mapsto xs$ là một song ánh từ $\{ x \in F : xs \notin F \}$ đến $Fs \setminus F$. Một phần tử $s$ cấp $2$ cho một cạnh tại mỗi đỉnh, và $s = 1$ không cho cạnh nào.

::: definition def:amen-constant (Hằng số đẳng chu)
**Hằng số đẳng chu của một nhóm** $G$ đối với $S$ là
$$ h(G, S) = \inf \Big\{ \frac{|\partial F|}{|F|} : F \subseteq G \text{ hữu hạn và khác rỗng} \Big\} . $$ {#eq:amen-constant}
:::

::: definition def:amen-group (Nhóm amenable)
Một **nhóm hữu hạn sinh amenable** là một nhóm hữu hạn sinh $G$ có $h(G, S) = 0$ với một tập phần tử sinh hữu hạn đối xứng $S$ nào đó.
:::

Theo @thm:amen-invariant, mà ta sẽ chứng minh dưới đây, cách chọn $S$ không quan trọng. Với một nhóm hữu hạn, lấy $F = G$. Không có cạnh nào đi ra khỏi tập này, nên $h(G, S) = 0$ và $G$ là amenable. Trong một nhóm vô hạn, mỗi tập hữu hạn khác rỗng có một cạnh đi ra khỏi nó, vì đồ thị Cayley liên thông. Khi đó $h(G, S) = 0$ có nghĩa là có các tập hữu hạn $F_n$ với $|\partial F_n| / |F_n| \to 0$.

::: example ex:amen-first (Các lưới và các nhóm tự do)
Theo @ex:amen-square, nhóm $\mathbb{Z}^2$ là amenable. Với $F_2$ và cơ sở $a, b$, @prop:amen-tree-boundary cho $|\partial F| / |F| = 2 + 2c/|F| > 2$ với mỗi $F$, và các tập liên thông cho tỉ số gần $2$ tùy ý. Vậy $h = 2$. Không có tập hữu hạn nào đạt được cận dưới đúng này.
:::

::: example ex:amen-lamplighter (Nhóm người thắp đèn)
Các phần tử của $L_2$ là các cặp $(A, p)$ gồm một tập hữu hạn $A$ các đèn sáng và vị trí $p$ của người thắp đèn (@def:wmet-lamplighter). Lấy $S = \{ a, t, t^{-1} \}$, trong đó $a$ bật tắt đèn tại $p$, còn $t$ và $t^{-1}$ di chuyển một bước. Cho $F_n$ gồm mọi $(A, p)$ với $A \subseteq \{ 0, \dots, n - 1 \}$ và $0 \leq p < n$. Tập này có $n2^n$ phần tử. Phần tử sinh $a$ không đi ra khỏi $F_n$. Phần tử sinh $t$ chỉ đi ra khỏi nó từ $p = n - 1$, và $t^{-1}$ chỉ đi ra từ $p = 0$. Vậy có $2 \cdot 2^n$ cạnh đi ra khỏi $F_n$, và tỉ số là $\frac2n$ (@fig:amen-lamplighter). Nhóm này là amenable, mặc dù nó có tăng trưởng theo hàm mũ (@ex:grow-lamplighter).
:::

::: figure fig:amen-lamplighter {fig=g17-amen-lamplighter width=1.0}
Tập $F_3$ trong nhóm người thắp đèn. Mỗi cột là một tập $A$ các đèn sáng, và mỗi hàng là một vị trí $p$. Các cạnh bên trong một cột là các bước đi, và các cung trong một hàng ứng với phần tử $a$ bật tắt đèn. Các cạnh nét đứt đi ra khỏi tập: một cạnh lên trên và một cạnh xuống dưới ở mỗi cột trong tám cột, tức là $16$ cạnh cho $24$ phần tử.
:::

## Biên và lân cận

Với $m \geq 1$, gọi $N_m(F)$ là tập các điểm ở khoảng cách không quá $m$ từ $F$, và đặt $b(m) = |B(m)|$.

::: lemma lem:amen-thick (Cạnh và điểm)
Cho $F \subseteq G$ hữu hạn và khác rỗng, và cho $m \geq 1$. Khi đó
$$ \frac{|\partial F|}{|S|} \leq |N_1(F) \setminus F| \qquad \text{và} \qquad |N_m(F) \setminus F| \leq b(m) \, |\partial F| . $$
:::

::: proof
Mỗi cạnh của $\partial F$ kết thúc tại một điểm của $N_1(F) \setminus F$, và một điểm có không quá $|S|$ cạnh. Đó là bất đẳng thức thứ nhất. Với bất đẳng thức thứ hai, cho $y \in N_m(F) \setminus F$. Một đường đi gồm không quá $m$ bước dẫn từ một điểm của $F$ đến $y$. Nó đi ra khỏi $F$ lần cuối trên một cạnh của $\partial F$. Gọi $z \notin F$ là đầu mút ở ngoài của cạnh này. Khi đó $y = zg$ với $g \in B(m)$. Vậy $y$ được xác định bởi một cạnh của $\partial F$ và một phần tử của $B(m)$.
:::

::: theorem thm:amen-invariant (Tính amenable là một bất biến tựa đẳng cự)
Cho $G$ và $H$ là các nhóm hữu hạn sinh với các tập phần tử sinh hữu hạn đối xứng $S$ và $T$. Nếu $G$ và $H$ tựa đẳng cự và $h(H, T) = 0$, thì $h(G, S) = 0$. Nói riêng, việc $h(G, S) = 0$ hay không thì không phụ thuộc vào $S$.
:::

::: proof
Cho $f \colon G \to H$ là một phép tựa đẳng cự với các hằng số $(L, C)$, trong đó $C \geq 1$ là một số nguyên. Cho $F \subseteq H$ hữu hạn và khác rỗng. Đặt
$$ E = \{ x \in G : d(f(x), F) \leq C \} . $$

*Tập $E$ không nhỏ.* Với mỗi $y \in F$ có một $x \in G$ với $d(f(x), y) \leq C$, và $x$ này thuộc $E$. Mỗi $x$ được dùng cho không quá $b_H(C)$ điểm $y$. Vậy $|E| \geq |F| / b_H(C)$, và $E$ khác rỗng.

*Các thớ.* Nếu $f(x) = f(x')$, thì $d(x, x') \leq LC$ theo cận dưới của một phép tựa đẳng cự. Vậy mỗi điểm của $H$ có không quá $b_G(LC)$ nghịch ảnh. Nói riêng, $E$ hữu hạn.

*Biên.* Cho $x \in E$ và $s \in S$ với $xs \notin E$. Khi đó $f(xs) \notin F$. Khoảng cách giữa $f(x)$ và $f(xs)$ không quá $L + C$, nên $f(xs)$ nằm trong $N_m(F) \setminus F$ với mỗi số nguyên $m \geq L + 2C$. Với $s$ cố định, điểm $xs$ xác định $x$. Từ các thớ và @lem:amen-thick, ta được
$$ |\partial E| \leq |S| \, b_G(LC) \, |N_m(F) \setminus F| \leq |S| \, b_G(LC) \, b_H(m) \, |\partial F| . $$
Kết hợp lại, ta có $|\partial E| / |E| \leq K \, |\partial F| / |F|$ với một hằng số $K$ không phụ thuộc vào $F$. Vậy $h(G, S) \leq K \, h(H, T)$, và điều này chứng minh khẳng định thứ nhất.

Với hai tập phần tử sinh $S$ và $S'$ của $G$, ánh xạ đồng nhất là một phép tựa đẳng cự giữa hai mêtric từ (@prop:qiso-first).
:::

Vậy một nhóm con $H$ có chỉ số hữu hạn trong $G$ là amenable khi và chỉ khi $G$ là amenable. Điều tương tự đúng cho $G$ và $G/N$ với một nhóm con chuẩn tắc hữu hạn $N$ (@prop:qiso-first). Không có nhóm nào tựa đẳng cự với $\mathbb{Z}^n$ lại tựa đẳng cự với một nhóm tự do hạng $2$. Chứng minh trên dùng rất ít về nhóm: chỉ cần các hình cầu hữu hạn có số phần tử chỉ phụ thuộc vào bán kính.

::: proposition prop:amen-growth (Tăng trưởng chậm)
Gọi $\omega$ là tốc độ tăng trưởng của $G$ đối với $S$. Khi đó $\omega \geq 1 + h(G, S)/|S|$. Vậy một nhóm hữu hạn sinh có tăng trưởng dưới hàm mũ là amenable.
:::

::: proof
Một cạnh đi ra khỏi hình cầu $B(n)$ kết thúc tại một điểm có độ dài $n + 1$. Vậy @lem:amen-thick cho $b(n + 1) - b(n) \geq |\partial B(n)| / |S| \geq b(n) \, h/|S|$, trong đó $h = h(G, S)$. Bằng quy nạp, ta được $b(n) \geq (1 + h/|S|)^n$. Nếu tăng trưởng là dưới hàm mũ, thì $\omega = 1$ và $h = 0$.
:::

Vậy mọi nhóm abel hữu hạn sinh là amenable. Điều tương tự đúng cho nhóm Heisenberg và cho nhóm Grigorchuk $\mathfrak{G}$, một nhóm có tăng trưởng trung gian (@thm:grow-intermediate). Mệnh đề đảo của @prop:amen-growth là sai: nhóm người thắp đèn có tăng trưởng theo hàm mũ, và các hình cầu của nó không phải là các tập có tỉ số nhỏ. Với $F_2$, cận này cho $\omega \geq \frac32$, còn giá trị đúng là $\omega = 3$.

::: pitfall
Tỉ số nhỏ là một tính chất của những tập được chọn khéo. Trong $L_2$, tỉ số $|\partial B(n)| / |B(n)|$ không dần tới $0$, vì $b(n + 1) - b(n) \leq |\partial B(n)|$ và $b(n) \geq \omega^n$ với $\omega > 1$. Để chứng tỏ rằng một nhóm không amenable, bạn phải xét mọi tập hữu hạn.
:::

::: check chk:amen-isoperimetric
1. Cho $S' = S \cup \{ 1 \}$. So sánh $h(G, S')$ và $h(G, S)$.
2. Đưa ra một tập hữu hạn $F$ trong $\mathbb{Z} \times \mathbb{Z}/2$ có $|\partial F| / |F| = \frac1n$ đối với các phần tử sinh $(\pm 1, 0)$ và $(0, 1)$.
3. Vì sao chứng minh của @thm:amen-invariant dùng tập $E$ mà không dùng nghịch ảnh $f^{-1}(F)$?
:::
