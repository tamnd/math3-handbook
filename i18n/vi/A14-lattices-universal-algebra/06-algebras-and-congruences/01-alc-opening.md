---
title: "Cùng một định lý ba lần"
source: content/A14-lattices-universal-algebra/06-algebras-and-congruences/01-alc-opening.md
source_hash: "38a7c6cd"
translator: agent
reviewed_by: ""
---

Một đồng cấu nhóm $h \colon G \to H$ cho một đẳng cấu $G/\ker h \cong h(G)$ (@thm:hom-first-isomorphism). Một đồng cấu vành cho cùng kết quả đó, với một iđêan ở chỗ của một nhóm con chuẩn tắc (@thm:rquo-first-isomorphism). Một đồng cấu môđun cho kết quả đó với một môđun con (@thm:modh-isomorphism-theorems). Mỗi chứng minh biến lớp của $a$ thành $h(a)$ và kiểm tra ba sự kiện. Ánh xạ được định nghĩa tốt, nó tương thích với các phép toán, và nó là đơn ánh.

Các chứng minh chỉ dùng hạt nhân qua một quan hệ trên miền xác định:
$$ a \sim a' \iff h(a) = h(a') . $$ {#eq:alc-kernel-relation}
Với các nhóm, $h(a) = h(a')$ khi và chỉ khi $a^{-1} a' \in \ker h$. Vậy các lớp của $\sim$ là các lớp kề của $\ker h$, và nhóm con chuẩn tắc là lớp của $1$. Với các vành và các môđun, $h(a) = h(a')$ khi và chỉ khi $a' - a \in \ker h$, và iđêan hoặc môđun con là lớp của $0$. Trong mỗi trường hợp, $\sim$ là một [[equivalence-relation|quan hệ tương đương]] tương thích với các phép toán: nếu $a \sim a'$ và $b \sim b'$, thì $ab \sim a'b'$.

Vậy quan hệ là đối tượng cơ bản, và nhóm con chuẩn tắc là một trong các lớp của nó. Với các nhóm và các vành, một lớp xác định toàn bộ quan hệ. Với các dàn, điều này có thể không đúng. Cho $\mathbf{4}$ là xích $0 < 1 < 2 < 3$, xem như một dàn. Một ánh xạ giữa hai xích bảo toàn thứ tự thì bảo toàn phần tử lớn nhất và phần tử nhỏ nhất của mỗi cặp, nên nó là một đồng cấu dàn. Biến hai phần tử kề nhau của $\mathbf{4}$ thành một điểm của xích $0 < 1 < 2$, và bảo toàn thứ tự. Quan hệ của ba ánh xạ này có các lớp $\{0\}, \{1, 2\}, \{3\}$, hoặc $\{0\}, \{1\}, \{2, 3\}$, hoặc $\{0, 1\}, \{2\}, \{3\}$. Ánh xạ đồng nhất cho quan hệ bằng nhau. Lớp $\{0\}$ của $0$ là như nhau với quan hệ bằng nhau và quan hệ thứ nhất. Lớp $\{1\}$ là như nhau với quan hệ bằng nhau và quan hệ thứ hai, còn $\{2\}$ và $\{3\}$ là như nhau với quan hệ bằng nhau và quan hệ thứ ba. Vậy trong $\mathbf{4}$, không có lớp nào một mình xác định quan hệ.

Vì vậy chương này làm việc với chính các quan hệ, tức là các tương đẳng, cho các đại số thuộc mọi loại.

::: check chk:alc-opening

1. Những cặp số nguyên $(a, b)$ nào thỏa mãn @eq:alc-kernel-relation với đồng cấu vành $\mathbb{Z} \to \mathbb{Z}/6$? Lớp nào là iđêan $6\mathbb{Z}$?
2. Cho $\mathbf{3}$ là xích $0 < 1 < 2$ và $\mathbf{2}$ là xích $0 < 1$. Cho $g \colon \mathbf{3} \to \mathbf{2}$ được xác định bởi $g(0) = g(1) = 0$ và $g(2) = 1$. Hãy tìm các lớp của quan hệ của $g$. Lớp nào trong số đó là iđêan của dàn $\mathbf{3}$ (@def:ltc-ideal)?
:::
