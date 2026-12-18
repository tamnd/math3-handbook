---
title: Hàm tử và phép biến đổi tự nhiên
source: content/F6-category-theory/02-functors/index.md
source_hash: "c46f0c3f"
translator: agent
reviewed_by: ""
---

Một phạm trù có các mũi tên giữa các vật của nó. Chương này đặt các mũi tên giữa các phạm trù, rồi đặt các mũi tên giữa chính những mũi tên đó. @fig:fnt-functor cho thấy loại thứ nhất trên một trường hợp nhỏ. Phạm trù $\mathsf{3}$ của thứ tự $0 < 1 < 2$ được biến thành phạm trù $\mathsf{2}$ của thứ tự $0 < 1$: mỗi vật đi đến một vật, mỗi mũi tên đi đến một mũi tên, và các cấu xạ đồng nhất cùng các hợp thành được giữ nguyên.

::: figure fig:fnt-functor {fig=f6-fnt-functor width=0.8}
Một hàm tử từ $\mathsf{3}$ đến $\mathsf{2}$. Các vật $0, 1, 2$ đi đến $0, 1, 1$. Mỗi mũi tên $x \to y$ đi đến mũi tên từ ảnh của $x$ đến ảnh của $y$, nên mũi tên $1 \to 2$ đi đến cấu xạ đồng nhất của $1$, được vẽ thành một vòng. Chương trình kiểm tra rằng các cấu xạ đồng nhất đi đến các cấu xạ đồng nhất và các hợp thành đi đến các hợp thành.
:::

Một ánh xạ như vậy là một hàm tử. Hàm tử đã có mặt khắp nơi trong các cuốn sách trước, chỉ là chưa có tên. Một nhóm có một tập nền, và một đồng cấu có một ánh xạ nền: đó là một hàm tử từ $\mathsf{Grp}$ đến $\mathsf{Set}$. Một tập $S$ cho nhóm tự do $F(S)$, và một ánh xạ giữa các tập cho một đồng cấu giữa các nhóm tự do: đó là một hàm tử theo chiều ngược lại. Một không gian vectơ $V$ cho không gian đối ngẫu $V^{*}$ của nó, và một ánh xạ tuyến tính $T$ cho ánh xạ đối ngẫu $T'$ của nó, ánh xạ này đi theo chiều ngược lại. Một không gian cho tập các thành phần liên thông đường của nó, và một nhóm cho thương abel lớn nhất của nó. Mỗi cách dựng này là một quy tắc trên các vật, cũng tác động lên các ánh xạ, và giữ nguyên các cấu xạ đồng nhất cùng các hợp thành.

Loại mũi tên thứ hai trả lời một câu hỏi cũ của A2. Ở đó, ánh xạ từ một không gian $V$ vào không gian song đối ngẫu $V^{**}$ của nó được định nghĩa mà không cần cơ sở, trong khi mọi đẳng cấu từ $V$ đến $V^{*}$ đều cần một cơ sở. Chữ “tự nhiên” dùng cho ánh xạ thứ nhất có định nghĩa của nó ở đây: một phép biến đổi tự nhiên là một họ ánh xạ, mỗi vật một ánh xạ, giao hoán với mọi cấu xạ. Ánh xạ vào song đối ngẫu là tự nhiên, còn trên $\mathbb{Q}$ không có đẳng cấu nào từ $V$ đến $V^{*}$ là tự nhiên. Định thức, ánh xạ thương $G \to G/G'$ và ánh xạ $x \mapsto \{x\}$ vào tập lũy thừa cũng là tự nhiên.

Các hàm tử từ một phạm trù $\mathcal{C}$ đến một phạm trù $\mathcal{D}$, cùng các phép biến đổi tự nhiên giữa chúng, tạo thành một phạm trù mới, gọi là phạm trù hàm tử. Một tác động nhóm là một hàm tử đi ra từ phạm trù một vật của nhóm đó, và một ánh xạ đẳng biến là một phép biến đổi tự nhiên, nên các tác động của một nhóm tạo thành một phạm trù hàm tử. Chương kết thúc với phạm trù $\mathsf{Cat}$ của các phạm trù nhỏ và với các hàm tử hai biến, chẳng hạn $\operatorname{Hom}$.

Một gói Go tên `functors` bổ sung hàm tử vào gói `fincat` của Chương 1. Gói này kiểm tra các luật của một hàm tử, xác định một hàm tử có trung thành hay có đầy hay không, và liệt kê các phép biến đổi tự nhiên giữa hai hàm tử.

## Mục tiêu

Sau chương này, bạn có thể:

- kiểm tra rằng một quy tắc trên các vật và các cấu xạ là một hàm tử, và nêu ra các hàm tử quên, hàm tử tự do, hàm tử tập lũy thừa, hàm tử abel hóa và hàm tử thành phần liên thông đường;
- nhận ra một hàm tử phản biến, chẳng hạn không gian đối ngẫu, nghịch ảnh và $\operatorname{Hom}(-, X)$, như một hàm tử đi ra từ phạm trù đối;
- xác định một hàm tử có trung thành, đầy hay đầy đủ và trung thành hay không, và dùng một hàm tử trung thành đến $\mathsf{Set}$ để gọi một phạm trù là cụ thể;
- đọc một tác động nhóm, một biểu diễn và một biểu đồ các tập như một hàm tử;
- chứng minh rằng một họ ánh xạ là một phép biến đổi tự nhiên, và chỉ ra rằng ánh xạ vào song đối ngẫu là tự nhiên, còn trên $\mathbb{Q}$ không có đẳng cấu $V \to V^{*}$ nào là tự nhiên;
- hợp thành các phép biến đổi tự nhiên theo chiều dọc và theo chiều ngang, và dùng luật hoán đổi;
- làm việc trong phạm trù hàm tử $[\mathcal{C}, \mathcal{D}]$ và trong $\mathsf{Cat}$, và xử lý các hàm tử hai biến.

## Kiến thức cần có

Từ Chương 1, bạn cần [[category|phạm trù]], [[morphism|cấu xạ]], [[identity-morphism|cấu xạ đồng nhất]], [[commutative-diagram|biểu đồ giao hoán]], [[category-isomorphism|đẳng cấu trong một phạm trù]], phạm trù $\mathsf{B}M$ của một [[monoid|vị nhóm]], phạm trù của một [[preorder|tiền thứ tự]], [[matrix-category|phạm trù ma trận]], [[opposite-category|phạm trù đối]] và [[product-category|phạm trù tích]]. Từ A2, bạn cần [[dual-space|không gian đối ngẫu]], [[dual-map|ánh xạ đối ngẫu]] và [[double-dual|không gian song đối ngẫu]] (A2, Chương 3). Từ A4, bạn cần các [[ring-unit|phần tử khả nghịch]] của một vành (A4, Chương 1). Từ A3, bạn cần [[general-linear-group|nhóm tuyến tính tổng quát]] (A3, Chương 1), [[center-of-group|tâm]] của một nhóm và [[abelianization|abel hóa]] (A3, Chương 3), và [[group-action|tác động nhóm]] (A3, Chương 4). Từ A1, bạn cần [[determinant|định thức]] (A1, Chương 7). Từ G1, bạn cần [[path-component|thành phần liên thông đường]] (G1, Chương 4). Từ F1, bạn cần [[power-set|tập lũy thừa]] và [[preimage|nghịch ảnh]].
