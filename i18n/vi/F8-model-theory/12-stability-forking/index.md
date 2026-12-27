---
title: "Tính ổn định và sự rẽ nhánh"
source: content/F8-model-theory/12-stability-forking/index.md
source_hash: "19093f5f"
translator: agent
reviewed_by: ""
---

Hãy viết bảng của quan hệ $a < b$ trên các số từ $1$ đến $5$, mỗi $a$ một hàng và mỗi $b$ một cột. Ghi $1$ ở chỗ $a < b$ và ghi $0$ ở những chỗ khác. Các số $1$ tạo thành một bậc thang, và với nhiều số hơn thì bậc thang dài hơn. @fig:stbl-opening cho thấy bảng này, và bên cạnh là cùng quan hệ ấy dưới dạng một đồ thị giữa hai hàng điểm.

::: figure fig:stbl-opening {fig=f8-stbl-opening width=0.95}
Quan hệ $a < b$ trên các số từ $1$ đến $5$ dưới dạng một bảng và dưới dạng một đồ thị có một hàng cho $a$ và một hàng cho $b$. Hình vẽ dừng ở $5$, còn quan hệ trên $\mathbb{N}$ thì không dừng.
:::

Bây giờ hãy làm như vậy trong một mặt phẳng trên một trường. Chọn $n$ điểm cho các hàng và $n$ đường thẳng cho các cột, rồi ghi $1$ ở chỗ điểm nằm trên đường thẳng. Bạn được tự chọn các điểm và các đường thẳng. Bạn có thể tạo được một bậc thang có ba hàng và ba cột. Bạn không bao giờ tạo được một bậc thang có bốn hàng và bốn cột. Mục 12.1 chứng minh điều này, và chứng minh một cận cho mỗi phương trình đa thức.

Một công thức mà các bậc thang của nó có một cận thì gọi là ổn định. Một lý thuyết là ổn định nếu mỗi công thức của nó ổn định. Chỉ một điều kiện này về các bảng đã có những hệ quả mạnh. Các kiểu trở nên hiếm, vì trên một tập vô hạn $A$, một công thức ổn định có nhiều nhất $\lvert A \rvert$ kiểu. Mỗi kiểu có một định nghĩa, tức là một công thức cho biết những điều kiện nào thuộc kiểu ấy. Và mỗi kiểu trên một mô hình mở rộng được lên một tập lớn hơn theo một cách tốt nhất. Từ đó ta có một khái niệm độc lập bao gồm cả sự độc lập tuyến tính trong các không gian vectơ và sự độc lập đại số trong các trường.

Mục 12.1 tập hợp các ví dụ có một cận. Các Mục 12.2 đến 12.4 định nghĩa tính ổn định và chứng minh rằng nhiều điều kiện tương đương với nó. Các Mục 12.5 đến 12.7 mở rộng các kiểu, định nghĩa sự rẽ nhánh và xây dựng khái niệm độc lập. Mục 12.8 vẽ một bản đồ của các lý thuyết không ổn định. Mục 12.9 dùng cận này cho các đồ thị hữu hạn.

## Mục tiêu

Sau chương này bạn có thể:

1. tìm các bậc thang cho một công thức, hoặc tìm một cận cho độ dài của chúng;
2. chỉ ra rằng một lý thuyết là ổn định, qua các công thức của nó hoặc qua số các kiểu của nó;
3. viết ra định nghĩa của một kiểu trên một mô hình của một lý thuyết ổn định;
4. tìm các kiểu thừa kế và đối thừa kế của một kiểu, và quyết định một công thức có chia trên một tập hay không;
5. tính toán với tính độc lập trên một mô hình, và so sánh nó với hạng;
6. đặt một lý thuyết lên bản đồ theo tính chất thứ tự, tính chất độc lập và tính chất thứ tự chặt của nó;
7. chia một đồ thị hữu hạn mà các bậc thang có một cận thành các tập tốt.

## Kiến thức cần có

Từ Chương 1, bạn cần [[definable-set|các tập định nghĩa được]] có tham số và các mở rộng sơ cấp (@thm:mstr-elementary-chain, @thm:mstr-downward). Từ Chương 2, bạn cần [[indiscernible-sequence|các dãy không phân biệt được]] (@def:cpct-indiscernible, @thm:cpct-indiscernibles) và định lý Ramsey (@thm:cpct-infinite-ramsey). Từ Chương 7, bạn cần [[complete-type|các kiểu đầy đủ]] (@def:mtyp-type, @prop:mtyp-realize) và, từ Mục 12.5 trở đi, [[big-model|mô hình lớn]] (@def:mtyp-big-model, @thm:mtyp-automorphisms). Từ Chương 10, bạn cần [[morley-rank|hạng Morley]] và các lý thuyết ω-ổn định (@prop:morr-type-formula, @thm:morr-totally-transcendental). Tính compact là @thm:lsk-compactness của F2, còn các quy tắc cho các bản số vô hạn lấy từ F3 (@thm:crd-hessenberg, @prop:crd-power-laws).
