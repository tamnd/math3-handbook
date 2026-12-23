---
title: "Các nhóm nửa đơn không compact: phân tích Cartan và phân tích Iwasawa"
source: content/G12-lie-groups/11-noncompact-groups/index.md
source_hash: "8a053fd8"
translator: agent
reviewed_by: ""
---

Ma trận $\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ biến đường tròn đơn vị thành một elip. Một phép giãn dọc theo các trục của elip làm được điều này. Ta cũng có thể trượt, giãn dọc theo các trục tọa độ và xoay (@fig:ncss-opening). Những nhóm ma trận nào có các phân tích thành thừa số như vậy, và các thừa số nói gì về nhóm?

::: figure fig:ncss-opening {fig=g12-ncss-opening width=1.0}
Ảnh của đường tròn đơn vị dưới $g = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$, theo ba cách. Trên: một phép giãn dọc theo các trục của elip. Giữa: xoay, giãn dọc theo các trục tọa độ, xoay trở lại. Dưới: trượt, giãn, xoay. Các chấm cho thấy hai điểm của đường tròn đi đến đâu.
:::

Một nhóm compact liên thông có một xuyến tối đại, và mọi phần tử của nhóm liên hợp với một phần tử của xuyến này. Trong một nhóm như $SL(n, \mathbb{R})$ điều này sai. Ý mới là so sánh nhóm với một nhóm con $K$, đó là một nhóm con compact lớn nhất nếu tâm hữu hạn. Ta chứng minh rằng $G$ là tích của $K$ và một không gian Euclid. Một nhóm abel $A$ gồm các phép giãn và các ảnh của nó dưới $K$ quét hết không gian này. Các nghiệm của Chương 8 trở lại với vai trò các trị riêng của các phép giãn này.

Mục 11.1 phân tích một ma trận thành thừa số. Các Mục 11.2 và 11.3 dựng $K$, và Mục 11.4 có các nghiệm hạn chế. Mục 11.5 chứng minh phân tích Iwasawa, và Mục 11.6 tính độ đo Haar theo các thừa số. Mục 11.7 phân tích $SL(n)$ thành các ô. Mục 11.8 liệt kê các nhóm cổ điển, và Mục 11.9 có các thuật toán. Mục 11.10 nhìn sang các không gian đối xứng.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm một phép đối hợp Cartan của một đại số Lie nửa đơn thực và hai không gian riêng của nó;
- quyết định xem nhóm $K$ của một nhóm nửa đơn liên thông có compact hay không, và đưa một nhóm con compact vào $K$ bằng phép liên hợp;
- tính các nghiệm hạn chế của một nhóm cổ điển cùng với các bội của chúng;
- phân tích một ma trận thành $kan$ và thành $k_1ak_2$, và nói các thừa số nào là duy nhất;
- tính tích phân trên một nhóm nửa đơn trong các tọa độ này;
- tìm ô $BwB$ của một ma trận và số chiều của các ô của một đa tạp cờ.

## Kiến thức cần có

Từ Chương 3: các nhóm con đóng, phân tích cực và các thương. Từ Chương 4: các nhóm phủ. Từ Chương 5: độ đo Haar và phép lấy trung bình trên các nhóm compact. Từ Chương 8: các xuyến tối đại. Từ Chương 10: mỗi đại số Lie nửa đơn phức có một dạng thực compact. Từ A9: dạng Killing và các hệ nghiệm. Từ A2: định lý phổ. Chương 12 phân tích $SL(n, \mathbb{R})$ thành thừa số bằng quá trình Gram-Schmidt, và chương này chỉ nhắc đến điều đó để so sánh.
