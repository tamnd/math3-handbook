---
title: "Lược đồ và phép dán"
source: content/G13-schemes/03-schemes-and-gluing/index.md
source_hash: "417b8c3c"
translator: agent
reviewed_by: ""
---

Lấy phân số $3/5$ và thu gọn nó modulo các số nguyên tố nhỏ. Modulo $2$ nó bằng $1$, modulo $3$ nó bằng $0$, và modulo $7$ nó bằng $2$, vì ở đó $5 \cdot 2 = 10 = 3$. Modulo $5$ thì mẫu số bằng $0$, và không có câu trả lời nào trong $\mathbb{F}_5$. Trên một trường, G7 có một tên gọi cho câu trả lời này: đó là điểm ở vô cực của đường thẳng xạ ảnh. Vậy phân số $3/5$ là một đường đi, nó đi qua một điểm trên mỗi số nguyên tố, và tại $5$ nó đi qua $\infty$ (@fig:schm-opening).

::: figure fig:schm-opening {fig=g13-schm-opening width=0.95}
Các đường thẳng xạ ảnh trên $\mathbb{F}_2$, $\mathbb{F}_3$, $\mathbb{F}_5$ và $\mathbb{F}_7$, mỗi đường có các điểm $0, 1, \dots, p - 1$ và $\infty$. Đường đi của một số hữu tỉ đi qua các số dư của nó. Các đường đi của $0$ và $2$ gặp nhau trên $2$, và đường đi của $3/5$ gặp đường đi của $\infty$ trên $5$.
:::

Đường đi ấy nằm trong một không gian duy nhất, đó là đường thẳng xạ ảnh trên $\mathbb{Z}$. Không gian này là gì, khi không có trường nào và không có các đường thẳng qua gốc tọa độ?

Trong chương này ta dán nó từ hai bản sao của lược đồ afin $\operatorname{Spec}\mathbb{Z}[t]$. Một không gian được dán từ các lược đồ afin là một lược đồ. Hầu hết các lược đồ có quá ít hàm toàn cục để là afin. Vì thế ta học cách làm việc với các mảnh, và học cách chứng tỏ rằng một câu trả lời không phụ thuộc vào cách chọn các mảnh. Ở cuối chương, các đa tạp của G7 là một phần của thế giới này.

## Mục tiêu

Sau chương này, bạn có thể:

- dán các lược đồ từ các mảnh, và kiểm tra điều kiện trên các phần giao bộ ba;
- dựng $\mathbb{P}^n$ trên một vành bất kỳ, và tìm các điểm của nó với giá trị trong một vành địa phương;
- chứng minh một tính chất cho mọi tập mở afin khi bạn biết nó cho một phủ;
- phân biệt các lược đồ rút gọn, bất khả quy và nguyên, và tính một trường hàm;
- quyết định bằng các hàm toàn cục xem một lược đồ có phải là afin hay không;
- đi từ một đa tạp của G7 đến lược đồ của nó và ngược lại.

## Kiến thức cần có

Bạn cần các Chương 1 và 2 của cuốn sách này. Ở đó có phép dán các không gian vành địa phương, tập mở $X_f$, bó cấu trúc của $\operatorname{Spec} A$ và các ánh xạ đến một lược đồ afin. Từ A7 bạn cần các [[noetherian-ring|vành Noether]], các [[reduced-ring|vành rút gọn]] và các [[generic-point|điểm tổng quát]] của một phổ. Từ G7 bạn cần không gian xạ ảnh và các [[prevariety|tiền đa tạp]] của Mục 12.4. Các danh sách cùng với nhãn có trong @sec:g13-recall.
