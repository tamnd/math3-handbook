---
title: "Số nguyên đại số và định lý $p^a q^b$ của Burnside"
source: content/A8-representations-of-finite-groups/07-burnside-paqb/index.md
source_hash: "b0bc3267"
translator: agent
reviewed_by: ""
---

Nhóm $A_5$ là nhóm đơn và không abel, và cấp của nó là $60 = 2^2 \cdot 3 \cdot 5$. Dưới $1000$, các nhóm đơn không abel khác có các cấp $168 = 2^3 \cdot 3 \cdot 7$, $360$, $504$ và $660$. Mỗi cấp này có ít nhất ba ước nguyên tố phân biệt (@fig:bpq-opening). Đây có phải là một sự tình cờ không? Năm 1904, Burnside chứng minh rằng không phải: một nhóm có cấp với nhiều nhất hai ước nguyên tố thì giải được. Chứng minh của ông dùng các đặc trưng, cùng với một ý tưởng mới. Các giá trị của đặc trưng là số nguyên đại số, và một số nguyên đại số hữu tỉ thì là một số nguyên.

::: figure fig:bpq-opening {fig=a8-bpq-opening width=0.95}
Các số từ $1$ đến $200$ xếp thành tám hàng, mỗi hàng $25$ số. Màu của một ô cho biết số ước nguyên tố phân biệt: một, hai, hoặc từ ba trở lên. Ô của $1$ để trống. Các cấp $60$ và $168$ của các nhóm đơn $A_5$ và $\mathrm{GL}_3(\mathbb{F}_2)$ được đánh dấu. Chúng nằm trong số $31$ số có từ ba ước nguyên tố trở lên.
:::

Chương này định nghĩa số nguyên đại số, tức là nghiệm của các đa thức monic với hệ số nguyên. Chúng tạo thành một vành, và vành này giao với $\mathbb{Q}$ đúng bằng $\mathbb{Z}$. Các giá trị của đặc trưng là số nguyên đại số, và các giá trị của các đặc trưng trung tâm của Chương 3 cũng vậy. Từ đó có hai hệ quả. Bậc của một đặc trưng bất khả quy chia hết cấp của nhóm, và một bổ đề của Burnside kiểm soát các giá trị trên một lớp có cỡ nguyên tố cùng nhau với bậc. Bổ đề này cho định lý $p^a q^b$ của Burnside, mà A3 đã phát biểu không kèm chứng minh. Một định lý thứ hai, của Frobenius, tìm ra một nhóm con chuẩn tắc trong một nhóm tác động với ít điểm bất động. Một gói Go tính các đặc trưng trung tâm của một bảng và kiểm tra rằng chúng là số nguyên đại số.

## Mục tiêu

Sau chương này, bạn có thể:

- xác định xem một số có phải là số nguyên đại số hay không, bằng một đa thức monic hoặc bằng một môđun hữu hạn sinh;
- chứng minh rằng bậc của một đặc trưng bất khả quy chia hết cấp của nhóm;
- tính các đặc trưng trung tâm của một bảng, và tìm các ô mà ở đó giá trị phải bằng $0$ hoặc có giá trị tuyệt đối lớn nhất;
- chứng minh định lý $p^a q^b$ của Burnside từ bổ đề lớp;
- nhận ra một nhóm Frobenius, và tìm hạt nhân Frobenius của nó bằng các đặc trưng.

## Kiến thức cần có

Từ Chương 3, bạn cần các hệ thức trực giao (@thm:chor-orthogonality), các tổng lớp và các đặc trưng trung tâm (@prop:chor-class-sums, @def:chor-central-character), và các đặc trưng ảo (@prop:chor-virtual-irreducible). Từ Chương 4, bạn cần trực giao theo cột (@thm:ctab-column-orthogonality), các hạt nhân (@prop:ctab-kernel) và bảng của $A_5$ (@thm:ctab-a5). Từ Chương 5, bạn cần các đặc trưng cảm sinh (@thm:indr-induced-character). Từ A3, bạn cần [[p-group|các p-nhóm]] và [[conjugacy-class|các lớp liên hợp]] (Chương 4), [[sylow-subgroup|các nhóm con Sylow]] (Chương 5) và [[solvable-group|các nhóm giải được]] (Chương 10). Từ A4, bạn cần bổ đề Gauss (Chương 5) và các môđun con của $\mathbb{Z}^n$ (Chương 9).
