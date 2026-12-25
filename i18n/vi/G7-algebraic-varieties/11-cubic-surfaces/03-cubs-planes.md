---
title: "Năm mặt phẳng"
source: content/G7-algebraic-varieties/11-cubic-surfaces/03-cubs-planes.md
source_hash: "ffc48d97"
translator: agent
reviewed_by: ""
---

## Các mặt phẳng chứa một đường thẳng

Cho $S = V(F)$ là một mặt bậc ba trơn. Theo @thm:grsm-lines-surfaces nó chứa một đường thẳng $l$. Một mặt phẳng $H$ chứa $l$ cắt $S$ theo $l$ và một đường conic, theo @prop:cubs-plane-sections. Khi ta quay $H$ quanh $l$, đường conic thay đổi. Với những mặt phẳng nào thì nó là một cặp đường thẳng?

Ta chọn các tọa độ $x, y, z, w$ sao cho $l$ là $z = w = 0$. Vì $F = 0$ trên $l$, mỗi hạng tử của $F$ chứa $z$ hoặc $w$. Ta sắp xếp theo các lũy thừa của $x$ và $y$:
$$ F = ax^2 + bxy + cy^2 + dx + ey + f . $$ {#eq:cubs-sorted}
Ở đây $a, \dots, f \in k[z, w]$ bằng $0$ hoặc là các dạng, trong đó $a, b, c$ có bậc $1$, $d, e$ có bậc $2$ và $f$ có bậc $3$. Các mặt phẳng chứa $l$ là các tập
$$ H_{[\lambda : \mu]} = \{ [x : y : \lambda s : \mu s] \} , \qquad [\lambda : \mu] \in \mathbb{P}^1 , $$ {#eq:cubs-pencil}
và $[x : y : s]$ là các tọa độ trong $H_{[\lambda : \mu]}$, với $l$ là đường thẳng $s = 0$. Thiết diện là
$$ F(x, y, \lambda s, \mu s) = s \, (ax^2 + bxy + cy^2 + dxs + eys + fs^2) , $$ {#eq:cubs-section}
trong đó $a, \dots, f$ bây giờ chỉ các giá trị tại $(\lambda, \mu)$. Nhân tử trong ngoặc là *đường conic còn lại* của $H_{[\lambda : \mu]}$.

::: lemma lem:cubs-conic (Khi nào một đường conic là một cặp đường thẳng) {lean="none: Mathlib does not have the criterion that a ternary quadratic form is a product of two linear forms exactly when this determinant vanishes, in every characteristic"}
Cho $q = ax^2 + bxy + cy^2 + dxs + eys + fs^2$ là một dạng có các hệ số trong $k$, và đặt
$$ \Delta(q) = 4acf + bde - ae^2 - cd^2 - fb^2 . $$ {#eq:cubs-delta}
Khi đó $\Delta(q) = 0$ khi và chỉ khi $q$ là tích của hai dạng tuyến tính. Điều này đúng trong mọi đặc số.
:::

::: proof
*Đổi tọa độ.* Cho $q'$ là dạng có được từ $q$ bằng một phép thế tuyến tính với ma trận $M$. Khi đó $\Delta(q') = (\det M)^2\Delta(q)$. Đây là một đẳng thức giữa các đa thức có hệ số nguyên theo $a, \dots, f$ và các phần tử của $M$. Trên $\mathbb{Q}$ nó đúng, vì $2\Delta(q)$ là định thức của ma trận đối xứng
$$ \begin{pmatrix} 2a & b & d \\ b & 2c & e \\ d & e & 2f \end{pmatrix} . $$ {#eq:cubs-hessian}
Vậy nó đúng trên mọi trường.

*Một tích.* Nếu $q$ là tích của hai dạng tuyến tính, thì trong các tọa độ thích hợp $q = xy$ hoặc $q = ax^2$. Trong cả hai trường hợp $\Delta(q) = 0$.

*Chiều ngược lại.* Cho $\Delta(q) = 0$. Chỉ cần tìm một điểm $p$ mà tại đó $q$ và ba đạo hàm của nó bằng $0$. Sau đó ta đưa $p$ về $[0 : 0 : 1]$. Khi ấy $d = e = f = 0$, nên $q$ là một dạng chỉ theo $x$ và $y$, và nó bằng $0$ hoặc là tích của hai dạng tuyến tính (@prop:pvar-line-hypersurface).

Ma trận @eq:cubs-hessian chuyển $(x, y, s)$ thành ba đạo hàm của $q$. Nếu $\operatorname{char} k \ne 2$ thì định thức của nó bằng $0$, nên có một điểm $p$ mà tại đó các đạo hàm bằng $0$. Công thức Euler $2q = xq_x + yq_y + sq_s$ cho $q(p) = 0$.

Cho $\operatorname{char} k = 2$. Nếu $b = d = e = 0$, thì $q = ax^2 + cy^2 + fs^2$ là bình phương của một dạng tuyến tính, vì $k$ chứa các căn bậc hai. Nếu không, đặt $p = [e : d : b]$. Ba đạo hàm $by + ds$, $bx + es$, $dx + ey$ bằng $0$ tại $p$. Và $q(e, d, b) = ae^2 + cd^2 + fb^2 + 3bde = \Delta(q) = 0$.
:::

Với các đường conic còn lại, $\Delta$ là một hàm của mặt phẳng. Do các bậc của $a, \dots, f$, mỗi hạng tử trong năm hạng tử của nó bằng $0$ hoặc là một dạng bậc $5$ theo $\lambda$ và $\mu$. Chẳng hạn bậc của $acf$ là $1 + 1 + 3$, và bậc của $bde$ là $1 + 2 + 2$. Vậy nếu $\Delta \ne 0$ thì có nhiều nhất là năm mặt phẳng với $\Delta = 0$. Các tọa độ khác với cùng đường thẳng $l$ chỉ làm thay đổi $\Delta$ bằng một phép thế tuyến tính của $\lambda, \mu$ và một nhân tử hằng số. Điều này suy ra từ chứng minh của @lem:cubs-conic.

Nhìn vào @fig:cubs-five-planes ta thấy điều sắp được chứng minh.

::: definition def:cubs-tritangent (Mặt phẳng tiếp xúc tại ba điểm)
Một **mặt phẳng tiếp xúc tại ba điểm** của một mặt bậc ba trơn $S$ là một mặt phẳng cắt $S$ theo ba đường thẳng.
:::

::: lean def:cubs-tritangent
:::

Nếu ba đường thẳng không cùng đi qua một điểm, thì mặt phẳng này là mặt phẳng tiếp xúc tại ba điểm mà ở đó hai trong ba đường cắt nhau. Đây là lý do của tên gọi.

::: theorem thm:cubs-five-planes (Năm mặt phẳng chứa một đường thẳng) {lean="none: Mathlib has no tritangent planes of a smooth cubic surface with their parameters as zeros of a quintic, so this theorem has no statement there"}
Cho $l$ là một đường thẳng trên một mặt bậc ba trơn $S$.

1. Có đúng năm mặt phẳng tiếp xúc tại ba điểm $H_1, \dots, H_5$ chứa $l$. Các tham số của chúng là các không điểm của $\Delta$, và mỗi không điểm đều đơn.
2. Gọi $l_i$ và $l_i'$ là hai đường thẳng còn lại của $S$ trong $H_i$. Mười đường thẳng $l_1, l_1', \dots, l_5, l_5'$ khác nhau và cắt $l$. Mọi đường thẳng của $S$ cắt $l$ và khác $l$ là một trong mười đường đó.
3. Nếu $i \ne j$, thì $l_i$ và $l_i'$ không cắt $l_j$ và cũng không cắt $l_j'$.
:::

::: proof
*Phần 1.* Theo @lem:cubs-conic và @prop:cubs-plane-sections các mặt phẳng tiếp xúc tại ba điểm chứa $l$ là các mặt phẳng với $\Delta = 0$. Dạng $\Delta$ bằng $0$, hoặc nó có một không điểm trong $\mathbb{P}^1$. Vậy có một mặt phẳng $H$ với $\Delta = 0$. Ta chọn các tọa độ sao cho $H$ là $w = 0$, tức là $[\lambda : \mu] = [1 : 0]$. Ta khẳng định rằng hệ số của $\lambda^4\mu$ trong $\Delta$ khác $0$. Khi đó $\Delta \ne 0$ và không điểm này là đơn. Vì điều này đúng với mỗi không điểm, có năm không điểm.

Mặt phẳng $H$ chứa $l$ và hai đường thẳng nữa $m$ và $n$ của $S$. Trong $H$ đường thẳng $l$ là $z = 0$. Ta viết $F = F_H(x, y, z) + wQ$. Ta tính modulo $\mu^2$ với $\lambda = 1$, tức là với $z = 1$ và modulo $w^2$.

*Trường hợp thứ nhất: $l$, $m$, $n$ không cùng đi qua một điểm.* Khi đó ta có thể chọn $x$ và $y$ sao cho trong $H$ đường thẳng $m$ là $x = 0$ và $n$ là $y = 0$. Sau khi chia cho một hằng số, $F = xyz + wQ$. Vậy $b = z + b_1w$ với một hằng số $b_1$, và $w$ chia hết $a$, $c$, $d$, $e$ và $f$. Mỗi hạng tử của $\Delta$ khác $fb^2$ có hai nhân tử chia hết cho $w$. Vậy
$$ \Delta \equiv -f_1\lambda^4\mu \pmod{\mu^2} , $$
trong đó $f_1$ là hệ số của $z^2w$ trong $F$. Điểm $[0 : 0 : 1 : 0]$ nằm trên $S$. Các đạo hàm của $F$ theo $x$, $y$, $z$ bằng $0$ tại đó, và đạo hàm theo $w$ là $f_1$. Vì $F$ trơn, $f_1 \ne 0$.

*Trường hợp thứ hai: $l$, $m$, $n$ cùng đi qua một điểm $p$.* Ta chọn $x$ và $y$ sao cho $p = [0 : 1 : 0 : 0]$, và sao cho trong $H$ đường thẳng $m$ là $x = 0$ và $n$ là $x = z$. Khi đó $F = xz(x - z) + wQ$. Vậy $a = z + a_1w$ và $d = -z^2 + w(\cdots)$, và $w$ chia hết $b$, $c$, $e$ và $f$. Hạng tử duy nhất của $\Delta$ không có nhân tử $w^2$ là $cd^2$. Vậy
$$ \Delta \equiv -c_1\lambda^4\mu \pmod{\mu^2} , $$
trong đó $c_1$ là hệ số của $y^2w$ trong $F$. Tại $p$ các đạo hàm của $F$ theo $x$, $y$, $z$ bằng $0$, và đạo hàm theo $w$ là $c_1$. Vậy $c_1 \ne 0$.

*Phần 2.* Hai mặt phẳng $H_i$ và $H_j$ chỉ có $l$ là phần chung. Vậy mười đường thẳng khác nhau, và mỗi đường cắt $l$, vì nó nằm trong một mặt phẳng cùng với $l$. Cho $m \ne l$ là một đường thẳng của $S$ cắt $l$. Mặt phẳng $H$ chứa $l$ và $m$ cắt $S$ theo $l$, theo $m$ và theo một đường thẳng thứ ba. Vậy $H$ là một trong các $H_i$, và $m$ là $l_i$ hoặc $l_i'$.

*Phần 3.* Một điểm chung của $l_i$ và $l_j$ nằm trong $H_i \cap H_j = l$. Khi đó $l$, $l_i$ và $l_j$ là ba đường thẳng của $S$ đi qua cùng một điểm. Theo @prop:cubs-three-lines chúng nằm trong một mặt phẳng, nhưng $H_i \ne H_j$. Với các cặp khác cũng vậy.
:::

::: figure fig:cubs-five-planes {fig=g7-cubs-five-planes width=0.85}
Một đường thẳng $l$ của một mặt bậc ba trơn, vẽ ở giữa, và năm mặt phẳng tiếp xúc tại ba điểm chứa nó. Mỗi mặt phẳng chứa hai đường thẳng nữa của mặt. Bản thân mặt bậc ba không được vẽ. Các đường thẳng trong những mặt phẳng khác nhau không cắt nhau.
:::

Vậy mỗi đường thẳng của $S$ cắt đúng mười đường khác.

::: example ex:cubs-fermat-planes (Một đường thẳng của mặt Fermat)
Cho $\operatorname{char} k \ne 3$, và cho $l$ là đường thẳng $x + y = z + w = 0$ của mặt Fermat. Ta dùng $u = x + y$ và $v = z + w$ thay cho $y$ và $w$. Vì $x^3 + y^3 = u(3x^2 - 3ux + u^2)$, mặt phẳng $u = \lambda s$, $v = \mu s$ có đường conic còn lại
$$ \lambda(3x^2 - 3\lambda xs + \lambda^2s^2) + \mu(3z^2 - 3\mu zs + \mu^2s^2) = 0 $$ {#eq:cubs-fermat-conic}
với các tọa độ $x$, $z$, $s$. Với $a = 3\lambda$, $b = 0$, $c = 3\mu$, $d = -3\lambda^2$, $e = -3\mu^2$ và $f = \lambda^3 + \mu^3$ ta được
$$ \Delta = 36\lambda\mu(\lambda^3 + \mu^3) - 27\lambda\mu^4 - 27\lambda^4\mu = 9\lambda\mu(\lambda^3 + \mu^3) . $$
Dạng này có năm không điểm đơn: $\lambda = 0$, $\mu = 0$ và $\lambda = -\omega\mu$ với $\omega^3 = 1$. Mặt phẳng $\mu = 0$ là $z + w = 0$. Nó chứa $l$ và các đường thẳng $x + \omega y = z + w = 0$ với hai căn bậc ba còn lại $\omega \ne 1$.
:::

Một khi ta biết rằng $H$ cắt $S$ theo ba đường thẳng khác nhau, chứng minh chỉ dùng tính trơn của $S$ qua một đạo hàm tại một điểm. Nếu $S$ có một điểm kỳ dị ở ngoài $l$, thì $\Delta$ bằng $0$ hoặc có một không điểm bội (@exr:cubs-multiple-root).

::: check chk:cubs-planes
1. Gọi $l$ là đường thẳng của @ex:cubs-fermat-planes. Với những mặt phẳng nào trong năm mặt phẳng của nó thì ba đường thẳng cùng đi qua một điểm, nếu $\operatorname{char} k \ne 2$?
2. Mặt $xyz = w^3$ chứa đường thẳng $x = w = 0$. Tính dạng $\Delta$ cho đường thẳng này. Kết quả nói lên điều gì?
3. Trong một mặt phẳng tiếp xúc tại ba điểm, hai trong ba đường thẳng có thể bằng nhau không?
:::
