---
title: "Bài tập"
source: content/A15-finite-group-theory/09-classical-groups/exercises.md
source_hash: "ca9939ea"
translator: agent
reviewed_by: ""
---

::: exercise exr:liet-sp62 {level=1}
Tính cấp của $\mathrm{Sp}_6(2)$. Dạng trên $\mathbb{F}_2^6$ có bao nhiêu mặt phẳng hoàn toàn đẳng hướng?
:::

::: exercise exr:liet-lines {level=1}
Cho $B$ là một dạng thay phiên không suy biến trên $\mathbb{F}_q^4$. Chứng minh rằng có $(q + 1)(q^2 + 1)$ mặt phẳng hoàn toàn đẳng hướng, và rằng có $q + 1$ mặt phẳng trong số đó chứa một điểm cho trước.
:::

::: exercise exr:liet-dihedral {level=1}
Chứng minh rằng $\mathrm{O}_2^+(q)$ là một nhóm nhị diện cấp $2(q - 1)$, và rằng $\mathrm{O}_2^-(q)$ là một nhóm nhị diện cấp $2(q + 1)$. $\mathrm{O}_2^+(3)$ là nhóm nào? Ở đây $\mathbb{Z}/2$ và nhóm bốn Klein cũng được coi là các nhóm nhị diện, với cấp lần lượt là 2 và 4.
:::

::: exercise exr:liet-sp2 {level=1}
1. Dùng ma trận, chứng minh rằng $\mathrm{Sp}_2(q) = \mathrm{SL}_2(q)$.
2. $\mathrm{Sp}_{2m}(q)$ có bao nhiêu phép co dịch symplectic, và $\mathrm{SL}_{2m}(q)$ có bao nhiêu phép co dịch?
:::

::: exercise exr:liet-two-squares {level=2}
Chứng minh rằng mỗi phần tử của $\mathbb{F}_q$ là tổng của hai bình phương. Với $c \ne 0$, tìm số cặp $(x, y)$ có $x^2 + y^2 = c$.
:::

::: exercise exr:liet-zeros {level=2}
Cho $Q$ là một dạng toàn phương trên $V = \mathbb{F}_q^n$, có thể suy biến.

1. Cho $R$ là tập các $r \in V^\perp$ có $Q(r) = 0$, và cho $k = \dim R$. Biểu diễn số không điểm của $Q$ qua số không điểm của một dạng không suy biến.
2. Cho $n = 2m$ và cho $Q$ không suy biến loại $\varepsilon$. Phương trình $Q(v) = c$ có bao nhiêu nghiệm với $c \ne 0$?
3. Một dạng toàn phương trên $\mathbb{F}_2^4$ có thể có bao nhiêu không điểm? Tìm mọi giá trị.
:::

::: exercise exr:liet-sp-polynomial {level=2}
Cho $M$ là ma trận của một phần tử của $\mathrm{Sp}_{2m}(q)$, và cho $\chi(X) = \det(X - M)$.

1. Không dùng @thm:liet-sp-generate, chứng minh rằng $\det M = \pm 1$. Dấu được xác định ở chỗ nào?
2. Chứng minh rằng $\chi(X) = X^{2m}\chi(X^{-1})$.
3. Cho $q$ lẻ. Chứng minh rằng nghiệm $-1$ của $\chi$ có bội chẵn, và rằng điều này cũng đúng cho nghiệm 1.
:::

::: exercise exr:liet-rank-three {level=2}
Cho $m \ge 2$. Chứng minh rằng $\mathrm{Sp}_{2m}(q)$ có hạng 3 trên các điểm của $\mathbb{F}_q^{2m}$, và tìm độ dài của ba quỹ đạo của nhóm con ổn định của một điểm.
:::

::: exercise exr:liet-hermitian-points {level=2}
Cho $B$ là một dạng Hermite không suy biến trên $V = \mathbb{F}_{q^2}^n$. Chứng minh rằng $Q(v) = B(v, v)$ là một dạng toàn phương trên $V$, khi $V$ được coi là một không gian có số chiều $2n$ trên $\mathbb{F}_q$, và tìm loại của nó. Từ đó suy ra số điểm đẳng hướng của $V$.
:::

::: exercise exr:liet-psu32 {level=2}
Cho $V = \mathbb{F}_4^3$ với một dạng Hermite không suy biến.

1. Chứng minh rằng $V$ có 9 điểm đẳng hướng và 12 điểm khác, và rằng 12 điểm này tạo thành bốn bộ ba gồm các điểm đôi một trực giao.
2. Chứng minh rằng $\mathrm{PSU}_3(2)$ có cấp 72 và giải được.
:::

::: exercise exr:liet-o4minus {level=2}
Chứng minh rằng $\mathrm{O}_4^-(2) \cong S_5$. Dùng các điểm đẳng hướng.
:::

::: exercise exr:liet-so3 {level=2}
Cho $q$ lẻ, và cho $V$ là không gian các ma trận $2 \times 2$ trên $\mathbb{F}_q$ có vết 0.

1. Chứng minh rằng định thức là một dạng toàn phương không suy biến trên $V$. Chứng minh rằng phép liên hợp bởi các ma trận của $\mathrm{GL}_2(q)$ cho một đẳng cấu từ $\mathrm{PGL}_2(q)$ tới $\mathrm{SO}_3(q)$, nhóm các phần tử của $\mathrm{O}_3(q)$ có định thức 1.
2. Chứng minh rằng $\Omega_3(q) \cong \mathrm{PSL}_2(q)$.
:::

::: exercise exr:liet-omega4 {level=3}
Cho $V$ là tập các ma trận $X = \begin{pmatrix} a & b \\ \bar b & d \end{pmatrix}$ với $a, d \in \mathbb{F}_q$ và $b \in \mathbb{F}_{q^2}$. Dùng các ánh xạ $X \mapsto gX\bar g^T$ với $g \in \mathrm{SL}_2(q^2)$ để chứng minh rằng $\Omega_4^-(q) \cong \mathrm{PSL}_2(q^2)$ với mỗi $q$ lẻ. Điều gì thay đổi khi $q$ chẵn?
:::

::: exercise exr:liet-sp-forms {level=3}
Cho $B$ là dạng thay phiên của $\mathrm{Sp}_{2m}(2)$, và cho $Q$ là một dạng toàn phương với dạng cực $B$. Với $a \in V$, đặt $Q_a(v) = Q(v) + B(a, v)$.

1. Chứng minh rằng các $Q_a$ là tất cả các dạng toàn phương với dạng cực $B$, và rằng $Q_a$ có cùng loại với $Q$ khi và chỉ khi $Q(a) = 0$. Mỗi loại có bao nhiêu dạng?
2. Chứng minh rằng $\mathrm{Sp}_{2m}(2)$ tác động 2-bắc cầu trên các dạng của mỗi loại, nếu loại ấy có nhiều hơn một dạng.
:::

::: exercise exr:liet-s8 {level=3}
Cho $S_8 = \mathrm{O}_6^+(2)$ tác động lên $E_8$ như trong @thm:liet-a8.

1. Cho một cách chia tám chữ cái thành hai tập, mỗi tập bốn chữ cái. Tìm các quỹ đạo của nhóm con ổn định của nó trên cả 35 cách chia. Những cách chia nào thẳng hàng với cách chia đã cho?
2. Chứng minh rằng có 30 không gian con hoàn toàn đẳng hướng có số chiều 3, và rằng một phép chuyển vị không giữ nguyên không gian con nào trong số đó.
3. Chứng minh rằng $A_8$ tác động 2-bắc cầu trên một tập có 15 phần tử.
:::

::: exercise exr:liet-psp43-psu42 {level=3}
1. Chứng minh rằng $\mathrm{PSp}_4(3)$ và $\mathrm{PSU}_4(2)$ có cùng cấp.
2. Chứng minh rằng $\mathrm{PSp}_4(3)$ tác động bắc cầu trên 40 điểm và trên 40 đường thẳng, trong đó mỗi đường thẳng có 4 điểm và mỗi điểm nằm trên 4 đường thẳng.
3. Một khung trực giao của $\mathbb{F}_4^4$ là một tập gồm bốn điểm không đẳng hướng và đôi một trực giao. Chứng minh rằng $\mathrm{PSU}_4(2)$ tác động bắc cầu trên 40 điểm không đẳng hướng và trên 40 khung, với cùng các con số như trong phần 2.
:::

::: exercise exr:liet-ranks {level=4 compute=true}
Với $q$ và $n$ nhỏ, cho nhóm đẳng cự của mỗi dạng không suy biến tác động lên các điểm đẳng hướng. Tính các quỹ đạo của nhóm con ổn định của một điểm. Tìm các công thức cho độ dài của chúng và chứng minh các công thức ấy. Những dạng nào cho ít hơn ba quỹ đạo?
:::

::: exercise exr:liet-lean {level=2 lean=true}
Viết trong Lean: nếu $B$ là một dạng song tuyến tính thay phiên trên một môđun trên một vành giao hoán, thì ánh xạ $v \mapsto v + cB(a, v)a$ bảo toàn $B$. Chứng minh điều đó.
:::

## Cùng trao đổi

- Các nhóm symplectic không cần điều kiện nào về định thức, còn các nhóm unita thì cần. Chứng minh tính đơn phải trả giá cho điều này ở chỗ nào?
- Trong những chứng minh nào, đặc số 2 cần một lập luận khác, và trong những chứng minh nào, nó làm cho mọi việc dễ hơn?
- @fig:liet-opening cho thấy một phép đối xứng cấp 5. Bạn có thể vẽ các điểm sao cho nhìn thấy một phép đối xứng cấp 3 không?
