---
title: Tiền bó và bó trên một không gian tôpô
source: content/F6-category-theory/12-sheaves/index.md
source_hash: "51acd206"
translator: agent
reviewed_by: ""
---

Một hàm liên tục trên một tập mở của $\mathbb{R}$ thu hẹp được về mỗi tập mở nhỏ hơn, và hai hàm liên tục trùng nhau ở nơi các miền xác định của chúng giao nhau thì dán được thành một hàm liên tục trên hợp. Một hàm bị chặn cũng thu hẹp được, nhưng các mảnh bị chặn có thể dán thành một hàm không bị chặn.

@fig:shv-opening cho thấy cả hai hiện tượng.

::: figure fig:shv-opening {fig=f6-shv-opening width=0.95}
Các hàm trùng nhau trên các phần giao thì dán được, còn một chặn đúng trên từng mảnh của một phủ không nhất thiết đúng trên hợp. Bên trái: hàm $f(x) = x^2$ trên $(-2, 1)$, và hàm $g$ trên $(-1, 2)$ với $g(x) = x^2$ khi $x < 1$ và $g(x) = 2x - 1$ khi $x \ge 1$. Chúng trùng nhau trên phần giao $(-1, 1)$, nên dán được thành một hàm liên tục trên $(-2, 2)$. Bên phải: các thu hẹp của hàm $x$ về các khoảng $(n - 1, n + 1)$ với $n \in \mathbb{Z}$, được vẽ với $|n| \le 2$. Mỗi thu hẹp bị chặn bởi $|n| + 1$, và hai thu hẹp bất kỳ trùng nhau ở nơi cả hai cùng xác định, nhưng hàm $x$ mà chúng dán thành không bị chặn trên $\mathbb{R}$.
:::

Một tiền bó trên một không gian $X$ gán một tập cho mỗi tập mở của $X$, cùng với các ánh xạ thu hẹp giữa các tập này. Một bó là một tiền bó trong đó các dữ liệu trùng nhau trên các phần giao dán được theo đúng một cách. Tính liên tục và tính khả vi là các điều kiện địa phương, nên các hàm liên tục và các hàm khả vi tạo thành bó. Tính bị chặn là một điều kiện toàn cục, nên các hàm bị chặn không tạo thành bó.

Chương này nghiên cứu bó bằng các công cụ của các chương trước. Một tiền bó là một hàm tử trên phạm trù các tập mở, điều kiện bó là một bộ cân bằng, một thớ là một đối giới hạn lọc, và bó của một tiền bó là một phép phản xạ. Mỗi bó là bó các lát cắt của một không gian trên $X$, tức không gian étalé của nó. Các bó nhóm abel tạo thành một phạm trù abel, trong đó đối hạt nhân không nhất thiết tính được theo từng tập mở. Một ánh xạ liên tục chuyển bó theo cả hai chiều, bằng một cặp hàm tử liên hợp.

Một gói Go `sheaf` lưu các tiền bó trên các không gian hữu hạn, kiểm tra điều kiện bó trên mọi phủ, và tính các thớ và các bó hóa.

## Mục tiêu

Sau chương này, bạn có thể:

- mô tả một tiền bó trên một không gian như một hàm tử trên phạm trù các tập mở của không gian đó, và chỉ ra các lát cắt và các ánh xạ thu hẹp của nó;
- kiểm tra điều kiện bó cho một phủ, và viết nó thành một bộ cân bằng;
- xác định các tiền bó hàm, tiền bó hằng và tiền bó lát cắt có là bó hay không;
- mô tả các bó trên một không gian rời rạc, trên không gian Sierpiński và trên một không gian hữu hạn;
- tính các thớ và các mầm, và kiểm tra các đẳng cấu bó trên các thớ;
- dựng không gian étalé của một tiền bó, và chuyển qua lại giữa các bó và các phép đồng phôi địa phương;
- tính bó hóa của một tiền bó, bó hằng và các bó chọc trời;
- giải thích vì sao đối hạt nhân của một cấu xạ bó cần bó hóa;
- định nghĩa ảnh trực tiếp và ảnh ngược dọc theo một ánh xạ liên tục, và dùng phép liên hợp giữa chúng;
- kiểm tra điều kiện bó và tính bó hóa trên các không gian hữu hạn bằng một chương trình.

## Kiến thức cần có

Chương này dùng [[topological-space|các không gian tôpô]], [[top-open-set|các tập mở]] và [[top-neighbourhood|các lân cận]] từ G1 (@def:tsp-topology, @def:tsp-neighbourhood), cùng với các tôpô trên tập hữu hạn (@alg:tsp-count). Nó dùng [[continuous-map|các ánh xạ liên tục]] (@def:tmap-continuous, @def:mcont-continuous). Nó dùng [[presheaf|các tiền bó]] trên một phạm trù (@def:yon-presheaf), [[equalizer|các bộ cân bằng]] (@def:lim-equalizer, @prop:lim-set) và [[filtered-colimit|các đối giới hạn lọc]] (@def:lim-filtered, @prop:lim-filtered-set). Nó dùng [[adjunction|các phép liên hợp]] và [[reflective-subcategory|các phạm trù con phản xạ]] (@def:adj-adjunction, @def:adj-reflective), [[abelian-category|các phạm trù abel]] (@def:abc-abelian), và các mở rộng Kan phải (@def:kan-right).
