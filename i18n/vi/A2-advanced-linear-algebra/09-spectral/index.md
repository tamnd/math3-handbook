---
title: Toán tử chuẩn tắc và định lý phổ
source: content/A2-advanced-linear-algebra/09-spectral/index.md
source_hash: "d144fde8"
translator: agent
reviewed_by: ""
---

Hai ma trận của @fig:spec-opening có cùng các trị riêng, 1 và 3, và cả hai đều chéo hóa được. Nhưng chúng tác động lên mặt phẳng theo những cách khác nhau. Các vectơ riêng của $N$ trực giao, và chúng là các trục của hình elip mà $N$ tạo ra từ đường tròn đơn vị. Các vectơ riêng của $M$ gặp nhau dưới góc 45 độ, và các trục của hình elip của nó không nằm trên vectơ nào trong hai vectơ đó.

::: figure fig:spec-opening {fig=a2-spec-opening width=0.95}
Đường tròn đơn vị (màu xám) và ảnh của nó (tô màu) qua hai ma trận có các trị riêng 1 và 3. Các đường nét đứt là các đường thẳng riêng. Bên trái: $N$ đối xứng, các đường thẳng riêng của nó trực giao và chúng là các trục của hình elip. Bên phải: các đường thẳng riêng của $M$ gặp nhau dưới góc 45 độ, và hình elip nghiêng lệch khỏi cả hai.
:::

A1 đã chứng minh rằng một ma trận thực có một cơ sở trực chuẩn gồm các vectơ riêng khi và chỉ khi nó đối xứng. Trên $\mathbb{C}$ câu trả lời rộng hơn. Một toán tử phức có một cơ sở trực chuẩn gồm các vectơ riêng khi và chỉ khi nó giao hoán với toán tử liên hợp của nó, $T^*T = TT^*$. Một toán tử như vậy là chuẩn tắc. Các toán tử tự liên hợp, phản liên hợp và unita đều chuẩn tắc, nên một định lý bao quát cả ba. Con đường đi qua định lý Schur, định lý đưa mọi toán tử phức về dạng tam giác trong một cơ sở trực chuẩn.

Nửa sau của chương xây dựng trên định lý phổ. Các toán tử dương có căn bậc hai dương duy nhất. Mọi toán tử là tích của một toán tử unita với một toán tử dương, như $z = e^{i\theta}r$ với một số phức. Phân tích cực này cho phân tích giá trị kỳ dị của A1 dưới một dạng không phụ thuộc tọa độ.

## Mục tiêu

Học xong chương này, bạn có thể:

- đưa một ma trận phức về dạng Schur bằng một ma trận unita;
- kiểm tra một toán tử có chuẩn tắc hay không, và dùng phép kiểm tra bằng chuẩn $\lVert Tv \rVert = \lVert T^*v \rVert$;
- phát biểu và chứng minh định lý phổ phức, và chéo hóa một ma trận chuẩn tắc bằng một ma trận unita;
- tìm dạng chuẩn thực của một toán tử chuẩn tắc thực;
- chéo hóa một họ các toán tử chuẩn tắc giao hoán với nhau bằng một cơ sở trực chuẩn chung;
- tìm căn bậc hai dương của một toán tử dương;
- tìm phân tích cực và phân tích giá trị kỳ dị của một toán tử, và tính nhân tử unita bằng phương pháp Newton.

## Kiến thức cần có

Từ A1 bạn cần [[spectral-decomposition|định lý phổ]] cho ma trận đối xứng, các ma trận [[positive-semidefinite|nửa xác định dương]] và [[svd|phân tích giá trị kỳ dị]]. Từ cuốn sách này bạn cần Chương 8 (toán tử liên hợp, toán tử unita và tự liên hợp, phân tích Descartes), phép tam giác hóa (@thm:inv-triangularization) và các toán tử giao hoán (@thm:inv-simultaneous-diagonal) của Chương 4.
