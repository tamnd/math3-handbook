---
title: "Phức lập phương và nhóm Artin vuông góc"
source: content/G17-geometric-group-theory/11-cube-complexes/index.md
source_hash: "1c9c4ebd"
translator: agent
reviewed_by: ""
---

Vẽ một đồ thị với một chữ cái tại mỗi đỉnh, và cho hai chữ cái giao hoán với nhau khi và chỉ khi có một cạnh nối chúng. Ta được một nhóm. Ta cũng được một không gian: một đường tròn cho mỗi chữ cái, và một mặt xuyến cho mỗi cạnh (@fig:spcc-opening).

::: figure fig:spcc-opening {fig=g17-spcc-opening width=1.0}
(a) Một đồ thị với bốn đỉnh xếp thẳng hàng. (b) Ba hình vuông của phức tương ứng. Các cạnh có cùng chữ cái được dán với nhau theo các mũi tên, nên mỗi hình vuông trở thành một mặt xuyến. Các đường tô màu nối trung điểm của các cạnh đối nhau. (c) Một sơ đồ của kết quả: hai mặt xuyến kề nhau có chung một đường tròn.
:::

Không gian này được tạo bởi các khối lập phương, và nó có độ cong không dương. Hình học của nó giải bài toán từ của nhóm, và cho thấy các thương hữu hạn tách được các phần tử của nhóm. Điều đáng ngạc nhiên là rất nhiều nhóm khác là nhóm con của một nhóm như vậy. Nhóm cơ bản của nhiều phức lập phương có tính chất này. Theo một định lý của Agol, nhóm của mỗi đa tạp $3$ chiều hyperbolic đóng có một nhóm con có chỉ số hữu hạn cũng có tính chất này.

## Mục tiêu

Sau chương này, bạn có thể:

- kiểm tra bằng một điều kiện tổ hợp xem một phức lập phương có độ cong không dương hay không;
- tìm các siêu phẳng của một phức lập phương và dùng chúng để kiểm tra các đường đi theo các cạnh;
- quyết định xem hai từ có bằng nhau trong một nhóm Artin vuông góc hay không;
- quyết định xem một phức gồm các hình vuông có đặc biệt hay không, và ánh xạ nhóm của nó vào một nhóm Artin vuông góc;
- bổ sung một phức hữu hạn thành một phủ hữu hạn, và dùng phủ đó để tách một phần tử khỏi một nhóm con;
- theo dõi chuỗi định lý từ các phức lập phương đến các đa tạp $3$ chiều.

## Kiến thức cần có

Từ Chương 9 bạn cần các phức đa giác và đồ thị liên kết của chúng (@def:catz-link), độ cong không dương (@def:catz-nonpositive), định lý Cartan-Hadamard (@thm:catz-cartan-hadamard) và định lý xuyến phẳng (@thm:catz-flat-torus). Từ Chương 1 bạn cần phức Cayley (@thm:wmet-cayley-complex) và các nhóm hữu hạn thặng dư (@def:wmet-residually-finite). Ta dùng phép trình bày (@thm:pres-dyck), không gian phủ (@thm:covr-classification) và nhóm cơ bản của một phức gồm các ô (@prop:cw-presentation).

Các nhóm tác động từ bên trái nếu ta không nói khác, và $[x, y] = xyx^{-1}y^{-1}$. Một đường đi theo các cạnh là một dãy các cạnh có hướng, trong đó mỗi cạnh bắt đầu tại nơi cạnh trước nó kết thúc. Độ dài của đường đi là số cạnh của nó. Cạnh ngược của một cạnh có hướng $e$ là $\bar e$. Trong đồ thị Cayley, đường đi từ $g$ với từ $w$ kết thúc tại $gw$.
