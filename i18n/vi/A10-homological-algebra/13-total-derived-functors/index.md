---
title: "Hàm tử dẫn xuất giữa các phạm trù dẫn xuất"
source: content/A10-homological-algebra/13-total-derived-functors/index.md
source_hash: "244ed08b"
translator: agent
reviewed_by: ""
---

Các đại số ma trận trong @fig:tdrf-opening có các môđun khác nhau, và cả chiều toàn cục khác nhau. Các phạm trù dẫn xuất của chúng có thể giống nhau không?

::: figure fig:tdrf-opening {fig=a10-tdrf-opening width=0.95}
Hai đại số và các môđun không phân tích được của chúng. Bên trái: một hàng gồm hai mũi tên, với sáu môđun không phân tích được. Bên phải: cùng hàng đó với quan hệ rằng hợp thành của hai mũi tên là $0$. Môđun sống trên cả ba đỉnh bị mất.
:::

Một hàm tử giữa các phạm trù dẫn xuất trả lời câu hỏi này. Những hàm tử như vậy làm được nhiều hơn các nhóm $R^iF(A)$: ta có thể hợp thành chúng, chúng có hàm tử liên hợp, và một số trong chúng là tương đương ở nơi không có tương đương nào giữa các môđun.

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu tính chất phổ dụng của $\mathbf{R}F$, và tính $\mathbf{R}F(A)$ từ một giải thức tốt;
- quyết định khi nào $\mathbf{R}(GF)$ là $\mathbf{R}G \circ \mathbf{R}F$, và thu được một dãy phổ từ đó;
- tính toán với $\mathbf{R}\operatorname{Hom}$ và tích tensor dẫn xuất, và dùng phép liên hợp của chúng với dấu của nó;
- lấy đối ngẫu của một phức hoàn hảo, và đổi vành;
- viết dãy phổ Leray thành một đẳng cấu;
- kiểm tra một môđun nghiêng, và tìm ảnh của các môđun dưới tương đương của nó;
- giải thích một phạm trù dẫn xuất quên đi điều gì.

## Kiến thức cần có

Bạn cần Chương 12: các mái, các phức K-nội xạ và K-xạ ảnh, và các phức hoàn hảo. Từ Chương 11 ta dùng các hàm tử tam giác, các hàm tử liên hợp của chúng và thương Verdier. Mục 13.3 dùng các cặp khớp (@thm:spsq-derived-couple), và Mục 13.6 dùng đối đồng điều của đường tròn (@prop:drvf-circle).
