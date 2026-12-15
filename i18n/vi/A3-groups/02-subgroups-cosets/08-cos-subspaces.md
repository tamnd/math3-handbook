---
title: Không gian con như nhóm con
source: content/A3-groups/02-subgroups-cosets/08-cos-subspaces.md
source_hash: "e5757888"
translator: agent
reviewed_by: ""
---

## Không gian con và các lớp kề của chúng {#sec:cos-subspaces-link link=A2}

Mục này nối chương với các không gian thương của A2, và phần còn lại của sách không phụ thuộc vào nó. Cho $V$ là một không gian vectơ trên một trường $F$. Bỏ qua các vô hướng, $(V, +)$ là một nhóm abel. Một [[subspace]] $W$ của $V$ chứa $0$, và nó đóng với phép cộng và với phép lấy số đối, nên nó là một nhóm con của $(V, +)$ theo @prop:cos-subgroup-test.

Các lớp kề của $W$ với tư cách một nhóm con là các tập $v + W$, viết theo lối cộng. Đây chính là các [[coset|lớp kề]] của A2 (@def:quo-coset): các đường thẳng song song với một đường thẳng $W$ trong $\mathbb{R}^2$, hoặc các mặt phẳng song song với một mặt phẳng $W$ trong $\mathbb{R}^3$. Quy tắc của @prop:cos-cosets-partition, $gH = g'H$ khi và chỉ khi $g^{-1}g' \in H$, trở thành quy tắc $v + W = v' + W$ khi và chỉ khi $v' - v \in W$. Đây là @prop:quo-coset-equal. Vì $(V, +)$ là nhóm abel, lớp kề trái và lớp kề phải trùng nhau.

Trên một trường hữu hạn, hai cách đếm gặp nhau. Cho $F = \mathbb{Z}/p$ với một số nguyên tố $p$, cho $V = F^n$, và cho $W$ có số chiều $k$. Một cơ sở của $V$ cho mỗi vectơ $n$ tọa độ trong $F$, nên $|V| = p^n$, và tương tự $|W| = p^k$. Theo định lý Lagrange, số các lớp kề là
$$ [V : W] = \frac{p^n}{p^k} = p^{n-k} . $$
Đây là số phần tử của không gian thương $V/W$, không gian này có số chiều $n - k$ theo A2. Chẳng hạn, đường thẳng $W$ sinh bởi $(1, 1)$ trong $(\mathbb{Z}/2)^2$ là $\{(0,0), (1,1)\}$, và lớp kề còn lại của nó là $\{(1, 0), (0, 1)\}$.

Trên $\mathbb{Z}/p$, mọi nhóm con $H$ của $(V, +)$ đều là một không gian con. Một vô hướng $c$ thuộc $\mathbb{Z}/p$ là một tổng $1 + 1 + \dots + 1$ gồm $c$ số một, với $c$ thuộc $\{0, 1, \dots, p - 1\}$. Vậy $cv = v + v + \dots + v$ nằm trong $H$ với mỗi $v$ thuộc $H$. Trên $\mathbb{R}$ điều này sai. Các điểm nguyên $\mathbb{Z}^2$ tạo thành một nhóm con của $(\mathbb{R}^2, +)$, nhưng không phải là một không gian con, vì $\tfrac12 (1, 0)$ không thuộc $\mathbb{Z}^2$. Đồ thị Cayley của @fig:cos-cayley-z2 là hình vẽ của nhóm con này.

::: check chk:cos-subspaces
1. Hãy liệt kê các nhóm con của $(\mathbb{Z}/2)^2$ và cho biết nhóm con nào là không gian con.
2. Một mặt phẳng $W$ trong $(\mathbb{Z}/3)^3$ có bao nhiêu phần tử, và có bao nhiêu lớp kề?
3. $\mathbb{Q}$ có phải là một nhóm con của $(\mathbb{R}, +)$ không? Nó có phải là một không gian con của $\mathbb{R}$ trên $\mathbb{R}$ không?
:::
