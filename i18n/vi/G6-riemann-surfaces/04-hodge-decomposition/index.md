---
title: "Dạng điều hòa và phân tích Hodge trên một mặt"
source: content/G6-riemann-surfaces/04-hodge-decomposition/index.md
source_hash: "2cf53275"
translator: agent
reviewed_by: ""
---

Một mặt Riemann compact không có hàm chỉnh hình nào ngoài các hằng số, và cho đến giờ chưa có gì cho thấy nó có một hàm phân hình. Các mặt của Chương 1 và Chương 2 đi kèm với các hàm, vì chúng được định nghĩa bởi các phương trình hoặc bởi các ánh xạ vào $\mathbb{P}^1$. Một mặt được dán từ các mảnh của mặt phẳng chỉ có các bản đồ của nó (@fig:hodg-opening). Chương này chứng minh rằng mọi mặt Riemann compact đều có những hàm phân hình khác hằng. Phương pháp là tìm một hàm có năng lượng nhỏ nhất, như trong vật lý. Việc tìm kiếm diễn ra trong một không gian tích trong đầy đủ các $1$-dạng, trong đó năng lượng nhỏ nhất là khoảng cách đến một không gian con đóng.

::: figure fig:hodg-opening {fig=g6-hodg-opening width=0.62}
Một mặt giống $2$: một hình chữ L, trong đó mỗi cặp cạnh đối diện được đánh cùng một chữ cái và được dán với nhau bằng một phép tịnh tiến. Các đường cong là các đường mức của một hàm $u$ điều hòa ngoài điểm $p$ và hành xử như $\operatorname{Re}(1/z)$ tại $p$. Chúng cắt mỗi cạnh được dán và đi tiếp tại điểm tương ứng trên cạnh đối tác. Không có công thức nào định nghĩa $u$. Định lý @thm:hodg-singularities chứng minh rằng nó tồn tại.
:::

Mục 4.1 phát biểu bài toán, và Mục 4.2 định nghĩa các vi phân điều hòa. Các Mục 4.3 và 4.4 xây dựng các công cụ giải tích: phép chiếu trực giao, và bổ đề Weyl, bổ đề biến một phần tử của một bổ sung đầy đủ trừu tượng thành một dạng trơn. Mục 4.5 chứng minh phân tích Hodge và tìm ra $\dim \Omega(X) = g$. Các Mục 4.6 và 4.7 dựng các vi phân có cực điểm và sau đó là các hàm. Mục 4.8 nối chương này với N7.

## Mục tiêu

Sau chương này bạn có thể:

- nhận ra một vi phân điều hòa, và tách nó thành một phần chỉnh hình và một phần phản chỉnh hình;
- chứng minh định lý chiếu trong một không gian tích trong đầy đủ, và dùng nó cho các $1$-dạng;
- chứng minh bổ đề Weyl bằng các giá trị trung bình trên các đĩa nhỏ;
- phân tích một $1$-dạng trơn trên một mặt compact thành một dạng điều hòa cộng $df$ cộng $\star dg$, và tìm dạng điều hòa của một lớp đối đồng điều;
- dựng các vi phân loại hai và loại ba, và các hàm phân hình có một cực điểm cấp không quá $g + 1$;
- giải một bài toán Dirichlet rời rạc và đếm các dạng điều hòa rời rạc bằng gói Go `harmonic`.

## Kiến thức cần có

Từ Chương 1, bạn cần mặt Riemann (@def:rsurf-riemann-surface), giống (@def:rsurf-genus) và hàm phân hình (@def:rsurf-meromorphic). Từ Chương 3, bạn cần các kiểu của một $1$-dạng (@def:sdf-type), các toán tử $\partial$ và $\bar\partial$ (@def:sdf-dolbeault), và các vi phân chỉnh hình và phân hình (@def:sdf-holomorphic-differential, @def:sdf-meromorphic-differential) cùng thặng dư và chu kỳ của chúng (@def:sdf-residue, @def:sdf-period). Bạn cũng cần toán tử sao (@def:sdf-star) và tích trong của các $1$-dạng có giá compact (@def:sdf-inner-product). Từ G4, bạn cần định lý Stokes (@thm:stk-stokes), phân hoạch đơn vị (@thm:pou-partition-exists, @prop:pou-cutoff) và các nhóm de Rham (@def:drc-de-rham-group, @thm:drc-de-rham). Từ N3, bạn cần bổ sung đầy đủ của một không gian mêtric (@def:cmpl-completion), và từ N5, bạn cần hàm điều hòa (@thm:harm-mean-value, @thm:harm-maximum, @thm:harm-dirichlet-disc). Chương này không dùng lý thuyết độ đo.
