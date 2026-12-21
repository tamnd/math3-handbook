---
title: "Đối ngẫu Poincaré"
source: content/G5-algebraic-topology/11-poincare-duality/index.md
source_hash: "95bc6e75"
translator: agent
reviewed_by: ""
---

Hãy cắt mặt xuyến thành $14$ tam giác với $7$ đỉnh và $21$ cạnh. Hãy đặt một đỉnh mới trong mỗi tam giác, nối các đỉnh mới của hai tam giác có chung một cạnh, và nhìn vào các mặt của đồ thị mới. Có một lục giác quanh mỗi đỉnh cũ (@fig:pdual-opening). Các số đếm $7, 21, 14$ biến thành $14, 21, 7$, và số chiều $k$ biến thành số chiều $2 - k$. Poincaré đã thấy trong sự hoán đổi này lý do vì sao các số Betti của một đa tạp đóng định hướng được đọc từ hai đầu đều như nhau.

::: figure fig:pdual-opening {fig=g5-pdual-opening width=0.8}
Mặt xuyến với $7$ đỉnh, vẽ trong mặt phẳng. Các điểm có cùng nhãn là cùng một điểm của mặt xuyến. Đồ thị đối ngẫu có một đỉnh trong mỗi tam giác và một cạnh cắt ngang mỗi cạnh. Nó cắt mặt xuyến thành $7$ lục giác, mỗi lục giác quanh một đỉnh cũ. Lục giác tô đậm là ô đối ngẫu của đỉnh $0$.
:::

Chương này chứng minh đối ngẫu Poincaré cho mọi đa tạp đóng, với đồng điều kỳ dị thay cho các ô đối ngẫu. Một định hướng là một cách chọn nhất quán các phần tử sinh của các nhóm đồng điều địa phương, và nó cho một lớp cơ bản $[M] \in H_n(M)$. Tích cap với $[M]$ ánh xạ $H^k(M)$ vào $H_{n-k}(M)$, và định lý chính nói rằng ánh xạ này là một đẳng cấu.

Mục 11.1 tính các ô đối ngẫu của các mặt được tam giác phân. Mục 11.2 định nghĩa các định hướng, và Mục 11.3 dựng lớp cơ bản. Mục 11.4 định nghĩa tích cap, và Mục 11.5 chứng minh định lý đối ngẫu bằng quy nạp trên các tập mở. Mục 11.6 rút ra các hệ quả: các số Betti, dạng giao, vành của $\mathbb{C}P^n$ và đặc trưng Euler ở số chiều lẻ. Mục 11.7 liên kết lý thuyết với các định hướng trơn và đối đồng điều de Rham của G4.

## Mục tiêu

Sau chương này, bạn có thể:

- dựng các ô đối ngẫu của một mặt được tam giác phân và so sánh các ma trận biên của nó với các ma trận chuyển vị;
- định nghĩa các định hướng địa phương, các định hướng và phủ kép định hướng, và quyết định khi nào một đa tạp định hướng được;
- dựng lớp cơ bản của một đa tạp đóng và tìm nó cho một mặt được tam giác phân;
- tính các tích cap và dùng công thức biên, tính tự nhiên của chúng và quan hệ của chúng với các tích cup;
- phát biểu và chứng minh đối ngẫu Poincaré cho các đa tạp định hướng được, với giá compact trong trường hợp không compact;
- dùng đối ngẫu để tính các số Betti, các dạng giao, vành của $\mathbb{C}P^n$ và đặc trưng Euler của các đa tạp có số chiều lẻ.

## Kiến thức cần có

Bạn cần các đa tạp tôpô và các tập định hướng từ G1 (@def:ury-manifold và [[directed-set|các tập định hướng]]). Từ Chương 4 bạn cần số lá của một phép phủ (@prop:covr-sheets). Từ các Chương 6 đến 8 bạn cần đồng điều đơn hình và đồng điều kỳ dị (@thm:shom-simplicial-singular), đồng điều tương đối, phép cắt bỏ và dãy Mayer-Vietoris (@def:exc-relative, @thm:exc-excision, @thm:exc-mayer-vietoris), đồng điều địa phương (@def:exc-local-homology, @prop:exc-manifold-local) và đồng điều tế bào (@thm:cell-cellular-singular). Từ Chương 9 bạn cần đối đồng điều và định lý hệ số phổ dụng (@def:coh-cohomology, @thm:coh-uct), và từ Chương 10 tích cup (@def:cup-cup, @thm:cup-properties). Từ A2 bạn cần các [[bilinear-form|dạng song tuyến tính]] và ký số của chúng (@def:form-bilinear, @def:form-signature).
