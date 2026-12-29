---
title: "Dàn phân phối và đối ngẫu Priestley"
source: content/A14-lattices-universal-algebra/04-priestley-duality/index.md
source_hash: "1e577d61"
translator: agent
reviewed_by: ""
---

Xích $0 < a < 1$ và hình vuông $\mathbf{2} \times \mathbf{2}$ mỗi dàn có hai lọc nguyên tố. Một tôpô trên hai điểm này không phân biệt được hai dàn, nhưng quan hệ bao hàm giữa các lọc thì phân biệt được, và @fig:prd-opening cho thấy điều này. Chương này chứng minh rằng mỗi dàn phân phối bị chặn là dàn các tập trên vừa mở vừa đóng của một không gian có thứ tự compact. Không gian đó là một không gian Priestley, và nó là duy nhất sai khác một phép đồng phôi đồng thời là một đẳng cấu thứ tự. Các đồng cấu trở thành các ánh xạ liên tục bảo toàn thứ tự, theo chiều ngược lại. Sau đó chương dùng đối ngẫu này cho các dàn hữu hạn, các đại số Boole, các dàn tự do và các lọc. Chương kết thúc với các đối ngẫu của Esakia và của Stone cho các đại số Heyting và các không gian phổ, trong đó một số phần chỉ được phát biểu.

::: figure fig:prd-opening {fig=a14-prd-opening width=0.85}
Bên trái: xích $\mathbf{3}$ và hai lọc nguyên tố của nó, hai lọc này so sánh được, cùng với tập trên $\{y\}$ đại diện cho $a$. Bên phải: dàn $\mathbf{2} \times \mathbf{2}$ và hai lọc nguyên tố của nó, hai lọc này không so sánh được.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- nhận ra các không gian Priestley, và chứng minh rằng mỗi không gian như thế là một không gian Boole;
- dựng không gian đối ngẫu của một dàn phân phối bị chặn từ các lọc nguyên tố của nó, và chứng minh rằng đó là một không gian Priestley;
- dựng lại một dàn từ không gian đối ngẫu của nó, và một không gian Priestley từ các tập trên vừa mở vừa đóng của nó, với hai lần dùng tính compact;
- chuyển các đồng cấu bị chặn thành các ánh xạ liên tục bảo toàn thứ tự, và chuyển các đồng cấu đơn ánh và toàn ánh thành các toàn ánh và các phép nhúng thứ tự;
- tìm các không gian đối ngẫu của các dàn hữu hạn, các đại số Boole và các dàn phân phối bị chặn tự do, và cho các lọc tương ứng với các tập trên đóng;
- tìm các không gian đối ngẫu của các đại số Heyting, và chuyển qua lại giữa các không gian Priestley và các không gian phổ.

## Kiến thức cần có

Từ Chương 2, bạn cần [[lattice-filter|lọc]], [[lattice-ideal|iđêan]] và [[prime-filter|lọc nguyên tố]] (@def:mdi-prime), cùng với định lý iđêan nguyên tố (@thm:mdi-prime-ideal). Bạn cũng cần biểu diễn bằng tập hợp (@thm:mdi-representation) và định lý Birkhoff cho các dàn hữu hạn (@prop:mdi-finite-birkhoff). Từ Chương 3, bạn cần [[stone-space|không gian Stone]] và [[stone-duality|đối ngẫu Stone]] (@thm:stn-stone-space, @thm:stn-maps) cho các [[boolean-algebra|đại số Boole]]. Từ G1, bạn cần [[hausdorff-space|không gian Hausdorff]], tính compact (@thm:tcpt-fip, @thm:tcpt-homeomorphism), [[product-topology|tôpô tích]] (@def:spq-product) và [[cantor-cube|khối lập phương Cantor]] (@def:tych-cantor-cube). Mục 8 dùng các [[prime-ideal|iđêan nguyên tố]] của A4 (@def:rquo-prime-ideal).
