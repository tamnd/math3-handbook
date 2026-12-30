---
title: "Đối ngẫu nón và phép rút gọn mặt"
source: content/C17-convex-analysis/09-conic-duality/index.md
source_hash: "d861d178"
translator: agent
reviewed_by: ""
---

Một [[linear-program|quy hoạch tuyến tính]] có điểm chấp nhận được ở cả hai phía thì không có [[duality-gap|khe đối ngẫu]], và cả hai giá trị đều đạt được. Một quy hoạch nón trên nón các ma trận nửa xác định dương có thể có hai giá trị khác nhau, và cả hai đều đạt được (@fig:cdfr-gap). Chương này giải thích khe đối ngẫu đến từ đâu và cách loại bỏ nó. Hai công cụ làm việc này. Công cụ thứ nhất là [[relative-interior|phần trong tương đối]] của nón, cho ta định lý đối ngẫu khi có một điểm ngặt. Công cụ thứ hai là tập các mặt của nón. Khi không có điểm ngặt, mọi điểm chấp nhận được nằm trong một mặt nhỏ hơn, và một vectơ làm lộ mặt tìm ra mặt đó. Sau hữu hạn bước như vậy, mặt cuối cùng có một điểm ngặt, và định lý đối ngẫu áp dụng được trên mặt đó.

::: figure fig:cdfr-gap {fig=c17-cdfr-gap width=0.65}
Phía đối ngẫu của quy hoạch ở @sec:cdfr-opening, trong mặt phẳng của $y = (y_1, y_2)$. Tập chấp nhận được của (D) là tia đậm $y_1 = 0$, $y_2 \ge 0$, nên giá trị đối ngẫu $d = 0$ đạt được, và nó nhỏ hơn $p = 1$. Sau một bước rút gọn mặt, tập chấp nhận được là nửa mặt phẳng tô màu $y_1 \ge -1$, và giá trị đối ngẫu tăng lên $1$.
:::

Cũng các công cụ đó mô tả các quy hoạch không có điểm chấp nhận được. Một số quy hoạch như vậy có một chứng chỉ, và một số khác đến gần tùy ý với tính chấp nhận được. Với $\mathbb{S}^n_+$, phép rút gọn mặt trở thành một quy hoạch nửa xác định duy nhất có cỡ đa thức, đó là đối ngẫu Ramana. Các chương trình nằm trong `examples/C17/facial/`. Chúng chạy phép rút gọn mặt với các số hữu tỉ chính xác, và kiểm tra mỗi vectơ làm lộ mặt như một chứng chỉ.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh định lý đối ngẫu nón từ một điểm chấp nhận được ngặt, và dùng điều kiện bù;
- chia các quy hoạch nón thành bốn loại, với các chứng chỉ cho tính vô nghiệm mạnh;
- quyết định khi nào ảnh tuyến tính của một nón đóng là tập đóng, và liên hệ điều này với khe đối ngẫu;
- tìm các mặt của $\mathbb{S}^n_+$, của nón Lorentz và của nón mũ;
- chạy phép rút gọn mặt bằng tay, và tìm bậc kỳ dị của các hệ nhỏ;
- viết đối ngẫu Ramana của một quy hoạch nửa xác định;
- giải thích vì sao khó quyết định chính xác tính chấp nhận được của một hệ nửa xác định.

## Kiến thức cần có

Từ Chương 8 bạn cần các quy hoạch nón và đối ngẫu yếu của chúng (@def:cprg-conic-program, @eq:cprg-pair, @prop:cprg-weak-duality), các mặt của phổ diện (@prop:cprg-faces-exposed) và nón mũ cùng nón đối ngẫu của nó (@prop:cprg-dual-exponential). Từ Chương 1 bạn cần bổ đề Farkas có bao đóng (@thm:csep-farkas), và ảnh của các nón đóng (@cor:csep-closed-image, @ex:csep-image-not-closed). Từ Chương 4 bạn cần định lý đối ngẫu với các phần trong tương đối (@prop:frdl-relative-interior). Từ C4 bạn cần các nón đối ngẫu (@def:cvxs-dual-cone, @prop:cvxs-bidual-cone), các phần trong tương đối (@def:cvxs-relative-interior, @lem:cvxs-segment), các siêu phẳng tựa (@thm:cvxs-supporting) và các quy hoạch nửa xác định (@def:ipm-sdp, @thm:ipm-sdp-duality).

Trong chương này $E$ và $F$ là các không gian Euclid, $K \subseteq E$ là một nón lồi đóng, $A \colon E \to F$ là ánh xạ tuyến tính với toán tử liên hợp $A^*$, $b \in F$ và $c \in E$. Cặp (P) và (D) là cặp của @eq:cprg-pair, với các giá trị $p$ và $d$, và với $\inf \emptyset = +\infty$ và $\sup \emptyset = -\infty$. Với một tập $S \subseteq E$, đặt $S^\perp = \{ z : \langle z, x \rangle = 0 \text{ với mọi } x \in S \}$ và $z^\perp = \{ z \}^\perp$. Trên $\mathbb{S}^n$ tích vô hướng là $\langle X, Y \rangle = \operatorname{tr}(X Y)$, và $E_{ij}$ là ma trận có phần tử $1$ tại vị trí $(i, j)$ và $0$ ở mọi vị trí khác.
