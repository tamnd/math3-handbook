---
title: "Không gian xạ ảnh và định lý Veblen-Young"
source: content/G25-incidence-geometry-and-buildings/03-projective-space-axioms/index.md
source_hash: "cabe8754"
translator: agent
reviewed_by: ""
---

Đặt ba cây cột thẳng trên mặt đất sao cho các đầu trên của chúng tựa vào nhau. Cắt ba cây cột bằng hai mặt phẳng khác nhau. Mỗi mặt phẳng cho một tam giác, với một đỉnh trên mỗi cây cột. Bây giờ kéo dài mỗi cặp cạnh tương ứng cho tới khi hai cạnh cắt nhau. @fig:vebl-tent cho thấy ba điểm mà tại đó các cặp cạnh cắt nhau. Ba điểm này cùng nằm trên một đường thẳng, và bạn không cần tính toán để thấy vì sao: đường thẳng này là nơi hai mặt phẳng cắt nhau.

::: figure fig:vebl-tent {fig=g25-vebl-tent width=0.9}
Hình Desargues dưới dạng một cái lều. Ba cây cột qua $C$ mang các tam giác $PQR$ và $P'Q'R'$, và hai tam giác này nằm trong hai mặt phẳng khác nhau. Các cạnh $PQ$ và $P'Q'$ nằm trong một vách của lều, nên hai cạnh này cắt nhau, tại $X$. Theo cùng cách, ta được $Y$ và $Z$. Cả ba điểm đều nằm trong cả hai mặt phẳng, nên ba điểm này nằm trên đường thẳng mà tại đó hai mặt phẳng cắt nhau.
:::

Trong một mặt phẳng, định lý Desargues là một tiên đề bổ sung, và mặt phẳng Moulton cho thấy định lý này có thể sai. Trong không gian, định lý này tự động đúng, không cần tiên đề nào thêm. Điều này có một hệ quả lớn. Theo Chương 2, hình Desargues tạo ra các số. Vậy mỗi không gian có số chiều ít nhất là ba và thỏa ba tiên đề ngắn về điểm và đường thẳng phải là không gian của một không gian vectơ. Đây là định lý của Veblen và Young, và đây là kết quả chính của chương.

Vậy một mặt phẳng không có tọa độ là một hiện tượng của số chiều hai. Một mặt phẳng như vậy không thể là một phần của một không gian lớn hơn.

## Mục tiêu

Sau chương này, bạn có thể:

- kiểm tra ba tiên đề của một không gian xạ ảnh, và nói tiên đề nào sai với các điểm và các đường thẳng của không gian afin;
- tính toán với số chiều của các không gian con, của không gian nối của chúng và của giao của chúng;
- chứng minh định lý Desargues trong không gian, kể cả với hai tam giác trong một mặt phẳng;
- dựng các phép cộng tuyến có tâm của một không gian từ các phép cộng tuyến có tâm của các mặt phẳng của không gian đó;
- chứng minh rằng mỗi không gian xạ ảnh có số chiều ít nhất là ba là $\mathbf{P}(V)$ với một không gian vectơ $V$ trên một vành chia;
- chia các điểm của một không gian hữu hạn thành các không gian con rời nhau, và dùng điều này để giải một câu đố từ năm 1850.

## Kiến thức cần có

Chương này dùng mọi kết quả chính của Chương 2: định lý Baer dưới dạng @cor:dsrg-all, nhóm các phép tịnh tiến cùng với hạt nhân của nhóm này (@lem:dsrg-translations, @lem:dsrg-kernel), và tọa độ của một mặt phẳng Desargues (@thm:dsrg-coordinates). Từ Chương 1, chương dùng nhóm các phép elation có cùng một trục (@thm:plax-elation-group). Từ A2, chương dùng bổ đề Zorn (@thm:fld-zorn), và từ A5, chương dùng các trường có $q$ phần tử (@thm:ffld-existence, @thm:ffld-subfields). Một [[division-ring|vành chia]] hữu hạn là một trường (@thm:csa-little-wedderburn).
