---
title: "Định lý chuẩn bị Weierstrass và các vành địa phương"
source: content/N15-several-complex-variables/07-weierstrass-preparation/index.md
source_hash: "145d7f92"
translator: agent
reviewed_by: ""
---

Ở gần một không điểm, một hàm chỉnh hình một biến là một lũy thừa $z^k$ nhân với một hàm không có không điểm. Vậy ở gần điểm này, các không điểm của mọi hàm trông giống nhau. Các hàm hai biến có nhiều điều hơn để xem. Các không điểm của $e^w - 1 - w + z$ tạo thành một đường cong, các không điểm của $zw$ tạo thành hai đường thẳng cắt nhau, còn các không điểm của $w^2 - z^3$ tạo thành một đường cong có một điểm lùi.

@fig:wprp-zeros xét hàm đầu tiên trong các hàm này. Với mỗi $z$ cố định, đó là một hàm của $w$. Với $z = 0$, hàm này có một không điểm kép tại $w = 0$. Khi $z$ rời xa $0$, không điểm kép tách thành hai không điểm, và cả hai vẫn ở trong đĩa $|w| < 1$.

::: figure fig:wprp-zeros {fig=n15-wprp-zeros width=1.0}
Bên trái: 24 điểm $z$ trên đường tròn $|z| = 0.25$. Bên phải: các không điểm của $e^w - 1 - w + z$ trong đĩa $|w| < 1$. Mỗi $z$ cho hai không điểm. Hai chấm lớn ứng với $z = 0.25$, và hai vòng tròn nhỏ ứng với $z = -0.25$.
:::

Một đa thức bậc 2 theo $w$ cũng có hai không điểm. Có hay không một đa thức như vậy có cùng các không điểm với mỗi $z$ nhỏ, và có các hệ số chỉnh hình theo $z$? Định lý Weierstrass trả lời là “có”, với mỗi số biến và mỗi hàm chỉnh hình. Chương này chứng minh định lý đó và rút ra các hệ quả.

Hệ quả thứ nhất là một phép chia có dư, kèm theo một cận cho thương và phần dư. Hệ quả thứ hai thuộc về đại số. Các chuỗi lũy thừa hội tụ tại một điểm tạo thành một vành, và vành này có nhiều tính chất của một vành đa thức: các iđêan có hữu hạn phần tử sinh, và sự phân tích thành nhân tử là duy nhất. Hệ quả thứ ba nói về giới hạn. Nếu các hàm của một dãy là nghiệm của một bài toán tuyến tính ở gần một điểm và hội tụ đều, thì giới hạn cũng là nghiệm của bài toán đó. Các chương sau về tập giải tích và về bó dựa trên ba hệ quả này.

## Mục tiêu

Sau chương này bạn có thể:

- chọn tọa độ mà trong đó một hàm cho trước có hữu hạn không điểm theo một phương;
- thay một hàm chỉnh hình ở gần một không điểm bằng một đa thức theo một biến, và tính các hệ số của đa thức này;
- chia cho một đa thức như vậy, và nói kết quả đúng trên đa đĩa nào và với cận nào;
- quyết định một mầm có bất khả quy hay không, và chứng minh rằng mầm có sự phân tích duy nhất thành nhân tử;
- viết một hàm thành một tổ hợp của các hàm cho trước, kèm theo các cận không phụ thuộc vào hàm đó;
- viết các nghiệm của một đa thức trên vành các chuỗi lũy thừa theo $z$ dưới dạng các chuỗi theo $z^{1/d}$;
- so sánh vành tại một điểm của một tập không điểm bất kỳ với một vành các chuỗi lũy thừa có ít biến hơn.

## Kiến thức cần có

Chương 1: @lem:hsev-termwise, @thm:hsev-equivalent, @thm:hsev-taylor, @thm:hsev-identity, @thm:hsev-maximum, @thm:hsev-weierstrass và @thm:hsev-inverse. Chương này không dùng gì khác của cuốn sách, nên bạn có thể đọc chương này ngay sau Mục 1.6.

N5: @thm:argp-power-sums, @prop:cif-integral-holomorphic, @prop:cif-zeros-isolated, @thm:laur-riemann-removable, @thm:gz-monodromy, @thm:cif-integral-formula.

A4: @prop:ufd-prime-criterion, @prop:noeth-factorization-exists, @cor:noeth-direct-sum, @prop:noeth-fg-module, @thm:pring-division, @thm:pring-ufd, @prop:pring-irreducible-over-fraction-field. A5: @prop:splf-newton-identities, @def:cgal-discriminant, @prop:cgal-cubic-formula, @thm:sepn-multiple-root. A6: @thm:jrad-nakayama.

A7: @thm:kpit-height, @def:rlr-regular-local, @def:rlr-regular-parameters, @thm:intx-integral-criteria, @cor:intx-dimension, @prop:intx-ufd-normal, @cor:acmp-embeds, @prop:acmp-power-series, @prop:flt-completion.

Trong chương này $n \ge 1$, và một điểm của $\mathbb{C}^n$ là $z = (z', z_n)$ với $z' = (z_1, \dots, z_{n - 1})$. Không gian $\mathbb{C}^0$ là một điểm, và một hàm trên không gian này là một số. Với $n = 2$, các tọa độ là $(z, w)$. Một đa đĩa $P = P' \times D$ có tâm tại $0$ nếu không nêu tâm nào khác. Ở đây $P'$ là một đa đĩa trong $\mathbb{C}^{n - 1}$ và $D = D(0, \rho)$ là một đĩa. Một hàm chỉnh hình ở gần một tập đóng là một hàm chỉnh hình trên một tập mở chứa tập đóng đó. Ta viết $\sup_P |g|$ cho cận trên đúng của $|g|$ trên $P$, và cận trên đúng này có thể là $\infty$.

Các chương trình nằm ở `examples/N15/weierstrass/`.
