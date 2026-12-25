---
title: "Nhóm thứ nhất và các phần bù"
source: content/A10-homological-algebra/06-group-cohomology/04-grco-h1.md
source_hash: "1cdfe285"
translator: agent
reviewed_by: ""
---

## Các phần bù trong một tích nửa trực tiếp

Cho $A$ là một $G$-môđun. Tích nửa trực tiếp $E = A \rtimes G$ là tập $A \times G$ với
$$ (a, g)(b, h) = (a + gb, \, gh) . $$ {#eq:grco-semidirect}
Nó chứa $A$ như nhóm con chuẩn tắc gồm các $(a, 1)$, và các phần tử $(0, g)$ tạo thành một phần bù của $A$. Có bao nhiêu phần bù khác?

::: theorem thm:grco-complements (Phần bù và nhóm đối đồng điều thứ nhất) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $E = A \rtimes G$. Ánh xạ
$$ f \mapsto H_f = \{ (f(g), g) : g \in G \} $$
là một song ánh từ các đồng cấu chéo $G \to A$ đến các phần bù của $A$ trong $E$. Hai phần bù $H_f$ và $H_{f'}$ liên hợp trong $E$ đúng khi $f$ và $f'$ có cùng lớp. Vậy $H^1(G, A)$ tương ứng song ánh với tập các lớp liên hợp của các phần bù.
:::

::: proof
Một phần bù $H$ chỉ giao $A$ tại phần tử đơn vị, và $AH = E$. Vậy phép chiếu $E \to G$ là một song ánh từ $H$ đến $G$, và $H$ có đúng một phần tử $(f(g), g)$ cho mỗi $g$. Theo @eq:grco-semidirect, tập các phần tử này đóng với phép nhân đúng khi $f(gh) = f(g) + gf(h)$. Một tập $H_f$ với $f$ chéo là một nhóm con: nó là ảnh của đồng cấu $g \mapsto (f(g), g)$.

Với $a \in A$ ta tính
$$ (a, 1)(f(g), g)(-a, 1) = (f(g) - (ga - a), \, g) . $$ {#eq:grco-conjugate}
Vậy phép liên hợp bởi $(a, 1)$ thay đổi $f$ một lượng bằng đồng cấu chéo chính của $a$, sai khác dấu. Mỗi phần tử của $E$ là $(a, 1)x$ với $a \in A$ và $x \in H_f$, và $x$ không làm $H_f$ thay đổi. Vậy các liên hợp của $H_f$ trong $E$ là các $H_{f'}$ với $f' - f$ là chính.
:::

::: example ex:grco-complements (Các phép phản xạ)
Cho $D_n = \mathbb{Z}/n \rtimes C_2$ là nhóm nhị diện cấp $2n$ với $n \geq 3$, trong đó $s$ tác động bởi $-1$. Một phần bù của nhóm các phép quay là $\{1, t\}$ với một phép phản xạ $t$, nên có $n$ phần bù. Theo @thm:grco-cyclic, $N = 1 + s = 0$ trên $\mathbb{Z}/n$, và $H^1(C_2, \mathbb{Z}/n) = (\mathbb{Z}/n)/2(\mathbb{Z}/n)$.

Với $n$ lẻ nhóm này bằng $0$. Vậy mọi phép phản xạ đều liên hợp với nhau, và mỗi trục đi qua một đỉnh của đa giác. Với $n$ chẵn nó có hai phần tử. Có hai lớp phép phản xạ: các trục qua hai đỉnh, và các trục qua trung điểm của hai cạnh. @fig:grco-complements cho thấy $D_3$.
:::

::: figure fig:grco-complements {fig=a10-grco-complements width=0.95}
Hai phần bù của nhóm các phép quay trong $D_3$. Trái: phép phản xạ qua trục thẳng đứng, với đồng cấu chéo $f(s) = 0$. Phải: phép phản xạ qua một trục khác, với $f(s) = 2$. Phép quay $r$ một góc $120$ độ đưa trục thứ nhất đến trục thứ hai, và phép liên hợp bởi nó đưa phần bù này đến phần bù kia.
:::

## Hai cách đọc khác

*Tự đẳng cấu.* Cho $E$ là một nhóm bất kỳ có $A$ là một nhóm con chuẩn tắc abel và $E/A = G$. Cho $\pi\colon E \to G$ là phép chiếu. Nếu $f$ là một đồng cấu chéo, thì $x \mapsto f(\pi(x))x$ là một tự đẳng cấu của $E$, và nó là ánh xạ đồng nhất trên $A$ và trên $G$. Mỗi tự đẳng cấu của $E$ có hai tính chất này đều có dạng đó, và các $f$ chính cho các phép liên hợp bởi các phần tử của $A$. Vậy $H^1(G, A)$ là nhóm các tự đẳng cấu này modulo các phép liên hợp bởi $A$ (@exr:grco-automorphisms).

*Điểm bất động.* Một đồng cấu chéo $f$ xác định một tác động của $G$ lên tập $A$ bằng các ánh xạ affine
$$ g \ast x = gx + f(g) , $$ {#eq:grco-affine}
vì $g \ast (h \ast x) = ghx + gf(h) + f(g) = gh \ast x$. Một điểm $x$ bất động đúng khi $f(g) = x - gx$ với mọi $g$, tức là khi $f$ là đồng cấu chéo chính của $-x$. Vậy lớp của $f$ trong $H^1(G, A)$ bằng $0$ đúng khi tác động affine có một điểm bất động.

Bây giờ giả sử $G$ hữu hạn và $A$ là một không gian vectơ trên $\mathbb{Q}$. Khối tâm
$$ x = \frac{1}{\lvert G \rvert} \sum_{h \in G} h \ast 0 = \frac{1}{\lvert G \rvert} \sum_{h \in G} f(h) $$
của quỹ đạo của $0$ là bất động, vì các ánh xạ affine bảo toàn khối tâm. Vậy $H^1(G, A) = 0$. Giá trị trung bình trên nhóm này sẽ dùng được ở mọi bậc dương, và nó chỉ cần $\lvert G \rvert$ khả nghịch trên $A$ (@lem:grco-average).

::: check chk:grco-h1
1. $A$ có bao nhiêu phần bù trong $A \times G$, khi tác động của $G$ lên $A$ là tầm thường? Khi nào hai phần bù trong số đó liên hợp?
2. Nhóm $C_2$ đổi chỗ hai tọa độ của $A = (\mathbb{Z}/3)^2$. $A$ có bao nhiêu phần bù trong $A \rtimes C_2$, và có bao nhiêu lớp?
3. Nhóm $\mathbb{Z}$ tác động lên $\mathbb{R}$ bởi $n \ast x = x + n$. Đây là lớp nào trong $H^1(\mathbb{Z}, \mathbb{R})$, và vì sao nó khác $0$?
:::
