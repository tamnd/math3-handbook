---
title: Các điểm trên lưới ô vuông
source: content/S8-patterns-rules-and-data/05-points-on-a-grid/index.md
source_hash: "83e6468f"
translator: agent
reviewed_by: ""
---

Kim giấu một hộp kho báu nhỏ trong vườn trường. Bạn ấy vẽ một tấm bản đồ trên giấy kẻ ô vuông và đưa cho Ben, kèm một mẩu giấy: “Bắt đầu ở cổng. Đi 4 ô dọc theo hàng rào. Rồi đi 3 ô thẳng lên phía trên bản đồ.” @fig:pog-opening cho thấy tấm bản đồ. Ben làm theo mẩu giấy, và bạn ấy tìm thấy cái hộp dưới gốc cây táo.

::: figure fig:pog-opening {fig=s8-pog-opening width=1}
Bản đồ vườn trường của Kim trên giấy kẻ ô vuông. Từ cổng, đường đi qua 4 ô dọc theo hàng rào rồi 3 ô lên trên, tới kho báu dưới gốc cây táo.
:::

Hai số, 4 và 3, là đủ để tìm ra cái hộp. Trong chương này, bạn học cách gọi tên mọi điểm của một lưới ô vuông bằng hai số. Bạn thấy vì sao thứ tự của hai số là quan trọng. Bạn vẽ các hình từ các đỉnh của chúng, bạn trượt các điểm trên lưới, và bạn tìm các điểm nằm giữa các đường kẻ.

## Mục tiêu

Trong chương này, bạn học cách:

- gọi tên một điểm của lưới ô vuông bằng hai số: sang ngang trước, rồi lên trên;
- đánh dấu một điểm từ hai số của nó;
- hiểu vì sao $(1, 4)$ và $(4, 1)$ là hai điểm khác nhau;
- vẽ một hình từ các điểm ở các đỉnh của nó, và tìm độ dài các cạnh của nó;
- trượt một điểm hay một hình trên lưới;
- tìm các điểm nằm giữa các đường kẻ của lưới.

## Trước khi bắt đầu

Bạn đọc được một biểu đồ đoạn thẳng, có một trục nằm ngang và một trục đi lên (@sec:lgraph-read). Bạn biết điểm và đường thẳng (@sec:pla-points-and-lines), và hình chữ nhật và hình vuông (@sec:shp-quadrilaterals). Bạn đặt được các số thập phân như 2.5 lên tia số (@sec:decimals-on-the-line).

::: note {for=parents}
Chương này đặt tên cho mỗi điểm của một lưới ô vuông: hai số, số thứ nhất theo chiều ngang và số thứ hai theo chiều lên. Đây là nền tảng của các đồ thị ở Chương 6, và của mặt phẳng tọa độ ở S10. Lỗi hay gặp là đổi chỗ hai số, hoặc đi lên trước. Lỗi thứ hai là đếm các đường kẻ từ 1, chứ không phải từ 0 ở góc. Cách giúp trẻ: hãy chơi “Tàu bí mật” trên giấy kẻ ô vuông, và nói “đi dọc hành lang, rồi lên cầu thang” mỗi lần đặt một điểm.
:::
