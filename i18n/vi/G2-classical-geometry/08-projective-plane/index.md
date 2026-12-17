---
title: Mặt phẳng xạ ảnh
source: content/G2-classical-geometry/08-projective-plane/index.md
source_hash: "64e8eb5f"
translator: agent
reviewed_by: ""
---

Hãy vẽ một sàn nhà lát gạch vuông như một họa sĩ nhìn thấy nó, như trong @fig:rpp-opening. Các cạnh của những viên gạch chạy ra xa bạn song song với nhau trên sàn, nhưng trong hình vẽ chúng gặp nhau tại một điểm $V$ trên đường chân trời. Các đường chéo của những viên gạch cũng song song với nhau, và chúng gặp nhau tại một điểm khác $W$ của đường chân trời. Trong hình vẽ, mỗi lớp đường thẳng song song có một điểm chung, và các điểm này lấp đầy một đường thẳng.

::: figure fig:rpp-opening {fig=g2-rpp-opening width=0.9}
Một sàn nhà lát gạch vuông theo phối cảnh. Các cạnh chạy ra xa người nhìn gặp nhau tại điểm $V$ của đường chân trời. Các đường chéo của những viên gạch, một đường được vẽ bằng màu, gặp nhau tại điểm $W$. Không điểm nào của sàn được vẽ trên đường chân trời.
:::

Chương này thêm các điểm đó vào mặt phẳng. Kết quả là mặt phẳng xạ ảnh, trong đó hai đường thẳng bất kỳ gặp nhau tại đúng một điểm. Ta dựng nó theo hai cách. Cách thứ nhất dùng tọa độ: một điểm là một đường thẳng qua gốc của $F^3$ với một trường $F$. Khi đó tích có hướng của A1 tìm đường thẳng qua hai điểm và điểm chung của hai đường thẳng. Cách thứ hai dùng tiên đề, như Chương 1 đã làm với mặt phẳng afin. Các tiên đề có những mô hình hữu hạn, và mô hình nhỏ nhất là mặt phẳng Fano với bảy điểm.

Các tiên đề đối xử với điểm và đường thẳng như nhau, nên mỗi định lý có một định lý đối ngẫu, với vai trò của điểm và đường thẳng được đổi cho nhau. Khi đó hai định lý về các cấu hình điểm và đường thẳng, định lý Desargues và định lý Pappus, phân biệt các mặt phẳng trên trường với các mặt phẳng khác. Định lý Pappus đúng khi và chỉ khi phép nhân các tọa độ giao hoán. Cuối chương, ta xem mặt phẳng xạ ảnh thực như một mặt, và ta kiểm tra các định lý bằng chương trình trên mọi cấu hình của một mặt phẳng nhỏ.

## Mục tiêu

Sau chương này, bạn có thể:

- giải thích các điểm ở vô cực bằng hình vẽ phối cảnh, và mô tả mặt phẳng xạ ảnh thực như tập các đường thẳng qua $0$ trong $\mathbb{R}^3$;
- tính đường thẳng qua hai điểm và điểm chung của hai đường thẳng trong tọa độ thuần nhất, bằng tích có hướng;
- phát biểu các tiên đề của một mặt phẳng xạ ảnh, và đếm các điểm và các đường thẳng của một mặt phẳng xạ ảnh hữu hạn;
- chuyển từ một mặt phẳng afin sang một mặt phẳng xạ ảnh và ngược lại;
- phát biểu đối ngẫu của một định lý, và dùng nguyên lý đối ngẫu;
- chứng minh các định lý Desargues và Pappus trong $\mathbf{P}^2(F)$, và giải thích vì sao định lý Pappus không đúng trên các quaternion;
- mô tả $\mathbb{RP}^2$ như một hình tròn có các điểm biên đối nhau được dán lại, và tìm một dải Möbius trong nó;
- liệt kê các điểm và các đường thẳng của $\mathbf{P}^2(\mathbb{F}_p)$ bằng chương trình và kiểm tra các định lý trên chúng.

## Kiến thức cần có

Từ A1, bạn cần tích có hướng và các quy tắc của nó (@def:cross-product), và tọa độ thuần nhất (@def:homogeneous-coordinates). Từ A2, bạn cần không gian vectơ trên một trường, các không gian con và số chiều của chúng, và [[prime-field|trường nguyên tố]] $\mathbb{F}_p$. Từ Chương 1, bạn cần các hình học liên thuộc, mặt phẳng Fano của @fig:hax-fano và các mặt phẳng afin hữu hạn của @sec:hax-finite-models.
