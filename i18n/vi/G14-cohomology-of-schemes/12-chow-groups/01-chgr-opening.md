---
title: "Hai đường conic"
source: content/G14-cohomology-of-schemes/12-chow-groups/01-chgr-opening.md
source_hash: "ddb66c4a"
translator: agent
reviewed_by: ""
---

## Luôn là bốn điểm

Xét parabol $y = x^2$ và đường tròn $x^2 + y^2 + (b - 1)y + cx + d = 0$. Parabol có tham số $x$. Ta thay $y = x^2$ vào phương trình của đường tròn và được $x^4 + bx^2 + cx + d = 0$. Vậy các tọa độ $x$ của các điểm chung là các nghiệm của một đa thức bậc $4$. Trên $\mathbb{C}$, đa thức này có bốn nghiệm, nếu ta đếm chúng cùng với bội.

@fig:chgr-conics cho thấy ba lựa chọn. Với $x^4 - 1.8x^2 + 0.5184$, có bốn điểm khác nhau. Với $x^4 - x^2$, đường tròn tiếp xúc với parabol tại gốc tọa độ, và điểm này được đếm hai lần. Với $(x^2 - 1)^2$, mỗi điểm trong hai điểm được đếm hai lần.

::: figure fig:chgr-conics {fig=g14-chgr-conics width=0.98}
Parabol $y = x^2$ và ba đường tròn. Số ghi tại một điểm chung là bội của điểm đó. Tổng luôn bằng $4$.
:::

Trong mặt phẳng xạ ảnh, điều này đúng với hai đường conic bất kỳ $C = V_+(F)$ và $D = V_+(G)$ không có thành phần chung, trên một trường đóng đại số. Với $C$ trơn, ta thấy ngay điều đó. Một đường $C$ như vậy là một đường thẳng xạ ảnh, được nhúng bằng ba dạng bậc $2$ theo $s, t$. Vậy $G$ thu hẹp thành một dạng bậc $4$ theo $s, t$, và dạng này có bốn không điểm.

## Một đường conic với chính nó

Câu trả lời là gì khi $D = C$? Tập $C \cap C$ là một đường cong. Nhưng các đường conic $D_\varepsilon = V_+(F + \varepsilon G)$ với $\varepsilon \neq 0$ gần $C$ bao nhiêu tùy ý. Trên $C$, dạng $F$ bằng $0$, nên $D_\varepsilon$ cắt $C$ tại bốn không điểm của $G$. Chúng không phụ thuộc vào $\varepsilon$. Vậy ta có thể nói một cách tự nhiên rằng $C$ cắt $C$ tại đó. Nhưng một dạng khác $H$ thay cho $G$ cho ta bốn điểm khác.

Vậy tích của $C$ với $C$ là một tổng các điểm, xét sai khác một quan hệ tương đương đồng nhất các không điểm của $G$ với các không điểm của $H$. Trên $C$, thương $r = G/H$ là một hàm hữu tỉ. Hiệu của hai tổng là ước của $r$: các không điểm trừ đi các cực điểm của nó, tính cả bội. Vậy ta coi một tổng các điểm là không nếu nó là ước của một hàm hữu tỉ.

## Mọi số chiều

Trên một đường cong trơn, đây là tương đương tuyến tính của các ước. Ta làm như vậy trên mọi lược đồ $X$ kiểu hữu hạn trên một trường. Một chu trình có số chiều $k$ là một tổng các đa tạp con có số chiều $k$ với các hệ số nguyên. Nó được tính là không nếu nó là một tổng các ước của các hàm hữu tỉ trên các đa tạp con có số chiều $k + 1$. Thương là một nhóm $A_k(X)$.

Ba câu hỏi dẫn dắt cả chương.

1. Một hàm hữu tỉ trên một đa tạp có các điểm kỳ dị xấu phải có một cấp triệt tiêu dọc theo mỗi đa tạp con có đối chiều $1$. Cấp đó là gì, nếu vành địa phương không phải là một [[discrete-valuation-ring|vành định giá rời rạc]]?
2. Khi nào một cấu xạ $f : X \to Y$ biến các ước của các hàm thành các ước của các hàm, theo chiều này hay theo chiều kia?
3. Ta cắt $X$ trước bằng một ước $D$ rồi bằng một ước $D'$, hoặc trước bằng $D'$ rồi bằng $D$. Ta có được cùng một lớp không, kể cả khi $D$ và $D'$ có các thành phần chung, như với đường conic của ta?

## Quy ước

Trong chương này, $K$ là một trường và $k$ là một số nguyên, số chiều của một chu trình. Mọi lược đồ đều tách và có kiểu hữu hạn trên $K$, và các cấu xạ là các cấu xạ trên $K$. Một *đa tạp* là một lược đồ nguyên thuộc loại này, và một *đa tạp con* của $X$ là một lược đồ con đóng nguyên. Ta viết $K(V)$ cho trường hàm của một đa tạp $V$. Với một đa tạp con $V$ của $X$, ta viết $\mathcal{O}_{X,V}$ cho vành địa phương của $X$ tại điểm tổng quát của $V$. Các ký hiệu $f_\ast$ và $f^\ast$ có một nghĩa mới trên các chu trình. Trên các bó, chúng giữ nghĩa cũ.

::: check chk:chgr-opening

1. Ta được phương trình bậc $4$ nào cho parabol và đường tròn đơn vị $x^2 + y^2 = 1$? Có bao nhiêu điểm chung là điểm thực?
2. Cho $C$ là đường conic $xz = y^2$ với các điểm $(s^2 : st : t^2)$. Tìm bốn điểm ứng với $G = xz - x^2$ và bốn điểm ứng với $H = z^2$. Viết ra hàm hữu tỉ có ước là hiệu của hai tổng.
3. Với hai đường thẳng, cùng lập luận đó cho ta một điểm. Những tổng nào của các điểm trên một đường thẳng $L$ thể hiện việc “$L$ cắt $L$”?
:::
