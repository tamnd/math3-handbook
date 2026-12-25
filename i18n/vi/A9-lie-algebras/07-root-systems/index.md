---
title: "Hệ nghiệm"
source: content/A9-lie-algebras/07-root-systems/index.md
source_hash: "425a18f4"
translator: agent
reviewed_by: ""
---

Lấy một tập hữu hạn các vectơ trong mặt phẳng, và cho mỗi vectơ có một gương: đường thẳng qua $0$ trực giao với nó. Giả sử mỗi gương đưa tập này đến chính nó, và chuyển dời mỗi vectơ của tập đi một bội nguyên của vectơ mà gương thuộc về. Cũng giả sử tập này không nằm trong một đường thẳng, và một đường thẳng qua $0$ chứa nhiều nhất hai trong các vectơ. Có bao nhiêu tập như vậy? Có bốn, sai khác các ánh xạ tuyến tính giữ nguyên các số nguyên này (@fig:rsys-opening).

::: figure fig:rsys-opening {fig=a9-rsys-opening width=1}
Bốn hệ nghiệm hạng $2$: (a) $A_1 \times A_1$ với $4$ nghiệm, (b) $A_2$ với $6$, (c) $B_2$ với $8$, (d) $G_2$ với $12$. Trong (c) và (d) các nghiệm dài được vẽ bằng màu mực. Mọi nghiệm khác được vẽ bằng màu.
:::

Chương 6 tìm thấy các tập như vậy bên trong các đại số Lie nửa đơn. Chương này quên đi các đại số và nghiên cứu các tập vectơ bằng hình học phẳng và hình học euclid. Ta cho phép số chiều bất kỳ. Ta sẽ thấy rằng một số ít vectơ, các nghiệm đơn, xác định mọi vectơ còn lại. Cuối cùng ta trở lại các đại số: một đại số nửa đơn là đơn khi và chỉ khi tập các nghiệm của nó không tách thành hai phần trực giao.

## Mục tiêu

Sau chương này, bạn có thể:

- kiểm tra các tiên đề của một hệ nghiệm cho một tập vectơ đã cho;
- tìm góc và tỉ số độ dài của hai nghiệm từ hai số nguyên;
- chứng minh rằng có đúng bốn hệ nghiệm hạng $2$;
- tìm các nghiệm dương và các nghiệm đơn thuộc về một vectơ, và chứng minh rằng các nghiệm đơn lập thành một cơ sở nghiệm;
- ghép các cơ sở nghiệm với các buồng Weyl;
- dựng mọi nghiệm dương từ các nghiệm đơn, và tính chiều cao của chúng;
- tách một hệ nghiệm thành các phần bất khả quy, và quyết định từ các nghiệm xem một đại số Lie nửa đơn có đơn hay không;
- viết ra các hệ nghiệm $A_n$, $B_n$, $C_n$ và $D_n$ cùng một cơ sở nghiệm cho mỗi hệ.

## Kiến thức cần có

Từ Chương 6 bạn cần các [[lie-algebra-root|nghiệm]] của một đại số nửa đơn, các đối nghiệm, không gian euclid của các nghiệm (@thm:rtsp-euclidean) và bảng của @prop:rtsp-classical-roots. Mục 7.8 dùng các iđêan của một đại số nửa đơn từ Chương 4. Từ A1 bạn cần [[inner-product|tích trong]] và [[householder-reflection|phép phản xạ Householder]] (Chương 10). Từ F1 bạn cần [[equivalence-relation|quan hệ tương đương]] và [[hasse-diagram|biểu đồ Hasse]] (Chương 6). Các chứng minh trong các Mục 7.3 đến 7.7 không dùng đại số Lie nào.

## Quy ước

Một không gian euclid là một không gian vectơ thực $E$ hữu hạn chiều với một tích trong $(\,\cdot\,, \cdot\,)$, và ta lấy $E \neq 0$. Độ dài của $v \in E$ là $\sqrt{(v, v)}$. Trong $\mathbb{R}^n$ ta dùng tích trong chuẩn tắc, và $\varepsilon_1, \dots, \varepsilon_n$ là cơ sở chuẩn tắc. Với $v \in E$ và một $\alpha \in E$ khác không ta viết
$$ \langle v, \alpha \rangle = \frac{2(v, \alpha)}{(\alpha, \alpha)} . $$ {#eq:rsys-pairing}
Đây là ký hiệu của Chương 6. Nó tuyến tính theo vị trí thứ nhất và không tuyến tính theo vị trí thứ hai. Nó không đổi khi ta nhân tích trong với một số dương.
