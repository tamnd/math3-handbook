---
title: "Vành định giá, vành định giá rời rạc và miền Dedekind"
source: content/A7-commutative-algebra/10-valuations-dedekind/index.md
source_hash: "8ed92f09"
translator: agent
reviewed_by: ""
---

Trong $\mathbb{Z}[\sqrt{-5}]$, số $6$ là $2 \cdot 3$, và nó cũng là $(1 + \sqrt{-5})(1 - \sqrt{-5})$. Cả bốn nhân tử đều bất khả quy, nên ở đó sự phân tích một số thành các phần tử bất khả quy không duy nhất. A4 đã phát biểu một cách sửa mà không chứng minh: phân tích các iđêan thay cho các số. Các iđêan trong cách sửa này là các lưới (@fig:dede-opening). Vì sao sự phân tích các iđêan thành công, nó thành công với những vành nào, và các iđêan cách các số bao xa?

::: figure fig:dede-opening {fig=a7-dede-opening width=0.95}
Hai iđêan của $\mathbb{Z}[\sqrt{-5}]$ dưới dạng các lưới con, vẽ trong mặt phẳng phức. Bên trái: các điểm tô đặc tạo thành $P = (2, 1 + \sqrt{-5})$, một nửa số điểm. Bên phải: các điểm tô đặc tạo thành $Q = (3, 1 + \sqrt{-5})$, một phần ba số điểm. Các điểm rỗng là phần còn lại của vành.
:::

Câu trả lời có hai phần. Ở gần một iđêan nguyên tố, vành là một vành định giá rời rạc: mọi phần tử khác không là một phần tử khả nghịch nhân với một lũy thừa của cùng một phần tử, nên một số mũ cho biết một iđêan. Một miền Dedekind là một miền nguyên Noether trông như vậy tại mọi iđêan nguyên tố khác không. Ở đó mỗi iđêan khác không là một tích các iđêan nguyên tố theo một cách duy nhất, và ta đọc các số mũ tại từng iđêan nguyên tố. Nhóm lớp iđêan đo các iđêan không phải là iđêan chính. Với $\mathbb{Z}[\sqrt{-5}]$, nó có hai phần tử, và các nhân tử iđêan của $6$ đều nằm trong lớp không tầm thường. Ở cuối chương, nhóm lớp còn phân loại các môđun hữu hạn sinh không xoắn.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định một vành có phải là một vành định giá hay không, tìm nhóm giá trị của nó, và chứng minh rằng bao đóng nguyên là một giao của các vành định giá;
- chứng minh rằng một miền nguyên Noether địa phương có số chiều $1$ là một vành định giá rời rạc đúng khi nó đóng nguyên;
- quyết định một miền nguyên có phải là miền Dedekind hay không, và chứng minh rằng các vành số nguyên là miền Dedekind;
- lấy nghịch đảo của một iđêan khác không, và phân tích nó thành các iđêan nguyên tố nhờ các định giá;
- tính nhóm lớp của $\mathbb{Z}[\sqrt{-5}]$ bằng một vectơ ngắn trong một lưới;
- chứng minh định lý Steinitz về các môđun hữu hạn sinh không xoắn trên một miền Dedekind.

## Kiến thức cần có

Từ A4, bạn cần vành $\mathbb{Z}[\sqrt{-5}]$ cùng [[ring-norm|chuẩn]] của nó (Chương 3), các iđêan $P$, $Q$ và $Q'$ cùng các [[principal-ideal-domain|miền iđêan chính]] (Chương 4). Bạn cũng cần định lý phần dư Trung Hoa (Chương 7), chỉ số và dạng chuẩn Smith (Chương 9). Từ A6, bạn cần [[projective-module|môđun xạ ảnh]] (Chương 3), [[local-ring|vành địa phương]] (Chương 9) và bổ đề Nakayama (Chương 12). Từ cuốn sách này, bạn cần [[krull-dimension|chiều Krull]] (Chương 1), [[ring-localization|địa phương hóa]] (Chương 2), vành Noether (Chương 3), và [[integrally-closed-domain|miền đóng nguyên]] cùng định lý hữu hạn (Chương 5). Một lời giải dùng phân tích nguyên sơ (Chương 4). Từ A5, bạn cần [[separable-extension|mở rộng tách được]] (Chương 4), và trường chia đường tròn (Chương 7) cho @exr:dede-kummer. Mục 10.2 dùng [[zorns-lemma|bổ đề Zorn]] từ A2.
