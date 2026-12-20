---
title: Mở rộng Kan
source: content/F6-category-theory/11-kan-extensions/index.md
source_hash: "a46cb7d7"
translator: agent
reviewed_by: ""
---

Cho $H$ là một nhóm con của một nhóm $G$. Mỗi $G$-tập là một $H$-tập khi ta quên các phần tử nằm ngoài $H$. Theo chiều ngược lại, một $H$-tập $X$ cho hai $G$-tập: $G$-tập cảm sinh $G \times_H X$ và $G$-tập đối cảm sinh $\operatorname{Hom}_H(G, X)$. Chúng là liên hợp trái và liên hợp phải của phép thu hẹp về $H$. Trong ngôn ngữ hàm tử, một $G$-tập là một hàm tử $\mathsf{B}G \to \mathsf{Set}$, và phép thu hẹp là phép hợp thành với phép bao hàm $\mathsf{B}H \to \mathsf{B}G$.

@fig:kan-induced cho thấy $G$-tập cảm sinh với một nhóm con cấp $2$ trong $S_3$.

::: figure fig:kan-induced {fig=f6-kan-induced width=0.95}
$S_3$-tập cảm sinh $G \times_H X$ với $H = \{e, s\}$, trong đó $s = (1\,2)$, và $X = \{0, 1\}$ với $s$ tác động như phép đổi chỗ. Bên trái: $12$ cặp $(g, x)$, với một cột cho mỗi $g \in S_3$, và các cột của mỗi lớp kề trái $g H$ đặt cạnh nhau. Một đoạn thẳng nối hai cặp $(g s, x)$ và $(g, s \cdot x)$ của cùng một lớp. Bên phải: $6$ lớp $[g, x]$ trong $3$ khối, mỗi khối ứng với một lớp kề $g H$, và tác động của $t = (1\,2\,3)$, tác động này chuyển mỗi khối sang khối tiếp theo. Chương trình tìm thấy $6$ lớp, mỗi lớp gồm $2$ cặp, nên $|G \times_H X| = [G : H] \, |X| = 3 \cdot 2$. Với tác động tầm thường của $H$ trên $X$, nó tìm thấy $6$ lớp trong $2$ quỹ đạo.
:::

Mở rộng Kan tổng quát hóa cách dựng này. Cho $K \colon \mathcal{C} \to \mathcal{D}$ và $F \colon \mathcal{C} \to \mathcal{E}$ là các hàm tử. Mở rộng Kan trái $\operatorname{Lan}_K F$ là một hàm tử $\mathcal{D} \to \mathcal{E}$ cùng với một phép biến đổi $F \Rightarrow (\operatorname{Lan}_K F) \circ K$, phổ dụng trong mọi cặp như vậy, và mở rộng Kan phải $\operatorname{Ran}_K F$ là khái niệm đối ngẫu. Đối giới hạn, giới hạn, hàm tử liên hợp và bổ đề Yoneda đều là các trường hợp riêng, nên Mac Lane đã viết rằng mọi khái niệm đều là mở rộng Kan.

Chương này tính các mở rộng Kan bằng một công thức theo điểm trên các phạm trù dấu phẩy. Nó viết mỗi tiền bó thành một đối giới hạn của các tiền bó biểu diễn được, và nó mở rộng các hàm tử dọc theo phép nhúng Yoneda, điều này cho ta thần kinh và hiện thực hình học. Đối mút cho công thức thêm một dạng nữa.

Một gói Go `kan` tính các phạm trù dấu phẩy, các mở rộng Kan của các hàm tử vào các tập hữu hạn và các $G$-tập cảm sinh, và kiểm tra các tính chất phổ dụng.

## Mục tiêu

Sau chương này, bạn có thể:

- dựng các $G$-tập cảm sinh và đối cảm sinh của một $H$-tập, và đếm số phần tử của chúng;
- định nghĩa mở rộng Kan trái và phải, và chỉ ra rằng chúng liên hợp với phép thu hẹp dọc theo một hàm tử;
- tính một mở rộng Kan bằng công thức theo điểm trên một phạm trù dấu phẩy;
- chỉ ra rằng hàm tử liên hợp, đối giới hạn, giới hạn và hàm tử biểu diễn được là các mở rộng Kan;
- viết một tiền bó thành một đối giới hạn của các tiền bó biểu diễn được, và mở rộng một hàm tử dọc theo phép nhúng Yoneda;
- định nghĩa mút và đối mút, và viết các phép biến đổi tự nhiên thành một mút;
- tính các mở rộng Kan của các hàm tử giữa các phạm trù hữu hạn bằng một chương trình.

## Kiến thức cần có

Chương này dùng [[group-action|các tác động nhóm]] và [[coset|các lớp kề]] từ A3 (@def:act-action, @def:cos-left-coset, @def:cos-index), và tác động như hàm tử (@prop:fnt-actions). Nó dùng [[functor-category|các phạm trù hàm tử]] và phép ghép râu (@def:fnt-functor-category, @def:fnt-horizontal), cùng [[categorical-colimit|các đối giới hạn]] và giới hạn (@def:lim-limit, @prop:lim-set, @thm:lim-pointwise). Nó dùng [[adjunction|các phép liên hợp]] với mũi tên phổ dụng (@def:adj-adjunction, @thm:adj-universal-arrows). Nó cũng dùng [[comma-category|các phạm trù dấu phẩy]] (@def:aft-comma), [[yoneda-lemma|bổ đề Yoneda]] (@thm:yon-lemma) và [[category-of-elements|phạm trù các phần tử]] (@def:yon-elements).
