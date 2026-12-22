---
title: "Mặt bậc ba và 27 đường thẳng trên nó"
source: content/G7-algebraic-varieties/11-cubic-surfaces/index.md
source_hash: "1abb2147"
translator: agent
reviewed_by: ""
---

Có bao nhiêu đường thẳng có thể nằm trên một mặt cong? Mặt cầu không chứa đường nào, còn mặt nón chứa vô hạn đường. Năm 1849 Cayley và Salmon phát hiện rằng với các phương trình bậc ba, câu trả lời là một con số cố định. Mọi mặt bậc ba trơn trên các số phức chứa đúng 27 đường thẳng (@fig:cubs-clebsch).

::: figure fig:cubs-clebsch {fig=g7-cubs-clebsch width=0.72}
Một mảnh của một mặt bậc ba, mặt chéo Clebsch, với 27 đường thẳng của nó. Trên mặt này cả 27 đường thẳng đều thực. Mặt còn tiếp tục ở ngoài hình cầu, và các đường thẳng cũng vậy. Trong @sec:cubs-real có phương trình của nó.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- tìm mọi đường thẳng trên một mặt bậc ba cho trước, bắt đầu từ một đường trong số đó, và nói vì sao một mặt trơn có đúng 27 đường;
- mô tả các đường thẳng đi qua một điểm và các mặt phẳng cắt một mặt bậc ba trơn theo ba đường thẳng;
- tham số hóa một mặt bậc ba trơn bằng hai đường thẳng chéo nhau trên nó;
- chuyển qua lại giữa một mặt bậc ba trơn và sáu điểm của mặt phẳng, theo cả hai chiều;
- dùng ký hiệu Schläfli để biết những đường nào trong 27 đường thẳng cắt nhau, và đếm các mặt phẳng tiếp xúc tại ba điểm, các bộ sáu kép và các phép đối xứng;
- tìm các đường thẳng thực và các điểm đặc biệt của các mặt Fermat, Clebsch và Cayley, và đếm các điểm trên một trường hữu hạn.

## Kiến thức cần có

Từ cuốn sách này bạn cần:

- Chương 2: ánh xạ xạ ảnh, đường thẳng và đường conic trong mặt phẳng, đường conic đi qua năm điểm.
- Chương 3: cấu xạ, tích của các không gian xạ ảnh và các ánh xạ [[birational-equivalence|song hữu tỉ]].
- Chương 4: số chiều của các thớ của một cấu xạ (@thm:vdim-fibres), chỉ cho @exr:cubs-four-parameters.
- Chương 5: không gian tiếp xúc xạ ảnh và các dạng trơn (@prop:tspc-smooth-form).
- Chương 6: một đường cong phẳng không có nhân tử bội chỉ có hữu hạn điểm kỳ dị (@prop:pcrv-finite-singular), chỉ cho @chk:cubs-points.
- Chương 7: định lý Bézout cho các đường conic (chỉ cho @sec:cubs-six-points).
- Chương 9: [[blow-up-at-point|phép nổ]] tại một điểm và lớp của các đường cong trên mặt phẳng được nổ tại các điểm (chỉ cho @sec:cubs-six-points và @sec:cubs-configuration).
- Chương 10: mọi mặt bậc ba đều chứa một đường thẳng (@thm:grsm-lines-surfaces).

Từ A3 bạn cần tác động của một nhóm trên một tập hữu hạn.
