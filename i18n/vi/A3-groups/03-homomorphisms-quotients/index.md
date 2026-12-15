---
title: Đồng cấu, nhóm con chuẩn tắc và nhóm thương
source: content/A3-groups/03-homomorphisms-quotients/index.md
source_hash: "06f673b1"
translator: agent
reviewed_by: ""
---

Sắp xếp các hàng và các cột của bảng của $D_4$ theo các cặp $\{e, r^2\}$, $\{r, r^3\}$, $\{s, r^2 s\}$ và $\{rs, r^3 s\}$, và tô màu mỗi ô theo cặp của nó. Bảng tách thành mười sáu khối $2 \times 2$, và mỗi khối có một màu (@fig:hom-opening). Vậy các khối nhân với nhau, và bốn cặp tạo thành một nhóm cấp 4 với bảng riêng của nó. Đây là một nhóm thương: $D_4$ chia cho tâm của nó.

::: figure fig:hom-opening {fig=a3-hom-opening width=0.95}
Bên trái: bảng của $D_4$, với các hàng và các cột được sắp xếp theo các lớp kề của tâm $Z = \{e, r^2\}$ và mỗi ô được tô màu theo lớp kề của nó. Mỗi khối $2 \times 2$ có một màu. Bên phải: bảng của bốn lớp kề $Z$, $rZ$, $sZ$ và $rsZ$ với cùng các màu, đó là bảng của nhóm bốn Klein.
:::

Không phải nhóm con nào cũng chia ra được theo cách này. Với nhóm con $\langle (1\ 2) \rangle$ của $S_3$, các khối bị trộn lẫn, và tích của hai lớp kề không phải là một lớp kề. Các nhóm con dùng được là các nhóm con chuẩn tắc, và chúng chính là hạt nhân của các đồng cấu, các ánh xạ giữa các nhóm tôn trọng phép nhân. Định lý đẳng cấu thứ nhất nói rằng một đồng cấu là một ánh xạ thương theo sau bởi một đẳng cấu. Nó đồng nhất $\mathbb{R}/\mathbb{Z}$ với đường tròn, $\mathrm{GL}_n(\mathbb{R})/\mathrm{SL}_n(\mathbb{R})$ với các số thực khác không, và $S_n/A_n$ với $\{1, -1\}$.

Chương này định nghĩa đồng cấu cùng với hạt nhân và ảnh của nó, rồi đến tự đẳng cấu, phép liên hợp và tâm. Nó định nghĩa nhóm con chuẩn tắc và nhóm thương, chứng minh ba định lý đẳng cấu và định lý tương ứng, và kết thúc với nhóm con hoán tử, nhóm con chuẩn tắc nhỏ nhất có nhóm thương abel. Hai chương trình ngắn kiểm tra tính chuẩn tắc và dựng bảng của một nhóm thương.

## Mục tiêu

Sau chương này, bạn có thể:

- xác định một ánh xạ giữa các nhóm có phải là một đồng cấu hay không, và tìm hạt nhân và ảnh của nó;
- tính nhóm tự đẳng cấu của các nhóm nhỏ, các phần tử liên hợp và tâm;
- kiểm tra tính chuẩn tắc của một nhóm con, bằng tay hoặc bằng các phần tử sinh;
- dựng nhóm thương $G/N$ và bảng của nó, và đồng nhất nó với một nhóm đã biết nhờ định lý đẳng cấu thứ nhất;
- dùng định lý đẳng cấu thứ hai và thứ ba và định lý tương ứng để tìm các nhóm thương và các nhóm con của chúng;
- tính nhóm con hoán tử và abel hóa của các nhóm nhỏ.

## Kiến thức cần có

Từ tập sách đi kèm về chứng minh, bạn cần [[equivalence-relation|quan hệ tương đương]], [[quotient-set|tập thương]] và các hàm trên chúng (Chương 6), và [[residue-class|lớp đồng dư]] (Chương 9). Từ A1 bạn cần [[kernel|hạt nhân]] và [[image|ảnh]] của ánh xạ tuyến tính (Chương 6), [[determinant|định thức]] và [[permutation-sign|dấu của một hoán vị]] (Chương 7). Từ Chương 1 và 2 bạn cần [[group|nhóm]], [[group-isomorphism|đẳng cấu]], [[subgroup|nhóm con]], [[subgroup-coset|lớp kề trái]] và định lý Lagrange.
